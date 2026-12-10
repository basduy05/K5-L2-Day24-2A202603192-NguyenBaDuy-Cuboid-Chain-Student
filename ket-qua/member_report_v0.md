# Điểm yếu và mục tiêu trước vòng 2

Nguồn: audit_report_r1.json và snapshot T vòng1. Số liệu đã cập nhật sau K2 L4 hỗ trợ vai BD. Mục tiêu dưới đây là đề xuất cho nhóm chốt trước khi bắt đầu vòng2, chưa ghi rằng các thành viên đã đồng ý.

| Vai | Hộp ở T vòng1 | Lỗi nguồn T trong audit | Lỗi/10 hộp | Mục tiêu đề xuất vòng2 | Hành động |
| --- | ---: | ---: | ---: | ---: | --- |
| NA | 94 | 7 | 0.745 | <= 0.40 | Quét 7 camera/6 frame trước xuất T; chiếu cụm điểm hộp mới sang view thứ hai để tách người với cột. |
| BD | 130 | 2 | 0.154 | <= 0.10 | Kiểm các hộp sát gốc cảm biến và quét vật thiếu; áp dụng quy tắc ego mới chỉ khi CR được duyệt. |
| DC | 65 | 4 | 0.615 | <= 0.30 | Kiểm occluded có hệ thống, đặc biệt hộp mới và vùng sau vật gần/hàng rào. |
| MH | 60 | 3 | 0.500 | <= 0.20 | Kiểm occluded của hộp mới; xác minh người lái xe trước khi dùng khoảng kích thước Car; đóng các ca chờ bằng điểm và camera. |

Định nghĩa giữ cho vòng2: số dòng lỗi xác minh có nguon_loi=T do từng tác giả tạo trong vòng, khử trùng theo cách audit_report.py, chia số hộp snapshot T của cùng phần việc rồi nhân 10. Không trộn lỗi PL hoặc lỗi người kiểm gây thêm vào tử số này. Nếu số hộp thay đổi phải giữ mẫu số thực và giải thích chênh lệch. Đây là số lỗi/10 hộp, không phải tỷ lệ hộp sai hoặc accuracy.

Các lỗi nguồn PL/T còn ở đầu vào K2: K1 BD còn 4 dòng E5; K1 DC còn 4 E1 và 1 E2; K1 MH còn 24 E8. K1 NA còn 5 E5 và 2 E8 theo audit K2 L4; 5 E5 đã ghi ở K1 và còn chờ, không đồng loạt gọi là lỗi bỏ sót. K2 đã thêm một Cyclist và sửa hai E8; còn bốn E5 Pedestrian cần phân xử. Lỗi tâm 4677 nguồn K1 được ghi riêng ở audit DC và đã sửa trên task47.

Vòng2 đổi K1/K2 theo schedule_r2.csv, giữ tác giả và frame. Chỉ áp dụng CR được Coach duyệt; chưa có số đo vòng2, không tạo member_report_v1 bằng cách sao chép số vòng1.
