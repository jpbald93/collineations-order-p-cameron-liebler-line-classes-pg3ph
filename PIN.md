# PIN

- Lean project: `OrderPColl` (`lean/` in this deposit)
- Commit: `9c739ed9e7ea650009c3af6866dc6552897f1407`
- Toolchain: `leanprover/lean4:v4.25.0`
- Mathlib: `v4.25.0` (`lake-manifest.json` in `lean/`)
- Root module: `OrderPColl.lean` importing `OrderPColl.Core`, `OrderPColl.FixedPencils`,
  `OrderPColl.RootGroup`, `OrderPColl.Bridge`
- Gate: `bash gate.sh` → `PASS (22 declarations, standard axioms only)`
- Tamper: `bash tests/tamper.sh` → `ALL 6 TAMPERING TESTS REJECTED`
- Source files at the pin: 5 Lean files, 819 lines (`Core.lean` 413, `FixedPencils.lean` 252,
  `RootGroup.lean` 127, `Bridge.lean` 23, `OrderPColl.lean` 4), 27 declarations audited by the battery
  (22 on the gate's REQUIRED list).
