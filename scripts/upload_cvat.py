"""Package a Day 24 part as PCD + seven cameras and upload it to CVAT.

Dry run: python scripts/upload_cvat.py --part L1 --dry-run
Upload:  python scripts/upload_cvat.py --part L1 --user YOUR_CVAT_USERNAME
Passwords are prompted or read from CVAT_PASSWORD; never saved in a file.
"""

from __future__ import annotations

import argparse
import csv
import getpass
import hashlib
from importlib import metadata
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from urllib.request import urlopen
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CAMERAS = ("cam01", "cam03", "cam05", "cam06", "cam07", "cam08", "cam09")
LABELS = {"Car": "#ff1744", "Truck": "#ff9100", "Bus": "#ffea00",
          "Pedestrian": "#2979ff", "Cyclist": "#00e676"}


def read_part(schedule: Path, part: str) -> dict:
    with schedule.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not {"lat", "frames", "T", "K1", "K2"} <= set(reader.fieldnames or ()):
            raise ValueError("Lịch thiếu cột lat, frames, T, K1 hoặc K2.")
        rows = list(reader)
    seen = set()
    for row in rows:
        frames = row["frames"].split()
        if (len(frames) != 6 or len(set(frames)) != 6 or seen.intersection(frames)
                or any(re.fullmatch(r"s\d{2}f\d{2}", f) is None for f in frames)):
            raise ValueError("Mỗi phần việc cần 6 frame hợp lệ, không trùng trong lịch.")
        seen.update(frames)
        if len({row[k].strip() for k in ("T", "K1", "K2")} - {""}) != 3:
            raise ValueError("T, K1 và K2 phải là ba người khác nhau.")
    selected = [r for r in rows if r["lat"] == part]
    if len(selected) != 1:
        raise ValueError(f"Cần đúng một dòng {part} trong {schedule}.")
    return dict(selected[0], frames=sorted(selected[0]["frames"].split()))


def frame_sources(data: Path, names: list[str]) -> list[dict]:
    rows = []
    for name in names:
        folder = data / f"sequence_{name[1:3]}"
        files = sorted((folder / "lidar").glob("*.bin"))
        index = int(name[-2:])
        if index >= len(files):
            raise ValueError(f"Không tìm thấy LiDAR {name} dưới {folder}.")
        lidar = files[index]
        if not lidar.stat().st_size or lidar.stat().st_size % 16:
            raise ValueError(f"BIN phải có 4 float32/điểm: {lidar}")
        cameras = {cam: folder / "cameras" / cam / (lidar.stem + ".jpg") for cam in CAMERAS}
        missing = [str(p) for p in cameras.values() if not p.is_file() or not p.stat().st_size]
        if missing:
            raise ValueError(f"Thiếu ảnh camera cùng timestamp cho {name}: {missing}")
        rows.append({"frame": name, "lidar": lidar, "cameras": cameras})
    return rows


def bin_to_pcd(path: Path) -> bytes:
    points = np.fromfile(path, dtype="<f4").reshape(-1, 4)
    if not len(points) or not np.isfinite(points).all():
        raise ValueError(f"Point cloud rỗng hoặc có NaN/Inf: {path}")
    gray = (40 + 215 * np.minimum(1, np.log1p(np.maximum(points[:, 3], 0))
                                 / np.log1p(50))).astype("<u4")
    body = np.empty(len(points), dtype=[("x", "<f4"), ("y", "<f4"),
                                       ("z", "<f4"), ("rgb", "<u4")])
    for i, axis in enumerate(("x", "y", "z")):
        body[axis] = points[:, i]
    body["rgb"] = (gray << 16) | (gray << 8) | gray
    header = ("# .PCD v0.7\nVERSION 0.7\nFIELDS x y z rgb\nSIZE 4 4 4 4\n"
              "TYPE F F F U\nCOUNT 1 1 1 1\n"
              f"WIDTH {len(points)}\nHEIGHT 1\nVIEWPOINT 0 0 0 1 0 0 0\n"
              f"POINTS {len(points)}\nDATA binary\n")
    return header.encode("ascii") + body.tobytes()


