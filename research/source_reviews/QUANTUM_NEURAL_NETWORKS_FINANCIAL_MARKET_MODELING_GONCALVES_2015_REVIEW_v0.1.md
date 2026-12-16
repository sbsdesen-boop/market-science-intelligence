# Source review — Financial Market Modeling with Quantum Neural Networks (2015)

**Project:** Momentum Radar / Market Science Intelligence  
**Review date:** 2026-12-16  
**Source:** Carlos Pedro Gonçalves, Financial Market Modeling with Quantum Neural Networks, arXiv:1508.06586v1, submitted 26 Aug 2015 (40-page PDF; user's Library artifact: 1508.06586 önwmli .pdf).  
**Canonical source:** https://arxiv.org/abs/1508.06586  
**Inspection scope:** Full parsed PDF; equations and tables checked in particular: Eqs. (7)–(8), (35)–(38), (40)–(45), (46)–(71), Table 1, Eqs. (72)–(95), Tables 2–7, Figures 1–3, pp. 17–34.  
**Rights/terms:** Public arXiv access confirmed; specific reuse/licensing terms not assessed. This review paraphrases and references; it does not republish the paper.  
**Status:** SOURCE REVIEW COMPLETE; CRYPTO APPLICATION OPEN / HYPOTHESIS / NOT TESTED. No market-data model fit, forecast, OHLCV analysis, backtest, parameter optimization, or trading action was performed in this review.

## 1. Faithful account of the source

The paper proposes a Quantum Neural Automaton (QNA) as a synthetic financial-market model. It combines a Farmer-style market-impact relation with N binary volatility components and one binary market-polarization component. Each local component is represented by a three-neuron / three-qubit network with eight computational basis states.

- Neuron n1 represents new market conditions.
- Neuron n3 represents the current/updated component state (volatility state for volatility components; bearish/bullish state for the polarization component).
- Neuron n2 represents synchronization between n1 and n3 and selects between a follow-the-news/reinforcement rule and a contrarian/inhibitory rule.
- The local network operator is L_Net = L3 L2 L1 (Eq. 71); Table 1 gives its action on all eight basis states.
- The component state is updated by the amplitude transition table (Table 2). A local three-qubit state has eight complex amplitudes; splitting each amplitude into real and imaginary parts gives sixteen real dynamical variables.
- The financial return observable is multiplicative: N volatility factors times one polarization factor, divided by liquidity/market-depth parameter lambda (Eqs. 78–80). In the source, this is the logarithmic return defined earlier in Eq. (8), not an arbitrary raw price-change score.
- The global QNA state is written as a tensor product of local component states (Eqs. 74–75). This construction is not, by itself, evidence of entanglement between different lattice sites/components.

The paper's numerical results are synthetic simulations. It reports simulated return distributions, kurtosis and Jarque–Bera tests; it does not demonstrate a calibrated, out-of-sample forecast on a real financial or cryptocurrency dataset.

## 2. Equation 89 — exact interpretation and correction

The source defines A_k(s,t) and B_k(s,t) as the squared real and imaginary parts of the updated complex amplitude (Eqs. 35–37), and the basis-state probability as P_k[s,t] = A_k(s,t) + B_k(s,t) (Eq. 86).

Expanding the two squared expressions gives Eqs. (87)–(88), and their sum gives Eq. (89):

P_k[s,t] = P_k[s',t-Δt] sin²(phi) + P_k[s'',t-Δt] cos²(phi)
+ sqrt(B_k(s',t-Δt) A_k(s'',t-Δt)) sin(2phi)
- sqrt(A_k(s',t-Δt) B_k(s'',t-Δt)) sin(2phi).

**Important transcription correction:** the interference terms contain square roots. Omitting them changes the equation. The source's normalization condition is Eq. (85), sum_s A_k(s,t) + sum_s B_k(s,t) = 1, arising from the normalized amplitude evolution. Norm preservation is guaranteed by the complete unitary state transformation, not by the interference terms considered in isolation. The local update is linear in complex amplitudes; the probability-level map becomes nonlinear after taking squared moduli.

The interference terms can redistribute probability across basis states. This mathematical fact does not by itself prove heavy-tailed returns, volatility clustering, jumps, deterministic chaos, or predictive power in real markets. Those are separate empirical/model properties to measure.

## 3. QNA architecture and behavioral interpretation

The source's local three-neuron construction has eight basis states (000 through 111), not eight independent neurons. Its A/B representation has sixteen real state variables. The n2 firing state selects the adaptive rule in the paper's interpretation: n2 not firing means follow-the-news/reinforcement; n2 firing means contrarian/inhibitory.

The source also describes n1 and n3 as entangled within the local component, with aligned and non-aligned profiles. This is a property of the model's local state construction; it does not establish that real market participants literally use quantum computation, nor that entanglement alone causes market jumps. The paper's financial interpretation is a quantum-like computational analogy for adaptive expectations.

The user's interpretation of n1 as 'news' is a possible financial reading, but the paper's primary definition is broader: new market conditions. A crypto implementation must define n1 using point-in-time observable inputs rather than assigning a retrospective news label.

## 4. Parameter claims checked against the source tables

- **v0:** Table 3 shows strong sensitivity of simulated kurtosis to v0 and sin²(phi), with very large and non-monotonic values at lower v0; for 20 components, the reported excess kurtosis declines markedly as v0 approaches 0.9. Table 4 reports v0=0.87 with Fisher excess kurtosis 0.1746 and Jarque–Bera p=0.0425. This is not a conventional 5% non-rejection (0.0425 < 0.05); the paper's statement is that the null is not rejected at the 1% level for this simulation. The paper explicitly warns the Gaussian approximation is not robust across simulation paths.
- **phi:** Table 5 shows non-monotonic kurtosis across sin²(phi); the paper says the broad tail-risk pattern is more robust than a particular Gaussian fit. A fixed sin²(phi)=0.6 is the Figure 1/Table 4 example, not a demonstrated optimum.
- **beta/noisy gates:** Eqs. (92)–(95) define logistic noisy gates with z~N(0,1). Table 6 compares beta=0.01 and beta=2 and does not establish beta=2 as generally superior. The paper states noisy gates have a weaker effect on the tail transition than component count in the reported experiments.
- **component count:** Table 7 shows kurtosis rising substantially as N+1 increases from 10 to 50 for v0=0.88, including excess kurtosis 15.9802 at N+1=50 and beta=2. This is a synthetic sensitivity result, not a recommendation to use 10–30 components for crypto.
- **lambda:** In Eqs. (4)–(8), lambda is market depth/liquidity in a price-impact model. It should not be treated merely as a free scalar to force the simulated mean absolute return to match a desired daily percentage. An empirical mapping requires a defensible order-flow/price-impact interpretation and unit consistency.

## 5. Mandatory three-function source assessment

| Function | Supported contribution | Not supported / evidence ceiling | Crypto application status |
|---|---|---|---|
| Direct domain evidence | A formal synthetic market model and simulated return paths with parameter-dependent tail behavior. | No real-market dataset, crypto calibration, predictive backtest, causal identification, or deployable trading evidence in this paper. | NOT TESTED |
| Scientific method & conceptual framework | Explicit state space, amplitude transitions, probability map, normalization, return observable, parameter sensitivity experiments. | The reported simulation tables do not establish external validity, robustness across seeds/regimes, or forecasting superiority. | Useful model specification; empirical transfer NOT TESTED |
| Exploratory ideas & analogies | Adaptive follow/contrarian expectation switching; interference-like probability redistribution; noisy gates; multiplicative volatility components. | Quantum terminology/entanglement is not proof of literal quantum market mechanism or participant cognition. | OPEN HYPOTHESES |

## 6. Candidate falsifiable Momentum Radar hypotheses (not accepted)

**QNA-H1 — Conditional volatility distribution:** Given only information available at forecast cutoff t, a QNA state summary improves forecasts of future realized volatility or tail-event frequency over simple volatility baselines at fixed horizons (e.g. 1h, 4h, 12h, 24h).

**QNA-H2 — Adaptive continuation/reversal state:** A point-in-time observable proxy for the n2 synchronization/contrarian state adds out-of-sample information about continuation versus reversal beyond recent returns, volatility, volume and BTC regime.

**QNA-H3 — Tail-risk warning:** QNA-implied probability mass in extreme return states predicts future downside/upside tail excursions with better calibration and lower false-alarm cost than GARCH/Student-t and historical-quantile baselines.

**QNA-H4 — Component-count robustness:** The apparent tail behavior is not merely an artifact of N, seed, initialization, or parameter search; it remains stable across repeated seeds and leakage-safe chronological tests.

All four hypotheses are OPEN / NOT TESTED. No thresholds or parameters are accepted from the paper as crypto-market defaults.

## 7. GitHub implementation conditions and gates

Apply the controlling Six Scientific Research Layers methodology, agents/ROLE_PROMPTS.md, the forecast-evaluation framework, the owner historical-OHLCV authorization, and future-first doctrine.

1. **Provenance gate (Role A):** record canonical arXiv ID/version, source and inspection scope, terms status, equations/tables used, and any code/software provenance. The PDF is currently available in the user's Library; no matching QNA implementation/source code was located in the repository search performed for this review.
2. **Construct-validity gate (Role B):** define exactly what each local component represents in market-observable terms. Do not equate n1 with news unless an actual timestamped news feature is defined; do not equate n2 with measured crowd psychology. Treat them as latent model states until validated.
3. **Mathematical reproduction gate:** independently implement the 8-state local operator from L3 L2 L1 and Table 1; verify all columns/rows, complex amplitudes, unitarity U†U=I, norm preservation, Eq. 89 against direct complex-amplitude updates, and Eq. 80 against the source's log-return convention. Unit tests must cover every basis state and random normalized states.
4. **Synthetic replication gate:** reproduce Figures 1–3 and Tables 3–7 over multiple independent seeds. Report seed sensitivity, transient removal, kurtosis convention (Fisher excess vs Pearson), Jarque–Bera assumptions/sample-size sensitivity, return moments, volatility clustering and jump/tail metrics. Do not optimize to a single table cell.
5. **Data contract gate:** only after synthetic reproduction, define venue, spot/derivative market, symbols, quote, candle/trade interval, UTC timestamps, retrieval time, source, raw immutable files, coverage, gaps, listing history and data rights. Historical OHLCV research/backtesting is authorized by the owner record, subject to all safeguards; this does not authorize paid access.
6. **Baseline gate:** pre-register identical targets/horizons and compare QNA with naïve/no-change, historical volatility/quantiles, GARCH-family, Student-t distribution and a simple Markov/regime-switching baseline. Keep spot and derivatives separate.
7. **Forecast gate:** freeze point-in-time features, cutoff, horizon and target; use chronological rolling-origin/walk-forward evaluation and a final untouched OOS period. Compare incremental forecast value, calibration, false positives, missed events, lead time, MFE/MAE, drawdown and regime stability. Do not use random shuffling or same-sample parameter selection.
8. **Robustness/adversarial gate (Role C):** challenge leakage, initialization/seed dependence, component-count sensitivity, parameter search/multiple testing, overlapping outcomes, non-stationarity, venue/asset survivorship, and whether the QNA is only a flexible distribution generator rather than a useful forecast model.
9. **Evidence decision:** retain separate statuses for source claim, mathematical reproduction, synthetic replication, real-data fit and prospective forecasting. A successful synthetic replication is not market validation. Do not create a composite score or trading signal from this review.
10. **Scope boundary:** no live trading, automatic orders, paid services, OKX CryptoScalp Pro integration, code/settings/log changes, or changes to existing bot workflows.

## 8. Role-pass disposition

- **Role A — provenance:** source identity/version and inspected pages/equations/tables recorded above. Rights details beyond public arXiv access remain unassessed. Repository search did not locate QNA code or a prior QNA-specific implementation record.
- **Role B — technical science:** the model is mathematically reproducible in principle and provides testable synthetic/forecast hypotheses; mapping latent states to market observables remains unresolved.
- **Role C — red-team:** PASS as a source-derived exploratory model specification; NOT TESTED for crypto predictive value; FAIL any claim that the paper proves crypto-market forecasting edge, real quantum causality, or that its suggested parameter values transfer directly.
- **Independence limitation:** these are separate analytical passes in one assistant session, not independent deployed agents or human validation.

## 9. Next action

Create a bounded, preregistered QNA replication task only after checking the repository's current active phase/task ledger and assigning explicit acceptance criteria. Start with the mathematical operator and synthetic simulation; do not ingest crypto data until reproduction passes and the market data contract is approved. The next empirical question should be prospective and future-first: does a QNA state observable add information about the next volatility expansion or continuation/reversal event beyond simple baselines?