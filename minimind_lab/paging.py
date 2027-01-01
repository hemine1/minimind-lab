"""Offline FIFO/LRU oracles and a separate, test-only paging challenge.

No model, GPU, or network is used. Resident pages in traces are sorted sets.
Policy order runs from the next eviction candidate to the newest/MRU page.
"""
from __future__ import annotations

from collections import Counter, OrderedDict, deque
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import random
import re

VERSION = "1.0.0"
SEED = 20270101
ALGORITHMS = ("FIFO", "LRU")
LABELS = "ABCD"
FAMILY_COUNT = 60
TOKEN_LIMIT = 384
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "challenges" / "paging"
SOURCE_IDS = ["paging-policy-spec-v1", "paging-independent-reference-v1"]


@dataclass(frozen=True)
class PagingStep:
    index: int
    page: int
    hit: bool
    evicted: int | None
    resident_pages: tuple[int, ...]
    policy_order: tuple[int, ...]


@dataclass(frozen=True)
class PagingResult:
    algorithm: str
    frame_count: int
    references: tuple[int, ...]
    faults: int
    trace: tuple[PagingStep, ...]

    @property
    def hits(self):
        return len(self.references) - self.faults


def _inputs(references, frame_count, algorithm):
    if type(frame_count) is not int or frame_count < 1:
        raise ValueError("frame_count must be a positive integer")
    if not isinstance(algorithm, str) or algorithm.upper() not in ALGORITHMS:
        raise ValueError("algorithm must be FIFO or LRU")
    try:
        refs = tuple(references)
    except TypeError as exc:
        raise ValueError("references must be an iterable of page integers") from exc
    if any(type(page) is not int or page < 0 for page in refs):
        raise ValueError("pages must be nonnegative integers, excluding bool")
    return refs, frame_count, algorithm.upper()


def solve_paging(references, frame_count, algorithm):
    """Solve with a FIFO queue/set or an LRU ordered dictionary.

    Cold loads count as faults. A FIFO hit leaves queue order unchanged.
    An LRU hit moves the page to MRU. Trace snapshots have O(k) storage per
    reference, although the underlying policy updates use O(1) expected work.
    """
    refs, frame_count, algorithm = _inputs(references, frame_count, algorithm)
    queue, present, recent = deque(), set(), OrderedDict()
    trace, faults = [], 0
    for index, page in enumerate(refs, 1):
        evicted = None
        if algorithm == "FIFO":
            hit = page in present
            if not hit:
                if len(queue) == frame_count:
                    evicted = queue.popleft()
                    present.remove(evicted)
                queue.append(page)
                present.add(page)
            order = tuple(queue)
        else:
            hit = page in recent
            if hit:
                recent.move_to_end(page)
            else:
                if len(recent) == frame_count:
                    evicted, _ = recent.popitem(last=False)
                recent[page] = None
            order = tuple(recent)
        faults += not hit
        trace.append(PagingStep(index, page, hit, evicted, tuple(sorted(order)), order))
    return PagingResult(algorithm, frame_count, refs, faults, tuple(trace))


def solve_fifo(references, frame_count):
    return solve_paging(references, frame_count, "FIFO")


def solve_lru(references, frame_count):
    return solve_paging(references, frame_count, "LRU")


def naive_reference(references, frame_count, algorithm):
    """Independent slow reference using insertion times and prefix scans.

    This deliberately uses neither a FIFO queue nor LRU move-to-end updates.
    It shares input validation and result types with the fast solver only.
    """
    refs, frame_count, algorithm = _inputs(references, frame_count, algorithm)
    residents, insertion_times, trace = [], {}, []
    faults = 0
    for offset, page in enumerate(refs):
        hit, evicted = page in residents, None
        if not hit:
            faults += 1
            if len(residents) == frame_count:
                if algorithm == "FIFO":
                    evicted = min(residents, key=lambda value: insertion_times[value])
                else:
                    # The page being accessed is absent, so every victim has
                    # an occurrence in the strictly earlier prefix.
                    evicted = min(residents, key=lambda value: max(
                        i for i in range(offset) if refs[i] == value))
                residents.remove(evicted)
                del insertion_times[evicted]
            residents.append(page)
            insertion_times[page] = offset
        if algorithm == "FIFO":
            order = sorted(residents, key=lambda value: insertion_times[value])
        else:
            order = sorted(residents, key=lambda value: max(
                i for i in range(offset + 1) if refs[i] == value))
        trace.append(PagingStep(offset + 1, page, hit, evicted,
                                tuple(sorted(residents)), tuple(order)))
    return PagingResult(algorithm, frame_count, refs, faults, tuple(trace))


