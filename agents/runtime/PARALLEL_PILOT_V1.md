# MSI Parallel Research Agent Pilot v1

**Status:** Implemented on a feature branch; not yet executed or production-deployed.

## What this adds
A manually triggered GitHub Actions workflow with three separate model-worker jobs:
1. **Knowledge & Provenance** and **Technical Science** run in parallel.
2. **Independent Red-Team Validator** runs only after both upstream draft artifacts exist.
3. Each job runs in a separate GitHub-hosted runner/job identity and publishes a short-lived JSON artifact.

## First research slice
The workers receive the role contracts plus the three existing knowledge packets 013-015 (Xenophon, Cantillon, Harper). The Knowledge role audits provenance/rights/claim labels. The Science role proposes falsifiable, leakage-safe hypotheses. The Validator receives both upstream draft artifacts and critiques them against the same source packets and project controls. The Knowledge role audits provenance/rights/claim labels. The Science role proposes falsifiable, leakage-safe hypotheses. The Validator critiques both drafts and the project controls.

## How to launch after merge
1. Confirm the repository Actions secret `OPENAI_API_KEY` exists. The secret value is never read or written by this workflow.
2. Configure provider-side usage notifications/limits before running. **This workflow does not enforce a monthly USD budget.**
3. Merge this branch through normal review.
4. GitHub → Actions → **MSI Parallel Research Agent Pilot** → Run workflow.
5. Inspect all three artifacts and token usage. Treat all outputs as drafts.

## Explicit limitations
- Manual trigger only; no schedule and no continuous operation.
- Three model calls per run; each output capped at 700 tokens and input at 20,000 characters.
- The model validator is a separate job/call, but is **not** a human reviewer or an isolated scientific replication.
- No external web, exchange, social or news retrieval; no market-data ingestion.
- No task auto-completion, repository writes, publication, paid acquisition or trading.
- Artifact retention is 14 days; this is not a durable database or long-term memory.
- Provider billing limits are not enforced by this repository workflow.

## Production gate still open
Do not describe this as a production autonomous agent system. Persistent queue workers, durable artifact storage, monthly spend enforcement, worker health/metrics, retry/dead-letter controls, authenticated human approval UI, and acceptance tests for distinct reviewer identity remain future work.
