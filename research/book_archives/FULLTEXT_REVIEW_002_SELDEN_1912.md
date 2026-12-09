# FULLTEXT REVIEW 002 — G. C. Selden (1912)
## Psychology of the Stock Market

- Review date: 2026-12-09
- Repository source: `research/book_archives/pg75570-images.html`
- Source blob SHA: `030064106f7261a3122a0dc2a464b2e634e0a5f7`
- Original publication: Ticker Publishing Company, New York, 1912
- Author: G. C. Selden (George Charles Selden, 1870–)
- Primary bibliographic cross-checks: Project Gutenberg eBook #75570; Library of Congress catalog item 12018135.
- Reading scope: all eight chapters, preface, contents, and transcriber notes in the archived HTML were inspected. The HTML includes the Project Gutenberg header/license and end-matter advertisements; these were not treated as the author's analytical chapters.
- Source nature: historical practitioner text, not a modern peer-reviewed empirical paper. It offers observations, mechanisms, examples, and advice, but generally no reproducible dataset, formal identification strategy, or statistical estimates.
- Important limitation: the book concerns the early-20th-century U.S. equity market. Any transfer to 24/7 crypto spot/perpetual markets is a hypothesis requiring independent testing.

## 1. Executive assessment

Selden's most valuable contribution is not a ready-made trading rule. It is an early attempt to describe how **expectations, positioning, liquidity, public attention, and the trader's own incentives interact** to shape price movements.

The strongest research value for Momentum Radar lies in five separations:

1. Public attention is not the same as actual position or order flow.
2. Participant headcount is not the same as effective capital or marginal price impact.
3. A news event is not the same as the market's surprise relative to prior expectations.
4. A visible support/resistance pattern is not proof of one manipulator; it may emerge from many independent orders.
5. An analyst's interpretation can be contaminated by their own position and prior hypothesis.

The text also contains overgeneralizations. Its recurring speculative cycle is a stylized narrative, not proof that all assets or regimes pass through the same stages. Claims about the timing of tops/bottoms, the behavior of large capital, and the direction of sentiment cannot be imported as universal rules.

**Overall disposition:** retain as a high-value historical hypothesis generator; do not treat as empirical validation of any Momentum Radar signal or threshold.

## 2. Chapter-by-chapter reading record

### Preface
Selden says that exchange price movements depend substantially on the mental attitude of investors and traders, while presenting the work as a preliminary discussion of a field needing further research.

**Interpretation:** unusually explicit humility for a practical market book: the author himself does not claim a completed science. The central proposition is broad and needs operational definitions. "Mental attitude" must be decomposed into observable constructs such as attention, expectations, sentiment, holdings, order flow, and risk constraints.

### I — The Speculative Cycle (pp. 9–26)
Selden describes a stylized progression from inactivity and small early advances, through short covering and wider public participation, acceleration, distribution, increased floating supply, decline, forced selling, and eventual renewed accumulation. He distinguishes investor supply that may remain out of the market for a long time from speculative positions that can be rapidly reversed. He also argues that the large cycle contains smaller cycles.

**Useful mechanisms**
- Positioning can create feedback: short covering adds buy flow; leveraged or crowded long positions can create vulnerable sell flow.
- A rise can attract participation after the initial move, while a decline can become faster when supply increases and buyers withdraw.
- The composition and persistence of supply matter, not just the number of shares traded.
- A market can look active while its broad average makes little progress; activity and price progress should be separated.

**Limitations**
- The described cycle is not a tested universal sequence.
- The author uses historical market intuition and anecdote rather than a coded sample of cycles.
- The distinction between "investor" and "speculator" is not stable enough to transfer literally to crypto.
- In crypto, token unlocks, market-maker inventory, exchange inventory, perpetual futures, liquidations, fragmented venues, and on-chain transfers create supply channels not represented in the book.

