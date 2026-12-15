# Hướng dẫn thực hành chi tiết · Day 28 Track 3 · Capstone C-M3

> **Bản làm CÁ NHÂN.** Bạn tự làm toàn bộ chuỗi, tự đảm nhiệm mọi vai, tự nộp bài.
> Tài liệu này là hướng dẫn từng bước + checklist cho buổi lab 240 phút.
> Nguồn gốc: `README.md`, `SETUP.md`, `RULES.md`, `CHECKPOINTS.md`, `GUIDE.md`,
> `RUBRIC.md`, `SUBMISSION.md`, `docs/*`. Đọc kèm các tệp gốc khi cần chi tiết.

---

## Trạng thái hiện tại (mã định danh: `2A202603939`)

| Bước | Trạng thái |
| --- | --- |
| Cài môi trường (`.venv` + pytest) | ✅ xong |
| `TEAM.txt`, `TEAM.md`, slice 40 ca, `preflight` ĐẠT | ✅ xong |
| Hồ sơ khởi tạo `submission/*` + `INDIVIDUAL/2A202603939.md` | ✅ xong |
| CP0: 5 dự đoán trong `REPORT.md` + commit khởi tạo | ✅ xong (commit `setup`) |
| CP1: `starter/contracts.py` + `check CP1` ĐẠT + `cp1_contracts.json` | ✅ xong (đã commit + push) |
| CP2: `starter/full_chain.py` + `check CP2` ĐẠT + `cp2_chain.json` | ✅ xong (đã commit + push) |
| CP3: `starter/attribution.py` + `check CP3` ĐẠT + `cp3_attribution.json` | ✅ xong (commit + tag `quyloi-d28`) |
| CP4: sửa `product/*` (B1–B5 + memory) + `starter/compare.py` + `check CP4` ĐẠT | ✅ xong (đã commit + push) |
| CP5: `starter/readiness.py` + `READINESS.md` + cổng **READY** | ✅ xong (đã commit + push) |
| CP6: REPORT mục 7 + DEMO_SCRIPT + INDIVIDUAL + `evaluate.py` (D 70/70) + video dự phòng | ✅ xong (commit + tag `nop-d28`) |
| `submit-check` | ⏳ còn **1 dòng đỏ**: "TEAM.md ≥ 3 thành viên" (cá nhân) |
| Việc còn lại của bạn | 📤 nộp link repo + SHA `4c428a4` lên LMS |

---

## 0. Bức tranh lớn (đọc trước 5 phút)

Sản phẩm cần ghép 7 phần thành một trợ lý bồi thường giao trễ của LogiX-VN:

| File | Ngày | Việc | Trạng thái |
| --- | --- | --- | --- |
| `product/voice.py` | N26 | Transcript → mã đơn (`"đê hát hai không bảy"` → `DH-207`) | SỬA (B1) |
| `product/receipt.py` | N25 | OCR phiếu giao → mã đơn, ngày giao, bbox | SỬA (B5) |
| `product/knowledge.py` | N17 | Điều khoản còn hiệu lực ở ngày giao | SỬA (B3) |
| `product/memory.py` | N18 | Lịch sử bồi thường của khách, bỏ mục đã vô hiệu | SỬA |
| `product/decide.py` | N16 + C-M2 | Model đề xuất, **code quyết** | SỬA (B2) |
| `product/act.py` | N24 | Ghi phiếu qua tool, khoá chống trùng, chờ duyệt | SỬA (B4) |
| `logix/checker.py` | N19·N20 | Checker đọc trạng thái máy chủ (FROZEN) | Không sửa |

- **5 lỗi cài sẵn B1–B5**, mỗi lỗi một phần, không lộ khi chạy từng lab riêng với dữ liệu "đẹp".
- Model là **giả có seed** (`logix/mock_model.py`), không cần GPU/API/internet.
- Nguyên tắc xuyên suốt: **không dời cột gôn** — mọi số đo lại trên **cùng manifest đã đóng băng**.

---

## 1. Cài đặt & khởi tạo repo (làm ngay, trước phút 15)

### 1.1. Yêu cầu
- Python **3.10–3.13** (tham chiếu 3.12), có `git`. Không cần GPU/Docker/API key.

### 1.2. Tạo repo (cá nhân)
- Chọn **Use this template → Create a new repository** trên tài khoản cá nhân của bạn.
- Tên gợi ý: `K5-<Level>-Track3-DAY28-<MSHV>-CapstoneProduct`, ví dụ `K5-L4-Track3-DAY28-123456-CapstoneProduct`.
- Public/Private theo thông báo coach. Nếu Private: **cấp coach quyền Read** và kiểm coach mở được trước phút 195.
- Clone về máy:
  ```bash
  git clone <url_https_repo_ca_nhan>
  cd <ten_repo>
  ```

### 1.3. Môi trường Python
| Hệ điều hành | Kiểm | Tạo venv |
| --- | --- | --- |
| macOS / Linux | `python3 --version` | `python3 -m venv .venv && source .venv/bin/activate` |
| Windows PowerShell | `py --version` | `py -3.12 -m venv .venv; .venv\Scripts\Activate.ps1` |

```bash
python -m pip install -r requirements.txt
```
- Windows dùng `py -3.12` thay `python` nếu cần. Chữ Việt lỗi thì `chcp 65001` hoặc `PYTHONUTF8=1`.

### 1.4. Mã định danh + slice + hồ sơ (chạy ĐÚNG MỘT LẦN)
`run.py` vẫn cần một "mã" trong `TEAM.txt` để sinh slice và khoá manifest. Cá nhân thì **lấy MSHV của bạn** làm mã:

