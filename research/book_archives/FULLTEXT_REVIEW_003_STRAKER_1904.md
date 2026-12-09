# FULLTEXT REVIEW 003 — F. Straker (1904; 3rd ed. 1920)
## The Money Market

- Review date: 2026-12-09
- Repository source: `research/book_archives/pg61605-images.html`
- Git blob SHA: `32f8c80d8f42cc82e417b24b0a7aff822f47c1b3`
- Author: F. (Frederick) Straker, 1863–1941
- Title-page credentials: Fellow of and Lecturer to the Bankers' Institute; Lecturer to the Educational Department of the London Chamber of Commerce.
- Edition inspected: Third Edition, 1920; first published June 1904; second edition January 1911.
- Publisher shown: Methuen & Co. Ltd., London.
- Source: Project Gutenberg eBook #61605; metadata states public domain in the USA. Local jurisdiction and reuse rules still apply.
- Reading scope: title page, contents, all 14 chapters, Appendix “The Gold Reserve”, and relevant end matter. The index was not separately coded.
- Source nature: historical textbook/practitioner account of the British money market and banking system, largely using 1903 examples and pre-First-World-War institutional arrangements. Not a modern econometric study.
- Important limitation: this is a third edition from 1920, but many data examples and descriptions refer to 1902–1903. Do not treat them as current UK banking facts or as direct descriptions of crypto-market infrastructure.

## 1. Executive assessment

Straker's strongest contribution is a **systems view of liquidity**. The money market is not a single pool of cash or a physical marketplace. It is a network of institutions and balance sheets—banks, bill-brokers, the central bank, government balances, the Stock Exchange, and foreign banks—whose funds move between uses and whose ability to meet obligations depends on timing, confidence, collateral quality, and the convertibility of assets.

The most important distinction is between:
- funds that exist somewhere in the system;
- funds that a participant can access now;
- assets that are described as liquid in an accounting statement;
- assets that can actually be converted into cash under stress without unacceptable loss.

Straker repeatedly shows how an apparently well-funded system can become fragile when many institutions seek liquidity at the same time. A bank may have assets but not cash; a broker may have collateral but no lender; a loan may be labelled “call” money but not be repayable in a panic; and a security may have a quoted price but no reliable buyer at that price.

This is directly relevant to Momentum Radar as a **mechanism source**, not as a crypto trading rule. It suggests that the project should study the interaction between funding/position constraints and executable market liquidity, rather than using volume, open interest, funding, or visible order-book depth as isolated proxies.

**Overall disposition:** high-value historical systems source. Retain its liquidity-network, maturity-mismatch, collateral-quality, concentration, and information-integration mechanisms as testable hypotheses. Reject any direct transfer of historical gold-standard rules, bank-reserve ratios, or 1903 numerical thresholds to crypto.

## 2. Chapter-by-chapter reading record

### Chapter I — The Beginning of Banking in England
Straker traces the movement from barter to coin, early money-lending and exchange, the Lombard merchants, goldsmiths, deposits, receipts, discounting bills, and lending. The goldsmiths' notes circulate as early bank-like liabilities. The 1672 Exchequer closure is described as a shock that ruined many goldsmith bankers and helped establish the National Debt in a more modern form.

**Mechanisms worth retaining**
- A trusted custodian can become a credit intermediary when deposited funds are not all demanded simultaneously.
- A receipt or claim on a custodian can circulate as a payment instrument.
- Confidence in an intermediary is part of the liquidity of its liabilities.
- A sovereign or public authority can disrupt a financial network by suspending payment.

**Limitations:** the chapter is a historical narrative, not a quantified study of deposit creation or bank-run dynamics. Its social descriptions and causal attributions need independent historical verification.

### Chapter II — Foundation and Growth of the Bank of England
The Bank of England is described as a joint-stock institution created partly to finance government borrowing. Straker recounts opposition from groups whose interests were threatened, the original capital and government loan, charter restrictions, and later crises. The 1797 suspension of gold convertibility and the 1825 panic illustrate how confidence, reserve availability, speculative expansion, and institutional response interacted.

**Mechanisms**
- New financial institutions can alter the interests and incentives of incumbent intermediaries.
- Credit expansion and speculative investment can increase fragility before the stress event is visible.
- The credibility of a backstop or emergency policy can change behaviour even if the exceptional facility is not fully used.
- The public's acceptance of a payment instrument is a separate variable from immediate convertibility into metal.

