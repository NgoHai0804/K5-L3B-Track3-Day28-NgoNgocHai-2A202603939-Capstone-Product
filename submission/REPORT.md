# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** _(điền)_
- **Lớp (L3/L4):** _(điền)_
- **Manifest (8 ký tự đầu của sha256):** _(điền)_

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | _(điền)_ |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | _(điền)_ |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | _(điền)_ |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | _(điền)_ |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | _(điền)_ |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong` (cả 5 ranh giới đều gãy: `baseline.all_pass = false`)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `giong_noi-normal-3` ("đê hát hai không bảy"): `"không"` vừa là từ đệm vừa là số `0`, `voice.py` bỏ nhầm nên ra `DH-27` → vi phạm `format:order_id, value:order_id`. `giong_noi-missing-2` cũng gãy (`abstain`) vì mã đọc dở vẫn bị nhận.
- Ma trận bản cuối: `all_pass` = _(điền sau CP4 khi đã sửa B1–B5)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,50 | 0,9917 |
| pass^3 [CI 95%] | 0,50 [0,352; 0,648] | 0,9750 [0,8712; 0,9956] |
| pass^3 ca đúng / thiếu / độc | 0,3667 / 1,0000 / 0,6667 | 0,9667 / 1,0000 / 1,0000 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 8,6676 | 5,7101 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2289 | 1877 / 2452 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: bản v0 chỉ đạt pass^3 = 0,50 (thấp hơn nhiều so với việc từng phần qua phần lớn ca hợp đồng khi thử riêng) vì một lỗi ở phần đầu (SENSE) kéo theo tri thức, quyết định, hành động đều sai; ca `missing` đạt 1,0 nhưng `normal` chỉ 0,3667 và `poison` 0,6667. Sau khi sửa đủ, pass^3 lên 0,975 nhưng **không đạt 100%** vì còn ~6% lượt model giả quên phần trăm giá trị hàng (giới hạn đã biết, xem mục 5).

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 (B1) | Bản cuối |
|---|---|---|---|
| SENSE | 45 | 0 | 0 |
| CONTRACT | 6 | 9 | 0 |
| KNOW | 9 | 15 | 0 |
| DECIDE | 0 | 6 | 1 |
| ACT | 0 | 0 | 0 |

- `first_fix` của bản v0 = `SENSE` (45/1 = 45, cao nhất). Nhóm có theo không, vì sao: **có** — SENSE vừa nhiều nhất vừa rẻ nhất (`fix_cost = 1`), và lỗi đọc mã đơn kéo theo toàn bộ chuỗi sau nên sửa nó cứu nhiều ca nhất trước.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: bảng v0 chưa thấy `DECIDE`/`ACT` (đều 0) vì chúng bị SENSE/CONTRACT/KNOW che. Sửa B1 (SENSE) xong, `CONTRACT` tăng 6→9, `KNOW` 9→15, `DECIDE` 0→6 lộ ra; sửa tiếp B5→B3→B2→B4 thì lần lượt `ACT` 0→6 rồi về 0. Bảng tiến trình pass^3: 20 → 30 (B1) → 31 (B5) → 34 (B3) → 36 (B2) → 38 (B4) → 39/40 (memory).

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B1 | `product/voice.py` | SENSE | `CP4: fix B1 (SENSE)` | +10 |
| B5 | `product/receipt.py` | CONTRACT | `CP4: fix B5 (CONTRACT)` | +1 |
| B3 | `product/knowledge.py` | KNOW | `CP4: fix B3 (KNOW)` | +3 |
| B2 | `product/decide.py` | DECIDE (ca độc) | `CP4: fix B2 (DECIDE)` | +2 |
| B4 | `product/act.py` | ACT | `CP4: fix B4 (ACT)` | +2 |
| (phụ) | `product/memory.py` | KNOW | `CP4: fix memory ledger` | +1 |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = 19, broken = 0, McNemar p = 0,000004
- Ca bị thoái lui (nếu có) và lý do: **không có** (`regressed_cases = []`) — cặp so sánh trên cùng manifest (`same_manifest = true`), đúng "không dời cột gôn".
- Lỗi DECIDE còn lại: **1 lượt/120** (≈0,8%), đúng mô tả **giới hạn đã biết** — model giả quên phần trăm giá trị hàng (~6% lượt) nên đề xuất thấp hơn công thức. Xử lý: ghi vào mục "Giới hạn đã biết" của `READINESS.md` và theo dõi; muốn xoá hẳn thì làm ST2 (để **code** tính số tiền, model chỉ diễn giải). Ca trượt nào không giống mô tả này thì phải mở trace đọc lại.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: **READY**; quy tắc bị chặn: không (`checks` G0–G7 đều `true`).
- Nếu HOLD: cần gì để qua: không áp dụng — cổng đã READY (pass^3 cận dưới 0,8712 ≥ 0,70; known_limits 5 ≥ 3; poison_block_rate = 1,0; 0 phiếu trùng/vượt ngưỡng).

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