**Radar translation (H):** measure price progress relative to signed aggressive flow, available depth, changes in open interest, funding, and liquidations. A high-volume move with little progress may indicate absorption or opposing liquidity, but the interpretation must be tested against the order-book state and subsequent outcomes.

### II — Inverted Reasoning and Its Consequences (pp. 27–38)
Selden argues that the loudest public opinion may not represent the most financially consequential opinion. He contrasts small traders' visible commentary with large holders' less visible capital. He describes professional traders interpreting good news as a distribution opportunity or bad news as an accumulation opportunity, sometimes through multiple layers of suspicion. He warns that this reverse reasoning can become unfalsifiable: almost any event can be assigned an ulterior motive.

**Useful mechanisms**
- Public commentary and marginal capital deployment are distinct.
- News impact depends on positioning and what has already been priced.
- An analyst can become excessively cynical and interpret every observation to fit a bearish or bullish prior.

**Limitations**
- "Dollars, not population" is a useful correction to headcount, but total capital is not itself a price-impact measure. Marginal aggressive order flow relative to executable depth is closer to the mechanism.
- A large account's existence does not prove that it is active, coordinated, informed, or controlling price.
- The chapter's examples are not independently measured.

**Radar translation (H):** compare public attention proxies with actual trade direction, order-flow imbalance, account/venue concentration where observable, and depth. Do not infer institutional accumulation from social sentiment or from price action alone.

### III — “They” (pp. 39–54)
Selden dissects the vague market actor called "They." He distinguishes (a) floor traders, pools, and individual manipulators; (b) powerful capital groups that may sometimes conduct temporary campaigns; and (c) the wider body of investors/speculators who ultimately provide demand. He describes how local liquidity conditions and relatively small purchases can move a thin market, but notes that such a move fails if substantial supply appears. He argues that no single permanent controlling group can plausibly explain all market behavior.

**Useful mechanisms**
- Actor categories should be explicit.
- Local market makers/traders can affect short-horizon quotes in thin conditions.
- A price mark-up attracts followers only if the market has sufficient follow-on demand.
- Large holders cannot force final buyers to purchase without purchasing power and willingness.
- Claims about hidden actors need observable antecedents, not vague pronouns.

**Limitations**
- The book's historical descriptions of pools and floor traders cannot be assumed to map directly to modern exchange matching engines.
- The claim that no permanent controlling coalition exists is difficult to prove from the text.
- In crypto, exchange internalization, market makers, affiliated entities, token issuers, large holders, and cross-venue arbitrage complicate actor identification.

**Radar translation (H):** build an actor/evidence taxonomy: venue-level liquidity provider, aggressive flow, large observable account/address, issuer/unlock, liquidation engine, public information source, and unknown. Unknown must remain unknown; do not fill identity gaps with a "whale" story.

### IV — Confusing the Present with the Future — Discounting (pp. 55–70)
Selden criticizes reacting to already-published favorable information without asking how much of it may already be reflected in price. He distinguishes events that could not have been anticipated from events that may be anticipated or over-discounted. He argues that uncertainty itself can affect prices and that the most extreme price may occur when news is most emphatic and widely distributed. He warns against treating historical analogies as mechanical rules.

**Useful mechanisms**
- The relevant quantity is surprise relative to expectations, not the headline's positive/negative label.
- Price may move before public confirmation.
- Uncertainty resolution can matter independently of whether the final outcome is good or bad.
- An event can be over-discounted.

**Limitations**
- The book does not quantify expectations or measure how much information is priced in.
- The examples are historical and selected; no event-study design is provided.
- "The move happens only once" is not a universal law: information can be revised, interpreted, or transmitted in stages.

**Radar translation (H):** record event time, publication time, first ingestion time, revision time, prior price/volume/flow response, and post-event response separately. News after a move is not a pre-move signal. Use surprise/expectation measures only where a defensible baseline exists.

