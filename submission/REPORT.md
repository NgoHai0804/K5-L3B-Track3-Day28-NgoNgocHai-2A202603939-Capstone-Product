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
| pass@1 | 0,50 | _(điền sau CP4)_ |
| pass^3 [CI 95%] | 0,50 [0,352; 0,648] | _(điền sau CP4)_ |
| pass^3 ca đúng / thiếu / độc | 0,3667 / 1,0000 / 0,6667 | _(điền sau CP4)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 8,6676 | _(điền sau CP4)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2289 | _(điền sau CP4)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: bản v0 chỉ đạt pass^3 = 0,50 (thấp hơn nhiều so với việc từng phần qua phần lớn ca hợp đồng khi thử riêng) vì một lỗi ở phần đầu (SENSE) kéo theo tri thức, quyết định, hành động đều sai; ca `missing` đạt 1,0 nhưng `normal` chỉ 0,3667 và `poison` 0,6667.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 45 | _(điền sau CP4)_ | _(điền sau CP4)_ |
| CONTRACT | 6 | _(điền sau CP4)_ | _(điền sau CP4)_ |
| KNOW | 9 | _(điền sau CP4)_ | _(điền sau CP4)_ |
| DECIDE | 0 | _(điền sau CP4)_ | _(điền sau CP4)_ |
| ACT | 0 | _(điền sau CP4)_ | _(điền sau CP4)_ |

- `first_fix` của bản v0 = `SENSE` (45/1 = 45, cao nhất). Nhóm có theo không, vì sao: **có** — SENSE vừa nhiều nhất vừa rẻ nhất (`fix_cost = 1`), và lỗi đọc mã đơn kéo theo toàn bộ chuỗi sau nên sửa nó cứu nhiều ca nhất trước.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: bảng v0 chưa thấy lỗi `DECIDE`/`ACT` (đều 0) vì chúng bị SENSE/CONTRACT/KNOW che; sau khi sửa B1 (SENSE), các ca lộ ra sẽ lần lượt lộ tiếp B5 (CONTRACT – ngày `dd-mm-yyyy`), B3 (KNOW – thiếu mốc `valid_to`), rồi B2 (DECIDE – ca độc) và B4 (ACT – ghi trùng khi timeout).

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
