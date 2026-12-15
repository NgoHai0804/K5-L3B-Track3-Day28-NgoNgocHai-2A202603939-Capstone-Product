"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # từ đệm; "không" KHÔNG phải từ đệm (nó là số 0)
_KEY = "đê hát"
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_TOKEN = re.compile(r"[^\s,.!?]+")


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    written = list(_WRITTEN.finditer(transcript))
    if written:
        m = written[-1]                                # khách tự sửa: mã nói SAU CÙNG là mã thật
        out.update(order_id=f"DH-{m.group(2)}", confidence=0.95, evidence=m.group(0), ask_back=False)
        return out
    low = transcript.lower()
    pos = low.find(_KEY)
    if pos >= 0:
        base = pos + len(_KEY)
        digits: list[str] = []
        end = base
        for tok_match in _TOKEN.finditer(low, base):
            tok = tok_match.group(0)
            if tok in FILLERS:
                continue
            if tok in WORD2DIGIT:
                digits.append(WORD2DIGIT[tok])
                end = tok_match.end()
            else:
                break
            if len(digits) == 3:
                break
        if len(digits) == 3:                       # đủ 3 chữ số mới là mã đơn hợp lệ
            out.update(order_id="DH-" + "".join(digits), confidence=0.8,
                       evidence=transcript[pos:end], ask_back=False)
    return out
