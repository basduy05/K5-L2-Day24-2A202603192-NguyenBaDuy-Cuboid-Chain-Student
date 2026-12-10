# Phiên chuẩn bị Day 24

- Lớp: K5-L2. Mã nhóm Coach: chưa được cung cấp.
- Theo yêu cầu của Hoàng Nhật Anh: nhóm tự chọn frame và chỉ dùng `sequence_04`.
- Nguồn: `Data-VF.zip`, 602346287 byte. SHA256: `d480cecea787435bc5abd904ae653447d811ff64b68bd637f72555d52410ca6f`.
- Dữ liệu local: `data/Data-VF/`. ZIP giải nén thành công bằng 7-Zip; 300 BIN đã kiểm cấu trúc 4 float32/điểm và giá trị hữu hạn. Mỗi sequence có 60 BIN và 7 × 60 ảnh camera.
- Chọn 24/60 frame của sequence 04 theo chỉ số `round(i * 59 / 23)`, với `i = 0..23`, chia mỗi 6 mã liên tiếp thành L1–L4. Chỉ số frame tính từ 0 trên danh sách BIN sắp theo tên, khớp công cụ Day 24.
- Cách chọn này xác định, không dùng số ngẫu nhiên. SEED Coach: chưa được cấp; không ghi một số tự chọn thành SEED Coach. Seed lấy mẫu QC5 sẽ ghi khi chốt kế hoạch QC.
- Danh sách theo thứ tự: `frame_lists/frames_all.txt`; SHA256 chuẩn hóa mỗi mã một dòng, LF cuối tệp: `a6e1ba9779a245dc8120422f52a25df4116b89438c096131fbfb8e11cb0d445e`.
- Lịch vòng 1: `schedule.csv`; vòng 2: `schedule_r2.csv`. Hai vòng giữ nguyên tác giả/frame và đổi chỗ K1/K2.
- NA: Hoàng Nhật Anh, 2A202603183 — tác giả L1; phụ trách guideline và mã lỗi.
- BD: Nguyễn Bá Duy, 2A202603192 — tác giả L2; phụ trách script.
- DC: Nguyễn Đức Cường, 2A202603040 — tác giả L3; gom audit và snapshot.
- MH: Phạm Mạnh Hùng, 2A202603240 — tác giả L4; phụ trách QC5.
- Tiền tố task mặc định `DAY24-SEQ04` là tên kỹ thuật, chưa phải mã nhóm do Coach cấp.

## Trạng thái

Đã chuẩn bị danh sách và lịch, chưa xác nhận đã gán nhãn, kiểm chéo hoặc nghiệm thu. Chưa có task ID của phiên này. Mỗi tác giả tạo task phần mình trên CVAT local của mình; K1/K2 đến máy tác giả để kiểm.

Frame bẫy do Coach chỉ định: chưa có thông tin. Chưa xác nhận độ phủ lớp và số cuboid trong 50 m đáp ứng hạn ngạch QC5; phải kiểm sau khi có nhãn. Các phần việc nằm trong cùng một sequence, không xem chúng là các cảnh độc lập.

## Kiểm tra chuẩn bị

- Dry-run của `scripts/upload_cvat.py` đạt cho cả L1–L4. Mỗi gói có 6 PCD và 42 ảnh; CRC ZIP đạt.
- Đã kiểm 168 ảnh camera được chọn. XYZ của toàn bộ 24 PCD khớp chính xác BIN nguồn, tổng 1465532 điểm. Đây là kiểm tra chuyển đổi dữ liệu, không phải độ chính xác annotation.
- 7 kiểm thử uploader đạt, gồm giữ nguyên XYZ, liên kết ảnh, từ chối dữ liệu lỗi và không sửa annotation của task đã có.
- CVAT tại `http://localhost:8080` chưa phản hồi ở lần kiểm tra chuẩn bị; chưa kiểm upload thực tế hoặc giao diện. Task mới do script tạo sẽ trống nhãn; PointPillars và snapshot r0 là bước tiếp theo.

Xem hướng dẫn upload và bảng phân công tại `ngay-24/sequence04.md`.

## Ghi chú L3 (DC)

- Task CVAT trên máy DC: `DAY24-SEQ04-L3-DC`, task 35 / job 38. Pre-label PointPillars (cấu hình `best_config.json` Day 14 của DC): 69 hộp / 6 frame.
- Lần xuất đầu tiên được chạy sau khi tác giả đã sửa, nên nội dung là bản tác giả (65 hộp, ID server 4429–4503). Tệp đó được đổi tên thành `snapshots/r1_L3_T.csv`; ID khớp đúng 65 hộp của task 35 tại thời điểm xuất.
- Không còn bản xuất CVAT của trạng thái pre-label. `snapshots/r0_L3.csv` vì vậy là chính tệp CSV pre-label đã nạp vào task 35 (`prelabel.py push`), cùng hộp và tọa độ nhưng ID dạng `p1…p69` thay cho ID server. Chi phí sửa r0 → r1_T: 10,8 (giữ 57, sửa 1, xóa 11, thêm 7).

## Ghi chú L1 K1 (DC gom)

- `snapshots/r1_L1_K1.csv` do BD sửa offline trên `r1_L1_T.csv` bằng LiDAR Data-VF, không xuất từ task 47 trên máy NA. Khác `_T` đúng 6 hộp khớp 6 dòng `da_sua=co` trong audit của BD. Task 47 cần được cập nhật 6 sửa này và xuất lại `r1_L1_K1.csv` trước lượt K2.

## Ghi chú L2 K1 (DC)

- `snapshots/r1_L2_K1.csv` do DC kiểm offline trên `r1_L2_T.csv` của BD bằng LiDAR Data-VF và chiếu hộp lên ảnh camera (calib `cam_to_velo` + méo Brown), không xuất từ task L2 trên máy BD. 130 → 127 hộp: xóa 4 (1 hộp ma, 3 hộp xe ego tại tâm cảm biến), sửa 12 (11 hạ/nâng đáy theo nền, #141 dời tâm 1,23 m sang BMW trắng), thêm 1 (xe van trắng s04f21, ID offline `DC-moi-1`). Chi phí sửa r1_T → K1: 9,5.
- 18 dòng audit lượt 2 (`nguoi_kiem=DC`) đều `da_sua=co`. Hộp xe ego được xóa theo cách L1/L3 đã làm; cần NA chốt quy tắc này trong guideline v1.
- BD cần áp bản này lên task L2 bằng `local/dong_bo_task.py --snapshot ket-qua/snapshots/r1_L2_K1.csv --apply --allow-delete`, rồi xuất lại `r1_L2_K1.csv` (ID server thay cho `DC-moi-1`) trước khi MH làm K2.

## Ghi chú L1 K2 (DC)

- DC kiểm `r1_L1_K1.csv` bằng camera và LiDAR: 11 hộp pre-label bị xóa còn ≥30 điểm đều là hàng rào, bụi cây hoặc tường trên ảnh, nên xóa đúng; không hộp nào lệch đáy quá 0,30 m; các hộp K1 đã sửa khớp vật trên ảnh. Không phát hiện lỗi mới, nên `r1_L1_K2.csv` giống `r1_L1_K1.csv` và audit lượt 3 của L1 không có dòng.
- Ca chưa chắc: s04f05 vị trí pre-label #4121 (x=22,2 y=-12,6) có sedan tối sau lan can trên cam06, nhưng LiDAR chỉ thấy lan can cao khoảng 1,25 m, nên chưa thêm hộp.
