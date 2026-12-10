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

- `snapshots/r1_L1_K1.csv` là bản K1 BD xuất từ task 47 sau khi lưu (gói `r1_L1_K1_BD.zip`, SHA256 `86b5871a…5463`, khớp MANIFEST): 97 cuboid / 6 frame. So với `_T`: bật occluded 30 hộp, đảo yaw #4129, thêm Pedestrian #4676 (s04f00), #4677 và #4678 (s04f05). Bản K1 offline 94 hộp trước đó và 7 dòng audit đi kèm đã được thay bằng bản này cùng 35 dòng audit mới của BD.
- r0 và T của L1 giữ nguyên, khớp checksum trong gói.

## Ghi chú L2 K1 (DC)

- `snapshots/r1_L2_K1.csv` do DC kiểm offline trên `r1_L2_T.csv` của BD bằng LiDAR Data-VF và chiếu hộp lên ảnh camera (calib `cam_to_velo` + méo Brown), không xuất từ task L2 trên máy BD. 130 → 127 hộp: xóa 4 (1 hộp ma, 3 hộp xe ego tại tâm cảm biến), sửa 12 (11 hạ/nâng đáy theo nền, #141 dời tâm 1,23 m sang BMW trắng), thêm 1 (xe van trắng s04f21, ID offline `DC-moi-1`). Chi phí sửa r1_T → K1: 9,5.
- 18 dòng audit lượt 2 (`nguoi_kiem=DC`) đều `da_sua=co`. Hộp xe ego được xóa theo cách L1/L3 đã làm; cần NA chốt quy tắc này trong guideline v1.
- BD cần áp bản này lên task L2 bằng `local/dong_bo_task.py --snapshot ket-qua/snapshots/r1_L2_K1.csv --apply --allow-delete`, rồi xuất lại `r1_L2_K1.csv` (ID server thay cho `DC-moi-1`) trước khi MH làm K2.

## Ghi chú L1 K2 (DC)

- DC kiểm K2 offline trên `r1_L1_K1.csv` (97 hộp), không ghi vào task 47. Phương pháp: chiếu mọi hộp ≤50 m lên đủ 7 camera mỗi frame, tìm cụm LiDAR nằm ngoài mọi hộp rồi đối chiếu từng cụm cỡ xe/người với camera, kiểm riêng 3 hộp mới và các ca chờ của BD.
- 5 dòng audit lượt 3, tất cả `da_sua=khong`: E5 người mũ đỏ s04f00 (vị trí ước tính bằng camera vì MPV #4089 che LiDAR), E7 #4677 (hộp nằm trên cột, người thật ở x=-13,15 y=27,73), E5 người đội mũ trắng s04f05 (d=32,4 m), E5 xe tải trắng trong trạm xăng s04f03 (d≈32 m), E5 ô tô bị #4109 che ở s04f05 (d≈39 m). Hình học đề xuất nằm trong `ghi_chu` của từng dòng.
- Ca chờ của BD đã đóng: cờ nền #4098, #4102, #4130 là cờ nhầm (điểm thấp nhất của #4130 là -1,80 so với đáy -1,75); #4105 là xe trắng có thật sau nhóm người đi bộ; ca "người ngồi" ở s04f05 thực ra là hai người đứng/đi (cụm A và B ở trên).
- Ca còn chờ: #4171 lớp Truck sau bụi cây (s04f00); người lái xe máy sau lan can s04f13 (LiDAR chỉ thấy dải bụi cây trên dốc cỏ, không tách được người); nhóm người xa ở trạm xăng s04f05 (49–63 m).
- NA áp 5 đề xuất lên task 47 qua API, đọc lại sau khi lưu rồi xuất `snapshots/r1_L1_K2.csv` (gói `r1_L1_K2_NA.zip`, SHA256 `d7684521…1e9a`): 97 → 101 hộp, sửa #4677 (x/y/z/h), thêm #4679 (người mũ đỏ, yaw π/2 do NA chọn), #4680, #4681 Truck, #4682 Car. DC đối chiếu: 96 hộp còn lại giữ nguyên, 4 hộp mới khớp đề xuất dưới 5 cm. Cả 5 dòng audit lượt 3 chuyển `da_sua=co`.
- Chi phí sửa r0 → K2 của L1: 41,7 (giữ 50, sửa 27, xóa 14, thêm 24; tiết kiệm 58,7% so với vẽ từ đầu). Cờ script còn lại trên K2: #4679 ít điểm (bị MPV #4089 che, camera xác nhận) và ba cờ nền nhầm #4098, #4102, #4130.


## Cập nhật bàn giao NA ngày 10/12/2026

Theo yêu cầu kiểm ngoại tuyến của NA, K2 L3 được lưu trên bản CVAT local task54 và K1 L4 trên bản local task48; có snapshot ID server thật và bảng ánh xạ ID trong id_maps. Audit dùng ID đầu vào đúng lượt; chi tiết và 5 E5 L4 chưa sửa nằm trong review_provenance.md. Chưa sửa task35 trên máy DC hoặc task gốc trên máy MH.

Đã thêm 24 dòng audit K2 L3 và 32 dòng K1 L4; tổng audit vòng 1 hiện 125 dòng. K1 L4 sửa 27 dòng và giữ 5 E5 chờ định vị. Bổ sung checks.py có 6 luật, số đo 42/110 recall và 42/211 precision tối thiểu theo audit, cùng 5 CR chờ duyệt. NA xác nhận chưa có phê duyệt Coach; theo yêu cầu mới nhất chưa đưa guideline_v1.md vào hồ sơ chính thức. Đầu vào r0/T/K1 của các lượt trước giữ nguyên.

Còn thiếu r1_L4_K2.csv và audit K2 L4 của BD. Vòng2/QC5 chưa thực hiện. Hạn nộp NA thông báo trong phiên làm việc là 23:50 ngày 10/12/2026, giờ Việt Nam.


## Bổ sung K2 L4 trước hạn 23:50

Theo yêu cầu NA, đã thực hiện hỗ trợ vai BD kiểm K2 L4 trên bản CVAT local task48: xem 57 hộp trong 50 m và quét 42 camera/frame; sửa E8 cho 4190/4201 và thêm Cyclist 4749 ở s04f56. Xuất r1_L4_K2.csv với 60 hộp, audit K2 7 dòng (3 co, 4 E5 khong). Bản K1 59 hộp giữ nguyên. Audit tổng 132 dòng; script_eval chạy lại cho recall 43/112 và precision tối thiểu 43/211. Bốn E5 còn chờ tâm 3D, các ca tư thế/đáy chưa rõ chuyển Coach phân xử. Không xác nhận Duy trực tiếp kiểm hoặc task máy MH đã được sửa. Đã đủ cấu trúc snapshot vòng 1; chưa phải nghiệm thu nhãn đúng hoàn toàn. Chưa có CR được Coach duyệt, chưa thực hiện Vòng2/QC5.


## Quyet dinh guideline v1

NA yeu cau duyet ngay CR-01..CR-05 va tao guideline_v1.md. Da ghi duyet noi bo nhom, nguoi duyet NA; chua co xac nhan Coach. V1 co changelog dung ma CR; khong tu dong dong ca cho, khong thay doi snapshot Vong1 hoac xac nhan da lam Vong2/QC5.

## Chi phí sửa Vòng1 (DC gom)

Tính bằng `scripts/prelabel.py cost` từ r0 đến r1_K2 (chi phí = 0.3·xóa + 1·thêm + 0.5·sửa).

| Phần | r0 → K2 | Giữ/sửa/xóa/thêm | Chi phí sửa | Vẽ từ đầu | Tiết kiệm |
| --- | --- | --- | --- | --- | --- |
| L1 | 91 → 101 | 50/27/14/24 | 41.7 | 101 | 58.7% |
| L2 | 141 → 127 | 99/22/20/6 | 23.0 | 127 | 81.9% |
| L3 | 69 → 66 | 47/11/11/8 | 16.8 | 66 | 74.5% |
| L4 | 113 → 60 | 44/7/62/9 | 31.1 | 60 | 48.2% |

Audit vòng 1 gộp 132 dòng, kiểm lại bằng bộ gom: 132/132 đủ mã lỗi/mức/bằng chứng.

## Ghi chú L3 T Vòng2 (DC)

- Đầu vào: `r1_L3_K2.csv` (66 hộp, ID task54 máy NA) đổi về ID task35 bằng `id_maps/r1_L3_K2.csv`; khác K1 đúng 24 cờ occluded. Đã đối chiếu DB task35 trước khi làm: khớp K1 66/66.
- Quét theo guideline v1: chạy `checks.py` (6 luật), soát cụm LiDAR ngoài hộp trong 50 m và chiếu hộp lên 7 camera ở 6 frame.
- Thêm 2 Cyclist (R-SEQ04-01, R-SEQ04-08):
  - s04f36 4505 tại (14.18;0.86), người đi xe máy làn ngược sau lan can, 170 điểm, d=14.2 m, occluded=1;
  - s04f38 4506 tại (-6.18;-13.30), người đi xe máy sau xe đỏ, 56 điểm thấy được, d=14.6 m, occluded=1. Cùng quỹ đạo với 4461 (s04f36) và 4504 (s04f41); frame giữa bị thiếu hộp. Tâm dọc trục được đẩy 0.25 m ra phía trước so với cụm điểm vì LiDAR chỉ thấy đuôi xe.
- Đã xem lại và giữ nguyên:
  - các hộp pre-label bị xóa ở s04f36 (p9, p15 nằm trên lan can/đã có 4500; p13 là điểm phía sau xe 4452 cùng tia nhìn) và s04f41/s04f44 (đã thay bằng Cyclist 4504/4496);
  - 2 cờ R_OCCLUSION của `checks.py` (4463 s04f36, 4485 s04f41): camera thấy rõ thân xe, không bị che → giữ occluded=0, ghi là cờ nhầm.
- Kết quả `snapshots/r2_L3_T.csv`: 68 hộp; chi phí r0 → r2_T = 18.8 (tiết kiệm 72.4%). DC đã ghi lên task35 bằng `local/dong_bo_task.py --apply` (24 occluded, 2 hộp mới); đọc lại DB task35 khớp snapshot 68/68, hai hộp mới nhận ID server 4505/4506. Lượt K1 (NA) lấy box_id từ file này.

## Ghi chú L1 K1 Vòng2 (DC)

- Đầu vào `r2_L1_T.csv` của NA (101 hộp, ID task47). Kiểm offline theo guideline v1: chạy `checks.py` (5 cờ), quét cụm LiDAR ngoài hộp trong 50 m (52 cụm cỡ xe/người) và chiếu lên camera; xem riêng 12 cụm gần (≤30 m) cùng các cờ.
- Ghi audit `audit_r2_L1_K1_DC.csv` (lượt 2, 2 dòng, có cột `co_bi_script_co`):
  - s04f03 4107 E8 nhe: xe nằm sau xe bạc 4104 trên cam09, bật occluded=1 (cờ R_OCCLUSION đúng; ca chờ của T được đóng).
  - s04f13 E5 nang: người đi xe máy làn ngược sau lan can, d=21.5 m, 61 điểm trùng người trên cam05. Thêm Cyclist `DC-r2-L1-1` (20.42;6.87). Đóng ca chờ "người lái xe máy sau lan can s04f13" của vòng 1.
- Giữ nguyên: cờ 4679 (camera xác minh, CR-04), 4098/4102 (nền sát xe đạt, CR-01), 4130 (ca chờ của T). Các cụm còn lại là lan can, bồn cây, cột, cây đỗ không người hoặc điểm phía sau xe khác cùng tia nhìn (4174, 4139, bus 4180); s04f10 nhóm xe máy sát tường xa sau lan can không thấy rõ người lái, giữ ca chờ LOW_VISIBILITY.
- `snapshots/r2_L1_K1.csv`: 102 hộp; chạy lại `checks.py` còn 4 cờ đã giải trình. Đây là bản kiểm offline: NA cần áp 2 thay đổi lên task47 rồi xuất lại để hộp mới có ID server; Duy dùng file này cho lượt 3, hộp mới tạm mang ID `DC-r2-L1-1`.

## NA áp bản K1 L1 DC trên task47

Sau khi nhận commit ede6599, NA đối chiếu2 ca với camera/point cloud, lưu occluded4107 và thêm Cyclist tại(20.42;6.87;-1.03), giữ hình học DC bàn giao. Hộp mới nhận ID server4879; xuất lại r2_L1_K1.csv gồm102 hộp, kèm id_maps/r2_L1_K1.csv. Đã sao lưu trước sửa, kiểm readback và xác nhận các hộp khác không đổi; T101 hộp giữ nguyên. Bản K1 offline gốc còn trong lịch sử Git và bản sao local. Đếm lại hộp mới có67 điểm trong thể tích, khác phép đếm61 theo ROI mà DC ghi, không sửa lời ghi nguồn của DC. Audit dùng ID từT, E5 vẫn để trống box_id. BD tự kiểm K2 trên bản K1 mới; NA chưa làm lượt 3 thay BD.
