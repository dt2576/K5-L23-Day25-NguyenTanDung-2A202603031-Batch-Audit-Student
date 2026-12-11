"""Local H1-H4 screening using the locked audit plan.

Candidates are not confirmed defects. PCA cannot resolve head/tail.
Use --samples local/p1/t4_candidates.json to freeze a T4 candidate list.
"""

import argparse
import hashlib
import random
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


# Fixed before real-data analysis; no lot-specific thresholds.
MIN_N, MIN_FRAMES, MIN_POINTS = 20, 3, 20
PCA_RATIO = 3.0


def median(values):
    return float(statistics.median(values)) if len(values) else None


def sufficient(rows):
    return len(rows) >= MIN_N and len({r['frame'] for r in rows}) >= MIN_FRAMES


def axis_error(a, b):
    """Undirected axis difference in [0, pi/2]; pi reversals are invisible."""
    return abs((a - b + math.pi / 2) % math.pi - math.pi / 2)


def measure(box, ctx):
    pts = ctx.points_in(box)[:, :3]
    ground = ctx.ground_z(box)
    delta = base(box) - ground if ground is not None else None
    offset = (pts[:, :2].mean(axis=0) - [box['x'], box['y']]).tolist() if len(pts) >= MIN_POINTS else None
    error, ratio = None, None
    if len(pts) >= MIN_POINTS:
        values, vectors = np.linalg.eigh(np.cov(pts[:, :2], rowvar=False))
        ratio = float(values[1] / max(values[0], 1e-12))
        # Reject near-point, isotropic and weakly elongated clusters.
        if values[1] >= 0.04 and ratio >= PCA_RATIO:
            direction = math.atan2(vectors[1, 1], vectors[0, 1])
            error = math.degrees(axis_error(direction, box['yaw']))
    car_angle = None
    if box['label'] == 'Cyclist':
        cars = [o for o in ctx.neighbors(box, 8) if o['label'] == 'Car']
        if cars:
            car = min(cars, key=lambda o: (math.hypot(o['x']-box['x'], o['y']-box['y']), o['box_id']))
            car_angle = math.degrees(abs((box['yaw'] - car['yaw'] + math.pi) % math.tau - math.pi))
    outside = any(not low <= box[k] <= high for k, (low, high) in zip('lwh', SIZES[box['label']]))
    scores = {}
    if delta is not None and abs(delta) > 0.30:
        scores['E2'] = abs(delta) / 0.30
    if outside:
        scores['E3'] = max(max(low / box[k], box[k] / high) for k, (low, high) in zip('lwh', SIZES[box['label']]))
    if offset is not None and math.hypot(*offset) > 0.30:
        scores['E7'] = math.hypot(*offset) / 0.30
    # E1/E6 here mean candidates, never visually confirmed defects.
    if car_angle is not None and car_angle > 135:
        scores['E1'] = car_angle / 135
    if len(pts) < 5:
        scores['E6'] = 5 / max(1, len(pts))
    if error is not None and error > 30:
        scores['AXIS_REVIEW'] = error / 30
    return dict(frame=box['frame'], box_id=box['box_id'], label=box['label'], base=base(box),
                l=box['l'], w=box['w'], h=box['h'], ground_delta=delta, points=len(pts),
                offset=offset, axis_error_deg=error, pca_ratio=ratio, car_angle_deg=car_angle,
                yaw=box['yaw'], outside=outside, scores=scores)


