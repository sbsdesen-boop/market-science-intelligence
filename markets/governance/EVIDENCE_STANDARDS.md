# Evidence and Validation Standards

## Evidence levels
- **E0 — Idea:** intuition, analogy, or untested proposition.
- **E1 — Literature-supported:** relevant research or primary documentation supports the concept; market transferability may remain untested.
- **E2 — Exploratory:** preliminary data analysis, vulnerable to confounding and selection effects.
- **E3 — Controlled historical test:** defined method, dataset, universe, timeframe, baselines, costs where relevant, and limitations.
- **E4 — Independent robustness:** replication across independent periods, instruments, venues, or datasets with sensitivity checks.
- **E5 — Prospective observation:** timestamped forward observation recorded without retroactive changes. Not proof of future performance.

Evidence labels apply to individual claims, not entire documents or people.

## Required distinctions
Every output separates verified findings, research hypotheses, and unverified claims/data gaps. Temporal sequence is not causation.

## Experimental controls
Where applicable:
- define hypotheses and evaluation criteria before final testing;
- separate development, validation, and out-of-sample periods;
- prevent look-ahead bias, survivorship bias, leakage, and hindsight bias;
- account for multiple testing and researcher degrees of freedom;
- compare with simple, relevant baselines;
- include fees, spreads, slippage, liquidity, and market impact for tradability studies;
- use point-in-time news, fundamentals, and social data;
- preserve null, negative, and inconclusive results;
- report missingness, source disagreement, and data-quality limits;
- run sensitivity and robustness checks.

## Market-event data
Record venue, instrument identifier, quote currency, timezone, candle convention, source, and volume methodology. Use UTC consistently. Do not mix spot and derivatives or quote currencies without explicit normalization.

## Reproducibility record
Record hypothesis ID, author, independent reviewer, dataset/source versions, retrieval timestamps, coverage, universe, exclusions, variables, transformations, code version, method, baselines, metrics, results, uncertainty, limitations, failure cases, evidence level, and review status.
