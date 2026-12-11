# L3 — NA kiểm K1 vòng 2

Đầu vào `r2_L3_T.csv` của DC: 68 hộp, ID từ task35 trên máy DC. Đã nhận bản sửa ID thật 4505/4506 ở commit 22d6f96. So với dữ liệu 66 hộp đã kiểm cuối vòng1, DC giữ nguyên hình học/lớp/occluded và thêm hai Cyclist ở s04f36/s04f38.

Mình thực hiện lượt K1 trên bản local task54 máy NA, đồng bộ đúng hai hộp mới, kiểm các thuộc tính đầu vào và đọc lại API. Không truy cập hoặc sửa task35 trên máy DC. Bảng [id_maps/r2_L3_K1.csv](id_maps/r2_L3_K1.csv) nối ID đầu vào DC sang ID server local trong snapshot K1.

## Kiểm theo guideline v1 và cổng QC

- Chạy đủ 6 luật trên T: 67 hộp có tâm trong 50 m; một hộp ngoài 50 m được giữ nguyên.
- Dựng 67 bộ camera/Top/Side/Front. Quét lại 7 camera của cả 6 frame, xem riêng hai hộp mới, hai cờ E8 và các ca LOW_VISIBILITY đã ghi ở vòng1.
- s04f36 / 4505: camera06/camera05 xác nhận người đang lái xe hai bánh sau lan can; hộp chứa 186 điểm, lệch nền ước tính 0.025 m, occluded=1 có cơ sở. Giữ hình học tác giả.
- s04f38 / 4506: camera01/camera07 xác nhận người lái xe sau sedan đỏ; hộp chứa 56 điểm, lệch nền 0.047 m, occluded=1 có cơ sở. Giữ hình học tác giả.
- Cờ E8 tại 4463 (f36) và 4485 (f41): các view cho thấy mặt xe đích, chưa xác minh che khuất rõ để đổi thuộc tính. Giữ 0, ghi căn cứ ở gate_r2_L3_K1_NA.csv; không chuyển cờ thành lỗi đã xác minh chỉ theo giao tia.

## Kết quả bàn giao

Xuất `r2_L3_K1.csv` từ dữ liệu server task54 đã đọc lại: 68 hộp. Không sửa hình học, lớp hoặc occluded so với T. ID đổi theo bảng ánh xạ vì đây là bản local riêng.

`audit_r2_L3_K1_NA.csv` giữ đủ 14 cột mẫu vòng2 và chỉ có tiêu đề vì lượt này chưa phát hiện thêm lỗi chắc chắn để ghi. Không điền một dòng lỗi giả hoặc coi 0 lỗi xác minh là accuracy=100%. Vai của lượt là round=2, lat=L3, tac_gia=DC, nguoi_kiem=NA, luot=2; nếu bổ sung lỗi sau đối chiếu phải lấy box_id từ T.

4440 ở s04f31 vẫn là LOW_VISIBILITY: vật sau cây/hàng rào, 30 điểm, yaw197 độ; chưa xác minh đủ đầu/đuôi hoặc hộp ma. 4502 nằm ngoài 50 m. Các ca này ghi riêng trong pending_r2_L3_K1_NA.csv, không tự xóa/xoay. Phê duyệt CR không tự phân xử các ca nhãn này.

MH nhận bản K1 mới để kiểm K2; luot=3, box_id theo r2_L3_K1.csv. Chưa tạo snapshot K2 trong lượt này.

## Đồng bộ hồ sơ ngày11/12/2026

MH đã kiểm/xuất r2_L3_K2.csv với68 hộp, audit chỉ tiêu đề; dữ liệu nhãn giữ nguyên K1. Các ca quan sát riêng trong pending_r2_L3_K1_NA.csv không tự được coi là đã phân xử.
