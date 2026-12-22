# Deposit — Defect identities and collineations of order p of Cameron–Liebler line classes of PG(3, p^h)

This deposit accompanies the paper `PAPER.md` / `paper.pdf` / `paper.tex`. It contains the Lean 4
arithmetic core at its pinned commit, the prior-art gate, the independent reproduction of the shipped
supplement, the verification records, the review record and the layer-13 blind re-formalisation record.

## Contents

- `PAPER.md`, `paper.pdf`, `paper.tex` — the paper (house format) and the LaTeX source built by the frozen
  house build.
- `PIN.md` — the Lean commit and toolchain of the formalised arithmetic core.
- `STATEMENT_SHEET.md` — paper item → Lean declaration / record correspondence.
- `GATE.md`, `SCOUT.md` — the stage-0 prior-art gate on the frozen claim sheet (decision REFRAME).
- `VERIFICATION.md` — what was formalised in Lean, what was reproduced by independent computation, the
  battery and gate rows, and what was not re-run.
- `LAYER10_BRIDGES.md`, `LAYER11_ANCHORS.md`, `LAYER13_BLIND.md`, `LAYER14.md`, `LAYER15_CLAIMS.md` — layer
  records; `REVIEW_TRIAGE.md` is the review record.
- `lean/` — the Lean project at the pinned commit (`OrderPColl.lean`, `OrderPColl/Core.lean`,
  `FixedPencils.lean`, `RootGroup.lean`, `Bridge.lean`, `lakefile.toml`, `lake-manifest.json`,
  `lean-toolchain`, `gate.sh`, `tests/tamper.sh`). No build artefacts or git history are shipped.
- `checks/` — the independent reproduction: the shipped supplement scripts as run again, the fresh logs,
  the rebuilt tables, `identity_checks.out`, `repro_compare.json` and `compare_repro.py`.
- `reviews/` — the review prompts and reports received, and the layer-13 blind restatement.
- `layer13/` — blind extract, prompt, timing and raw reply.
- `records/` — hashes of the shipped unpack, the frozen revision hashes, the battery report and records.
- `scripts/check_deposit.py` — verifies `SHA256SUMS` from a fresh unpack.

## Verify from a fresh unpack

```sh
unzip PaperOrderPColl-deposit.zip -d unpack && cd unpack
python3 scripts/check_deposit.py
python3 checks/verify_tables_in_paper.py
```

(`checks/compare_repro.py` produced `checks/repro_compare.json` during verification; it needs the original shipped
supplement path and is kept as the record of the comparison. The house-format check is recorded in
`VERIFICATION.md`.)

`check_deposit.py` checks every file listed in `SHA256SUMS` and reports 0 mismatches. The Lean tree itself
is not built in the deposit (no `.lake`); to rebuild it, run `lake build OrderPColl` with the pinned
toolchain and Mathlib, then `bash gate.sh`.
