"""Loopback-only MiniMind-CSLab demo, with lazy serialized model inference.

Run from the repository root with::

    python -m minimind_lab.demo --weights /path/to/full_sft_768.pth \
        --device cuda --dtype bfloat16 --port 8765 --data data \
        --adapter qo-r8=/path/to/adapter.pt

The HTTP layer and its tests use only the Python standard library. Model runtime
dependencies are imported only after a valid prediction requests existing weights.
"""
from __future__ import annotations

import argparse
import gc
import json
import logging
import math
import re
import secrets
import socket
import sys
import threading
import time
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
MAX_BODY_BYTES = 16 * 1024
MAX_QUESTION_CHARS = 2000
MAX_CHOICE_CHARS = 500
MAX_MODEL_CHARS = 64
REQUEST_TIMEOUT = 10
LABELS = "ABCD"
INDEX_PATH = Path(__file__).resolve().parents[1] / "web" / "index.html"
MODEL_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z")
LOG = logging.getLogger(__name__)


class DemoError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError("nonfinite JSON number")


def _json(text):
    return json.loads(text, object_pairs_hook=_unique_object,
                      parse_constant=_reject_constant)


def _text(value, limit, label):
    if not isinstance(value, str) or not value.strip():
        raise DemoError(400, f"{label}必须是非空文本。")
    if len(value) > limit:
        raise DemoError(400, f"{label}最多 {limit} 个字符，请缩短后重试。")
    if any(ord(char) < 32 and char not in "\n\r\t" for char in value):
        raise DemoError(400, f"{label}包含不支持的控制字符。")
    try:
        value.encode("utf-8")
    except UnicodeError as exc:
        raise DemoError(400, f"{label}必须是有效的 UTF-8 文本。") from exc
    return value.strip()


def validate_row(question, choices):
    question = _text(question, MAX_QUESTION_CHARS, "题目")
    if not isinstance(choices, dict) or set(choices) != set(LABELS):
        raise DemoError(400, "选项必须且只能包含 A、B、C、D 四项。")
    choices = {key: _text(choices[key], MAX_CHOICE_CHARS, f"选项 {key}")
               for key in LABELS}
    if len(set(choices.values())) != 4:
        raise DemoError(400, "四个选项必须互不相同。")
    return {"question": question, "choices": choices}


def parse_adapters(specifications):
    """Resolve trusted CLI paths once. HTTP clients can only send their names."""
    adapters = {}
    for specification in specifications:
        name, separator, path = specification.partition("=")
        if (not separator or not MODEL_NAME.fullmatch(name) or not path.strip()
                or name == "base" or name in adapters):
            raise ValueError("--adapter 需要唯一的 NAME=PATH，名称限 1–64 位字母、数字、_、-，且不能使用 base")
        adapters[name] = Path(path).expanduser().resolve()
    return adapters


def load_examples(data_dir):
    """Read only test.jsonl and project every row onto the public four fields."""
    examples, seen = [], set()
    try:
        with (Path(data_dir) / "test.jsonl").open(encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                row = _json(line)
                if not isinstance(row, dict):
                    raise ValueError("test row must be an object")
                if row.get("split") != "test":
                    continue
                public = validate_row(row.get("question"), row.get("choices"))
                identifier = _text(row.get("id"), 128, "题目编号")
                if identifier in seen:
                    raise ValueError("duplicate test id")
                seen.add(identifier)
                examples.append({"id": identifier, "topic": _text(row.get("topic"), 128, "主题"),
                                 **public})
    except FileNotFoundError as exc:
        raise DemoError(503, "未找到测试题库 test.jsonl。请检查 --data，仍可手动填写题目。") from exc
    except (OSError, ValueError, RecursionError, DemoError) as exc:
        LOG.warning("Cannot read held-out demo examples", exc_info=True)
        raise DemoError(503, "测试题库无法读取或格式有误，仍可手动填写题目。") from exc
    return examples


def _number(value):
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value))


