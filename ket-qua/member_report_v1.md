# Báo cáo cải thiện v1 - nhóm ai20k

Cập nhật ngày 11/12/2026 theo bộ bài tại commit `7fb8a37`: đủ 12/12 snapshot vòng 2 và audit tổng 12 dòng. Các phép đếm, mẫu số, tỷ lệ và hash đầu vào được tính lại trong [na_report_evidence.json](na_report_evidence.json). Đã có số liệu sau kiểm chéo; kết quả nghiệm thu lô vẫn là **Rework**.

## Chỉ số và kết quả vòng 2

Giữ định nghĩa của member_report_v0.md: lỗi xác minh có `nguon_loi=T` của tác giả, khử trùng theo `scripts/audit_report.py`, chia số hộp snapshot T của cùng vòng rồi nhân 10. Mẫu số là toàn bộ hộp T, không đổi sang số hộp trong 50 m. Lỗi PL/K1 không cộng vào tử số này; cờ script không tự trở thành lỗi. Đây không phải tỷ lệ hộp đúng hoặc accuracy.

| Vai | Lỗi T vòng 1 / hộp T | Lỗi/10 hộp vòng 1 | Mục tiêu | Lỗi T vòng 2 / hộp T | Lỗi/10 hộp vòng 2 | Mức đạt theo audit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| NA | 7/94 | 0.745 | ≤0.40 | 0/101 | 0.000 | 100% |
| BD | 2/130 | 0.154 | ≤0.10, đề xuất | 0/127 | 0.000 | 100% nếu chốt mục tiêu này |
| DC | 4/65 | 0.615 | ≤0.30, đề xuất | 0/68 | 0.000 | 100% nếu chốt mục tiêu này |
| MH | 3/60 | 0.500 | ≤0.20, đề xuất | 0/60 | 0.000 | 100% nếu chốt mục tiêu này |

NA đã ghi mục tiêu 0.40 trước lượt T trong review_r2_L1_T_NA.md. Ba mục tiêu còn lại giữ trạng thái đề xuất từ báo cáo v0; chưa có căn cứ xác nhận từng bạn chốt các mục tiêu đó. Mục tiêu riêng MH ghi trong TEAM dùng chỉ số E2 khác, không tự coi là cùng định nghĩa ở bảng này.

Công thức: `clamp((v2 - v1) / (muc_tieu - v1), 0, 1)`, dùng số chưa làm tròn. NA: v1=70/94, v2=0, mục tiêu=0.40 nên mức đạt=1.00. `audit_report_r2.json` không ghi lỗi nguồn T ở cả bốn vai; điều đó không chứng minh lô không còn lỗi. Không tự chốt điểm 7/7: Coach còn xác nhận mục tiêu, phương thức kiểm hỗ trợ và kết quả bài.

## Phần NA đã hoàn tất trong hồ sơ

| Vai/lượt | Snapshot | Tổng hộp / trong 50 m | Kết quả |
| --- | --- | ---: | --- |
| T L1, task47 | r2_L1_T.csv | 101/101 | Sửa 11 occluded sau đối chiếu camera; giữ lớp/hình học. Cờ 16→5; 90 hộp không sửa. |
| K1 L3, task54 local | r2_L3_K1.csv | 68/67 | Đồng bộ 2 hộp DC thêm trước kiểm; chưa có lỗi mới chắc chắn. Audit chỉ tiêu đề; có ánh xạ ID. MH đã xuất K2 cùng 68 hộp. |
| K2 L4, task48 local | r2_L4_K2.csv | 60/58 | Ghi 4 E5 nguồn PL chưa sửa và cờ nền 4241 chờ phân xử. Các ca được chuyển sang QC 5/Rework. |
| Áp sửa K1 DC trên L1 | r2_L1_K1.csv | 102/102 | Lưu occluded 4107 và thêm Cyclist 4879 trên task47; đã đọc lại API, giữ T gốc. K2 L1 đã có, giữ nguyên dữ liệu K1. |

Mỗi phần có 6 frame. Các lượt local trên máy NA được hỗ trợ trong phiên làm việc, không xác nhận đã sửa task trên máy DC/MH. L4 K1 hỗ trợ vai BD và K2 NA cùng phiên, không gọi là hai lượt kiểm độc lập. Hai K2 L1/BD và L2/DC được MH hỗ trợ theo nguồn đã khai báo trong review_provenance.md, không ghi thành Duy hoặc Cường trực tiếp kiểm trên máy riêng.

Hành động NA đã áp dụng: quét 7 camera của từng frame; xác minh che khuất thay vì bật thuộc tính chỉ theo giao tia; chiếu cụm điểm hộp mới sang view thứ hai; đo nền sát vật và tách sân cao với đường thấp. K1 DC đã xử lý 4107 và ca Cyclist sau lan can s04f13. Hộp mới 4879 có 67 điểm trong thể tích khi NA đếm lại; audit DC ghi 61 điểm theo ROI của bạn, giữ nguyên lời ghi nguồn. Ca nền 4130 còn chờ.

L1 T đổi 94→101 hộp giữa hai vòng, tăng 7 hộp (7.45%); mẫu số cả nhóm đổi 94→101, 130→127, 65→68, 60→60. Vòng 2 đổi K1/K2, giữ tác giả/frame, nên so sánh phải nêu thay đổi mẫu số và đầu vào. Guideline v1 áp dụng 5 CR đã duyệt theo xác nhận Labcoach do NA thông báo; duyệt quy tắc không tự đóng ca nhãn chờ.

## Ba kết luận có số

1. NA tự sửa 11 thuộc tính trước bàn giao T; cờ L1 giảm 16→5 (68.75%). Sau kiểm chéo, audit ghi 0 lỗi nguồn T/101 hộp, mức đạt mục tiêu audit của NA là 100%; đây không phải accuracy hoặc điểm Coach đã chấm.
2. Cổng QC vòng 2 có 21 cờ trên 8 đầu vào T/K1, khớp 1/3 lỗi audit so được: recall=33.33%, precision tối thiểu=1/21=4.76%. Có 9 dòng E5 ngoài mẫu do chưa có ID hộp, gồm lặp lại cùng vật ở các lượt; không phải 9 vật thiếu khác nhau.
3. Đủ 12/12 snapshot, 357 hộp cuối (354 trong 50 m); QC ghi 64 hộp mẫu và quét 9 frame. L4 vẫn có 4 E5 trên 3 frame, gồm 1 ca nặng, nên quyết định lô là Rework dù chỉ số nguồn T của NA đã đạt mục tiêu.

## Trạng thái bàn giao

Đã có audit tổng, số đo script hai vòng, bộ K2 khóa, phiếu QC và PDF 5 slide. Bốn E5 L4 và ba ca gate 4130/4876/4241 vẫn chờ xử lý; ca LOW_VISIBILITY L3/4694 được giữ trong pending_r2_L3_K1_NA.csv. Gold chưa có bảng Coach công bố. NA đã thông báo nộp LMS; Exit Ticket mới có bản local, chưa có xác nhận nộp riêng. Không đổi các trạng thái này thành hoàn tất chỉ vì checkpoint cấu trúc đã đạt.
