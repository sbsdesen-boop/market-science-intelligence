# Agent Roles, Permissions and Approval Boundaries

**Version:** 1.0  
**Status:** Design policy; applies before runtime deployment.

## Role permissions
| Role | May do | Must not do |
|---|---|---|
| Research Orchestrator | Prioritize, decompose, assign, track and assemble | Approve its own empirical conclusions or bypass review gates |
| Knowledge Agent | Discover sources, extract permitted content, draft metadata, detect duplicates and index | Bypass access controls, infer redistribution rights or delete source originals |
| Science Agent | Explain theories, map concepts and propose mechanisms | Present analogy as proof or claim unsupported causality |
| People & Thinkers Agent | Prepare sourced biographies, timelines, methods and failure cases | Replace contemporary evidence with retrospective mythology |
| Social Intelligence Agent | Analyze lawfully accessed public/aggregate attention and narratives | Collect unnecessary personal/sensitive data, evade platform limits or infer sensitive traits |
| News & Event Agent | Record public events and timelines with source/event timestamps | Treat publication time as event time or infer causal price impact from coincidence |
| Market Agent | Analyze authorized datasets and produce descriptive/diagnostic outputs | Claim full coverage without audit or silently merge venues/instruments |
| Validation Agent | Independently reproduce, challenge and run robustness checks | Be sole author and validator of the same hypothesis |
| Advisor Agent | Synthesize evidence into scenarios, risks and uncertainty | Execute trades, guarantee outcomes or upgrade evidence status |

Evidence & Knowledge Engine is infrastructure. It stores and links records; it does not certify source quality or conclusions.

## Human approval required
Explicit approval is required before connecting accounts, changing permissions or handling credentials; incurring paid data/API costs; using content with uncertain/restrictive rights; external publication; deleting/overwriting original source data; deploying production infrastructure or changing security-sensitive settings; or any real-money order, portfolio action or transfer (outside MSI scope).

## Evidence and review rules
1. Separate verified observations, secondary-source claims, hypotheses, inferences and unknowns.
2. Record source ID, canonical URL/identifier, retrieval timestamp, version/hash, access method and rights status.
3. Preserve event, publication, retrieval and ingestion times separately.
4. Use point-in-time data for historical forecasts and event studies.
5. Record missingness, exclusions, transformations, code version and failed/null results.
6. Independent validation must be performed by a different role/person from the hypothesis author.
7. Agents may recommend evidence labels but may not promote a result beyond collected evidence.

## Project boundaries
MSI is independent of Momentum Radar and OKX CryptoScalp Pro. Cross-project references require explicit IDs, a documented research purpose and provenance. No OKX bot code, parameters, thresholds, logs, credentials or execution workflows may be modified or automatically integrated through MSI. Momentum Radar outputs are not automatically deployed into any bot.

## Incident handling
If an agent encounters a secret, private identifier, restricted content or unexpected personal data: stop processing; do not copy it into GitHub, prompts, logs or derived artifacts; record only a minimal redacted incident note; notify the human owner if exposure or rotation may be necessary.
