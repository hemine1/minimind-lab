"use strict";

const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const html = readFileSync(path.join(__dirname, "../../web/assistant.html"), "utf8");
const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)];
assert.equal(scripts.length, 1, "Run the complete inline workbench script");
const source = scripts[0][1];
const flush = () => new Promise(resolve => setImmediate(resolve));
const timeoutMessage = /浏览器超时不代表后台计算已取消/;

function deferred() {
  let resolve, reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return { promise, resolve, reject };
}

function createClock() {
  let now = 0, sequence = 0;
  const jobs = new Map();
  const schedule = (callback, delay, interval = false) => {
    const id = ++sequence;
    jobs.set(id, { callback, at: now + delay, interval, delay });
    return id;
  };
  return {
    setTimeout: (callback, delay) => schedule(callback, delay),
    setInterval: (callback, delay) => schedule(callback, delay, true),
    clearTimeout: id => jobs.delete(id),
    clearInterval: id => jobs.delete(id),
    get now() { return now; },
    get size() { return jobs.size; },
    tick(ms) {
      const target = now + ms;
      while (true) {
        const next = [...jobs].filter(([, job]) => job.at <= target)
          .sort((a, b) => a[1].at - b[1].at)[0];
        if (!next) break;
        const [id, job] = next;
        now = job.at;
        if (job.interval) job.at += job.delay; else jobs.delete(id);
        job.callback();
      }
      now = target;
    },
  };
}

// Only the DOM operations used by the inline script are implemented here.
// Events execute the registered page handlers, including their async work.
class StubElement {
  constructor(tag, attributes = {}) {
    this.tagName = tag.toUpperCase();
    this.attributes = new Map(Object.entries(attributes));
    this.value = attributes.value ?? "";
    this.disabled = Object.hasOwn(attributes, "disabled");
    this.hidden = Object.hasOwn(attributes, "hidden");
    this.textContent = "";
    this.className = attributes.class ?? "";
    this.children = [];
    this.listeners = new Map();
    this.classList = { toggle: (name, force) => {
      const classes = new Set(this.className.split(/\s+/).filter(Boolean));
      if (force) classes.add(name); else classes.delete(name);
      this.className = [...classes].join(" ");
    } };
  }
  get firstElementChild() { return this.children[0] ?? null; }
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) {
    this.children = [...nodes];
    if (this.tagName === "SELECT") this.value = nodes[0]?.value ?? "";
  }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  getAttribute(name) { return this.attributes.get(name) ?? null; }
  removeAttribute(name) { this.attributes.delete(name); }
  focus() {}
  addEventListener(type, listener) {
    if (!this.listeners.has(type)) this.listeners.set(type, []);
    this.listeners.get(type).push(listener);
  }
  dispatch(type) {
    const event = { preventDefault() {} };
    return Promise.all((this.listeners.get(type) ?? []).map(listener => listener(event)));
  }
}

function createDocument() {
  const nodes = new Map();
  const markup = html.slice(0, scripts[0].index);
  for (const match of markup.matchAll(/<([a-z][\w-]*)\b([^>]*\bid="([^"]+)"[^>]*)>/gi)) {
    const [, tag, raw, id] = match;
    const attributes = Object.fromEntries([...raw.matchAll(/([\w:-]+)(?:="([^"]*)"|='([^']*)')?/g)]
      .map(([, name, double, single]) => [name, double ?? single ?? ""]));
    const node = new StubElement(tag, attributes);
    const rest = markup.slice(match.index + match[0].length);
    if (tag === "textarea") node.value = rest.split("</textarea>")[0];
    if (tag === "select") node.value = rest.match(/<option\b[^>]*value="([^"]*)"/)?.[1] ?? "";
    nodes.set(id, node);
  }
  const get = id => {
    assert.ok(nodes.has(id), `Missing actual page element ${id}`);
    return nodes.get(id);
  };
  return { getElementById: get, createElement: tag => new StubElement(tag) };
}

function jsonResponse(data, status = 200) {
  return { ok: status >= 200 && status < 300, status, json: async () => data };
}