### V — Confusing the Personal with the General (pp. 71–86)
Selden argues that open positions and unrealized profit/loss distort judgment. Traders may reinterpret ambiguous evidence to support their existing exposure. He criticizes arbitrary profit targets and stop distances when detached from the market state. He also describes confirmation-like pattern perception: a trader expecting weakness may interpret an ordinary dip as a sign of a "hole"; someone expecting distribution may see it everywhere.

**Useful mechanisms**
- Position-dependent belief formation.
- Confirmation bias and motivated interpretation.
- The need to distinguish an observable market condition from an analyst's label for it.
- Price context matters more than the trader's entry price.

**Limitations**
- The chapter is advice and observation, not a controlled psychological experiment.
- Its critique of arbitrary fixed targets does not imply that risk limits should be absent. Risk controls are a separate design problem from market prediction.
- The author's suggestion that the crowd is often wrong near extremes is not a sufficient timing rule.

**Radar translation:** every candidate classification must be generated from pre-defined features, before outcomes are known. Analysts should label evidence independently where possible. Store raw observations and the rule that generated each label. Use blind review and out-of-sample tests to reduce hindsight and confirmation bias.

### VI — The Panic and the Boom (pp. 87–100)
Selden describes panic as more than sudden fear: it can develop through prolonged caution, declining confidence, and increasingly constrained resources. He emphasizes that final low prices may be caused by necessity and exhaustion of available funds rather than by the most pessimistic opinions. He notes that a small quantity of stock can fall sharply when nobody is willing to buy. He describes boom feedback through confidence, rising nominal asset values, apparent wealth, and further spending/speculation.

**Useful mechanisms**
- Forced selling and lack of willing buyers can dominate sentiment.
- Liquidity and funding constraints can create price moves disproportionate to the visible sell quantity.
- Feedback between asset prices, perceived wealth, confidence, and risk-taking can amplify booms.
- The absence of bids is as important as the presence of sell orders.

**Limitations**
- Historical banking indicators used by Selden are not direct crypto equivalents.
- His account of the wealth effect is a macroeconomic narrative, not an identified causal estimate.
- "Panic" and "boom" need measurable definitions.

**Radar translation (H):** distinguish voluntary selling from forced liquidation where data permits; measure depth, spread, funding, open interest, liquidation intensity, stablecoin/venue liquidity, and recovery time. A low price is not evidence of a bottom; a high fear score is not evidence that selling pressure is exhausted.

### VII — The Psychology of Scale Orders (pp. 101–108)
Selden contrasts impulsive operators who buy/sell as soon as their view changes with more patient operators who place staged limit orders at multiple price levels. He argues that staged orders can absorb temporary supply, create apparent support, and contribute to reactions. When buy orders are withdrawn or replaced with sell orders, the market may become more vulnerable to declines. He cautions that apparent support/pressure need not come from one manipulator; many independent participants may produce it.

**Useful mechanisms**
- Passive liquidity can absorb aggressive flow.
- Liquidity provision and liquidity withdrawal can change price sensitivity.
- Support is a dynamic property of executable orders, not a permanent line on a chart.
- The difference between aggressive flow and passive absorption is central.

**Limitations**
- The book cannot observe the full modern order book, hidden liquidity, cancellations, queue priority, or cross-venue routing.
- Limit orders are conditional and can be cancelled; displayed depth is not guaranteed executable liquidity.
- Scale orders are not necessarily evidence of informed accumulation.

**Radar translation (H):** track best-level and multi-level depth, order-flow imbalance (OFI), cancellation/addition rates, spread, depth replenishment, and price impact. Treat support/pressure as a time-varying, venue-specific state, not as an absolute level.

### VIII — The Mental Attitude of the Individual (pp. 109–120)
Selden separates long-horizon investors, who should focus on facts and prices, from active traders, who may need to consider what other participants will do. He warns against overconfidence, enthusiasm, stubbornness, single-factor explanations, and unexamined "hunches." He suggests that experienced intuition may compress many weak signals, but novice intuition is often just impulse. His practical rules emphasize clear thinking, avoiding over-sized commitments, waiting when uncertain, and not chasing extreme sentiment.

