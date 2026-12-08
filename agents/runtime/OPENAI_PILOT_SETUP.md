# MSI OpenAI Supervised Pilot

## Purpose
Three bounded role prompts (Market Data, Technical Science, Independent Validator) run through the OpenAI Responses API. They produce drafts from repository context only.

## Security
- GitHub Actions secret: OPENAI_API_KEY.
- Never place the key in source files, workflow literals, issues, logs, artifacts or chat.
- Workflow permission is contents: read; trigger is manual only; no scheduled paid calls.
- The key is exposed only to the model invocation step.
- API responses use store=false. Artifacts include model output and token usage, never the API key.

## Cost controls
- Three model calls per run; 900 maximum output tokens per role; input capped at 18,000 characters.
- These are per-run request-size limits, NOT a hard 10 USD monthly spend cap.
- A durable, race-safe monthly dollar ledger and provider billing enforcement are not yet implemented.
- Configure API project usage notifications/limits in the provider dashboard. Do not assume notifications are hard stops. Trigger runs manually and inspect usage after each run.
- Default model: gpt-5.5; configurable with MSI_OPENAI_MODEL.

## Scope limits
- No web search, exchange API calls, OHLCV downloads or external source retrieval.
- Agents analyze only repository context.
- Outputs are drafts: no task completion, evidence certification, source mutation, trading or OKX changes.
- Validator prompt is not yet an independent human reviewer or isolated evaluation system.

## First run
1. Review and merge the pull request.
2. GitHub repository Settings -> Secrets and variables -> Actions -> New repository secret; name it OPENAI_API_KEY.
3. Actions -> MSI OpenAI Supervised Pilot -> Run workflow.
4. Inspect artifact msi-openai-supervised-pilot and API project usage.
5. Do not enable a schedule until cumulative spend controls are implemented and tested.
