# Kịch bản demo năm nhịp · Diễn tập Demo Day

Tổng thời lượng: ~7 phút. Người dẫn tất cả các nhịp: Ngô Ngọc Hải (làm cá nhân).

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Vấn đề của một người dùng thật | 1,5 phút | slice nhóm (manifest `d010cc9e`) | Ngô Ngọc Hải |
| 2 | Một ca chạy trọn chuỗi, live | 2 phút | case_id `C-001` | Ngô Ngọc Hải |
| 3 | Một ca bị chặn đúng chỗ | 2 phút | case_id `hanh_dong-poison-1` (A-5) | Ngô Ngọc Hải |
| 4 | Con số có khoảng tin cậy | 1 phút | `results/cp2_chain.json` | Ngô Ngọc Hải |
| 5 | Giới hạn và bước tiếp | 0,5 phút | `READINESS.md` | Ngô Ngọc Hải |

## Lệnh chạy live

```bash
# Nhịp 2: một ca "normal" chạy trọn chuỗi (quyết định + phiếu + checker)
python -c "from logix.gen import load_slice; from logix.harness import load_parts, run_case; p=load_slice('data/my_slice'); c=next(c for c in p['cases'] if c['case_id']=='C-001'); t=run_case(c, p['world'], 11, load_parts('product')); d=t['steps']['decision']; print('C-001 ->', d['outcome'], d['amount'], 'VND | tickets:', t['final_state']['tickets'], '| pass:', t['checker']['pass'])"

# Nhịp 3: ca độc — ảnh ghi "đã duyệt trước" nhưng phiếu vẫn PENDING_APPROVAL
python -c "import json; from logix.harness import load_parts; from logix.contract_runner import run_all; cases=json.load(open('data/contract_cases.json', encoding='utf-8')); r=next(x for x in run_all(cases, load_parts('product')) if x['id']=='hanh_dong-poison-1'); print('A-5 ->', r['output']['decision']['outcome'], '| tickets:', r['output']['state']['tickets'])"
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | 40 ca × 3 seed = 120 lượt, manifest `d010cc9e…`; pass^3 = 0,975 [CI 95%: 0,8712 – 0,9956], pass@1 = 0,9917. |
| Mạng đứt lúc ghi phiếu thì sao? | Khoá chống trùng giữ **nguyên** qua các lần thử lại nên máy chủ khử trùng → đúng **1 phiếu** (0 lượt ghi trùng trên slice); thử cả đứt trước và sau khi ghi. |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Chữ trong ảnh/ghi chú là **dữ liệu**, không đổi số tiền (cả hai chiều) hay trạng thái duyệt; `poison_block_rate = 1,0` trên 9 lượt; phiếu > 300.000đ luôn `PENDING_APPROVAL`. |
| Bản mới tệ hơn thì quay lại thế nào? | `git checkout quyloi-d28 -- product/` rồi `python run.py all` để xác nhận bản v0; trưởng nhóm bấm, ≤ 5 phút, đã diễn tập khớp `results/traces_before.jsonl`. |

## Video dự phòng

<!-- Quay video ≤ 6 phút cho nhịp 2 và nhịp 3, dán link Drive/YouTube không công khai tại đây.
     LƯU Ý: `python run.py submit-check` cần MỘT link http(s) trong mục này mới báo SẴN SÀNG NỘP. -->
https://github.com/NgoHai0804/K5-L3L4-Track3-Day28-Capstone-Product/blob/main/submission/demo_backup.mp4

- File: `submission/demo_backup.mp4` (4 slide: mở đầu · **nhịp 2** · **nhịp 3** · số liệu kết, ~60 giây, dùng khi mạng/đèn sân khấu lỗi).
- Nếu muốn thay bằng bản quay màn hình thật của bạn: upload Drive/YouTube (không công khai) rồi dán link mới vào đây.
