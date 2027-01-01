"""Workbench HTTP uses real loopback sockets with isolated model fixtures."""
from __future__ import annotations

import http.client
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from minimind_lab import assistant_demo as app
from minimind_lab.runtime import sha256


def model_result():
    return {"prediction": "A", "option_scores": {"A": -.1, "B": -3., "C": -4., "D": -5.},
            "output": "A", "generation_prediction": "A", "token_count": 2,
            "latency_ms": 10., "generation_latency_ms": 20., "prompt_tokens": 32}


ROW = {"question": "请选择一个选项", "choices": {"A": "选项一", "B": "选项二", "C": "选项三", "D": "选项四"}}


class ReliableManagerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        root = Path(self.temporary.name)
        self.weights, self.adapter = root / "base.pth", root / "adapter.pt"
        self.weights.write_bytes(b"test base")
        self.adapter.write_bytes(b"test adapter")
        self.sidecar = self.adapter.with_suffix(".json")
        self.sidecar.write_text('{"config":{"alpha":16}}', encoding="utf-8")
        self.loader = Mock(return_value=(object(), object()))
        self.predictor = Mock(side_effect=lambda *a, **kw: model_result())
        self.manager = app.ReliableModelManager(self.weights, {"qkvo-r8": self.adapter},
            "cuda", "bfloat16", loader=self.loader, predictor=self.predictor)

    def tearDown(self):
        self.manager.close()
        self.temporary.cleanup()

    def policy(self, *, threshold=None, **kwargs):
        from minimind_lab.calibration import CalibrationPolicy
        values = {"model": "qkvo-r8", "base_sha256": sha256(self.weights),
            "adapter_sha256": sha256(self.adapter), "dtype": "bfloat16",
            "adapter_metadata_sha256": sha256(self.sidecar),
            "temperature": 2., "threshold": threshold}
        return CalibrationPolicy(**{**values, **kwargs})

    def test_no_policy_refuses_endorsement_and_keeps_actual_candidate(self):
        result = self.manager.predict("qkvo-r8", ROW)
        self.assertEqual(result["prediction"], "A")
        self.assertFalse(result["reliability"]["accepted"])
        self.assertEqual(result["reliability"]["status"], "unavailable")

    def test_matching_policy_and_null_threshold(self):
        self.manager.policy = self.policy()
        result = self.manager.predict("qkvo-r8", ROW)["reliability"]
        self.assertEqual(result["status"], "calibrated")
        self.assertFalse(result["accepted"])
        self.assertAlmostEqual(sum(result["probabilities"].values()), 1.)
        self.assertEqual(result["temperature"], 2.)

    def test_identity_or_precision_mismatch_never_applies_policy(self):
        for kwargs in ({"base_sha256": "0" * 64}, {"adapter_sha256": "0" * 64},
                       {"adapter_metadata_sha256": "0" * 64},
                       {"dtype": "float32"}):
            with self.subTest(kwargs=kwargs):
                self.manager.policy = self.policy(**kwargs)
                self.assertEqual(self.manager.predict("qkvo-r8", ROW)["reliability"]["status"], "unavailable")
        self.manager.policy = self.policy()
        self.assertEqual(self.manager.predict("base", ROW)["reliability"]["status"], "unavailable")

    def test_policy_acceptance_is_explicit_and_requires_valid_identity(self):
        self.manager.policy = self.policy(threshold=.6)
        self.assertTrue(self.manager.predict("qkvo-r8", ROW)["reliability"]["accepted"])

    def test_overload_returns_immediately_without_model_call(self):
        self.manager._slot.acquire()
        try:
            with self.assertRaises(app.DemoError) as raised:
                self.manager.predict("base", ROW)
            self.assertEqual(raised.exception.status, 429)
            self.loader.assert_not_called()
        finally:
            self.manager._slot.release()
        self.assertEqual(self.manager.predict("base", ROW)["prediction"], "A")

    def test_files_changed_during_loading_are_rejected(self):
        self.loader.side_effect = lambda *a: (self.adapter.write_bytes(b"changed"), object())
        with self.assertLogs("minimind_lab.demo", level="ERROR"), patch.object(app, "sha256", wraps=sha256):
            with self.assertRaises(app.DemoError) as raised:
                self.manager.predict("qkvo-r8", ROW)
        self.assertEqual(raised.exception.status, 503)
        self.predictor.assert_not_called()

    def test_changed_alpha_sidecar_cannot_reuse_original_calibration(self):
        self.manager.policy = self.policy(threshold=.6)
        self.sidecar.write_text('{"config":{"alpha":32}}', encoding="utf-8")
        result = self.manager.predict("qkvo-r8", ROW)["reliability"]
        self.assertEqual(result["status"], "unavailable")
        self.assertFalse(result["accepted"])

    def test_sidecar_changed_while_loading_is_rejected(self):
        self.loader.side_effect = lambda *a: (self.sidecar.write_text("changed", encoding="utf-8"), object())
        with self.assertLogs("minimind_lab.demo", level="ERROR"), self.assertRaises(app.DemoError) as raised:
            self.manager.predict("qkvo-r8", ROW)
        self.assertEqual(raised.exception.status, 503)
        self.predictor.assert_not_called()


