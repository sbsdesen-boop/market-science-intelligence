# QNA mathematical reproduction prototype

**Source:** Carlos Pedro Gonçalves, *Financial Market Modeling with Quantum Neural Networks*, arXiv:1508.06586v1 (2015), especially pp. 22–25, Tables 1–2.  
**Status:** local operator transcription and algebraic tests pass; full synthetic replication not yet run.

## Current implementation

- src/qna_local.py transcribes Table 1 as an 8-state operator and Table 2 as the eight explicit amplitude-update equations.
- Basis ordering is lexicographic: 000,001,...,111.
- tests/test_qna_local.py checks all eight basis-state transitions, equality of Table 1 and Table 2 implementations, unitarity, and norm preservation for normalized random complex states.
- Numerical tests use six fixed rotation angles and 500 normalized random states at each of four non-boundary angles.

## Run

~~~bash
python -m pip install numpy pytest
pytest -q
~~~

## Current test result

17 tests passed. The tested matrix satisfies both U†U=I and UU†=I at the tested angles, with numerical tolerance 10^-12. The direct Table 1 transition implementation and the Table 2 output-amplitude implementation agree for all eight computational basis states and all tested angles.

## Important scope limits

This is a local three-qubit component only. It is not yet the full N+1-component QNA market simulator. No random initial-state preparation, return-path simulation, Figures 1–3, Tables 3–7, crypto-market data, GARCH/Student-t/Markov comparison, forecast or trading signal is implemented here. The full paper's initialization and financial-return construction must be transcribed and tested before claiming a figure/table reproduction.

## Next gates

1. Independently verify the local operator against the paper's construction L_Net=L3 L2 L1, not just the two printed tables.
2. Reproduce the paper's random U(2)-gate initialization and the return observable exactly, including component count and transient handling.
3. Reproduce Figures 1–3 and Tables 3–7 over multiple recorded random seeds; report distributions across seeds rather than tuning to a single published cell.
4. Only after synthetic reproduction, freeze a point-in-time crypto data contract and pre-register an equal-information, equal-horizon comparison against GARCH, Student-t and Markov/regime-switching baselines.
