# Báo cáo đối chiếu Gold — Day 24 (`sequence_04`)

- **Người tổng hợp:** `MH` — Phạm Mạnh Hùng (`2A202603240`)
- **Ngày ghi nhận:** 11/12/2026
- **Trạng thái đối chiếu Gold:** **Chưa có bảng số Gold do Coach công bố/chiếu trong phiên này.**

> [!IMPORTANT]
> Theo [SUBMISSION.md](../SUBMISSION.md) và [RULES.md](../RULES.md), tệp Gold của Coach không bao giờ nằm trong fork Public và nhóm **tuyệt đối không tự bịa số F1 hay sai số hình học** khi Coach chưa chiếu bảng kết quả. Khi Coach công bố số đối chiếu trên cùng bộ v1 đã khóa (`r2_L1_K2.csv` → `r2_L4_K2.csv`), nhóm sẽ điền đúng các con số Coach chiếu vào bảng dưới đây.

## 1. Bộ snapshot v1 đã khóa gửi Coach so Gold

| Phần việc | Tệp khóa v1 | Tổng hộp | Hộp trong $50\text{ m}$ | SHA-256 |
| :---: | --- | ---: | ---: | --- |
| `L1` | `snapshots/r2_L1_K2.csv` | 102 | 102 | `370ec136fb00c87792749b170df485fbf0b846a66c91d082a9f98a6812826895` |
| `L2` | `snapshots/r2_L2_K2.csv` | 127 | 127 | `1a8674bedd427690b950d0e68777391311280cc8e8be44215359505a5fc1ff55` |
| `L3` | `snapshots/r2_L3_K2.csv` | 68 | 67 | `f0c795bce3b0b0975a2ad02efd2477215736c131ec7a5741b7349988c94b5283` |
| `L4` | `snapshots/r2_L4_K2.csv` | 60 | 58 | `bd086cce8abd168c4a288864588b294aef514e67c9227d9b6a282a3982919743` |
| **Tổng** | **4 phần việc** | **357** | **354** | — |

## 2. Bảng ghi nhận số liệu khi Coach chiếu Gold

| Chỉ số chấm Gold (`RUBRIC.md`) | Giá trị Coach chiếu | Ghi chú / Nhận xét có số |
| --- | :---: | --- |
| F1 trung bình có trọng số theo lớp (15 điểm) | *Chờ Coach chiếu* | Ghép cặp đúng lớp có `BEV-IoU >= 0.50`. |
| Số ca ngược đầu `> 90°` (4 điểm) | *Chờ Coach chiếu* | Vòng 1–2 nhóm ghi nhận sửa **10 ca ngược đầu E1** (`L1` R1: 1 tại 4129, `L2` R1: 4, `L3` R1: 2, `L4` T R2: 1, `L2` R2: 2). |
| Sai số đáy trung bình (mục tiêu `<= 0.20 m`) | *Chờ Coach chiếu* | Bốn cờ nền cuối là 4098/4102/4130/4241: hai ca đầu giữ có giải trình theo CR-01;4130/4241 còn chờ phân xử. Cờ nội bộ không thay số sai số đáy so Gold. |
| Sai số kích thước trung bình (mục tiêu `<= 15%`) | *Chờ Coach chiếu* | `0` cờ `R_SIZE` (`E3`) trên toàn bộ 354 hộp trong $50\text{ m}$ ở bản v1. |
| Số cặp hình học `E7` (`0.50 <= BEV-IoU < 0.70`) | *Chờ Coach chiếu* | Ghi nhận riêng khi Coach chiếu bảng chi tiết. |

## 3. Tự đánh giá rủi ro trước khi mở Gold (có số liệu nội bộ)
- **Điểm mạnh đã xử lý:** Giảm số cờ `checks.py` từ **211 cờ** (Vòng 1) xuống **21 cờ** trên đầu vào Vòng 2 (`-90.05%` số cờ), ghi nhận sửa tổng cộng **10 ca ngược đầu `E1`** trên toàn bộ `sequence_04`, đạt `0` cờ kích thước `E3`.
- **Rủi ro chính ảnh hưởng Recall/F1 lớp `Pedestrian`:** Còn **4 ca `E5` Pedestrian** ở `L4` (`s04f54`, `s04f56`, `s04f59`) chưa chốt được tâm 3D nên đã chủ động kết luận **`Rework`** ở bước QC 5 ([decision.md](decision.md)).

Ca4129 L1 bị thiếu trong tổng9 trước đây; đã bổ sung từ audit_log_r1.csv (E1 nang, da_sua=co). Tổng10 gồm7 dòng E1 đã sửa trong audit vòng1,2 dòng trong audit vòng2 và 1 thay đổi yaw4228 ở T L4 vòng2; không phải số lỗi còn lại hoặc điểm Gold.
