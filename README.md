# Market Science Intelligence (MSI)

**Multidisciplinary Scientific Research and Market Intelligence**

MSI is an evidence-led research and decision-support project spanning financial markets, macroeconomics, science, human decision-making, sociology, news, and public information flows.

## Mission
Build a traceable research system connecting primary sources, explicit hypotheses, reproducible experiments, independent validation, and market scenarios with documented uncertainty.

MSI is not a trading bot and does not execute trades. Investment decisions remain with the user.

## Research principles
1. Separate verified findings, hypotheses, and unknowns.
2. Preserve source provenance, timestamps, versions, and access conditions.
3. Distinguish correlation, prediction, and causation.
4. Control look-ahead bias, survivorship bias, leakage, overfitting, and hindsight bias.
5. Record failed, null, and inconclusive results.
6. Treat cross-disciplinary analogies as hypothesis generators, not proof.
7. Respect licenses, privacy, platform terms, and data-provider restrictions.
8. Never claim complete market coverage unless universe and coverage are documented.

## Evidence levels
| Level | Meaning |
|---|---|
| E0 | Idea or untested analogy |
| E1 | Literature-supported concept |
| E2 | Exploratory data analysis |
| E3 | Controlled historical test with method, dataset, baselines, and limitations |
| E4 | Independent robustness across periods, instruments, venues, or datasets |
| E5 | Prospective, timestamped forward observation; not a guarantee |

## Project boundaries
MSI is independent of Momentum Radar and OKX CryptoScalp Pro. No bot code, parameters, thresholds, logs, or execution workflows are changed or automatically integrated through MSI.

## Repository map
- governance/ — charter, evidence, source, archive-intake and agent-permission policies
- docs/ — architecture, research methods, source acquisition, agent deployment and architecture reviews
- sources/ — canonical source registry, candidate inventory and source notes
- knowledge/ — curated multidisciplinary concepts
- people/ — critical case studies of researchers and practitioners
- human-performance/ — decision-making, learning, focus, and performance
- social-intelligence/, news-intelligence/, social-media-intelligence/ — social and event research
- markets/ — asset classes and macro research
- hypotheses/ — proposed and evaluated hypotheses
- experiments/ — reproducible research records
- agents/ — agent roles, role prompts, task envelope, handoff protocol and supervised workflows
- templates/ — experiment, thinker case-study and advisory-brief templates
- schemas/ — source, hypothesis, experiment and agent-task validation schemas
- reports/ — durable research outputs and archive curation records
- tests/ — validation checks

## Architecture review
See [Architecture Gap Review and Implementation Priorities v0.1](docs/ARCHITECTURE_GAP_REVIEW_AND_IMPLEMENTATION_PRIORITIES_v0.1.md) for the 2026-12-07 review of runtime enforcement gaps, review integrity, task dependencies, approval gates and the recommended implementation sequence. The review is a backlog, not a claim that those safeguards are already implemented.

## Current status
Repository foundation, agent role contracts and deployment plan are documented. **The agents are not yet running as a production multi-agent system.** Persistent workers, task queue, continuous monitoring and live ingestion require a separately deployed and tested runtime. No automated trading is performed.
