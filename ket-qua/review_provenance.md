# Nguồn snapshot và bàn giao NA — vòng 1

Nhóm làm từ xa theo yêu cầu NA. Các bản CVAT local dưới đây dùng cùng BIN và 7 camera đồng bộ của Data-VF sequence_04. Đây là các bản kiểm riêng trên máy NA; không khẳng định task trên máy DC/MH đã được sửa. ID snapshot xuất từ server local thật; ID audit lấy từ snapshot đầu vào đúng lượt.

| Snapshot | Đầu vào | CVAT lưu trên máy NA | Kết quả |
| --- | --- | --- | --- |
| r1_L1_K2.csv | K1 L1, 97 hộp | Task47/job47 | 101 hộp; DC kiểm, NA áp 5 sửa và xuất; audit DC đã cập nhật 5 dòng co. |
| r1_L3_K2.csv | K1 L3, 66 hộp, nhận từ MH | Task54 | 66 hộp; 24 thuộc tính occluded được bật; lớp/hình học đầu vào giữ nguyên. Task gốc DC được báo là task35 trên máy DC; không truy cập/sửa task đó. |
| r1_L4_K1.csv | T L4, 60 hộp, nhận từ MH | Task48/job48 | 59 hộp sau xóa một hộp cột; 27/32 dòng audit được sửa; 5 E5 còn chờ định vị. |
| r1_L4_K2.csv | K1 L4, 59 hộp | Task48/job48 | 60 hộp; thêm Cyclist 4749 và bật occluded cho 4190/4201. Audit 7 dòng: 3 sửa, 4 E5 còn chờ. |

K2 L3 đổi sang ID của task54; K1 L4 đổi sang ID của task48. [Bảng L3](id_maps/r1_L3_K2.csv) và [bảng L4](id_maps/r1_L4_K1.csv) nối source_id với local_id. Các bản r0/T/K1 đầu vào được giữ nguyên. Khi kiểm K2 L4, **BD dùng ID trong r1_L4_K1.csv mới**, không lấy ID bản T hoặc file MH từng đặt nhầm tên K1.

## K1 L4 đã lưu

Audit [audit_r1_L4_K1_NA.csv](audit_r1_L4_K1_NA.csv) dùng round=1, lat=L4, tac_gia=MH, nguoi_kiem=NA, luot=2 và ID gốc của T.

- Xóa nguồn 3798: Pedestrian thực tế là cột nhà chờ, đã đối chiếu điểm và cam06.
- Nguồn 3774/3839 đổi Car thành Cyclist và căn lại hộp người+xe. 3774 còn thấy đầu/mũ sau sedan đỏ; phần bị che được suy luận. Khi căn 3774, tâm được đưa về (-6.95;-15.20), kích thước 2.2/0.9/1.85 m. 3839 dùng tâm (-5.3;-39.0), kích thước 2.2/0.9/1.85 m. Đây là đo từ point cloud/camera, chưa có Gold.
- Nguồn 3804/3829: căn đáy về nền -1.80 m, giữ mặt trên và tăng chiều cao tương ứng; nền sát vật kiểm lại bằng các vành 0.4–1 m.
- Bật occluded cho 20 hộp có bằng chứng bị xe hoặc hàng rào che.
- 5 E5 chưa thêm hộp. Có người/xe thật trên camera nhưng các điểm ROI có thể thuộc nền/hàng rào/xe đẩy; vị trí suy ra từ camera khác nhau chưa đồng nhất. Đã giữ da_sua=khong thay vì nhập tọa độ tham khảo như tọa độ đã chốt. Cần BD/Coach phân xử: người áo vàng s04f54, người áo vàng và người lái xe s04f56, hai công nhân cạnh xe đẩy s04f59.

Các ca tư thế người với xe đạp 3881/3882/3883, đáy 3878 gần ngưỡng và hai hộp ngoài 50 m tiếp tục giữ nguyên. K1 không phải kết luận nhãn đã đúng hoàn toàn.

## K2 L3 đã lưu

Audit [audit_r1_L3_K2_NA.csv](audit_r1_L3_K2_NA.csv) dùng tac_gia=DC, nguoi_kiem=NA, luot=3 và box_id từ K1 của MH. Có 24 E8, nguồn PL=21/T=3; đều co trên bản local task54. Đã xem 65 hộp trong 50 m, 42 ảnh camera cùng Top/Side/Front. Một hộp ngoài 50 m giữ nguyên.

Hộp nguồn 4440 tại 47.2 m có yaw 197 độ và bị che nhiều; chưa đủ căn cứ xoay/xóa. Mũ người xuất hiện sau xe đỏ ở s04f38 chưa đủ căn cứ tạo hộp 3D mới. Việc chưa xác minh được lỗi không có nghĩa đã có Gold hoặc nhãn hoàn hảo.

Audit MH ở L3/4468/E8 được đối chiếu r0 p2 và sửa nguồn T thành PL; [audit_corrections.csv](audit_corrections.csv) lưu thay đổi này. Không thay đổi nội dung sửa hình học của MH.

## Phần còn lại

Đã bổ sung kiểm K2 L4 hỗ trợ vai BD theo yêu cầu NA, lưu task48 và xuất snapshot mới; chi tiết trong [báo cáo K2](review_r1_L4_K2_BD.md). Không coi đây là xác nhận Duy trực tiếp kiểm hoặc task trên máy MH đã sửa. Bốn E5 cuối vòng còn chờ phân xử. Coach chưa duyệt CR; cr_form.csv hiện có 5 đề xuất chờ duyệt. Theo yêu cầu NA, chưa đưa guideline_v1.md vào hồ sơ chính thức. Chưa thực hiện Vòng2, QC5 hoặc kết luận đủ bài cuối buổi.