**Limitations:** the chapter's claim that policy announcements quickly calmed crises is a historical interpretation, not a controlled causal estimate. The central-bank backstop has no exact one-to-one crypto equivalent.

### Chapter III — The Early Private Bankers
Straker describes private banks, the 1667 run, the impact of the Exchequer closure, the effect of legal restrictions on bank formation, the rise of country banks, and the conversion of merchants/shopkeepers into bankers. He emphasizes that many small banks were weak and that local economic concentration made them vulnerable to regional distress.

**Mechanisms**
- Intermediaries can emerge organically to meet demand for credit and custody.
- A bank's customer base and local industry exposures can create correlated vulnerability.
- Institutional count is not a sufficient measure of system strength.
- Concentration in a small number of borrowers or industries can transmit losses to the intermediary.

**Limitations:** anecdotal cases do not establish the frequency of these mechanisms. The historical legal structure is specific to Britain.

### Chapter IV — The Bank Charter Act of 1844, and Its Suspensions
Straker explains the separation of the Bank of England's Issue and Banking Departments, the note-issue rules, weekly reporting, and the suspensions during the crises of 1847, 1857, and 1866. He stresses the debate over whether a rigid rule can become dangerous when liquidity demand rises suddenly. He recounts how the permission to exceed the ordinary note-issue limit could calm a panic, and in some cases the permission itself mattered even before a large excess issue occurred.

**Mechanisms**
- A rigid constraint can become procyclical when the system needs flexibility.
- Credible access to emergency liquidity can affect expectations and coordination.
- The perceived availability of liquidity can matter before it is actually drawn.
- A crisis can be caused by the interaction of speculative overextension, funding withdrawal, and external shocks.

**Limitations:** historical gold convertibility and bank-note issuance are not equivalent to modern exchange margin systems, stablecoin settlement, or perpetual-futures funding.

### Chapter V — The Development of London as the Financial Centre of the World
Straker attributes London's role to trade networks, institutional trust, geography, shipping, industry, legal and political conditions, and the ability to settle transactions between third countries through London. He explains how financial intermediation can arise from network position, not merely from local trading volume.

**Mechanisms**
- A financial centre's importance can derive from its network centrality and settlement connections.
- Intermediary hubs can connect otherwise weakly connected markets.
- Liquidity and information can concentrate around a hub because many flows pass through it.

**Limitations:** the chapter is a historical account with a national perspective. The claim that London was uniquely central is not independently tested here.

### Chapter VI — Factors of the Money Market
This is one of the book's most useful chapters. Straker defines the money market as an aggregation of dealers in money, not a physical exchange. He identifies the main participants: joint-stock and private banks, bill-brokers, government, the India Government, the Stock Exchange, and foreign banks. He describes how balances move between these participants and how a temporary absorption of funds can harden money-market rates.

**Mechanisms**
- The system's liquidity depends on where balances sit, not simply on the total amount of money.
- Intermediaries can transform, redistribute, and temporarily immobilize funds.
- A large security issue or government payment can draw balances away from lenders and tighten short-term funding.
- Participants are interdependent: one institution's withdrawal can force another to seek a backstop.

**Radar translation:** represent spot, perpetual futures, collateral, exchange venues, stablecoin settlement, and market-maker inventory as distinct nodes. Only add an edge when a flow or dependency is observed; do not infer hidden transfers from price correlation alone.

### Chapter VII — The Bank Return
Straker interprets the Bank of England's weekly statement. He distinguishes the Issue Department from the Banking Department, discusses active note circulation, public deposits, other deposits, bankers' balances, government securities, other securities, and the reserve. He notes seasonal effects from tax collection and government disbursements. A particularly important observation is that during ordinary times higher “Other Deposits” may indicate plentiful funds and lower rates, whereas during a period of alarm those deposits can rise at the central bank at the same time that private banks' loanable funds shrink and market rates rise.

**Mechanisms**
- The same balance-sheet variable can mean different things in calm and stressed regimes.
- A movement into a central reserve institution may be precautionary hoarding rather than evidence of system-wide abundance.
- Public-sector cash flows can change private-sector funding conditions through settlement balances.
- Aggregate balance-sheet labels may hide distinct components and flows.
- A reserve ratio is meaningful only with the correct liability definition, institutional boundary, and timing.

