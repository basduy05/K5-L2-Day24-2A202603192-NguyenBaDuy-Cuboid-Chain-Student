# L2 — lượt tác giả BD, vòng 2

Thực hiện hỗ trợ vai BD theo yêu cầu NA trong phiên làm việc trên máy NA; không khẳng định Duy trực tiếp kiểm/ký. Áp dụng guideline_v1 theo xác nhận phê duyệt của Labcoach do NA thông báo.

Đầu vào là `r1_L2_K2.csv`, 127 hộp trong 50 m, gồm 121 Car, 5 Cyclist và 1 Truck. Đã tạo bản sao riêng CVAT local task55/job55, nhập đủ 6 frame/42 ảnh camera và 127 hộp. Task nguồn trên máy Duy không bị sửa. ID đầu vào `DC-moi-1` được ánh xạ sang ID server thật như mọi hộp khác trong [id_maps/r2_L2_T.csv](id_maps/r2_L2_T.csv).

Đã dựng 127 bộ camera/Top/Side/Front, xem 34 cảnh báo và quét overview đủ 7 camera của 6 frame. Đây là lượt tác giả, chưa thay thế K1/K2 hoặc QC 5.

## Sửa và xuất bản T

Trước sửa có 34 cờ từ 6 luật: 32 E8 và 2 E6 do ít điểm. Camera xác minh 31 cờ E8; thêm một E8 ở van hàng `DC-moi-1` qua cam06/cam05: sedan bạc phía trước che một phần đầu van. Đã bật `occluded` cho tổng cộng 32 hộp; giữ nguyên lớp, tâm, kích thước và yaw của cả 127 hộp. Danh sách ID nguồn/ID server và căn cứ từng sửa nằm trong [author_edits_r2_L2_BD.csv](author_edits_r2_L2_BD.csv).

Đã lưu trên CVAT, đọc lại API và xuất [snapshots/r2_L2_T.csv](snapshots/r2_L2_T.csv). So sánh từng trường xác nhận chỉ 32 thuộc tính occluded thay đổi; 95 hộp còn lại giữ nguyên sau ánh xạ ID. Bản cuối vòng1 giữ nguyên byte.

SHA-256 đầu vào: `eb59b6701ae143b7823546518633f1dea083b93a4b9aa4a3e6567923a6cb5793`.

SHA-256 bản T: `05a98661dffe855c623960604ff11795d07d0a528c82d4f766f0425e28720b40`.

## Ca giữ lại và bàn giao

[gate_r2_L2_T_BD.csv](gate_r2_L2_T_BD.csv) giải trình toàn bộ 34 cờ đầu vào, dùng ID server của bản T và kèm source_id:

- Car nguồn20/s04f15 và nguồn141/s04f28: 3 và 2 điểm trong hộp nhưng camera xác nhận xe thật, đang occluded=1; giữ hộp theo CR-04, không xóa theo cờ R_PTS.
- Car nguồn136/s04f28, cách 17.58 m: cùng tia nhìn với Cyclist139 ở 11.72 m. Crop cam09/cam08 chủ yếu thấy xe hai bánh gần hơn; 40 điểm có nhiều điểm nền. Chưa xác minh riêng thân xe phía sau, giữ nguyên và chuyển LOW_VISIBILITY. Không đổi lớp Car dựa trên ảnh của vật ở gần.

Sau sửa còn 3 cờ thô: 2 R_PTS và 1 R_OCCLUSION ở ba ca trên. Số cờ còn lại không phải số lỗi đã xác minh hoặc accuracy.

MH nhận đúng `r2_L2_T.csv` để kiểm K1: round=2, lat=L2, tac_gia=BD, nguoi_kiem=MH, luot=2; box_id lấy từ bản T mới, không dùng ID cũ trước ánh xạ. Lưu/xuất `r2_L2_K1.csv` kèm audit vòng2 có `co_bi_script_co=1/0`. Sau đó DC kiểm lượt3 trên bản K1 để xuất `r2_L2_K2.csv`. Lượt T không tạo audit lượt2/3 thay hai người kiểm.

## Đồng bộ hồ sơ ngày11/12/2026

Đã có K1 MH (sửa2 E1 nguồnPL ở 4761/4764) và K2 L2 được MH hỗ trợ theo provenance,127 hộp. K2 giữ nhãn K1, ca4876 còn chờ; không còn thiếu snapshot L2.