function defaultFetch(url) {
  if (url === "/api/models") return jsonResponse({
    models: ["base"], current_model: "base", weights_available: true, device: "cpu", dtype: "float32",
  });
  if (url === "/api/examples") return jsonResponse({ examples: [] });
  throw new Error(`Unexpected fetch ${url}`);
}

function createWorkbench(fetchImpl, protocol = "http:") {
  const document = createDocument(), clock = createClock(), calls = [];
  const context = vm.createContext({
    document, location: { protocol }, AbortController,
    performance: { now: () => clock.now },
    setTimeout: clock.setTimeout, clearTimeout: clock.clearTimeout,
    setInterval: clock.setInterval, clearInterval: clock.clearInterval,
    fetch(url, options) {
      calls.push({ url, options });
      const result = fetchImpl?.(url, options);
      return result === undefined ? defaultFetch(url) : result;
    },
  });
  // Keep automatic initialize() and all listener registration intact.
  vm.runInContext(source, context, { filename: "web/assistant.html" });
  return {
    clock, calls, node: document.getElementById,
    api: vm.runInContext("({ request, initialize, parseReferences, renderTool })", context),
    state: () => vm.runInContext("({ initializing, modelReady, modelBusy, toolBusy })", context),
  };
}

function toolResponse(payload) {
  const order = [];
  const steps = payload.references.map((page, offset) => {
    const hit = order.includes(page);
    let evicted = null;
    if (!hit) {
      if (order.length === payload.frame_count) evicted = order.shift();
      order.push(page);
    } else if (payload.algorithm === "LRU") {
      order.splice(order.indexOf(page), 1); order.push(page);
    }
    return { index: offset + 1, page, hit, evicted, resident_pages: [...order].sort((a, b) => a - b), policy_order: [...order] };
  });
  const faults = steps.filter(step => !step.hit).length;
  return { ...payload, mode: "verified-tool", faults, hits: steps.length - faults, steps,
    explanation: "Deterministic tool fixture", verification: { passed: true, steps_checked: steps.length } };
}

function fillTool(app, frames = "1", references = "0", algorithm = "FIFO") {
  app.node("frame-count").value = frames;
  app.node("references").value = references;
  app.node("algorithm").value = algorithm;
}

function fillModel(app) {
  app.node("question").value = "测试题目";
  for (const key of ["A", "B", "C", "D"]) app.node("choice-" + key).value = "选项 " + key;
}

function assertIdle(app, kind) {
  const model = kind === "model", button = model ? "predict-button" : "tool-button";
  assert.equal(app.state()[model ? "modelBusy" : "toolBusy"], false);
  assert.equal(app.node(model ? "model-fields" : "tool-fields").disabled, false);
  assert.equal(app.node(button).getAttribute("aria-busy"), "false");
  assert.equal(app.node(kind + "-result-card").getAttribute("aria-busy"), "false");
  assert.equal(app.clock.size, 0, "Request deadlines and progress intervals must be cleared");
  if (model) {
    assert.equal(app.node(button).disabled, false);
    assert.equal(app.node("reload").disabled, false);
  }
}

test("request sends GET/POST with independent AbortSignals and clears successful timers", async () => {
  const app = createWorkbench(url => url === "/probe" ? jsonResponse({ value: 1 }) : undefined);
  await flush();
  await app.api.request("/probe");
  await app.api.request("/probe", { page: 0 });
  const [get, post] = app.calls.filter(call => call.url === "/probe").map(call => call.options);
  assert.equal(get.method, "GET");
  assert.equal(Object.hasOwn(get, "body"), false);
  assert.equal(post.method, "POST");
  assert.deepEqual(JSON.parse(post.body), { page: 0 });
  assert.equal(post.headers["Content-Type"], "application/json");
  for (const options of [get, post]) {
    assert.ok(options.signal instanceof AbortSignal);
    assert.equal(options.signal.aborted, false);
    assert.equal(options.credentials, "same-origin");
    assert.equal(options.cache, "no-store");
    assert.equal(options.headers.Accept, "application/json");
  }
  assert.notEqual(get.signal, post.signal);
  assert.equal(app.clock.size, 0);
  app.clock.tick(120000);
  assert.equal(get.signal.aborted, false);
  assert.equal(post.signal.aborted, false);
});