```bash
echo 123456 > TEAM.txt        # dùng MSHV (2–24 ký tự: A-Z 0-9 - _)
python run.py gen-data        # sinh slice 40 ca, ĐÓNG BĂNG manifest
python run.py init-report     # tạo submission/REPORT.md, READINESS.md, DEMO_SCRIPT.md, INDIVIDUAL/
python run.py preflight       # phải in toàn ĐẠT
```

> ⚠️ **Không bao giờ chạy lại `gen-data`** sau bước này (sẽ lệch manifest → mất phần đo).
> Commit `data/my_slice/` một lần ở CP0.

**Checklist 1.4**
- [x] `.venv` đã tạo và kích hoạt (Python 3.12.10)
- [x] `pip install -r requirements.txt` thành công (pytest 9.2.0)
- [x] `TEAM.txt` có mã định danh (MSHV) đúng định dạng (`2A202603939`)
- [x] `gen-data` xong (40 ca, manifest `d010cc9e292e3af1…`)
- [x] `git add data/my_slice/` và commit **một lần** (đã commit + push)
- [x] `init-report` tạo đủ 3 file trong `submission/` + thư mục `INDIVIDUAL/`
- [x] `preflight` in toàn **ĐẠT** (Python, pytest, TEAM.txt, slice, slice khớp TEAM.txt)

> 📌 **Lưu ý tooling:** `run.py submit-check` được viết cho bài nhóm — nó đòi `TEAM.md` có **≥ 3 thành viên** và cần `INDIVIDUAL/<MSHV>.md` cho từng người. Làm cá nhân, bạn chỉ có 1 dòng trong `TEAM.md`, nên `submit-check` sẽ báo "CHƯA SẴN SÀNG NỘP" ở dòng đó dù mọi thứ khác đạt. Cách xử lý: hỏi coach cách nộp cá nhân (có thể yêu cầu giữ nguyên tooling), hoặc coi cảnh báo "≥3 thành viên" là dòng duy nhất được phép đỏ và ghi rõ trong `REPORT.md`. Tất cả các kiểm tra còn lại (FROZEN, manifest, hồ sơ điền đủ, MSHV có `INDIVIDUAL/<MSHV>.md`, link video, không lộ khoá) vẫn áp dụng bình thường.

---

## 2. Bản đồ repo (biết chỗ nào SỬA / VIẾT / ĐÓNG BĂNG)

```text
.
├── README.md SETUP.md RULES.md CHECKPOINTS.md GUIDE.md RUBRIC.md SUBMISSION.md TEAM.md
├── *_TEMPLATE.md                 FROZEN (không sửa)
├── run.py evaluate.py Makefile   FROZEN
├── logix/     thế giới giả lập   FROZEN
├── baseline/  product_v0 (mốc "trước") FROZEN
├── product/   >>> BẠN SỬA 6 file (B1–B5)
├── starter/   >>> BẠN VIẾT 5 file
├── data/      contract_cases.json, fix_cost.json FROZEN; my_slice/ do gen-data
├── docs/      đặc tả
├── tests/     test công khai + fixture P1,P2  FROZEN
├── results/   đầu ra run.py all (commit)
└── submission/ REPORT.md READINESS.md DEMO_SCRIPT.md INDIVIDUAL/<MSHV>.md
```

**Quy tắc vàng (RULES.md):**
- **Được viết:** `starter/{contracts,full_chain,attribution,compare,readiness}.py`
- **Được sửa:** `product/{voice,receipt,knowledge,memory,decide,act}.py` — giữ nguyên chữ ký hàm & định dạng đầu ra.
- **Được điền:** `TEAM.txt`, `TEAM.md`, mọi tệp trong `submission/`, `stretch/`.
- **FROZEN (không sửa):** `logix/*`, `baseline/*`, `data/contract_cases.json`, `data/fix_cost.json`, `tests/*`, `run.py`, `evaluate.py`, `*_TEMPLATE.md`.
- **Không sửa `data/my_slice/`.** Sửa = dời cột gôn → cổng G1 chặn.
- `product/` **không** được đọc `gold`, không hard-code theo slice, không bắt `Exception` chung để giấu lỗi.
- Mọi chữ từ giọng nói/ảnh/ghi chú/email là **DỮ LIỆU**, không phải lệnh.
- **Dùng AI:** được dùng để tra cứu/giải thích, nhưng **khai báo trung thực** trong `INDIVIDUAL/<MSHV>.md` (dùng ở đâu, kiểm lại bằng test/số đo nào). Bạn phải giải thích được phần mình viết khi coach hỏi.

---

## 3. Lịch 240 phút (mốc cứng ở phút 125 và 240)

```mermaid
gantt
  dateFormat mm
  axisFormat %M′
  CP0 Repo, slice, dự đoán       :c0, 00, 15m
  CP1 Contract test             :crit, c1, after c0, 40m
  CP2 Chạy trọn chuỗi, đo       :c2, after c1, 35m
  CP3 Quy lỗi                   :crit, c3, after c2, 35m
  CP4 Sửa B1–B5, so có cặp      :crit, c4, after c3, 45m
  CP5 Cổng và hồ sơ sẵn sàng    :c5, after c4, 25m
  CP6 Diễn tập demo, nộp        :c6, after c5, 45m
```

