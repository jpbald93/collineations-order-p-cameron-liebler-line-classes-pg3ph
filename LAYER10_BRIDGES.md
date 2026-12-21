# Layer 10 — definition bridges

The Lean tree defines three paper notions locally.

| Lean definition | paper notion | bridge / record | status |
|---|---|---|---|
| `OrderPColl.spread` (`Core.lean`) | the spread δ(v) of m integers (Lemma 2.3) | `spread_fin` (same formula over `Fin m`); `spread_cast` (`Bridge.lean`) identifies its rational cast with `delta`; `spread_parity`, `spread_eq_iff`, `spread_ge` are the clauses of Lemma 2.3 | bridged |
| `OrderPColl.delta` (`Core.lean`) | the same spread used in the finite-sum identities of Lemma 2.2, Propositions 3.2 and 3.4 | `delta_fin` (`Bridge.lean`); `spread_cast` | bridged |
| `OrderPColl.expN` (`RootGroup.lean`) | exp(aN) = 1 + aN + (a²/2)N² + (a³/6)N³ of Section 5 (Lemma 5.1) | definitional match; `expN_log_identity` proves the inverse-series identity N = a⁻¹(D − D²/2 + D³/3) with D = exp(aN) − 1, and `invariant_subspaces_exp` is Lemma 5.1 | bridged |

No discrepancy was found between the Lean definitions and the prose. The two bridge lemmas `delta_fin` and `spread_cast`
are in `OrderPColl/Bridge.lean`, imported by the root file, and are on the gate's REQUIRED list. The finite-sum
statements of Lemma 2.2, Propositions 3.2 and 3.4 and Theorem 4.1 take the incidence sums (the flag/pencil incidence
identities of Proposition 2.1 and the two global second moments) as explicit hypotheses; the module does not formalise
an incidence model of PG(3, q), so these hypotheses are the recorded bridge to the geometry (also stated in Section 10
of the paper).
