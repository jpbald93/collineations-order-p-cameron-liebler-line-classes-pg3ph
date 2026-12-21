# Layer 13 — blind re-formalisation (timeboxed to the formalised core)

Run on 2026-12-21 (17:06–17:08Z).

## Stage 1 — blind text and leak check

`layer13/blind_extract.txt` (891 words) states the finite-sum and arithmetic items that the Lean module formalises:
Lemma 2.2 (both variables), Lemma 2.3(i)–(v), Propositions 3.2 (both equations) and 3.4 (both identities), Theorem 4.1
(elimination), Theorem 5.3(a) (orbit-sum divisibility and congruences), Corollary 5.5 arithmetic (i)–(ii), Lemma 5.1
(invariant subspaces), and Lemma 6.1 arithmetic (outside and mixed branches), with every Lean name, label and
formalisation sentence removed. `AFM/tools/blind_leakcheck.py` against the Lean tree reports only two hit classes,
`delta` and `spread`, the ordinary mathematical terms defined in the blind text itself (the same accepted overlap
as the one-letter terms of PaperCLPG3Q); no Lean identifier, toolchain word or URL appears.

## Stage 2 — blind writer

Writer: **gemini-4-argon** (genspark-gemini-proxy, `generateContent`, thinking budget 8192), not the author; given
only the extract and told to read nothing else. It had not seen the paper before writing (the blind run at
17:06–17:08Z preceded the first review dispatch at 17:35Z); it later served as one of the reviewers
(rounds 1–10), which does not affect this blind text. Prompt
`layer13/prompt_blind_argon.txt`; raw reply `reviews/BLIND_RESTATEMENT_ARGON.md`; timing `layer13/argon_times.txt`
(61 s, 8 227 chars). The Lean block, `records/PaperOrderPCollBlind.lean`, has 19 statements `blind_1`–`blind_19` in
the requested order, each `:= by sorry`, and type-checks on the compute host with `lake env lean`: exit 0, 19
`declaration uses sorry` warnings, 0 errors.

## Stage 3 — pairing

| blind | item | real declarations |
|---|---|---|
| blind_1, blind_2 | Lemma 2.2 with b / a | `moment_k`, `moment_t` |
| blind_3 | Lemma 2.3(i) | `spread_ge` |
| blind_4 | Lemma 2.3(ii) | `spread_eq_iff` |
| blind_5 | Lemma 2.3(iii) | `spread_parity` |
| blind_6 | Lemma 2.3(iv) | `spread_zero_of_card_one` |
| blind_7 | Lemma 2.3(v) | `spread_mod_two_of_odd` |
| blind_8, blind_9 | Proposition 3.2, two equations | `pencil_defect_identity_zero`, `pencil_defect_identity_one` |
| blind_10, blind_11 | Proposition 3.4, two identities | `pencil_sum_k`, `pencil_sum_t` |
| blind_12 | Theorem 4.1 elimination | `elation_defect_identity` |
| blind_13 | Theorem 5.3(a) orbit-sum clause | `dvd_of_orbit_sum` |
| blind_14 | Theorem 5.3(a) congruences | `padic_congruence` |
| blind_15 | Corollary 5.5 arithmetic (i) | `affine_elation_congruence` |
| blind_16 | Corollary 5.5 arithmetic (ii) | `regular_unipotent_congruence` |
| blind_17 | Lemma 5.1 | `invariant_subspaces_exp` (definition `expN` ↔ `expNilpotent`) |
| blind_18 | Lemma 6.1 outside branch | `fixed_pencil_outside_arith` |
| blind_19 | Lemma 6.1 mixed branch | `fixed_pencil_mixed_arith` |

## Stage 4 — comparison (by statement inspection; not a second compiled comparison file)

- blind_1–blind_2 match `moment_k`/`moment_t` after swapping the names `a`/`b`; same hypotheses and conclusion.
- blind_3–blind_4 carry `S` and `r` as variables with `S = Σ v` and `r = S % m`; definitionally the same formulas as
  `spread_ge`/`spread_eq_iff` after substitution; blind_5 writes the parity as a congruence in `ZMOD 2`, the Lean
  statement as an equality in `ZMod 2` (same content; general Mathlib lemma `ZMod.intCast_zmod_eq_iff`).
- blind_8–blind_11 match Propositions 3.2/3.4 with `spreadRat` for `delta` and the same hypotheses; the index types
  carry `DecidableEq` in the blind file, which is unused by the statements.
- blind_12 matches Theorem 4.1 with `N0` as an extra variable satisfying `N0 = q² + q + 1`; identical after substitution.
- blind_13–blind_16 match the congruence lemmas verbatim (variable names only).
- blind_17 matches Lemma 5.1 with its own `expNilpotent`; definitionally the same `1 + a•N + (a²/2)•N² + (a³/6)•N³`.
- blind_18–blind_19 match the two arithmetic cores verbatim (variable names only).

No mathematical difference was found in any of the 19 pairs. The blind writer states the `N0` parameter and `S`, `r`
as variables rather than expanded expressions; all are equivalent by unfolding/substitution. As in PaperCLPG3Q the
comparison is by statement inspection, not by a second compiled file; the interpretation gap is narrowed, not closed.

## Stage 5 — limits

Timeboxed to this extract. Lemma 5.1 is formalised at the level of an arbitrary field of characteristic not 2 or 3
(the paper's GF(q) is the case q odd with p ≥ 5 when N³ ≠ 0); the finite-sum lemmas do not include the incidence
derivation of their hypotheses.
