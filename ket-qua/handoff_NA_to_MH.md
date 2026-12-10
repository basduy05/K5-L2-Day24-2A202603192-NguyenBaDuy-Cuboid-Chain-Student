# Bàn giao phần NA cho MH — ai20k

Ngày11/12/2026. NA đã thông báo nộp link repo trên LMS; chưa kiểm tra biên nhận LMS trong phiên này. Các cập nhật ở đây được tạo sau thông báo đó, không xác nhận Coach đã nhận/chấm bản cập nhật hoặc thay đổi hạn nộp.

## Hồ sơ của NA

| Phần | File chính | Trạng thái |
| --- | --- | --- |
| Guideline/mã lỗi | guideline_v0.md, cr_form.csv, guideline_v1.md | Có5 CR và changelog; phê duyệt Labcoach theo xác nhận NA |
| T L1 vòng 2 | snapshots/r2_L1_T.csv, author_edits_r2_L1_NA.csv, gate_r2_L1_T_NA.csv | 101 hộp,11 occluded đã sửa; DC đã kiểm K1, chờ BD K2 |
| Áp sửa K1 DC trên máy NA | snapshots/r2_L1_K1.csv, audit_r2_L1_K1_DC.csv, id_maps/r2_L1_K1.csv | Task47 đã lưu2 sửa; K1 xuất102 hộp, ID tạm của hộp mới đổi thành4879 |
| K1 L3 vòng 2 | snapshots/r2_L3_K1.csv, audit_r2_L3_K1_NA.csv, id_maps/r2_L3_K1.csv | 68 hộp; audit chỉ tiêu đề vì chưa có lỗi mới chắc chắn; chờ MH K2 |
| K2 L4 vòng 2 | snapshots/r2_L4_K2.csv, audit_r2_L4_K2_NA.csv, gate_r2_L4_K2_NA.csv | 60 hộp;4 E5 chưa sửa, nền4241 chờ phân xử |
| Cải thiện cá nhân/nhóm | member_report_v1.md, na_report_evidence.json | Đã điền số đã kiểm; chưa có tỷ lệ đạt mục tiêu sau kiểm chéo |
| Bằng chứng trước QC | qc_notes_NA.md | Chuyển4 E5 và1 ca nền; chưa thay thế mẫu QC chính thức |

## Số liệu có thể đưa vào slide

- Slide1: L1 r0→r1_K2 là91→101 hộp; `prelabel.py cost` cho giữ50/sửa27/xóa14/thêm24, chi phí41.7 so với vẽ từ đầu101, tiết kiệm58.7%. Đây là chi phí theo công thức của lab, không phải phút làm việc đo bằng đồng hồ.
- Slide2: CR-01..05 có bằng chứng và trạng thái đã duyệt; giữ đúng nguồn xác nhận Labcoach qua NA. Lỗi nguồnT của NA vòng 1 là7 E8/94 hộp =0.745 lỗi/10 hộp.
- Slide3: L1 vòng 2 tự sửa11 occluded; cờ16→5, giảm68.75% số cờ. Recall/precision vòng 2 vẫn chờ audit đủ, không dùng số giảm cờ làm accuracy. Recall vòng 1 hiện43/112, precision tối thiểu43/211 theo script_report.md; đây là chỉ số so cờ với audit.
- Slide4: Mục tiêu NA≤0.40 lỗi nguồnT/10 hộp. K1 DC ghi2 lỗi nguồnPL đã sửa; chờ K2 BD nên chưa chốt tỷ lệ đạt. K2 L4 còn4 E5 trên3 frame, chưa thể ghi Release.
- Slide5: Chưa có số Gold từ Coach; không tự điền F1/sai số hình học.

## Tin nhắn có thể gửi Hùng

> Hùng ơi, phần NA đã có T L1, K1 L3, K2 L4 vòng 2 và guideline v1 trên main. Mình bổ sung member_report_v1.md, qc_notes_NA.md và bảng số liệu trong handoff_NA_to_MH.md. Báo cáo vẫn chờ audit vòng 2 để tính mức cải thiện; L4 còn4 E5 chưa chốt tâm 3D nên chưa thể kết luận Release. Bạn nhận r2_L3_K1.csv để kiểm K2 L3, rồi ghép số liệu đã chốt vào slide nhé. Exit Ticket mình chuẩn bị riêng, không đưa đáp án lên fork.

Tin nhắn trên chỉ được soạn để NA gửi; chưa gửi ra ngoài phiên làm việc. K2 L1 để BD tự làm theo yêu cầu mới nhất của NA. Các phần khác của nhóm giữ nguyên phân công, không tạo snapshot thiếu bằng cách đổi tên tệp.
