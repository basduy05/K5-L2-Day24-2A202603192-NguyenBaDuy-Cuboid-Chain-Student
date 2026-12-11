# Kế hoạch thực hiện Day 24 · Dây chuyền cuboid (Nhóm 4 thành viên)

Tài liệu này là kế hoạch chi tiết cho buổi thực hành **Day 24 · Dây chuyền cuboid (240 phút)**, bám sát `README.md`, `TEAM.md`, `ngay-24/lab-24.md`, `CHECKPOINTS.md`, `RULES.md`, `SUBMISSION.md` và `RUBRIC.md`.

**Dữ liệu đã chọn theo yêu cầu Nhật Anh:** chỉ dùng `sequence_04`, 24 frame chia L1–L4, mỗi phần 6 frame. Xem [bảng phân công và lệnh upload local](ngay-24/sequence04.md). Lịch hai vòng đã tạo trong `ket-qua/schedule.csv` và `ket-qua/schedule_r2.csv`; frame list nằm trong `ket-qua/frame_lists/`. Trạng thái hiện tại: đã đủ snapshot hai vòng và hồ sơ nộp theo checkpoint; QC 5 là Rework, chưa có số Gold. Xem ket-qua/member_report_v1.md và ket-qua/decision.md. Lịch dưới đây giữ làm kế hoạch ban đầu.

---

## 1. Danh sách thành viên, mã vai & phân công trách nhiệm

Quy định bài lab yêu cầu dùng **bí danh / mã vai** khi ghi nhật ký lỗi và báo cáo (tuyệt đối **không xếp hạng người kiểm** để tránh bị trừ 5 điểm). Nhóm thống nhất thứ tự 4 mã vai cố định ở cả hai vòng: **`NA BD DC MH`**.

| Thành viên | MSSV | Mã vai | Phần việc làm Tác giả (T) | Đầu mối trách nhiệm chính (`TEAM.md`) |
| :--- | :--- | :---: | :--- | :--- |
| **Hoàng Nhật Anh** | `2A202603183` | `NA` | **L1** (6 frame đầu) | **Guideline & mã lỗi** (`guideline_v0.md`, `cr_form.csv`, `guideline_v1.md`) |
| **Nguyễn Bá Duy** | `2A202603192` | `BD` | **L2** (6 frame tiếp) | **Sprint script & Cổng QC** (`checks.py`, `script_eval`, `bev_viz`, `script_report.md`, quản lý Git/fork) |
| **Nguyễn Đức Cường** | `2A202603040` | `DC` | **L3** (6 frame tiếp) | **Gom audit & snapshot** (`session.md`, `schedule*.csv`, `audit_log_r1/r2.csv`, `snapshots/*`, chạy `labkit`) |
| **Phạm Mạnh Hùng** | `2A202603240` | `MH` | **L4** (6 frame cuối) | **Nghiệm thu QC 5 & Trình bày** (`qc5.csv`, `qc5-frames.csv`, `decision.md`/`qc5.pdf`, `gold_report.md`, `present.pdf`) |

### Ma trận chuyền máy T → K1 → K2 (khớp `scripts/session.py`)

Theo bài gốc, mỗi phần việc nằm trên máy Tác giả. **Cập nhật theo yêu cầu NA ngày 10/12/2026:** nhóm làm từ xa, kiểm ngoại tuyến bằng snapshot và cùng Data-VF. Khi lưu trên bản CVAT local riêng, giữ nguyên đầu vào, xuất ID server thực của bản local và kèm bảng ánh xạ ID. Audit vẫn dùng ID của snapshot đầu vào đúng lượt. Không coi bản local là bằng chứng task trên máy tác giả đã được sửa. Xem `ket-qua/review_provenance.md` để xác định nguồn từng snapshot.

