# QNA reproduction task plan v0.1

**Date:** 2026-12-16  
**Project:** Market Science Intelligence / Momentum Radar  
**Source:** Gonçalves (2015), arXiv:1508.06586v1  
**Task status:** ACTIVE — local operator and independent gate-composition checks passed; synthetic replication queued.

## Objective

Reproduce the source's local QNA operator and then test whether the paper's synthetic results are reproducible across independent initializations. Do not assume that reproducing a synthetic distribution implies predictive value in crypto markets.

## M0 — source and implementation contract

- Source identity/version: arXiv:1508.06586v1, 26 Aug 2015.
- Exact source sections: local network construction, Eqs. (46)–(73), Tables 1–2; return construction Eqs. (76)–(82); simulations and reported results pp. 27–34.
- Basis order fixed as lexicographic 000 through 111.
- Table 1 matrix columns are input basis states, rows are output states.
- Table 2 maps each output amplitude to two weighted input amplitudes.
- No market-data inputs or crypto interpretation in this milestone.

## M1 — eight-state operator and invariants

Acceptance criteria: all eight Table 1 transitions and all eight Table 2 equations represented; the two implementations agree; the 8×8 matrix satisfies U†U=I and UU†=I; normalized complex states preserve norm; tests are deterministic.

**Result: PASS.** 17 tests in the initial milestone; 8/8 basis transitions; six phi values for unitarity; 2,000 normalized random-state applications (four angles × 500 states; seed 20261216).

## M2 — independent gate derivation

The gates are now separately implemented from Eqs. (52)–(53), (62)–(63), and (69)–(70). Their composition is L3 L2 L1, as in Eq. (71).

**Acceptance criteria:** each gate is unitary; the composed 8×8 matrix agrees entry-by-entry with the Table 1 matrix for the tested phi values.

**Result: PASS.** L3 L2 L1 matches Table 1 at six phi values; each gate separately passes its unitarity check. The full suite now reports 19 passing tests.

## M3 — synthetic simulation and paper replication

Before running, record exact algorithmic choices for:
- random U(2) initial gate sampling (paper says uniform over U(2)); clarify Haar-uniform sampling and seed handling;
- N+1 component counts and the distinct volatility/polarization component;
- return eigenvalues from Eqs. (78)–(80), with lambda, v0, v1 and unit conventions;
- fixed phi versus stochastic phi_k(t) from Eqs. (90)–(95);
- sample length, transient removal and exact plotted/statistical outputs;
- Fisher excess kurtosis and Jarque–Bera implementation conventions.

Replication matrix:
- Figure 1 and Figure 2: 20 components, fixed sin²(phi)=0.6, v0=0.7 and 0.9, lambda=1000, 2,100 steps with first 100 removed for 2,000 plotted observations.
- Table 3: 20 components, lambda=1000, 5,100 steps with first 100 removed; v0 in {0.4,...,0.9}, sin²(phi) in {0.4,0.5,0.6}.
- Table 4: 20 components, sin²(phi)=0.6, lambda=1000, v0 in {0.85,...,0.90}, 5,100 steps, first 100 removed.
- Table 5: 20 components, v0=0.87, lambda=1000, sin²(phi) in {0.1,...,0.9}, 5,100 steps, first 100 removed.
- Table 6: 20 components, lambda=1000, beta in {0.01,2}, v0 in {0.86,...,0.90}, 5,100 steps, first 100 removed.
- Table 7: v0=0.88, lambda=1000, beta in {0.01,2}, component count N+1 in {10,20,30,40,50}, 5,100 steps, first 100 removed.
- Figure 3: 80 components, beta=2, v0=0.9, lambda=1000, 4,100 steps with first 100 removed for 4,000 observations.

Use multiple preregistered independent seeds per configuration. Preserve each seed's output and report median, dispersion, quantiles and fraction of seeds reproducing qualitative patterns. Do not select the seed that best matches a published result. Missing implementation details must be logged rather than silently guessed.

## M4 — real-market experiment preregistration (blocked until M3)

Do not begin real-market fitting until synthetic reproduction and the independent derivation gate pass.

The preregistration must freeze:
- universe and survivorship policy; venue, spot/derivatives and quote pair;
- raw source, rights status, UTC event-time and ingest-time semantics, retrieval logs and immutable raw hashes;
- bar interval, forecast cutoffs, lookback windows, target definitions and horizons;
- QNA observable features and market mapping, with latent n2-like state distinguished from directly observed inputs;
- chronological train/validation/test periods and a final untouched out-of-sample period;
- estimation windows and parameter-fitting protocol, including no-look-ahead constraints;
- matched information sets and forecast origins for all models;
- identical targets/horizons for QNA, GARCH-family volatility model, Student-t distributional baseline and Markov/regime-switching baseline;
- naive/historical-volatility/quantile baselines as minimum references;
- metrics: log score/CRPS where appropriate, volatility forecast loss, tail-event calibration, Brier score, reliability, false alarms, missed events, lead time and regime stability;
- multiple-testing controls, uncertainty intervals, missing-data rules and rejection criteria;
- explicit research-only boundary: no trading signal or live execution.

No thresholds, market mappings or numeric probabilities are accepted yet. All remain to be preregistered after M3.
