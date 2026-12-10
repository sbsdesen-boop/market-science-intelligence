# Conditional Volatility Models — ARCH/GARCH and Extensions: Targeted Literature Review
**Date:** 2026-12-10 UTC  
**Status:** CONCEPTUAL LITERATURE REVIEW / NOT DOCTRINE / NOT TESTED  
**Scope:** ARCH (Engle, 1982), GARCH (Bollerslev, 1986), asymmetric volatility extensions and selected cryptocurrency-volatility literature. This is not an empirical study of Momentum Radar data.

## 1. Why this review follows ARIMA
The preceding ARIMA review identified absolute returns and realized-volatility proxies as targets for which linear ARIMA may describe some serial dependence but may not represent conditional heteroskedasticity adequately. This review addresses that separate modelling family. It does not select GARCH, define a volatility signal, or authorize data acquisition.

## 2. Foundational source claims

### 2.1 ARCH — Engle (1982)
Engle introduces a process whose conditional variance depends on past information, while the unconditional variance can remain constant under the model's assumptions. The paper describes mean-zero, serially uncorrelated innovations with time-varying conditional variance and develops estimation and a Lagrange-multiplier test based on serial dependence in squared OLS residuals. Its empirical illustration concerns UK inflation, not cryptocurrency returns.

A useful conceptual distinction follows: absence of linear autocorrelation in signed returns does not imply absence of predictable structure in their conditional variance. Dependence can appear in squared or absolute innovations even when the signed series itself is weakly autocorrelated.

### 2.2 GARCH — Bollerslev (1986)
GARCH generalizes ARCH by allowing past conditional variances to enter the current conditional-variance equation. This can represent persistent volatility dynamics more parsimoniously than a high-order ARCH specification. The original paper derives stationarity conditions and autocorrelation structure and discusses maximum-likelihood estimation and testing. Its empirical example concerns inflation uncertainty.

For a common GARCH(1,1) representation:
\[
\epsilon_t = \sigma_t z_t, \qquad
\sigma_t^2 = \omega + \alpha\epsilon_{t-1}^2 + \beta\sigma_{t-1}^2
\]
where the conditional variance is positive under parameter constraints and z_t is a standardized innovation. The equation is a model definition, not a claim that crypto volatility follows this process. Persistence is often summarized using parameter combinations under specific assumptions; it must not be treated as an invariant market constant.

## 3. Extensions and what they add
- **GJR / threshold-GARCH family:** permits positive and negative shocks to have different effects on conditional variance. This is a candidate when downside and upside innovations may have asymmetric volatility consequences.
- **EGARCH:** models log conditional variance and can represent asymmetric responses without imposing the same positivity restrictions as a variance-level specification. The exact parameterization and interpretation must be documented.
- **GARCH-M:** allows conditional variance or volatility to enter the conditional mean equation. This concerns a risk-return relationship; it is not automatically relevant to early-move detection.
- **Student-t or other heavy-tail innovation distributions:** can relax Gaussian-tail assumptions in the conditional innovation distribution. Distribution choice must be evaluated, not selected because crypto returns are known to have extreme observations.
- **Integrated / long-memory volatility families:** may be candidates where volatility persistence is unusually slow, but near-unit persistence can also reflect structural breaks, changing regimes or poor specification.
- **Realized-volatility and HAR-type models:** use intraday realized measures and multiple aggregation horizons. These are distinct from daily-return-only GARCH and require sufficiently granular, licensed, quality-controlled observations.
- **Jump-robust / realized-GARCH / MIDAS approaches:** may separate continuous variation, jumps and mixed-frequency drivers, but increase data and modelling requirements substantially.

The GJR asymmetric specification is associated with Glosten, Jagannathan & Runkle (1993), whose stock-return study allows positive and negative innovations to affect volatility differently. That result is not evidence that the same asymmetry exists for every crypto asset, venue or regime.

## 4. Distinguish the target before choosing the model
The following targets must not be treated as synonyms:

