# Guideline v1 — Day 24, sequence_04

**Phê duyệt:** Labcoach, theo xác nhận của NA — Hoàng Nhật Anh trong phiên làm việc ngày 10/12/2026. **Phạm vi:** CR-01 đến CR-05 trong [cr_form.csv](cr_form.csv), được NA thông báo Labcoach đã xác nhận sau mốc duyệt nội bộ. Đây là căn cứ áp dụng v1 cho Vòng2. Hồ sơ ghi nguồn xác nhận từ NA, không có chữ ký/tài liệu trực tiếp của Coach kèm theo. Việc phê duyệt guideline không xác nhận đã hoàn tất Vòng2 hoặc QC5.

## Phạm vi và quy tắc

Dùng 24 frame L1–L4 trong schedule.csv; bán kính ngang `d = sqrt(x²+y²) ≤ 50 m`. Cuboid ở chế độ Shape; tọa độ/kích thước theo mét, yaw theo radian. Giữ 5 lớp Car, Truck, Bus, Pedestrian, Cyclist. V0 và snapshot Vòng1 giữ nguyên để đối chiếu.

| Rule ID | Quy tắc v1 |
| --- | --- |
| R-SEQ04-01 — Lớp | Car: xe con/SUV/van chở người; Truck: bán tải, van hàng, xe tải/chuyên dụng; Bus: xe buýt/xe khách/minibus. Người lái/ngồi trên xe hai bánh là Cyclist, bao người và xe; người dắt xe là Pedestrian. Xe hai bánh không người không vẽ. Chưa rõ tư thế/công dụng: chờ phân xử. |
| R-SEQ04-02 — Hướng | Căn trục +X hộp theo đầu xe/hướng đi, người đứng yên theo hướng mặt. Độ lệch góc nhỏ nhất trên vòng 360° không quá 30°. Kiểm đầu/đuôi bằng camera; PCA chỉ xác định trục, không chứng minh đúng đầu/đuôi. |
| R-SEQ04-03 — Đáy | `abs(z − h/2 − z_nền) ≤ 0.30 m`, mục tiêu căn ≤0.20 m. Đo nền sát chân/bánh, ghi vùng lấy nền và số điểm; có thể kiểm các vành 0.4–1 m trước khi mở rộng. Trong trạm xăng, tách sân cao với mặt đường thấp. Vòng 4 m chỉ là cờ tham khảo khi lẫn bề mặt. Thiếu điểm hoặc nền không đồng nhất: chờ phân xử, không tự hạ hộp. |
| R-SEQ04-04 — Kích thước | Kiểm đủ 6 mặt trên Top/Side/Front và camera; bao phần vật có cơ sở suy luận, tránh ôm vật bên cạnh. Sai lệch mỗi chiều không quá 15% so với kích thước vật có căn cứ/Bảng 4.3 Day13. Xác minh lớp trước khi dùng khoảng kích thước; không ép mọi vật về một kích thước mẫu. |
| R-SEQ04-05 — Che khuất | `occluded=1` khi có bằng chứng vật khác che một phần đối tượng; `0` khi không bị che. Quét đủ 7 camera, chú ý sau xe gần và lan can. Phân biệt vật khác che đối tượng với góc camera bị thân xe mang cảm biến chắn. Thưa điểm không tự đồng nghĩa che khuất. Cờ giao tia chỉ gợi ý xem lại. |
| R-SEQ04-06 — Thưa điểm/camera | Mốc tham chiếu còn thấy khoảng 15–20% thể tích; ít hơn chỉ vẽ khi camera/hình dạng đủ cơ sở suy luận. Dưới 5 điểm là cờ, không tự xóa. Với hộp định vị từ camera, ghi mặt nền giả định, phương pháp và sai số chiều sâu; kiểm view khác khi có. Điểm ROI rơi vào nền/hàng rào hoặc các view bất đồng: giữ LOW_VISIBILITY/chờ phân xử, không lấy trung vị cả ROI làm tâm. |
| R-SEQ04-07 — Tâm/hộp ma/ego | Mỗi vật một hộp; tâm lệch rõ trên 0.30 m cần kiểm E7. Hộp mới phải đối chiếu điểm trong hộp lên ít nhất hai camera khi có thể; xem phân bố XY và độ liên tục theo z để tách người với cột cùng tia nhìn. Chỉ xóa hộp ma/trùng sau xác minh. Loại xe mang cảm biến khỏi tập vật đích khi xác minh footprint quanh gốc và điểm thuộc thân xe ego; không xóa mọi vật gần gốc chỉ dựa vào khoảng cách. Rơ-moóc tách đầu kéo thành hộp Truck riêng. |
| R-SEQ04-08 — Độ phủ | Quét đủ 6 frame/phần việc và 7 camera trong 50 m, gồm vùng sau vật che. Vật đủ điều kiện chưa có hộp: E5. Chưa chắc tồn tại/đủ điều kiện hoặc chưa chốt tâm 3D: ghi ca chờ kèm frame, view và bằng chứng. |