def canonical_references(references):
    """Map each page to its zero-based first-appearance index."""
    refs, _, _ = _inputs(references, 1, "FIFO")
    mapping = {}
    return tuple(mapping.setdefault(page, len(mapping)) for page in refs)


def canonical_family_id(references, frame_count, algorithm=None):
    """Group page-renaming, policy, prompt and option variants together.

    Capacity and the canonical reference pattern define a family. Policy is
    validated when supplied, but deliberately excluded from the identifier.
    """
    refs, frame_count, _ = _inputs(
        references, frame_count, "FIFO" if algorithm is None else algorithm)
    key = json.dumps([frame_count, canonical_references(refs)], separators=(",", ":"))
    return "paging." + hashlib.sha256(key.encode("ascii")).hexdigest()[:20]


def validate_solvers(random_cases=10_000, seed=SEED):
    """Execute full-trace cross-checks and the LRU capacity property."""
    if type(random_cases) is not int or random_cases < 1:
        raise ValueError("random_cases must be a positive integer")
    rng = random.Random(seed)
    comparisons = monotonic_checks = 0
    for case in range(random_cases):
        alphabet = rng.randint(1, 12)
        refs = tuple(rng.randrange(alphabet) for _ in range(rng.randint(0, 32)))
        frames = rng.randint(1, 8)
        for algorithm in ALGORITHMS:
            actual = solve_paging(refs, frames, algorithm)
            expected = naive_reference(refs, frames, algorithm)
            if actual != expected:
                raise AssertionError(f"trace mismatch in random case {case}, {algorithm}")
            comparisons += 1
        previous = solve_lru(refs, 1).faults
        for capacity in range(2, 9):
            current = solve_lru(refs, capacity).faults
            if current > previous:
                raise AssertionError(f"LRU monotonicity failed in random case {case}")
            previous = current
            monotonic_checks += 1
    return {
        "seed": seed, "random_cases": random_cases,
        "reference_length_range": [0, 32], "page_alphabet_size_range": [1, 12],
        "frame_count_range": [1, 8], "full_trace_comparisons": comparisons,
        "full_trace_agreement": True, "lru_monotonicity_sequences": random_cases,
        "lru_capacity_comparisons": monotonic_checks,
        "lru_monotonicity_passed": True, "model_evaluation_performed": False,
    }


def _question(references, frames, algorithm):
    hit_rule = "命中不改变入队顺序" if algorithm == "FIFO" else "命中更新最近使用顺序"
    sequence = ",".join(map(str, references))
    return (f"页框初始为空，共{frames}个页框。按{algorithm}置换（{hit_rule}），"
            f"引用串为[{sequence}]。整个引用串共发生几次缺页？首次装入也计缺页。")


def _option_values(correct, other_policy, lower, upper):
    candidates = [other_policy, correct - 1, correct + 1, correct - 2, correct + 2]
    candidates.extend(range(lower, upper + 1))
    wrong = []
    for value in candidates:
        if lower <= value <= upper and value != correct and value not in wrong:
            wrong.append(value)
        if len(wrong) == 3:
            return [correct, *wrong]
    raise ValueError("not enough distinct plausible fault-count distractors")