def build_bundle(rows: list[dict], bundle: Path) -> None:
    bundle.parent.mkdir(parents=True, exist_ok=True)
    temporary = bundle.with_suffix(".zip.tmp")
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_STORED) as z:
            for row in rows:
                name = row["frame"]
                z.writestr(f"pointcloud/{name}.pcd", bin_to_pcd(row["lidar"]))
                for cam, path in row["cameras"].items():
                    z.write(path, f"related_images/{name}_pcd/{cam}.jpg")
        with zipfile.ZipFile(temporary) as z:
            if len(z.namelist()) != len(rows) * (1 + len(CAMERAS)) or z.testzip():
                raise ValueError("Gói CVAT thiếu file hoặc kiểm tra CRC không đạt.")
        temporary.replace(bundle)
    finally:
        temporary.unlink(missing_ok=True)


def validate_task(task, names: list[str]) -> list:
    actual = [Path(f.name).stem.removesuffix("_pcd") for f in task.get_meta().frames]
    if task.dimension != "3d" or actual != sorted(names):
        raise ValueError(f"Task #{task.id} không khớp 3D/6 frame. Kiểm trên CVAT; không tự tạo lại.")
    labels = task.get_labels()
    if {label.name for label in labels} != set(LABELS) or any(
        getattr(label.type, "value", label.type) != "cuboid" for label in labels
    ):
        raise ValueError(f"Task #{task.id} không có đúng 5 nhãn cuboid của bài.")
    if any(getattr(f, "related_files", 0) != len(CAMERAS) for f in task.get_meta().frames):
        raise ValueError(f"Task #{task.id} thiếu ảnh liên quan; cần 7 camera/frame.")
    jobs = task.get_jobs()
    if len(jobs) != 1:
        raise ValueError(f"Task #{task.id} cần đúng 1 job cho 6 frame.")
    return jobs


def upload_task(client, name: str, names: list[str], bundle: Path):
    matches = [t for t in client.tasks.list() if t.name == name]
    if len(matches) > 1:
        raise ValueError(f"Có nhiều task tên {name}; kiểm ID trên CVAT trước khi tiếp tục.")
    if matches:
        task = matches[0]
        jobs = validate_task(task, names)
        print(f"Dùng task đã có #{task.id}; giữ nguyên mọi annotation.")
        return task, jobs
    from cvat_sdk.core.proxies.tasks import ResourceType

    spec = {"name": name, "segment_size": len(names), "overlap": 0,
            "labels": [{"name": label, "type": "cuboid", "color": color}
                       for label, color in LABELS.items()]}
    # Create first so an interrupted upload still reports the task ID for manual recovery.
    task = client.tasks.create(spec=spec)
    print(f"Đã tạo task #{task.id}; đang tải dữ liệu...", flush=True)
    try:
        task.upload_data(resources=[str(bundle)], resource_type=ResourceType.LOCAL,
                         params={"image_quality": 90, "sorting_method": "lexicographical"},
                         wait_for_completion=True)
        task.fetch()
        jobs = validate_task(task, names)
    except Exception:
        print(f"Chưa xác minh xong task #{task.id}. Kiểm task này trước khi chạy lại; "
              "script giữ nguyên task và annotation.", file=sys.stderr)
        raise
    return task, jobs


