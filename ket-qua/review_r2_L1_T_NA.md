# L1 — tác giả NA, vòng 2

Áp dụng guideline_v1 sau khi NA thông báo Labcoach đã xác nhận CR-01..CR-05. Nguồn xác nhận là lời NA trong phiên làm việc; người duyệt ghi trong cr_form.csv. Mục tiêu NA trước lượt kiểm chéo: số lỗi nguồn T/10 hộp giảm từ 7/94× 10=0.745 xuống không quá 0.40, giữ cùng định nghĩa như member_report_v0.md. Chưa tự ghi số lỗi sau kiểm bằng 0.

Đầu vào là r1_L1_K2.csv, 101 hộp; kiểm lại trên task47/job47. Đã chạy 6 luật, dựng 101 bộ camera/Top/Side/Front; xem các crop của 16 cờ và quét 7 camera của đủ 6 frame. Đối chiếu các ca nền, người mũ đỏ và người từng nhầm với cột theo CR-01/02/04. Các phép kiểm này chưa phải Gold hoặc lượt kiểm độc lập của Cường.

## Sửa trước khi bàn giao

Có 16 cờ ban đầu. Đối chiếu camera xác minh 11 E8; đã bật occluded cho 4092, 4169, 4103, 4109, 4112, 4117, 4126, 4132, 4137, 4146, 4155. Hai người 4092/4169 bị MPV 4089 che từ phía LiDAR/cam07, vẫn thấy rõ trên cam01. Các xe còn lại bị xe gần che một phần trên camera được ghi trong author_edits_r2_L1_NA.csv. Không bật chỉ theo phép giao tia.

Task47 đã lưu và đọc lại API. r2_L1_T.csv xuất 101 hộp đúng 6 frame và ID server; chỉ 11 occluded thay đổi, 90 hộp còn lại giữ nguyên. Snapshot r0/T/K1/K2 vòng1 giữ nguyên. Đây là sửa ở lượt T, không tạo audit luot=2/3 thay người kiểm.

## Cổng QC

[gate_r2_L1_T_NA.csv](gate_r2_L1_T_NA.csv) ghi từng cờ, cách xử lý và căn cứ:

- 11 cờ đã sửa annotation.
- 4098/4102: cờ nền nhầm khi dùng vòng 4 m; nền sát xe cho lệch 0.092/0.090 m, giữ hình học.
- 4679: giữ hộp người mũ đỏ có camera xác minh dù 0 điểm thân người; giữ ghi chú sai số chiều sâu khoảng ±1.3 m.
- 4130: nền sát hộp chỉ 2 điểm, chờ phân xử; không hạ hộp theo nền ở mặt đường khác.
- 4107: có vật 4104 chắn một phần tia nhưng camera chưa đủ rõ để bật occluded; tiếp tục xem ở K1.

Chạy lại còn 5 cờ thô: hai cờ nền đã giải trình, một cờ ít điểm được camera xác minh và hai ca chờ trên. Ngoài các cờ, lớp Truck 4171 bị cây che và phạm vi người/xe ở s04f13 vẫn giữ ghi chú LOW_VISIBILITY từ vòng1; chưa tự quyết thành lỗi mới.

## Cường kiểm K1, sau đó Duy kiểm K2

Cường nhận đúng r2_L1_T.csv mới, dùng round=2, lat=L1, tac_gia=NA, nguoi_kiem=DC, luot=2 và box_id từ bản T. Sau lưu xuất r2_L1_K1.csv cùng audit có cột co_bi_script_co. Duy nhận bản K1 đó để kiểm lượt3. Bản K2 chưa được tạo trong lượt tác giả này.

## Đồng bộ hồ sơ ngày11/12/2026

Đã có K1 DC, NA đã áp2 sửa lên task47 và xuất102 hộp, ID mới4879. K2 L1 đã được MH hỗ trợ theo review_provenance.md, giữ nguyên dữ liệu K1. Audit tổng vòng2 ghi0 lỗi nguồn T của NA; ca 4130 còn chờ.
