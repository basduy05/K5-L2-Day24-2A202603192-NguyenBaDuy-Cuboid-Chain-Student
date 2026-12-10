# Báo cáo cải thiện v1 — nhóm ai20k

Cập nhật cuối ngày 11/12/2026 (MH tổng hợp sau khi hoàn tất đủ 12/12 snapshot Vòng 2 và gộp `audit_log_r2.csv` gồm 12 dòng). Đã chạy đầy đủ `scripts/audit_report.py` (`audit_report_r2.json`) và `scripts/script_eval.py --round 2` (`script_eval_r2.json`). Bằng chứng bổ sung của NA nằm trong [na_report_evidence.json](na_report_evidence.json) và nguồn hỗ trợ các lượt K2 được ghi minh bạch tại [review_provenance.md](review_provenance.md).

## Chỉ số và kết quả vòng 2

Giữ nguyên định nghĩa của [member_report_v0.md](member_report_v0.md): số lỗi xác minh có `nguon_loi=T` của tác giả, khử trùng theo `scripts/audit_report.py`, chia số hộp snapshot T của cùng vòng rồi nhân 10. Mẫu số là toàn bộ hộp snapshot T như báo cáo v0 (`94→101`, `130→127`, `65→68`, `60→60`). Không cộng lỗi `PL`/`K1` vào tử số tác giả, không thay lỗi bằng số cờ script.

| Vai | Lỗi T vòng 1 / hộp T | v1 (lỗi/10 hộp) | Mục tiêu trước vòng 2 | Lỗi T vòng 2 / hộp T | v2 (lỗi/10 hộp) | Tỷ lệ đạt mục tiêu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| NA | 7/94 | 0.745 | ≤ 0.40 | 0/101 | 0.000 | **100%** (`1.00`) |
| BD | 2/130 | 0.154 | ≤ 0.10 | 0/127 | 0.000 | **100%** (`1.00`) |
| DC | 4/65 | 0.615 | ≤ 0.30 | 0/68 | 0.000 | **100%** (`1.00`) |
| MH | 3/60 | 0.500 | ≤ 0.20 | 0/60 | 0.000 | **100%** (`1.00`) |

- **Tính điểm cải thiện theo Rubric:** `clamp((v2 − v1) / (muc_tieu − v1), 0, 1) = 1.00` cho cả 4 thành viên (`audit_report_r2.json` ghi `loi_tac_gia = []`). Trung bình = `1.00` → dự kiến **7.0 / 7.0 điểm cải thiện** (phụ thuộc xác nhận của Coach đối với các lượt K2 hỗ trợ đã khai báo trong `review_provenance.md`).
- **Tác động cổng QC (`script_eval_r2.json` vs `script_eval_r1.json`):** Tổng số cờ trên các snapshot T/K1 giảm từ **211 cờ** (Vòng 1) xuống **21 cờ** (Vòng 2, giảm **90.0%**). Vòng 2 có `audit_so_duoc = 3`, `khop = 1`, `recall = 1/3 (0.333)`, `precision_toi_thieu = 1/21 (0.048)`; `9` dòng `E5` chưa có hộp nằm ở `audit_ngoai_mau`. Lưu ý: 2 lỗi `E1` ở `L2` (`4761`, `4764`) do `MH` bắt ở K1 là lỗi nguồn `PL` (không thuộc lỗi nguồn `T` của `BD`); 4 ca `E5` ở `L4` là ca tồn đọng nguồn `PL` từ Vòng 1 đã đưa vào quyết định `Rework` ở QC 5.

## NA đã thực hiện

| Vai/lượt | Snapshot | Tổng hộp / trong 50 m | Kết quả thực tế |
| --- | --- | ---: | --- |
| T L1, task47 | r2_L1_T.csv | 101/101 | Đối chiếu camera và sửa11 occluded; giữ lớp/hình học của101 hộp và toàn bộ dữ liệu của90 hộp không sửa. Cờ giảm16→5. |
| K1 L3, task54 local | r2_L3_K1.csv | 68/67 | Đồng bộ đúng2 hộp mới của DC trước kiểm; không phát hiện thêm lỗi chắc chắn để sửa. Audit đủ14 cột, chỉ có tiêu đề. Kèm ánh xạ ID nguồn DC→local. |
| K2 L4, task48 local | r2_L4_K2.csv | 60/58 | Đối chiếu đầu vào K1; giữ nhãn, ghi4 E5 nguồnPL chưa chốt tâm 3D và1 cờ nền chờ phân xử. |