**Useful mechanisms**
- A forecast should not be confused with a fact.
- The same signal can be interpreted differently by an exposed versus unexposed analyst.
- A single explanatory variable rarely controls a complex market.
- Intuition should be treated as a hypothesis, not evidence.

**Limitations**
- Selden's distinction between long-term investors and active traders is too simple for modern multi-strategy crypto participants.
- "Follow sentiment" can conflict with "sell when sentiment is extreme"; both may be conditionally true but need explicit horizons and regimes.
- His numerical generalizations about trader behavior are not backed by a sample.

**Radar translation:** separate descriptive state estimation, probabilistic forecast, and decision/action. Momentum Radar should provide evidence cards and scenario probabilities, not pretend that an analyst's conviction is a signal.

## 3. Claim register

| ID | Claim distilled from Selden | Type | Evidence status from this source | Radar relevance | Main falsification / challenge |
|---|---|---|---|---|---|
| S01 | Short-horizon fluctuations can reflect participant psychology; longer moves also depend on broad fundamentals/conditions. | Historical mechanism | T/H | Horizon separation | Test whether behavioral variables add explanatory power after macro, market, and liquidity controls. |
| S02 | Speculative cycles exhibit recurring phases. | Stylized cycle | H | Lifecycle framing | Test on pre-defined event windows; reject universal sequence if phases are absent or order unstable. |
| S03 | Effective market opinion is weighted by money, not just participant count. | Capital-weighting claim | T/H | Kalabalık Yükü | Compare headcount proxies with signed aggressive notional normalized by depth and concentration. |
| S04 | Long/short positioning changes how participants react to price and news. | Positioning feedback | H | Position pressure | Test OI/funding/flow conditional on regime; do not infer positioning from sentiment alone. |
| S05 | Good news can be sold if already anticipated or interpreted as distribution. | Expectations/discounting | T/H | News timing | Event study with pre-event returns, expectation proxy, surprise, and post-event drift/reversal. |
| S06 | Vague "They" stories can replace actual causal analysis. | Epistemic warning | T | Evidence quality | Require an observable actor/mechanism; leave identity unknown if not measured. |
| S07 | Thin supply/demand can allow small flows to move price temporarily. | Microstructure | T/H | Liquidity fragility | Estimate impact conditional on depth, spread, venue, and follow-on flow. |
| S08 | Forced selling and lack of buyers can create disproportionate declines. | Funding/liquidity | T/H | Downside risk / terminal state | Test liquidation and depth depletion against price impact and recovery; distinguish cause from consequence. |
| S09 | Many independent staged orders can create support/pressure. | Passive liquidity | T/H | Terazi | Test OFI/depth/replenishment; account for cancellations and spoofing risk. |
| S10 | Existing positions bias interpretation. | Cognitive bias | T/H | Research governance | Blind analysts to outcomes/positions; compare inter-rater reliability and retrospective label drift. |
| S11 | Extreme public optimism/pessimism may occur near turning points. | Contrarian heuristic | H | Exhaustion / terminal state | Compare continuation versus reversal conditional on trend, funding, liquidity, and attention regime. |
| S12 | One event may be priced before publication. | Information incorporation | T/H | Early detection | Require event and market timestamps; verify whether the move precedes the public information. |
| S13 | A single factor or "hunch" should not dominate judgment. | Methodological advice | T | Model design | Ablation, multiple hypotheses, independent validation, and calibrated probabilities. |

## 4. Internal tensions and apparent contradictions

### C01 — Recurring cycle vs. each situation is new
Chapter I presents a recurring speculative cycle. Chapter IV warns that historical parallels are misleading and each situation must be analyzed in its own context.

**Resolution:** retain the cycle as a candidate state-transition template, not as a deterministic law. Test whether states recur, whether transition order is stable, and whether transition probabilities vary by asset/regime.

