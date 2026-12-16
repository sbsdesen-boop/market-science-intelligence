# Owner authorization — historical OHLCV and controlled backtesting
**Authorization timestamp:** 2026-12-16 (UTC date; exact chat timestamp not exposed by this record)
**Authority:** Explicit owner approval in ChatGPT conversation.
**Status:** AUTHORIZED WITH RESEARCH CONTROLS

## Owner instruction
The project owner explicitly authorizes historical OHLCV research and controlled backtesting. The owner requires the GitHub repository's documented knowledge, methodology, role definitions, and accumulated research capability to be used as the primary governing source. The completed research method, evidence, datasets' lineage, validation results, and continuation records must be documented in this repository.

## Scope authorized
- Historical OHLCV retrieval and analysis for Momentum Radar.
- Controlled historical replay, event studies, baseline testing, and backtesting under the repository's scientific methodology.
- Small-move forecast outcomes (+2%, +3%, +5%) as well as the separate official UTC daily close-to-close +20% event class.
- Spot and derivatives data must remain separate and correctly venue-labelled.
- Cross-venue validation may be performed only where data access and source coverage are verified.

## Mandatory controls
1. No look-ahead leakage: features at time t may use only information available at or before t; outcomes start strictly after the forecast timestamp.
2. Chronological train/validation/test or walk-forward splits. Preserve a final untouched out-of-sample period.
3. No survivorship-only universe: document historical listing/unlisting coverage and delisted/missing symbols; if unavailable, qualify the universe as incomplete.
4. Timestamp all data in UTC; preserve venue, market type, symbol, interval, open/close times, retrieval time, source, and raw response/hash where possible.
5. Validate OHLCV integrity: duplicates, gaps, zero/negative values, impossible OHLC relationships, stale bars, volume/quote-volume consistency, timezone boundaries.
6. Keep raw data immutable; derived features and labels are versioned separately.
7. Pre-register hypotheses/features/thresholds before evaluating held-out data. Record all tested combinations and multiple-testing/overfitting controls.
8. Include fees, spread, slippage, latency and execution assumptions for any capturable-return simulation. Report gross and net outcomes separately.
9. Report base rates, sample sizes, uncertainty, precision/recall, false positives, missed events, MFE/MAE, drawdown and regime breakdowns where supported.
10. Preserve negative, failed, inconclusive and data-limited results. No fabricated confidence or probabilities.
11. Historical findings do not authorize live trading, automatic orders, bot integration, or changes to OKX CryptoScalp Pro.
12. No paid service or API spend may be initiated by this authorization.

## Repository governance
The Six Scientific Research Layers methodology v1.0 is controlling methodology. Role A provenance, Role B scientific analysis, and Role C adversarial review are required review perspectives; do not represent manual passes as independent deployed agents. The supervised OpenAI pilot remains subject to its documented secret, manual-trigger, and spend-control requirements.

## Initial execution gate
Begin with a bounded data feasibility and integrity pilot (BTC benchmark plus selected candidate assets; spot first, derivatives separately). Publish a data contract, exact requested windows, coverage report, raw-data provenance, and integrity checks before expanding to the full universe or running broad feature search. Any unavailable source/cross-venue coverage must be explicitly marked.
