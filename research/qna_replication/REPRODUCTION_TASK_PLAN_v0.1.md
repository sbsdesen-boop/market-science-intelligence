# QNA reproduction task plan v0.1

**Date:** 2026-12-16  
**Project:** Market Science Intelligence / Momentum Radar  
**Source:** Gonçalves (2015), arXiv:1508.06586v1  
**Task status:** M1 PASS; M2 PASS; M3 PRELIMINARY QUALITATIVE PASS / EXACT NUMERICAL REPRODUCTION PARTIAL; M4 BLOCKED.

## Objective
Reproduce the source's local QNA operator and test whether its synthetic results persist across independent initializations. Synthetic replication does not establish predictive value in crypto markets.

## M0 — source and implementation contract
- Source identity/version: arXiv:1508.06586v1, 26 Aug 2015.
- Sections: local network construction, Eqs. (46)–(73), Tables 1–2; return construction Eqs. (76)–(82); simulations pp. 27–34.
- Basis order: lexicographic 000 through 111.
- Table 1 matrix columns are input states; rows are output states.
- Table 2 maps each output amplitude to two weighted input amplitudes.
- No market-data inputs or crypto interpretation.

## M1 — eight-state operator and invariants
**PASS.** All eight Table 1 transitions and Table 2 equations represented; implementations agree; U†U=I and UU†=I; normalized complex states preserve norm. Initial milestone: 17 tests.

## M2 — independent gate derivation
**PASS.** L1/L2/L3 separately implemented from Eqs. (52)–(53), (62)–(63), (69)–(70). L3 L2 L1 agrees entry-by-entry with Table 1 for six phi values; each gate is unitary. Total local suite at that stage: 19 tests.

## M3 — synthetic simulation and paper replication
**Implementation:** `src/qna_simulator.py`; tests in `tests/test_qna_simulator.py`; interim report in `M3_SYNTHETIC_REPLICATION_NOTE_v0.1.md`.

Source ambiguities explicitly recorded:
1. The paper says random U(2) gates are applied to each neuron uniformly over U(2), but does not specify a sampling algorithm. Current convention: independent Haar U(2)|0> states using normalized iid complex Gaussian vectors.
2. Eq. (82) defines an expected-return observable and Born probabilities, but the text does not clearly say whether plotted returns are expected values or sampled eigenvalue realizations. Both modes implemented. Sampled mode is primary for qualitative figure/table comparison; this remains an interpretation, not source-confirmed fact.
3. Exact random seeds and statistical software conventions are not reported. Fisher excess kurtosis uses SciPy Fisher=True, bias=True; JB uses SciPy defaults.

Replication settings preserved:
- Figures 1/2: 20 components, sin²φ=.6, v0=.7/.9, λ=1000, 2100 steps, first 100 removed.
- Table 3: 20 components, λ=1000, 5100 steps, first 100 removed; v0=.4… .9, sin²φ=.4/.5/.6.
- Table 4: 20 components, sin²φ=.6, λ=1000, v0=.85… .90, 5100 steps, first 100 removed.
- Table 5: 20 components, v0=.87, λ=1000, sin²φ=.1… .9, 5100 steps, first 100 removed.
- Table 6: 20 components, λ=1000, β=.01/2, v0=.86… .90, 5100 steps, first 100 removed.
- Table 7: v0=.88, λ=1000, β=.01/2, N+1=10/20/30/40/50, 5100 steps, first 100 removed.
- Figure 3: 80 components, β=2, v0=.9, λ=1000, 4100 steps, first 100 removed.

**Preliminary results:** 4 simulator tests pass. Figures 1–3 regenerated with seed 20261216. Multi-seed experiments reproduce broad qualitative patterns:
- Table 3, five seeds/cell: median excess kurtosis is very high for v0=.4–.6, declines around .7–.8, and is near -0.9 at .9.
- Table 4, v0=.87/sin²φ=.6, ten seeds: median excess kurtosis .339 (q10 .036, q90 .530; range -.157… .870); median JB p-value 2.40e-10 (q90 .0695). The paper's single-run .1746 / .0425 is within seed variability, not the median.
- Table 5, five seeds/cell: median kurtosis across sin²φ=.1… .9: .126, .208, .226, .227, .134, .305, .328, .232, .322.
- Table 6, five seeds/cell: median kurtosis declines with v0 for both β=.01 and β=2, broadly matching the reported transition.
- Table 7, five seeds/cell: median kurtosis rises with component count for both β values; N+1=50 medians 6.675 (β=.01) and 7.540 (β=2), lower than the paper's single-run examples but qualitatively consistent.

**Status:** preliminary qualitative PASS; exact numerical reproduction PARTIAL. Do not claim exact reproduction. The source itself warns that Gaussian approximation is not robust across simulations.

## M4 — real-market experiment preregistration (BLOCKED)
Do not begin real-market fitting until M3's ambiguity audit and a separate red-team review are complete. Then freeze universe/survivorship, venue/market type, UTC timestamps, raw hashes, bar interval, targets/horizons, point-in-time features, chronological/OOS split, matched information sets, baselines (QNA/GARCH/Student-t/Markov plus naive references), proper scores, calibration, uncertainty and rejection criteria.

No live trading, automatic orders, paid services/API spend, or OKX bot changes. No thresholds, market mappings or numeric probabilities accepted yet.
