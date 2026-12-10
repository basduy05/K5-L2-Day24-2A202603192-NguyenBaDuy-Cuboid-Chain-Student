# Kết quả sprint script — vòng 1

`checks.py` có 6 hàm rule_*, không ghi annotation. Chạy trên cùng Data-VF sequence_04 và 8 snapshot T/K1 của L1–L4; lượt2 đối chiếu T, lượt3 đối chiếu K1. Không đo recall trên K2 vì các lỗi đã được sửa sau lượt kiểm. Bộ snapshot và phương thức kiểm ngoại tuyến được ghi trong review_provenance.md.

## Số đo thực tế

Nguồn: [script_eval_r1.json](script_eval_r1.json), [flags_eval_r1.csv](flags_eval_r1.csv), [audit_log_r1.csv](audit_log_r1.csv).

- Audit gồm 132 dòng. Có 112 khóa lỗi đo được trên hộp đầu vào; 20 dòng E5 không có box_id được ghi ngoài mẫu, không đưa vào mẫu số recall.
- Script phát 211 khóa cờ duy nhất và khớp 43 khóa audit.
- **Recall = 43/112 = 38.39%. Precision tối thiểu = 43/211 = 20.38%.** JSON làm tròn thành 0.384 và 0.204. Đây là độ khớp cờ với audit, không phải độ chính xác annotation, F1 hay so Gold.
- 168 cờ chưa khớp audit không được đồng loạt gọi là cờ nhầm: có thể là lỗi người kiểm chưa ghi hoặc là cảnh báo sai. Chưa xem hết các cờ này.

| Luật | Điều kiện phát cờ | Cờ / khớp audit trên dữ liệu thật |
| --- | --- | --- |
| R_DAY | Đáy lệch 5th percentile nền quanh hộp >0.30 m, đủ điểm hỗ trợ | 32 / 15 |
| R_SIZE | Kích thước ngoài khoảng lớp tham chiếu có dung sai 15% | 0 / 0 |
| R_PTS | Dưới 5 điểm trong hộp; cần camera xác minh E6 | 4 / 1 |
| R_DUPLICATE — mới | Cùng lớp, BEV-IoU >0.70 và giao chiều cao ít nhất 50% | 0 / 0 |
| R_YAW — mới | Trục chính đám điểm đủ dài lệch trục hộp >30 độ; có điều kiện đủ điểm/độ phủ | 0 / 0 |
| R_OCCLUSION — mới | Hộp đang occluded=0 và vật khác chặn ít nhất 3/9 tia mô phỏng từ LiDAR | 175 / 27 |

Các luật có 0 cờ có precision chưa xác định, giữ null nếu xuất số đo riêng. R_YAW chỉ biết trục, không phân biệt đầu/đuôi 180 độ; vì vậy không bắt được các lỗi E1 ngược đầu trong audit. R_SIZE dùng lớp ghi trong CSV, nên hộp Car thực tế là Cyclist có thể vẫn lọt khoảng Car. R_OCCLUSION không mô phỏng đầy đủ 7 vị trí camera hoặc hàng rào/cây chưa có hộp, nên chỉ dùng để tìm ca cần xem lại.

## Kiểm lại cờ và hạn chế

Đã đo lại BIN gốc tại ba cờ E2 L1:

| Frame / ID | Lệch nền vòng 4 m | Lệch nền vòng 0.4 m | Số điểm vòng 0.4 m | Kết luận |
| --- | --- | --- | --- | --- |
| s04f03 / 4098 | 0.540 m | 0.092 m | 29 | Cờ nhầm do lẫn nền đường thấp hơn sân trạm xăng. Giữ annotation. |
| s04f03 / 4102 | 0.356 m | 0.090 m | 25 | Cờ nhầm cùng nguyên nhân. Giữ annotation. |
| s04f08 / 4130 | 0.419 m | 0.045 m | 2 | Nền sát hộp quá ít điểm để tự kết luận E2; chuyển phân xử. Giữ annotation. |

Ca người mũ đỏ 4679 có 0 điểm thân người nhưng camera xác minh người thật. Hộp này chỉ xuất hiện ở K2 nên không đưa vào số đo T/K1 bên trên; dùng làm ví dụ vì sao không được tự xóa hộp ít điểm. CR-01/CR-04 đề xuất xử lý nền và sai số camera, chưa được Coach duyệt.

28 kiểm thử của repo đã qua khi chạy `PYTHONUTF8=1 python -m unittest discover -s tests -v`. Ba kiểm thử mới dùng dữ liệu tổng hợp để kiểm IoU xoay/giao chiều cao, tia che khuất và giới hạn trục yaw 180 độ. Các ca tổng hợp không được cộng vào recall/precision của VF.

## Chạy lại

```powershell
$env:PYTHONUTF8='1'
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf data/Data-VF --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
```

Số đo đã chạy lại sau khi bổ sung audit K2 L4 hỗ trợ vai BD; các E5 còn chờ không đồng nghĩa đã được sửa. Không chỉnh tham số để biến ca chưa xem thành đạt. Cổng script chưa thay thế quét camera hoặc nghiệm thu QC5.