| Phần việc | Tác giả (T) | Vòng 1: K1 → K2 | Vòng 2: K1 → K2 *(đổi chỗ K1/K2)* |
| :---: | :---: | :---: | :---: |
| **L1** | `NA` (máy Nhật Anh) | `BD` → `DC` | `DC` → `BD` |
| **L2** | `BD` (máy Bá Duy) | `DC` → `MH` | `MH` → `DC` |
| **L3** | `DC` (máy Đức Cường) | `MH` → `NA` | `NA` → `MH` |
| **L4** | `MH` (máy Mạnh Hùng) | `NA` → `BD` | `BD` → `NA` |

---

## 2. Chuẩn bị trước giờ thực hành (Pre-flight · 15 phút trước buổi)

Cả 4 máy cùng thực hiện song song:

1. **GitHub Fork (`BD` tạo/quản lý, 3 bạn còn lại nhận lời mời collaborator):**
   - Đảm bảo fork để **Public**, đặt tên chuẩn theo `SUBMISSION.md` (ví dụ `K5-L2-DAY24-TenNhom-CuboidChain`).
   - Cả 4 thành viên clone từ cùng URL fork của nhóm.
2. **Kiểm tra CVAT local & cài đúng `cvat-sdk` (cả 4 máy):**
   - Mở `http://localhost:8080/api/server/about` để xem `version` (cần CVAT nhánh 2.x từ `2.83` trở lên).
   - Cài SDK trùng 2 số đầu với CVAT local (và cài cả vào môi trường repo Day 14 nếu dùng venv riêng):
     ```powershell
     python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
     python -c "from importlib.metadata import version; print(version('cvat-sdk'))"
     ```
3. **Giải nén Data-VF & kiểm tra kết nối (cả 4 máy):**
   - Giải nén ZIP `Data-VF` của Coach vào `data/` hoặc **ngoài repo** (không commit BIN/PCD, ảnh camera, ảnh BEV).
   - Chạy lệnh kiểm setup:
     ```powershell
     python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
     ```
   - Chỉ chuyển sang T1 khi terminal báo **Sẵn sàng**.

---

## 3. Kế hoạch chi tiết từng chặng (240 phút · 14:00 – 18:00)

### Chặng 1: T1–T2 · Chia vai, Guideline v0 & Pre-label (`14:00 – 14:45`)

- **14:00 – 14:10 · Chốt danh sách frame & lịch (`DC` chủ trì):**
  1. Dùng **24 mã frame của `sequence_04`** đã chọn theo yêu cầu Nhật Anh trong `ket-qua/frame_lists/frames_all.txt` (6 frame × 4 người). Giữ đúng thứ tự L1–L4; danh sách riêng từng người nằm trong cùng thư mục. Nhóm tự chọn frame, chưa có frame bẫy do Coach chỉ định.
  2. Chạy lệnh tạo lịch vòng 1:
     ```powershell
     python scripts/session.py ket-qua/frame_lists/frames_all.txt NA BD DC MH --out ket-qua/schedule.csv
     ```
  3. `ket-qua/session.md` đã ghi SHA256 và cách chọn dàn đều `round(i * 59 / 23)`, không dùng số ngẫu nhiên. SEED và mã nhóm của Coach chưa được cấp; chỉ cập nhật khi có thông tin thật. Seed lấy mẫu QC 5 ghi riêng khi chốt kế hoạch lấy mẫu.
  4. Khi có mã nhóm, điền vào `TEAM.md` và đồng bộ sang `ket-qua/TEAM.md`.