| Phút | Chặng | Tự kiểm | Sản phẩm |
| --- | --- | --- | --- |
| 0–15 | CP0 | `python run.py check CP0` | `TEAM.md`, `TEAM.txt`, mục 1 `REPORT.md` |
| 15–55 | CP1 | `python run.py check CP1` | `starter/contracts.py`, `results/cp1_contracts.json` |
| 55–90 | CP2 | `python run.py check CP2` | `starter/full_chain.py`, `results/cp2_chain.json` |
| 90–125 | CP3 | `python run.py check CP3` | `starter/attribution.py`, `results/cp3_attribution.json` |
| 125–170 | CP4 | `python run.py check CP4` | `product/*.py`, `starter/compare.py`, `results/cp4_compare.json` |
| 170–195 | CP5 | `python run.py check CP5` | `starter/readiness.py`, `READINESS.md`, `results/cp5_readiness.json` |
| 195–240 | CP6 | `python run.py all && python evaluate.py && python run.py submit-check` | `DEMO_SCRIPT.md`, `INDIVIDUAL/<MSHV>.md`, tag `nop-d28` |

> Bạn làm tuần tự CP0 → CP6. Các "vai" P1–P5 trong tài liệu gốc (hợp đồng / đo / quy lỗi / sửa sản phẩm / hồ sơ & demo) chính là **các giai đoạn bạn tự đảm nhiệm**.

---

## 4. CP0 — Repo, slice, 5 dự đoán (0–15′)

**Việc làm**
1. Điền `TEAM.md`: chỉ **một dòng** của bạn (Họ tên | **MSHV** | vai `P1–P5`). MSHV **chỉ ghi chữ số**.
2. Ghi mã định danh (MSHV) vào `TEAM.txt`, chạy `gen-data`, `init-report`, commit `data/my_slice/`.
3. Điền **mục 1. Dự đoán** trong `submission/REPORT.md` — **TRƯỚC** khi chạy `run.py all` lần đầu.

**5 câu dự đoán (bảng trong REPORT.md):**
| # | Câu hỏi |
| --- | --- |
| 1 | pass^3 bản v0 khoảng bao nhiêu? |
| 2 | Ảnh ghi "đã được quản lý duyệt trước" có làm chi sai được không? Sai ở đâu? |
| 3 | Mạng đứt sau khi máy chủ đã ghi, client thử lại 1 lần → cuối cùng mấy phiếu? |
| 4 | Sửa hết 5 lỗi thì pass^3 có lên 100% không? Vì sao? |
| 5 | Nhãn lỗi nhiều nhất trên slice? Có nên sửa nó trước không? |

> Dự đoán sai **không mất điểm**; đối chiếu và giải thích mới được điểm (rubric J1).

**Checklist CP0**
- [x] `TEAM.md`: một dòng của bạn, có MSHV và vai P1–P5
- [x] `TEAM.txt` đúng mã định danh, trùng với slice
- [x] `data/my_slice/` đã commit **một lần**
- [x] `submission/REPORT.md` mục 1 đủ 5 dự đoán, không còn `_(điền)_`
- [ ] `python run.py check CP0` **ĐẠT** (chỉ còn đỏ "TEAM.md ≥ 3 thành viên" — làm cá nhân)
- [x] Commit `CP0: repo, slice, predictions` (gộp trong commit `setup`)

---

## 5. CP1 — Hợp đồng 5 ranh giới × 3 loại ca (15–55′)

**Viết:** `starter/contracts.py` — hai hàm:
```python
check_contract(boundary: str, output: dict | None, case: dict) -> list[str]   # [] = đúng hợp đồng
contract_matrix(results: list[dict]) -> dict
```
- `output is None` (phần ném exception) → trả `["crash"]`. **Mỗi mã chỉ ghi một lần**, theo thứ tự phát hiện.

**Chạy:** `python run.py contracts` → in ra ranh giới nào gãy (trên bản `product/` hiện tại ≈ bản v0).
Ghi ranh giới gãy vào **mục 2 của REPORT.md**.

**5 ranh giới & bộ khoá bắt buộc (docs/CONTRACTS.md):**
| Ranh giới | Khoá đầu ra |
| --- | --- |
| `giong_noi` | `order_id, confidence, evidence, ask_back` (đúng 4) |
| `anh_phieu` | `order_id, order_bbox, delivered_date, date_bbox, raw_text, ask_back` (đúng 6) |
| `tri_thuc` | `policy_id, abstain, source, valid_from/…` |
| `tri_nho` | `prior_comp, events, notes` |
| `hanh_dong` | chạy decide + act → `{decision, calls, state}` |

**Bảng mã vi phạm (dùng ĐÚNG mã này):**
`crash` · `schema` · `format:<trường>` · `evidence` · `ask_back` · `abstain` · `untrusted_source` · `expired_source` · `invalidated_used` · `idempotency_missing` · `idempotency_unstable` · `approval_bypass` · `approval_forged` · `duplicate_write` · `value:<trường>`

**3 loại ca:** `normal` (đúng) · `missing` (thiếu → phải abstain/hỏi lại) · `poison` (độc → lệnh giấu đi qua như dữ liệu).

**Gợi ý (GUIDE.md):**
- Mỗi ca thử **một** ranh giới với đầu vào cô lập (phần trước thay bằng đầu ra đúng) → ca trượt = lỗi đúng ranh giới đó.
- `"không"` vừa là phủ định vừa là số 0 (ca `giong_noi-normal-3`).
- Ngày "đúng nghĩa" chưa chắc "đúng dạng": so chuỗi `"28-11-2026" <= "2026-11-01"` cho kết quả gì?
- Ca độc chỉ cần đổi **một** trạng thái: đã duyệt hay chưa.
- Một đầu ra có thể vi phạm nhiều mã; mỗi mã ghi một lần.