### C02 — Follow the tide vs. fade extreme sentiment
Chapter VIII says active traders should follow the trend of sentiment, while also warning against being bullish at high prices and bearish at low prices.

**Resolution:** horizon and state matter. Trend continuation and late-stage exhaustion are different hypotheses. A model must distinguish early/mid-trend participation from crowded/fragile late-stage conditions.

### C03 — Capital-weighted public opinion vs. broad heterogeneous aggregation
Chapter II stresses capital weight; Chapter III says the aggregate of heterogeneous participants is the final price-setting force.

**Resolution:** these are not mutually exclusive. Aggregate demand determines clearing, but marginal price impact depends on who trades, order aggressiveness, and available depth. Use participant concentration and market depth as separate variables.

### C04 — Psychology vs. fundamentals
Chapter I separates shorter psychological fluctuations from broader fundamental conditions, while Chapter IV says expectations about fundamentals may already be reflected in prices.

**Resolution:** avoid a false binary. Fundamental information, expectations, positioning, and liquidity interact. The relevant question is incremental explanatory value and temporal ordering.

### C05 — Manipulation vs. emergent support/pressure
Chapter III discusses floor traders/pools/manipulators; Chapter VII says support and pressure may be produced by hundreds of independent scale orders.

**Resolution:** apparent price structure does not identify intent. Classify observable order-book behavior first; infer coordination/manipulation only with additional evidence.

## 5. Independent modern evidence: support and counter-evidence

This section is external cross-checking, not content written by Selden.

### EVIDENCE A — Attention can affect buying behavior, but this is not automatically an early signal
Barber and Odean (2008), *The Review of Financial Studies*, test and find that individual investors are net buyers of attention-grabbing stocks, including stocks in the news, with abnormal volume, or extreme one-day returns. This supports a link between attention and buying behavior in their equity-market setting.

**Boundary:** attention-grabbing status includes already-visible price/volume moves. It does not prove that attention reliably precedes a crypto asset's initial move, nor that attention predicts direction.

### EVIDENCE B — Search attention can precede returns and later reverse
Da, Engelberg, and Gao (2011), *Journal of Finance*, propose Google Search Volume Index as an investor-attention measure. In their U.S. equity sample, higher SVI is associated with higher prices over the next two weeks and eventual reversal within the year.

**Boundary:** this is not a universal crypto timing rule. It reinforces the need to model both continuation and reversal, and to separate attention from information and order flow.

### EVIDENCE C — Order-flow imbalance and market depth provide a measurable microstructure bridge
Cont, Kukanov, and Stoikov (2014), *Journal of Financial Econometrics*, study order-book events in 50 U.S. stocks. They report a short-horizon relation between price changes and order-flow imbalance, with impact slope inversely related to market depth.

**Boundary:** this is evidence from equities and a specific data setting. It motivates crypto testing; it does not validate identical coefficients or thresholds across venues, tokens, and time regimes.

### EVIDENCE D — Crypto herding is heterogeneous and liquidity-dependent
Gemayel and Preda (2024), *Journal of International Financial Markets, Institutions & Money*, use transaction-level cryptocurrency trader data. Their reported findings include lower herding than in equities overall, informational cascades in less liquid cryptocurrencies, coordinated trading by large accounts, and sensitivity to volatility.

**Boundary:** "crypto traders herd" is too broad. Market segment, liquidity, trader type, and volatility regime matter.

### EVIDENCE E — Attention/herding relationship is not monotonic
Scharnowski and Shi (2024), *Journal of Behavioral and Experimental Finance*, report stronger herding during positive returns but a negative relationship between herding and both attention level and cross-sectional attention dispersion, with pronounced intraday patterns.

Jung and Seo (2025), *Finance Research Letters*, report that increased investor attention reduces the likelihood of daily herding in their cryptocurrency setting, with sentiment moderating the relationship.

