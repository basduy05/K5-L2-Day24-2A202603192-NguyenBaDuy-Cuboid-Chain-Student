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

## Trạng thái tại thời điểm chốt vòng 1

Đã bổ sung kiểm K2 L4 hỗ trợ vai BD theo yêu cầu NA, lưu task48 và xuất snapshot mới; chi tiết trong [báo cáo K2](review_r1_L4_K2_BD.md). Không coi đây là xác nhận Duy trực tiếp kiểm hoặc task trên máy MH đã sửa. Bốn E5 cuối vòng còn chờ phân xử. Coach chưa duyệt CR; cr_form.csv hiện có 5 đề xuất chờ duyệt. Theo yêu cầu NA, chưa đưa guideline_v1.md vào hồ sơ chính thức. Chưa thực hiện Vòng2, QC 5 hoặc kết luận đủ bài cuối buổi.

## Cập nhật vòng 2 — ngày 11/12/2026

Sau mốc vòng 1 ở trên, NA đã thông báo Labcoach xác nhận CR-01..05. Trạng thái hiện tại trong cr_form.csv/guideline_v1.md là đã duyệt theo nguồn xác nhận của NA; không có tài liệu/chữ ký trực tiếp của Coach kèm theo. Không đọc đoạn lịch sử vòng 1 như trạng thái phê duyệt hiện tại.

| Snapshot | Đầu vào | Nơi lưu | Kết quả |
| --- | --- | --- | --- |
| r2_L1_T.csv | r1_L1_K2.csv,101 hộp | Task47/job47 local NA | 101 hộp, chỉ sửa11 occluded; giữ ID và hình học. |
| r2_L1_K1.csv | K1 DC từ ede6599,102 hộp, hộp mới ID tạm DC-r2-L1-1 | Task47/job47 local NA | Áp2 sửa DC bàn giao, xuất102 hộp; ID mới4879, map id_maps/r2_L1_K1.csv. Giữ bản nhận trong Git/local; T không đổi, chưa làm K2 BD. |
| r2_L3_K1.csv | r2_L3_T.csv,68 hộp, ID task35 DC | Task54 local NA | Đồng bộ 2 hộp mới của tác giả trước kiểm; snapshot68 hộp giữ lớp/hình học/occluded củaT; ánh xạ id_maps/r2_L3_K1.csv. Audit K1 chỉ có tiêu đề vì chưa có lỗi mới chắc chắn. |
| r2_L4_K1.csv | r2_L4_T.csv,60 hộp của MH | Task48/job48 local NA, hỗ trợ vaiBD | Đồng bộ yaw4228 của tác giả trước kiểm; không sửa nhãn trong K1, ghi4 E5 còn chờ. |
| r2_L4_K2.csv | r2_L4_K1.csv,60 hộp | Task48/job48 local NA | 60 hộp, không sửa nhãn; cùng4 E5 còn chờ và 1 cờ nền chưa phân xử. |
| r2_L2_T.csv | r1_L2_K2.csv,127 hộp | Task55/job55 local NA, hỗ trợ vaiBD | Bản sao riêng,32 occluded đã sửa; giữ lớp/hình học; id_maps/r2_L2_T.csv nối cả ID nguồn DC-moi-1 với ID server thật. |

L4 K1/BD và K2/NA được hỗ trợ trong cùng phiên, không coi là hai lượt kiểm độc lập của hai người. K2 L1 để BD tự thực hiện khi có K1 DC theo yêu cầu mới nhất của NA. Không sửa task trên máy DC/MH/BD hoặc tạo bản K2 còn thiếu bằng đổi tên tệp. Bốn E5 và các ca LOW_VISIBILITY chưa tự đóng khi guideline được duyệt.

Phần NA chuẩn bị cho bước cuối: member_report_v1.md, na_report_evidence.json, qc_notes_NA.md và handoff_NA_to_MH.md. Chưa khóa đủ 4 K2 để QC 5, chưa có số Gold và chưa có kết luận Release. NA đã thông báo nộp bài trên LMS; đây là ghi nhận lời NA, chưa kiểm tra biên nhận hoặc xác nhận bản cập nhật sau đó đã được chấm.

## Cập nhật cuối Vòng 2 và QC 5 (11/12/2026 — phiên MH)

- **L4 T vòng 2 (`snapshots/r2_L4_T.csv`):** Do `MH` thực hiện từ `r1_L4_K2.csv` theo `guideline_v1.md`, sửa thêm 1 ca ngược đầu `E1` (`s04f56`, `id=4228`) sau khi xác minh trên `cam01` và chạy cổng QC `checks.py` (còn 1 cờ nền `4241` giữ theo `CR-01`).
- **L2 K1 vòng 2 (`snapshots/r2_L2_K1.csv`, `audit_r2_L2_K1_MH.csv`, `gate_r2_L2_K1_MH.csv`):** Do `MH` thực hiện từ `r2_L2_T.csv`; xác minh camera `cam01`/`cam08` và sửa 2 ca ngược đầu `E1` nguồn `PL` (`s04f15` `id=4761` và `id=4764`).
- **L3 K2 vòng 2 (`snapshots/r2_L3_K2.csv`, `audit_r2_L3_K2_MH.csv`, `gate_r2_L3_K2_MH.csv`):** Do `MH` thực hiện từ `r2_L3_K1.csv`; đối chiếu LiDAR và `checks.py`, 0 lỗi mới xác minh.
- **Hỗ trợ hoàn tất L1 K2 (`r2_L1_K2.csv`, vai `BD`) và L2 K2 (`r2_L2_K2.csv`, vai `DC`):** Thực hiện trên máy `MH` sau khi cả `BD` và `DC` đồng ý để kịp khóa bộ v1 và nghiệm thu QC 5; giữ nguyên toàn bộ ID server từ đầu vào K1, đối chiếu toàn bộ cờ `checks.py` trong `gate_r2_L1_K2_BD.csv` và `gate_r2_L2_K2_DC.csv`. Ghi nhận minh bạch đây là lượt kiểm hỗ trợ, không mạo danh kiểm độc lập trên máy riêng.
- **Gom `audit_log_r2.csv` và nghiệm thu QC 5 (`qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md`, `present.pdf`):** Do `MH` tổng hợp trên bộ 4 snapshot `r2_L*_K2.csv` đã khóa.

## Đồng bộ hồ sơ ngày11/12/2026

Hồ sơ đã đủ 12/12 snapshot vòng2 và audit tổng12 dòng; bộ 4 K2 có 357 hộp,354 trong50m. QC ghi64 mẫu và 9 frame, quyết định Rework với4 E5 L4;3 ca gate và LOW_VISIBILITY L3/4694 còn chờ. Báo cáo NA đã đồng bộ số đo sau kiểm chéo, đạt mục tiêu nguồn T theo audit; chưa có điểm Coach hoặc số Gold. Các đoạn nói chưa có K2 phía trên là trạng thái ở mốc trước, không phải trạng thái hiện tại.
