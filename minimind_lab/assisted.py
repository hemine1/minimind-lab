"""Strict, offline FIFO/LRU tool requests with full-trace verification."""
from __future__ import annotations

from . import paging

VERSION = "1.0.0"
_REQUEST_KEYS = {"algorithm", "frame_count", "references"}


class ToolVerificationError(ValueError):
    """A solver failed or its complete result could not be verified."""


def _snapshot(result, algorithm, frame_count, references):
    """Validate the existing paging dataclasses and copy all result fields."""
    if type(result) is not paging.PagingResult:
        raise ToolVerificationError("求解器必须返回 PagingResult 数据类")
    if (type(result.algorithm) is not str or result.algorithm != algorithm
            or type(result.frame_count) is not int or result.frame_count != frame_count
            or type(result.references) is not tuple
            or any(type(page) is not int for page in result.references)
            or result.references != references):
        raise ToolVerificationError("求解结果的算法、页框数或引用串与请求不一致")
    if (type(result.faults) is not int
            or not 0 <= result.faults <= len(references)
            or type(result.trace) is not tuple
            or len(result.trace) != len(references)):
        raise ToolVerificationError("求解结果的缺页次数或轨迹长度无效")

    steps = []
    for index, step in enumerate(result.trace, 1):
        if type(step) is not paging.PagingStep:
            raise ToolVerificationError("每个轨迹步骤必须是 PagingStep 数据类")
        if (type(step.index) is not int or step.index != index
                or type(step.page) is not int or step.page != references[index - 1]
                or type(step.hit) is not bool
                or (step.evicted is not None and (type(step.evicted) is not int
                    or not 0 <= step.evicted <= 1_000_000))):
            raise ToolVerificationError("轨迹步骤的索引、页号、命中或淘汰字段无效")
        for pages in (step.resident_pages, step.policy_order):
            if (type(pages) is not tuple or not 1 <= len(pages) <= frame_count
                    or any(type(page) is not int or not 0 <= page <= 1_000_000
                           for page in pages)):
                raise ToolVerificationError("轨迹步骤的驻留页或置换顺序无效")
        if (len(set(step.policy_order)) != len(step.policy_order)
                or tuple(sorted(step.policy_order)) != step.resident_pages
                or step.page not in step.resident_pages
                or (step.evicted is not None
                    and (step.hit or step.evicted in step.resident_pages))):
            raise ToolVerificationError("轨迹步骤的驻留集合与置换状态不一致")
        steps.append({
            "index": step.index,
            "page": step.page,
            "hit": step.hit,
            "evicted": step.evicted,
            "resident_pages": list(step.resident_pages),
            "policy_order": list(step.policy_order),
        })
    if result.faults != sum(not step["hit"] for step in steps):
        raise ToolVerificationError("缺页统计与完整轨迹不一致")
    return {
        "algorithm": result.algorithm,
        "frame_count": result.frame_count,
        "references": list(result.references),
        "faults": result.faults,
        "hits": result.hits,
        "steps": steps,
    }


def solve_request(payload: dict) -> dict:
    """Return a JSON-ready verified result or raise a readable Chinese ValueError.

    Only the exact algorithm/frame_count/references request schema is accepted.
    Both solvers receive an immutable snapshot. Every trace field and total
    must agree before a result can be marked as verified.
    Invalid requests raise ValueError. Solver errors, malformed results and
    disagreements raise its subclass ToolVerificationError.
    """
    if type(payload) is not dict:
        raise ValueError("请求必须是包含 algorithm、frame_count、references 的字典")
    if (len(payload) != len(_REQUEST_KEYS)
            or any(type(key) is not str for key in payload)
            or set(payload) != _REQUEST_KEYS):
        raise ValueError("请求必须且只能包含 algorithm、frame_count、references 三个字段")
    algorithm = payload["algorithm"]
    if type(algorithm) is not str or algorithm not in ("FIFO", "LRU"):
        raise ValueError("algorithm 必须是大写字符串 FIFO 或 LRU")
    frame_count = payload["frame_count"]
    if type(frame_count) is not int or not 1 <= frame_count <= 32:
        raise ValueError("frame_count 必须是 1 到 32 的整数，不能使用布尔值或浮点数")
    references = payload["references"]
    if type(references) is not list or not 1 <= len(references) <= 256:
        raise ValueError("references 必须是包含 1 到 256 个页号的列表")
    references = tuple(references)
    for index, page in enumerate(references, 1):
        if type(page) is not int or not 0 <= page <= 1_000_000:
            raise ValueError(
                f"references 第 {index} 个页号必须是 0 到 1000000 的整数，"
                "不能使用布尔值或浮点数")

    try:
        solved = paging.solve_paging(references, frame_count, algorithm)
        reference = paging.naive_reference(references, frame_count, algorithm)
        actual = _snapshot(solved, algorithm, frame_count, references)
        expected = _snapshot(reference, algorithm, frame_count, references)
    except Exception as exc:
        raise ToolVerificationError("页面置换计算或全轨迹核验失败，无法返回已核验结果") from exc
    if actual != expected:
        raise ToolVerificationError("页面置换全轨迹核验不一致，无法返回已核验结果")

    hit_rule = ("FIFO 命中保持入队顺序" if algorithm == "FIFO"
                else "LRU 命中将该页移到最近使用端")
    return {
        "version": VERSION,
        "mode": "verified-tool",
        **actual,
        "explanation": (
            f"结果由本地确定性页面置换工具计算，{hit_rule}。"
            "页框初始为空，首次装入计缺页。步骤 index 从 1 开始，"
            "resident_pages 按页号升序排列，policy_order 从下一淘汰候选排到最新页。"
            "参数仅来自显式结构化请求，不从题目自由文本猜测，"
            "不读取答案或数据集，不调用网络或模型，也不代表模型自身的解题能力。"),
        "verification": {
            "passed": True,
            "method": "full_trace_comparison",
            "solver": "minimind_lab.paging.solve_paging",
            "reference": "minimind_lab.paging.naive_reference",
            "steps_checked": len(actual["steps"]),
            "details": (
                "主求解器与独立朴素实现的算法、页框数、引用串、缺页与命中统计，"
                "以及每一步的全部六个字段完全一致。"
                "两个实现共享输入校验和数据类，交叉核验不等同于形式化证明。"),
        },
    }