- **14:10 – 14:35 · Viết Guideline v0 (`NA` chủ trì, `MH` góp ý):**
  - Tạo `ket-qua/guideline_v0.md` dài **tối đa 1 trang** (yêu cầu Rubric để đạt trọn 10 điểm).
  - Bắt buộc có **ít nhất 5 Rule ID đo được**, ví dụ:
    - `R1`: Hướng đầu xe xác nhận bằng camera/đèn hậu (sai lệch yaw ≤ 30°, tuyệt đối không ngược đầu > 90°).
    - `R2`: Đáy hộp chạm mặt đất trong Side view (sai số đáy ≤ 0.20 m).
    - `R3`: Kích thước dài/rộng/cao ôm sát điểm LiDAR và phần thân suy luận từ camera (sai số từng chiều ≤ 15%).
    - `R4`: Số điểm LiDAR tối thiểu trong hộp theo từng lớp.
    - `R5`: Quy tắc gắn nhãn vật bị che khuất (`occluded`) và phạm vi kiểm soát trong 50 m.
  - Thống nhất bảng mã lỗi **E1–E8**, mức **`nang`/`chinh`/`nhe`** và quy ước cột `nguon_loi` (`T`/`K1`/`PL`) để cả nhóm ghi audit đồng nhất. Bảng mã lỗi định nghĩa E2 khi đáy lệch > 0,30 m; mốc 0,20 m ở trên là mục tiêu chặt hơn, đồng thời rubric Gold chấm sai số đáy trung bình ≤ 0,20 m.

- **14:10 – 14:45 · Tạo task CVAT 3D, nạp Pre-label & xuất `r0` (cả 4 người làm trên máy của mình cho `L1–L4`):**
  1. Dùng file `ket-qua/frame_lists/frames_L<n>.txt` của mình, khớp cột `frames` trong `ket-qua/schedule.csv`. Khi chạy PointPillars bên repo Day 14, dùng chính danh sách này (chép sang hoặc truyền đường dẫn đầy đủ).
  2. Nếu chưa có task, dùng script trong repo này để kiểm và tạo task CVAT 3D. Mỗi tác giả chạy trên máy của mình, thay `L1` bằng phần việc tương ứng. Script tạo một job, đủ 6 point cloud và 42 ảnh camera, giữ nguyên task/annotation đã có nếu chạy lại với cùng tên:
     ```powershell
     python scripts/upload_cvat.py --part L1 --dry-run
     python scripts/upload_cvat.py --part L1 --user TEN_DANG_NHAP
     ```
  3. Chạy PointPillars bên repo Day 14 để tạo `local/pp_L<n>.json`, chép sang `local/` của repo Day 24, nạp vào task trống và xuất snapshot gốc `r0`:
     ```powershell
     python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
     python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task TASK_ID
     python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task TASK_ID --out ket-qua/snapshots/r0_L1.csv
     ```
  - **Đầu ra chốt 14:45:** `ket-qua/session.md`, `ket-qua/schedule.csv`, `ket-qua/guideline_v0.md`, và 4 snapshot `ket-qua/snapshots/r0_L1.csv` → `r0_L4.csv`.

---

### Chặng 2: T3 · Kiểm chéo Vòng 1: T → K1 → K2 (`14:45 – 15:30`)

Thực hiện 3 nhịp đồng bộ (~15 phút/nhịp) để tối ưu thời gian:

1. **Nhịp 1 (`14:45 – 15:00`) · Tác giả (T) tự sửa trên máy mình:**
   - `NA` sửa L1 | `BD` sửa L2 | `DC` sửa L3 | `MH` sửa L4.
   - Tập trung: xoay hướng đầu ở **Top** (so đèn hậu/camera), hạ đáy ở **Side** (kéo trong lòng hộp để giữ chiều cao), nới kích thước ở **Front**, và thêm vật bị PointPillars bỏ sót.
   - Lưu trên CVAT và xuất ngay: `ket-qua/snapshots/r1_L<n>_T.csv`.

2. **Nhịp 2 (`15:00 – 15:15`) · Kiểm lần 1 (K1) sang máy T:**
   - `BD` → máy `NA` (L1) | `DC` → máy `BD` (L2) | `MH` → máy `DC` (L3) | `NA` → máy `MH` (L4).
   - Ghi audit ngay khi phát hiện lỗi theo mẫu `templates/audit_log_r1.csv` (`round=1`, `luot=2`, dùng đúng `box_id` trong `r1_L<n>_T.csv`, điền đủ `ma_loi`, `muc`, `da_sua`, `nguon_loi`, `ghi_chu` kèm bằng chứng quan sát được).
   - Lưu trên CVAT và xuất ngay: `ket-qua/snapshots/r1_L<n>_K1.csv`.

