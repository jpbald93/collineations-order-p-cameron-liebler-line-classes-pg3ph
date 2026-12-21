#!/usr/bin/env python3
"""Verify SHA256SUMS of this deposit from its unpacked root."""
import hashlib, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sums = os.path.join(ROOT, 'SHA256SUMS')
bad = missing = n = 0
for line in open(sums, encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip():
        continue
    h, path = line.split('  ', 1)
    p = os.path.join(ROOT, path)
    if not os.path.isfile(p):
        print('MISSING', path); missing += 1; continue
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if got != h:
        print('MISMATCH', path, got, h); bad += 1
    n += 1
print(f'checked {n} files, {bad} mismatches, {missing} missing')
sys.exit(1 if (bad or missing) else 0)
