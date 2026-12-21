#!/usr/bin/env python3
"""Compare the fresh reproduction (checks/repro) with the shipped supplement (work/.../supplement)
and the shipped paper tables; write checks/repro_compare.json and print a summary."""
import hashlib, json, os, glob
REPRO = os.path.join(os.path.dirname(__file__), 'repro')
SHIP = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'work', 'grouping', 'incoming', 'orderp_coll',
                    'unpacked', 'orderp-collineations-v0.2', 'supplement')
SHIPPAPER = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'work', 'grouping', 'incoming', 'orderp_coll',
                         'unpacked', 'orderp-collineations-v0.2', 'paper')
def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()
def norm_dir_lines(p):
    # compare log content without whitespace variability
    return [l.strip() for l in open(p, errors='replace') if l.strip()]
log_names = sorted(os.path.basename(p) for p in glob.glob(os.path.join(REPRO, 'lt*.log')) +
                   glob.glob(os.path.join(REPRO, 'lc*.log')) +
                   glob.glob(os.path.join(REPRO, 'lc2*.log')))
report = {'logs': {}, 'tables': {}}
for name in log_names:
    rp = os.path.join(REPRO, name); sp = os.path.join(SHIP, name)
    if not os.path.exists(sp):
        report['logs'][name] = {'fresh': sha(rp), 'shipped': None, 'same': None}; continue
    same = sha(rp) == sha(sp)
    report['logs'][name] = {'fresh': sha(rp), 'shipped': sha(sp), 'same': same,
                            'same_normalized': norm_dir_lines(rp) == norm_dir_lines(sp)}
for t in ['tab_counts.tex', 'tab_lists.tex', 'tab_lists31.tex', 'tab_q9.tex', 'tab_u4.tex']:
    rp = os.path.join(REPRO, t); sp = os.path.join(SHIPPAPER, t)
    report['tables'][t] = {'fresh': sha(rp) if os.path.exists(rp) else None,
                           'shipped': sha(sp) if os.path.exists(sp) else None,
                           'same': os.path.exists(rp) and sha(rp) == sha(sp)}
out = os.path.join(os.path.dirname(__file__), 'repro_compare.json')
json.dump(report, open(out, 'w'), indent=1)
print('logs with identical sha:', sum(1 for v in report['logs'].values() if v.get('same')))
print('logs differing:', [k for k,v in report['logs'].items() if v.get('same') is False])
print('tables identical:', {k:v['same'] for k,v in report['tables'].items()})