| Target | Example definition | What it measures | Main caveat |
|---|---|---|---|
| Conditional variance | Forecast variance of next-period return given information at cutoff t | Model-implied conditional uncertainty | Depends on innovation and variance specification |
| Conditional standard deviation | Square root of conditional variance | Volatility scale in return units | Not a directional return forecast |
| Absolute return | |r_t| | Realized magnitude of a single-period move | Noisy proxy; not an integrated variance measure |
| Squared return | r_t² | Single-period variance proxy | Highly noisy and outlier-sensitive |
| Realized variance | Sum of squared intraday returns over a defined interval | Intraday aggregated variation | Sampling, microstructure noise, missing bars and venue coverage matter |
| Range-based volatility | Defined high-low estimator | Within-bar range-based variation | Depends on estimator assumptions and reliable OHLC |
| Event / state probability | Probability of a defined activation, expansion or ≥20% daily close event | Occurrence likelihood | Not a volatility forecast; requires classification/event-time framework |

A volatility forecast cannot, by itself, tell whether price will rise or fall. Large conditional variance means a wider distribution or greater expected magnitude under the model, not positive momentum or an impending pump.

## 5. Diagnostics, estimation and evaluation design
A future model comparison must specify:
1. Mean equation and residual definition; volatility modelling cannot be separated from mean misspecification without checking.
2. Conditional distribution (Gaussian, Student-t, skewed alternatives) and estimation method.
3. Positivity, stationarity and persistence conditions for the chosen specification.
4. Standardized-residual diagnostics, remaining serial dependence in residuals and squared standardized residuals, and conditional-variance adequacy.
5. Parameter stability and regime sensitivity; token listing, venue changes, outages and structural breaks can invalidate a long pooled fit.
6. Convergence, boundary estimates, numerical failures and model-selection uncertainty.
7. Forecast target, origin, horizon, sampling, aggregation and information cutoff.
8. Out-of-sample chronological/rolling-origin comparison against simple past-only volatility baselines and alternative model families.
9. Distribution-sensitive scoring. RMSE/MAE alone may be inadequate for variance forecasts; QLIKE is a candidate loss under its own assumptions. Interval/quantile coverage and calibration must also be examined where forecasts are probabilistic.
10. Asset-, venue-, quote-, horizon- and regime-specific reporting, with failures retained rather than silently dropping difficult assets.

An ARCH-LM result or significant coefficient is not proof of useful forecasting, a market mechanism, or a trading opportunity. In-sample fit and persistence estimates are not enough. Compare forecasts using identical origins, targets, horizons and test windows; do not rank models using incomparable in-sample likelihoods.

## 6. Cryptocurrency literature — bounded evidence
The 2024 review by Ahmed et al. synthesizes 164 cryptocurrency-volatility papers published over the 2016–2022 research period and covers realized/implied/stochastic volatility, asymmetry, clustering and drivers. It is useful as a literature map, not as a single universal result or permission to reuse any underlying dataset.

A 2026 high-frequency comparative study (Alsamaani & Aldhahi) compares GARCH, EGARCH, IGARCH, GJR-GARCH, lagged realized volatility and HAR across twelve cryptocurrencies using 5-minute returns from September 2018 to September 2020. Its abstract reports asset- and horizon-dependent performance, with HAR stronger at shorter horizons and EGARCH relatively stronger at longer horizons in that sample; it explicitly cautions against universal generalization beyond its pre-institutionalization sample. This is a recent, sample-bounded finding, not a Momentum Radar result.

A separate cryptocurrency GARCH study reports that model performance differs by coin and market state, and that asymmetric specifications and innovation distributions can matter. These results reinforce the need for asset/regime-specific comparison; they do not establish the correct family for our universe.