**Radar translation:** avoid interpreting a rise in a single proxy (such as stablecoin supply, exchange balances, or OI) as automatically bullish or bearish. Condition its meaning on regime, counterpart variables, and the destination/source of the flow.

### Chapter VIII — The Growth of Joint-Stock Banks
Straker describes the growth of larger banks, the decline in the number of institutions through mergers, the expansion of branches, and the increase in deposits and assets. He compares the growth of deposits, capital, reserves, cash/bank balances, investments, and advances.

**Mechanisms**
- Institutional consolidation can increase scale and geographic reach while changing concentration.
- More branches can widen access to funding but also increase interdependence.
- Growth in liabilities should be compared with the growth and quality of liquid assets, not considered in isolation.

**Limitations:** the numerical comparisons refer to British banks in 1892–1902. They are historical observations, not current benchmarks.

### Chapter IX — Joint-Stock Bank Balance Sheets
This chapter develops a hierarchy of assets by practical liquidity. Cash and central-bank balances form the first line of defence; call/short loans and investments are further layers; bills, customer advances, and premises are progressively less readily available. Straker warns that assets may not be saleable during a panic even if they have a quoted or accounting value. He also warns about concentration in one security class or a few large borrowers. “Window dressing” is discussed as a possible distortion in balance-sheet snapshots, although Straker explicitly says it should not be assumed to be universal.

**Mechanisms**
- Liquidity is state-dependent and cannot be inferred from an accounting label alone.
- Asset quality, maturity, concentration, and executable market depth matter.
- A borrower can become dependent on repeated refinancing, turning a nominally temporary advance into a structural exposure.
- Correlated collateral declines can weaken both borrower and lender simultaneously.
- Snapshot reporting can hide intra-period variation.

**Radar translation:** distinguish displayed depth from depth that replenishes after trades; distinguish current liquidity from stress liquidity; record observation time and data source; avoid treating visible order-book quantity as guaranteed executable supply.

### Chapter X — The Bill-Brokers
Bill-brokers act as specialist intermediaries between banks and merchants. They select and assess bills, borrow from banks, and provide a market for bills. Their business is funded largely by short-term bank loans. If banks simultaneously call those loans, brokers may be unable to repay from ordinary sources and may need the central bank.

**Mechanisms**
- Market liquidity can depend on specialist intermediaries' access to funding.
- A lender's withdrawal can force a liquidity provider to sell assets or seek emergency funding.
- The same collateral may circulate through several intermediaries; the network can appear liquid in normal conditions but become fragile when many lenders act together.
- Funding maturity mismatch can transform a localized withdrawal into a market-wide rate shock.

**Radar translation:** investigate whether liquidity providers withdraw or widen quotes as volatility, margin requirements, funding costs, or inventory pressure rise. Public order-book data does not reveal every market maker's funding constraints, so inferred intent must remain unknown.

### Chapter XI — The Clearing House
Straker explains how bilateral cheque and bill settlements were replaced by netting through a clearing house, with final balances settled through accounts at the Bank of England. He treats aggregate clearing values as a barometer of trade activity.

**Mechanisms**
- Netting can reduce gross settlement needs and the amount of cash required to settle many transactions.
- A network's gross activity and net settlement obligation are different quantities.
- Settlement infrastructure can improve efficiency while creating central nodes and dependencies.

**Limitations:** exchange matching, internal ledgering, custody, and on-chain settlement are not identical to a historical bank clearing house. A crypto exchange's internal netting is not observable from public OHLCV.

### Chapter XII — Foreign Exchanges
Straker explains foreign bills, mint par, import/export gold points, the supply and demand for drafts, arbitrage, short versus long exchange rates, interest differentials, and the effect of Bank Rate on international capital flows. He shows how cross-border capital can respond to both interest-rate differences and expected exchange-rate changes.

**Mechanisms**
- Relative prices across venues/currencies create arbitrage flows.
- Carry or yield differentials cannot be evaluated without currency/basis risk.
- Capital can move toward a venue when both yield and expected price convergence are favourable.
- Arbitrage can narrow price discrepancies, but it is constrained by transaction costs, settlement, capital, and access.

