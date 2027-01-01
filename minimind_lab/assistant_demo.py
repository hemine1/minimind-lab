"""Local workbench for optimized inference and explicitly verified tools.

The historical demo remains unchanged. A tool response never calls the model.
"""
from __future__ import annotations

import argparse
import logging
from pathlib import Path
import secrets
import threading

from .demo import DemoError, DemoHandler, HOST, LocalHTTPServer, ModelManager, parse_adapters
from .runtime import ROOT, sha256

INDEX = ROOT / "web/assistant.html"
LOG = logging.getLogger(__name__)


def _fast_predict(*args, **kwargs):
    from .fast_inference import predict_one
    return predict_one(*args, **kwargs)


def _file_stamp(path):
    value = Path(path).stat()
    return value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns


class ReliableModelManager(ModelManager):
    """Serialize model work and bind an optional policy to the loaded weights.

    A null validation threshold always refuses endorsement. The original model
    candidate and unrestricted generation remain visible for inspection.
    """

    def __init__(self, weights, adapters=None, device="cuda", dtype="bfloat16",
                 *, calibration=None, loader=None, predictor=None):
        self.policy = None
        if calibration is not None:
            from .calibration import load_calibration
            self.policy = load_calibration(calibration)
        self._slot = threading.BoundedSemaphore(1)
        self._loaded_identity = None

        def identity_loader(weights, adapter, device, dtype):
            # Hash only when loading, outside recorded inference latency.
            paths = [Path(weights)] + ([] if adapter is None else
                [Path(adapter), Path(adapter).with_suffix(".json")])
            before = [_file_stamp(path) for path in paths]
            digests = [sha256(path) for path in paths]
            actual_loader = loader
            if actual_loader is None:
                from .evaluate import load_experiment_model
                actual_loader = load_experiment_model
            result = actual_loader(weights, adapter, device, dtype)
            if before != [_file_stamp(path) for path in paths]:
                raise ValueError("Model files changed while loading")
            self._loaded_identity = (digests[0], digests[1] if adapter is not None else None,
                                     digests[2] if adapter is not None else None)
            return result

        super().__init__(weights, adapters, device, dtype, loader=identity_loader,
                         predictor=predictor if predictor is not None else _fast_predict)

    def _reliability(self, name, scores):
        public = {"status": "unavailable", "probabilities": None, "temperature": None,
            "accepted": False, "policy_model": self.policy.model if self.policy else None,
            "scope": "仅在 A/B/C/D 四个选项内归一化，不能保证答案正确。",
            "reason": "当前模型没有匹配的验证集校准，建议暂不采信候选答案。"}
        policy = self.policy
        if (policy is None or name != policy.model or self.dtype != policy.dtype
                or not self.device.startswith("cuda")
                or self._loaded_identity != (policy.base_sha256, policy.adapter_sha256,
                                             policy.adapter_metadata_sha256)):
            return public
        accepted = policy.should_answer(scores)
        reason = ("达到当前验证集经验阈值，仍需核验答案。" if accepted
                  else "验证集未找到满足要求的阈值，建议暂不采信候选答案。"
                  if policy.threshold is None else "当前候选未达到验证集经验阈值，建议暂不采信。")
        return {**public, "status": "calibrated", "temperature": policy.temperature,
            "probabilities": policy.probabilities(scores), "accepted": accepted,
            "reason": reason, "scope": "四选项条件概率，经小规模验证集温度缩放，无统计风险保证。"}

    def predict(self, name, row):
        if not self._slot.acquire(blocking=False):
            raise DemoError(429, "模型正在加载或推理，请等待当前请求完成。")
        try:
            result = super().predict(name, row)
            result["reliability"] = self._reliability(name, result["option_scores"])
            result["implementation"] = "shared_prefill_kv_v1" if self._predictor is _fast_predict else "custom_predictor"
            result["timing_note"] = "评分使用共享 prefill，生成计时只包含后续解码。wall_time_ms 包含首次加载和本次请求处理。"
            return result
        finally:
            self._slot.release()


class AssistedHandler(DemoHandler):
    def _dispatch(self):
        if self.path == "/" and self.command == "GET":
            self._guard()
            nonce = secrets.token_urlsafe(24)
            try:
                html = INDEX.read_text(encoding="utf-8").replace("__CSP_NONCE__", nonce)
            except (OSError, UnicodeError) as exc:
                raise DemoError(503, "工作台页面无法读取，请检查 web/assistant.html。") from exc
            self._send(200, html.encode("utf-8"), "text/html; charset=utf-8", nonce)
            return
        if self.path == "/api/tool/paging":
            self._guard()
            if self.command != "POST":
                raise DemoError(405, "工具接口需要 POST 请求。")
            payload = self._read_payload()
            if not self.server.tool_slots.acquire(blocking=False):
                raise DemoError(429, "工具正在处理请求，请稍后重试。")
            try:
                from .assisted import solve_request, ToolVerificationError
                try:
                    result = solve_request(payload)
                except ToolVerificationError as exc:
                    LOG.exception("Paging tool verification failed")
                    raise DemoError(503, "工具计算未通过完整核验，请检查服务终端。") from exc
                except ValueError as exc:
                    raise DemoError(400, str(exc)) from exc
                self._send_json(200, result)
            finally:
                self.server.tool_slots.release()
            return
        super()._dispatch()


class WorkbenchServer(LocalHTTPServer):
    def __init__(self, runtime, data_dir, port=8765):
        self.tool_slots = threading.BoundedSemaphore(2)
        super().__init__(runtime, data_dir, port)
        self.RequestHandlerClass = AssistedHandler


def create_server(weights, *, data="data", adapters=None, device="cuda",
                  dtype="bfloat16", port=8765, runtime=None, calibration=None):
    runtime = runtime if runtime is not None else ReliableModelManager(
        weights, adapters, device, dtype, calibration=calibration)
    return WorkbenchServer(runtime, data, port)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", required=True)
    parser.add_argument("--adapter", action="append", default=[], metavar="NAME=PATH")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", choices=("bfloat16", "float16", "float32"), default="bfloat16")
    parser.add_argument("--data", default=str(ROOT / "data"))
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--calibration", help="匹配此模型与运行配置的验证集校准文件")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("--port 必须在 0 到 65535 之间")
    try:
        adapters = parse_adapters(args.adapter)
        server = create_server(args.weights, data=args.data, adapters=adapters,
            device=args.device, dtype=args.dtype, port=args.port, calibration=args.calibration)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    print(f"MiniMind CSLab 工作台 http://{HOST}:{server.server_address[1]}", flush=True)
    print("页面置换工具无需模型。模型候选与工具计算分别展示。", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
