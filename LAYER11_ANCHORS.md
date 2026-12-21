# Layer 11 — name and line anchors

The paper uses no `\src{File}{line}` anchors and no ```lean display block; its Lean names in running text are the
two bridge lemmas `delta_fin` and `spread_cast` (Section 10.1). At the pinned commit
`9c739ed9e7ea650009c3af6866dc6552897f1407` of the project tree:

- `delta_fin` and `spread_cast` exist in `OrderPColl/Bridge.lean`;
- every declaration on the gate's REQUIRED list exists and was accepted by `gate.sh` (PASS, 22 declarations,
  standard axioms only);
- the tree was committed clean (apart from the regenerated gate evidence log, recorded in the deposit);
- `scripts/check_paper_format.py PAPER.md --lean-tree lean --pdf paper.pdf` reports 0 failures, 0 warnings.

The correspondence table (paper label → Lean declarations) is `STATEMENT_SHEET.md`.