3. **Nhịp 3 (`15:15 – 15:30`) · Kiểm lần 2 (K2) sang máy T:**
   - `DC` → máy `NA` (L1) | `MH` → máy `BD` (L2) | `NA` → máy `DC` (L3) | `BD` → máy `MH` (L4).
   - Ghi audit (`round=1`, `luot=3`, dùng đúng `box_id` trong `r1_L<n>_K1.csv`).
   - Lưu trên CVAT và xuất ngay: `ket-qua/snapshots/r1_L<n>_K2.csv`.

- **Đầu ra chốt 15:30 (`DC` gom file & kiểm tra):**
  - Gom đủ 16 snapshot vòng 1 vào `ket-qua/snapshots/` và gộp nhật ký thành `ket-qua/audit_log_r1.csv` (đảm bảo ≥ 90% dòng có mã lỗi, mức, bằng chứng).
  - Chạy kiểm tra mốc vòng 1 và tính chi phí sửa cho cả 4 phần việc:
    ```powershell
    python -m labkit --checkpoint round-1
    python scripts/prelabel.py cost ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv
    python scripts/prelabel.py cost ket-qua/snapshots/r0_L2.csv ket-qua/snapshots/r1_L2_K2.csv
    python scripts/prelabel.py cost ket-qua/snapshots/r0_L3.csv ket-qua/snapshots/r1_L3_K2.csv
    python scripts/prelabel.py cost ket-qua/snapshots/r0_L4.csv ket-qua/snapshots/r1_L4_K2.csv
    ```

---

### Chặng 3: T4–T5 · Sprint Script, Phân tích điểm yếu & Duyệt Guideline v1 (`15:30 – 16:30`)

Chia 2 nhánh làm song song trong 60 phút:

- **Nhánh A · Sprint Script (`BD` chủ trì, `DC` hỗ trợ kiểm chứng cờ):**
  1. Copy `scripts/checks_starter.py` thành `ket-qua/checks.py`.
  2. Viết thêm **ít nhất 3 hàm `rule_*` mới** (tổng ≥ 6 luật) nhắm thẳng vào các lỗi xuất hiện trong `audit_log_r1.csv` (gợi ý: chồng lấn BEV-IoU giữa các hộp, tỷ lệ dài/rộng bất thường theo lớp, độ cao/tọa độ z bất thường, ngưỡng điểm LiDAR riêng cho từng lớp).
  3. Chạy đánh giá script & tổng hợp audit vòng 1:
     ```powershell
     python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
     python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
     ```
  4. Với các cờ `khop_audit=0`, dựng ảnh BEV cục bộ để xác minh là cờ nhầm hay lỗi bỏ sót:
     ```powershell
     python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --checks ket-qua/checks.py --out ket-qua/bev/r1_L1_T
     ```
  5. Viết `ket-qua/script_report.md`: ghi rõ **Recall và Precision kèm tử số/mẫu số** (giữ `null` nếu mẫu số = 0 và giải thích lý do), minh họa từng luật mới (nếu dùng ca tự tạo thì ghi tách riêng ngoài số đo thật).

