**Verdict: minor revision** — I found no false numbered statement and every table entry and list I could recompute by hand is correct, but several scoping, labelling and record statements are inconsistent or overclaim and should be fixed before deposit.

**F1 (minor) — §8, first paragraph.** "this leaves single order-3 elements (the order-3 subgroups) of types (2, 2) and (3, 1) open" omits order-3 elations. Only the full group E(C, H) of order 9 is excluded, and Computational result 8.1 itself lists 36 and 37 as elation survivors. The sentence also does not say that the full order-9 type (2, 2) root group is excluded only by Theorem 1.1 of this paper, not by [B-coll, §7.2]. Fix: "this leaves the order-3 subgroups of all three types (2, 1, 1), (2, 2), (3, 1) open; the full order-9 root group of type (2, 2) is excluded by Theorem 1.1."

**F2 (minor) — §9, item 4.** "The values in Table 1 for q ∈ {121, 125, 169} are open" contradicts Table 1 and §11 ("The values of x in Table 1 are those left open"). Table 1 also has rows q = 625 and q = 841, equally undecided. Fix: write q ∈ {121, 125, 169, 625, 841}, or say why two rows are omitted.

**F3 (minor) — Abstract; §11.** Two novelty-scoping slips.
- The abstract says "We deduce that … types (2, 1, 1) and (2, 2) stabilise only trivial classes, … type (3, 1) force x = (q² + 1)/2 … so no unipotent radical …" with no attribution. The (2, 1, 1) and (3, 1) cases are EXISTS-FULL rows ([B-coll, Theorem 4.1, Remark 4.4]). The parabolic conclusion follows from the elation case alone, so the "so" after the (3, 1)/(4) clauses is a non sequitur. §1.2, §1.5 and Remark 6.2 get this right; the abstract does not. Fix: attribute the elation and (3, 1) cases to [B-coll] in the abstract and attach the parabolic/Sylow clause to the elation case.
- §11 lists "Corollary 1.2" among the NONE-FOUND rows, two sentences after saying its parabolic and Sylow conclusions are "immediate deductions from the prior elation exclusion". Its first clause (no full E(C, H)) is literally [B-coll, Theorem 4.1]. Fix: "the type (2, 2) clause of Corollary 1.2".
- The prose enumerates fewer than ten items in each of the "Ten rows EXISTS-PARTIAL" and NONE-FOUND groups. Either list the rows one by one or say they are grouped.

**F4 (minor) — §1.4, §7, §10.3.** "No result is labelled *solver proof*: the local test is exact integer arithmetic" understates the solver's role. For type (2, 2), basic and coupled, and for type (4) coupled, non-survival is a CP-SAT INFEASIBLE verdict. So "10 of 3357", "10 survivors at q = 243" and the "whole list" claim of Remark 7.3 rest on uncertified solver infeasibility. The paper does not say that every such call ran without a time limit and returned FEASIBLE or INFEASIBLE, never UNKNOWN. Fix: state the statuses and limits, and label the (2, 2) and (4)-coupled columns as solver-decided, or add a sentence to that effect in §1.4 and Table 2's caption.

**F5 (minor) — §7, "The predicate actually evaluated … is the one in the shipped scripts … the prose above is a summary of it".** With this sentence, "Every condition is necessary" cannot be checked from the paper. Three parts of the predicate are not specified:
- type (4) coupled is only "the modulo-$p^{f}$ and bound conditions checked by `test_4c`";
- the threshold in "enumerated exactly when the range is small and bounded otherwise" is not given;
- the ranges lo, hi of the m > 7 relaxation are not defined.

The abstract and §1.3 quote survivor counts as results about classes. Fix: give the full predicate, including test_4c, the thresholds and lo/hi, with a one-line necessity argument per condition. Otherwise state in Computational result 7.1 that the counts are for the scripted predicate, whose necessity is asserted, not proved, in the paper.