test("a pending fetch remains pending before the deadline and can finish normally", async () => {
  const pending = deferred();
  const app = createWorkbench(url => url === "/probe" ? pending.promise : undefined);
  await flush();
  let settled = false;
  const result = app.api.request("/probe", undefined, { timeoutMs: 25 });
  result.then(() => { settled = true; });
  app.clock.tick(24); await flush();
  assert.equal(settled, false);
  assert.equal(app.clock.size, 1);
  assert.equal(app.calls.at(-1).options.signal.aborted, false);
  pending.resolve(jsonResponse({ ready: true }));
  assert.equal((await result).ready, true);
  assert.equal(app.clock.size, 0);
});

test("custom timeout aborts fetch and retains the backend cancellation warning", async () => {
  let aborts = 0;
  const app = createWorkbench((url, options) => {
    if (url !== "/probe") return;
    return new Promise((resolve, reject) => options.signal.addEventListener("abort", () => {
      aborts++; reject(new DOMException("Aborted", "AbortError"));
    }, { once: true }));
  });
  await flush();
  const rejected = assert.rejects(app.api.request("/probe", {}, { timeoutMs: 25 }), timeoutMessage);
  app.clock.tick(25); await rejected;
  assert.equal(aborts, 1);
  assert.equal(app.calls.at(-1).options.signal.aborted, true);
  assert.equal(app.clock.size, 0);
});

test("the same deadline includes JSON reading even when json ignores abort", async () => {
  const body = deferred();
  let reading = false;
  const app = createWorkbench(url => url === "/probe" ? {
    ok: true, json() { reading = true; return body.promise; },
  } : undefined);
  await flush();
  const rejected = assert.rejects(app.api.request("/probe", undefined, { timeoutMs: 25 }), timeoutMessage);
  await flush();
  assert.equal(reading, true);
  app.clock.tick(24);
  assert.equal(app.calls.at(-1).options.signal.aborted, false);
  app.clock.tick(1); await rejected;
  assert.equal(app.calls.at(-1).options.signal.aborted, true);
  assert.equal(app.clock.size, 0);
  body.resolve({ late: true }); await flush();
  assert.equal(app.clock.size, 0);
});

test("JSON completion before the deadline clears the timer without aborting", async () => {
  const body = deferred();
  const app = createWorkbench(url => url === "/probe" ? { ok: true, json: () => body.promise } : undefined);
  await flush();
  const result = app.api.request("/probe", undefined, { timeoutMs: 25 });
  await flush(); app.clock.tick(24);
  body.resolve({ ready: true });
  assert.equal((await result).ready, true);
  assert.equal(app.clock.size, 0);
  app.clock.tick(1);
  assert.equal(app.calls.at(-1).options.signal.aborted, false);
});

for (const [name, respond, error] of [
  ["network rejection", () => Promise.reject(new Error("offline")), /无法连接本地服务/],
  ["synchronous fetch error", () => { throw new Error("offline"); }, /无法连接本地服务/],
  ["invalid JSON", () => ({ ok: true, json: async () => { throw new SyntaxError(); } }), /不是有效 JSON/],
  ["HTTP error message", () => jsonResponse({ error: "稍后重试" }, 503), /稍后重试/],
  ["HTTP fallback", () => jsonResponse({}, 500), /HTTP 500/],
  ["array data", () => jsonResponse([]), /数据结构有误/],
  ["null data", () => jsonResponse(null), /数据结构有误/],
]) {
  test(`request clears its deadline after ${name}`, async () => {
    const app = createWorkbench(url => url === "/probe" ? respond() : undefined);
    await flush();
    await assert.rejects(app.api.request("/probe"), error);
    assert.equal(app.clock.size, 0);
    app.clock.tick(120000);
    assert.equal(app.calls.at(-1).options.signal.aborted, false);
  });
}

