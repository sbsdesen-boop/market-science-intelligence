# FULLTEXT REVIEW 056 — Biondo, Pluchino & Rapisarda, Order Book, Financial Markets, and Self-Organized Criticality (2016)

**Review date:** 2026-12-15
**Status:** Full text read (18 pages). Manual sequential A/B/C lenses in ONE assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Authors:** Alessio Emanuele Biondo, Alessandro Pluchino, Andrea Rapisarda (Univ. of Catania)
- **Title:** *Order Book, Financial Markets, and Self-Organized Criticality*
- **arXiv:** 1602.08270v1 [q-fin.TR], 26 February 2016
- **Archive path:** `research/book_archives/1602.08270.pdf`
- **Git blob SHA-1:** `721a148e3e05618e1f4455855a56836713a7c862` (1,804,091 bytes)
- **Peer review:** Preprint.

## Role A — Knowledge & Provenance
**PASS.** Source identity verified. Agent-based computational finance combining order book microstructure with self-organized criticality (SOC).

## Role B — Scientific Concepts
- **OB-CFP Model:** Simple limit order book (1-share orders, no cancellations) + fundamentalists, chartists, and random traders.
- **Price Formation:** New price = last transaction price + δ·(market imbalance).
- **SOC Dynamics:** Information cascades on a small-world network. Agents exceeding an information threshold transmit status to neighbors, generating power-law distributed avalanches.
- **Key Findings:** Markets shift from periodic to intermittent regimes endogenously. Returns exhibit fat tails (q-Gaussian). Random traders dampen volatility and delay the transition to intermittency.

## Role C — Red-Team & Orchestrator Reconciliation
- **Market transfer:** **PASS WITH CAVEATS.** Directly about financial markets, but simplifications are severe (1-share orders, no cancellations, single asset).
- **Adopt:** Order book imbalance drives price; SOC can generate fat tails without external shocks; noise trading may stabilize markets.
- **Refuse:** No quantitative thresholds extracted. Model is illustrative, not calibrated to real data.

## Candidate Hypotheses (OPEN / NOT TESTED)
- **BPR-H1:** Price changes are proportional to order book imbalance.
- **BPR-H2:** Financial markets exhibit power-law distributed avalanche sizes without external shocks.
- **BPR-H3:** Information cascades on trader networks generate fat-tailed return distributions.
- **BPR-H4:** Noise trading (random buy/sell/hold) reduces volatility.
- **BPR-H5:** Markets can shift regimes endogenously, triggered by internal liquidity changes.

## Evidence and Action Boundary
No market data analysis performed. No model fit or backtest. Manual sequential role passes in one session.