def _public_result(result):
    """Validate real predictor output and normalize log scores across A/B/C/D."""
    if not isinstance(result, dict):
        raise ValueError("predictor did not return an object")
    scores = result.get("option_scores")
    if (not isinstance(scores, dict) or set(scores) != set(LABELS)
            or not all(_number(value) for value in scores.values())):
        raise ValueError("predictor returned invalid log scores")
    if result.get("prediction") not in tuple(LABELS):
        raise ValueError("predictor returned an invalid prediction")
    if not isinstance(result.get("output"), str):
        raise ValueError("predictor did not return raw output")
    if result.get("generation_prediction") not in (*LABELS, "INVALID", "DISABLED"):
        raise ValueError("predictor returned an invalid generation prediction")
    if not _number(result.get("latency_ms")) or result["latency_ms"] < 0:
        raise ValueError("predictor returned invalid latency")
    count = result.get("token_count")
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        raise ValueError("predictor returned an invalid token count")
    maximum = max(scores.values())
    masses = {key: math.exp(scores[key] - maximum) for key in LABELS}
    total = sum(masses.values())
    public = {key: result[key] for key in ("prediction", "output", "generation_prediction",
                                          "latency_ms", "token_count")}
    public["option_scores"] = {key: scores[key] for key in LABELS}
    public["option_probabilities"] = {key: masses[key] / total for key in LABELS}
    for key in ("generation_latency_ms", "prompt_tokens"):
        if key in result:
            if not _number(result[key]) or result[key] < 0:
                raise ValueError(f"predictor returned invalid {key}")
            public[key] = result[key]
    return public


class ModelManager:
    """A single lock covers model release, loading, and the whole prediction."""

    def __init__(self, weights, adapters=None, device="cuda", dtype="bfloat16",
                 *, loader=None, predictor=None):
        self.weights = Path(weights).expanduser().resolve()
        self.adapters = {}
        for name, path in (adapters or {}).items():
            if not isinstance(name, str) or not MODEL_NAME.fullmatch(name) or name == "base":
                raise ValueError("Invalid adapter name")
            self.adapters[name] = Path(path).expanduser().resolve()
        self.device, self.dtype = device, dtype
        self._loader, self._predictor = loader, predictor
        self._lock = threading.Lock()
        self._model = self._tokenizer = self._current = None
        self._closed = False

    @property
    def names(self):
        return ("base", *self.adapters)

    def describe(self):
        with self._lock:
            return {"models": list(self.names), "current_model": self._current,
                    "device": self.device, "dtype": self.dtype,
                    "weights_available": self.weights.is_file()}

    def _release_current(self):
        self._model = self._tokenizer = self._current = None
        gc.collect()
        # In a standard-library-only test process this never imports torch.
        torch = sys.modules.get("torch")
        if self.device.startswith("cuda") and torch is not None and torch.cuda.is_initialized():
            torch.cuda.empty_cache()

    def close(self):
        with self._lock:
            if not self._closed:
                self._closed = True
                self._release_current()

    def predict(self, name, row):
        if not isinstance(name, str) or len(name) > MAX_MODEL_CHARS or name not in self.names:
            raise DemoError(400, "未知模型，请从服务启动时配置的模型列表中选择。")
        row = validate_row(row.get("question"), row.get("choices"))
        started = time.perf_counter()
        with self._lock:
            if self._closed:
                raise DemoError(503, "服务正在关闭，请重新启动后再试。")
            load_ms = 0.0
            if self._current != name:
                if not self.weights.is_file():
                    raise DemoError(503, "基础权重不存在。请通过 --weights 指定已有的可信 MiniMind 权重文件。未执行推理。")
                adapter = self.adapters.get(name)
                if adapter is not None and not adapter.is_file():
                    raise DemoError(503, "所选适配器文件不存在。请检查启动参数 --adapter。未执行推理。")
                self._release_current()
                loading_started = time.perf_counter()
                try:
                    loader = self._loader
                    if loader is None:
                        from .evaluate import load_experiment_model
                        loader = load_experiment_model
                    self._model, self._tokenizer = loader(
                        self.weights, adapter, self.device, self.dtype)
                    if self._model is None or self._tokenizer is None:
                        raise ValueError("model loader returned no model/tokenizer")
                    self._current = name
                    load_ms = (time.perf_counter() - loading_started) * 1000
                except Exception as exc:
                    self._release_current()
                    LOG.exception("Demo model loading failed")
                    raise DemoError(503, f"模型加载失败（{type(exc).__name__}）。请检查权重、适配器与设备配置，详情见服务终端。未执行推理。") from exc
            try:
                predictor = self._predictor
                if predictor is None:
                    from .evaluate import predict_one
                    predictor = predict_one
                result = predictor(self._model, self._tokenizer, row,
                                   self.device, self.dtype, greedy_tokens=6)
            except ValueError as exc:
                LOG.warning("Demo model rejected input", exc_info=True)
                raise DemoError(422, "模型无法处理此输入。请缩短题目与选项，确保选项互不相同，且完整提示不超过 512 个 token。") from exc
            except Exception as exc:
                LOG.exception("Demo prediction failed")
                raise DemoError(503, f"推理失败（{type(exc).__name__}）。请检查服务终端中的错误与设备配置。") from exc
            try:
                public = _public_result(result)
            except (ValueError, TypeError, OverflowError) as exc:
                LOG.exception("Demo predictor returned invalid results")
                raise DemoError(500, "模型返回的数据格式有误，无法展示结果。请检查服务终端。") from exc
            return {"model": name, **public, "load_time_ms": load_ms,
                    "wall_time_ms": (time.perf_counter() - started) * 1000}


