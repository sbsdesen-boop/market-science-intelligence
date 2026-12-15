# Agent Knowledge Packet 045 — Yura et al.: Financial Brownian Particle and Fluctuation-Dissipation

**Source:** Yura, Takayasu, Sornette, Takayasu, *Financial Brownian particle in the layered order book fluid*, PRL 112 (2014).
**Archive:** `research/book_archives/1401.8065.pdf`
**Git blob SHA-1:** `a3c25f66119f01a2e65757c6bfa5431b889b104a`
**Review:** `FULLTEXT_REVIEW_058_YURA_FINANCIAL_BROWNIAN_PARTICLE.md`

## Provenance
Econophysics, peer-reviewed PRL. Full text read. Direct market microstructure relevance.

## Concepts and Candidate Mappings
- **Fluctuation-Dissipation Relation (FDR):** Links price volatility (fluctuation) to market impact/liquidity (dissipation). 
- **Market Mapping:** Can be used to estimate hidden liquidity or predict price impact based on observed volatility, or vice versa.
- **Danger:** Assuming FDR holds during non-stationary, adversarial market regimes (e.g., liquidation cascades).

## YUR-H1 & YUR-H2 — OPEN / NOT TESTED
(See Review 058). Requires high-frequency order book data to test. Rights-gated.

## Evidence and Action Boundary
No market data analysis. No hypothesis promoted.



## Scientific Audit Addendum — 2026-12-15

### Agent-safe interpretation
- Direct evidence is limited to the paper's EBS USD/JPY order-book sample. It reports depth-dependent order-flow/price-velocity correlations, inner/outer memory differences, and order-history lifetime distributions; it does **not** report a prospective price forecast or trading test.
- The mid-price is the modeled Brownian particle; resting limit orders are the modeled fluid. The inner/outer boundary \(\gamma_c=18\) is sample-specific. One tick is about 1.6 seconds on average; 100 ticks is about 160 seconds.
- The authors' FDR claim follows a spectral response-kernel construction and Langevin-form equation. Do not restate it as an independently measured conventional noise–friction identity: the paper does not show a separate noise-autocorrelation equality test, and its \(G(t)\) is not simple white noise. Printed rounded \(\phi_0,\delta\) do not reproduce \(\mu=2.2\) exactly.

### Evidence labels
- **Verified:** contemporaneous/lagged empirical associations and order-history categories in the studied USD/JPY data.
- **Hypothesis:** similar depth/lifetime features may be observable in crypto and may add incremental explanatory or predictive information.
- **Not established:** leading signal, direction prediction, causal drag, crypto FDR, cross-venue or cross-regime generality.

### Test contract (prospective only)
Requires event-level order IDs and add/modify/cancel/execute events. Define venue, instrument, clock, depth bands, horizons and metrics in advance; fit cutoffs on training data only; calculate each feature only from events already observed; use chronological walk-forward and untouched holdout; compare simple baselines; include latency, fees, slippage, regime/venue splits and uncertainty. Never transfer the paper's 18-pip boundary or tick constants mechanically. No historical crypto data, backtest, or bot integration is authorized by this packet.
