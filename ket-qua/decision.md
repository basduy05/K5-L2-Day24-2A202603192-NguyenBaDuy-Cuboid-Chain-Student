# Quyết định nghiệm thu lô QC 5 — Day 24 (`sequence_04`)

- **Người chủ trì QC 5:** `MH` — Phạm Mạnh Hùng (`2A202603240`)
- **Ngày nghiệm thu:** 11/12/2026
- **Quyết định lô (khớp `docs/qc5.html`):** **`Rework`**
- **Seed lấy mẫu:** `20261211` (bốc phân tầng theo phần việc, lớp và 2 dải khoảng cách `≤30 m` / `30–50 m`)

---

## 1. Bộ bản nhãn v1 đã khóa (trước khi lấy mẫu QC 5)

Tổng toàn lô: **357 hộp** (trong đó **354 hộp** trong bán kính ngang $d \le 50\text{ m}$), dùng cùng bộ CSV này khi Coach so Gold:

| Phần việc | Tệp snapshot v1 đã khóa | Tổng hộp | Hộp trong $50\text{ m}$ | SHA-256 |
| :---: | --- | ---: | ---: | --- |
| `L1` | `snapshots/r2_L1_K2.csv` | 102 | 102 | `370ec136fb00c87792749b170df485fbf0b846a66c91d082a9f98a6812826895` |
| `L2` | `snapshots/r2_L2_K2.csv` | 127 | 127 | `1a8674bedd427690b950d0e68777391311280cc8e8be44215359505a5fc1ff55` |
| `L3` | `snapshots/r2_L3_K2.csv` | 68 | 67 | `f0c795bce3b0b0975a2ad02efd2477215736c131ec7a5741b7349988c94b5283` |
| `L4` | `snapshots/r2_L4_K2.csv` | 60 | 58 | `bd086cce8abd168c4a288864588b294aef514e67c9227d9b6a282a3982919743` |
| **Tổng** | **4 tệp `r2_L*_K2.csv`** | **357** | **354** | — |

---

## 2. Kết quả kiểm mẫu cuboid ([qc5.csv](qc5.csv))

- **Tổng mẫu đã kiểm:** **64 cuboid duy nhất** trong $d \le 50\text{ m}$ (đạt hạn ngạch $\ge 60$ toàn nhóm và `16` hộp/phần việc $\ge 10$).
- **Phân bố lớp trong mẫu:** `Car: 40`, `Cyclist: 17`, `Pedestrian: 4`, `Truck: 2`, `Bus: 1` (đủ cả 5 lớp có trong lô).
- **Phân bố khoảng cách:** `42` hộp trong $d \le 30\text{ m}$ và `22` hộp trong $30 < d \le 50\text{ m}$.
- **Frame bẫy do Coach chỉ định:** Coach không chỉ định frame bẫy riêng trong phiên này; nhóm ghi rõ tình trạng này thay vì tự gán frame bất kỳ làm frame bẫy của Coach. Hạn ngạch≥6 hộp thuộc frame khó do Coach chỉ định chưa được xác nhận; chưa có bằng chứng được miễn hạn ngạch.
- **Kết quả mẫu cuboid:** `64/64` đạt (`0` lỗi nặng, `0` lỗi chính, `0` lỗi nhẹ trong 64 hộp mẫu; mẫu không bao gồm ba ca gate còn chờ 4130/4876/4241. Toàn lô còn10 cờ:5 giữ có giải trình,2 chưa xác minh thành lỗi và 3 chờ phân xử; không suy rộng64/64 thành toàn lô đạt).

---

## 3. Kết quả quét frame tìm vật thiếu ([qc5-frames.csv](qc5-frames.csv))

Đã quét **9 frame** phủ đủ 4 phần việc (`L1`: `s04f00`, `s04f13`; `L2`: `s04f15`, `s04f28`; `L3`: `s04f36`, `s04f41`; `L4`: `s04f54`, `s04f56`, `s04f59`):
- **`L1`, `L2`, `L3`:** Không phát hiện lỗi `E5` mới trong $50\text{ m}$.
- **`L4`:** Xác nhận **4 vật thiếu `E5` (Pedestrian)** kế thừa từ `qc_notes_NA.md`:
  - **`QF-07` (`s04f54`, `E5`, mức `nang`, $d \le 30\text{ m}$):** Người áo phản quang/mũ vàng trước hàng rào công trường (`cam08/cam09` thấy rõ người thật, chưa có hộp riêng do chưa chốt được tâm 3D).
  - **`QF-08` (`s04f56`, `E5`, mức `chinh`, $30\text{–}50\text{ m}$):** Người áo/mũ vàng phía sau (`cam08/cam09`), điểm ROI lẫn hàng rào.
  - **`QF-09`, `QF-10` (`s04f59`, `E5`, mức `chinh`, $30\text{–}50\text{ m}$):** Hai công nhân gần xe đẩy (`cam03/cam01`), chưa tách được tâm 3D độc lập với xe đẩy/nền.

---

## 4. Căn cứ quyết định **`Rework`**

1. Theo luật quyết định của [Phiếu QC 5](../docs/qc5.html) và [RULES.md](../RULES.md): **chỉ cần $\ge 1$ lỗi `E5` mức `nang` đã xác minh** trong lượt quét frame là bắt buộc kết luận **`Rework`**, dù mẫu 64 cuboid đạt 100%.
2. Ca `QF-07` (`s04f54`, `Pedestrian` trong $d \le 30\text{ m}$) đã được xác minh có người thật trên `cam08/cam09` nhưng chưa có cuboid trong `r2_L4_K2.csv` (cộng thêm 3 ca `E5` mức `chinh` ở `s04f56`/`s04f59` và 3 ca chờ phân xử nền/che khuất `4130`, `4876`, `4241`).
3. **Hành động Rework đề xuất:** Xin Coach phân xử quy tắc định vị 3D cho 4 ca Pedestrian ở `L4` (`s04f54`, `s04f56`, `s04f59`) và 3 ca chờ (`4130`, `4876`, `4241`), bổ sung hộp `Pedestrian` trên `L4` rồi quét lại QC 5 trước khi chuyển sang `Release`.

**Ca quan sát riêng:** L3/s04f31, ID local4694 (nguồn4440) còn LOW_VISIBILITY theo pending_r2_L3_K1_NA.csv; chưa đủ căn cứ kết luận đầu/đuôi hoặc hộp ma. Đây là ca riêng ngoài3 cờ gate chờ, không tự đóng khi không có cờ script.