def generate_challenge(seed=SEED):
    """Return 120 schema-compatible rows, 60 families and replayable traces.

    Thirty families have two option permutations of the same policy question.
    Thirty have a FIFO/LRU policy pair with separately permuted options.
    Labels are balanced globally and within each algorithm, 15 per letter.
    """
    rng = random.Random(seed)
    rows, families, solutions, seen = [], [], [], set()
    policy_counts = Counter()
    attempts = 0
    while len(families) < FAMILY_COUNT:
        attempts += 1
        if attempts > 100_000:
            raise RuntimeError("unable to generate enough distinct challenge families")
        frames = rng.randint(2, 5)
        alphabet = rng.randint(frames + 1, 7)
        refs = tuple(rng.randrange(alphabet) for _ in range(rng.randint(9, 16)))
        if not frames < len(set(refs)) <= len(refs) - 3:
            continue
        family_id = canonical_family_id(refs, frames)
        if family_id in seen:
            continue
        results = {policy: solve_paging(refs, frames, policy) for policy in ALGORITHMS}
        if any(result.hits < 1 for result in results.values()):
            continue
        index = len(families)
        policies = ("FIFO", "FIFO") if index % 4 == 0 else (
            ("LRU", "LRU") if index % 4 == 1 else ALGORITHMS)
        if policies == ALGORITHMS and results["FIFO"].faults == results["LRU"].faults:
            continue
        seen.add(family_id)
        family = {"family_id": family_id, "frame_count": frames,
                  "references": list(refs),
                  "canonical_references": list(canonical_references(refs)),
                  "variant_kind": "option_permutation" if policies[0] == policies[1]
                  else "algorithm_pair_with_option_permutation", "variants": []}
        for variant, policy in enumerate(policies, 1):
            result = results[policy]
            reference = naive_reference(refs, frames, policy)
            if result != reference:
                raise AssertionError("published challenge disagrees with independent reference")
            other = results["LRU" if policy == "FIFO" else "FIFO"].faults
            values = _option_values(result.faults, other, len(set(refs)), len(refs))
            answer = LABELS[policy_counts[policy] % len(LABELS)]
            policy_counts[policy] += 1
            wrong = values[1:]
            rng.shuffle(wrong)
            iterator = iter(wrong)
            choices = {label: f"{result.faults if label == answer else next(iterator)}次"
                       for label in LABELS}
            row_id = f"{family_id}.v{variant}"
            fault_steps = [step.index for step in result.trace if not step.hit]
            rows.append({
                "id": row_id, "family_id": family_id, "topic": "page_replacement",
                "question": _question(refs, frames, policy),
                "choices": choices, "answer": answer,
                "rationale": f"{policy}逐步模拟的缺页位置为"
                + ",".join(map(str, fault_steps)) + f"，共{result.faults}次；独立朴素实现给出相同轨迹。",
                "source_ids": list(SOURCE_IDS), "split": "test",
            })
            family["variants"].append({"id": row_id, "algorithm": policy})
            solutions.append({"id": row_id, "family_id": family_id,
                              **asdict(result), "independent_reference_agrees": True})
        families.append(family)
    if Counter(row["answer"] for row in rows) != {label: 30 for label in LABELS}:
        raise AssertionError("challenge answers are not balanced")
    return rows, families, solutions


def _json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def _jsonl_bytes(rows):
    return ("".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n"
                    for row in rows)).encode("utf-8")


