# OKX CryptoScalp Pro — Historical Event Archive Agent Queue
**Created:** 2026-12-16  
**Workstream:** Separate historical archive/reference work only  
**Execution mode:** Manual, supervised role passes. No autonomous execution is claimed.

## Parent artifact
`archives/okx_cryptoscalp_pro/HISTORICAL_EVENT_ARCHIVE_INTAKE_2026-12-16.md`

## Tasks
| Task ID | Assigned logical role | Scope | Output | Status |
|---|---|---|---|---|
| OKX-ARC-001 | Research Orchestrator | Lock scope, preserve separation, sequence dependencies and maintain handoff. | Scope and dependency note | QUEUED |
| OKX-ARC-002 | Source & Fact Auditor | Verify event claims, primary sources, event/publication/implementation/correction timestamps. | Claim-level verification ledger | QUEUED |
| OKX-ARC-003 | Archive Curator | Normalize event IDs, categories, asset scope, date precision and provenance. | Canonical event inventory | QUEUED |
| OKX-ARC-004 | Market-Reaction Methodologist | Audit annual and +30/+90/+365 BTC return definitions; specify reproducible calculations. No download. | Calculation specification / BLOCKED note | QUEUED |
| OKX-ARC-005 | Independent Red-Team | Challenge event selection, overlapping catalysts, hindsight, macro confounds, timestamp uncertainty and return-window ambiguity. | Falsification and bias review | QUEUED |
| OKX-ARC-006 | Synthesis Editor | Publish only source-verified additions and preserve unresolved disagreements. | Versioned archive addendum | WAITING |

## Acceptance rules
A task can move to COMPLETE only when its durable output is committed and read back, source references are inspectable, unknowns remain explicit, and a reviewer other than the originating role has reviewed it. A same-session model role pass is not independent external approval.

## Prohibited within this queue
- No Kraken download, tracking or historical data acquisition.
- No exchange API calls or data purchases.
- No changes to OKX bot code, parameters, thresholds, logs, credentials, tests, deployment or runtime.
- No automatic transfer of results into Momentum Radar.
- No BUY/SELL signal, profitability claim or causal attribution from event chronology alone.