test("file URL failure does not fetch and initialization remains retryable", async () => {
  const app = createWorkbench(undefined, "file:");
  await flush();
  await assert.rejects(app.api.request("/probe"), /HTTP 地址/);
  assert.equal(app.calls.length, 0);
  assert.equal(app.clock.size, 0);
  assert.equal(app.state().initializing, false);
  assert.equal(app.node("reload").disabled, false);
});

for (const stalled of ["/api/models", "/api/examples", "both"]) {
  test(`initialization recovers from pending ${stalled} and reconnect succeeds`, async () => {
    let hang = true;
    const app = createWorkbench(url => hang && (stalled === "both" || url === stalled) ? new Promise(() => {}) : undefined);
    await flush();
    assert.equal(app.state().initializing, true);
    assert.equal(app.node("reload").disabled, true);
    assert.equal(app.node("predict-button").disabled, true);
    await app.api.initialize();
    assert.equal(app.calls.length, 2, "Ignore duplicate initialization while pending");
    app.clock.tick(9999); await flush();
    assert.equal(app.state().initializing, true);
    app.clock.tick(1); await flush();
    assert.equal(app.state().initializing, false);
    assert.equal(app.node("reload").disabled, false);
    assert.equal(app.node("predict-button").disabled, stalled !== "/api/examples");
    assert.equal(app.clock.size, 0);
    const errorNode = stalled === "/api/examples" ? "source-note" : "setup-error";
    assert.match(app.node(errorNode).textContent, timeoutMessage);
    for (const call of app.calls.filter(call => stalled === "both" || call.url === stalled)) {
      assert.equal(call.options.signal.aborted, true);
    }
    hang = false;
    await app.node("reload").dispatch("click");
    assert.equal(app.calls.length, 4);
    assert.equal(app.state().initializing, false);
    assert.equal(app.state().modelReady, true);
    assert.equal(app.node("predict-button").disabled, false);
    assert.equal(app.node("reload").disabled, false);
    assert.equal(app.node("setup-error").hidden, true);
    assert.equal(app.clock.size, 0);
  });
}

test("initialization finally releases its guard after an unexpected rendering exception", async () => {
  const app = createWorkbench(); await flush();
  const example = app.node("example"), replace = example.replaceChildren;
  example.replaceChildren = () => { throw new Error("DOM stub failure"); };
  await assert.rejects(app.api.initialize(), /DOM stub failure/);
  assert.equal(app.state().initializing, false);
  assert.equal(app.node("reload").disabled, false);
  assert.equal(app.clock.size, 0);
  example.replaceChildren = replace;
  await app.node("reload").dispatch("click");
  assert.equal(app.state().modelReady, true);
  assert.equal(app.node("predict-button").disabled, false);
});

test("tool timeout restores busy controls, rejects duplicate submits and permits retry", async () => {
  const pending = deferred();
  let hang = true;
  const app = createWorkbench((url, options) => url === "/api/tool/paging"
    ? hang ? pending.promise : jsonResponse(toolResponse(JSON.parse(options.body))) : undefined);
  await flush(); fillTool(app);
  const submit = app.node("tool-form").dispatch("submit");
  assert.equal(app.state().toolBusy, true);
  assert.equal(app.node("tool-fields").disabled, true);
  assert.equal(app.node("tool-button").getAttribute("aria-busy"), "true");
  await app.node("tool-form").dispatch("submit");
  assert.equal(app.calls.filter(call => call.url === "/api/tool/paging").length, 1);
  app.clock.tick(9999); await flush();
  assert.equal(app.state().toolBusy, true);
  app.clock.tick(1); await submit;
  assertIdle(app, "tool");
  assert.equal(app.calls.at(-1).options.signal.aborted, true);
  assert.match(app.node("tool-error").textContent, timeoutMessage);
  assert.equal(app.node("tool-error").hidden, false);
  assert.equal(app.node("tool-result").hidden, true);
  hang = false; await app.node("tool-form").dispatch("submit");
  assertIdle(app, "tool");
  assert.equal(app.node("tool-error").hidden, true);
  assert.equal(app.node("tool-result").hidden, false);
  assert.equal(app.node("trace-card").hidden, false);
  assert.equal(app.node("faults").textContent, "1");
  pending.resolve(jsonResponse({ mode: "model" })); await flush();
  assert.equal(app.node("tool-result").hidden, false, "Late timed-out response cannot overwrite a successful retry");
  assert.equal(app.node("tool-error").hidden, true);
});