**F6 (minor) — proof of Theorem 1.1, type (4).** "The rest of that proof is arithmetic in q and gives …" delegates the only derivation of a claim advertised as new to a proof in [B-coll] stated for q prime. I re-derived it and it is correct for odd prime powers:
- take c = χ(ℓ) = 0 by complementation, so x = qy;
- u = 0 gives (y − q)² + D² = q² with |D| ≤ y, hence x ∈ {0, q²};
- u = q with w = q + 1 − y gives (q + w)² + D² = q(3q + 2);
- |D| ≤ w comes from max(s, n) − u ≤ q², and 2 ≤ w ≤ q from non-triviality.

Fix: print these lines, and say which bound gives |D| ≤ w.

**F7 (minor) — §10.1 against the records.** The pin is not stated in the paper ("at a pinned toolchain"), although the records hold it: commit 9c739ed…, Lean v4.25.0. §10.1 reports only the clean rows (gate PASS, six tamper rejections, axioms). The records also show satisfiability of hypotheses unresolved for 7 of 27 statements, 2 statements with no hypotheses, and 1 surviving conclusion mutation (`fixed_pencil_outside_arith`, the Lemma 6.1 outside core). Since the Lean items are conditional finite-sum statements, unresolved satisfiability bears directly on vacuity. Fix: print the pin and these rows, name the 7 statements, and say for each why the hypotheses are jointly satisfiable (e.g. instantiated by the stored classes).

**F8 (minor) — §1.4, §7 Checks, §10.2, Data and code.** Inventory mismatches.
- §1.4 says "the four stored-class identity checks", but §10.2 lists three stored-class scripts, (a)–(c), plus the symbolic one, (d). Say "three scripts on four stored classes" or name the fourth.
- §1.4 lists "the type-(4) enumeration" as re-run, but §10.2 has no item or script name for it. Table 1 is only covered implicitly by (f).
- The §7 Checks paragraph is labelled *reproduced computation* and reports runs for q ∈ {5, 7, 11, 13} and for type (4), f = h, q ∈ {121, 125}. §10.2(e) covers only "every individual test for which Table 2 prints a count". Add these runs to §10.2 or relabel them.
- "Data and code" names only three scripts and "the logs from which Tables 1 and 2 … were generated". §10.2 says the authoritative logs are in `checks/repro/` and that two shipped logs contain superseded rows. Align the paragraph with §10.2 and list `mktables.py`, `pattern22.py` and the identity scripts.

**F9 (minor) — §10.2(d) against Remark 4.2.** §10.2(d) says "the elimination simplifies to 0 (one of the two sign forms; the other is nonzero)". Remark 4.2 says without qualification "the symbolic elimination simplifies to zero". The "two sign forms" are never defined. Fix: say which form is the identity of Theorem 4.1 and why the other is expected to be nonzero, or delete the parenthesis.

**F10 (minor) — label accuracy, §1.4 and §10.3.**
- (i) The row "Theorem 1.1 (2, 2): … using Lean Lemma 5.1" should note that for p = 3 Lemma 5.1 is prose. The same applies to every p = 3 row of Table 2.
- (ii) The header of Proposition 3.4 says "Lean: finite-sum algebra" without "incidence sums as hypotheses", unlike Proposition 3.2 and the table.
- (iii) Theorem 4.1 is described as "the polynomial elimination from the two sum decompositions". The proof also uses Lemma 2.2's sums of squares, Σ_{Q∈H} k_Q² = n_H(n_H + q), Proposition 2.1(c), (d) at C, and the flag formula. State whether these are hypotheses of the Lean statement.
- (iv) §1.4 says "the two global second moments are hypotheses". The hypotheses are one first and one second moment, as Lemma 2.2's proof says.
- (v) Remarks 3.3 and 4.2 are labelled *reproduced computation* but contain prose claims: the flag inequality and the negativity range (q + 3)/2 ≤ x ≤ q² − (q + 1)/2. I checked the range; label it prose.

