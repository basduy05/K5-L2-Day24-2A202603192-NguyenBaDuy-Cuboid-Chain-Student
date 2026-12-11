# Bàn giao phần NA cho MH - ai20k

Đồng bộ ngày 11/12/2026 theo bài tại `7fb8a37`. Nhóm đã có đủ 12/12 snapshot vòng 2, audit tổng 12 dòng, QC 5 và PDF 5 slide. Trạng thái lô là **Rework**. NA đã thông báo nộp LMS; chưa kiểm tra biên nhận hoặc việc Coach chấm bản cập nhật sau đó.

## Hồ sơ hiện tại của NA

| Phần | File chính | Trạng thái đã đối chiếu |
| --- | --- | --- |
| Guideline/mã lỗi | guideline_v0.md, cr_form.csv, guideline_v1.md | 5 CR đã duyệt theo xác nhận Labcoach do NA thông báo |
| T L1 vòng 2 | snapshots/r2_L1_T.csv, author_edits_r2_L1_NA.csv | 101 hộp; 11 occluded đã sửa; K1/K2 đều đã có |
| Áp sửa K1 DC | snapshots/r2_L1_K1.csv, id_maps/r2_L1_K1.csv | Task47 đã lưu 2 sửa; 102 hộp, ID mới 4879; K2 giữ dữ liệu K1 |
| K1 L3 vòng 2 | snapshots/r2_L3_K1.csv, audit_r2_L3_K1_NA.csv | 68 hộp; audit chỉ tiêu đề; MH đã xuất K2, 68 hộp |
| K2 L4 vòng 2 | snapshots/r2_L4_K2.csv, audit_r2_L4_K2_NA.csv | 60 hộp; 4 E5 chưa sửa, nền 4241 chờ phân xử |
| Cải thiện | member_report_v1.md, na_report_evidence.json | NA: 7/94× 10→0/101× 10; mục tiêu≤0.40, đạt 100% theo audit |
| Nghiệm thu | qc5.csv, qc5-frames.csv, decision.md | 64 hộp mẫu, 9 frame; 4 E5 L4, quyết định Rework |

## Số liệu đưa vào slide

- Chi phí L1 r0→r1_K2: 91→101 hộp; giữ 50/sửa27/xóa14/thêm24, chi phí 41.7 so với vẽ từ đầu101, tiết kiệm58.7%. Đây là chi phí theo công thức lab, không phải phút đo bằng đồng hồ.
- NA tự sửa11 occluded trước T vòng2, cờ 16→5; đây là giảm cờ, không phải accuracy. Sau kiểm chéo, số lỗi nguồn T của NA là 0/101; 2 lỗi DC ghi ở K1 đều nguồnPL.
- Script trên T/K1: vòng1 khớp43/112, precision tối thiểu43/211; vòng2 khớp1/3, precision tối thiểu1/21. Trên 4 K2 cuối có 10 cờ:5 giữ có giải trình,2 chưa xác minh thành lỗi,3 chờ phân xử.
- Tổng E1 nặng đã ghi nhận sửa:10 ca =7 trong audit vòng1 (gồm L1/4129),2 trong audit vòng2 và 1 do tác giả MH sửa ở L4 T vòng2. Đây không phải số lỗi E1 còn lại khi so Gold.
- Mẫu QC ghi64/64 đạt nhưng quét frame còn4 E5 L4, gồm1 ca nặng: Rework. Chưa có số Gold; không tự điền F1/sai số hình học.

## Tin nhắn đã chuẩn bị để NA gửi

> Hùng ơi, mình đã đồng bộ phần NA với đủ 12 snapshot và audit vòng2. Báo cáo NA đạt mục tiêu nguồn T theo audit, còn kết quả QC toàn lô vẫn Rework với4 E5 L4. Mình sửa tiến độ cũ, bổ sung ca E1 L1/4129 bị thiếu trong tổng, sửa tên luật trên slide cho khớp checks.py và giữ các ca chờ/Gold đúng trạng thái. Bạn dùng bộ hồ sơ trên main mới nhé.

Chưa gửi tin nhắn này ra ngoài phiên. Nguồn các lượt kiểm hỗ trợ giữ trong review_provenance.md. Exit Ticket được soạn riêng trong local/NA_remaining/exit_ticket_NA.md, không đưa đáp án vào fork hoặc gói gửi MH; chưa xác nhận đã nộp.

## Tạo lại số liệu và slide

```powershell
python scripts/sync_report_evidence.py --data-vf data/Data-VF
python scripts/build_present.py
python -m labkit --checkpoint submit
```

Script đầu đọc snapshot/audit hiện có, không sửa annotation. Script PDF dùng ReportLab và font TrueType hỗ trợ tiếng Việt; tạo đủ 5 slide, chỉ có chữ/bảng/biểu đồ. Sau khi dữ liệu đầu vào thay đổi cần chạy lại và kiểm tra nội dung trước khi dùng bản PDF mới.
