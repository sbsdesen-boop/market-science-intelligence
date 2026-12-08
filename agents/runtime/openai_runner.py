#!/usr/bin/env python3
"""Supervised MSI OpenAI pilot. Draft outputs only; never mutates task status."""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path
from openai import OpenAI

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "artifacts" / "openai-pilot"
MODEL = os.getenv("MSI_OPENAI_MODEL", "gpt-5.5")
MAX_OUTPUT_TOKENS = int(os.getenv("MSI_MAX_OUTPUT_TOKENS_PER_AGENT", "900"))
MAX_INPUT_CHARS = int(os.getenv("MSI_MAX_INPUT_CHARS", "18000"))
ROLES = [
 ("market_data","Market Data Agent","Audit only supplied market/source metadata. Preserve venue, market type, symbol, quote currency, interval, timestamp and volume semantics. State verified, missing and next reproducible metadata check. Never claim a complete scan or invent OHLCV."),
 ("technical_science","Technical Science Agent","Design a falsifiable, leakage-safe momentum lifecycle research plan. Separate early movement detection from the historical UTC daily close-to-close >=20% event label. Treat observation, weakening/exit, pullback and re-entry as distinct states. Do not invent thresholds or findings."),
 ("independent_validator","Independent Validator","Critically review supplied evidence and proposed work. Identify unsupported claims, provenance gaps, leakage, survivorship, multiple-testing and validation risks. Use PASS/FAIL/NOT TESTED; do not certify unreproducible claims.")
]
def read_context():
 paths=[REPO/"agents/ROLE_PROMPTS.md",REPO/"agents/runtime/queue/WF-MR-001.json",REPO/"reports/WF-MR-001_SCOPE_AND_GATES.md",REPO/"reports/WF-MR-001_SOURCE_PROVENANCE.md",REPO/"reports/WF-MR-001_MARKET_COVERAGE_METADATA.md"]
 parts=[]
 for p in paths:
  if p.is_file(): parts.append("\n--- SOURCE: "+str(p.relative_to(REPO))+" ---\n"+p.read_text(encoding="utf-8"))
 if not parts: raise RuntimeError("No approved project context files found")
 return "".join(parts)[:MAX_INPUT_CHARS]
def main():
 if not os.getenv("OPENAI_API_KEY"):
  print("BLOCKED: OPENAI_API_KEY secret missing",file=sys.stderr); return 2
 if not 200 <= MAX_OUTPUT_TOKENS <= 1500:
  print("BLOCKED: output token cap must be 200..1500",file=sys.stderr); return 2
 client=OpenAI()
 OUT.mkdir(parents=True,exist_ok=True)
 context=read_context()
 result={"run_at_utc":datetime.now(timezone.utc).isoformat(),"provider":"OpenAI Responses API","model":MODEL,"mode":"supervised_draft_only","monthly_budget_usd":10,"monthly_spend_enforcement":"NOT IMPLEMENTED: provider-side billing controls must be configured separately; this pilot has per-run token caps only","agents":[],"guardrails":["No web/source retrieval","No queue status mutation or auto-completion","No source data modification","No trades, external writes, bulk downloads or OKX changes","Human review required"]}
 for agent_id,role,instruction in ROLES:
  response=client.responses.create(model=MODEL,instructions="You are a bounded MSI research role. Use only supplied context. Never fabricate facts, sources, timestamps, measurements, permissions or completed actions. Separate verified observations, hypotheses, inferences and unknowns. Preserve UTC and provenance. No trading instructions.\n\n"+instruction,input="Prepare a concise evidence-bounded work product. Explicitly state what cannot be concluded.\n\n"+context,max_output_tokens=MAX_OUTPUT_TOKENS,store=False)
  usage=response.usage
  result["agents"].append({"agent_id":agent_id,"role":role,"response_id":response.id,"output_text":response.output_text,"usage":{"input_tokens":getattr(usage,"input_tokens",None),"output_tokens":getattr(usage,"output_tokens",None),"total_tokens":getattr(usage,"total_tokens",None)},"status":"draft_requires_human_review"})
 target=OUT/"latest_openai_pilot.json"
 target.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 print("OPENAI_PILOT_SUCCESS agents=3 model={} artifact={}".format(MODEL,target.relative_to(REPO)))
 print("NOTICE: token caps are not a monthly dollar hard cap")
 return 0
if __name__=="__main__": raise SystemExit(main())