**F11 (minor) — header, §1.4, §7, §10.2, §11: revision residue and wording.**
- The header reads "Draft v1 … Rebuilt in the house format from Draft v0.2" on a text described as final.
- The header and §1.4 say "re-run independently". §10.2 correctly says "a fresh execution of the same scripts, not an independent re-implementation". Use the §10.2 wording everywhere.
- "identical to the shipped `tab_*.tex` files" refers to a LaTeX artefact. Say that the Markdown tables printed here were compared.
- "the range checks added above" is revision-history language.
- §10.2(h) says the trials "returned UNKNOWN within their limits", but the times are 302 s and 182 s against limits of 300 s and 180 s. Write "at their limits".
- §11 says "the published [B-coll] revision", while the reference list says "preprint".

**F12 (informational) — §7 test range and filter.** The test runs over 3 ≤ x ≤ q² − 2 and uses a filter that the paper says is weaker than [GM14]. For odd q it is the [GM14] congruence modulo (q + 1)/2 only. Survivor lists therefore contain parameters already excluded by [Me10]: 5, 6, 7 and their complements 75, 76, 77 in the q = 9 elation list. Say so next to Computational result 8.1 and Table 2, or intersect with [Me10] and the full [GM14] congruence.

**F13 (informational) — Table 2, q = 243; §7 Checks.** "the coupled survivors are among the basic ones" cannot have been checked where the basic test is n.c. (q = 243; q = 81, $p^{f}$ = 9 is the reverse case). State that the coupled predicate includes the basic conditions, so the q = 243 lists are not weaker than a basic run.

**F14 (informational) — notation and duplication.**
- The proof of Lemma 2.3 writes "S = mq + r", reusing q.
- u is p(P, π) in Theorem 5.3 and Lemma 6.1 but a point of ℓ₀ in Corollary 5.5(b) and the type (2, 2) proof ("p(u, Π_u) = (q + 1)/2 … u = (q + 1)/2").
- a, b are potential constants, field elements (§5), and GF(p) elements (Remark 6.2).
- A, B, C, D in Remark 7.3 clash with the subgroup A, with B of Proposition 3.4, with the centre C, and with D of Theorem 1.1.
- τ and σ are counts in the proof of Theorem 4.1 and a Jordan type and a plane elsewhere.
- W is a single spread in the §7 relaxation and the total defect in Theorem 4.1.
- "l" and "ℓ" are mixed in displays.
- The proof of Lemma 5.1 gives the T − T²/2 argument three times, and §7 states the m ≤ 7 enumeration twice.

**F15 (informational) — §11 coverage limits; §9 item 2; §7 Checks.** The limits paragraph is honest. It admits the construction papers were read only through the survey and abstracts. Consequently the regression claim that (q² + 1)/2 "must survive" and open problem 2 (elations for h ≥ 2) were not checked against the stabilisers described in [CP19], [FMX15], [DDMR16], [FMRXZ21]. Say this explicitly at those two places.

Checked: (A) I recomputed by hand and found no error in the following.
- Proposition 2.1(a)–(d), and (e) on the star example; Lemma 2.2; Lemma 2.3.
- Propositions 3.2 and 3.4 (algebra, and on trivial classes).
- Theorem 4.1: equivalence of the two forms coefficient by coefficient, and three flag types of the star class.
- Lemma 5.1; Theorems 5.3 and 5.4.
- Corollary 5.5: invariant subspaces for all four types in Jordan bases.
- Lemma 6.1, both branches, including q = 3 with h′ = q.
- Theorem 1.1 and Corollary 1.2.
- Table 1: every value, completeness, and all nine "none" cases.
- The "adm." column of Table 2 for all six q.
- Every survivor list: counts 17, 18, 10, 10, 117, 69, 51, 45, 25; closure under complement; presence of (q² + 1)/2.
- Remark 7.3's closed forms for q = 27, 81, 243.
- The orbit count 2494 and the triple and flag counts.

(B) The interpretation gap is stated in §1.4 and not hidden; issues only as in F7 and F10. (C) Trials are reported as UNKNOWN and not used as evidence. (D) Every cross-reference resolves, there are no duplicate numbers, and Table 2 agrees with the text and the lists; issues only as in F2 and F8.