**Radar translation:** compare spot/perpetual basis, funding, stablecoin/fiat conversion, and cross-exchange price differences with timestamps and executable costs. Do not assume a theoretical arbitrage is executable or instantaneous.

### Chapter XIII — The Money Article of the Press
Straker argues that financial reporting should be read as a connected whole. A money-market article combines short-term funding rates, bill discounts, exchange rates, gold movements, Bank Return, clearing data, trade statistics, railway traffic, and Stock Exchange prices. The value lies in understanding how the facts interact, not merely reading the paragraph about a security one owns. He also cautions that quoted closing prices can be estimates and may not be executable for thinly traded securities.

**Mechanisms**
- Multiple information streams can describe different parts of the same economic system.
- Information becomes useful when temporal order and causal pathways are considered.
- A published quote is not necessarily a tradable price.
- Financial commentary compresses information and interpretation; readers must distinguish observation from the journalist's explanation.

**Radar translation:** preserve a timestamped event chain: publication, first detection, social attention, market activity, price response, and later commentary. Do not use post-move commentary as pre-move evidence.

### Chapter XIV — Conclusion
Straker returns to the fragility of an interconnected system. He criticizes the one-reserve arrangement, discusses the trade-off between profitability and safety, and warns that competition can encourage risk-taking and assets becoming tied up in less liquid uses. He notes the danger of excessive lending against one collateral class or to a few large borrowers.

**Mechanisms**
- Efficiency and resilience can conflict.
- Competition can compress margins and encourage risk accumulation.
- A network can be robust under ordinary flows but fragile under simultaneous stress.
- Liquidity reserves have an opportunity cost; institutions may underprovide them because the benefit is system-wide while the cost is private.

### Appendix — The Gold Reserve
The appendix presents a debate between J. Herbert Tritton's proposal for a separate bankers' gold fund and Mr. Cole's argument that a domestic capital subscription would not itself bring new gold into the country. Cole argues that gold must be attracted from abroad, and that larger permanent balances at the Bank of England would increase the reserve only according to the Bank's reserve ratio. The appendix makes the distinction between creating a financial claim and obtaining the underlying settlement asset especially clear.

**Mechanisms**
- A balance-sheet expansion or capital raise does not automatically create new external liquidity.
- The source and destination of funds matter.
- A reserve asset is useful only if it can be mobilized when required.
- System-wide resilience may be underfunded when no single participant wants to bear the full cost.

## 3. Claim register

| ID | Claim distilled from Straker | Type | Status from this source | Radar relevance | Main falsification / challenge |
|---|---|---|---|---|---|
| ST01 | Money-market liquidity is a network of institutions and balances, not a single pool. | System mechanism | T/H | Cross-venue liquidity graph | Test whether node/flow features add explanatory value over aggregate volume and volatility. |
| ST02 | Where balances are held can matter more than aggregate money supply. | Funding allocation | T/H | Capital/flow location | Need observable flows; do not infer hidden exchange balances. |
| ST03 | Short-term funding withdrawal can force intermediaries to seek emergency liquidity. | Funding fragility | T/H | Liquidity-provider withdrawal | Test order-book withdrawal, spread, depth, and impact around stress; funding constraints are often latent. |
| ST04 | A nominally callable loan may not be repayable during stress. | State-dependent liquidity | T/H | Executable depth vs displayed depth | Compare visible depth with realized slippage and replenishment during shocks. |
| ST05 | Asset quality and convertibility matter more than an accounting liquidity label. | Collateral/liquidity quality | T/H | Stress liquidity | Use executable costs and market depth, not labels or notional volume alone. |
| ST06 | Concentration in a collateral class or a few borrowers increases fragility. | Concentration risk | T/H | Asset/venue/position concentration | Test concentration metrics against tail outcomes; public data may not reveal beneficial ownership. |
| ST07 | Public cash-flow timing can tighten or loosen short-term funding. | Calendar/flow effect | H | Event/settlement seasonality | Test crypto funding settlements, unlocks, options expiries and stablecoin flows without assuming same mechanism. |
| ST08 | Centralized reserves can become a single point of failure. | Network topology | T/H | Venue concentration | Test cross-venue dependency and outage/withdrawal events; avoid treating a CEX as a central bank. |
| ST09 | Clearing/netting reduces gross cash requirements. | Settlement mechanism | T/H | Gross vs net activity | Public trade data rarely reveals internal netting; do not estimate without evidence. |
| ST10 | Interest/yield differentials can attract capital, subject to exchange risk. | Carry/arbitrage | T/H | Funding/basis and capital rotation | Include basis, fees, transfer time, counterparty and funding risk. |
| ST11 | Financial news is most useful when read as an integrated system. | Information processing | T/H | News/social/market event chain | Test incremental predictive value of timestamped information over price/volume baselines. |
| ST12 | Published prices may not be executable in thin markets. | Market quality | T/H | Slippage and execution realism | Compare quotes with trades and order-book walk; include latency and order size. |
| ST13 | Competition can encourage risk-taking and underinvestment in reserves. | Incentive mechanism | H | Market-maker fragility | Directly observe only proxies; do not infer private incentives from spread changes alone. |
| ST14 | Creating a claim or raising capital is not the same as attracting external settlement assets. | Balance-sheet distinction | T/H | Stablecoin/collateral supply | Define the asset and issuer boundary; avoid double-counting internal transfers. |

