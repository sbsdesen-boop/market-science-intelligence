#!/usr/bin/env python3
"""Run one bounded MSI pilot role. Draft artifacts only; no repository writes."""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAI

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "artifacts" / "parallel-agent-pilot"
MODEL = os.getenv("MSI_OPENAI_MODEL", "gpt-5.5")
MAX_OUTPUT_TOKENS = int(os.getenv("MSI_MAX_OUTPUT_TOKENS_PER_AGENT", "700"))
MAX_INPUT_CHARS = int(os.getenv("MSI_MAX_INPUT_CHARS", "20000"))

ROLE_INSTRUCTIONS = {
    "knowledge": (
        "You are the MSI Knowledge & Provenance Agent. Audit only the supplied "
        "archive reviews and repository records, especially source reviews 023-025. "
        "Check whether source identity, claim IDs, rights caveats, source locators, "
        "and OPEN/NOT TESTED labels are preserved. Report exact gaps and never infer "
        "rights or empirical validity. Output a compact source-to-claim audit."
    ),
    "science": (
        "You are the MSI Technical Science Agent. Using only the supplied source "
        "reviews and roadmap, identify a small set of falsifiable, leakage-safe "
        "research hypotheses relevant to early crypto momentum detection. For each, "
        "separate historical-source analogy from crypto evidence; specify measurable "
        "variables, event-time rules, controls, null result and invalidation. Do not "
        "invent thresholds or claim any hypothesis is validated."
    ),
    "independent_validator": (
        "You are the MSI Independent Red-Team Validator. You did not author the "
        "Knowledge or Science drafts. Critique both outputs against the supplied "
        "source reviews and project controls. Check citation/locator support, rights, "
        "source-to-market leaps, UTC/event-time integrity, look-ahead, survivorship, "
        "multiple testing, regime drift and missing baselines. Return PASS, FAIL or "
        "NOT_TESTED per finding. This is a model-generated review draft, NOT human "
        "independent certification."
    ),
}

BASE_FILES = [
    "research/book_archives/FULLTEXT_REVIEW_023_XENOPHON_ON_REVENUES.md",
    "research/agents/AGENT_KNOWLEDGE_PACKET_013_XENOPHON_PUBLIC_FINANCE.md",
    "research/book_archives/FULLTEXT_REVIEW_024_CANTILLON_ESSAI_SUR_LE_COMMERCE.md",
    "research/agents/AGENT_KNOWLEDGE_PACKET_014_CANTILLON_MARKET_MONEY_BANKING.md",
    "research/book_archives/FULLTEXT_REVIEW_025_HARPER_AFTER_1929_CRASH.md",
    "research/agents/AGENT_KNOWLEDGE_PACKET_015_HARPER_1929_LEVERAGE_EXECUTION.md",
    "research/agents/BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md",
    "research/continuity/2026-12-10_learning_and_research_handoff.md",
    "research/MOMENTUM_RADAR_MASTER_RESEARCH_ROADMAP_v2.0.md",
]

def load_context(role):
    parts = []
    for rel in BASE_FILES:
        path = REPO / rel
        if path.is_file():
            parts.append("\n--- REPOSITORY SOURCE: " + rel + " ---\n" +
                         path.read_text(encoding="utf-8"))
    if role == "independent_validator":
        for rel in [
            "artifacts/parallel-agent-pilot/knowledge.json",
            "artifacts/parallel-agent-pilot/science.json",
        ]:
            path = REPO / rel
            if not path.is_file():
                raise RuntimeError("Required upstream draft missing: " + rel)
            parts.append("\n--- UPSTREAM DRAFT (UNVERIFIED): " + rel + " ---\n" +
                         path.read_text(encoding="utf-8"))
    if not parts:
        raise RuntimeError("No approved project context found")
    return "".join(parts)[:MAX_INPUT_CHARS]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", choices=sorted(ROLE_INSTRUCTIONS), required=True)
    args = parser.parse_args()
    if not os.getenv("OPENAI_API_KEY"):
        print("BLOCKED: OPENAI_API_KEY secret missing", file=sys.stderr)
        return 2
    if not 200 <= MAX_OUTPUT_TOKENS <= 1000:
        print("BLOCKED: output token cap must be 200..1000", file=sys.stderr)
        return 2
    context = load_context(args.role)
    client = OpenAI()
    response = client.responses.create(
        model=MODEL,
        instructions=(
            "You are a bounded Market Science Intelligence research worker. "
            "Use only supplied repository context and upstream drafts. Never "
            "fabricate sources, timestamps, measurements, rights, or completed work. "
            "Separate verified observations, source claims, hypotheses, inferences, "
            "and unknowns. No web search, trading, external writes, or OKX changes.\n\n"
            + ROLE_INSTRUCTIONS[args.role]
        ),
        input=(
            "Produce a concise, evidence-bounded work product. Cite repository paths "
            "and source claim IDs where available. Explicitly state what cannot be "
            "concluded.\n\n" + context
        ),
        max_output_tokens=MAX_OUTPUT_TOKENS,
        store=False,
    )
    usage = response.usage
    payload = {
        "agent_id": args.role,
        "worker_identity": "github-actions-job:" + args.role,
        "run_at_utc": datetime.now(timezone.utc).isoformat(),
        "provider": "OpenAI Responses API",
        "model": MODEL,
        "mode": "supervised_draft_only",
        "response_id": response.id,
        "output_text": response.output_text,
        "usage": {
            "input_tokens": getattr(usage, "input_tokens", None),
            "output_tokens": getattr(usage, "output_tokens", None),
            "total_tokens": getattr(usage, "total_tokens", None),
        },
        "status": "draft_requires_human_review",
        "guardrails": [
            "Repository context only; no web or exchange API access",
            "No task completion or evidence certification",
            "No source or repository mutation",
            "No trading or OKX CryptoScalp Pro access",
            "Human review required",
        ],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / (args.role + ".json")
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("ROLE_DRAFT_SUCCESS role={} artifact={}".format(args.role, target.relative_to(REPO)))
    print("NOTICE: token caps are not a monthly dollar spend cap")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
