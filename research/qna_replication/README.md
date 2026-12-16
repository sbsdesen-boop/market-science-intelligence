# QNA mathematical and synthetic replication prototype

**Source:** Carlos Pedro Gonçalves, *Financial Market Modeling with Quantum Neural Networks*, arXiv:1508.06586v1 (2015).
**Status:** local operator and gate derivation PASS; synthetic replication reproduces broad qualitative effects, while exact numerical replication remains PARTIAL due to source ambiguities.

## Components
- `src/qna_local.py`: Table 1, Table 2 and independent L1/L2/L3 gate composition.
- `src/qna_simulator.py`: N+1 local-component synthetic QNA simulator, return observable, fixed and noisy gates, sampled and expected-return output modes.
- `tests/test_qna_local.py`, `tests/test_qna_simulator.py`: algebraic and simulator checks.
- `M3_SYNTHETIC_REPLICATION_NOTE_v0.1.md`: assumptions, multi-seed results and limits.
- `REPRODUCTION_TASK_PLAN_v0.1.md`: full figure/table grid and next gates.

## Run
```bash
python -m pip install numpy scipy pytest
pytest -q
```
The local suite currently contains 23 tests across the local operator and simulator. The M3 simulator test subset has 4 tests.

## Synthetic simulator contract
- Local basis: 000…111; Table 2 update is applied at every trading round.
- Volatility eigenvalues: v0 and v1=2-v0; polarization eigenvalues: -1/+1; aggregate return eigenvalue is the product divided by lambda.
- Initial local state: independent Haar U(2)|0> pure state for each of the three neurons. The paper does not specify a Haar sampling algorithm; this is an explicit, documented convention.
- Two return extraction modes are available: `sampled` (Born-sampled eigenvalue realizations) and `expectation` (Eq. 82 expectation). The paper does not clearly identify which was used for its plotted sample path. Sampled mode is the primary qualitative-replication interpretation because it reproduces the scale and jump/tail morphology more closely.
- Fixed phi and stochastic phi_k(t) from Eqs. 92–95 are supported.
- Fisher excess kurtosis and Jarque–Bera are computed with SciPy conventions; the paper does not identify exact software flags.

## M3 preliminary result
Broad qualitative patterns in Tables 3–7 are reproduced across multiple seeds: heavy tails at low v0, suppression near v0=.9 for 20 components, and increasing tail risk with component count in noisy-gate runs. Figures 1–3 regenerated. Exact numeric matching is not established; see the M3 note for seed distributions and limitations.

## Scope boundary
No real-market data, crypto fitting, forecasts, GARCH/Student-t/Markov comparison, trading signal, or live execution has been performed. M4 real-market preregistration remains blocked pending the full reproduction audit and red-team review. No OKX bot files, thresholds, CSVs or state files were changed.
