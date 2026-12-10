"""Six geometry-based review rules. Flags require camera/point-cloud adjudication.

No rule changes annotations. E5, semantic class and 180-degree heading errors
still require the camera scan; these checks are not an accuracy measurement.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes
        self._footprints = {}
        self._inside = {}

    def footprint(self, box):
        if box['id'] in self._footprints:
            return self._footprints[box['id']]
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        result = abs(c * dx + s * dy), abs(-s * dx + c * dy)
        self._footprints[box['id']] = result
        return result

    def points_in_box(self, box):
        if box['id'] in self._inside:
            return self._inside[box['id']]
        u, v = self.footprint(box)
        z = self.points[:, 2]
        result = self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                             & (abs(z - box["z"]) <= box["h"] / 2)]
        self._inside[box['id']] = result
        return result

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def _corners(box):
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    return [(box['x']+c*x-s*y, box['y']+s*x+c*y)
            for x, y in [(-box['l']/2,-box['w']/2), (box['l']/2,-box['w']/2),
                         (box['l']/2,box['w']/2), (-box['l']/2,box['w']/2)]]


def _cross(a, b):
    return a[0]*b[1]-a[1]*b[0]


def _polygon_area(poly):
    return abs(sum(_cross(a,b) for a,b in zip(poly,poly[1:]+poly[:1])))/2 if poly else 0.


def bev_iou(a, b):
    """Oriented rectangle IoU, without a dependency on an optional geometry package."""
    subject = _corners(a)
    clip = _corners(b)
    for start, end in zip(clip, clip[1:]+clip[:1]):
        edge = (end[0]-start[0], end[1]-start[1])
        def side(p):
            return _cross(edge, (p[0]-start[0],p[1]-start[1]))
        output = []
        if not subject:
            break
        prev = subject[-1]
        prev_side = side(prev)
        for cur in subject:
            cur_side = side(cur)
            if (cur_side >= -1e-9) != (prev_side >= -1e-9):
                t = prev_side/(prev_side-cur_side)
                output.append((prev[0]+t*(cur[0]-prev[0]),prev[1]+t*(cur[1]-prev[1])))
            if cur_side >= -1e-9:
                output.append(cur)
            prev, prev_side = cur, cur_side
        subject = output
    intersection = _polygon_area(subject)
    union = a['l']*a['w']+b['l']*b['w']-intersection
    return intersection/union if union > 1e-12 else 0.


def rule_duplicate(box, ctx):
    """E6 candidate: two boxes of the same class overlap in both BEV and height."""
    for other in ctx.neighbors(box, (math.hypot(box['l'],box['w'])+18.8)/2):
        if other['cls'] != box['cls']:
            continue
        overlap = max(0., min(box['z']+box['h']/2,other['z']+other['h']/2)
                      -max(box['z']-box['h']/2,other['z']-other['h']/2))
        if overlap/min(box['h'],other['h']) >= .5 and bev_iou(box,other) > .7:
            return ['E6']
    return []


def rule_yaw(box, ctx):
    """E1 candidate from elongated, sufficiently observed LiDAR support.

    PCA has no front/back sign, so this cannot detect a 180-degree reversal.
    A single rear face has too little support along length and is excluded.
    """
    if box['cls'] not in {'Car','Truck','Bus'} or box['l']/box['w'] < 1.5:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 40:
        return []
    xy = pts[:,:2]-np.array([box['x'],box['y']])
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    local = xy @ np.array([[c,-s],[s,c]])
    span = np.quantile(local,.95,axis=0)-np.quantile(local,.05,axis=0)
    if span[0] < .65*box['l'] or span[1] < .35*box['w']:
        return []
    values, vectors = np.linalg.eigh(np.cov(xy.T))
    if values[0] <= 1e-9 or values[1]/values[0] < 3.:
        return []
    axis = math.atan2(vectors[1,1],vectors[0,1])
    delta = abs((box['yaw']-axis+math.pi/2)%math.pi-math.pi/2)
    return ['E1'] if delta > math.pi/6 else []


def _ray_hits_box(target, box):
    """Segment from the LiDAR origin to a target, excluding its final 2%."""
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    origin = [-c*box['x']-s*box['y'], s*box['x']-c*box['y'], -box['z']]
    direction = [c*target[0]+s*target[1], -s*target[0]+c*target[1], target[2]]
    lo, hi = 0., .98
    for start, velocity, half in zip(origin,direction,[box['l']/2,box['w']/2,box['h']/2]):
        if abs(velocity) < 1e-12:
            if abs(start) > half:
                return False
        else:
            bounds = sorted([(-half-start)/velocity,(half-start)/velocity])
            lo, hi = max(lo,bounds[0]), min(hi,bounds[1])
            if lo > hi:
                return False
    return hi > 0 and lo <= hi


def rule_occlusion(box, ctx):
    """E8 candidate when other annotated solids block >=3/9 target rays.

    This only models visibility from LiDAR, not the seven offset cameras or
    unannotated fences/trees. occluded=True is never cleared automatically.
    """
    if box['occluded']:
        return []
    distance = math.hypot(box['x'],box['y'])
    blockers = [b for b in ctx.boxes if b['id'] != box['id']
                and math.hypot(b['x'],b['y'])+1. < distance and bev_iou(box,b) < .1]
    if not blockers:
        return []
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    hidden = 0
    for across in [-.35,0.,.35]:
        for level in [-.25,0.,.35]:
            target = (box['x']-s*box['w']*across, box['y']+c*box['w']*across,
                      box['z']+box['h']*level)
            hidden += any(_ray_hits_box(target,b) for b in blockers)
    return ['E8'] if hidden >= 3 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