def summarize(rows):
    ground = [r for r in rows if r['ground_delta'] is not None]
    points = [r for r in rows if r['offset'] is not None]
    axes = [r for r in rows if r['axis_error_deg'] is not None]
    cars = [r for r in rows if r['car_angle_deg'] is not None]
    n = len(rows)
    mbase = median([r['base'] for r in rows])
    vector = [median([r['offset'][i] for r in points]) for i in (0, 1)] if points else None
    counts = Counter(code for r in rows for code in r['scores'] if code.startswith('E'))
    return dict(n=n, frames=len({r['frame'] for r in rows}), eligible=sufficient(rows),
                median_base=mbase, base_deviation=mbase - REF_BASE[rows[0]['label']],
                median_lwh=[median([r[k] for r in rows]) for k in 'lwh'],
                outside_fraction=sum(r['outside'] for r in rows)/n,
                ground_n=len(ground), ground_frames=len({r['frame'] for r in ground}),
                ground_excluded=n-len(ground), ground_coverage=len(ground)/n,
                ground_eligible=sufficient(ground),
                median_ground_delta=median([r['ground_delta'] for r in ground]),
                ground_positive_fraction=sum(r['ground_delta'] > .30 for r in ground)/len(ground) if ground else None,
                ground_negative_fraction=sum(r['ground_delta'] < -.30 for r in ground)/len(ground) if ground else None,
                points_n=len(points), points_frames=len({r['frame'] for r in points}),
                points_excluded=n-len(points), points_coverage=len(points)/n,
                points_eligible=sufficient(points), median_points=median([r['points'] for r in rows]),
                median_offset_xy=vector, median_offset_norm=math.hypot(*vector) if vector else None,
                offset_fraction=sum(math.hypot(*r['offset']) > .30 for r in points)/len(points) if points else None,
                axis_n=len(axes), axis_frames=len({r['frame'] for r in axes}), axis_excluded=n-len(axes),
                axis_eligible=sufficient(axes), axis_fraction=sum(r['axis_error_deg'] > 30 for r in axes)/len(axes) if axes else None,
                median_axis_error_deg=median([r['axis_error_deg'] for r in axes]),
                car_neighbor_n=len(cars), car_neighbor_excluded=n-len(cars),
                cyclist_opposite_fraction=sum(r['car_angle_deg'] > 135 for r in cars)/len(cars) if cars else None,
                heading_histogram=(np.histogram([r['yaw'] for r in rows], bins=np.linspace(0, math.tau, 9))[0]/n).tolist(),
                e_counts={f'E{i}': counts[f'E{i}'] for i in range(1, 9)},
                e_rates={f'E{i}': counts[f'E{i}']/n for i in range(1, 9)})


def assessment(ready, hit, reasons, **details):
    return dict(status='insufficient_evidence' if not ready else ('candidate' if hit else 'no_warning'),
                flag=bool(ready and hit), reasons=reasons, **details)


