# Context Keeper — Session Continuity Contract v0.1

## Purpose
Preserve Momentum Radar's founder intent, research decisions, evidence chain, open work and next action across sessions.

## Important capability boundary
A normal local script cannot automatically read ChatGPT conversations. A scheduled ChatGPT automation also cannot guarantee access to every other chat's complete transcript. Therefore:
- At the end of each substantive Momentum Radar conversation, the assistant must produce a concise continuation record from the conversation actually available.
- The record must be committed to this repository or attached to the existing Context Keeper issue.
- If a conversation is inaccessible, mark it as not captured; never invent a summary.
- Local heartbeat means only that the local worker ran; it does not prove ChatGPT conversation capture.

## Required session record fields
- record_id, created_at_utc, conversation_title (if known)
- founder_intent_alignment
- completed_work
- evidence_and_source_refs (include hashes, run IDs, paths, citations where available)
- decisions (decision, rationale, scope, date)
- ideas (IDEA only; do not promote without evidence)
- hypotheses (testable statement, variables/proxies, expected observation, falsification criterion, controls)
- confirmed_findings
- rejected_hypotheses
- unknowns_and_data_gaps
- risks_and_limitations
- open_tasks (priority, dependency, status)
- next_single_priority
- cost_and_access_constraints
- project_boundary_checks (especially OKX separation)

## State labels
IDEA -> HYPOTHESIS -> TESTED -> CONFIRMED or REJECTED.
A status transition requires evidence and explicit reasoning. User approval is required for project-level policy changes.

## End-of-session checklist
1. Extract only facts actually present in the conversation or verified tools.
2. Separate confirmed evidence, hypothesis, inference and unknown.
3. Preserve the user's exact intent without exaggerating it.
4. Record completed and incomplete actions separately.
5. Update the continuation record and GitHub tracking issue.
6. Tell the user what was saved, with exact repository link.
7. State clearly if a local/remote agent or automation is not actually running.

## Current baseline (2026-12-08)
- Founder intent and original research doctrine: `research/doctrine/FOUNDER_INTENT_AND_ORIGINAL_RESEARCH_DOCTRINE_v0.1.md`
- Context Keeper tracking issue: #34
- WF-MR-002 local run reported by user: COMPLETED; 1,758 daily files, 1,686,086 valid rows, 17,263 gaps >1 day, 37,395 estimated missing daily slots, 1,473,037 candidate-day rows.
- Episodes: bridge_0d 100,082; bridge_1d 46,580; bridge_2d 29,165.
- Synthetic checks reported true. This is not independent real-data validation.
- Next research priority: inspect per-flag counts; independently recompute selected features from raw OHLCV; stratified source-row audit; test episode sensitivity.
- Independent validator is not yet implemented.
- No claim of persistent local agent deployment until a process, trigger and heartbeat are evidenced.

## Operating principle
The Context Keeper is a continuity and audit mechanism, not an autonomous authority. It must never overwrite evidence, silently change doctrine, or turn ideas into findings.
