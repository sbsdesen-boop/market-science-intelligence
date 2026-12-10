# Review 036 — William Henry Pyle, The Science of Human Nature (1917)

Status: targeted substantive first-pass completed; sequential manual A/B/C review lenses and orchestrator reconciliation recorded. Not a line-by-line audit; no independent human or autonomous-agent execution.

## Source identity and scope
- Author: William Henry Pyle, Professor of Educational Psychology, University of Missouri.
- Title: The Science of Human Nature: A Psychology for Beginners.
- Project Gutenberg #18477; archived at research/book_archives/pg18477-images.html.
- Git blob SHA: a4d919f624320b401e04f436ae10a9c3e6fa3f7a; manifest size 473438 bytes.
- 1917 copyright notice; publisher imprint Silver, Burdett & Co.
- Scope: title, author/prefatory material, teacher/student guidance, contents, and targeted sections in Chapters II, V, VI, VII, VIII and IX: causality/development; feeling and attention; habit; memory; thinking/association; individual differences/frequency distributions.
- The source is an early 20th-century educational psychology text. Its claims and terminology are historically situated; this review does not treat them as modern clinical or scientific consensus. Rights notice recorded; no legal opinion.

## Role A — Knowledge & Provenance
PASS WITH SCOPE LIMIT.
The title, author, institutional affiliation, imprint, 1917 notice, Gutenberg identifier, archive path and blob SHA are recorded. The author presents the book as an introductory practical psychology manual for high-school and normal-school students, encourages observation and simple experiments, and frames psychological study as a way to understand behavior. No independent bibliographic catalog or rights-holder check was performed. Targeted chapters only.

## Role B — Scientific concepts and operationalization
CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.

1. Habit as acquired sequence: Chapter VI contrasts inherited tendencies with acquired habits and illustrates a cue → linked action → repeated practice → increasingly automatic sequence. Candidate operationalization: event-triggered behavioral repetition, sequence stability, response latency, and decay after interruption. A market analogy could examine repeated participant response patterns around recurring market conditions, but must be measured rather than assumed.
2. Feeling/attention: Chapter V describes pleasant/unpleasant affect and attention to stimuli. Candidate operationalization for market microstructure research: attention proxies such as volume concentration, quote/trade arrival, search/news timestamps, and reaction latency. These are not direct measures of human attention or emotion; they are noisy behavioral proxies.
3. Memory: Chapter VII distinguishes present perception from revived ideas/experience and describes memory as retained/recalled experience. Candidate operationalization: repeated response to previously seen price levels/events, prior-event exposure, and path dependence. Do not infer individual memory from aggregate prices.
4. Association and thinking: Chapter VIII uses a word-association experiment and discusses ideas becoming linked through experience. Candidate research question: do repeated co-occurrences of market events create stable conditional associations? Use out-of-sample tests and controls; correlation is not cognitive proof.
5. Individual differences: Chapter IX describes variation around a central tendency and frequency distributions. Candidate lesson: aggregate participant behavior may hide heterogeneous subgroups and fat tails. For market data, distributions should be inspected rather than assuming a representative participant; however, exchange-level OHLCV does not identify individual traders.
6. Causality: Chapter II states a causal view of development. This is a broad philosophical/scientific framing, not an empirical identification strategy. Momentum Radar must use timestamped exposure, confounder controls, matched controls and falsifiers rather than rely on this assertion.

## Role C — Red-Team
MANUAL ADVERSARIAL PASS WITH LIMITATIONS.
- Early 20th-century educational psychology contains dated concepts, simplified taxonomies and claims that may have been revised or rejected; each empirical assertion requires modern independent validation.
- The book's school/teaching examples do not establish transfer to financial markets.
- Behavioral proxies (volume, trade count, news exposure) cannot establish attention, feeling, memory or intent of specific actors.
- Aggregate market data suffers ecological inference: population-level patterns cannot be attributed to individual cognition.
- Habit-like repeated patterns may be mechanical market structure, algorithmic execution, common information, or coincidence.
- Association tests are vulnerable to multiple testing, nonstationarity, regime shifts, selection bias, look-ahead leakage and survivorship.
- Falsifiers: no incremental out-of-sample value over price/volume baselines; unstable effects across venues/regimes; disappearance after fees/slippage; no reproducible timestamp ordering; or effects explainable by market mechanics without behavioral constructs.

## Orchestrator reconciliation — three functions
A. Direct domain evidence: a historical 1917 educational psychology text's own explanations of habit, feeling/attention, memory, thinking/association and individual differences. This is evidence of what the author taught, not proof that the claims remain valid.
B. Methodological contribution: cue-response sequences, practice/automaticity, distinguish immediate perception from recalled experience, inspect heterogeneity/distributions, and design simple observable experiments.
C. Exploratory hypotheses: recurring market-response sequences; attention proxies; path dependence/reaction to prior levels; conditional event associations; heterogeneous response distributions. All OPEN / NOT TESTED.

## Candidate hypotheses — PYL-H1–H6 OPEN / NOT TESTED
H1 Repeated market conditions may be associated with increasingly stable response sequences; distinguish behavioral repetition from mechanical strategy execution.
H2 Attention proxies (trade/quote intensity, volume concentration, timestamped information exposure) may precede changes in market activity; proxies are not direct cognitive measures.
H3 Prior exposure to price/event levels may be associated with path-dependent response; requires point-in-time event history and controls.
H4 Repeated co-occurrence of market events may yield conditional associations with incremental out-of-sample value.
H5 Aggregate response distributions may be heterogeneous and multimodal; averages can conceal subgroups or tails.
H6 Behavioral constructs add no value unless they outperform non-cognitive market-structure baselines and survive venue/regime/cost controls.

## Empirical-readiness preparation advanced
- Observability: exchange OHLCV can support price/volume/volatility proxies; trades/quotes/order books needed for arrival intensity, spread, depth and execution; none directly reveals participant cognition.
- Provenance: keep venue, symbol, quote currency, timeframe, UTC timestamp, raw source and rights metadata attached.
- Windows: retain 24h/6h/1h/15m/5m pre-event and 24h/48h/72h/7d post-event windows; no values computed in this source review.
- Controls: BTC/regime, venue, liquidity, market-wide shocks, matched controls and failed/near-miss events required.
- Testing: define nulls, out-of-sample splits, transaction costs, multiple-testing control and leakage safeguards before any empirical test.
- Blockers: no relevant market dataset was loaded or analyzed in this review; no rights/access gate cleared for new data acquisition.

## Evidence and action boundary
No OHLCV, trades, quotes, order-book, derivatives, macro, news or social data analysis; no model, event study, backtest, score, threshold, strategy, paid API, trade, or OKX modification. No doctrine acceptance.
