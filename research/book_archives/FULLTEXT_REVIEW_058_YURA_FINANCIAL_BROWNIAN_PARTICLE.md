# FULLTEXT REVIEW 058 — Yura et al., Financial Brownian Particle in the Layered Order Book Fluid (2014)

**Review date:** 2026-12-15
**Status:** Full text read. Sequential manual A/B/C lenses in ONE assistant session; reviewer independence is NOT claimed.

## Source Identity and Scope
- **Authors:** Yoshihiro Yura, Hideki Takayasu, Didier Sornette, Misako Takayasu
- **Title:** *Financial Brownian particle in the layered order book fluid and Fluctuation-Dissipation relations*
- **Venue:** Physical Review Letters 112, 098703 (2014)
- **arXiv:** 1401.8065v1 [q-fin.TR], 31 January 2014
- **Archive path:** `research/book_archives/1401.8065.pdf`
- **Git blob SHA-1:** `a3c25f66119f01a2e65757c6bfa5431b889b104a` (Verified)
- **Peer review:** Published, peer-reviewed.

## Role A — Knowledge & Provenance
**PASS.** Source identity, venue, and peer-review status verified. This is an econophysics paper modeling price dynamics as a Brownian particle in a fluid (the order book).

## Role B — Scientific Concepts
- **Order Book as Fluid:** The limit order book is modeled as a fluid of particles (orders). The mid-price is a "Brownian particle" immersed in this fluid.
- **Layered Interactions:** Inner-layer (near best bid/ask) has strong, short-memory correlation. Outer-layer has weaker, long-memory correlation.
- **Fluctuation-Dissipation Relation (FDR):** A fundamental theorem in statistical physics linking the fluctuations of a system (price volatility) to its response to external perturbations (market impact/liquidity drag). The paper validates FDR in empirical market data.

## Role C — Red-Team & Orchestrator Reconciliation
- **Market transfer:** **PASS WITH HIGH POTENTIAL.** Unlike pure topology papers, this directly models market microstructure.
- **Adopt:** The FDR provides a rigorous mathematical link between volatility (fluctuation) and liquidity/impact (dissipation). 
- **Refuse:** Do not assume the "fluid" analogy holds perfectly during extreme, non-stationary market shocks (flash crashes).

## Candidate Hypotheses (OPEN / NOT TESTED)
- **YUR-H1:** Price impact of a market order is proportional to the "drag coefficient" of the surrounding order book fluid (liquidity depth).
- **YUR-H2:** The Fluctuation-Dissipation Relation holds in crypto markets during normal regimes, but breaks down during extreme volatility (indicating a phase transition).

## Evidence and Action Boundary
No market data analysis performed. No hypothesis promoted. Manual sequential role passes in one session.