- **Nhánh B · Điểm yếu, Change Request & Guideline v1 (`NA` & `MH` chủ trì; cả nhóm họp duyệt lúc 16:15):**
  1. Lập `ket-qua/member_report_v0.md` từ `audit_report_r1.json`:
     - Chỉ ra điểm yếu có số liệu cụ thể của từng mã vai (`NA`, `BD`, `DC`, `MH`).
     - **Chốt trước vòng 2 cho từng người:** 1 chỉ số + 1 mục tiêu cải thiện **khác số vòng 1** (cùng định nghĩa, đơn vị, cơ sở so sánh, ví dụ số lỗi/10 hộp) + hành động đo được. Đây là căn cứ tính **7 điểm cải thiện** của Rubric.
   2. `NA` gửi **≥ 3 đề xuất đổi quy tắc** vào `ket-qua/cr_form.csv` (theo mẫu `templates/cr_form.csv`), có số liệu và frame/hộp làm bằng chứng. Coach duyệt ≥ 1 đề xuất; chỉ áp dụng những đề xuất đã duyệt.
  3. `NA` hoàn thiện `ket-qua/guideline_v1.md` kèm **Changelog ghi rõ `de_xuat_id` đã duyệt** cho từng thay đổi.
  4. `DC` tạo lịch vòng 2:
     ```powershell
     python scripts/session.py ket-qua/frame_lists/frames_all.txt NA BD DC MH --round 2 --out ket-qua/schedule_r2.csv
     ```

---

### Chặng 4: T6 · Kiểm chéo Vòng 2 có Cổng QC (`16:30 – 17:10`)

Giữ nguyên Tác giả và 6 frame, **đổi chỗ K1 và K2**, bổ sung **Cổng QC (`checks.py`)** trước khi chuyền máy:

- **Thao tác Cổng QC sau mỗi lượt (T và K1):**
  ```powershell
  python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out local/flags_r2_L1_T.csv
  ```
  - Kiểm tra lại các cờ trên CVAT: sửa nếu đúng lỗi hoặc ghi lý do giữ lại nếu là cờ nhầm, sau đó xuất đè snapshot cuối của lượt đó trước khi chuyền máy.
  - Khi ghi `ket-qua/audit_log_r2.csv` (mẫu `templates/audit_log_r2.csv`), điền đầy đủ cột `co_bi_script_co` (`1`/`0`).

- **Lịch chạy 3 nhịp vòng 2:**
  1. **16:30 – 16:43 (T sửa theo Guideline v1 + Cổng QC):** Xuất `r2_L1_T.csv` → `r2_L4_T.csv`.
  2. **16:43 – 16:56 (K1 mới sang máy T + Cổng QC):** `DC`→L1, `MH`→L2, `NA`→L3, `BD`→L4. Xuất `r2_L1_K1.csv` → `r2_L4_K1.csv`.
  3. **16:56 – 17:10 (K2 mới sang máy T):** `BD`→L1, `DC`→L2, `MH`→L3, `NA`→L4. Xuất `r2_L1_K2.csv` → `r2_L4_K2.csv`.

- **Đầu ra chốt 17:10:**
  - **KHÓA bản nhãn v1** = 4 file `ket-qua/snapshots/r2_L1_K2.csv` → `r2_L4_K2.csv`.
  - `BD` chạy đo lại vòng 2:
    ```powershell
    python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
    python scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
    ```
  - `NA` và cả nhóm hoàn thiện `ket-qua/member_report_v1.md`: tính tỷ lệ đạt mục tiêu từng người `clamp((v2 - v1) / (muc_tieu - v1), 0, 1)` và giải thích thay đổi về vai/số hộp/quy tắc.

---

### Chặng 5: T7–T8 · Nghiệm thu QC 5 & Đối chiếu Gold (`17:10 – 17:35`)

- **17:10 – 17:22 · Nghiệm thu QC 5 (`MH` chủ trì, cả 4 người chia nhau kiểm mẫu):**
  1. Lấy mẫu **≥ 60 cuboid trong phạm vi 50 m của cả nhóm** (~15–16 cuboid/phần việc) từ bộ `r2_L<n>_K2.csv`, đủ hạn ngạch theo phần việc, frame bẫy, lớp và khoảng cách → ghi vào `ket-qua/qc5.csv` (mẫu `docs/qc5.csv`).
  2. Quét thêm frame để tìm **vật chưa có hộp (E5)** → ghi vào `ket-qua/qc5-frames.csv` (mẫu `docs/qc5-frames.csv`).
     > **Lưu ý:** Có **1 lỗi E5 nặng đã xác minh** khi quét frame → bắt buộc quyết định **Rework** dù mẫu cuboid đạt. Thiếu bằng chứng → ghi ca chờ phân xử (**Hold**).
  3. Mở `docs/qc5.html` trên trình duyệt, nhập tổng để tính quyết định lô (**Release / Hold / Rework**), lưu memo thành `ket-qua/decision.md` (hoặc `ket-qua/qc5.pdf`, không chèn ảnh camera/CVAT/BEV).
  4. `DC` kiểm tra mốc QC:
     ```powershell
     python -m labkit --checkpoint qc
     ```

