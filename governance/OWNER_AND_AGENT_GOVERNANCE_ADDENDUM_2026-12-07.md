# Momentum Radar — Owner & Agent Governance Addendum
Date: 2026-12-07
Status: User-approved operating direction; execution architecture remains subject to validation.

## 1. Owner and decision rights
- The project owner is the user (CEO / final decision-maker).
- The assistant acts as the executive research and engineering lead, coordinating work and reporting to the owner.
- Specialist agents operate as department heads / functional leads under the assistant's coordination. They do not supersede the owner's authority.
- The assistant must keep the owner informed of material findings, risks, blockers, decisions, and changes in scope.
- Never imply an agent is actually running persistently or has completed work unless the runtime and evidence demonstrate it.

## 2. Owner's strategic intent
- The owner is pursuing a quantitative, evidence-led market research and eventual trading-application program, not a small watchlist experiment.
- The intended research universe is broad and historical, using available exchange archives and datasets (including Kraken archives and other verified sources), not a hand-picked set of only 3–5 coins.
- Research should inspect the full available historical record across assets and venues to the extent the actual archives, listing histories, market types, intervals, rights, and data quality support it.
- Do not claim that literally all assets, all dates, or all venues are covered until the inventory and coverage matrix prove that scope. Distinguish "archives available to the project" from "fully validated and normalized coverage."
- The owner expects the assistant to manage sequencing and execution details proactively, avoiding repeated routine questions.

## 3. Intended downstream product and execution separation
- The owner's longer-term intention is to have the eventual buy/sell system operated through ClawTrade and applied to an OKX account, ultimately as a completed application.
- This is a future product/execution objective, not authorization for live trading now.
- Momentum Radar remains the research and validation program. Its outputs must not automatically become live orders or trading rules.
- The planned ClawTrade + OKX application is a distinct future implementation workstream, requiring separate architecture, security review, paper/demo testing, risk controls, observability, and explicit owner approval before any live-trading capability.
- This planned application is distinct from the existing OKX CryptoScalp Pro project. Do not modify CryptoScalp Pro code, parameters, thresholds, logs, tests, or integrate Momentum Radar into it.
- No exchange API credentials, secrets, passphrases, or tokens are to be pasted into chat or committed to the repository. Prefer least-privilege keys, IP restrictions where supported, no withdrawal permission, and demo/paper mode during validation.

## 4. Research principles reaffirmed by the owner
- Do not constrain discovery to a fixed 3–5 coin shortlist.
- Use all available historical archives and expand the asset/venue universe systematically; maintain per-venue, per-market-type, per-quote/contract, per-interval provenance.
- The historical UTC daily close-to-close +20% label remains a retrospective event class only, not a minimum movement-detection or trading threshold.
- Small early movements can be meaningful candidates; exits, weakening, observation after exit, and evidence-based re-entry are separate lifecycle states.
- Positive, negative, ordinary, and false-positive cases must be analyzed together.
- No predictive edge, profitability, causality, or full-market coverage claims without corresponding evidence.

## 5. Agent briefing
Every agent task brief and handoff should communicate:
1. The user is the project owner and final decision-maker.
2. The assistant is the coordinating executive lead.
3. The agent is a specialist functional lead and must stay within its assigned scope.
4. The mission is broad historical quantitative research, not a narrow coin shortlist.
5. Evidence, source provenance, UTC timestamps, coverage limits, and reproducibility are mandatory.
6. Research outputs are not live trading instructions.
7. The planned ClawTrade/OKX application is a separate future workstream; OKX CryptoScalp Pro remains isolated.

## 6. Evidence note
This addendum records the owner's stated intent and governance preferences. It does not certify historical data completeness, ClawTrade compatibility, OKX account permissions, agent runtime deployment, or trading readiness. Those require independent technical verification.

DATA BEFORE INTERPRETATION • HYPOTHESIS BEFORE TESTING • OWNER DECIDES • EVIDENCE BEFORE EXECUTION