class DemoHandler(BaseHTTPRequestHandler):
    server_version = "MiniMind-CSLab"
    sys_version = ""

    def setup(self):
        super().setup()
        self.connection.settimeout(REQUEST_TIMEOUT)

    def _send(self, status, body, content_type, nonce=None):
        self.close_connection = True
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Connection", "close")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        policy = ("default-src 'none'; connect-src 'self'; img-src data:; "
                  "base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        if nonce:
            policy += f"; script-src 'nonce-{nonce}'; style-src 'nonce-{nonce}'"
        self.send_header("Content-Security-Policy", policy)
        self.end_headers()
        try:
            if self.command != "HEAD":
                self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _send_json(self, status, payload):
        self._send(status, json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def send_error(self, code, message=None, explain=None):
        # Never reflect request paths or exception strings into HTML.
        phrase = HTTPStatus(code).phrase if code in HTTPStatus._value2member_map_ else "HTTP error"
        self._send_json(code, {"error": phrase})

    def _guard(self):
        hosts = self.headers.get_all("Host", [])
        port = self.server.server_address[1]
        allowed_hosts = {f"{HOST}:{port}"}
        if port == 80:
            allowed_hosts.add(HOST)
        if len(hosts) != 1 or hosts[0] not in allowed_hosts:
            raise DemoError(403, "Host 不匹配，请通过服务显示的 127.0.0.1 地址访问。")
        origins = self.headers.get_all("Origin", [])
        if origins and (len(origins) != 1 or origins[0] not in {f"http://{host}" for host in allowed_hosts}):
            raise DemoError(403, "仅接受同源请求。")
        sites = self.headers.get_all("Sec-Fetch-Site", [])
        if sites and (len(sites) != 1 or sites[0] not in {"same-origin", "none"}):
            raise DemoError(403, "仅接受同源请求。")

    def _dispatch(self):
        self._guard()
        if self.command == "GET":
            if self.path == "/":
                nonce = secrets.token_urlsafe(24)
                try:
                    html = INDEX_PATH.read_text(encoding="utf-8").replace("__CSP_NONCE__", nonce)
                except (OSError, UnicodeError) as exc:
                    raise DemoError(503, "演示页面文件不可用，请检查 web/index.html。") from exc
                self._send(200, html.encode("utf-8"), "text/html; charset=utf-8", nonce)
            elif self.path == "/api/examples":
                self._send_json(200, {"examples": load_examples(self.server.data_dir)})
            elif self.path == "/api/models":
                self._send_json(200, self.server.runtime.describe())
            elif self.path == "/api/predict":
                raise DemoError(405, "预测接口需要 POST 请求。")
            else:
                raise DemoError(404, "未找到此页面或接口。")
        elif self.command == "POST" and self.path == "/api/predict":
            payload = self._read_payload()
            if not isinstance(payload, dict) or set(payload) != {"question", "choices", "model"}:
                raise DemoError(400, "请求必须且只能包含 question、choices、model 字段。")
            row = validate_row(payload["question"], payload["choices"])
            self._send_json(200, self.server.runtime.predict(payload["model"], row))
        elif self.path in {"/", "/api/models", "/api/examples", "/api/predict"}:
            raise DemoError(405, "此接口不支持该请求方法。")
        else:
            raise DemoError(404, "未找到此页面或接口。")

    def _read_payload(self):
        if self.headers.get_all("Transfer-Encoding") or self.headers.get_all("Content-Encoding"):
            raise DemoError(400, "不支持传输编码或压缩请求体。")
        lengths = self.headers.get_all("Content-Length", [])
        if not lengths:
            raise DemoError(411, "需要 Content-Length。")
        if len(lengths) != 1 or not re.fullmatch(r"[0-9]{1,10}", lengths[0]):
            raise DemoError(400, "Content-Length 无效。")
        length = int(lengths[0])
        if length > MAX_BODY_BYTES:
            raise DemoError(413, f"请求体最多 {MAX_BODY_BYTES} 字节。")
        types = self.headers.get_all("Content-Type", [])
        charset = self.headers.get_param("charset", "utf-8")
        if (len(types) != 1 or self.headers.get_content_type() != "application/json"
                or not isinstance(charset, str) or charset.lower() not in {"utf-8", "utf8"}):
            raise DemoError(415, "请发送 UTF-8 编码的 application/json。")
        try:
            raw = self.rfile.read(length)
        except (socket.timeout, TimeoutError) as exc:
            raise DemoError(408, "读取请求体超时。") from exc
        if len(raw) != length:
            raise DemoError(400, "请求体不完整。")
        try:
            return _json(raw.decode("utf-8"))
        except (ValueError, UnicodeError, RecursionError) as exc:
            raise DemoError(400, "请求体必须是有效 JSON，且不能含重复字段或非有限数值。") from exc

    def _handle(self):
        try:
            self._dispatch()
        except DemoError as exc:
            self._send_json(exc.status, {"error": exc.message})
        except (BrokenPipeError, ConnectionResetError, socket.timeout):
            self.close_connection = True
        except Exception:
            LOG.exception("Unexpected demo HTTP error")
            self._send_json(500, {"error": "服务处理失败，请检查服务终端。"})

    do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = do_HEAD = do_TRACE = do_CONNECT = _handle


class LocalHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, runtime, data_dir, port=8765):
        self.runtime, self.data_dir = runtime, Path(data_dir).expanduser().resolve()
        super().__init__((HOST, port), DemoHandler)

    def server_close(self):
        super().server_close()
        self.runtime.close()