## 4. Internal tensions and cautions

### C01 — More central-bank deposits can mean abundance or fear
In ordinary conditions, higher “Other Deposits” can indicate funds are plentiful. In a crisis, the same line can rise because banks and customers are hoarding balances at the central bank, while private lending capacity contracts and market rates rise.

**Resolution:** the sign of a balance-sheet variable is regime-dependent. Use conditional interpretation and counterpart variables.

### C02 — “Call money” is not always liquid
A loan may be contractually callable, but the borrower may not be able to repay if the collateral is illiquid or its own funding disappears.

**Resolution:** legal maturity, expected repayment, and stress-executable liquidity are separate fields.

### C03 — A high reserve ratio does not guarantee a robust system
A reserve can be exposed to external demands, concentrated at one institution, or inadequate relative to correlated withdrawals.

**Resolution:** measure the network and stress scenario, not a single ratio.

### C04 — High trading/clearing activity is not identical to liquidity
Clearing volume can indicate economic activity, but a large gross turnover may coexist with a small or unstable net liquidity buffer.

**Resolution:** keep activity, depth, spread, net flow, and execution cost as separate measurements.

### C05 — More funding can improve liquidity or increase fragility
Borrowed funds may support market-making and trading under normal conditions, but leverage and short maturity can amplify withdrawals and forced selling under stress.

**Resolution:** test the interaction of funding conditions, leverage/positioning, and executable depth. Do not label high OI or high volume as automatically good or bad.

## 5. Independent modern evidence: what transfers and what does not

This section is external literature cross-checking, not part of Straker's book.

### EVIDENCE A — Funding liquidity and market liquidity can reinforce each other
Brunnermeier and Pedersen (2009), *Review of Financial Studies*, develop a model in which traders' funding liquidity affects the market liquidity they can provide, while market liquidity affects funding conditions and margin requirements. Under certain conditions, the interaction produces liquidity spirals. This gives a modern theoretical foundation for Straker's intermediary/funding mechanism. It does not prove that the same parameters or institutions exist in crypto. https://doi.org/10.1093/rfs/hhn098

### EVIDENCE B — Short-term secured funding can experience a run
Gorton and Metrick (2012), *Journal of Financial Economics*, study the 2007–2008 repo crisis. They connect counterparty-risk concerns, collateral values, repo rates, and rising haircuts. This supports the broader mechanism that collateral quality and funding availability can reinforce each other. It is evidence about securitized banking, not a direct model of crypto perpetual futures. https://doi.org/10.1016/j.jfineco.2011.03.016

### EVIDENCE C — Bitcoin liquidity has crypto-specific determinants
Brauneis, Mestel, Riordan, and Theissen (2022), *Journal of Empirical Finance*, study BTCUSD order-book data from three large crypto exchanges. They report that liquidity is related to same-exchange past liquidity, crypto-market-wide liquidity, volatility, and blockchain transfer fees; in their sample, it is not related to broader financial-market liquidity. This cautions against assuming that traditional broad-market liquidity variables necessarily explain crypto liquidity. https://doi.org/10.1016/j.jempfin.2022.08.004