- **17:22 – 17:35 · Đối chiếu Gold (`MH` + `BD` ghi nhận):**
  - Ghi chính xác số liệu Coach chiếu (F1 theo lớp, số ca ngược đầu > 90°, sai số đáy trung bình, sai số kích thước trung bình, lỗi E7) vào `ket-qua/gold_report.md` kèm nhận xét có số. *(Không lưu file Gold của Coach trong repo.)*

---

### Chặng 6: T9 · Trình bày, Exit Ticket & Nộp bài (`17:35 – 18:00`)

- **Hoàn thiện `ket-qua/present.pdf` đủ 5 slide (`MH` ghép, mỗi người nộp số liệu phần mình phụ trách):**
  - **Slide 1:** Tổng quan dây chuyền 4 người, lịch luân chuyển T/K1/K2, chi phí sửa `r0 → r1_K2`.
  - **Slide 2:** Guideline v0 → v1, Change Request đã duyệt (`cr_form.csv`) và phân bố lỗi vòng 1.
  - **Slide 3:** Sprint script (`checks.py` ≥ 6 luật), Precision/Recall kèm tử số/mẫu số và tác động cổng QC ở vòng 2.
  - **Slide 4:** Tiến độ cải thiện cá nhân (`member_report_v0` → `v1`) và quyết định nghiệm thu QC 5.
  - **Slide 5:** Kết quả đối chiếu Gold và bài học rút ra.
  - *(Chỉ dùng bảng, biểu đồ, sơ đồ — **không chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV**.)*
- **Exit Ticket cá nhân (7 điểm):** Mỗi thành viên mở `docs/lab-day24.html#exit` và làm 3 câu trắc nghiệm nộp riêng cho Coach.
- **Soát & Nộp bài (`BD` + `DC` kiểm cuối):**
  ```powershell
  python -m labkit --checkpoint submit
  git add -- ket-qua/
  git diff --cached --name-only
  ```
  - Kiểm tra kỹ danh sách file staged (tuyệt đối không có BIN/PCD, ảnh camera, ảnh BEV, Gold hay mật khẩu).
  - Commit, push lên fork Public, mở **cửa sổ ẩn danh** kiểm tra truy cập được, rồi **cả 4 thành viên nộp link fork lên LMS**.

---

## 4. Checklist tránh các lỗi bị trừ điểm (`RUBRIC.md` & `RULES.md`)

- [ ] **Không viết kết luận thiếu số liệu** (−5 điểm/câu, tối đa −10).
- [ ] **Không đổi quy tắc ngoài quy trình** (−5 điểm): mọi thay đổi ở `guideline_v1.md` phải có mã đề xuất đã duyệt trong `cr_form.csv`.
- [ ] **Không xếp hạng người kiểm** (−5 điểm): dùng mã vai, tập trung vào thao tác, số liệu và hành động cải thiện.
- [ ] **Không chèn ảnh camera / CVAT / BEV** vào `present.pdf` hay `qc5.pdf` và không commit dữ liệu thô / Gold lên fork Public.
- [ ] **Bảo vệ 8 điểm hình học Gold:** kiểm kỹ **hướng đầu xe** (0 ca ngược đầu = 4/4 điểm; ≥ 3 ca = 0/4 điểm) và **đáy ≤ 0.20 m, kích thước ≤ 15%** (4/4 điểm).
