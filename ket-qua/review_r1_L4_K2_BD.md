# L4 — kiểm K2 vòng 1, vai BD

Thực hiện hỗ trợ vai BD theo yêu cầu NA trên máy NA, dùng bản CVAT local task48/job48. Mã vai trong audit theo schedule.csv; báo cáo này không khẳng định Duy đã trực tiếp kiểm/chấp thuận. Đầu vào r1_L4_K1.csv có 59 hộp, ID server của task48. Giữ nguyên bản K1; không sửa task trên máy MH.

## Phạm vi đã kiểm

- Kiểm cấu trúc 59 hộp, xem camera/Top/Side/Front cho 57 hộp có tâm trong 50 m; hai hộp ngoài phạm vi giữ nguyên.
- Quét lại 7 camera của đủ 6 frame, tổng 42 lượt xem, cùng BEV; xem riêng 5 E5 từ K1 và các ca tư thế/đáy còn chờ.
- Chạy 6 luật trên K1: có hai cờ, E8 tại 4201 và E2 tại 4241. Camera xác minh E8; E2 giữ ca chờ vì phép đo nền nhạy với bán kính.

## Đã lưu và xuất K2

`r1_L4_K2.csv` có **60 hộp / 6 frame**, xuất sau khi đọc lại API CVAT task48. Audit `audit_r1_L4_K2_BD.csv` có 7 dòng: 3 co và 4 khong. Dùng round=1, lat=L4, tac_gia=MH, nguoi_kiem=BD, luot=3; box_id lấy từ K1. E5 chưa có hộp trong đầu vào nên để trống box_id.

1. s04f46 / 4190: cam03 cho thấy sedan đỏ che một phần xe xám; bật occluded. Lỗi có từ r0, nguồn PL.
2. s04f49 / 4201: xe trắng gần máy che một phần xe trắng xa hơn trên cam03, đối chiếu cam01; bật occluded. Nguồn PL.
3. s04f56 / E5 Cyclist: camera01/cam03 và điểm 3D xác minh người mũ trắng lái xe. Thêm ID **4749**, tâm (-5.2;-38.7;-1.12), l/w/h=2.2/0.85/1.85 m, yaw=4.73 rad, occluded=0. Có 30 điểm trong hộp; đáy cách nền ước tính 0.057 m. Hướng xe phù hợp đèn hậu trên camera. Phần hình học vẫn là đo từ dữ liệu, chưa có Gold.

57 hộp hiện hữu còn lại giữ nguyên toàn bộ dữ liệu. Hai hộp sửa E8 chỉ đổi occluded; không xóa hoặc đổi ID các hộp K1.

## Chưa kết luận

Bốn E5 Pedestrian còn chờ tâm 3D: người áo vàng s04f54, người áo vàng s04f56 và hai người cạnh xe đẩy s04f59. Camera xác minh có người, nhưng ROI có thể lẫn điểm hàng rào/nền/xe đẩy và các view chưa khớp vị trí 3D. Không dùng tọa độ tham khảo làm hộp đã chốt. Giữ da_sua=khong và chuyển Coach phân xử.

4241 ở s04f59 có lệch nền vòng 4 m là 0.307 m, vòng 1 m là 0.266 m với 21 điểm, vòng 0.4 m là 0.076 m với 6 điểm. Chưa đủ căn cứ sửa E2, giữ nguyên hình học. Các tư thế người với xe đạp nguồn 3881/3882/3883 tiếp tục chờ phân xử; không tự đổi lớp.

Sau lưu, 6 luật còn một cờ E2 tại 4241. Không coi một cờ chưa kết luận là lỗi đã xác minh hoặc cho rằng hết cờ là nhãn đúng. Không có Gold, không tính accuracy/F1.

Đủ snapshot cho checkpoint round-1 là kiểm cấu trúc. Bốn E5 và các ca chờ trên vẫn cần xử lý trước nghiệm thu nội dung; chưa thực hiện Vòng2/QC5 và chưa có CR được Coach duyệt.