def compare(stats, peers):
    """Leave-one-lot-out, equal weight per eligible lot, never reference truth."""
    result = {}
    for cls, s in stats.items():
        other = {name: group[cls] for name, group in peers.items() if cls in group and group[cls]['eligible']}
        gother = {k: v for k, v in other.items() if v['ground_eligible']}
        pother = {k: v for k, v in other.items() if v['points_eligible']}
        base_ref = median([abs(v['base_deviation']) for v in gother.values()])
        size_ref = [median([v['median_lwh'][i] for v in other.values()]) for i in range(3)] if other else None
        xy_ref = median([v['median_offset_norm'] for v in pother.values()])
        sign_fraction = s['ground_positive_fraction'] if s['base_deviation'] > 0 else s['ground_negative_fraction']
        zmargin = abs(s['base_deviation']) - base_ref if base_ref is not None else None
        reasons = ([] if s['eligible'] else ['need_20_boxes_3_frames'])
        zreasons = reasons + ([] if s['ground_eligible'] else ['insufficient_ground']) + ([] if gother else ['missing_ground_peers'])
        h1 = assessment(not zreasons, abs(s['base_deviation']) > .30 and (sign_fraction or 0) >= .60 and zmargin is not None and zmargin >= .20,
                        zreasons, peer_lots=list(gother), peer_abs_base_deviation=base_ref, margin=zmargin,
                        same_sign_ground_fraction=sign_fraction)
        dimensions = []
        if size_ref:
            for i, (low, high) in enumerate(SIZES[cls]):
                dimensions.append(not low <= s['median_lwh'][i] <= high and abs(s['median_lwh'][i]/size_ref[i]-1) > .15)
        sreasons = reasons + ([] if other else ['missing_class_peers'])
        h2 = assessment(not sreasons, s['outside_fraction'] >= .60 and any(dimensions), sreasons,
                        peer_lots=list(other), peer_median_lwh=size_ref, dimensions_triggered=dimensions)
        xreasons = reasons + ([] if s['points_eligible'] else ['insufficient_points']) + ([] if pother else ['missing_point_peers'])
        xmargin = s['median_offset_norm'] - xy_ref if xy_ref is not None and s['median_offset_norm'] is not None else None
        h3 = assessment(not xreasons, (s['offset_fraction'] or 0) >= .60 and (s['median_offset_norm'] or 0) > .30 and xmargin is not None and xmargin >= .20,
                        xreasons, peer_lots=list(pother), peer_offset_norm=xy_ref, margin=xmargin)
        # Distribution difference is a descriptive TV distance, not an extra trigger:
        # audit plan did not pre-register a numerical 'clearly different' threshold.
        hist = np.median([v['heading_histogram'] for v in other.values()], axis=0) if other else None
        if hist is not None and hist.sum() > 0:
            hist = hist / hist.sum()
        tv = float(np.abs(np.array(s['heading_histogram']) - hist).sum()/2) if hist is not None and hist.sum() > 0 else None
        yreasons = reasons + ([] if s['axis_eligible'] else ['insufficient_reliable_axes'])
        h4 = assessment(not yreasons, (s['axis_fraction'] or 0) >= .60, yreasons,
                        peer_lots=list(other), heading_total_variation=tv,
                        distribution_trigger='descriptive_only_no_preregistered_cutoff',
                        confirmed=False, requires_camera=True)
        result[cls] = dict(statistics=s, rules={'L-Z': h1, 'L-SIZE': h2, 'L-XY': h3, 'L-YAW': h4},
                           shared_model_review=bool(base_ref is not None and base_ref > .30 and abs(s['base_deviation']) > .30 and (zmargin or 0) < .20))
    return result


def batch_rule_base(classes):
    return any(c['rules']['L-Z']['flag'] for c in classes.values())


def batch_rule_size(classes):
    return any(c['rules']['L-SIZE']['flag'] for c in classes.values())


def batch_rule_xy(classes):
    return any(c['rules']['L-XY']['flag'] for c in classes.values())


def batch_rule_yaw(classes):
    return any(c['rules']['L-YAW']['flag'] for c in classes.values())


def select_samples(name, rows):
    ordered = sorted(rows, key=lambda r: (r['frame'], r['box_id']))
    ranked = sorted([r for r in ordered if r['scores']], key=lambda r: (-max(r['scores'].values()), r['frame'], r['box_id']))
    chosen = []
    if ranked:
        chosen.append((ranked.pop(0), 'strong'))
        if ranked:
            first = chosen[0][0]
            # Diversity breaks selection priority for the second strong candidate.
            ranked.sort(key=lambda r: (r['frame'] == first['frame'], r['label'] == first['label'], -max(r['scores'].values()), r['frame'], r['box_id']))
            chosen.append((ranked[0], 'strong'))
    used = {(r['frame'], r['box_id']) for r, _ in chosen}
    pool = [r for r in ordered if (r['frame'], r['box_id']) not in used]
    rng = random.Random('01:' + name)
    # No flags: prefer distinct frames. With flags: uniform draw from remainder.
    while pool and len(chosen) < 4:
        seen_frames = {r['frame'] for r, _ in chosen}
        diverse = [r for r in pool if r['frame'] not in seen_frames] if not ranked and not used else []
        row = rng.choice(diverse or pool)
        pool.remove(row)
        chosen.append((row, 'random'))
    return dict(seed='01:' + name, shortfall=4-len(chosen), opened_count=0,
                boxes=[dict(frame=r['frame'], box_id=r['box_id'], label=r['label'], selection=kind,
                            score=max(r['scores'].values(), default=0), candidates=sorted(r['scores'])) for r, kind in chosen],
                ranked_candidates=[dict(frame=r['frame'], box_id=r['box_id'], label=r['label'],
                                        score=max(r['scores'].values()), candidates=sorted(r['scores']))
                                   for r in sorted(ordered, key=lambda r: (-max(r['scores'].values(), default=0), r['frame'], r['box_id'])) if r['scores']])


