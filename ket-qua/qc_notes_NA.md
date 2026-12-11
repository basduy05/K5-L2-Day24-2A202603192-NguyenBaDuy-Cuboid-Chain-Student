# Ghi chú kiểm trước QC 5 — NA

Đối chiếu ngày 11/12/2026 tại main `8570928`. Đây là phần bàn giao bằng chứng cho MH trước khi khóa lô, chưa phải phiếu QC 5 chính thức hoặc mẫu ngẫu nhiên60 hộp. Các lượt T/K1/K2 trước đó không được tính lại thành kiểm QC độc lập.

## Phiên bản tại lúc chuẩn bị

L4 hiện có bản cuối `snapshots/r2_L4_K2.csv`,60 hộp,58 hộp trong 50 m; SHA-256 `bd086cce8abd168c4a288864588b294aef514e67c9227d9b6a282a3982919743`. Trong lượt chuẩn bị này đã xem lại overview7 camera ở s04f54/s04f56/s04f59 và crop người áo vàng; đối chiếu audit4 E5 của K2 và các ghi chú định vị trước đó. Chưa thay đổi nhãn hoặc xuất bản K2 mới.

Tại mốc chuẩn bị 8570928, chưa có 3 bản cuối L1/L2/L3 K2 nên chưa khóa được lô toàn nhóm. Cần khóa4 K2 + guideline + danh sách frame + commit trước khi lấy mẫu chính thức. Nếu một snapshot thay đổi, phải đối chiếu lại các nhận xét dưới đây với bản mới.

## Ca chuyển MH phân xử

| Mã bàn giao | Frame, view | Vật/bằng chứng | Mức ghi trong audit hiện có | Trạng thái |
| --- | --- | --- | --- | --- |
| NA-QC-01 | s04f54, cam08/cam09 | Người áo phản quang/mũ vàng trước hàng rào công trường; crop thấy rõ người, chưa có hộp riêng | E5 nang, vùng≤30 m theo audit | Chưa chốt cùng tâm 3D giữa các view; không dùng cụm ROI nền làm tọa độ người |
| NA-QC-02 | s04f56, cam08/cam09 | Người áo/mũ vàng phía sau; crop xác nhận người thật | E5 chinh, vùng>30–50 m theo audit | Điểm ROI có thể thuộc hàng rào; chưa thêm hộp |
| NA-QC-03 | s04f59, cam03/cam01 | Người bên trái cặp công nhân gần xe đẩy | E5 chinh, vùng>30–50 m theo audit | Chưa tách tâm người với xe đẩy/nền đáng tin cậy |
| NA-QC-04 | s04f59, cam03/cam01 | Người thứ hai phía sau/bên phải xe đẩy | E5 chinh, vùng>30–50 m theo audit | Phần dưới bị che; chưa chốt tâm 3D riêng |
| NA-QC-05 | s04f59, box4241 | Nền vòng4m lệch0.307 m, vòng 1 m có 21 điểm lệch0.266 m, vòng0.4 m có 6 điểm lệch0.076 m | Cờ E2, chưa xác minh lỗi | Giữ hình học theo CR-01; cần chọn đúng mặt nền sát vật |

Khoảng cách/mức của4 E5 giữ nguồn audit đã có, chưa phải phép đo3D mới hoặc Gold. Cùng4 vật được ghi ở K1 và K2, không cộng thành8. Khi quét QC chính thức, ghi lại bằng chứng, phạm vi, kết luận từng vật và người phân xử; không điền một giá trị `dist_m` giả chỉ để qua mẫu CSV. Hình camera/BIN/BEV tiếp tục nằm local, không đưa vào fork hoặc PDF.

## Cách chốt QC 5

Sau khi khóa đủ 4 K2, MH lấy≥60 hộp duy nhất trong 50 m,≥10/phần; bốc trong từng nhóm và ghi seed, có Truck/Bus và cả hai dải khoảng cách nếu tồn tại. Nhóm đã thông báo Coach không chỉ định frame khó: chưa có căn cứ đáp ứng hạn ngạch≥6 hộp thuộc frame khó do Coach chỉ định; không tự gọi các frame ở bảng trên là frame Coach giao và không xem việc thiếu chỉ định là được miễn hạn ngạch.

NA có thể kiểm phần mẫu MH phân công sau khi khóa. Chưa ghi nhận phần mẫu nào là đã nghiệm thu trong tài liệu này. Cần quét≥1 frame/phần để tìm E5, tách nhật ký quét frame với mẫu cuboid. Nếu phạm vi lô chưa xác minh thì Hold; sau xác minh, một E5 nang đã xác nhận buộc Rework theo `docs/qc5.html`. Không đóng ca hoặc kết luận Release chỉ vì đủ tệp/ít cờ script.

## Đồng bộ sau QC 5 - 11/12/2026

Theo bộ bài7fb8a37, đã có đủ 4 K2,357 hộp (354 trong50m). MH đã ghi64 hộp mẫu và 9 frame quét;4 ca NA-QC-01..04 được chuyển vào qc5-frames.csv thành QF-07..10. Decision hiện tại là Rework, không phải đang chờ tạo hồ sơ QC. Ba ca gate4130/4876/4241 vẫn chờ; LOW_VISIBILITY L3/4694 giữ ghi chú riêng. Chưa có frame khó do Coach chỉ định để xác nhận hạn ngạch6 hộp; thiếu chỉ định không tự được xem là miễn hạn ngạch. Bản chuẩn bị phía trên giữ làm dấu vết, không tính lại thành một lượt QC mới của NA.
