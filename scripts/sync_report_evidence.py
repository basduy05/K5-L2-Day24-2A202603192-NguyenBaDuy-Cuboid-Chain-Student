"""Refresh report evidence from committed snapshots/audits without editing annotations."""
import argparse
from collections import Counter
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ROLES = {'L1': 'NA', 'L2': 'BD', 'L3': 'DC', 'L4': 'MH'}
GOALS = {'NA': .4, 'BD': .1, 'DC': .3, 'MH': .2}


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def collect(data_vf):
    folder = ROOT / 'ket-qua'
    hashes = {}

    def record(path):
        hashes[str(path.relative_to(ROOT)).replace('\\', '/')] = hashlib.sha256(path.read_bytes()).hexdigest()

    stats, missing = {}, []
    for part in ROLES:
        for name in [f'r0_{part}.csv', f'r1_{part}_T.csv', f'r1_{part}_K2.csv',
                     *[f'r2_{part}_{stage}.csv' for stage in ['T', 'K1', 'K2']]]:
            path = folder / 'snapshots' / name
            if not path.exists():
                missing.append(name)
                continue
            boxes = read(path)
            stats[name] = dict(total=len(boxes), within_50m=sum(math.hypot(float(b['x']), float(b['y'])) <= 50 for b in boxes),
                               frames=len({b['frame'] for b in boxes}))
            record(path)
    if missing:
        raise ValueError('Missing snapshots: ' + ', '.join(missing))

    reports = {}
    for number in [1, 2]:
        path = folder / f'audit_report_r{number}.json'
        reports[number] = json.loads(path.read_text(encoding='utf-8-sig'))
        record(path)
    author_metrics = {}
    for part, role in ROLES.items():
        counts = [sum(r['so_loi'] for r in reports[n]['loi_tac_gia'] if r['tac_gia'] == role) for n in [1, 2]]
        totals = [stats[f'r{n}_{part}_T.csv']['total'] for n in [1, 2]]
        rates = [c / t * 10 for c, t in zip(counts, totals)]
        achieved = min(1., max(0., (rates[1] - rates[0]) / (GOALS[role] - rates[0])))
        author_metrics[role] = dict(errors_r1=counts[0], boxes_r1=totals[0], errors_r2=counts[1], boxes_r2=totals[1],
                                    rate_r1=rates[0], rate_r2=rates[1], goal=GOALS[role], achievement=achieved,
                                    goal_status='recorded_before_NA_T' if role == 'NA' else 'proposal_in_member_report_v0_not_independently_confirmed')
    audits = {}
    all_audits = {}
    for n in [1, 2]:
        path = folder / f'audit_log_r{n}.csv'
        all_audits[n] = read(path)
        record(path)
    for path in sorted(folder.glob('audit_r2_*.csv')):
        rr = read(path)
        audits[path.name] = dict(rows=len(rr), fixed=sum(r['da_sua'] == 'co' for r in rr))
        record(path)

    script_metrics = {}
    for n in [1, 2]:
        path = folder / f'script_eval_r{n}.json'
        script_metrics[f'round_{n}'] = json.loads(path.read_text(encoding='utf-8-sig'))
        record(path)
    rules = load(folder / 'checks.py', 'report_checks')
    rule_names = ['R_' + name[5:].upper() for name in vars(rules) if name.startswith('rule_') and callable(getattr(rules, name))]
    final_flags, final_gates = [], []
    for part in ROLES:
        path = folder / 'snapshots' / f'r2_{part}_K2.csv'
        for frame, boxes in rules.load_snapshot(path).items():
            context = rules.Context(rules.load_points(data_vf, frame), boxes)
            for box in boxes:
                for name in rule_names:
                    fn = getattr(rules, 'rule_' + name[2:].lower())
                    for code in fn(box, context):
                        final_flags.append(dict(lat=part, frame=frame, box_id=box['id'], ma_loi=code, luat=name))
        gate_path = next(folder.glob(f'gate_r2_{part}_K2_*.csv'))
        final_gates += read(gate_path)
        record(gate_path)
    flag_keys = {(r['lat'], r['frame'], r['box_id'], r['ma_loi']) for r in final_flags}
    gate_keys = {(r['lat'], r['frame'], r['box_id'], r['ma_loi']) for r in final_gates}
    if flag_keys != gate_keys:
        raise ValueError('Final flags and final gate logs differ')

    e1 = {n: [dict(lat=r['lat'], frame=r['frame'], box_id=r['box_id']) for r in all_audits[n]
              if r['ma_loi'] == 'E1' and r['muc'] == 'nang' and r['da_sua'] == 'co'] for n in [1, 2]}
    old = {r['id']: r for r in read(folder / 'snapshots/r1_L4_K2.csv')}
    new = {r['id']: r for r in read(folder / 'snapshots/r2_L4_T.csv')}
    author_e1 = []
    for ident in old.keys() & new.keys():
        angle = abs((float(new[ident]['yaw']) - float(old[ident]['yaw']) + math.pi) % math.tau - math.pi)
        if angle > math.pi / 2:
            author_e1.append(dict(lat='L4', frame=new[ident]['frame'], box_id=ident, angle_deg=math.degrees(angle)))
    qc = read(folder / 'qc5.csv')
    frames = read(folder / 'qc5-frames.csv')
    qc_keys = {(r['lat'], r['frame'], r['box_id']) for r in qc}
    assert len(qc_keys) == len(qc)
    for rel in ['guideline_v1.md', 'cr_form.csv', 'qc5.csv', 'qc5-frames.csv', 'decision.md', 'checks.py', 'member_report_v0.md',
                'pending_r2_L3_K1_NA.csv']:
        record(folder / rel)
    prelabel = load(ROOT / 'scripts/prelabel.py', 'report_prelabel')
    costs = {}
    for part in ROLES:
        initial = prelabel.read_snapshot(folder / 'snapshots' / f'r0_{part}.csv')
        final = prelabel.read_snapshot(folder / 'snapshots' / f'r1_{part}_K2.csv')
        paired = edited = 0
        for frame in {b['frame'] for b in initial + final}:
            pairs = prelabel.match([b for b in initial if b['frame'] == frame], [b for b in final if b['frame'] == frame])
            paired += len(pairs)
            edited += sum(prelabel.is_edited(iou, a, b) for iou, a, b in pairs)
        deleted, added = len(initial) - paired, len(final) - paired
        cost = round(.3 * deleted + added + .5 * edited, 2)
        costs[part] = dict(initial=len(initial), final=len(final), kept=paired-edited, edited=edited, deleted=deleted,
                           added=added, cost=cost, saving=1-cost/len(final))
    return dict(schema_version=2, base_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
                snapshot_stats=stats, missing_round2_snapshots=[], author_metrics=author_metrics,
                round2_author_error_rate=author_metrics['NA']['rate_r2'], round2_goal_achievement=author_metrics['NA']['achievement'],
                goal_result_is_audit_based_not_QC_release=True, round2_audits=audits, script_metrics=script_metrics,
                rule_names=rule_names, final_flags=final_flags,
                final_gate_status=dict(Counter(r['xu_ly'] for r in final_gates)),
                pending_gate_cases=[r for r in final_gates if r['xu_ly'] == 'cho_phan_xu'],
                other_visibility_cases=read(folder / 'pending_r2_L3_K1_NA.csv'),
                recorded_E1_fixes=dict(round1_audit=e1[1], round2_audit=e1[2], round2_L4_author=author_e1,
                                       total=len(e1[1])+len(e1[2])+len(author_e1)),
                qc=dict(rows=len(qc), unique=len(qc_keys), by_part=dict(Counter(r['lat'] for r in qc)),
                        classes=dict(Counter(r['class'] for r in qc)), results=dict(Counter(r['dung_sai'] for r in qc)),
                        unique_frames=len({(r['lat'], r['frame']) for r in frames}),
                        findings_E5=[r for r in frames if r['ma_loi'] == 'E5'], decision='Rework',
                        coach_hard_frame_quota_verified=False),
                costs_r1=costs, coach_hard_frames_provided=False, gold_scores_provided=False,
                lms_submission='NA reported already submitted; no LMS receipt inspected', exit_ticket_submission_confirmed=False,
                sha256=hashes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-vf', type=Path, default=ROOT / 'data/Data-VF')
    parser.add_argument('--out', type=Path, default=ROOT / 'ket-qua/na_report_evidence.json')
    args = parser.parse_args()
    facts = collect(args.data_vf)
    args.out.write_text(json.dumps(facts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps(dict(snapshots_r2=12, audit_r2=sum(v['rows'] for v in facts['round2_audits'].values()),
                          flags_final=len(facts['final_flags']), pending_gates=len(facts['pending_gate_cases']),
                          E1_fixes=facts['recorded_E1_fixes']['total'], NA_achievement=facts['round2_goal_achievement'])))


if __name__ == '__main__':
    main()