### EVIDENCE D — Perpetual futures can spill over into spot market quality
Ruan and Streltsov's working paper (current version November 2024) studies high-frequency order-book data from 2017–2023 and reports that perpetual futures increase spot trading volume while widening quoted spreads, with patterns around funding settlement hours and funding fee magnitude. This is a working paper, not to be treated as settled consensus; it is nevertheless a directly relevant hypothesis source for separating spot and perpetual markets. https://qihongruan.github.io/papers/Perpetuals_Nov2024.pdf

### EVIDENCE E — Intraday crypto order-book liquidity varies across venues and assets
Angerer, Gramlich, and Hanke (2025), *Journal of Risk and Financial Management*, analyze intraday liquidity across crypto exchanges and report that order-book variation is related to liquidity measures and trading costs. The paper supports venue-specific liquidity measurement, but it does not establish a universal depth threshold or a pre-move signal. https://doi.org/10.3390/jrfm18030124

### EVIDENCE F — Recent working papers point to stress-state liquidity changes, but need replication
Recent 2026 preprints describe hidden liquidity during a Bitcoin perpetual liquidation cascade, liquidity recovery after the October 2025 event, and order-book depth changes after large shocks. These are working papers or independent research, not peer-reviewed consensus. Treat them as candidate case studies and methods to reproduce, not as established facts. Example: Lim (2026), *Hidden Liquidity, Displayed Depth, and Execution Risk During a Bitcoin Perpetual Futures Liquidation Cascade*; Ahmed (2026), *Order-Book Depth after Large Price Shocks*. https://doi.org/10.2139/ssrn.6891658 and https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7736941

**Synthesis:** modern research supports the importance of funding constraints, collateral, order-book depth, volatility, and venue-specific liquidity. It also warns against a simplistic mapping: Bitcoin liquidity can have crypto-specific drivers, and perpetual-futures activity can affect spot spreads in ways that aggregate volume alone would miss.

## 6. What is retained, revised, rejected, and left open

### Retain as useful mechanisms
- Liquidity is located within a network; the destination and timing of funds matter.
- Market liquidity and funding liquidity can reinforce one another.
- The convertibility of assets changes under stress.
- Intermediary withdrawal can create liquidity gaps.
- Concentration and maturity mismatch can create fragility.
- Public reports and market prices must be timestamped and interpreted in context.
- A published quote or visible order-book quantity is not guaranteed execution.

### Revise before using
- “Money in the market” becomes observable venue-specific funding, collateral, stablecoin/fiat conversion, and executable liquidity measures.
- “Reserve” becomes a set of distinct buffers: order-book depth, stablecoin settlement availability, margin collateral, exchange insurance resources where public, and market-maker inventory proxies. These are not interchangeable.
- “Call money” becomes a hypothesis about short-term funding withdrawal, not a direct crypto field.
- “Foreign exchange arbitrage” becomes cross-venue spot/perpetual basis and stablecoin/fiat conversion after costs, latency, transfer risk, and counterparty risk.
- “Clearing volume” becomes gross turnover versus net order-flow/settlement where observable; do not assume internal exchange netting can be reconstructed.

### Reject as unsupported for crypto
- The Bank of England's historical reserve ratios as crypto thresholds.
- The gold points, Bank Rate rules, or gold-standard policy as direct crypto mechanics.
- The assumption that a large exchange is a lender of last resort.
- The assumption that displayed depth is always executable or that all visible liquidity is independent.
- Any claim that the book establishes a profitable signal, market top/bottom, or universal liquidity threshold.

### Leave open
- Whether funding stress consistently precedes visible depth withdrawal in crypto perpetuals.
- Whether spot/perpetual divergence identifies early fragility before a price cascade.
- Whether liquidity replenishment after aggressive flow distinguishes absorption from temporary quote withdrawal.
- Whether stablecoin/fiat conversion frictions lead or lag cross-venue liquidity changes.
- Whether market-wide liquidity contraction predicts asset-specific false breakouts or failed continuation.
- Whether periodic funding/settlement windows create reproducible intraday liquidity patterns across venues and assets.

## 7. New Momentum Radar research constructs suggested by Straker

These are new project design candidates, not validated indicators and not a composite score.