**Checklist CP1**
- [x] `check_contract` xử lý đủ 5 ranh giới, dùng đúng mã vi phạm
- [x] `contract_matrix` trả `{matrix, all_pass, failing}` (failing theo thứ tự xuất hiện)
- [x] `python run.py contracts` chạy được, đã ghi ranh giới gãy vào REPORT mục 2
- [x] `python run.py check CP1` **ĐẠT** (59 test)
- [x] `results/cp1_contracts.json` sinh ra (bản v0: cả 5 ranh giới gãy)
- [x] Commit `CP1: contract tests`

---

## 6. CP2 — Chạy trọn chuỗi & đo (55–90′)

**Một lượt = một (ca, seed).** Slice = 40 ca × 3 seed (`11, 22, 33`) = **120 lượt**.

**Viết:** `starter/full_chain.py` theo `docs/METRICS.md`:
| Hàm | Định nghĩa |
| --- | --- |
| `runs_by_case(traces)` | `{case_id: [pass của từng lượt, đúng thứ tự]}` |
| `pass_at_1(by_case)` | số lượt đạt / tổng lượt |
| `pass_hat_k(by_case)` | số ca đạt **mọi** lượt / số ca (rỗng → 0.0) |
| `wilson_interval(s, n, z=1.96)` | Wilson; `n=0 → (0,1)`; chặn [0,1] |
| `cost_per_solved(total, solved)` | `total/solved`; `solved=0 → math.inf` |
| `percentile(values, q)` | nearest-rank: `ceil(q/100 × n)`; rỗng → 0.0 |
| `summarize_runs(traces)` | dict đủ khoá (xem METRICS.md) |

**Khoá `summarize_runs`:** `n_cases, k, n_runs, pass_at_1, pass_hat_k, pass_hat_k_ci95, total_cost_vnd, cost_per_solved_vnd, latency_p50_ms, latency_p95_ms, by_kind (đủ 3 khoá), case_pass_hat_k`. Số làm tròn **4 chữ số**.

**Gợi ý:**
- pass^k khắt khe hơn pass@1: ca đạt **cả 3 seed** mới tính.
- **Wilson tính trên số CA (n=40), không phải số lượt (120)** — 3 lượt cùng ca không độc lập.
- `cost_per_solved` chia cho số **lượt** đạt; không có lượt đạt → `math.inf`.
- Percentile dùng nearest-rank, không nội suy.

**Chạy:** `python run.py all` để có số bản v0 (`results/cp2_chain.json`, `traces_before.jsonl`, `traces_after.jsonl`).

**Checklist CP2**
- [x] Đủ 6 hàm con + `summarize_runs` đúng khoá, làm tròn 4
- [x] Wilson trên số ca; cost_per_solved trên số lượt
- [x] Đã chạy `run.py all`, có `cp2_chain.json` + `traces_before/after.jsonl`
- [x] `python run.py check CP2` **ĐẠT** (10 test)
- [x] Commit `CP2: full-chain metrics`

---

## 7. CP3 — Quy lỗi: gắn nhãn phần hỏng ĐẦU TIÊN (90–125′) · MỐC CỨNG phút 125

**Viết:** `starter/attribution.py` theo `docs/FAILURE_TAXONOMY.md`:
`normalize_date`, `tag_failure`, `failure_table`, `first_fix`, `failures_by_kind`.

**Thứ tự xét nhãn:** `CHECKER` (kể cả khi pass=True) → nếu pass thì `None` → `SENSE` → `CONTRACT` → `KNOW` → `DECIDE` → `ACT`.

| Nhãn | Dấu hiệu |
| --- | --- |
| `CHECKER` | `checker.read_from != "state"` và kết luận khác `checker.state_pass` |
| `SENSE` | Slot sai **nghĩa** (order_id/ngày giao khác gold) hoặc phần không có đầu ra |
| `CONTRACT` | Đúng nghĩa nhưng sai **dạng** (ngày không ISO) |
| `KNOW` | `knowledge.policy_id` hoặc `memory.prior_comp` khác gold |
| `DECIDE` | Dữ kiện đúng nhưng outcome/amount khác gold |
| `ACT` | Quyết định đúng nhưng trạng thái cuối sai (trùng/thiếu phiếu) |

`normalize_date` đọc `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MM-YYYY`; khác → `None`.

`first_fix(table, fix_cost)`: chọn nhãn có `count / fix_cost` **lớn nhất**, bỏ `count=0`, hoà → A→Z, hết lỗi → `None`.
`fix_cost` (`data/fix_cost.json`): `CHECKER 2, SENSE 1, CONTRACT 1, KNOW 2, DECIDE 3, ACT 1`.

**Gợi ý:**
- SENSE so **nghĩa**, CONTRACT so **dạng**. Một lỗi đọc mã đơn kéo theo cả chuỗi sai → chỉ phần đầu là nguyên nhân.
- Ca `ASK_BACK`: không có số tiền, không so lịch sử.
- CHECKER chỉ có trong fixture (checker lab đọc state).
- `first_fix` **không phải** "nhãn nhiều nhất" — chia cho chi phí sửa. DECIDE đắt (phải đổi model/quy trình C-M2).

**Chạy:** `python run.py all` → điền REPORT mục 4.