## 7. Mapping to Momentum Radar research jobs
- **State description:** conditional volatility, absolute returns and realized measures may describe quiet/activation/expansion/decay states, but thresholds and state labels remain undefined.
- **Series forecasting:** ARCH/GARCH, asymmetric variants, realized-volatility and HAR families are candidate models for a precisely specified volatility target.
- **Event probability/timing:** GARCH is not a direct event classifier. A high volatility forecast is not equivalent to a high probability of a positive event or a ≥20% close-to-close rise.
- **Mechanism/causality:** conditional variance estimates do not identify who traded, why they traded, whether liquidity was absorbed, or what caused the move.

The project lifecycle ontology should treat volatility as one measurement layer alongside price structure, volume, trade count, aggressor flow, liquidity proxies, breadth and event/attention context. It must not collapse those distinct observables into a single latent “momentum” variable.

## 8. Rights, data quality and provenance dependency
No new data source is approved by this review. Existing GitHub source-rights decisions remain binding and source-/endpoint-/purpose-specific. The review does not expand Binance Vision permission to Binance Spot API, does not resolve Kraken retention rights, and does not authorize Massive, trades, L2, derivatives, news or social acquisition.

Any later realized-volatility work would require a separate licensed intraday data source and an explicit sampling/microstructure-noise protocol. Daily OHLCV alone cannot recreate a full intraday realized-variance series. Rights and retention gates must be checked against the existing source ledger, not re-litigated with the user.

## 9. Hypotheses to retain — all OPEN / NOT TESTED
- **VOL-H1:** Conditional variance contains predictable serial structure in some assets, venues and regimes beyond constant-variance and simple rolling baselines.
- **VOL-H2:** GARCH may represent some volatility persistence more parsimoniously than high-order ARCH in selected series.
- **VOL-H3:** Asymmetric volatility specifications may improve fit or forecast calibration for some crypto assets/regimes.
- **VOL-H4:** Heavy-tail innovation distributions may improve conditional density calibration in selected assets/regimes.
- **VOL-H5:** Realized-volatility/HAR-type models may add short-horizon forecast information when licensed, reliable intraday observations are available.
- **VOL-H6:** Apparent high persistence may sometimes be caused by structural breaks or regime mixture rather than a stable long-memory process.
- **VOL-H7:** Volatility forecasts may help describe activation/fragility states but will not alone identify positive direction or event occurrence.
- **VOL-H8:** Relative model performance varies materially by asset, venue, horizon and market regime.

All VOL-H1–H8 remain **OPEN / NOT TESTED**.

## 10. What was not done
- No crypto market data were acquired, downloaded, joined or calculated.
- No ARCH-LM test, residual test, parameter estimate, GARCH fit, forecast or model comparison was run.
- No event study, threshold optimization, backtest, trading rule or signal was created.
- No new data source or endpoint was granted permission.
- No independent agent runtime or independent reviewer execution is claimed.
- No OKX CryptoScalp Pro code, parameters, logs or tests were accessed or changed.

## 11. Sources
1. Engle, R.F. (1982). “Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation.” *Econometrica*, 50(4), 987–1008. https://www.dpye.iimas.unam.mx/ramses/Engle1982.pdf
2. Bollerslev, T. (1986). “Generalized Autoregressive Conditional Heteroskedasticity.” *Journal of Econometrics*, 31(3), 307–327. https://doi.org/10.1016/0304-4076(86)90063-1
3. Glosten, L.R., Jagannathan, R. & Runkle, D.E. (1993). “On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks.” *Journal of Finance*, 48(5), 1779–1801. https://doi.org/10.1111/j.1540-6261.1993.tb05128.x
4. Ahmed, M.S. et al. (2024). “Cryptocurrency volatility: A review, synthesis, and research agenda.” *Research in International Business and Finance*, 102472. https://doi.org/10.1016/j.ribaf.2024.102472
5. Alsamaani, A. & Aldhahi, H. (2026). “Predicting the Volatility of Cryptocurrencies’ Returns Using High-Frequency Data: A Comparative Analysis of GARCH, EGARCH, IGARCH, GJR-GARCH, LRE, and HAR Models.” *International Journal of Financial Studies*, 14(4), 90. https://doi.org/10.3390/ijfs14040090
