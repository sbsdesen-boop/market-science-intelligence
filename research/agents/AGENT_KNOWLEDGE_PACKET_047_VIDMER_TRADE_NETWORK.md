# Agent Knowledge Packet 047 — Vidmer et al.: Prediction in Trade Networks via Fitness and Similarity

**Source:** Vidmer et al., *Prediction in complex systems: the case of the international trade network*, Physica A 436 (2015).
**Archive:** `research/book_archives/1511.05404.pdf`
**Git blob SHA-1:** `bf10a52b9eb52472a02adfbb5839ef7740e9985c`
**Review:** `FULLTEXT_REVIEW_060_VIDMER_TRADE_NETWORK_PREDICTION.md`

## Provenance
Network science, peer-reviewed Physica A. Full text read.

## Concepts and Candidate Mappings
- **Fitness-Similarity Metric:** Outperforms basic diffusion in bipartite networks.
- **Market Mapping:** Map "Countries" to "Traders/Whales" and "Products" to "Tokens/Assets". Fitness = historical consistency/capital; Similarity = asset correlation/fundamental overlap.
- **Danger:** Overfitting the "fitness" metric to past bull market performance, which may not predict bear market behavior.

## VID-H1 — OPEN / NOT TESTED
(See Review 060). Requires on-chain wallet interaction data and asset correlation matrices.

## Evidence and Action Boundary
No market data analysis. No hypothesis promoted.



## Scientific Audit Addendum — 2026-12-15

### Agent-safe interpretation
- The source is a yearly **country–product export-link prediction** study (65 countries, 770 products; RCA≥1 defines links), not a trader or asset-price model.
- Heat/mass diffusion operates on a bipartite country–product graph. Country fitness and product complexity are iterative network scores; product proximity is conditional co-export association, not return correlation.
- The paper's “causality” score is a temporal conditional probability that a country newly adds product \(\alpha\) given it currently exports \(\beta\). It does not identify a causal effect.
- The best reported causality+hybrid result is approximately ranking score \(r=0.3\), precision@20 \(=0.11\), about four times random precision. The target is a future export link, not price or investment return.

### Required correction to prior mapping
“Wallet/trader fitness = capital consistency or win rate” and “asset similarity = return correlation/fundamental overlap” are proposed analogies only. They are not the paper's definitions or validated financial features. The paper does not predict wallet purchases, token prices or momentum.

### Evidence labels
- **Verified:** temporal link prediction in the studied international trade network.
- **Hypothesis:** point-in-time investor–asset or protocol–asset graph features may rank future new links.
- **Not established:** crypto price prediction, profitable trading, causal asset transitions or validated wallet fitness.

### Test contract (prospective only)
Define one edge type and prediction horizon; construct features only from data available before each cutoff; use chronological rolling splits, frozen parameters, leakage embargoes, and persistence/popularity/random baselines. Report precision@L, recall@L and ranking quality. Keep link prediction separate from realized-return evaluation and include costs if returns are tested. No historical crypto data, backtest, or bot integration is authorized by this packet.