class WorkbenchHTTPTests(unittest.TestCase):
    def setUp(self):
        self.manager = app.ReliableModelManager("missing-weights.pth", device="cpu", dtype="float32")
        self.server = app.create_server("missing-weights.pth", port=0, runtime=self.manager)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=lambda: self.server.serve_forever(poll_interval=.01), daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)

    def request(self, method, path, payload=None, *, origin=None, raw=None):
        body = raw if raw is not None else json.dumps(payload).encode() if payload is not None else None
        headers = {"Content-Type": "application/json"} if body is not None else {}
        if origin:
            headers["Origin"] = origin
        client = http.client.HTTPConnection("127.0.0.1", self.port, timeout=3)
        try:
            client.request(method, path, body=body, headers=headers)
            response = client.getresponse()
            value = response.read()
            result = json.loads(value) if response.getheader("Content-Type", "").startswith("application/json") else value.decode()
            return response.status, result, dict(response.getheaders())
        finally:
            client.close()

    def test_tool_works_without_weights_and_does_not_initialize_model(self):
        status, value, _ = self.request("POST", "/api/tool/paging",
            {"algorithm": "FIFO", "frame_count": 3, "references": [1, 2, 3, 1, 4]})
        self.assertEqual(status, 200)
        self.assertEqual(value["mode"], "verified-tool")
        self.assertEqual(value["faults"], 4)
        self.assertTrue(value["verification"]["passed"])
        self.assertIsNone(self.manager.describe()["current_model"])

    def test_tool_guards_and_limits(self):
        payload = {"algorithm": "FIFO", "frame_count": 3, "references": [1]}
        self.assertEqual(self.request("POST", "/api/tool/paging", payload, origin="http://example.com")[0], 403)
        self.assertEqual(self.request("GET", "/api/tool/paging")[0], 405)
        self.assertEqual(self.request("POST", "/api/tool/paging", {**payload, "answer": "A"})[0], 400)
        self.assertEqual(self.request("POST", "/api/tool/paging", raw=b'{"algorithm":"FIFO","algorithm":"LRU"}')[0], 400)
        self.assertEqual(self.request("POST", "/api/tool/paging", {**payload, "references": [1] * 257})[0], 400)

    def test_tool_overload_releases_slots(self):
        self.server.tool_slots.acquire()
        self.server.tool_slots.acquire()
        try:
            status, _, _ = self.request("POST", "/api/tool/paging", {})
            self.assertEqual(status, 429)
        finally:
            self.server.tool_slots.release()
            self.server.tool_slots.release()

    def test_internal_tool_failure_is_service_error_and_releases_slot(self):
        from minimind_lab.assisted import ToolVerificationError
        with self.assertLogs("minimind_lab.assistant_demo", level="ERROR"), patch(
                "minimind_lab.assisted.solve_request", side_effect=ToolVerificationError("private details")):
            status, value, _ = self.request("POST", "/api/tool/paging",
                {"algorithm": "FIFO", "frame_count": 3, "references": [1]})
        self.assertEqual(status, 503)
        self.assertNotIn("private details", str(value))
        self.assertTrue(self.server.tool_slots.acquire(blocking=False))
        self.server.tool_slots.release()

    def test_new_home_has_csp_and_inherited_routes(self):
        status, html, headers = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("MiniMind", html)
        self.assertNotIn("__CSP_NONCE__", html)
        self.assertIn("nonce-", headers["Content-Security-Policy"])
        self.assertEqual(self.request("GET", "/api/models")[0], 200)
        self.assertEqual(self.request("POST", "/api/predict", {"model": "base", **ROW})[0], 503)


if __name__ == "__main__":
    unittest.main()