def create_server(weights, *, data="data", adapters=None, device="cuda",
                  dtype="bfloat16", port=8765, runtime=None):
    runtime = runtime if runtime is not None else ModelManager(weights, adapters, device, dtype)
    return LocalHTTPServer(runtime, data, port)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--weights", required=True, help="已有的可信 MiniMind 基础权重路径")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", default="bfloat16", choices=("bfloat16", "float16", "float32"))
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--data", default="data", help="包含 test.jsonl 的目录")
    parser.add_argument("--adapter", action="append", default=[], metavar="NAME=PATH")
    args = parser.parse_args(argv)
    if not 0 <= args.port <= 65535:
        parser.error("--port 必须在 0 到 65535 之间")
    try:
        adapters = parse_adapters(args.adapter)
    except ValueError as exc:
        parser.error(str(exc))
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        server = create_server(args.weights, data=args.data, adapters=adapters,
                               device=args.device, dtype=args.dtype, port=args.port)
    except OSError as exc:
        parser.exit(1, f"无法启动本机演示服务（{type(exc).__name__}），请检查端口是否已被占用。\n")
    print(f"MiniMind-CSLab  http://{HOST}:{server.server_address[1]}  (Ctrl+C 退出)", flush=True)
    print("模型按需加载，同一时间仅保留一个模型。", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
