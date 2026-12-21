#!/bin/bash
# tests/tamper.sh — six planted defects for PaperOrderPColl.
set -u
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.." || exit 1
mkdir -p checks/evidence
LOG=checks/evidence/tamper_last.log
: > "$LOG"
log()  { printf '%s\n' "$*" >> "$LOG"; }
FAILED=0
mutate() {
  local f="$1" old="$2" new="$3"
  cp "$f" "$f.bak"
  python3 - "$f" "$old" "$new" <<'PY'
import sys
f, old, new = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(f).read()
assert s.count(old) >= 1, "pattern not found: " + old[:60]
t = s.replace(old, new, 1)
assert t != s
open(f, "w").write(t)
PY
  if [ $? -ne 0 ]; then log "MUTATION-FAILED-TO-APPLY $f"; FAILED=1; cp "$f.bak" "$f"; rm -f "$f.bak"; return 1; fi
}
check() {
  local name="$1" f="$2" old="$3" new="$4"
  mutate "$f" "$old" "$new" || return
  out=$(lake env lean "$f" 2>&1); rc=$?
  if [ "$rc" -eq 0 ]; then
    log "NOT OK $name survived"; log "$(printf '%s\n' "$out" | tail -15)"
    echo "NOT OK $name survived"; FAILED=1
  else
    log "ok $name rejected (exit $rc)"; log "$(printf '%s\n' "$out" | tail -6)"
    echo "ok $name rejected"
  fi
  cp "$f.bak" "$f"; rm -f "$f.bak"
}
C=OrderPColl/Core.lean
F=OrderPColl/FixedPencils.lean
R=OrderPColl/RootGroup.lean
check "pencil_defect_zero" "$C" "    (s - x) ^ 2 + (n - x) ^ 2 + (q + 1) * (delta k + delta t) = q ^ 2 * x := by" "    (s - x) ^ 2 + (n - x) ^ 2 + (q + 1) * (delta k + delta t) = q ^ 2 * x + 1 := by"
check "pencil_defect_one" "$C" "      = q ^ 2 * (q ^ 2 + 1 - x) := by" "      = q ^ 2 * (q ^ 2 + 1 - x) + 1 := by"
check "elation_defect" "$C" "      = (q ^ 2 - 1) / q * (Dk + Dt) := by" "      = (q ^ 2 - 1) / q * (Dk + Dt) + 1 := by"
check "regular_unipotent" "$C" "    p ^ f ∣ x ∨ p ^ f ∣ x - 1 := by" "    p ^ f ∣ x ∨ p ^ f ∣ x - 2 := by"
check "fixed_pencil_mixed" "$F" "    x = (q ^ 2 + 1) / 2 ∧ u = (q + 1) / 2 ∧" "    x = (q ^ 2 + 1) / 2 + 1 ∧ u = (q + 1) / 2 ∧"
check "invariant_exp" "$R" "    (∀ x ∈ S, expN a N x ∈ S) ↔ (∀ x ∈ S, N x ∈ S) := by" "    (∀ x ∈ S, expN a N x ∈ S) ↔ (∀ x ∈ S, N x + x ∈ S) := by"
if [ "$FAILED" -eq 0 ]; then
  echo "ALL 6 TAMPERING TESTS REJECTED"
else
  echo "TAMPERING TESTS FAILED"; exit 1
fi