## Mã lỗi và bàn giao

Giữ ngưỡng/mức của v0: E1 lệch trên 30° đến 90° là chinh, trên 90° là nang; E2 lệch đáy trên 0.30 m là chinh; E3 sai kích thước trên 15%/ngoài khoảng tham chiếu là chinh; E4 sai lớp là chinh, Pedestrian ↔ Cyclist là nang. E5 trong 30 m là nang, ngoài 30 đến 50 m là chinh. E6 hộp ma/trùng và E7 lệch tâm đã xác minh là chinh; E8 sai occluded là nhe. Cờ script chưa được đối chiếu không tự trở thành lỗi audit đã xác minh.

Audit dùng round/lat/tac_gia/nguoi_kiem/luot đúng lịch; nguồn PL/T/K1 theo bằng chứng. Lượt2 lấy ID từ T, lượt3 lấy ID từ K1; E5 chưa có hộp để trống ID và mô tả vị trí. `da_sua=co` chỉ khi đã lưu đúng sửa. Bản local riêng phải kèm ánh xạ ID và nguồn task; xuất snapshot sau lưu. Vòng2 đổi K1/K2 theo schedule_r2.csv. Không tự mở rộng phạm vi phê duyệt sang ca nhãn đang chờ phân xử.

## Changelog từ v0

| de_xuat_id | Rule ID | Thay đổi Labcoach đã xác nhận qua NA | Bằng chứng Vòng1 |
| --- | --- | --- | --- |
| CR-01 | R-SEQ04-03 | Đo nền sát vật và tách các bề mặt; ghi bán kính/số điểm. Giữ ngưỡng E2. | s04f03/4098,4102: lệch nền vòng 4 m là 0.540/0.356 m nhưng vòng 0.4 m là 0.092/0.090 m. s04f08/4130 chỉ có 2 điểm nền sát, còn chờ. |
| CR-02 | R-SEQ04-07 | Kiểm chéo cụm điểm của hộp mới ở hai camera khi có thể, phân biệt người và cột. | s04f05/4677 từng nằm trên cột, tâm được chuyển khoảng 3.97 m theo kiểm K2. |
| CR-03 | R-SEQ04-05 | Thêm bước quét che khuất có hệ thống; cờ giao tia cần camera xác minh. | K2 L3 ghi 24 E8; K1 L4 ghi 20 E8. |
| CR-04 | R-SEQ04-06 | Ghi giả thiết và sai số của hộp định vị từ camera; bất đồng giữa view đưa vào ca chờ. | s04f00/4679 có 0 điểm thân người, chiều sâu ước tính ±1.3 m; các người áo vàng L4 còn chờ tâm 3D. |
| CR-05 | R-SEQ04-07 | Bổ sung cách xác minh và loại xe ego; không xóa theo khoảng cách đơn thuần. | L2: s04f15/13, s04f18/48, s04f26/117 là các hộp ego đã xác minh trong audit DC. |

**Ca còn chờ cuối Vòng1:** bốn E5 Pedestrian ở L4; nền 4241 sát ngưỡng; các tư thế người với xe đạp chưa rõ và các ca LOW_VISIBILITY trong báo cáo kiểm. Duyệt guideline không tự đóng các ca này hoặc làm thay đổi nhãn Vòng1.