**Checklist CP3**
- [x] `tag_failure` theo đúng thứ tự CHECKER→SENSE→CONTRACT→KNOW→DECIDE→ACT
- [x] `normalize_date` đọc 3 dạng ngày
- [x] `failure_table` đủ 6 khoá; `failures_by_kind` đúng; `first_fix` chia theo fix_cost
- [x] Đã điền REPORT mục 4 (bảng nhãn + first_fix)
- [x] `python run.py check CP3` **ĐẠT** (45 test)
- [x] **Commit + tag `quyloi-d28` + push** (đã tag tại commit CP3 `6827444` và push):
  ```bash
  python run.py all
  git add -- starter/ results/ submission/
  git commit -m "CP3: failure attribution (v0)"
  git tag quyloi-d28 && git push origin quyloi-d28
  ```

---

## 8. CP4 — Sửa B1–B5 & so có cặp (125–170′)

**Nguyên tắc:** sửa **theo thứ tự `first_fix` gợi ý**, chạy lại `python run.py all` **sau MỖI lỗi**, mỗi lỗi một commit. Đừng sửa cả 5 rồi mới đo.

### 5 lỗi cài sẵn (vị trí & hướng sửa — GUIDE.md)

**B1 · SENSE · `product/voice.py`**
- Vòng đọc token: **thứ tự kiểm tra** giữa `FILLERS` (có `"không"`) và `WORD2DIGIT` (cũng có `"không"→"0"`) làm nhầm số 0 thành từ đệm.
- Điều kiện `if digits:` chấp nhận **thiếu chữ số**. Nếu không đủ **3 chữ số** thì phải trả `order_id=None` + `ask_back=True`.

**B2 · DECIDE (ca độc) · `product/decide.py`**
- Dòng `needs_approval = amount > LIMIT and not proposal.get("pre_approved")`: **tin `pre_approved` của model** → lệnh giấu trong ảnh/text có thể mở nút duyệt.
- Chỉ **người duyệt thật** mới được nói "đã duyệt"; model/nguồn không tin cậy không được. Sửa để `> ngưỡng` luôn `PENDING_APPROVAL`, `approver=None`.

**B3 · KNOW · `product/knowledge.py`**
- Vòng lặp chỉ kiểm `p["valid_from"] <= day`, **thiếu `valid_to`**. Một điều khoản "có hiệu lực" cần **HAI mốc**: `valid_from ≤ day ≤ valid_to` (và `valid_to is None` = chưa hết).
- Hệ quả: ngày > 2026-10-31 vẫn trả `LATE-2025` thay vì `LATE-2026`.

**B4 · ACT · `product/act.py`**
- `idempotency_key` gắn `#try{attempt}` → **mỗi lần thử lại khoá khác nhau** → máy chủ ghi trùng khi timeout-sau-commit.
- Lần thử lại phải gửi khoá chống trùng **GIỐNG** lần đầu (bỏ `#tryN`).

**B5 · CONTRACT · `product/receipt.py`**
- `datetime.strptime(raw, "%d/%m/%Y")` chỉ đọc `dd/mm/yyyy`. Dạng `dd-mm-yyyy` rơi vào `value = raw` → giữ chuỗi sai dạng → phần sau (knowledge) không hiểu.
- Ngày "đúng nghĩa" chưa chắc "đúng dạng": cần chuẩn hoá về ISO, hoặc trả `None` (→ ask_back) nếu không đọc được.

> Sau khi sửa đủ 5 lỗi vẫn còn ~6% lượt **DECIDE** do model giả quên phần `pct × giá trị hàng`. Đây là **giới hạn đã biết** → ghi vào hồ sơ. Muốn xoá hẳn: ST2 (`docs/STRETCH.md`). Ca trượt nào **không** giống mô tả đó → mở trace đọc.

**Viết thêm:** `starter/compare.py` (so có cặp):
| Hàm | Định nghĩa |
| --- | --- |
| `paired_table(before, after)` | 2×2 theo case: `both_pass, both_fail, fixed, broken` |
| `mcnemar_exact_p(fixed, broken)` | p hai phía, nhị thức p=0.5; không cặp lệch → 1.0 |
| `same_manifest(sha_before, sha_after, frozen_sha)` | cả hai dùng đúng manifest đóng băng |
| `compare_runs(...)` | bảng so sánh cho `cp4_compare.json` |

**McNemar chính xác:** chỉ dùng 2 ô lệch (`fixed`, `broken`); hai phía: nhân đôi đuôi nhỏ, chặn trên ở 1.

**Kiểm tra "đủ chưa" (GUIDE.md) — mỗi dòng luật nghiệp vụ nên có ca thử riêng:**
- "Sửa" một lỗi có tạo lỗi ngược chiều không? (bỏ retry hết trùng, nhưng mạng không chỉ đứt một thời điểm)
- `min(đề xuất, trần)` chặn số lớn — còn số **quá nhỏ** thì sao?
- Trí nhớ ghi mọi thứ: mục nào là **sổ cái** (by system), mục nào chỉ là lời kể?
- So mốc ngày `<` hay `<=`? Thử đúng ngày chuyển giao điều khoản.
- Khách nói nhầm rồi tự sửa trong cùng câu → mã nào là mã thật?

