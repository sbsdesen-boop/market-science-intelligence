# QNA mathematical reproduction prototype

**Source:** Carlos Pedro Gonçalves, *Financial Market Modeling with Quantum Neural Networks*, arXiv:1508.06586v1 (2015), especially pp. 22–25, Tables 1–2 and Eqs. (52)–(73).  
**Status:** local operator transcription, independent gate derivation and algebraic tests pass; full synthetic replication not yet run.

## Current implementation

- src/qna_local.py implements Table 1, Table 2, and the independently composed gates L1, L2 and L3.
- Basis ordering is lexicographic: 000,001,...,111.
- Tests cover all eight basis-state transitions, Table 1/Table 2 equivalence, L3 L2 L1/Table 1 matrix equivalence, individual and composite unitarity, and norm preservation for normalized random complex states.

## Run

~~~bash
python -m pip install numpy pytest
pytest -q
~~~

## Current test result

19 tests passed. The composed L3 L2 L1 matrix agrees entry-by-entry with the Table 1 matrix for six tested phi values. Each of L1, L2 and L3 passes its own unitarity check. The complete operator satisfies U†U=I and UU†=I; 2,000 normalized random-state applications preserved norm to numerical tolerance 10^-12.

## Important scope limits

This is a local three-qubit component only. It is not yet the full N+1-component QNA market simulator. No random initial-state preparation, return-path simulation, Figures 1–3, Tables 3–7, crypto-market data, GARCH/Student-t/Markov comparison, forecast or trading signal is implemented here.

## Next gates

1. Reconstruct the paper's random U(2)-gate initialization and return observable exactly, including component count and transient handling.
2. Reproduce Figures 1–3 and Tables 3–7 over multiple recorded random seeds; report distributions across seeds rather than tuning to a single published cell.
3. Only after synthetic reproduction, freeze a point-in-time crypto data contract and pre-register an equal-information, equal-horizon comparison against GARCH, Student-t and Markov/regime-switching baselines.