test("model cold start gets 120 seconds, then releases busy controls and retries", async () => {
  let hang = true;
  const app = createWorkbench(url => url === "/api/predict" ? hang ? new Promise(() => {}) : jsonResponse({
    prediction: "A", output: "A", option_probabilities: { A: .25, B: .25, C: .25, D: .25 },
    generation_prediction: "A",
  }) : undefined);
  await flush(); fillModel(app);
  const submit = app.node("predict-form").dispatch("submit");
  assert.equal(app.state().modelBusy, true);
  assert.equal(app.node("model-fields").disabled, true);
  assert.equal(app.node("reload").disabled, true);
  assert.equal(app.node("predict-button").disabled, true);
  await app.node("predict-form").dispatch("submit");
  await app.api.initialize();
  assert.equal(app.calls.length, 3, "Duplicate model calls and initialization are blocked while busy");
  app.clock.tick(10000); await flush();
  assert.equal(app.state().modelBusy, true);
  assert.equal(app.calls.at(-1).options.signal.aborted, false);
  app.clock.tick(109999); await flush();
  assert.equal(app.state().modelBusy, true);
  app.clock.tick(1); await submit;
  assertIdle(app, "model");
  assert.equal(app.calls.at(-1).options.signal.aborted, true);
  assert.match(app.node("predict-error").textContent, timeoutMessage);
  assert.equal(app.node("model-result").hidden, true);
  hang = false; await app.node("predict-form").dispatch("submit");
  assertIdle(app, "model");
  assert.equal(app.node("predict-error").hidden, true);
  assert.equal(app.node("model-result").hidden, false);
  assert.equal(app.node("candidate-letter").textContent, "A");
});

for (const kind of ["model", "tool"]) {
  for (const failure of ["HTTP", "JSON"]) {
    test(`${kind} ${failure} failure releases busy state`, async () => {
      const endpoint = kind === "model" ? "/api/predict" : "/api/tool/paging";
      const app = createWorkbench(url => {
        if (url !== endpoint) return;
        return failure === "HTTP" ? jsonResponse({ error: "测试服务错误" }, 503)
          : { ok: true, json: async () => { throw new SyntaxError(); } };
      });
      await flush();
      if (kind === "model") fillModel(app); else fillTool(app);
      await app.node(kind === "model" ? "predict-form" : "tool-form").dispatch("submit");
      assertIdle(app, kind);
      assert.equal(app.node(kind === "model" ? "predict-error" : "tool-error").hidden, false);
      assert.equal(app.node(kind + "-result").hidden, true);
    });
  }
}

for (const [name, mutate] of [
  ["missing mode", data => { delete data.mode; }],
  ["model mode", data => { data.mode = "model"; }],
  ["missing verification", data => { delete data.verification; }],
  ["null verification", data => { data.verification = null; }],
  ["missing passed", data => { delete data.verification.passed; }],
  ["failed verification", data => { data.verification.passed = false; }],
  ["string passed", data => { data.verification.passed = "true"; }],
  ["numeric passed", data => { data.verification.passed = 1; }],
  ["missing steps_checked", data => { delete data.verification.steps_checked; }],
  ["zero steps_checked", data => { data.verification.steps_checked = 0; }],
  ["too many steps_checked", data => { data.verification.steps_checked++; }],
  ["string steps_checked", data => { data.verification.steps_checked = "1"; }],
  ["incomplete steps", data => { data.steps = []; }],
]) {
  test(`tool refuses ${name} before displaying results and can retry`, async () => {
    let invalid = true;
    const app = createWorkbench((url, options) => {
      if (url !== "/api/tool/paging") return;
      const data = toolResponse(JSON.parse(options.body));
      if (invalid) mutate(data);
      return jsonResponse(data);
    });
    await flush(); fillTool(app);
    await app.node("tool-form").dispatch("submit");
    assertIdle(app, "tool");
    assert.equal(app.node("tool-result").hidden, true);
    assert.equal(app.node("trace-card").hidden, true);
    assert.equal(app.node("trace-body").children.length, 0);
    assert.equal(app.node("tool-error").hidden, false);
    assert.match(app.node("tool-error").textContent, /未展示/);
    invalid = false;
    await app.node("tool-form").dispatch("submit");
    assertIdle(app, "tool");
    assert.equal(app.node("tool-result").hidden, false);
    assert.equal(app.node("tool-error").hidden, true);
  });
}