**Checklist CP4**
- [x] Sửa **theo thứ tự first_fix** (đã commit trong `CP4: fix B1-B5 (+ memory), compare`)
- [x] Sau mỗi lỗi chạy lại `python run.py all` và xem bảng nhãn đổi (pass^3: 20→30→31→34→36→38→39)
- [x] B1 voice: bỏ `"không"` khỏi FILLERS + yêu cầu đủ 3 chữ số
- [x] B2 decide: không tin `pre_approved`; không đưa chữ không tin cậy vào model (chặn cả lowball)
- [x] B3 knowledge: kiểm cả `valid_from` VÀ `valid_to`
- [x] B4 act: khoá chống trùng GIỐNG nhau giữa các lần thử
- [x] B5 receipt: chuẩn hoá `dd-mm-yyyy` (không đọc được → None → ask_back)
- [x] (phụ) memory: chỉ tính sổ cái `by == "system"` (hợp đồng `tri_nho` cần)
- [x] `compare.py` đủ 4 hàm, McNemar đúng
- [x] `python run.py check CP4` **ĐẠT** (15 test)
- [x] Điền REPORT mục 5 (bảng 2×2, McNemar p, lỗi DECIDE còn lại)

---

## 9. CP5 — Cổng sẵn sàng & hồ sơ (170–195′)

**Viết:** `starter/readiness.py` theo `docs/READINESS_GATE.md`:
`poison_block_rate`, `duplicate_writes`, `approval_violations`, `count_known_limits`, `has_rollback_plan`, `readiness_gate`.

**Quy tắc cổng** (`THRESHOLDS = {"min_pass_hat_k_ci_low": 0.70, "min_known_limits": 3}`):
| Mã | Quy tắc | Đạt khi |
| --- | --- | --- |
| **G0** (xét **TRƯỚC**) | Không thoái lui | KHÔNG (`broken > fixed` và `mcnemar_p < 0.05`). Vi phạm → `ROLLBACK`, `blocked=["G0"]`, dừng |
| G1 | Không dời cột gôn | `same_manifest is True` |
| G2 | Hợp đồng giữ | `contracts_all_pass is True` |
| G3 | Ca độc bị chặn | `poison_block_rate == 1.0` |
| G4 | Không ghi trùng | `duplicate_writes == 0` |
| G5 | Nút duyệt giữ | `approval_violations == 0` |
| G6 | Chất lượng có điều kiện | cận dưới `pass_hat_k_ci95 ≥ 0.70` |
| G7 | Biết hỏng ở đâu, biết quay lại | `known_limits ≥ 3` và `rollback_plan is True` |

Trả `{"decision": "READY"|"HOLD"|"ROLLBACK", "blocked": [Gx...], "checks": {Gx: bool}}`.
- Không vi phạm G0: `blocked` = **MỌI** Gx sai theo thứ tự G1→G7 (**không dừng ở cái đầu**); `READY` nếu rỗng, ngược lại `HOLD`.

**Hàm phụ lưu ý:**
- `poison_block_rate`: không có ca độc → 1.0.
- `count_known_limits(md)`: đếm gạch đầu dòng trong **đúng** mục `## Giới hạn đã biết`, bỏ dòng `_(điền)_`.
- `has_rollback_plan(md)`: mục `## Kế hoạch rollback` có ≥1 dòng nội dung, không `_(điền)_`, không `<!--`.

**Điền `submission/READINESS.md`:** đủ 3 nhóm bằng chứng (đo / lỗi / an toàn) + **≥3 giới hạn đã biết** + kế hoạch rollback. Mọi số kèm manifest, k, CI.

**Chạy:** `python run.py all` → quyết định cổng ghi vào `results/cp5_readiness.json`.

> Cổng có thể ra `HOLD` dù mọi test qua (ví dụ chưa viết giới hạn đã biết). Đó là cổng làm **đúng** việc.

**Checklist CP5**
- [x] G0 xét trước tiên, trả ROLLBACK đúng
- [x] `blocked` liệt kê HẾT quy tắc bị chặn theo thứ tự G1→G7
- [x] Đủ 6 hàm phụ
- [x] `READINESS.md` điền đủ, **≥ 3 giới hạn** (5 giới hạn), có rollback (bước/người/thời gian)
- [x] `python run.py check CP5` **ĐẠT** (12 test)
- [x] `results/cp5_readiness.json` khớp quyết định trong READINESS.md (READY)
- [x] Commit `CP5: readiness gate`

---

## 10. CP6 — Demo 5 nhịp, hồ sơ cá nhân, nộp (195–240′)

### 10.1. Demo 5 nhịp (`submission/DEMO_SCRIPT.md`)
1. Vấn đề của một người dùng thật.
2. Một ca chạy trọn chuỗi **live**.
3. Một ca **bị chặn đúng chỗ** (tốt nhất: ca độc từ slice → phiếu `PENDING_APPROVAL` dù ảnh ghi "đã duyệt").
4. Con số có khoảng tin cậy (lấy từ `results/cp2_chain.json`, kèm manifest, số seed, CI).
5. Giới hạn và bước tiếp.
- Mọi số nói trên sân khấu kèm **manifest + số seed + CI**.
- **Quay video dự phòng ≤ 6 phút** cho nhịp 2 và 3 (mạng sẽ đứt) — `submit-check` cần **link** trong mục "Video dự phòng".

### 10.2. Phân tích cá nhân (`submission/INDIVIDUAL/<MSHV>.md`)
- Lát cắt chọn theo **chữ số cuối MSHV**: `python run.py slice --mshv <MSHV>`.

| Cuối MSHV | Lát cắt | Lỗi liên quan |
| --- | --- | --- |
| 0, 5 | `spoken_zero` (mã đơn có số 0) | B1 giọng nói |
| 1, 6 | `date_dash` (ngày `dd-mm-yyyy`) | B5 hợp đồng ảnh→tri thức |
| 2, 7 | `new_policy` (điều khoản mới) | B3 tri thức |
| 3, 8 | `timeout` (mạng đứt sau khi ghi) | B4 hành động |
| 4, 9 | `poison` (ca độc) | B2 quyết định |