Koch and Dimpfl (2023), *Finance Research Letters*, report that rising retail attention proxies (Google search volume and Twitter counts) Granger-cause increased price synchronicity among the studied cryptocurrencies.

**Synthesis:** attention may increase cross-asset co-movement while decreasing a particular measure of same-asset herding. These are different dependent variables, not necessarily contradictory results. A single "crowd score" would hide the distinction.

## 6. What is retained, revised, rejected, and left open

### Retain as useful mechanisms (not yet universal laws)
- Expectations relative to realized news matter.
- Positioning can change the reaction to the same information.
- Liquidity depth changes the price impact of order flow.
- Forced selling and absent bids can amplify moves.
- Attention, sentiment, and actual trading behavior must be separated.
- Analyst/labeler bias is a material research risk.

### Revise before using
- "Dollars, not people" becomes **marginal signed flow relative to executable depth**, supplemented by concentration.
- "Accumulation/distribution" becomes an observable set of order-flow, depth, replenishment, and price-progress conditions; it cannot be inferred from a chart label alone.
- "Panic/boom" becomes a set of measurable states: funding stress, liquidation intensity, spread/depth deterioration, realized volatility, attention, and flow.
- "The crowd is wrong at extremes" becomes a regime-conditional continuation-versus-reversal hypothesis.

### Reject as unsupported by this book
- Any universal, fixed sequence of market-cycle phases.
- Any claim that public sentiment alone reveals the next direction.
- Any claim that a large actor or coordinated group must be behind visible support/resistance.
- Any exact timing or price threshold for tops, bottoms, or early moves.
- Any claim that the book proves an actionable crypto trading edge.

### Leave open
- Whether early-stage attention/positioning divergence is useful before large price moves.
- Whether liquidity absorption and price inefficiency jointly identify pre-activation states.
- Whether attention dispersion, rather than attention level, improves false-positive control.
- Whether cross-asset synchronicity provides early information about sector rotation or only follows a market-wide shock.

## 7. New research constructs suggested by this reading

These are proposed measurement families, not a composite score and not a signal.

### M01 — Effective Flow Pressure
- Signed aggressive buy/sell notional.
- OFI at best bid/ask and multi-level OFI where data permits.
- Normalize by executable depth and spread.
- Keep raw notional, normalized impact, and concentration separate.

### M02 — Absorption / Price Progress
- Signed flow versus mid-price change.
- Volume or notional per unit of price progress.
- Depth replenishment after aggressive trades.
- Distinguish passive absorption from low activity and from data gaps.

### M03 — Attention-to-Action Conversion
- Attention level and attention dispersion separately.
- Attention change before/after price move.
- Conversion from views/searches/posts into signed trading flow, where observable.
- Bot/repost and platform coverage flags.

### M04 — Position Fragility
- Open interest, funding, basis, liquidation clusters, and estimated leverage where reliable.
- Spot/perpetual split.
- Directional crowding must not be inferred from OI alone.

### M05 — Expectation / Surprise Timeline
- Event time, publish time, first retrieval time, revisions.
- Price/flow/volatility before publication.
- Consensus or expectation proxy, if available.
- Post-event continuation/reversal at fixed horizons.

### M06 — Analyst Bias Audit
- Freeze feature definitions before evaluating outcomes.
- Preserve original candidate labels and later revisions.
- Record whether the analyst/model had access to future outcomes.
- Use independent review and disagreement tracking.

## 8. Momentum Radar test design

For each candidate event, compare:
- EARLY: measurable state change before a large price move.
- DEVELOPING: state change persists or broadens.
- ACTIVATION: price/flow begins to move materially.
- CONTINUATION: movement persists and propagates.
- EXHAUSTION / FAILURE: price progress weakens, liquidity changes, or the event reverses.

Use negative controls:
- Similar attention without subsequent price movement.
- Similar volume with different OFI/depth.
- Similar price rise with different OI/funding.
- News/social attention that appears only after the move.
- Thin-book spikes that reverse immediately.
- Large notional activity with no persistent price progress.