test("reference parser executes with mixed supported delimiters and exact page limits", async () => {
  const app = createWorkbench(); await flush();
  assert.deepEqual(Array.from(app.api.parseReferences(" 0，1\n1000000 \t2 ")), [0, 1, 1000000, 2]);
  assert.equal(app.api.parseReferences(Array(256).fill("0").join(",")).length, 256);
  assert.throws(() => app.api.parseReferences(Array(257).fill("0").join(",")), /256/);
  assert.throws(() => app.api.parseReferences("1000001"), /0–1000000/);
  assert.equal(app.node("frame-count").getAttribute("min"), "1");
  assert.equal(app.node("frame-count").getAttribute("max"), "32");
  assert.equal(app.node("references").getAttribute("aria-describedby"), "references-help");
});

for (const [frames, references, algorithm] of [
  ["1", "0", "FIFO"],
  ["32", Array(256).fill("1000000").join(","), "LRU"],
]) {
  test(`tool submits inclusive limits with ${frames} frames and ${algorithm}`, async () => {
    const app = createWorkbench((url, options) => url === "/api/tool/paging"
      ? jsonResponse(toolResponse(JSON.parse(options.body))) : undefined);
    await flush(); fillTool(app, frames, references, algorithm);
    await app.node("tool-form").dispatch("submit");
    const calls = app.calls.filter(call => call.url === "/api/tool/paging");
    assert.equal(calls.length, 1);
    const payload = JSON.parse(calls[0].options.body);
    assert.equal(payload.frame_count, Number(frames));
    assert.deepEqual(payload.references, references.split(",").map(Number));
    assert.equal(payload.algorithm, algorithm);
    assert.equal(app.node("tool-result").hidden, false);
    assert.equal(app.node("trace-body").children.length, payload.references.length);
    assertIdle(app, "tool");
  });
}

for (const [name, frames, references, algorithm = "FIFO"] of [
  ["frames boundary plus one", "33", "0"],
  ["zero frames", "0", "0"],
  ["negative frames", "-1", "0"],
  ["fractional frames", "1.5", "0"],
  ["empty frames", "", "0"],
  ["references boundary plus one", "1", Array(257).fill("0").join(",")],
  ["page boundary plus one", "1", "1000001"],
  ["empty references", "1", " "],
  ["negative page", "1", "-1"],
  ["fractional page", "1", "0.5"],
  ["unsafe page integer", "1", "9007199254740992"],
  ["empty reference token", "1", "0,,1"],
  ["unsupported algorithm", "1", "0", "OPT"],
]) {
  test(`tool rejects ${name} without fetching`, async () => {
    const app = createWorkbench(); await flush();
    const before = app.calls.length;
    fillTool(app, frames, references, algorithm);
    // Direct event dispatch bypasses native HTML validation so JS must enforce limits.
    await app.node("tool-form").dispatch("submit");
    assert.equal(app.calls.length, before);
    assert.equal(app.node("tool-error").hidden, false);
    assert.ok(app.node("tool-error").textContent.length > 0);
    assert.equal(app.node("tool-result").hidden, true);
    assertIdle(app, "tool");
  });
}
