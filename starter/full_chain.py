"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    """Gom kết quả checker theo case_id, giữ thứ tự seed như trong traces."""
    by_case: dict[str, list[bool]] = {}
    for t in traces:
        by_case.setdefault(t["case_id"], []).append(bool(t.get("checker", {}).get("pass")))
    return by_case


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    """Trung bình tỉ lệ đạt trên mọi lượt chạy (mọi case, mọi seed)."""
    total = sum(len(v) for v in by_case.values())
    if total == 0:
        return 0.0
    solved = sum(1 for v in by_case.values() for ok in v if ok)
    return solved / total


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    """pass^k: tỉ lệ case đạt ở TẤT CẢ k lượt."""
    if not by_case:
        return 0.0
    solved = sum(1 for v in by_case.values() if v and all(v))
    return solved / len(by_case)


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson. n = 0 -> (0.0, 1.0)."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    lo = max(0.0, center - half)
    hi = min(1.0, center + half)
    return (lo, hi)


def cost_per_solved(total_cost: float, solved: int) -> float:
    """Tổng chi phí / số lượt đạt. Không có lượt đạt -> math.inf."""
    if solved == 0:
        return math.inf
    return total_cost / solved


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong [0, 100]). Danh sách rỗng -> 0.0."""
    if not values:
        return 0.0
    ordered = sorted(values)
    rank = max(1, math.ceil(q / 100 * len(ordered)))
    return float(ordered[rank - 1])


def summarize_runs(traces: list[dict]) -> dict:
    """Tóm tắt một lần chạy slice. Khoá bắt buộc: xem docs/METRICS.md."""
    by_case = runs_by_case(traces)
    n_cases = len(by_case)
    n_runs = len(traces)
    k = max((len(v) for v in by_case.values()), default=0)

    solved_cases = sum(1 for v in by_case.values() if v and all(v))
    lo, hi = wilson_interval(solved_cases, n_cases)

    total_cost = sum(t.get("cost_vnd", 0.0) for t in traces)
    solved_runs = sum(1 for t in traces if t.get("checker", {}).get("pass"))
    latencies = [t.get("latency_ms", 0) for t in traces]

    kind_by_case: dict[str, str] = {}
    for t in traces:
        kind_by_case.setdefault(t["case_id"], t.get("kind"))
    kind_cases: dict[str, dict[str, list[bool]]] = {x: {} for x in ("normal", "missing", "poison")}
    for cid, passes in by_case.items():
        kind = kind_by_case.get(cid)
        if kind in kind_cases:
            kind_cases[kind][cid] = passes
    by_kind = {kind: {"cases": len(kind_cases[kind]),
                      "pass_hat_k": round(pass_hat_k(kind_cases[kind]), 4)}
               for kind in ("normal", "missing", "poison")}

    case_pass_hat_k = {cid: (bool(v) and all(v)) for cid, v in by_case.items()}
    case_pass_hat_k = {cid: case_pass_hat_k[cid] for cid in sorted(case_pass_hat_k)}

    return {
        "n_cases": n_cases,
        "k": k,
        "n_runs": n_runs,
        "pass_at_1": round(pass_at_1(by_case), 4),
        "pass_hat_k": round(pass_hat_k(by_case), 4),
        "pass_hat_k_ci95": [round(lo, 4), round(hi, 4)],
        "total_cost_vnd": round(total_cost, 4),
        "cost_per_solved_vnd": round(cost_per_solved(total_cost, solved_runs), 4),
        "latency_p50_ms": percentile(latencies, 50),
        "latency_p95_ms": percentile(latencies, 95),
        "by_kind": by_kind,
        "case_pass_hat_k": case_pass_hat_k,
    }
