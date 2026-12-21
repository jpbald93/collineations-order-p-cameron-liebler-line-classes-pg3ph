# REVIEW_TRIAGE — PaperOrderPColl

All reviews were dispatched concurrently on one frozen revision each, with the full overlapping remit
(mathematics; Lean–paper correspondence; labels and records; two-inventory check of numbered results and
cross-references; prior art; consistency) and the same two-inventory requirement. Reports are in
`reviews/`; prompts are `reviews/prompt_*.txt`.

## Round 1 — frozen revision r1 (PAPER.md sha256 prefix `dbce8e3a709a5fa9`)

Dispatched 2026-12-21 17:35:35Z (prompt `prompt_full_r1.txt`):
- **gpt-6.2-astra** — report `REVIEW_FULL_R1_ASTRA.md` (sha prefix `4639b78f`), finished 17:39:35Z, verdict **major revision**, 11 findings.
- **gemini-4-argon** — report `REVIEW_FULL_R1_ARGON.md` (sha prefix `2de2eda0`), finished 17:35:58Z (20 s), verdict **minor revision**, 4 findings.

| id | severity | finding (short) | disposition |
|---|---|---|---|
| A1 | major | printed local test omitted `d ≤ q+1`, `u ≤ q+1`, `0 ≤ u−c₀ ≤ q` | **applied in r2**: bounds added; the scripts already enforced them in the loops; Table 2 unchanged (the r1 counterexample d = 37 > q+1 = 28 is outside the script's range); scripts named as the predicates |
| A2 | major | survival vs relaxation; coupled predicates incomplete; "homogeneous" for proper groups | **applied in r2**: script predicates named as authoritative; explicit m>7 relaxation; `p^f`-homogeneous wording |
| A3 | minor | coupled type (3,1): σ = π₀ included in the plane congruence | **applied in r2**: σ ≠ π₀ stated; code sums the q planes other than π₀ |
| A4 | minor | inverse-series formula and p = 3, N³ = 0 case | **applied in r2/r3**: N = a⁻¹(T − T²/2 + T³/3); piecewise exponential and degree-two p = 3 case; Lean lemma qualified |
| A5 | minor | quantifiers (N ≠ 0, 1 ≤ f ≤ h) and defect domain | **applied in r2/r3**: added at first use; abstract restricts to p^f-homogeneous lines |
| A6 | minor | Lemma 6.1 mixed-branch summary omitted count bounds | **applied in r2/r3**: bounds stated directly as 0 ≤ s−u, n−u ≤ q²; role of |D| explained; q = 3 prose case separated from q ≥ 5 cores |
| A7 | minor | a-priori filter weaker than [GM14]; [Me10] wording | **applied in r2**: weaker filter and adm. baseline stated; [Me10] as non-existence |
| A8 | minor | "each f" omitted q = 81, p^f = 3; n.c. definition; pattern22 description | **applied in r2**: "listed f" / "every test for which a count is printed"; n.c. per cell defined; whole list at 81,243, subset+8 at 27 |
| A9 | minor | nesting "as they must be" | **applied in r3**: regression check for adjacent computed pairs; subgroup argument reserved for actual classes |
| A10 | minor | labels table qualifications and inventory | **applied in r2**: qualifications and Definitions 3.1/5.2, Remarks 5.6/6.2, Table 2/Result 7.1 added |
| A11 | minor | evidence and priority (fresh execution vs independent validation; REPRO_NOTES; Cor 1.2; Table 1; coverage) | **applied in r2/r3**: Section 10.2 distinguishes execution from independent checks; reproducible notes cited; Cor 1.2 attributed to prior elation exclusion alone; Table 1 open sense restricted; coverage limits reworded |
| G1 | minor | gcd(q+1, p^f) = 1 step in coupled type (3,1) | **applied in r3**: sentence added |
| G2 | minor | Lemma 5.1 p = 3 case | **applied in r2/r3** (same as A4) |
| G3 | minor | N⁻¹(u) is the preimage of a 1-dimensional subspace | **applied in r2**: definition added |
| G4 | informational | cite [B-coll, §7.2] order-3 boundary in §8 | **applied in r3**: sentence added |

## Round 2 — frozen revision r2 (PAPER.md sha256 prefix `113db7945387a31d`), delta reviews

Dispatched 17:41:33Z (prompt `prompt_delta_r2.txt`), concurrently:
- **gemini-4-argon** — `DELTA_R2_ARGON.md` (`208a251d`), finished 17:41:58Z, verdict **accept**; 1 informational (nesting wording) + all r1 findings checked.
- **gpt-6.2-astra** — `DELTA_R2_ASTRA.md` (`64be86ea`), finished 17:45:14Z, verdict **minor revision**, 13 findings (F1–F13).

| id | severity | finding (short) | disposition |
|---|---|---|---|
| C1 / B1 | minor | nesting wording still invokes subgroup containment for computed lists | **applied in r3**: regression check for adjacent computed pairs only; subgroup argument for actual classes |
| B2 | minor | abstract type (3,1)/(4) clauses omit "non-trivial class" | **applied in r3**: "for a non-trivial class" added |
| B3 | minor | root-group hypotheses at first use; exponential piecewise; Lemma 5.1 factorisation | **applied in r3**: N ≠ 0, p ≥ 5 when N³ ≠ 0, 1 ≤ f ≤ h; degree-two vs degree-three exponential; factorisation split |
| B4 | minor | defect assertion without stabilising/semiregularity; remaining "homogeneous" at type (2,2) | **applied in r3**: qualification added in §1.1; remaining terms are p^f-homogeneous |
| B5 | minor | Lemma 6.1 "equivalently" for bounds | **applied in r3**: bounds stated directly as 0 ≤ s−u, n−u ≤ q² |
| B6 | minor | rerun coverage vs Table 2; Bruen–Drudge mathematical vs numerical | **applied in r3**: every test for which a count is printed; mathematical survival separated from lists |
| B7 | minor | §10.2 evidence classification | **applied in r3**: identity checks vs survivor lists vs inconclusive trials distinguished |
| B8 | minor | Corollary 1.2 parabolic conclusion does not use type (2,2) | **applied in r3**: attributed to prior elation exclusion alone; type (2,2) separate new assertion |
| B9 | minor | type (2,1,1) proof "right side negative" | **applied in r3**: names q²(2x² − 2(q²+1)x + q²(q+1)) in Remark 4.2 |
| B10 | minor | Remark 6.2 example not specified | **applied in r3**: q = p², N₁ = E₁₃, N₂ = E₁₃ + E₂₄, products vanish |
| B11 | minor | type (2,2) variable u reused; E undefined | **applied in r3**: R ∈ ℓ₀, u_R = p(R,Π_R); E defined explicitly |
| B12 | minor | Section 9.4/11 Table 1 and [GM18] reference missing | **applied in r3**: [GM18] reference added and cited at the PG(3,5) sentence; Table 1 claim restricted to Theorem 1.1(b) |
| B13 | minor | coverage: arXiv does not index Zenodo | **applied in r3**: OpenAlex vs arXiv wording fixed |

## Round 3 — frozen revision r3 (PAPER.md sha256 prefix `5b184d2c1bbe9c05`) plus r4 micro-changes

Delta prompt `prompt_delta_r3.txt` (r3; sha prefix `5b184d2c1bbe9c05`) was sent concurrently to both
vendors after the r2 dispositions; reports `DELTA_R3_*` and the disposition of any residual findings are
recorded below. After the r3 dispatch the two remaining r1-Round-1 items (G1 gcd sentence, G4 [B-coll,
§7.2] sentence) were inserted, producing the final text; those two sentences are the r4 delta and were
sent to both vendors for a final check (reports `DELTA_R4_*`).

### Round 3–4 reports and final disposition

### Round 3 (r3) — delta reports

- Argon r3 attempt (`run_argon_delta_r3.py`) failed with HTTP 524 (no report); recorded as a failed dispatch and re-dispatched on r4 (never counted as a clean review).
- **gpt-6.2-astra** `DELTA_R3_ASTRA.md` (`0762367c`), 17:49:13Z, verdict **minor revision**, 6 findings:
  - D3-F1 intro: elation action described as two-sided/ambiguous -> **applied in r4** (restricted to non-elation types; one-sided sets of Theorem 5.4).
  - D3-F2 Remark 6.2 witnesses (a,b) -> **applied in r4** (witnesses explicit; see r5 substitution).
  - D3-F3 §1.4 coverage wording -> **applied in r4** ("every individual test for which Table 2 prints a count").
  - D3-F4 Lemma 5.1 cubic log "in general" -> **applied in r4** ("when p ≥ 5", quadratic covers p = 3).
  - D3-F5 novelty summary Corollary 1.2 -> **applied in r4** (type (2,2) exclusion named; parabolic/Sylow attributed to prior elation exclusion).
  - D3-F6 pencil-sum checks citation -> **applied in r4** (Section 10.2(c) + Remark 3.3).
- The two r1 sentences (G1 gcd(q+1,p^f)=1; G4 [B-coll, §7.2] boundary) were inserted in this r4 text as well.

### Round 4 (r4, PAPER.md sha prefix `0684dfedcccedd9b`), delta reports

- **gemini-4-argon** `DELTA_R4_ARGON.md` (`4767c952`), 17:49:57Z, verdict **accept**, no remaining findings (all r3/r1/r2 items checked).
- **gpt-6.2-astra** `DELTA_R4_ASTRA.md` (`2d018fa8`), 17:51:11Z, verdict **minor revision**, 3 wording findings:
  - D4-F1 intro one-sided action compared line/plane -> **applied in r5** (exact sets of Theorem 5.4; pencil sentence restricted to two-sided).
  - D4-F2 Remark 6.2 witnesses absent -> **applied in r5** (the (a,b) = (1,0), (0,1) witnesses are printed).
  - D4-F7 §8/§11 full-order-9 vs order-3 -> **applied in r5** (U identified as the full type (3,1) group of order 9; §11 says full-group exclusions).

### Round 5 (r5, final, PAPER.md sha prefix `0ac1dc2c39321613`)

Dispatched concurrently 17:51:54Z (prompt `prompt_delta_r5.txt`):
- **gemini-4-argon** `DELTA_R5_ARGON.md` (`040f56ae`), 17:52:03Z, verdict **accept**, no remaining findings.
- **gpt-6.2-astra** `DELTA_R5_ASTRA.md` (`3551df9f`), 17:52:12Z, verdict **accept**, no remaining findings.

Final delivered text: `PAPER.md` sha256 `0ac1dc2c39321613b2ab24b898dfbf48216fbfc383cf81d3dec936c6b21d5a2e`,
`paper.pdf` sha256 `e77f17fd2709c1807cb918c61e1fa4945052abb58d22efe31932b7ab5ce4ab97` (19 pages), house format
check 0 failures / 0 warnings. All review findings from rounds 1–4 are dispositioned; no finding was declined.

## Round 6 — Fable 5.2 full review of frozen r5 (PAPER.md sha256 prefix `0ac1dc2c39321613`)

Dispatched 2026-12-21 18:48:17Z on Josh's word ("Yes dispatch Fable 5.2"): `claude-fable-5-2`, effort
medium, the complete r1 full-remit prompt on the frozen r5 text (`prompt_full_r5_fable.txt`);
report `REVIEW_FULL_R5_FABLE52.md` (11430 chars, 519 s), verdict **minor revision**, 15 findings
(F1–F11 minor, F12–F15 informational), no false numbered statement. Full review, not a delta.
All findings were dispositioned; the revision that applies them is r6.

| id | severity | finding (short) | disposition |
|---|---|---|---|
| F1 | minor | §8 omits order-3 elations, and the full order-9 type (2,2) group is excluded by Theorem 1.1, not [B-coll, §7.2] | **applied in r6**: §8 leaves the order-3 subgroups of all three types (2,1,1),(2,2),(3,1) open and cites Theorem 1.1 for the order-9 type (2,2) group |
| F2 | minor | §9 item 4 lists three rows of Table 1 | **applied in r6**: q ∈ {121, 125, 169, 625, 841} |
| F3 | minor | abstract attributes (2,1,1)/(3,1) to the paper; §11 NONE-FOUND "Corollary 1.2"; ten-row lists not enumerated | **applied in r6**: abstract cites Theorem 4.1 and Remark 4.4 of the companion paper and attaches the parabolic clause to the elation case ("since the unipotent radical of any proper parabolic subgroup contains a group of elations"); §11 says "the type (2,2) clause of Corollary 1.2" and both ten-row lists are "grouped as" |
| F4 | minor | CP-SAT role understated (type (2,2) counts are solver-decided) | **applied in r6, corrected**: CP-SAT is used only for the type (2,2) basic and coupled checks (60 s per call, one worker; UNKNOWN raises in the basic test or marks the parameter undecided in the coupled test; none in the fresh runs); the finding's premise that type (4) coupled is CP-SAT was wrong — `test_4c` is deterministic integer arithmetic, and the text now says so (§1.4, §7, Table 2 caption, §10.2, labels) |
| F5 | minor | the evaluated predicate is under-specified (test_4c, thresholds, lo/hi) | **applied in r6**: §7 lists klo/khi/tlo/thi, the m ≤ 7 enumeration, the m > 7 basic relaxation exactly as coded (W ≥ r₁(m−r₁)+r₂(m−r₂), parity; no upper bound in that branch — the earlier text wrongly claimed one), the coupled.py exact-enumeration threshold (cnt ≤ 7 or cnt·R ≤ 60, R ≤ 12; upper bound (cnt²//4)R²), the test_22c CP-SAT model and test_4c in full |
| F6 | minor | type (4) proof delegates the prime-power arithmetic to [B-coll] | **applied in r6, corrected**: derivation printed (c = 0, x = qy, (u−y)² + D² = 2u + 2qy; u = 0 gives x ∈ {0, q²}; u = q with w = q − y gives (q+w)² + D² = q(3q+2); |D| ≤ w from max(s,n) − u ≤ q²; 2 ≤ w ≤ q). The finding's "w = q + 1 − y" repeats a slip in [B-coll, Theorem 4.5]'s proof; w = q − y is the correct substitution (checked at q = 5, w = 4, D = 2) |
| F7 | minor | §10.1 prints only clean battery rows and no pin | **applied in r6**: pin, 27 declarations, 20/27 satisfiability with the 7 unresolved named and instantiated (first five by the stored classes; ``fixed_pencil_mixed_arith`` by q=5, x=13, u=3, s=3, n=28; ``invariant_subspaces_exp`` by a Jordan block over ℚ), the 2 no-hyp helper lemmas, the benign mutation survivor and the 2 unused hypotheses are stated |
| F8 | minor | inventory mismatches (§1.4 "four stored-class checks"; type-(4) enumeration; §7 Checks runs missing from §10.2; Data and code) | **applied in r6**: "three stored-class identity scripts on the four stored classes"; §10.2(e) names the §7 Checks runs (prime q, q=121,125), §10.2(f) names `u4_values` and the Table 1 rows; Data and code rewritten and aligned with §10.2 |
| F9 | minor | §10.2(d) "two sign forms" undefined; Remark 4.2 unqualified | **applied in r6**: the sign form is named in §10.2(d) and Remark 4.2 refers to it |
| F10 | minor | label accuracy (i)–(v) | **applied in r6**: p = 3 prose case of Lemma 5.1 noted in labels and Table 2 caption; Proposition 3.4 header; Theorem 4.1 hypotheses stated; "a global first moment and a global second moment"; Remarks 3.3/4.2 labelled "checks; … prose" |
| F11 | minor | revision residue and wording | **applied in r6**: final title block with the pin, "fresh unpack" wording, `tab_*.tex` sentence, "stated above", "at their limits", [B-coll] reference without "preprint" |
| F12 | informational | filter weaker than [GM14]; [Me10] exclusions appear in the lists | **applied in r6**: sentence after Comp 8.1 (5, 6, 7, 75, 76, 77) and in the Table 2 caption |
| F13 | informational | "coupled survivors are among the basic ones" at q = 243 where basic is n.c. | **applied in r6**: the coupled scripts apply the basic test too, so the q = 243 coupled lists are not weaker than a basic run |
| F14 | informational | notation clashes and duplication | **applied in r6** (part): Lemma 2.3 no longer reuses q; point u → R (Cor 5.5(b), Theorem 1.1, Remark 5.6, §9.1); field parameter a → λ in §5; a,b → α,β (Remark 6.2, Cor 1.2 proof); A,B,C,D → A₀,B₀,C₀,D₀ (Remark 7.3); τ,σ → η,ρ (Theorem 4.1 proof); W → δ in the §7 relaxation; Lemma 5.1 proof and §7 enumeration duplication trimmed. The verbatim displays keep the ASCII `l` (the monospaced font has no ℓ) |
| F15 | informational | coverage note at the regression claim and open problem 2 | **applied in r6**: sentences added in §7 Checks and §9 item 2 |

Record corrections made in the same pass: `VERIFICATION.md` §2 item 8 now reads 23 of 25 shared logs
byte-identical (2 differ: `lt3_q25.log`, `lt3_q49.log`; both q = 243 logs identical), and the
`LAYER13_BLIND.md` writer sentence now says the blind writer had not seen the paper before writing and
later served as a reviewer (r1–r5).

## Round 7 — revision r7 (PAPER.md sha256 prefix `59124a322cb079d2`), delta reviews

Dispatched 2026-12-21 19:10:21Z (prompt `prompt_delta_r7.txt`), after the r6 findings were applied
(r6 reports: Astra F3, F4, F5, F6, F7, F8, F9, F10, F14; Fable 5.2 delta F1–F5; Argon r6 accept).
- **gemini-4-argon** — its r6 prompt was sent by mistake for this round (`run_argon_delta_r6.py` with the
  r6 prompt, not the r7 text); the reply is an accept on the r6 text and is **not counted** as a review
  of r7. Argon's next counted review is r8.
- **claude-fable-5-2** `DELTA_R7_FABLE52.md`, verdict **minor revision**, 3 findings.
- **gpt-6.2-astra** `DELTA_R7_ASTRA.md`, verdict **major revision**, 3 findings.

| id | severity | finding (short) | disposition |
|---|---|---|---|
| Astra F1 / Fable F1 | major / moderate | the new CP-SAT wording said every submitted model returned INFEASIBLE, contradicting the non-zero type (2, 2) survivors | **applied in r8**: every submitted model was decided — FEASIBLE (a witness, status OPTIMAL or FEASIBLE) for the survivors, INFEASIBLE for the rejected parameters; no call returned UNKNOWN |
| Astra F2 | minor | Table 2 caption "spreads" legend gave the m ≤ 7 rule while the coupled (3, 1) rule is range-dependent | **applied in r8**: the column is labelled the basic-test rule (m orbit values); the coupled tests use the Section 7 threshold (cnt ≤ 7, or cnt·R ≤ 60 and R ≤ 12) for every spread set |
| Astra F3 / Fable F2 | minor | §10.2(f) still attributed Table 1 and Table 2 both to the fresh logs | **applied in r8**: `mktables.py` rebuilt Table 2 and the survivor lists from the fresh logs and Table 1 from its enumeration `u4_values` |
| Fable F3 | minor | §11 printed search window (three minutes) sat beside the full coverage list | **applied in r8**: the window is the execution of the gate queries; the survey/OpenAlex counts are carried over from the scouts of 20 and 17 December 2026 (`SCOUT.md`), and the [B-coll] cross-references were read from the numbered statements at commit `1b824b4` |

## Round 8 — revision r8 (PAPER.md sha256 prefix `ae15cac7067191c2`), delta reviews

Dispatched 19:13:12Z (prompt `prompt_delta_r8.txt`, sent to all three), concurrently:
- **gemini-4-argon** `DELTA_R8_ARGON.md`, verdict **accept**.
- **claude-fable-5-2** `DELTA_R8_FABLE52.md`, verdict **accept** (2 optional wording items).
- **gpt-6.2-astra** `DELTA_R8_ASTRA.md`, verdict **minor revision**, 2 findings.

| id | severity | finding (short) | disposition |
|---|---|---|---|
| Astra F1 | minor | `FEASIBLE` used as the raw CP-SAT status; a pure feasibility witness is normally `OPTIMAL` | **applied in r9**: a witness is status OPTIMAL or FEASIBLE, rejection is an INFEASIBLE verdict, UNKNOWN raises (basic) or marks undecided (coupled); none occurred (§1.4, Table 2 caption, §7 `test_22c`) |
| Astra F2 | minor | §10.2(f) `u4_values` domain omitted the restriction p ≥ 5 | **applied in r9**: proper prime powers q = p^h ≤ 1400 with p ≥ 5 (14 values: 5 non-empty rows + 9 empty) |
| Fable F1 (optional) | minor | Table 2 caption said the coupled tests use the Section 7 threshold for every spread set, but §7 stated that rule only in the coupled (3, 1) bullet | **applied in r9**: the `test_22c` and `test_4c` bullets now state the `line_options` threshold rule (exact when cnt ≤ 7, or cnt·R ≤ 60 and R ≤ 12; bounds otherwise) |
| Fable F2 (nit) | minor | §1.4 "the only solver calls" sat beside the two CP-SAT trial runs | **applied in r9**: worded "in the local test"; §7 already said so |

## Round 9 — revision r9 (PAPER.md sha256 prefix `aa3477a8abfff2f5`), delta reviews

Dispatched 19:15:14Z (prompt `prompt_delta_r9.txt`), concurrently:
- **gemini-4-argon** `DELTA_R9_ARGON.md`, verdict **accept**.
- **claude-fable-5-2** `DELTA_R9_FABLE52.md`, verdict **accept**.
- **gpt-6.2-astra** `DELTA_R9_ASTRA.md`, verdict **minor revision**, 1 finding.

| id | severity | finding (short) | disposition |
|---|---|---|---|
| Astra F1 | minor | §7 `test_4c` called V_ℓ "attainable orbit spreads" although in the bounds branch the set is not exact | **applied in r10**: "candidate orbit spreads returned by `line_options`" (all reported type (4) rows have m ≤ 7, so their orbit spread sets are exact) |

## Round 10 — revision r10 (PAPER.md sha256 prefix `db80d95a946c0763`), delta reviews

Dispatched 19:25:25Z (prompt `prompt_delta_r10.txt`, the only change being the r9 Astra F1 wording fix),
concurrently: **gemini-4-argon** `DELTA_R10_ARGON.md` accept; **claude-fable-5-2**
`DELTA_R10_FABLE52.md` accept; **gpt-6.2-astra** `DELTA_R10_ASTRA.md` accept. No remaining findings.

Final delivered text (r10): `PAPER.md` sha256
`db80d95a946c07633f94fcc573d42de71d02ebc216cb7960f77737525cb902ae`, `paper.pdf` sha256
`1b47ec7c0a1e9b04c73facd10a5b6cf274bc131f2d372243e4987c44179c374e` (21 pages), house format check
0 failures / 0 warnings. All Fable 5.2 review findings (round 6, F1–F15) and all findings of rounds 1–10
are dispositioned; no finding was declined.
