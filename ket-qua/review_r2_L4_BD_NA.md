# L4 — K1 hỗ trợ BD và K2 NA, vòng 2

Thực hiện theo yêu cầu NA làm lượt đang chờ cho vai BD, sau đó hoàn tất lượt K2 của NA. Cả hai lượt được hỗ trợ trong phiên làm việc trên máy NA; báo cáo không khẳng định Duy trực tiếp kiểm/ký hoặc hai lượt là hai người kiểm độc lập. Giữ đúng mã vai, lịch và nguồn dữ liệu để nhóm đối chiếu.

## Đầu vào và phiên bản

Đầu vào K1 là r2_L4_T.csv của MH, 60 hộp. Khác bản cuối vòng1 ở yaw của 4228: từ 1.5798073464 sang 4.7214 rad. Cam01/cam03 thấy đuôi xe trắng, hướng mới khoảng270.5 độ phù hợp; đã đồng bộ đúng thay đổi của tác giả vào bản task48 trước kiểm, không ghi đó là lỗi K1 mới phát hiện.

Sau xem cổng QC và camera, xuất r2_L4_K1.csv từ API task48; dùng chính file đó làm đầu vào K2 rồi đọc lại API và xuất r2_L4_K2.csv. Mỗi file 60 hộp/6 frame, ID server task48. Hai lượt không phát sinh sửa hình học, lớp hoặc thuộc tính; dữ liệu nhãn khớp bản T. Đây là xuất lại sau kiểm, không phải đổi tên một file để lấp mốc. Snapshot T và vòng1 giữ nguyên.

## Phạm vi và cổng QC

Đã dựng 58 bộ camera/Top/Side/Front trong 50 m, quét 7 camera của cả 6 frame và đối chiếu các vật thiếu còn chờ. Hai hộp ngoài50m giữ nguyên. Kiểm riêng hướng4228, Cyclist4749 được thêm cuối vòng1, ca nền4241 và tư thế người với xe đạp đã ghi trước đó.

Cả T/K1/K2 có một cờ script R_DAY tại s04f59/4241. Nền vòng4m cho lệch0.307m, vòng1m có21điểm cho0.266m, vòng0.4m có6điểm cho0.076m. Theo CR-01, chưa đủ căn cứ tự hạ hộp; giữ hình học và ghi ca chờ trong gate_r2_L4_K1_BD.csv, gate_r2_L4_K2_NA.csv.

## Audit hai lượt

| Lượt | Người kiểm theo vai | File audit | Lỗi đã ghi | Đã sửa |
| --- | --- | --- | ---: | ---: |
| K1, luot=2 | BD | audit_r2_L4_K1_BD.csv | 4 E5 | 0 |
| K2, luot=3 | NA | audit_r2_L4_K2_NA.csv | 4 E5 | 0 |

Các dòng đều round=2, lat=L4, tac_gia=MH, nguon_loi=PL, da_sua=khong và co_bi_script_co=0. E5 không có hộp ở đầu vào nên box_id trống. Cùng bốn vật được ghi ở mỗi lượt vì vẫn chưa sửa, không phải tám người thiếu khác nhau và không đồng loạt gọi là lỗi người kiểm trước bỏ sót.

Bốn vật: người áo/mũ vàng s04f54 (trong30m), người áo/mũ vàng s04f56 (trên30–50m), hai người gần xe đẩy s04f59 (trên30–50m). Camera xác minh có người nhưng cụm ROI có thể nằm trên nền/hàng rào/xe đẩy và các view chưa chốt cùng tâm3D. Theo CR-04 giữ ca chờ, không thêm hộp lên tọa độ nền chỉ để đủ số. Ca s04f54 là E5 nang đã ghi audit; cần xử lý/phân xử trước nghiệm thu.

Việc đủ snapshot hoặc checkpoint cấu trúc không đóng các E5 này, không xác nhận Release và không có số Gold để tính accuracy/F1. NA thông báo Coach không chỉ định frame khó; chưa có danh sách đủ căn cứ tính hạn ngạch ≥6 cuboid thuộc frame khó do Coach chỉ định.