def run(lots, sample_path=None):
    all_rows, summaries, populations, table, provenance = {}, {}, {}, [], {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        rows = [measure(b, ctx) for b in boxes]
        all_rows[name] = rows
        summaries[name] = {cls: summarize([r for r in rows if r['label'] == cls]) for cls in SIZES if any(r['label'] == cls for r in rows)}
        raw = json.loads(Path(path).read_text(encoding='utf-8'))
        populations[name] = dict(raw_n=sum(len(v) for v in raw['frames'].values()), analyzed_n=len(rows),
                                 range_excluded=sum(len(v) for v in raw['frames'].values())-len(rows),
                                 source_frames=len(raw['frames']))
        provenance[name] = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        table.extend(class_table(name, boxes))
    report, flags = [], []
    rules = {'L-Z': batch_rule_base, 'L-SIZE': batch_rule_size, 'L-XY': batch_rule_xy, 'L-YAW': batch_rule_yaw}
    for name, stats in summaries.items():
        classes = compare(stats, {k: v for k, v in summaries.items() if k != name})
        evidence = dict(population=populations[name], classes=classes, screening_only=True,
                        peer_method='leave-one-lot-out median of eligible lot summaries; equal lot weight; not ground truth',
                        unmeasured_codes=['E4', 'E5', 'E8'],
                        limitations=['Occlusion, viewing angle and density bias point centroids/PCA.',
                                     'Ground ring percentile may be biased by slope/objects.',
                                     'E1/E6 are review candidates, not confirmed defects; PCA cannot resolve head/tail.'])
        hits = [kind for kind, rule in rules.items() if rule(classes)]
        for kind in hits or ['L-NONE']:
            report.append(dict(lot=name, flag=bool(hits), type=kind, evidence=evidence,
                               status='candidate' if hits else 'no_warning_or_insufficient_evidence_see_classes'))
        for r in all_rows[name]:
            flags.extend((name, r['frame'], r['box_id'], r['label'], code, 'candidate_' + code)
                         for code in sorted(r['scores']) if code.startswith('E'))
    if sample_path:
        sample_path = Path(sample_path).resolve()
        local = Path(__file__).resolve().parents[1] / 'local' / 'p1'
        if not sample_path.is_relative_to(local.resolve()):
            raise ValueError('Sample list must stay in local/p1/')
        manifest = dict(source_sha256=provenance, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                        lots={name: select_samples(name, rows) for name, rows in all_rows.items()})
        text = json.dumps(manifest, ensure_ascii=False, indent=2, allow_nan=False) + '\n'
        if sample_path.exists() and sample_path.read_text(encoding='utf-8') != text:
            raise ValueError('Sample list already frozen; refusing to replace it. Review provenance locally.')
        sample_path.parent.mkdir(parents=True, exist_ok=True)
        sample_path.write_text(text, encoding='utf-8')
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description='Screen H1-H4 locally; candidates require visual confirmation.')
    parser.add_argument('data', type=Path)
    parser.add_argument('--fixed', type=Path)
    parser.add_argument('--out', type=Path, default=Path('batch_report.json'))
    parser.add_argument('--flags', type=Path)
    parser.add_argument('--samples', type=Path, help='immutable T4 candidate manifest inside local/p1/')
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed), args.samples)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)+'\n', encoding='utf-8')
        if args.flags:
            with args.flags.open('w', newline='', encoding='utf-8') as handle:
                writer = csv.writer(handle)
                writer.writerow(('lot', 'frame', 'box_id', 'class', 'code', 'rule'))
                writer.writerows(flags)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f'{exc}\n')
    print('lot | class | n | l | w | h | trong_bang_4_3 | base')
    for row in table:
        print(' | '.join(map(str, row)))
    print(f'{len(flags)} box-code candidates; ' + ', '.join(e['lot'] + ':' + e['type'] for e in report))


if __name__ == '__main__':
    main()
