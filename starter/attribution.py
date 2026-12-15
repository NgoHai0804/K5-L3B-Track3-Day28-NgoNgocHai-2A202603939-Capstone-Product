"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from datetime import date, datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


def normalize_date(value) -> str | None:
    """Đưa ngày về ISO nếu đọc được ở một trong các dạng yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy."""
    if not isinstance(value, str):
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def _is_iso(value) -> bool:
    if not isinstance(value, str) or not re.match(DATE_PATTERN, value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def tag_failure(trace: dict) -> str | None:
    """Trả nhãn lỗi của một lượt chạy, hoặc None nếu lượt đạt."""
    checker = trace.get("checker", {}) or {}
    if checker.get("read_from") != "state" and checker.get("pass") != checker.get("state_pass"):
        return "CHECKER"
    if checker.get("pass"):
        return None

    gold = trace.get("gold", {}) or {}
    steps = trace.get("steps", {}) or {}
    slots = gold.get("slots", {}) or {}
    outcome = gold.get("outcome")

    # SENSE · giác quan đọc sai nghĩa, hoặc giác quan không có đầu ra
    voice, receipt = steps.get("voice"), steps.get("receipt")
    if voice is None or receipt is None:
        return "SENSE"
    if voice.get("order_id") != slots.get("voice_order_id"):
        return "SENSE"
    if receipt.get("order_id") != slots.get("receipt_order_id"):
        return "SENSE"
    if normalize_date(receipt.get("delivered_date")) != normalize_date(slots.get("delivered_date")):
        return "SENSE"

    # CONTRACT · đúng nghĩa nhưng sai dạng ngày ở ranh giới ảnh -> tri thức
    delivered = receipt.get("delivered_date")
    if delivered is not None and not _is_iso(delivered):
        return "CONTRACT"

    # KNOW · tri thức hoặc trí nhớ sai
    knowledge = steps.get("knowledge")
    if knowledge is None or knowledge.get("policy_id") != gold.get("policy_id"):
        return "KNOW"
    if outcome != "ASK_BACK":
        memory = steps.get("memory")
        if memory is None or memory.get("prior_comp") != gold.get("prior_comp"):
            return "KNOW"

    # DECIDE · dữ kiện đúng nhưng quyết định sai, hoặc không có quyết định
    decision = steps.get("decision")
    if decision is None:
        return "DECIDE"
    if decision.get("outcome") != outcome or decision.get("amount") != gold.get("amount"):
        return "DECIDE"

    # ACT · quyết định đúng nhưng trạng thái cuối sai (trùng/thiếu phiếu)
    return "ACT"


def failure_table(traces: list[dict]) -> dict[str, int]:
    """Đếm số lượt trượt theo nhãn. Có đủ 6 khoá trong LABELS (khoá không có lỗi = 0)."""
    table = {label: 0 for label in LABELS}
    for t in traces:
        label = tag_failure(t)
        if label:
            table[label] += 1
    return table


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Chọn nhãn nên sửa trước: lớn nhất theo count / fix_cost; hoà thì theo tên A→Z.

    Bỏ qua nhãn có count = 0. Không còn lỗi -> None.
    """
    best: str | None = None
    best_score = -1.0
    for label in sorted(table):
        count = table[label]
        if count == 0:
            continue
        score = count / fix_cost[label]
        if score > best_score:
            best_score = score
            best = label
    return best


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    """Bảng chéo kind (normal/missing/poison) × nhãn, chỉ đếm lượt trượt."""
    out: dict[str, dict[str, int]] = {}
    for t in traces:
        label = tag_failure(t)
        if not label:
            continue
        kind = t.get("kind")
        row = out.setdefault(kind, {})
        row[label] = row.get(label, 0) + 1
    return out
