# TEAM · Day 24

- Mã nhóm: *(điền mã nhóm do Coach cấp)*
- Lớp: K5-L2

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Mã vai | Họ và tên | MSSV |
| :---: | :--- | :--- |
| `NA` | Hoàng Nhật Anh | 2A202603183 |
| `BD` | Nguyễn Bá Duy | 2A202603192 |
| `DC` | Nguyễn Đức Cường | 2A202603040 |
| `MH` | Phạm Mạnh Hùng | 2A202603240 |

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | :---: | :---: | :---: | :---: | :---: |
| L1 | `NA` | `BD` | `DC` | `DC` | `BD` |
| L2 | `BD` | `DC` | `MH` | `MH` | `DC` |
| L3 | `DC` | `MH` | `NA` | `NA` | `MH` |
| L4 | `MH` | `NA` | `BD` | `BD` | `NA` |
| L5 nếu có | — | — | — | — | — |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | `NA` — Hoàng Nhật Anh (`2A202603183`) |
| Gom audit và snapshot | `DC` — Nguyễn Đức Cường (`2A202603040`) |
| Sprint script | `BD` — Nguyễn Bá Duy (`2A202603192`) |
| Nghiệm thu QC 5 | `MH` — Phạm Mạnh Hùng (`2A202603240`) |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.

- `NA`: Đã lưu L1 K2 task47 (101 hộp), kiểm K2 L3 trên bản local task54 (66 hộp, 24 E8 đã sửa), kiểm K1 L4 trên bản local task48 (59 hộp, 27 dòng đã sửa và 5 E5 còn chờ định vị). Đã soạn 5 CR chờ Coach duyệt; chưa phát hành guideline v1. Vòng2 dự kiến: quét đủ 7 camera cho từng frame trước xuất T và kiểm chéo cụm điểm của hộp mới để tránh nhầm người với cột. Nguồn snapshot trong review_provenance.md.
- `BD`: *(điền việc đã làm ở vòng 1 và thay đổi sẽ thử ở vòng 2)*
- `DC`: *(điền việc đã làm ở vòng 1 và thay đổi sẽ thử ở vòng 2)*
- `MH`: Vòng 1 đã hoàn thành Tác giả L4 (`r0_L4.csv` 113 hộp -> `r1_L4_T.csv` 60 hộp, chi phí sửa 27.5, tiết kiệm 54.2%) và kiểm K1 cho L3 (`r1_L3_K1.csv`, phát hiện 5 lỗi: 2 E1 ngược đầu, 1 E5 Cyclist trong 30 m, 1 E2 đáy +0.36 m, 1 E8 occluded). Thay đổi thử ở vòng 2: chạy cổng QC (`checks.py`) và kiểm góc Side/Top bắt buộc trước khi xuất snapshot để giảm tỷ lệ lỗi đáy E2 của L4 từ 5/58 hộp (0.86 lỗi/10 hộp) xuống 0 và giữ 0 ca ngược đầu E1.
