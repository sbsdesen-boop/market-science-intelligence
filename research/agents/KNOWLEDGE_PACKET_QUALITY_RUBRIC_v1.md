# Knowledge Packet Quality Rubric v1

**Applies to:** MSI knowledge packets, including packets 037–039.
**Status:** Review standard; not a certification of any existing packet.

Score each dimension as `PASS`, `PARTIAL`, `FAIL`, or `NOT_TESTED`. Record evidence and a falsifier or disconfirming check. Do not average scores into a single quality score.

## 1. Source accuracy
- Bibliographic identity, authorship, title, version/date and source location are correct.
- Claims attributed to the source are traceable to specific passages, sections, equations, tables or pages.
- Distinguish what the source proves from interpretation added by the packet.
- Record source access, rights/terms status, hash provenance and whether the binary was actually re-hashed.
- Falsifier: a material source claim cannot be located or contradicts the source.

## 2. Scientific contribution
- State the source's actual mathematical/scientific contribution and assumptions.
- Identify boundary conditions, domain restrictions, limitations and unresolved questions.
- Separate theorem/result from intuition, analogy and speculation.
- Falsifier: the claimed contribution fails under the source's stated assumptions or is materially overstated.

## 3. Market transferability
- Label every market mapping as analogy or hypothesis unless independently established.
- Specify the proposed market object, mechanism and assumptions required for transfer.
- Explain why the source's mathematical structure may not hold in market data.
- Include at least one concrete falsifier for every proposed transfer.
- No market transfer is accepted merely because the source mathematics is rigorous.

## 4. Empirical observability
- Define measurable variables, units, sampling frequency, timestamps and provenance needed to observe the proposed mechanism.
- Specify feasible nulls, matched controls, out-of-sample design and confounders before testing.
- State data-rights and access gates before acquisition.
- A measurement plan is not evidence that measurement or testing occurred.
- Falsifier: the proposed mechanism cannot be operationalized or distinguished from reasonable nulls.

## Independence rule
The packet author cannot be its sole independent validator. Multiple role labels or sequential passes within one assistant session do not constitute independent review. If a different reviewer and reproducible evidence are unavailable, record `NOT_TESTED` and keep the validation gate open.

## Evidence labels
- **Verified finding:** directly supported by inspected source or reproducible evidence.
- **Research hypothesis:** plausible but untested transfer or mechanism.
- **Unverified / missing:** evidence, access, independent review or operational definition is absent.

No packet review under this rubric authorizes historical market-data retrieval, backtesting, paid access, trading, or changes to OKX CryptoScalp Pro.