def _record(payload):
    return {"sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload)}


def sources():
    return {
        "synthetic": True, "ai_authored": True,
        "human_independently_reviewed": False, "network_sources_fetched": False,
        "sources": [
            {"id": SOURCE_IDS[0], "title": "Synthetic FIFO/LRU paging policy specification",
             "kind": "original_algorithm_specification", "path": "README.md",
             "verification_scope": "Cold-start fault counts under the explicitly specified policies.",
             "provenance": "Original generated scenarios, numeric options and explanations."},
            {"id": SOURCE_IDS[1], "title": "Independent naive paging reference",
             "kind": "local_executable_reference", "path": "../../minimind_lab/paging.py",
             "symbol": "naive_reference",
             "verification_scope": "Insertion-time FIFO and history-scan LRU, compared step by step.",
             "limitations": "Independent implementation, not independent human authorship."},
        ],
    }


README = """# 独立分页算法挑战集

此目录是主项目之外的探索性分布偏移压力测试，仅含 test 数据。主数据契约、训练集和主项目范围保持不变。120 道四选一题来自 60 个场景族，FIFO/LRU 各 60 题。每种算法的正确选项 A/B/C/D 各 15 次，全局各 30 次。统计独立单位为场景族。

所有问题明确询问缺页次数，页框初始为空，每次首次装入也算缺页。FIFO 命中不改变装入顺序，满框时淘汰驻留最久的页。LRU 每次命中更新最近访问次序，满框时淘汰最近最久未访问的页。不模拟预取、脏页或物理槽位。编号是非负页号，逗号分隔的每个数代表一次访问。

主求解器用 deque/set 实现 FIFO、OrderedDict 实现 LRU。独立朴素实现通过装入时间选择 FIFO 受害页，通过扫描历史前缀选择 LRU 受害页。trace 的 resident_pages 是排序后的驻留集合，policy_order 从下个淘汰候选到最新/MRU 排列，index 从 1 起。生成的解答与独立实现逐步一致。

family_id 由页框数和首次出现顺序规范化的引用串决定，排除算法及选项顺序，因此页号双射、FIFO/LRU、选项变体归同一族。30 个族提供同题不同选项排列，另 30 个族提供缺页次数不同的 FIFO/LRU 配对及选项排列。每题只有一个正确的数值选项，三个干扰项互不重复，均处于不同页面数至引用串长度的可行计数范围内。

families.json 保存可重放的场景与算法映射，solutions.jsonl 保存每题轨迹及参考计数。sources.json 记录原创合成算法规格及本地可执行参考来源，未抓取网页或复制题库。内容由 AI 编写，未经过独立人工审阅。validation.json 是本次实际执行的算法验证结果，包含固定种子的 10,000 个随机引用串、20,000 次完整轨迹比较及 70,000 次 LRU 页框单调性比较。算法核验结果不能用作模型评测结果。

manifest.json 保存文件、生成器、prompt 渲染器及 tokenizer 哈希，题族与选项统计，以及使用主项目 render_prompt 和相同 chat template 实测的 token 数。每条完整推理前缀须不超过 384 tokens，未进行截断。运行脚本需要项目已有的本地 transformers/tokenizer 依赖，禁止网络下载，未加载模型或使用 GPU。

从项目根目录用项目 Python 运行 `python -B scripts/build_paging_challenge.py` 可重建并重新验证，`python -B scripts/build_paging_challenge.py --audit-only` 可核验已发布产物、源码哈希及逐题参考答案。使用 `python -B -m unittest discover -s tests -p test_paging.py -v` 运行测试。默认写入此目录，可用 --output-dir 指向独立副本。

训练、checkpoint 选择和 prompt 调整均不得使用此集。主程序可分别评估封存的基座与最佳 adapter，结果单独标为探索性压力测试，并按 family 做配对统计。不能据此重选模型或宣称主模型已经在这些题上训练。生成器没有读取模型输出，也没有运行任何模型训练或评测。

该集的分布变化来自新生成的定量轨迹题与成对变体，其难度和模型性能尚未测量。场景在本挑战内部按规范化引用串去重，不能证明官方预训练语料从未出现过等价序列。main_overlap.json 记录构建时主数据快照的 ID、题干及可识别数值分页场景重叠检查。数字场景识别只覆盖显式数字页框数与引用串，无法证明全部自然语言题的语义独立性。若主数据后续改变，正式评估前应重新检查。选项变体与算法配对相关，120 行不能作为 120 个独立样本。
"""


def _token_evidence(rows, tokenizer):
    from .data import render_prompt
    counts = {}
    for row in rows:
        prompt = render_prompt(row)
        prefix = tokenizer.apply_chat_template(
            [{"role": "user", "content": prompt}],
            tokenize=False, add_generation_prompt=True,
        )
        raw_tokens = len(tokenizer.encode(prompt, add_special_tokens=False))
        chat_tokens = len(tokenizer.encode(prefix, add_special_tokens=False))
        if chat_tokens > TOKEN_LIMIT:
            raise ValueError(f"{row['id']} exceeds {TOKEN_LIMIT} prompt tokens ({chat_tokens})")
        counts[row["id"]] = {"rendered_prompt": raw_tokens, "chat_prefix": chat_tokens}
    return {"limit": TOKEN_LIMIT, "all_within_limit": True,
            "min_chat_prefix": min(item["chat_prefix"] for item in counts.values()),
            "max_chat_prefix": max(item["chat_prefix"] for item in counts.values()),
            "row_counts": counts}


def _code_records():
    paths = ("minimind_lab/paging.py", "scripts/build_paging_challenge.py",
             "minimind_lab/data.py")
    return {name: _record((ROOT / name).read_bytes()) for name in paths}


def _main_overlap_snapshot(rows, families, main_data_dir):
    """Check the available main snapshot without editing or importing its catalog.

    Numeric extraction intentionally recognizes only explicit decimal capacities
    and page-reference sequences. Unrecognized conceptual questions are counted
    rather than presented as semantically verified independent scenarios.
    """
    inputs, main_rows = {}, []
    for name in ("families.json", "train.jsonl", "validation.jsonl", "test.jsonl"):
        path = Path(main_data_dir) / name
        if not path.is_file():
            continue
        payload = path.read_bytes()
        inputs[name] = _record(payload)
        if name == "families.json":
            catalog = json.loads(payload)
            main_rows.extend(catalog["families"])
        else:
            main_rows.extend(json.loads(line) for line in payload.decode("utf-8").splitlines()
                             if line.strip())
    ids = {row["id"] for row in main_rows if "id" in row}
    questions = {row["question"].strip() for row in main_rows}
    paging_questions = {row["question"] for row in main_rows
                        if row.get("topic") == "page_replacement"}
    numeric_families = set()
    unrecognized = 0
    for question in paging_questions:
        frames = re.search(r"(?<![0-9])([1-9][0-9]*)个页框", question)
        sequence = re.search(
            r"(?:引用串|访问页号序列|访问顺序|页号序列|序列|顺序)"
            r"(?:为|是)?[：:\s\[]*([0-9]+(?:[、,，\s]+[0-9]+)+)", question)
        if frames is None or sequence is None:
            unrecognized += 1
            continue
        refs = [int(number) for number in re.findall(r"[0-9]+", sequence.group(1))]
        numeric_families.add(canonical_family_id(refs, int(frames.group(1))))
    overlap = {
        "exact_row_id_overlap": len(ids & {row["id"] for row in rows}),
        "exact_question_overlap": len(questions & {row["question"].strip() for row in rows}),
        "recognized_canonical_scene_overlap": len(numeric_families & {
            family["family_id"] for family in families}),
    }
    if any(overlap.values()):
        raise ValueError(f"challenge overlaps main dataset snapshot: {overlap}")
    return {
        "scope": "Available main catalog/splits at challenge-build time only.",
        "main_files": inputs, "main_rows_scanned": len(main_rows),
        "distinct_main_questions": len(questions),
        "paging_questions_scanned": len(paging_questions),
        "recognized_numeric_scene_families": len(numeric_families),
        "unrecognized_paging_questions": unrecognized,
        **overlap, "no_detected_overlap": True,
        "official_pretraining_overlap_checked": False,
        "limitation": "Exact text and recognized numeric scenes only; no semantic guarantee.",
    }


def build_challenge(output_dir, tokenizer, tokenizer_dir, seed=SEED):
    """Execute validation and publish an offline, deterministic challenge bundle."""
    rows, families, solutions = generate_challenge(seed)
    token_counts = _token_evidence(rows, tokenizer)
    overlap = _main_overlap_snapshot(rows, families, ROOT / "data")
    validation = validate_solvers()
    payloads = {
        "test.jsonl": _jsonl_bytes(rows),
        "families.json": _json_bytes({"version": VERSION, "seed": seed,
                                       "families": families}),
        "solutions.jsonl": _jsonl_bytes(solutions),
        "sources.json": _json_bytes(sources()),
        "validation.json": _json_bytes(validation),
        "main_overlap.json": _json_bytes(overlap),
        "README.md": README.encode("utf-8"),
    }
    tokenizer_dir = Path(tokenizer_dir)
    manifest = {
        "version": VERSION, "seed": seed, "split": "test",
        "track": "exploratory_paging_distribution_shift",
        "test_only": True, "used_for_tuning": False,
        "model_training_performed": False, "model_evaluation_performed": False,
        "rows": len(rows), "family_count": len(families),
        "statistical_unit": "family", "variants_per_family": 2,
        "family_definition": "frame_count plus first-appearance-normalized references; excludes policy",
        "answer_counts": dict(sorted(Counter(row["answer"] for row in rows).items())),
        "algorithm_counts": dict(sorted(Counter(s["algorithm"] for s in solutions).items())),
        "variant_family_counts": dict(sorted(Counter(f["variant_kind"] for f in families).items())),
        "reference_length_range": [min(len(f["references"]) for f in families),
                                     max(len(f["references"]) for f in families)],
        "frame_count_range": [min(f["frame_count"] for f in families),
                                max(f["frame_count"] for f in families)],
        "token_counts": token_counts, "source_files": _code_records(),
        "tokenizer_files": {name: _record((tokenizer_dir / name).read_bytes())
                            for name in ("tokenizer.json", "tokenizer_config.json")},
        "files": {name: _record(payload) for name, payload in payloads.items()},
    }
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, payload in payloads.items():
        (output_dir / name).write_bytes(payload)
    (output_dir / "manifest.json").write_bytes(_json_bytes(manifest))
    return manifest


def audit_challenge(output_dir, tokenizer, tokenizer_dir):
    """Verify bundle hashes, regeneration, labels, references and prompt lengths."""
    output_dir, tokenizer_dir = Path(output_dir), Path(tokenizer_dir)
    manifest = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
    if manifest["source_files"] != _code_records():
        raise ValueError("source or prompt-renderer integrity mismatch")
    expected_tokenizers = {name: _record((tokenizer_dir / name).read_bytes())
                           for name in ("tokenizer.json", "tokenizer_config.json")}
    if manifest["tokenizer_files"] != expected_tokenizers:
        raise ValueError("tokenizer integrity mismatch")
    expected_names = {"test.jsonl", "families.json", "solutions.jsonl",
                      "sources.json", "validation.json", "main_overlap.json", "README.md"}
    if set(manifest["files"]) != expected_names:
        raise ValueError("unexpected or missing challenge payload")
    for name, record in manifest["files"].items():
        if _record((output_dir / name).read_bytes()) != record:
            raise ValueError(f"challenge integrity mismatch for {name}")
    rows, families, solutions = generate_challenge(manifest["seed"])
    for name, expected in (("test.jsonl", _jsonl_bytes(rows)),
                           ("families.json", _json_bytes({"version": VERSION,
                            "seed": manifest["seed"], "families": families})),
                           ("solutions.jsonl", _jsonl_bytes(solutions)),
                           ("sources.json", _json_bytes(sources())),
                           ("README.md", README.encode("utf-8"))):
        if (output_dir / name).read_bytes() != expected:
            raise ValueError(f"{name} differs from deterministic generation")
    evidence = _token_evidence(rows, tokenizer)
    if evidence != manifest["token_counts"]:
        raise ValueError("prompt token evidence differs")
    validation = json.loads((output_dir / "validation.json").read_text(encoding="utf-8"))
    if (validation.get("seed") != SEED or validation.get("random_cases") != 10_000
            or validation.get("full_trace_comparisons") != 20_000
            or validation.get("lru_capacity_comparisons") != 70_000
            or validation.get("full_trace_agreement") is not True
            or validation.get("lru_monotonicity_passed") is not True):
        raise ValueError("missing full solver-validation evidence")
    expected_stats = {"rows": len(rows), "family_count": len(families),
                      "answer_counts": dict(sorted(Counter(r["answer"] for r in rows).items())),
                      "algorithm_counts": dict(sorted(Counter(s["algorithm"] for s in solutions).items()))}
    for name, value in expected_stats.items():
        if manifest.get(name) != value:
            raise ValueError(f"manifest count mismatch for {name}")
    fixed_metadata = {"version": VERSION, "test_only": True, "split": "test",
                      "used_for_tuning": False, "statistical_unit": "family",
                      "model_training_performed": False, "model_evaluation_performed": False,
                      "variants_per_family": 2,
                      "track": "exploratory_paging_distribution_shift"}
    for name, value in fixed_metadata.items():
        if type(manifest.get(name)) is not type(value) or manifest[name] != value:
            raise ValueError(f"challenge metadata mismatch for {name}")
    overlap = json.loads((output_dir / "main_overlap.json").read_text(encoding="utf-8"))
    if (overlap.get("no_detected_overlap") is not True or any(
            overlap.get(key) != 0 for key in ("exact_row_id_overlap",
            "exact_question_overlap", "recognized_canonical_scene_overlap"))):
        raise ValueError("main dataset overlap evidence is missing or inconsistent")
    return {"ok": True, **expected_stats,
            "max_chat_prefix_tokens": evidence["max_chat_prefix"],
            "random_cases_recorded": validation["random_cases"],
            "validation_reexecuted": False, "model_evaluation_performed": False}