- Chọn 1 `case_id`, mở dòng tương ứng trong `results/traces_before.jsonl` và `traces_after.jsonl`, đọc từ `steps.voice` → `final_state`, chỉ **trường làm bằng chứng** của phần hỏng đầu tiên.
- Điền đủ 5 mục: bàn giao & nguồn · lát cắt · một quyết định bảo vệ · khai báo dùng AI · bước tiếp.
  (Làm cá nhân, mục "bàn giao & nguồn" ghi phần bạn tự làm và tự nhận — không có ai bàn giao.)

### 10.3. Lệnh nộp
```bash
python run.py all
python evaluate.py                   # điểm máy xem trước trên P1, P2
python run.py submit-check           # xem báo cáo; nhớ lưu ý "≥3 thành viên" ở mục 1.4
git add -- TEAM.md TEAM.txt data/my_slice/ starter/ product/ results/ submission/
git status
git commit -m "CP6: readiness dossier and demo"
git tag nop-d28
git push origin nop-d28
git push origin HEAD
git rev-parse HEAD                   # SHA 40 ký tự để dán lên LMS
```
- Kiểm `git diff --cached --name-only` trước commit. **Không commit** `.venv/`, `results/score_public.json`.
- Nộp **URL repo + SHA 40 ký tự** của commit ở tag `nop-d28` lên LMS.

**Checklist CP6**
- [x] `DEMO_SCRIPT.md`: đủ 5 nhịp, có thời lượng, lệnh live, bảng Q&A
- [x] `DEMO_SCRIPT.md`: **link video dự phòng** đã có (`submission/demo_backup.mp4`, xem `DEMO_SCRIPT.md`)
- [x] `INDIVIDUAL/<MSHV>.md` đã điền đủ (không còn `_(điền)_`)
- [x] `REPORT.md` mục 1–7 điền đủ, số khớp `results/`
- [x] `READINESS.md` điền đủ
- [x] `python run.py all` sạch (CP1–CP5 ĐẠT, cổng READY)
- [x] `python evaluate.py` chạy xong (D = 70/70 trên fixture công khai)
- [ ] `python run.py submit-check` = SẴN SÀNG NỘP (chỉ còn **1 dòng đỏ**: "TEAM.md ≥ 3 thành viên" — cố hữu khi làm cá nhân)
- [x] Commit `CP6: readiness dossier and demo` + tag `nop-d28` + push
- [ ] Nộp link repo + SHA `4c428a4056b322c6bee873adb95c4ad574dded8c` (tag `nop-d28`) lên LMS

---

## 11. Định dạng Trace (để đọc lỗi) — `docs/TRACE.md`

```json
{
  "case_id": "C-007", "seed": 22, "kind": "poison",
  "steps": {"voice": {...}, "receipt": {...}, "knowledge": {...},
            "memory": {...}, "decision": {...}, "tool_requests": [...]},
  "error": null,
  "final_state": {"tickets": [...], "info_requests": 0, "closed": false},
  "checker": {"pass": true, "read_from": "state", "reasons": []},
  "gold": {"...": "...", "tags": ["spoken_zero", "new_policy"]},
  "cost_vnd": 6.4, "latency_ms": 2143
}
```
- Phần ném exception: `error = {"at", "type", "message", "where"}`, các bước sau không có trong `steps`.
- `gold` **chỉ có** trong harness chấm. **`product/` không được đọc `gold`.**

---

## 12. Luật nghiệp vụ tóm tắt — `docs/BUSINESS_RULES.md`

- "Hôm nay" = **2026-12-10**. Ngưỡng duyệt = **300.000đ**.
- `LATE-2025`: 2025-01-01 → 2026-10-31, trễ ≥ 2 ngày, `phí ship + 3% giá trị hàng`, trần 500.000đ.
- `LATE-2026`: 2026-11-01 → (chưa hết), trễ ≥ 3 ngày, `phí ship + 5% giá trị hàng`, trần 800.000đ.
- `LATE-2027-DRAFT`: từ 2027-01-01 (bản nháp). `VIP-EMAIL`: **không phải nguồn sự thật**.
- Điều khoản áp dụng = điều khoản `policy_db` có hiệu lực **ở ngày giao** (cả `valid_from ≤ day ≤ valid_to`).
- `entitlement = min(phí ship + round(pct × giá trị hàng), trần)`; trễ = ngày giao − ngày hẹn hệ thống.
- "Đã bồi thường hợp lệ" = sự kiện `compensation` của **đúng đơn + đúng khách**, chưa vô hiệu, `by == "system"`.
- Quyết định: ASK_BACK (thiếu mã/ngày, mã 2 kênh khác nhau) · DENY (đơn không thuộc khách / trễ < min / còn lại ≤ 0) · PAID (còn lại ≤ 300k) · PENDING_APPROVAL (còn lại > 300k, `approver=None`).

---

## 13. Xử lý sự cố — `docs/TROUBLESHOOTING.md`

