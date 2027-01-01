"""Real loopback HTTP tests with fake model calls, using only the stdlib."""
from __future__ import annotations

import contextlib
import gc
import http.client
import io
import json
import math
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import weakref
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from minimind_lab import demo


def result_fixture():
    return {"prediction": "B",
            "option_scores": {"A": -1001.0, "B": -1000.0, "C": -1003.0, "D": -1002.0},
            "output": "B", "generation_prediction": "B", "latency_ms": 12.5,
            "token_count": 1, "generation_latency_ms": 23.5, "prompt_tokens": 42}


def payload_fixture():
    return {"model": "base", "question": "单核处理器在一个时刻执行几个线程？",
            "choices": {"A": "零个", "B": "一个", "C": "两个", "D": "四个"}}


class FakeModel:
    pass


class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.weights = self.root / "trusted-fixture.pth"
        self.weights.write_bytes(b"fixture, never actually loaded")
        self.adapter = self.root / "adapter.pt"
        self.adapter.write_bytes(b"fixture")
        row = {**payload_fixture(), "id": "test.001", "topic": "scheduling",
               "answer": "D", "rationale": "PRIVATE_RATIONALE_MUST_NOT_LEAK",
               "family_id": "PRIVATE_FAMILY_ID", "source_ids": ["PRIVATE_SOURCE"], "split": "test"}
        row.pop("model")
        non_test = {**row, "id": "train.001", "split": "train", "question": "PRIVATE_TRAIN_QUESTION"}
        (self.root / "test.jsonl").write_text(
            json.dumps(row, ensure_ascii=False) + "\n" + json.dumps(non_test) + "\n", encoding="utf-8")
        (self.root / "train.jsonl").write_text(json.dumps(non_test), encoding="utf-8")
        self.loader = Mock(return_value=(FakeModel(), object()))
        self.predictor = Mock(side_effect=lambda *args, **kwargs: result_fixture())
        self.manager = demo.ModelManager(self.weights, {"trained": self.adapter}, "cpu", "float32",
                                         loader=self.loader, predictor=self.predictor)
        self.log_patch = patch.object(demo.DemoHandler, "log_message")
        self.log_patch.start()
        self.error_patch = patch.object(demo, "LOG")
        self.error_patch.start()
        self.server = demo.create_server(self.weights, data=self.root, port=0, runtime=self.manager)
        self.port = self.server.server_address[1]
        self.origin = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=lambda: self.server.serve_forever(poll_interval=.01), daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)
        self.error_patch.stop()
        self.log_patch.stop()
        self.temporary.cleanup()

    def request(self, method, path, payload=None, headers=None, body=None):
        request_headers = {} if headers is None else dict(headers)
        if payload is not None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        if body is not None:
            request_headers.setdefault("Content-Type", "application/json; charset=utf-8")
        connection = http.client.HTTPConnection(demo.HOST, self.port, timeout=3)
        try:
            connection.request(method, path, body=body, headers=request_headers)
            response = connection.getresponse()
            raw = response.read()
            response_headers = dict(response.getheaders())
            payload = json.loads(raw) if response.getheader("Content-Type", "").startswith("application/json") else raw.decode("utf-8")
            return response.status, payload, response_headers
        finally:
            connection.close()

    def raw(self, headers, body=b"", method="POST", path="/api/predict", include_host=True):
        lines = [f"{method} {path} HTTP/1.1"]
        if include_host:
            lines.append(f"Host: 127.0.0.1:{self.port}")
        lines.extend(headers)
        request = ("\r\n".join(lines) + "\r\n\r\n").encode("ascii") + body
        with socket.create_connection((demo.HOST, self.port), timeout=3) as connection:
            connection.sendall(request)
            connection.shutdown(socket.SHUT_WR)
            response = http.client.HTTPResponse(connection)
            response.begin()
            content = response.read()
            return response.status, json.loads(content)

    def test_binds_only_ipv4_loopback_and_starts_without_loading(self):
        self.assertEqual(self.server.server_address[0], "127.0.0.1")
        self.loader.assert_not_called()
        self.predictor.assert_not_called()
        self.assertIsNone(self.manager.describe()["current_model"])

    def test_home_is_chinese_standalone_and_has_fresh_csp_nonces(self):
        status, html, headers = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn('<html lang="zh-CN">', html)
        self.assertIn("未经置信度校准", html)
        self.assertIn("小规模合成", html)
        self.assertIn("MiniMind", html)
        self.assertNotIn("__CSP_NONCE__", html)
        self.assertNotIn('<script src=', html)
        self.assertNotIn('<link rel="stylesheet"', html)
        self.assertIn("nonce-", headers["Content-Security-Policy"])
        nonce = headers["Content-Security-Policy"].split("nonce-", 1)[1].split("'", 1)[0]
        self.assertEqual(html.count(f'nonce="{nonce}"'), 2)
        _, second, _ = self.request("GET", "/")
        self.assertNotEqual(html, second)
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertNotIn("Access-Control-Allow-Origin", headers)
        self.loader.assert_not_called()

    def test_examples_expose_only_four_fields_and_test_rows(self):
        status, payload, _ = self.request("GET", "/api/examples")
        self.assertEqual(status, 200)
        self.assertEqual(set(payload), {"examples"})
        self.assertEqual(len(payload["examples"]), 1)
        row = payload["examples"][0]
        self.assertEqual(set(row), {"id", "topic", "question", "choices"})
        self.assertEqual(set(row["choices"]), set("ABCD"))
        self.assertEqual(row["id"], "test.001")
        self.assertNotIn("PRIVATE", json.dumps(payload))
        self.loader.assert_not_called()
        self.predictor.assert_not_called()

    def test_missing_or_corrupt_test_data_returns_honest_error(self):
        source = self.root / "test.jsonl"
        source.unlink()
        status, payload, _ = self.request("GET", "/api/examples")
        self.assertEqual(status, 503)
        self.assertEqual(set(payload), {"error"})
        source.write_text('{"split": "test", "question": "bad"}\n', encoding="utf-8")
        self.assertEqual(self.request("GET", "/api/examples")[0], 503)
        source.write_text('[]\n', encoding="utf-8")
        self.assertEqual(self.request("GET", "/api/examples")[0], 503)
        self.loader.assert_not_called()

    def test_models_expose_allowlisted_names_and_no_file_paths(self):
        status, payload, _ = self.request("GET", "/api/models")
        self.assertEqual(status, 200)
        self.assertEqual(payload["models"], ["base", "trained"])
        self.assertTrue(payload["weights_available"])
        self.assertIsNone(payload["current_model"])
        self.assertNotIn(str(self.weights), json.dumps(payload))
        self.assertNotIn(str(self.adapter), json.dumps(payload))
        self.loader.assert_not_called()

    def test_predict_passes_only_question_choices_and_real_runtime_parameters(self):
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture(), {"Origin": self.origin})
        self.assertEqual(status, 200)
        self.assertEqual(payload["prediction"], "B")
        self.assertEqual(payload["output"], "B")
        self.assertEqual(payload["latency_ms"], 12.5)
        self.assertEqual(payload["token_count"], 1)
        self.assertGreaterEqual(payload["wall_time_ms"], payload["load_time_ms"])
        self.loader.assert_called_once_with(self.weights.resolve(), None, "cpu", "float32")
        args, kwargs = self.predictor.call_args
        self.assertEqual(set(args[2]), {"question", "choices"})
        self.assertEqual(args[2]["question"], payload_fixture()["question"])
        self.assertEqual(args[3:], ("cpu", "float32"))
        self.assertEqual(kwargs, {"greedy_tokens": 6})

    def test_scores_are_stable_softmax_over_four_candidates(self):
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 200)
        normalized = payload["option_probabilities"]
        self.assertEqual(set(normalized), set("ABCD"))
        self.assertAlmostEqual(sum(normalized.values()), 1.0)
        self.assertAlmostEqual(normalized["B"], 1 / sum(math.exp(-i) for i in range(4)))
        self.assertTrue(all(0 <= value <= 1 for value in normalized.values()))
        self.assertEqual(payload["option_scores"], result_fixture()["option_scores"])

    def test_reuses_current_model_and_reloads_when_switching_back(self):
        for name in ("base", "base", "trained", "trained", "base"):
            with self.subTest(name=name):
                status, result, _ = self.request("POST", "/api/predict", {**payload_fixture(), "model": name})
                self.assertEqual(status, 200)
                self.assertEqual(result["model"], name)
        self.assertEqual(self.loader.call_count, 3)
        self.assertEqual([call.args[1] for call in self.loader.call_args_list], [None, self.adapter.resolve(), None])
        self.assertEqual(self.predictor.call_count, 5)
        self.assertEqual(self.manager.describe()["current_model"], "base")

    def test_unknown_or_path_like_models_never_reach_loader(self):
        for name in ("unknown", str(self.adapter), "../adapter.pt", "base/../trained",
                     "x" * 65, "", None, True, [], {}):
            with self.subTest(name=name):
                status, payload, _ = self.request("POST", "/api/predict", {**payload_fixture(), "model": name})
                self.assertEqual(status, 400)
                self.assertEqual(set(payload), {"error"})
        self.loader.assert_not_called()

    def test_missing_weights_and_adapter_have_no_fabricated_prediction(self):
        self.manager.weights = self.root / "missing.pth"
        self.assertFalse(self.request("GET", "/api/models")[1]["weights_available"])
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 503)
        self.assertIn("权重不存在", payload["error"])
        self.assertEqual(set(payload), {"error"})
        self.manager.weights = self.weights
        self.adapter.unlink()
        status, payload, _ = self.request("POST", "/api/predict", {**payload_fixture(), "model": "trained"})
        self.assertEqual(status, 503)
        self.assertIn("适配器文件不存在", payload["error"])
        self.loader.assert_not_called()
        self.predictor.assert_not_called()

    def test_loading_and_inference_failures_are_explicit_and_retryable(self):
        self.loader.side_effect = RuntimeError("private path /secret/weights.pth")
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 503)
        self.assertIn("模型加载失败", payload["error"])
        self.assertNotIn("/secret", payload["error"])
        self.assertIsNone(self.manager.describe()["current_model"])
        self.predictor.assert_not_called()
        self.loader.side_effect = None
        self.predictor.side_effect = RuntimeError("actual inference failed")
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 503)
        self.assertEqual(set(payload), {"error"})
        self.predictor.side_effect = lambda *args, **kwargs: result_fixture()
        self.assertEqual(self.request("POST", "/api/predict", payload_fixture())[0], 200)

    def test_predictor_input_window_error_is_422(self):
        self.predictor.side_effect = ValueError("Prompt exceeds 512 tokens")
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 422)
        self.assertIn("512", payload["error"])
        self.assertNotIn("prediction", payload)

    def test_predictor_extra_private_fields_are_not_exposed(self):
        result = result_fixture()
        result.update(answer="D", rationale="PRIVATE", weights="PRIVATE_PATH")
        self.predictor.side_effect = None
        self.predictor.return_value = result
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 200)
        self.assertFalse({"answer", "rationale", "weights"} & set(payload))

    def test_invalid_model_output_does_not_create_uniform_or_random_scores(self):
        invalid = []
        for key, value in (("option_scores", {"A": float("nan"), "B": 0, "C": 0, "D": 0}),
                           ("option_scores", {"A": 0}), ("latency_ms", -1),
                           ("prediction", "INVALID"), ("token_count", True),
                           ("output", None), ("generation_prediction", "E")):
            value_result = result_fixture()
            value_result[key] = value
            invalid.append(value_result)
        invalid.append(None)
        for result in invalid:
            with self.subTest(result=result):
                self.predictor.side_effect = None
                self.predictor.return_value = result
                status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
                self.assertEqual(status, 500)
                self.assertEqual(set(payload), {"error"})

    def test_question_and_choice_types_limits_and_control_characters(self):
        for value in ("", "   ", [], {}, 1, None, "x" * (demo.MAX_QUESTION_CHARS + 1), "bad\x00question"):
            with self.subTest(question=repr(value)[:50]):
                payload = payload_fixture()
                payload["question"] = value
                self.assertEqual(self.request("POST", "/api/predict", payload)[0], 400)
        for value in ("", " ", [], {}, 1, None, "x" * (demo.MAX_CHOICE_CHARS + 1), "bad\x01choice"):
            with self.subTest(choice=repr(value)[:50]):
                payload = payload_fixture()
                payload["choices"]["A"] = value
                self.assertEqual(self.request("POST", "/api/predict", payload)[0], 400)
        self.loader.assert_not_called()

    def test_exact_field_length_limits_are_accepted_without_truncation(self):
        payload = payload_fixture()
        payload["question"] = "问" * demo.MAX_QUESTION_CHARS
        payload["choices"]["A"] = "选" * demo.MAX_CHOICE_CHARS
        self.assertEqual(self.request("POST", "/api/predict", payload)[0], 200)
        row = self.predictor.call_args.args[2]
        self.assertEqual(row["question"], payload["question"])
        self.assertEqual(row["choices"]["A"], payload["choices"]["A"])

    def test_exact_schema_rejects_missing_extra_duplicate_or_non_object_choices(self):
        cases = [[], True, "text", {}, {"question": "question"}]
        for key in ("answer", "rationale", "adapter_path", "weights", "id"):
            cases.append({**payload_fixture(), key: "must not be accepted"})
        for choices in ([], "ABCD", None, {"A": "one"},
                        {**payload_fixture()["choices"], "E": "five"},
                        {key: "same" for key in "ABCD"}):
            cases.append({**payload_fixture(), "choices": choices})
        for payload in cases:
            with self.subTest(payload=payload):
                self.assertEqual(self.request("POST", "/api/predict", body=json.dumps(payload).encode())[0], 400)
        self.loader.assert_not_called()

    def test_malformed_json_duplicate_keys_utf8_and_nonfinite_constants(self):
        for body in (b"", b"{", b"null", b"{} trailing", b"\xff",
                     b'{"question":"one","question":"two"}',
                     b'{"choices":{"A":"one","A":"two"}}',
                     b'{"question":NaN}', b'{"question":Infinity}',
                     b'{"model":"base","question":"\\ud800","choices":{"A":"a","B":"b","C":"c","D":"d"}}',
                     b"[" * 1100 + b"0" + b"]" * 1100):
            with self.subTest(body=repr(body)[:70]):
                self.assertEqual(self.request("POST", "/api/predict", body=body)[0], 400)
        self.loader.assert_not_called()

    def test_body_size_checked_before_reading(self):
        status, payload = self.raw([f"Content-Length: {demo.MAX_BODY_BYTES + 1}", "Content-Type: application/json"])
        self.assertEqual(status, 413)
        self.assertEqual(set(payload), {"error"})
        self.loader.assert_not_called()

    def test_missing_malformed_duplicate_lengths_and_incomplete_bodies(self):
        self.assertEqual(self.raw(["Content-Type: application/json"])[0], 411)
        for length in ("-1", "+2", "1.5", "two", "2, 2", "123456789012"):
            with self.subTest(length=length):
                self.assertEqual(self.raw([f"Content-Length: {length}", "Content-Type: application/json"])[0], 400)
        self.assertEqual(self.raw(["Content-Length: 2", "Content-Length: 2", "Content-Type: application/json"], b"{}")[0], 400)
        self.assertEqual(self.raw(["Content-Length: 10", "Content-Type: application/json"], b"{}")[0], 400)
        self.loader.assert_not_called()

    def test_unsupported_media_type_and_transfer_encoding(self):
        for content_type in ("text/plain", "application/x-www-form-urlencoded",
                             "application/json; charset=latin1",
                             "application/json; charset*=utf-8''utf-8"):
            with self.subTest(content_type=content_type):
                status, _, _ = self.request("POST", "/api/predict", payload_fixture(), {"Content-Type": content_type})
                self.assertEqual(status, 415)
        self.assertEqual(self.raw(["Content-Length: 2"], b"{}")[0], 415)
        for header in ("Transfer-Encoding: chunked", "Content-Encoding: gzip"):
            self.assertEqual(self.raw([header, "Content-Length: 2", "Content-Type: application/json"], b"{}")[0], 400)
        self.loader.assert_not_called()

    def test_incomplete_body_that_keeps_connection_open_times_out(self):
        with patch.object(demo, "REQUEST_TIMEOUT", .05):
            status, payload, _ = self.request("POST", "/api/predict", body=b"{}",
                                               headers={"Content-Length": "10"})
        self.assertEqual(status, 408)
        self.assertEqual(set(payload), {"error"})
        self.loader.assert_not_called()

    def test_host_guard_on_html_examples_models_and_prediction(self):
        for host in ("evil.example", f"localhost:{self.port}", "127.0.0.1:1",
                     f"127.0.0.1:{self.port}.evil.example", f"127.0.0.1:{self.port}@evil.example"):
            for path in ("/", "/api/examples", "/api/models"):
                with self.subTest(host=host, path=path):
                    self.assertEqual(self.request("GET", path, headers={"Host": host})[0], 403)
            self.assertEqual(self.request("POST", "/api/predict", payload_fixture(), {"Host": host})[0], 403)
        self.assertEqual(self.raw([], method="GET", path="/", include_host=False)[0], 403)
        self.assertEqual(self.raw([f"Host: 127.0.0.1:{self.port}"], method="GET", path="/")[0], 403)
        self.loader.assert_not_called()

    def test_origin_and_fetch_site_guards(self):
        for origin in ("https://evil.example", "null", "http://127.0.0.1:1",
                       f"http://localhost:{self.port}", self.origin + "/", self.origin + ".evil.example"):
            with self.subTest(origin=origin):
                self.assertEqual(self.request("POST", "/api/predict", payload_fixture(), {"Origin": origin})[0], 403)
                self.assertEqual(self.request("GET", "/api/examples", headers={"Origin": origin})[0], 403)
        for site in ("cross-site", "same-site", "unknown"):
            self.assertEqual(self.request("POST", "/api/predict", payload_fixture(), {"Sec-Fetch-Site": site})[0], 403)
        self.assertEqual(self.raw([f"Origin: {self.origin}", f"Origin: {self.origin}"], method="GET", path="/api/models")[0], 403)
        self.assertEqual(self.request("GET", "/api/models", headers={"Origin": self.origin, "Sec-Fetch-Site": "same-origin"})[0], 200)
        self.loader.assert_not_called()

    def test_no_file_serving_path_traversal_queries_or_unknown_endpoints(self):
        for path in ("/../CONTRACT.md", "/%2e%2e/CONTRACT.md", "/..%5cCONTRACT.md",
                     "/web/index.html", "/data/test.jsonl", "/minimind_lab/demo.py",
                     "/api/examples?split=train", "/api/examples/../../data/train.jsonl",
                     "/api/predict?adapter=anything", "/unknown"):
            with self.subTest(path=path):
                status, payload, _ = self.request("GET", path)
                self.assertEqual(status, 404)
                self.assertEqual(set(payload), {"error"})
                self.assertNotIn("PRIVATE", payload["error"])
        self.loader.assert_not_called()

    def test_method_restrictions_and_no_cors_preflight(self):
        self.assertEqual(self.request("GET", "/api/predict")[0], 405)
        for method, path in (("POST", "/"), ("POST", "/api/examples"),
                             ("PUT", "/api/predict"), ("OPTIONS", "/api/predict")):
            with self.subTest(method=method, path=path):
                status, payload, headers = self.request(method, path)
                self.assertEqual(status, 405)
                self.assertEqual(set(payload), {"error"})
                self.assertNotIn("Access-Control-Allow-Origin", headers)
        self.loader.assert_not_called()

    def test_optional_predictor_timing_fields_can_be_absent(self):
        result = result_fixture()
        result.pop("generation_latency_ms")
        result.pop("prompt_tokens")
        self.predictor.side_effect = None
        self.predictor.return_value = result
        status, payload, _ = self.request("POST", "/api/predict", payload_fixture())
        self.assertEqual(status, 200)
        self.assertNotIn("generation_latency_ms", payload)
        self.assertNotIn("prompt_tokens", payload)


class ManagerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.weights, self.adapter = self.root / "weights.pth", self.root / "adapter.pt"
        self.weights.write_bytes(b"fixture")
        self.adapter.write_bytes(b"fixture")
        self.row = {key: value for key, value in payload_fixture().items() if key != "model"}

    def tearDown(self):
        self.temporary.cleanup()

    def test_old_model_and_tokenizer_are_collected_before_new_loader_runs(self):
        references = []

        def loader(*args):
            self.assertTrue(all(reference() is None for reference in references))
            model, tokenizer = FakeModel(), FakeModel()
            references.extend([weakref.ref(model), weakref.ref(tokenizer)])
            return model, tokenizer

        manager = demo.ModelManager(self.weights, {"trained": self.adapter}, "cpu", "float32",
                                     loader=loader, predictor=lambda *args, **kwargs: result_fixture())
        try:
            manager.predict("base", self.row)
            self.assertTrue(all(reference() is not None for reference in references))
            manager.predict("trained", self.row)
            self.assertTrue(all(reference() is None for reference in references[:2]))
            self.assertTrue(all(reference() is not None for reference in references[2:]))
        finally:
            manager.close()
        gc.collect()
        self.assertTrue(all(reference() is None for reference in references))

    def test_concurrent_load_switch_and_prediction_are_serialized(self):
        live = []
        active = 0
        maximum_active = 0
        loaded = []

        def loader(weights, adapter, device, dtype):
            self.assertEqual(active, 0)
            self.assertTrue(all(reference() is None for reference in live))
            model = FakeModel()
            model.name = "trained" if adapter else "base"
            live.append(weakref.ref(model))
            loaded.append(model.name)
            time.sleep(.005)
            return model, object()

        def predictor(model, tokenizer, row, device, dtype, greedy_tokens):
            nonlocal active, maximum_active
            active += 1
            maximum_active = max(active, maximum_active)
            self.assertEqual(model.name, row["question"])
            time.sleep(.01)
            active -= 1
            return result_fixture()

        manager = demo.ModelManager(self.weights, {"trained": self.adapter}, "cpu", "float32",
                                     loader=loader, predictor=predictor)
        try:
            names = ["base", "trained", "base", "trained", "trained", "base"]
            with ThreadPoolExecutor(max_workers=6) as pool:
                futures = [pool.submit(manager.predict, name, {**self.row, "question": name}) for name in names]
                self.assertEqual([future.result(timeout=5)["model"] for future in futures], names)
            self.assertEqual(maximum_active, 1)
            self.assertGreaterEqual(len(loaded), 2)
        finally:
            manager.close()

    def test_cuda_cache_release_uses_only_an_already_imported_runtime(self):
        cuda = SimpleNamespace(is_initialized=lambda: True, empty_cache=Mock())
        manager = demo.ModelManager(self.weights, device="cuda", loader=lambda *args: (FakeModel(), object()),
                                     predictor=lambda *args, **kwargs: result_fixture())
        with patch.dict(sys.modules, {"torch": SimpleNamespace(cuda=cuda)}):
            manager.predict("base", self.row)
            before_close = cuda.empty_cache.call_count
            manager.close()
            self.assertEqual(cuda.empty_cache.call_count, before_close + 1)

    def test_close_is_idempotent_and_prevents_loading_a_queued_request(self):
        loader = Mock(return_value=(FakeModel(), object()))
        manager = demo.ModelManager(self.weights, device="cpu", loader=loader,
                                     predictor=lambda *args, **kwargs: result_fixture())
        manager.close()
        manager.close()
        with self.assertRaises(demo.DemoError) as raised:
            manager.predict("base", self.row)
        self.assertEqual(raised.exception.status, 503)
        loader.assert_not_called()

    def test_failed_switch_does_not_keep_old_model_or_cache_a_broken_one(self):
        references = []

        def loader(weights, adapter, *args):
            if adapter:
                self.assertIsNone(references[0]())
                raise RuntimeError("failed adapter")
            model = FakeModel()
            references.append(weakref.ref(model))
            return model, object()

        manager = demo.ModelManager(self.weights, {"trained": self.adapter}, "cpu",
                                     loader=loader, predictor=lambda *args, **kwargs: result_fixture())
        with patch.object(demo, "LOG"):
            try:
                manager.predict("base", self.row)
                with self.assertRaises(demo.DemoError) as raised:
                    manager.predict("trained", self.row)
                self.assertEqual(raised.exception.status, 503)
                self.assertIsNone(manager.describe()["current_model"])
                self.assertIsNone(references[0]())
            finally:
                manager.close()