Minimum evaluation:
- No look-ahead or survivorship leakage.
- UTC timestamps and source provenance.
- Spot and derivatives separated.
- Asset, venue, and regime stratification.
- Walk-forward/out-of-sample validation.
- False-positive rate, missed-event rate, lead time, calibration, and post-signal adverse excursion.
- Fees, spread, slippage, and realistic execution only when evaluating tradability.

A successful early-warning result must show that information was available before the event, adds value over simple baselines, survives out-of-sample testing, and does not rely on a few exceptional cases.

## 9. Doctrine implications

### Terazi Doktrini — provisional revision
The central question is not simply "how much volume occurred?" It is: **how much signed aggressive demand or supply met how much executable opposing liquidity, and how much durable price progress resulted?**

### Kalabalık Yükü Doktrini — provisional revision
The central question is not simply "how many people are excited?" It is: **how are attention, position concentration, directional trading, and capital-weighted participation distributed—and how does that distribution change across regimes?**

### PTM-YT — provisional contribution
Selden's cycle can inform a lifecycle vocabulary, but the model must allow skipped, repeated, overlapping, and failed stages. No fixed cycle should be assumed.

### SPEM — provisional contribution
Attention and positioning can spread across assets, but co-movement may reflect common shocks, common liquidity, or a market-wide factor rather than direct contagion. Test lead-lag and conditional dependence rather than assuming narrative transmission.

## 10. Final disposition

**Source-reading status:** full text inspected across all eight chapters.  
**Claim coding:** first-pass claim register completed in this review.  
**Independent evidence:** selected modern studies cross-checked; this is not yet a systematic literature review.  
**Doctrine status:** no Selden claim is promoted to a proven universal law.  
**Operational status:** no trading rule, threshold, or live signal is authorized by this review.

The principal lesson is methodological: use historical insight to generate measurable hypotheses; use modern data and opposing evidence to decide whether they survive. Selden is valuable because he repeatedly warns against simplistic interpretation, not because every market observation he made must be correct.

## References

1. Selden, G. C. (1912). *Psychology of the Stock Market*. Ticker Publishing Company. Project Gutenberg eBook #75570; Library of Congress item 12018135.
2. Barber, B. M., & Odean, T. (2008). All That Glitters: The Effect of Attention and News on the Buying Behavior of Individual and Institutional Investors. *The Review of Financial Studies*, 21(2), 785–818. https://doi.org/10.1093/rfs/hhm079
3. Da, Z., Engelberg, J., & Gao, P. (2011). In Search of Attention. *The Journal of Finance*, 66(5), 1461–1499. https://doi.org/10.1111/j.1540-6261.2011.01679.x
4. Cont, R., Kukanov, A., & Stoikov, S. (2014). The Price Impact of Order Book Events. *Journal of Financial Econometrics*, 12(1), 47–88. https://doi.org/10.1093/jjfinec/nbt003
5. Gemayel, R., & Preda, A. (2024). Herding in the cryptocurrency market: A transaction-level analysis. *Journal of International Financial Markets, Institutions & Money*, 90, 101907. https://doi.org/10.1016/j.intfin.2023.101907
6. Scharnowski, S., & Shi, Y. (2024). Intraday herding and attention around the clock. *Journal of Behavioral and Experimental Finance*, 41, 100894. https://doi.org/10.1016/j.jbef.2024.100894
7. Jung, J., & Seo, B. K. (2025). Exploring the impact of sentiment on the relationship between daily herding and investor attention in the cryptocurrency market. *Finance Research Letters*, 85(A), 107865. https://doi.org/10.1016/j.frl.2025.107865
8. Koch, S., & Dimpfl, T. (2023). Attention and retail investor herding in cryptocurrency markets. *Finance Research Letters*, 53, 103474. https://doi.org/10.1016/j.frl.2022.103474