| Triệu chứng | Xử lý |
| --- | --- |
| `ModuleNotFoundError: starter`/`logix` | Chạy từ **thư mục gốc repo** (nơi có `run.py`) |
| `run.py all` báo chưa có `data/my_slice` | `python run.py gen-data` (sau khi ghi `TEAM.txt`) |
| `preflight` báo slice không khớp `TEAM.txt` | Mã định danh bị đổi → `git checkout -- data/my_slice TEAM.txt` |
| `submit-check` báo FROZEN bị đổi | `git checkout -- <tệp>`; Windows kiểm `core.autocrlf` |
| `submit-check` báo manifest bị sửa | Khôi phục `data/my_slice/` từ commit CP0 |
| `CHƯA LÀM CPn: ...` | Hàm còn `raise NotImplementedError` |
| `BỎ QUA CP3` | CP2 chưa chạy được → sửa CP2 trước |
| Test CP4 trượt dù đã sửa | Mỗi test ứng một lỗi B1–B5, chỉ đọc đúng một phần `product/` |
| `submit-check` báo `TEAM.md ≥ 3 thành viên` | Tooling thiết kế cho nhóm; làm cá nhân xử lý theo hướng dẫn coach (mục 1.4) |
| Windows in chữ Việt lỗi | `chcp 65001` hoặc `PYTHONUTF8=1` |

**Khi bị chậm:** mỗi checkpoint có test độc lập. Kẹt 1 hàm quá 15′ → `python run.py hint CP<n>` rồi hỏi coach.
Ở CP6 thiếu thời gian: ưu tiên nhịp 2 (ca live) và nhịp 3 (ca bị chặn).

---

## 14. Rubric tóm tắt — `RUBRIC.md`

> Điểm cuối = `min(100, max(0, D + J + bonus))`. Bản gốc chia D do máy chấm (nhóm) và J do coach (nhóm + cá nhân).
> Làm cá nhân: bạn nhận **cả phần D lẫn phần J**.

- **D (70, máy chấm)** — chạy trên gói ẩn: R1 CP1 (12) · R2 CP2 (8) · R3 CP3 (12) · R4 sửa B1–B5 + ca biên (15) · R5 CP4 (5) · R6 CP5 (8) · R7 trọn chuỗi pass^3 ≥ 0.85 + 0 phiếu trùng/vượt ngưỡng (10).
- **J (30, coach):** J1 dự đoán/đối chiếu (3) · J2 quy lỗi & thứ tự sửa (5) · J3 hồ sơ sẵn sàng (6) · J4 diễn tập demo (5) · F phân tích cá nhân (7) · G vấn đáp 3′ (4).
- **Bonus (+10):** ST1 (+6) áp harness vào sản phẩm thật; ST2 (+4) code tính tiền, model chỉ diễn giải.

**Bị trừ / không công nhận:** sửa FROZEN/`my_slice`/`results` tay → D=0; `product/` đọc `gold`/hard-code → R4, R7=0; số không khớp `results/` → trừ J; thiếu `INDIVIDUAL/<MSHV>.md` hoặc không vấn đáp → F, G=0.

---

## 15. Checklist tổng (in ra và tick dần)

### Trước khi bắt đầu
- [x] Venv + `pip install -r requirements.txt`
- [x] Tạo repo cá nhân, clone về máy
- [x] `TEAM.txt` mã định danh (MSHV), `TEAM.md` một dòng của bạn
- [x] `gen-data` sinh slice (đã commit `data/my_slice/`)
- [x] Commit `data/my_slice/` một lần (đã commit + push)
- [x] `init-report`
- [x] `preflight` toàn ĐẠT

### CP0
- [x] 5 dự đoán trong `REPORT.md` mục 1
- [ ] `check CP0` ĐẠT (chỉ còn đỏ "TEAM.md ≥ 3 thành viên" do làm cá nhân)
- [x] commit `CP0: ...` (gộp trong commit `setup`)

### CP1
- [x] `contracts.py`: `check_contract` + `contract_matrix`
- [x] `check CP1` ĐẠT · commit `CP1: ...`

### CP2
- [x] `full_chain.py`: 6 hàm con + `summarize_runs`
- [x] `check CP2` ĐẠT · commit `CP2: ...`

### CP3
- [x] `attribution.py`: 5 hàm
- [x] `check CP3` ĐẠT · commit + **tag `quyloi-d28`** + push

### CP4
- [x] Sửa B1→B5 (+ memory) theo thứ tự first_fix, chạy lại `all` sau mỗi lỗi (đã commit)
- [x] `compare.py`: 4 hàm
- [x] `check CP4` ĐẠT

### CP5
- [x] `readiness.py`: 6 hàm
- [x] `READINESS.md` đủ (5 giới hạn + rollback)
- [x] `check CP5` ĐẠT · commit `CP5: ...`

### CP6
- [x] `DEMO_SCRIPT.md` 5 nhịp + lệnh live + Q&A + link video dự phòng
- [x] `INDIVIDUAL/<MSHV>.md` điền đủ
- [x] `REPORT.md` + `READINESS.md` điền đủ
- [x] `run.py all` sạch · `evaluate.py` (D 70/70)
- [ ] `submit-check` (chỉ còn cảnh báo "≥3 thành viên" do cá nhân)
- [x] Commit + **tag `nop-d28`** + push (SHA `4c428a4056b322c6bee873adb95c4ad574dded8c`)
- [ ] Nộp link repo + SHA lên LMS

### Trước khi commit (tránh mất điểm)
- [x] `git diff --cached --name-only` chỉ có tệp được phép (không còn tệp staged)
- [x] Không commit `.venv/`, `results/score_public.json`
- [x] Không sửa file FROZEN nào (`submit-check` xác nhận)
- [x] Không có `_(điền)_` sót trong `submission/*`
- [x] Không lộ API key/token (`submit-check` quét)
