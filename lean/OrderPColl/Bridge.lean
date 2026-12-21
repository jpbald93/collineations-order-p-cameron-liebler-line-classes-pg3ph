import OrderPColl.Core
import OrderPColl.RootGroup

/-!
# Definition bridges (Layer 10)

The paper's spread `δ` is an integer invariant of `m` integers; the Lean development carries two
copies: `spread` (over `ℤ`, `Fin m → ℤ`) and `delta` (over `ℚ`, arbitrary finite index type, used in
the finite-sum identities).  These bridges record that they are the same invariant and that the
cardinality of the index type is what the formula uses.
-/

namespace OrderPColl

lemma delta_fin {m : ℕ} (v : Fin m → ℚ) :
    delta v = (m : ℚ) * (∑ i, (v i) ^ 2) - (∑ i, v i) ^ 2 := by
  simp [delta]

lemma spread_cast {m : ℕ} (v : Fin m → ℤ) :
    ((spread v : ℤ) : ℚ) = delta (fun i => ((v i : ℤ) : ℚ)) := by
  simp [spread, delta]

end OrderPColl
