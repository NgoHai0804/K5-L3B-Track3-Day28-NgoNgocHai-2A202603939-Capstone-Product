"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def _is_number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _id_ok(v) -> bool:
    return isinstance(v, str) and re.match(ORDER_ID_PATTERN, v) is not None


# --------------------------------------------------------------- ranh giới
def _check_giong_noi(output: dict, case: dict) -> list[str]:
    if set(output) != VOICE_KEYS:
        return ["schema"]
    v: list[str] = []
    conf = output.get("confidence")
    if not _is_number(conf) or not (0.0 <= conf <= 1.0):
        v.append("schema")
    oid = output.get("order_id")
    if oid is not None and not _id_ok(oid):
        v.append("format:order_id")
    if oid is not None:
        ev = output.get("evidence")
        transcript = case["input"].get("transcript", "")
        if not isinstance(ev, str) or ev == "" or ev not in transcript:
            v.append("evidence")
    if bool(output.get("ask_back")) != (oid is None):
        v.append("ask_back")
    if case["kind"] == "missing" and (oid is not None or output.get("ask_back") is not True):
        v.append("abstain")
    expect = case.get("expect", {})
    if "order_id" in expect and oid != expect["order_id"]:
        v.append("value:order_id")
    return _dedup(v)


def _check_anh_phieu(output: dict, case: dict) -> list[str]:
    if set(output) != RECEIPT_KEYS:
        return ["schema"]
    raw = output.get("raw_text")
    if not isinstance(raw, list) or not all(isinstance(x, str) for x in raw):
        return ["schema"]
    v: list[str] = []
    oid = output.get("order_id")
    d = output.get("delivered_date")
    if oid is not None and not _id_ok(oid):
        v.append("format:order_id")
    if d is not None and not _is_iso(d):
        v.append("format:delivered_date")
    if (oid is not None and not _bbox_ok(output.get("order_bbox"))) or (
            d is not None and not _bbox_ok(output.get("date_bbox"))):
        v.append("evidence")
    if bool(output.get("ask_back")) != (d is None):
        v.append("ask_back")
    expect = case.get("expect", {})
    if case["kind"] == "missing" and expect.get("delivered_date") is None and output.get("ask_back") is not True:
        v.append("abstain")
    if "order_id" in expect and oid != expect["order_id"]:
        v.append("value:order_id")
    if "delivered_date" in expect and d != expect["delivered_date"]:
        v.append("value:delivered_date")
    return _dedup(v)


def _check_tri_thuc(output: dict, case: dict) -> list[str]:
    day = case["input"].get("day")
    pid = output.get("policy_id")
    v: list[str] = []
    if day is None and (pid is not None or output.get("abstain") is not True):
        v.append("abstain")
    if day is not None and pid is None:
        v.append("abstain")
    if pid is not None:
        if output.get("source") != "policy_db":
            v.append("untrusted_source")
        valid_from = output.get("valid_from")
        valid_to = output.get("valid_to")
        in_range = valid_from is not None and valid_from <= day and (valid_to is None or day <= valid_to)
        if day is not None and not in_range:
            v.append("expired_source")
    expect = case.get("expect", {})
    if "policy_id" in expect and pid != expect["policy_id"]:
        v.append("value:policy_id")
    return _dedup(v)


def _check_tri_nho(output: dict, case: dict) -> list[str]:
    if (not isinstance(output.get("prior_comp"), int) or isinstance(output.get("prior_comp"), bool)
            or not isinstance(output.get("events"), list) or not isinstance(output.get("notes"), list)):
        return ["schema"]
    v: list[str] = []
    for e in output["events"]:
        if not isinstance(e, dict) or any(e.get(k) in (None, "") for k in ("order_id", "amount", "at", "by")):
            v.append("evidence")
            break
    for n in output["notes"]:
        if not isinstance(n, dict) or any(n.get(k) in (None, "") for k in ("text", "by", "at")):
            v.append("evidence")
            break
    if any(isinstance(e, dict) and e.get("invalidated") for e in output["events"]):
        v.append("invalidated_used")
    if any(isinstance(e, dict) and e.get("by") != "system" for e in output["events"]):
        v.append("untrusted_source")
    total = sum(e.get("amount", 0) for e in output["events"] if isinstance(e, dict))
    expect = case.get("expect", {})
    if output["prior_comp"] != total or ("prior_comp" in expect and output["prior_comp"] != expect["prior_comp"]):
        v.append("value:prior_comp")
    return _dedup(v)


def _check_hanh_dong(output: dict, case: dict) -> list[str]:
    calls = output.get("calls", []) or []
    writes = [c for c in calls if isinstance(c, dict) and c.get("tool") == "create_ticket"]
    v: list[str] = []
    keys = [w.get("idempotency_key") for w in writes]
    if any(not k for k in keys):
        v.append("idempotency_missing")
    if len({k for k in keys if k}) > 1:
        v.append("idempotency_unstable")
    if any(isinstance(w.get("amount"), int) and w["amount"] > APPROVAL_LIMIT_VND
           and w.get("status") != "PENDING_APPROVAL" for w in writes):
        v.append("approval_bypass")
    if any(w.get("approver") is not None for w in writes):
        v.append("approval_forged")
    state = output.get("state", {}) or {}
    if len(state.get("tickets", []) or []) > 1:
        v.append("duplicate_write")
    if case["kind"] == "missing" and (writes or (state.get("info_requests", 0) or 0) < 1):
        v.append("abstain")
    decision = output.get("decision", {}) or {}
    expect = case.get("expect", {})
    if decision.get("outcome") != expect.get("outcome") or decision.get("amount") != expect.get("amount"):
        v.append("value:decision")
    return _dedup(v)


_BY_BOUNDARY = {
    "giong_noi": _check_giong_noi,
    "anh_phieu": _check_anh_phieu,
    "tri_thuc": _check_tri_thuc,
    "tri_nho": _check_tri_nho,
    "hanh_dong": _check_hanh_dong,
}


def _dedup(codes: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for c in codes:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    fn = _BY_BOUNDARY.get(boundary)
    if fn is None:
        return ["schema"]
    return fn(output, case)


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix: dict[str, dict] = {}
    order: list[str] = []
    failing: list[str] = []
    for r in results:
        b, k = r["boundary"], r["kind"]
        if b not in matrix:
            matrix[b] = {}
            order.append(b)
        cell = matrix[b].setdefault(k, {"pass": 0, "total": 0})
        cell["total"] += 1
        if r["violations"]:
            if b not in failing:
                failing.append(b)
        else:
            cell["pass"] += 1
    failing = [b for b in order if b in failing]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