### L01 — Liquidity Location and Transfer Map
Represent each observable venue/market as a node:
- spot venue and symbol;
- perpetual venue and contract;
- stablecoin/fiat conversion route;
- public collateral/settlement asset where identifiable;
- cross-venue basis/transfer edge where directly observable.

Record flow amount, timestamp, direction, source, destination, data latency, and confidence. Unknown edges remain unknown.

### L02 — Executable Liquidity vs Displayed Liquidity
Measure separately:
- best bid/ask spread;
- depth within fixed basis-point bands;
- order-book walk cost for standardized notional sizes;
- depth replenishment after trades;
- cancellations/additions and quote persistence where captured;
- realized slippage versus snapshot-implied slippage;
- cross-venue consistency.

A single snapshot is not a stress-liquidity guarantee.

### L03 — Funding/Depth Coupling
Test whether changes in funding, open interest, basis, liquidation activity, and margin/positioning proxies are associated with:
- subsequent depth withdrawal;
- spread widening;
- increased impact per unit of aggressive flow;
- slower depth replenishment;
- greater cross-venue divergence.

Keep spot and perpetuals separate and align timestamps.

### L04 — Liquidity Absorption and Recovery
After a burst of aggressive buy/sell flow, measure:
- signed order-flow imbalance;
- price progress per unit of aggressive notional;
- depth consumed;
- depth replenished;
- spread recovery;
- price reversal or continuation.

This is the microstructure bridge between Straker's liquidity network and Selden's effort-versus-result idea.

### L05 — Stress-Conditional Funding Availability
A proxy framework for the difference between calm and stressed conditions:
- funding rate and funding change;
- OI change;
- basis and mark/index divergence;
- liquidation activity;
- depth and spread;
- exchange/venue concentration;
- stablecoin conversion or transfer frictions where reliable.

No one variable is a direct measure of private market-maker solvency.

### L06 — Information-to-Liquidity Timeline
For each catalyst or news event, record:
- publication UTC;
- first detection UTC;
- retrieval UTC;
- first observable liquidity change;
- first order-flow change;
- first price change;
- follow-through or reversal.

This directly extends Straker's “Money Article” principle into the project's news/social evidence chain.

## 8. Proposed testable hypotheses

| ID | Hypothesis | Null / comparison | Key controls |
|---|---|---|---|
| ST-H1 | In crypto perpetuals, a deterioration in funding/positioning conditions is followed by lower executable depth or wider spreads. | No incremental relation beyond volatility and market-wide moves. | Venue, asset, time-of-day, volatility, BTC regime, event overlap. |
| ST-H2 | Depth replenishment after aggressive flow distinguishes durable absorption from temporary displayed liquidity. | Replenishment adds no information beyond initial depth and volume. | Order size, spread, volatility, venue, snapshot lag. |
| ST-H3 | Spot/perpetual divergence plus depth deterioration identifies more fragile moves than spot price/volume alone. | No improvement over spot-only baseline. | BTC return, funding, OI, asset liquidity, market-wide shock. |
| ST-H4 | High OI with declining executable depth is associated with larger adverse price impact during stress. | No interaction between OI and depth. | Volatility, volume, spread, venue and asset fixed effects. |
| ST-H5 | Funding-settlement windows have repeatable effects on spot spreads or depth for assets with active perpetual markets. | No time-of-cycle effect after time-of-day controls. | Venue, asset, weekday, volatility, funding magnitude. |
| ST-H6 | Cross-venue liquidity divergence precedes or accompanies failed continuation more often than successful continuation. | No difference versus matched control events. | Asset, market regime, venue coverage, quote currency. |
| ST-H7 | Liquidity and news/social information jointly improve early-movement classification over price/volume baselines. | No incremental out-of-sample improvement. | Publication timing, source quality, market-wide shocks, multiple testing. |

All seven are hypotheses only. Before testing, specify exact formulas, event windows, sample universe, data rights, baselines, controls, and falsification criteria. No thresholds are set here.

## 9. Integration with the current project architecture

