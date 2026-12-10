# TEAM · Day 24

- Mã nhóm: `ai20k` (theo thông tin NA cung cấp).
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

- `NA`: Vòng1 đã lưu L1 K2 task47 (101 hộp), kiểm K2 L3 trên bản local task54 (66 hộp,24 E8 đã sửa), kiểm K1 L4 trên bản local task48 (59 hộp,27 dòng đã sửa). Đã phát hành guideline v1 với5 CR, nguồn xác nhận phê duyệt Labcoach do NA thông báo. Vòng2 đã xuất T L1 (101 hộp,11 occluded đã sửa), K1 L3 (68 hộp, chưa xác minh thêm lỗi chắc chắn) và K2 L4 (60 hộp,4 E5 chưa sửa). Báo cáo cải thiện và ghi chú trước QC ở member_report_v1.md, qc_notes_NA.md; mức đạt mục tiêu còn chờ audit vòng 2. Hành động đã thử: quét7 camera/6 frame và kiểm chéo cụm điểm hộp mới để tách người với cột. Các lượt local được hỗ trợ trong phiên làm việc, không thay xác nhận kiểm độc lập của từng thành viên. Chi tiết nguồn ở review_provenance.md.
- `BD`: *(điền việc đã làm ở vòng 1 và thay đổi sẽ thử ở vòng 2)*
- `DC`: *(điền việc đã làm ở vòng 1 và thay đổi sẽ thử ở vòng 2)*
- `MH`: Vòng 1 đã hoàn thành Tác giả L4 (`r0_L4.csv` 113 hộp -> `r1_L4_T.csv` 60 hộp, chi phí sửa 27.5, tiết kiệm 54.2%) và kiểm K1 cho L3 (`r1_L3_K1.csv`, phát hiện 5 lỗi: 2 E1 ngược đầu, 1 E5 Cyclist trong 30 m, 1 E2 đáy +0.36 m, 1 E8 occluded). Thay đổi thử ở vòng 2: chạy cổng QC (`checks.py`) và kiểm góc Side/Top bắt buộc trước khi xuất snapshot để giảm tỷ lệ lỗi đáy E2 của L4 từ 5/58 hộp (0.86 lỗi/10 hộp) xuống 0 và giữ 0 ca ngược đầu E1.
