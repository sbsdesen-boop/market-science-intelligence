# Agent Knowledge Packet 029 — Butler: Floating Supply, Positioning, and Market Fragility

**Numbering note:** formerly 017; renumbered to 029 to resolve collision with the two Gilbreth packets. Review reference unchanged (Review 017 belongs to the Butler source review, a separate numbering series).
**Source:** J. J. Butler, *Successful Stock Speculation* (1922).  
**Archive Path:** `research/book_archives/pg26841-images.html`  
**Blob SHA:** `4a424d088d8b97414c7ff50f6d1ada6ae5070127`  
**Review Reference:** `FULLTEXT_REVIEW_017_BUTLER_SUCCESSFUL_STOCK_SPECULATION.md`

## 1. Provenance & Scope (Role A: Knowledge)
- **Nature of Source:** Early 20th-century commercial advisory text. Focuses on practical market mechanics: floating supply, short interest, margin conditions, and the mechanics of manipulation.
- **Limitations:** Written for the NYSE ticker-tape era. Does not account for modern algorithmic market making, perpetual swaps, or on-chain token unlocks. 
- **Rights Status:** Project Gutenberg public domain (USA); local jurisdiction caveat applies. Not an empirical scientific paper; a practitioner's heuristic guide.

## 2. Operational Hypotheses for Momentum Radar (Role B: Technical Science)
Butler's core insight is that price movement is not driven by total shares, but by the *actively tradable float* under specific margin conditions. We translate this into falsifiable crypto hypotheses:

- **Hypothesis BUT-H1 (Floating Supply Squeeze):**  
  *Claim:* A small amount of aggressive buying can cause a disproportionate price spike if the "floating supply" is locked up or heavily shorted.  
  *Crypto Proxy:* Low exchange reserves + High Open Interest (OI) + Positive Funding Rate + Sudden spike in aggressive buy market orders.  
  *Falsifier:* If the above conditions are met but price impact (slippage) remains low, the hypothesis fails (indicating hidden maker liquidity or spoofing).

- **Hypothesis BUT-H2 (Margin Fragility & Forced Covering):**  
  *Claim:* Markets decline fastest not when sellers are most numerous, but when leveraged buyers are forced to liquidate, removing the "bid" support entirely.  
  *Crypto Proxy:* Rapid price drop coinciding with a spike in long liquidation volume, while the order book bid depth (top 5 levels) collapses to near-zero.  
  *Falsifier:* If long liquidations occur but bid depth replenishes instantly and price stabilizes, the "fragility" narrative is rejected.

- **Hypothesis BUT-H3 (The "Insider" Accumulation Illusion):**  
  *Claim:* Apparent "support" at a specific price level may not be a single manipulator, but the aggregate of many independent scale orders, which can be withdrawn instantly.  
  *Crypto Proxy:* High limit order density at a round number, coupled with a high order cancellation-to-trade ratio (spoofing metric) when price approaches within 0.5%.  
  *Falsifier:* If limit orders at the support level are actually executed (high fill rate) rather than canceled, it represents genuine absorption, not an illusion.

## 3. Adversarial Red-Team Audit (Role C — same-session manual pass; NOT independent validation)
- **Anachronism Risk (FAIL as direct rule):** Butler's concept of "borrowing stock to sell short" does not map 1:1 to crypto perpetual funding mechanisms. The *economic effect* (downward pressure from leveraged shorts) is similar, but the *mechanics* are entirely different. 
- **Data Availability (NOT TESTED):** Testing BUT-H1 and BUT-H2 requires high-frequency L2/L3 order book data and liquidation feeds, which are currently marked as `BLOCKED_BY_RIGHTS_REVIEW` in the BK-003 matrix. We cannot test this with OHLCV alone.
- **Narrative Bias (PASS with caution):** Butler occasionally attributes market moves to "manipulators" without proof. The agent must strictly separate *observable order flow anomalies* from *unprovable intent*. We measure the *effect* of the float, not the *motive* of the holder.

## 4. Agent Task Handoff (Orchestrator Reconciliation)
- **BK-002 (Provenance):** Log Butler's specific page references for "floating supply" to ensure accurate citation if this packet is ever promoted to a tested doctrine.
- **BK-003 (Universe):** Flag that testing BUT-H1/BUT-H2 requires explicit approval for L2 order book and liquidation data ingestion.
- **BK-004 (Technical):** Define the exact mathematical formula for "Effective Floating Supply" in crypto (e.g., Total Supply - Illiquid Staking - Exchange Reserves).
- **BK-009 (Validation):** Design a surrogate test: Can we detect "floating supply squeezes" using only OHLCV and volume proxies, or is L2 data strictly mandatory? 

**Status:** `OPEN / NOT TESTED`. This packet provides conceptual scaffolding, not a trading signal.
