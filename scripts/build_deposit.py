#!/usr/bin/env python3
"""Assemble the deposit directory from AFM/PaperOrderPColl, then write SHA256SUMS."""
import hashlib, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
AFM = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(AFM, 'deposit', 'PaperOrderPColl-deposit')
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
def cp(rel, dst=None):
    src = os.path.join(AFM, rel)
    d = os.path.join(OUT, dst or rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    if os.path.isdir(src):
        shutil.copytree(src, d, ignore=shutil.ignore_patterns('.lake', '.git', '__pycache__', '*.pyc', 'scratch_test.lean'))
    else:
        shutil.copy2(src, d)
for f in ['PAPER.md', 'paper.pdf', 'paper.tex', 'PIN.md', 'STATEMENT_SHEET.md', 'GATE.md', 'SCOUT.md',
          'VERIFICATION.md', 'LAYER10_BRIDGES.md', 'LAYER11_ANCHORS.md', 'LAYER13_BLIND.md', 'REVIEW_TRIAGE.md']:
    if os.path.exists(os.path.join(AFM, f)):
        cp(f)
    else:
        print('MISSING (required):', f)
cp('deposit/README.md', 'README.md')
# lean source tree
for f in ['OrderPColl.lean', 'lakefile.toml', 'lake-manifest.json', 'lean-toolchain', 'gate.sh', '.gitignore']:
    cp('lean/' + f, 'lean/' + f)
for f in ['Core.lean', 'FixedPencils.lean', 'RootGroup.lean', 'Bridge.lean']:
    cp('lean/OrderPColl/' + f, 'lean/OrderPColl/' + f)
cp('lean/tests/tamper.sh', 'lean/tests/tamper.sh')
# checks: all replay scripts, logs, outputs, comparison; no shipped copies beyond what is fresh
for f in sorted(os.listdir(os.path.join(AFM, 'checks'))):
    p = os.path.join(AFM, 'checks', f)
    if f == 'repro' or f in ('identity_checks.out', 'repro_compare.json', 'compare_repro.py', 'verify_tables_in_paper.py', 'REPRO_NOTES.md', 'mktables.out', 'pattern22.out'):
        if os.path.isdir(p):
            shutil.copytree(p, os.path.join(OUT, 'checks', f), ignore=shutil.ignore_patterns('__pycache__'))
        else:
            os.makedirs(os.path.join(OUT, 'checks'), exist_ok=True)
            shutil.copy2(p, os.path.join(OUT, 'checks', f))
cp('layer13/blind_extract.txt', 'layer13/blind_extract.txt')
cp('layer13/prompt_blind_argon.txt', 'layer13/prompt_blind_argon.txt')
cp('layer13/argon_times.txt', 'layer13/argon_times.txt')
cp('layer13/BLIND_RESTATEMENT_ARGON.raw.md', 'reviews/BLIND_RESTATEMENT_ARGON.md')
cp('records/PaperOrderPCollBlind.lean', 'reviews/PaperOrderPCollBlind.lean')
if os.path.isdir(os.path.join(AFM, 'reviews')):
    for f in sorted(os.listdir(os.path.join(AFM, 'reviews'))):
        if f.startswith(('REVIEW_', 'DELTA_', 'prompt_')) and os.path.isfile(os.path.join(AFM, 'reviews', f)):
            cp('reviews/' + f, 'reviews/' + f)
if os.path.isdir(os.path.join(AFM, 'records')):
    for f in sorted(os.listdir(os.path.join(AFM, 'records'))):
        p = os.path.join(AFM, 'records', f)
        if os.path.isfile(p) and f != 'PaperOrderPCollBlind.lean':
            cp('records/' + f, 'records/' + f)
cp('deposit/scripts/check_deposit.py', 'scripts/check_deposit.py')
cp('deposit/scripts/build_deposit.py', 'scripts/build_deposit.py')
# make scripts executable
for rel in ['scripts/check_deposit.py', 'scripts/build_deposit.py', 'checks/compare_repro.py', 'lean/gate.sh', 'lean/tests/tamper.sh']:
    p = os.path.join(OUT, rel)
    if os.path.exists(p): os.chmod(p, 0o755)
# SHA256SUMS
rows = []
for dp, _, fns in os.walk(OUT):
    for fn in sorted(fns):
        p = os.path.join(dp, fn)
        rel = os.path.relpath(p, OUT)
        if rel == 'SHA256SUMS': continue
        rows.append((hashlib.sha256(open(p, 'rb').read()).hexdigest(), rel))
rows.sort(key=lambda x: x[1])
with open(os.path.join(OUT, 'SHA256SUMS'), 'w') as fh:
    for h, rel in rows:
        fh.write(f'{h}  {rel}\n')
print('deposit files:', len(rows))
