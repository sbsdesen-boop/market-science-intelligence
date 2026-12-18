# Agent Knowledge Packet 046 — Gao et al.: Information Flow During Emergencies

**Source:** Gao et al., *Quantifying Information Flow During Emergencies*, Sci Rep 4 (2014).
**Archive:** `research/book_archives/1401.1274.pdf`
**Git blob SHA-1:** `d11ab160c8fadb35e74a0e6e8b070dd15e0a1f2b`
**Review:** `FULLTEXT_REVIEW_059_GAO_INFORMATION_FLOW_EMERGENCIES.md`

## Provenance
Computational sociology, peer-reviewed Sci Rep. Full text read.

## Concepts and Candidate Mappings
- **Repeated Communications:** Crisis information flow is dominated by repeated, localized exchanges.
- **Market Mapping:** Market panic or coordinated whale action may manifest as repeated, clustered interactions rather than broad, uniform retail FOMO.
- **Danger:** Conflating general social media volume with the specific "repeated communication" metric defined in the paper.

## GAO-H1 — OPEN / NOT TESTED
(See Review 059). Requires social graph or on-chain interaction data, not just price/volume.

## Evidence and Action Boundary
No market data analysis. No hypothesis promoted.



## Scientific Audit Addendum — 2026-12-15

### Agent-safe interpretation
- The paper analyzes human emergency communications, not markets. It uses about 10 million users over four years from one European carrier; metadata are time/location and caller/callee, without message content.
- G0/G1/G2 are event-contact generations. C10 is G1→G0 callback; C12 is G1→G2 forward; C11 is G1↔G1. The approximate total-activity shares in Fig. 2 are 25%/70%/5% for C10/C12/C11, while C10 contributes more to the emergency-related spike. Do not confuse shares of total activity with shares of excess activity.
- **Important correction:** the paper does not quantify repeated calls by the same person to the same person, identify graph communities, or analyze whales. “Repeated communications” is the authors' broad abstract wording; the reported operational evidence is callback/forward flow and reciprocity.
- Event-day reciprocity deviations (+6, +3, +1.8, −4.7 SD for the four main examples) are not p-values. The comparison is observational, against selected/rescaled normal days.

### Evidence labels
- **Verified:** emergency-specific group activity and callback/reciprocity changes in mobile communication metadata.
- **Hypothesis:** event-conditioned return-flow or reciprocity changes may be measurable in a separately defined financial interaction graph.
- **Not established:** crypto market clusters, repeated same-dyad signal, whale coordination, leading indicator, price prediction or causal effect.

### Test contract (prospective only)
Define event/G0 independently; use timestamped stable directed participant IDs; keep orders, trades, messages and wallet transfers as distinct edge types; define G1/G2 and direction-specific counts before evaluation. Same-dyad repeat rate must be separately operationalized. Match baseline windows and control calendar/activity/network-size effects; use chronological holdouts and compare against activity-only baselines. No historical crypto data or backtest is authorized by this packet.