- **Terazi:** Straker strengthens the distinction between the size of a flow and the market's capacity to absorb or finance it.
- **Kalabalık Yükü:** the number of participants, public attention, directional positioning, and actual available liquidity must remain separate measurements.
- **PTM-YT:** the activity/effort layer should be linked to executable depth and funding constraints, not just candle volume.
- **MR-19 (proposed):** market response efficiency and asymmetry can include stress-conditioned liquidity and spot/perpetual divergence as candidate explanatory variables.
- **Reaction Chain v2:** funding/position pressure may be a precondition; depth/flow change may be activation; price response is reaction; cross-venue propagation is continuation; liquidity collapse or replenishment is terminal-state evidence.
- **No composite score:** keep liquidity location, funding, depth, order flow, attention, and price response as separate panels until their independent contribution is demonstrated.

No new MR module number is assigned in this review. The master roadmap and current module registry must be checked before adding one.

## 10. Data and connector boundary

The project repository's current Phase 0.3 records state that the data-rights exit gate has not passed:
- Binance Vision archive remains on rights hold for this project use.
- Binance public Spot REST is technically accessible, but terms for the intended historical research, retention, and publication use remain under review.
- Massive historical access is entitlement-limited for some older periods; its coverage is not continuous 2016–2026.
- Raw historical data must not be bulk-acquired or persisted until the permitted route and use are documented.
- Spot and derivatives remain separate.
- No OKX CryptoScalp Pro code, parameters, logs, or integration were changed.

The connector catalogue exposes useful Binance spot klines, order-book snapshots, aggregate trades, and futures funding/OI/depth endpoints, and Massive exposes endpoint discovery and market-data functions. Their technical availability does not override rights, plan entitlements, rate limits, or data-retention restrictions. This review therefore used the archived book and selected literature only; it did not call Binance or Massive market-data endpoints.

## 11. Final disposition

**Source-reading status:** full text inspected across all 14 chapters and the Gold Reserve appendix.  
**Bibliographic status:** third edition (1920) confirmed; first publication June 1904.  
**Claim coding:** first-pass claim register completed.  
**External evidence:** selected modern literature cross-checked; not a systematic review.  
**Doctrine status:** no Straker ratio, gold-standard rule, or historical threshold is promoted to a crypto rule.  
**Operational status:** no trading signal, order, strategy change, or OKX CryptoScalp Pro integration is authorized.

The principal lesson is that liquidity is not merely a quantity. It is a conditional ability to transfer value through a network, at a given time, under a given level of stress, without unacceptable price impact. The research task is to measure that ability from observable crypto-market evidence and to preserve the distinction between what is seen, what is inferred, and what remains hidden.

## References

1. Straker, F. (1904; 3rd ed. 1920). *The Money Market*. Methuen & Co. Ltd. Project Gutenberg eBook #61605. Original first publication June 1904; second edition January 1911; third edition 1920.
2. Brunnermeier, M. K., & Pedersen, L. H. (2009). Market Liquidity and Funding Liquidity. *The Review of Financial Studies*, 22(6), 2201–2238. https://doi.org/10.1093/rfs/hhn098
3. Gorton, G., & Metrick, A. (2012). Securitized Banking and the Run on Repo. *Journal of Financial Economics*, 104(3), 425–451. https://doi.org/10.1016/j.jfineco.2011.03.016
4. Brauneis, A., Mestel, R., Riordan, R., & Theissen, E. (2022). Bitcoin Unchained: Determinants of Cryptocurrency Exchange Liquidity. *Journal of Empirical Finance*, 69, 106–122. https://doi.org/10.1016/j.jempfin.2022.08.004
5. Ruan, Q., & Streltsov, A. (2024 version). Perpetual Futures Contracts and Cryptocurrency Market Quality. Working paper, current version November 2024. https://qihongruan.github.io/papers/Perpetuals_Nov2024.pdf
6. Angerer, M., Gramlich, M., & Hanke, M. (2025). Order Book Liquidity on Crypto Exchanges. *Journal of Risk and Financial Management*, 18(3), 124. https://doi.org/10.3390/jrfm18030124
7. Lim, B. C. (2026). Hidden Liquidity, Displayed Depth, and Execution Risk During a Bitcoin Perpetual Futures Liquidation Cascade. SSRN working paper. https://doi.org/10.2139/ssrn.6891658
8. Ahmed, S. (2026). Order-Book Depth after Large Price Shocks: A Pre-specified Event Study of Crypto Perpetual Futures. SSRN working paper. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7736941
