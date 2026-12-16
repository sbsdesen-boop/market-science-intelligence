# QNA reproduction task plan v0.1

**Date:** 2026-12-16  
**Project:** Market Science Intelligence / Momentum Radar  
**Source:** Gonçalves (2015), arXiv:1508.06586v1  
**Task status:** ACTIVE — mathematical operator milestone passed; synthetic replication queued.

## Objective

Reproduce the source's local QNA operator and then test whether the paper's synthetic results are reproducible across independent initializations. Do not assume that reproducing a synthetic distribution implies predictive value in crypto markets.

## Milestone M0 — source and implementation contract

- Source identity/version: arXiv:1508.06586v1, 26 Aug 2015.
- Exact source sections: local network construction, Eqs. (46)–(73), Tables 1–2; return construction Eqs. (76)–(82); simulations and reported results pp. 27–34.
- Basis order fixed as lexicographic 000 through 111.
- Table 1 interpreted as matrix columns = input basis states, rows = output states.
- Table 2 interpreted as output amplitude = sum of two weighted input amplitudes.
- No market-data inputs or crypto interpretation in this milestone.

## Milestone M1 — eight-state operator and invariants

**Acceptance criteria**
1. All eight Table 1 input states have exactly the two source-listed output terms.
2. All eight Table 2 equations are separately represented.
3. Table 1 and Table 2 implementations agree on each basis vector.
4. The constructed 8×8 matrix satisfies U†U=I and UU†=I.
5. Norm is preserved for normalized complex states.
6. Tests are deterministic and record the tested angles, seeds, tolerances and count.

**Result:** PASS. 17 pytest tests passed; 8/8 basis transitions checked; six phi values checked for unitarity; 2,000 normalized random-state applications checked for norm preservation and Table1/Table2 equivalence.

## Milestone M2 — derive operator from gates

Independently implement L1,L2,L3 from Eqs. (46)–(71), compose L3 L2 L1, and compare the resulting matrix entry-by-entry with the Table 1 operator. This is a separate derivation check, not another transcription of Table 1.

## Milestone M3 — synthetic simulation and paper replication

Before running, record exact algorithmic choices for:
- random U(2) initial gate sampling (paper says uniform over U(2)); clarify Haar-uniform sampling and seed handling;
- N+1 component counts and the distinct volatility/polarization component;
- return eigenvalues from Eqs. (78)–(80), with lambda, v0, v1 and unit conventions;
- fixed phi versus stochastic phi_k(t) from Eqs. (90)–(95);
- sample length, transient removal and exact plotted/statistical outputs;
- Fisher excess kurtosis and Jarque–Bera implementation conventions.

Replication matrix:
- Figure 1 and Figure 2: 20 components, fixed sin²(phi)=0.6, v0=0.7 and 0.9, lambda=1000, 2,100 steps with first 100 removed for 2,000 plotted observations.
- Table 3: 20 components, lambda=1000, 5,100 steps with first 100 removed, grid v0 in {0.4,...,0.9}, sin²(phi) in {0.4,0.5,0.6}.
- Table 4: 20 components, sin²(phi)=0.6, lambda=1000, v0 in {0.85,...,0.90}, 5,100 steps, first 100 removed.
- Table 5: 20 components, v0=0.87, lambda=1000, sin²(phi) in {0.1,...,0.9}, 5,100 steps, first 100 removed.
- Table 6: 20 components, lambda=1000, beta in {0.01,2}, v0 in {0.86,...,0.90}, 5,100 steps, first 100 removed.
- Table 7: v0=0.88, lambda=1000, beta in {0.01,2}, component count N+1 in {10,20,30,40,50}, 5,100 steps, first 100 removed.
- Figure 3: 80 components, beta=2, v0=0.9, lambda=1000, 4,100 steps with first 100 removed for 4,000 observations.

Run a preregistered seed set with multiple independent seeds for each configuration. Preserve every seed's output and report median, dispersion, quantiles and the fraction of seeds reproducing the qualitative pattern. Do not select the seed that best matches a published result. First reproduce the paper's single-run setup as closely as the text permits; then quantify seed sensitivity. Missing implementation details must be logged rather than silently guessed.

## Milestone M4 — real-market experiment preregistration (blocked until M3)

Do not begin real-market fitting until synthetic reproduction and the independent derivation gate pass.

The preregistration must freeze:
- universe and survivorship policy; venue, spot/derivatives and quote pair;
- raw source, rights status, UTC event-time and ingest-time semantics, retrieval logs and immutable raw hashes;
- bar interval, forecast cutoffs, lookback windows, target definitions and horizons;
- QNA observable features and market mapping, with latent n2-like state explicitly distinguished from directly observed inputs;
- chronological train/validation/test periods and a final untouched out-of-sample period;
- estimation windows and parameter-fitting protocol, including how QNA parameters are estimated without look-ahead;
- matched information sets and forecast origins for all models;
- identical targets/horizons for QNA, GARCH-family volatility model, Student-t distributional baseline, and Markov/regime-switching baseline;
- naive/historical-volatility/quantile baselines as minimum reference models;
- metrics: log score/CRPS where appropriate, volatility forecast loss, tail-event calibration, Brier score, reliability, false alarms, missed events, lead time and regime stability;
- multiple-testing controls, uncertainty intervals, missing-data rules and rejection criteria;
- explicit statement that this is research only, not a trading signal or live execution.

No thresholds, market mappings or numeric probabilities are accepted by this task plan. All remain to be pre-registered after M3.
