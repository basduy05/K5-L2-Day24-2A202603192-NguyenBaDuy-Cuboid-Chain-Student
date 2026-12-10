# Sequence 04 — phân công và upload CVAT local

Nhật Anh yêu cầu dùng riêng `sequence_04`. Chọn 24 frame trải từ chỉ số 0 đến 59, theo `round(i * 59 / 23)` với `i = 0..23`. Đây là danh sách chuẩn bị của nhóm; số cuboid/lớp và hạn ngạch QC5 cần kiểm sau khi có nhãn.

## Phần việc

| Phần | Tác giả | 6 frame | Vòng 1 K1 → K2 | Vòng 2 K1 → K2 |
| --- | --- | --- | --- | --- |
| L1 | NA — Hoàng Nhật Anh | `s04f00 s04f03 s04f05 s04f08 s04f10 s04f13` | BD → DC | DC → BD |
| L2 | BD — Nguyễn Bá Duy | `s04f15 s04f18 s04f21 s04f23 s04f26 s04f28` | DC → MH | MH → DC |
| L3 | DC — Nguyễn Đức Cường | `s04f31 s04f33 s04f36 s04f38 s04f41 s04f44` | MH → NA | NA → MH |
| L4 | MH — Phạm Mạnh Hùng | `s04f46 s04f49 s04f51 s04f54 s04f56 s04f59` | NA → BD | BD → NA |

Lịch nằm trong `ket-qua/schedule.csv`, `ket-qua/schedule_r2.csv`. Danh sách từng phần nằm trong `ket-qua/frame_lists/frames_L<n>.txt`.

Mỗi tác giả tạo **một task trên máy của mình**, 6 frame và một job. Hai người kiểm dùng chính task đó trên máy tác giả. Đầu mối nhóm giữ nguyên theo `TEAM.md`: NA guideline/mã lỗi; BD script; DC audit/snapshot; MH QC5. NA cùng MH tổng hợp báo cáo cải thiện; mọi thành viên cung cấp số thực tế phần mình.

## Chuẩn bị trên máy tác giả

Clone repo nhóm, giải nén Data-VF vào `data/Data-VF/`, hoặc dùng `--data-vf` trỏ đến thư mục chứa `sequence_04`. Bật CVAT local, xem phiên bản tại `http://localhost:8080/api/server/about`. Cài yêu cầu và SDK cùng nhánh với server theo `README.md`; máy chuẩn bị hiện có SDK 2.83.0, chưa xác nhận phiên bản server local.

Script `scripts/upload_cvat.py` chạy độc lập với repo Day 14. Nó chuyển BIN thành PCD binary, giữ nguyên XYZ và tạo màu xám từ intensity. Gói ZIP có cấu trúc `pointcloud/<frame>.pcd` và `related_images/<frame>_pcd/camXX.jpg`, với đủ 7 ảnh cùng timestamp cho mỗi frame. Gói dữ liệu và biên nhận chỉ lưu trong `local/cvat/` đã được Git bỏ qua.

## Nhật Anh: kiểm rồi upload L1

Chạy tại thư mục gốc repo:

```powershell
python scripts/upload_cvat.py --part L1 --dry-run
python scripts/upload_cvat.py --part L1 --user TEN_DANG_NHAP_CVAT
```

Script hỏi mật khẩu **CVAT local** khi upload. Đây là mật khẩu tài khoản CVAT, khác mật khẩu ZIP. Script không lưu mật khẩu. Có thể đọc từ biến môi trường `CVAT_PASSWORD` nếu terminal đã thiết lập sẵn.

Nếu dữ liệu ở ngoài repo:

```powershell
python scripts/upload_cvat.py --part L1 --data-vf "DUONG_DAN_DATA_VF" --user TEN_DANG_NHAP_CVAT
```

Nếu Coach đã cấp mã nhóm, thêm cùng một `--prefix DAY24-MA_NHOM` từ lần tạo đầu tiên. Tiền tố mặc định `DAY24-SEQ04` chỉ là tên kỹ thuật. Chạy lại với cùng tên sẽ kiểm frame/nhãn/camera/job và dùng task đã có, giữ nguyên annotation. Nếu task trùng tên nhưng khác dữ liệu hoặc upload còn dở, script dừng để kiểm trên CVAT, không xóa task cũ.

Ba thành viên còn lại chạy trên **máy của mình**, thay tài khoản và đường dẫn dữ liệu nếu cần:

```powershell
# Bá Duy
python scripts/upload_cvat.py --part L2 --user TEN_DANG_NHAP_CVAT
# Đức Cường
python scripts/upload_cvat.py --part L3 --user TEN_DANG_NHAP_CVAT
# Mạnh Hùng
python scripts/upload_cvat.py --part L4 --user TEN_DANG_NHAP_CVAT
```

## Sau upload

1. Mở link job script in ra. Kiểm đủ 6 frame, thấy point cloud và 7 ảnh camera trong related images; tạo cuboid bằng chế độ **Shape**.
2. Task mới chưa có pre-label. Dùng `ket-qua/frame_lists/frames_L1.txt` làm `--frames` cho PointPillars ở repo Day 14. Không chạy detector trên 60 frame rồi coi là phần L1.
3. Với L1, chuyển JSON và nạp vào **task còn trống**, theo hướng dẫn `ngay-24/lab-24.md`:

   ```powershell
   python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
   python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP_CVAT --task TASK_ID
   python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP_CVAT --task TASK_ID --out ket-qua/snapshots/r0_L1.csv
   ```

4. NA sửa L1 rồi xuất `r1_L1_T.csv`. Sau đó BD kiểm L1, xuất `r1_L1_K1.csv`; DC kiểm tiếp, xuất `r1_L1_K2.csv`. Giữ r0 và từng snapshot.
5. Vòng 1, NA kiểm K1 của L4 và K2 của L3. Vòng 2, NA kiểm K1 của L3 và K2 của L4. Ghi audit trên snapshot đầu vào đúng lượt, theo `PLAN.md` và guideline đã chốt.
6. Không đưa ZIP/PCD/BIN/ảnh camera hoặc ảnh minh họa từ dữ liệu vào Git. Chỉ commit hồ sơ văn bản và bảng theo `SUBMISSION.md`.