def check_versions(host: str) -> None:
    url = urlsplit(host)
    if (url.scheme not in {"http", "https"} or not url.hostname or url.username
            or url.password or url.query or url.fragment or url.path not in {"", "/"}):
        raise ValueError("--host phải là địa chỉ gốc CVAT, không chứa mật khẩu hoặc đường dẫn.")
    with urlopen(host.rstrip("/") + "/api/server/about", timeout=5) as response:
        server = json.load(response)["version"]
    sdk = metadata.version("cvat-sdk")
    branches = []
    for version in (server, sdk):
        match = re.match(r"^v?(\d+)\.(\d+)", version)
        if not match:
            raise ValueError(f"Không đọc được phiên bản {version!r}.")
        branches.append(tuple(map(int, match.groups())))
    if not (2, 83) <= branches[0] < (3, 0) or branches[0] != branches[1]:
        raise ValueError(f"CVAT {server}, SDK {sdk}: cần CVAT 2.x từ 2.83 và SDK cùng nhánh.")
    print(f"CVAT {server}, SDK {sdk}.")


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--part", choices=("L1", "L2", "L3", "L4"), required=True)
    parser.add_argument("--data-vf", type=Path, default=ROOT / "data" / "Data-VF")
    parser.add_argument("--schedule", type=Path, default=ROOT / "ket-qua" / "schedule.csv")
    parser.add_argument("--prefix", default="DAY24-SEQ04", help="Tiền tố kỹ thuật; có thể thay bằng mã nhóm")
    parser.add_argument("--host", default="http://localhost:8080")
    parser.add_argument("--user", help="Tài khoản CVAT local của máy tác giả")
    parser.add_argument("--org", help="Chỉ dùng nếu task thuộc organization đã có")
    parser.add_argument("--dry-run", action="store_true", help="Kiểm dữ liệu, tạo ZIP, không kết nối CVAT")
    args = parser.parse_args(argv)
    try:
        if not args.dry_run and not args.user:
            raise ValueError("Cần --user khi upload; dùng --dry-run để chỉ chuẩn bị.")
        row = read_part(args.schedule, args.part)
        name = f"{args.prefix}-{args.part}-{row['T']}"
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise ValueError("Tiền tố và mã tác giả chỉ dùng chữ không dấu, số, _ hoặc -.")
        sources = frame_sources(args.data_vf, row["frames"])
        bundle = ROOT / "local" / "cvat" / f"{name}.zip"
        build_bundle(sources, bundle)
        print(f"{name}: {' '.join(row['frames'])}")
        print(f"Gói: {bundle} ({bundle.stat().st_size / 1e6:.1f} MB), 6 PCD + 42 ảnh camera.")
        with bundle.open("rb") as handle:
            bundle_sha = hashlib.file_digest(handle, "sha256").hexdigest()
        receipt = {"task_name": name, "part": args.part, "author": row["T"],
                   "frames": row["frames"], "bundle_sha256": bundle_sha,
                   "uploaded": False, "prelabels_uploaded_by_this_script": False}
        if args.dry_run:
            print("Dry-run đạt. Chưa tạo task, chưa nạp pre-label.")
        else:
            check_versions(args.host)
            from cvat_sdk import make_client
            password = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT local: ")
            with make_client(args.host, credentials=(args.user, password)) as client:
                if args.org:
                    client.organization_slug = args.org
                task, jobs = upload_task(client, name, row["frames"], bundle)
                link = f"{args.host.rstrip('/')}/tasks/{task.id}"
                receipt.update(uploaded=True, task_id=task.id, task_url=link,
                               job_ids=[job.id for job in jobs], organization=args.org)
                print(f"Task: {link}")
                for job in jobs:
                    print(f"Job: {link}/jobs/{job.id}")
                print("Đã xác minh 3D, frame, 5 nhãn, 7 camera/frame và 1 job. "
                      "Mở UI để kiểm camera, rồi nạp PointPillars nếu task còn trống.")
        receipt_path = bundle.with_suffix(".json") if not args.dry_run else bundle.with_suffix(".dry-run.json")
        receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return 0
    except (OSError, ValueError, RuntimeError, ImportError, EOFError, KeyError) as exc:
        parser.exit(1, f"Chưa hoàn tất: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