class CLITests(unittest.TestCase):
    def test_adapter_allowlist_splits_windows_paths_once_and_rejects_ambiguity(self):
        result = demo.parse_adapters(["one=C:/models/adapter.pt", "two=C:/models/a=b.pt"])
        self.assertEqual(set(result), {"one", "two"})
        self.assertTrue(str(result["two"]).endswith("a=b.pt"))
        for specifications in (["base=a.pt"], ["missing-equals"], ["=empty.pt"], ["name="],
                               ["../name=a.pt"], ["with space=a.pt"], ["-bad=a.pt"],
                               ["a=a.pt", "a=b.pt"], ["x" * 65 + "=a.pt"]):
            with self.subTest(specifications=specifications), self.assertRaises(ValueError):
                demo.parse_adapters(specifications)

    def test_cli_defaults_and_repeatable_adapters(self):
        server = Mock()
        server.server_address = ("127.0.0.1", 8765)
        server.serve_forever.side_effect = KeyboardInterrupt
        with patch.object(demo, "create_server", return_value=server) as create, contextlib.redirect_stdout(io.StringIO()):
            demo.main(["--weights", "model.pth", "--adapter", "one=one.pt", "--adapter", "two=two.pt"])
        args, kwargs = create.call_args
        self.assertEqual(args, ("model.pth",))
        self.assertEqual(kwargs["device"], "cuda")
        self.assertEqual(kwargs["dtype"], "bfloat16")
        self.assertEqual(kwargs["port"], 8765)
        self.assertEqual(kwargs["data"], "data")
        self.assertEqual(set(kwargs["adapters"]), {"one", "two"})
        self.assertNotIn("host", kwargs)
        server.server_close.assert_called_once()

    def test_cli_requires_explicit_weights_has_no_host_override_and_validates_port(self):
        for arguments in ([], ["--weights", "x", "--host", "0.0.0.0"],
                          ["--weights", "x", "--port", "-1"],
                          ["--weights", "x", "--port", "65536"],
                          ["--weights", "x", "--adapter", "base=bad.pt"]):
            with self.subTest(arguments=arguments), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
                demo.main(arguments)
            self.assertEqual(raised.exception.code, 2)

    def test_import_cli_help_and_missing_weights_work_without_torch_or_site_packages(self):
        script = """
import http.client
import json
import sys
import threading
from minimind_lab import demo
assert not any(name == 'torch' or name.startswith('torch.') for name in sys.modules)
class DenyModelDependencies:
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'torch', 'transformers'}:
            raise AssertionError('HTTP demo imported a model dependency')
sys.meta_path.insert(0, DenyModelDependencies())
server = demo.create_server('NONEXISTENT_TEST_WEIGHTS.pth', port=0)
thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=.01), daemon=True)
thread.start()
try:
    connection = http.client.HTTPConnection('127.0.0.1', server.server_address[1], timeout=3)
    body = json.dumps({'model':'base','question':'q','choices':dict(zip('ABCD','abcd'))})
    connection.request('POST', '/api/predict', body, {'Content-Type':'application/json'})
    response = connection.getresponse()
    assert response.status == 503
    assert set(json.loads(response.read())) == {'error'}
    connection.close()
    assert 'minimind_lab.evaluate' not in sys.modules
    assert 'torch' not in sys.modules
finally:
    server.shutdown()
    server.server_close()
    thread.join(timeout=3)
"""
        root = Path(demo.__file__).resolve().parents[1]
        process = subprocess.run([sys.executable, "-B", "-S", "-X", "utf8", "-c", script], cwd=root,
                                 capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=15)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        help_result = subprocess.run([sys.executable, "-B", "-S", "-X", "utf8", "-m", "minimind_lab.demo", "--help"],
                                     cwd=root, capture_output=True, timeout=10)
        self.assertEqual(help_result.returncode, 0, help_result.stderr.decode(errors="replace"))
        self.assertIn(b"--weights", help_result.stdout)
        self.assertIn(b"--adapter", help_result.stdout)


if __name__ == "__main__":
    unittest.main()
