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

- `NA`: Đã có đủ các lượt của NA ở hai vòng; vòng2 gồm T L1 (101 hộp, sửa11 occluded), K1 L3 (68 hộp) và K2 L4 (60 hộp,4 E5 chưa sửa). Đã phát hành guideline v1 với5 CR theo xác nhận phê duyệt Labcoach do NA thông báo; đã lưu K1 DC trên task47 với Cyclist4879. Audit vòng2 ghi0 lỗi nguồn T/101 hộp của NA; mục tiêu≤0.40 lỗi/10 hộp, đạt100% theo audit. Lô QC vẫn Rework. Hành động đã áp dụng: quét7 camera/6 frame, kiểm cụm điểm hộp mới ở view thứ hai và đo nền sát vật. Nguồn hỗ trợ các lượt ở review_provenance.md; kết quả trong member_report_v1.md.
- `BD`: Hồ sơ có T L2, K1 L4, K2 L1 ở vòng2, cùng checks.py có 6 luật. T L2 hỗ trợ trên task55 máy NA (127 hộp,32 occluded sửa); K1 L4 hỗ trợ trên máy NA; K2 L1 được MH hỗ trợ theo review_provenance.md. Hành động đề xuất từ v0: kiểm ego và quét vật thiếu; không coi mục tiêu đề xuất là đã có xác nhận riêng của BD.
- `DC`: Hồ sơ có T L3 (68 hộp), K1 L1 (102 hộp sau áp sửa trên task47 máy NA) và K2 L2 (127 hộp, MH hỗ trợ theo provenance) ở vòng2; audit tổng có 12 dòng. Hành động đề xuất từ v0: kiểm occluded có hệ thống, nhất là hộp mới và vùng bị che. Đây là trạng thái hồ sơ, không thay lời tự đánh giá hoặc chữ ký của DC.
- `MH`: Vòng 1 đã hoàn thành Tác giả L4 (`r0_L4.csv` 113 hộp -> `r1_L4_T.csv` 60 hộp, chi phí sửa 27.5, tiết kiệm 54.2%) và kiểm K1 cho L3 (`r1_L3_K1.csv`, phát hiện 5 lỗi: 2 E1 ngược đầu, 1 E5 Cyclist trong 30 m, 1 E2 đáy +0.36 m, 1 E8 occluded). Thay đổi thử ở vòng 2: chạy cổng QC (`checks.py`) và kiểm góc Side/Top bắt buộc trước khi xuất snapshot để giảm tỷ lệ lỗi đáy E2 của L4 từ 5/58 hộp (0.86 lỗi/10 hộp) xuống 0 và giữ 0 ca ngược đầu E1.
