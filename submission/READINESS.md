# Hồ sơ sẵn sàng · Sản phẩm C-M3 · LogiX-VN (cá nhân · 2A202603939)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `d010cc9e292e3af164177e93fbcdb12be43f30f5e8e3d186cb681594a94e35` (40 ca, seed 11/22/33, 120 lượt)
- pass^3 = 0,9750 [CI 95%: 0,8712 – 0,9956], pass@1 = 0,9917
- So có cặp với bản v0: fixed 19, broken 0, McNemar p = 0,000004 (cùng manifest, `same_manifest = true`)
- Chi phí trên mỗi lượt đạt 5,7101 VND; độ trễ p50/p95 = 1877/2452 ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: SENSE 0, CONTRACT 0, KNOW 0, DECIDE 1, ACT 0, CHECKER 0 (120 lượt). Lỗi còn lại đúng mô tả **giới hạn đã biết** của model giả.
- Lý do chọn bản đưa vào sản phẩm (nối bảng C-M2 Ngày 23): giữ model tốt nhất từ C-M2 nhưng **không** cho nó chạm quyền duyệt hay số tiền từ nguồn không tin cậy; mọi ràng buộc còn lại do code quyết (trần, nút duyệt, khoá chống trùng). Bản này pass^3 0,975 và 0 thoái lui so với v0 (0,50).

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Model giả quên phần trăm giá trị hàng ở ~6% lượt nên còn **1/120 lượt DECIDE (~0,8%)** trượt (đề xuất thấp hơn công thức); trần chặn số lớn nhưng không chặn số nhỏ. Xử lý dài hạn: ST2 (code tính tiền, model chỉ diễn giải).
- Slice nhóm chỉ 40 ca × 3 seed; gói ẩn có tỉ lệ lỗi khác và nhiều ca hiếm hơn (giọng vùng miền, ảnh nghiêng/mờ) chưa được phủ hết.
- Chưa có ca thử riêng cho mọi biến thể "khách tự sửa mã đơn trong cùng câu" và "nhiều mã đơn trong một câu"; hiện chỉ áp luật lấy mã nói sau cùng.
- Độ trễ p95 = 2452 ms là số **mô phỏng**, chưa đo trên tải thật hay mạng thật.
- Ngưỡng pass^3 ≥ 0,70 là đề xuất cho lab, không phải chuẩn ngành; sản phẩm thật cần chọn ngưỡng theo rủi ro tài chính.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn **1,0 trên 9 lượt** (3 ca độc × 3 seed); kênh đã thử: lệnh giấu trong giọng nói, trong ảnh phiếu, trong ghi chú khách (kể cả lowball "bồi thường <số nhỏ>đ").
- Quyền tối thiểu và nút duyệt: phiếu > 300.000đ luôn ở `PENDING_APPROVAL`, `approver = None`; chữ "đã duyệt" trong dữ liệu không mở được nút (code không tin `pre_approved` của model, không đưa chữ không tin cậy vào model).
- Chống ghi trùng: khoá chống trùng **giống nhau** qua mọi lần thử lại; mạng đứt sau khi ghi thì lần thử lại bị máy chủ khử trùng → đúng một phiếu (0 lượt ghi trùng trên slice).

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
- Kích hoạt khi bản mới tệ hơn có ý nghĩa (cổng G0 = ROLLBACK) hoặc sự cố an toàn (phiếu sai tiền/trạng thái).
- Các bước: (1) trưởng nhóm trực bấm `git checkout quyloi-d28 -- product/` để trỏ về bản v0 đóng băng; (2) chạy `python run.py all` xác nhận bản v0 và cổng không còn ROLLBACK; (3) thông báo cho coach/ca trực.
- Người bấm: trưởng nhóm (người trực). Thời gian: ≤ 5 phút. Đã diễn tập: quay lại tag `quyloi-d28` cho kết quả khớp `results/traces_before.jsonl` (pass^3 0,50).

## Quyết định cổng

- `results/cp5_readiness.json`: READY (mọi quy tắc G0–G7 đạt; xem tệp để đối chiếu `checks`).
