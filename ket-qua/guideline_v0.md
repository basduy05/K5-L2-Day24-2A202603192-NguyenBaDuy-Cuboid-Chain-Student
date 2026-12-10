# Guideline v0 · Day 24 · Sequence 04

**Soạn:** NA — Hoàng Nhật Anh, 2A202603183 · **Ngày:** 10/12/2026. **Trạng thái:** đề xuất v0, chưa ghi nhận nhóm chốt T1. `SEQ04` là mã phiên kỹ thuật; mã nhóm Coach chưa được cấp.

**Phạm vi:** L1–L4 theo `schedule.csv`; bán kính ngang `d = √(x²+y²) ≤ 50 m`. Dùng cuboid **Shape**, tọa độ/kích thước theo mét, yaw theo radian; x sang trái, y ra sau, z hướng lên. Giữ đúng 5 lớp: **Car, Truck, Bus, Pedestrian, Cyclist**.

| Rule ID | Quy tắc và tiêu chí kiểm |
| --- | --- |
| **R-SEQ04-01 · Lớp** | Car: xe con/SUV/van chở người; Truck: bán tải, van chở hàng, xe tải/chuyên dụng; Bus: xe buýt/xe khách/minibus. Người dắt xe → Pedestrian; đang lái/ngồi trên xe hai bánh → Cyclist, hộp gồm người + xe. Xe hai bánh không người: không vẽ. Chưa rõ công dụng/tư thế: chờ phân xử. |
| **R-SEQ04-02 · Hướng** | So đầu/đuôi bằng camera, căn trục +X của hộp theo đầu xe hoặc hướng đi; người đứng yên theo hướng mặt. Độ lệch góc nhỏ nhất trên vòng 360° phải ≤ 30°; không lấy hướng đường làm đáp án cho mọi vật. |
| **R-SEQ04-03 · Đáy** | Kiểm Side/Front: `Δz = abs(z − h/2 − z_đường) ≤ 0,30 m`, ưu tiên căn ≤ 0,20 m. Lấy nền quanh vật, không dùng một z cố định cho cả cảnh; thiếu điểm nền thì đối chiếu camera và ghi nghi vấn. |
| **R-SEQ04-04 · Kích thước** | Kiểm đủ 6 mặt trên Top/Side/Front và camera; bao phần chìa ra/phần bị che suy luận được, tránh ôm vật bên cạnh. Sai lệch mỗi chiều ≤ 15% so với kích thước vật có căn cứ; đối chiếu Bảng 4.3 Day 13, không ép mọi xe về một kích thước. |
| **R-SEQ04-05 · Che khuất** | `occluded=1` khi có bằng chứng vật khác che một phần; hộp vẫn bao phần suy luận được. `occluded=0` khi không bị che. Thưa điểm do xa/phản xạ yếu không tự động đồng nghĩa bị che. |
| **R-SEQ04-06 · Thưa điểm** | Mốc tham chiếu: còn thấy khoảng 15–20% thể tích; ít hơn chỉ vẽ khi camera/hình dạng đủ cơ sở suy luận. Dưới 5 điểm trong hộp là cờ xem lại, không tự xóa. Không đủ căn cứ: ghi frame, vị trí và `LOW_VISIBILITY` để phân xử. |
| **R-SEQ04-07 · Tâm/hộp ma** | Tâm khớp thân vật trên Top và hai view còn lại; lệch > 0,30 m là dấu hiệu cần kiểm E7. Mỗi vật một hộp; rơ-moóc tách đầu kéo thành hộp Truck riêng. Chỉ xóa hộp ma/trùng sau khi xác minh bằng điểm và camera. |
| **R-SEQ04-08 · Độ phủ** | Quét đủ 6 frame/phần việc trong 50 m, đối chiếu 7 camera và vùng sau vật che để tìm vật thiếu. Vật đủ điều kiện nhưng chưa có hộp: E5; chưa chắc có vật/đủ điều kiện: ghi ca chờ, không kết luận thiếu vật đã xác minh. |

**Mã lỗi dùng chung** — mỗi lỗi ghi một dòng audit; mức ghi không dấu:

| Mã | Điều kiện | Mức |
| --- | --- | --- |
| E1 | Sai hướng: `30° < lệch ≤ 90°`; ngược đầu `> 90°` | `chinh`; ngược đầu `nang` |
| E2 | Đáy cao/chìm so với đường `> 0,30 m` | `chinh` |
| E3 | Một chiều sai `> 15%` hoặc ngoài khoảng Bảng 4.3 | `chinh` |
| E4 | Sai lớp; riêng Pedestrian ↔ Cyclist | `chinh`; cặp này `nang` |
| E5 | Thiếu vật đủ điều kiện: `d ≤ 30 m`; `30 < d ≤ 50 m` | `nang`; ngoài 30 m `chinh` |
| E6 | Hộp không có vật thật, hoặc hộp trùng đã xác minh | `chinh` |
| E7 | Tâm lệch rõ; khi so Gold: cặp ghép có `0,50 ≤ BEV-IoU < 0,70` | `chinh` |
| E8 | Bật/tắt `occluded` sai theo R-SEQ04-05 | `nhe` |

**Audit/bàn giao:** dùng đủ cột mẫu; `nguon_loi=PL/T/K1`, `da_sua=co/khong`; ghi Rule ID và bằng chứng trong `ghi_chu`. Lượt 2 dùng ID của snapshot `_T`, lượt 3 dùng `_K1`; E5 chưa có hộp để trống ID, ghi vị trí. Save và xuất snapshot ngay sau mỗi lượt. Ca mơ hồ chuyển phân xử; mọi đổi quy tắc đi qua `cr_form.csv`, chỉ áp dụng đề xuất đã duyệt ở v1.

**Chốt T1:** đề xuất thử `s04f00`, `s04f13` trước khi nhóm thống nhất; chưa ghi nhận đã thử. **Căn cứ:** lab Day 24 mục 4, 8.1–8.2; guideline/Bảng 4.3 Day 13. Mốc đáy 0,20 m là mục tiêu căn và tiêu chí trung bình khi chấm Gold; ngưỡng E2 vẫn là > 0,30 m.