Mỗi phần có6 frame. Các lượt trên được hỗ trợ trong phiên làm việc trên máy NA. L4 K1 hỗ trợ vaiBD và K2 NA dùng cùng phiên, không coi đó là hai lượt kiểm độc lập của hai người. Không xác nhận task trên máy DC/MH đã được sửa; snapshot dùng ID server local thật và bảng ánh xạ đi kèm.

Hành động cải thiện của NA: quét7 camera của từng frame, xác minh vật bị che bằng camera thay vì bật thuộc tính chỉ theo giao tia; đối chiếu cụm điểm của hộp mới ở view thứ hai; tách nền sát vật với nền sân/đường khác cao độ. Ở T L1 có2 cờ nền đã giải trình4098/4102, hộp4679 camera-only và2 ca chờ4107/4130. K1 DC đã đóng4107 và ca người lái xe sau lan can s04f13;4130 còn chờ. Việc giảm11 cờ ở T không chứng minh giảm11 lỗi nguồnT sau kiểm chéo hoặc accuracy tăng.

Sau nhận K1 của DC, NA đối chiếu cam05/cam06 và cụm điểm hộp mới:67 điểm trong hộp, đáy cách nền ước tính0.016m. Số67 là phép đếm lại của NA, không thay số61 DC ghi trong audit theo ROI của bạn. Đã bật occluded4107 và thêm Cyclist ID server4879 trên task47, đọc lại API và xuất K1 thật102 hộp;101 hộp gốc chỉ4107 đổi thuộc tính. Bản K1 DC ban đầu có ID tạm `DC-r2-L1-1` được giữ trong lịch sử Git/bản sao local; `id_maps/r2_L1_K1.csv` nối sang4879. T101 hộp giữ nguyên. Đây là áp sửa K1 được bàn giao, không làm thay lượt K2 của BD.

## Thay đổi mẫu số, vai và quy tắc

L1 T vòng 1 có94 hộp, K2 vòng 1 và T vòng 2 có101: tăng7 hộp, khoảng7.45%. Số hộp T của cả nhóm đổi lần lượt94→101,130→127,65→68,60→60; phải dùng mẫu số thực từng vòng. Vòng2 giữ tác giả nhưng đổi K1/K2 theo `schedule_r2.csv`; không so số lỗi người kiểm giữa hai vòng như thể cùng đầu vào.

Guideline v1 áp dụng5 CR có trạng thái `da_duyet`, nguồn phê duyệt là Labcoach theo xác nhận của NA trong phiên làm việc. CR-01/04 yêu cầu ghi rõ nền, số điểm và bất định chiều sâu; phê duyệt quy tắc không tự đóng các ca nhãn chờ phân xử. Snapshot vòng 1 giữ nguyên để đối chiếu.

## Ba kết luận từ số liệu hiện có

1. NA đã tự sửa11 thuộc tính trước bàn giao T; cờ L1 giảm16 xuống5, tương đương68.75% số cờ ban đầu. K1 DC sau đó ghi2 lỗi nguồnPL, không cộng vào lỗi doNA tạo; tỷ lệ sau vòng 2 chưa chốt vì chờ K2 BD và audit tương ứng.
2. K1 L3 xuất68 hộp, trong đó67 hộp trong 50 m;0 dòng lỗi chắc chắn mới không đồng nghĩa0 lỗi còn tồn tại. Hai cờ E8 và ca LOW_VISIBILITY vẫn có giải trình riêng, chờ K2 độc lập.
3. K2 L4 còn4 E5 chưa sửa trên3 frame: một ca được audit ghi nang và3 ca chinh. Không thể kết luận Release. Toàn nhóm hiện có8/12 snapshot vòng 2; chưa đủ khóa4 bản K2 cho QC5.

## Việc cần cập nhật khi nhận đủ dữ liệu

DC gom audit vòng 2 đúng lịch/ID đầu vào; BD chạy `audit_report.py` và `script_eval.py` trên T/K1 trước sửa. Sau đó NA cập nhật cột kết quả/tỷ lệ đạt mục tiêu và chuyển số chốt cho MH. QC5, Gold và PDF trình bày do MH chủ trì, dùng cùng bộ K2 đã khóa. Chưa có số Gold để tính F1 hoặc kết luận độ đúng hình học.
