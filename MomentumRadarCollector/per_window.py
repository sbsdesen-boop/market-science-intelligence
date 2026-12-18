import json, collections
p = r"logs\prediction_outcomes.jsonl"
rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
rows = [r for r in rows if r.get("status")=="VERIFIED" and r.get("rule_version")=="mr-forecast-v0.2"]
g = collections.defaultdict(list)
for r in rows: g[(r["issued_at_utc"], r["cohort"])].append(r)
for (t,c), v in sorted(g.items()):
    n=len(v); h=sum(1 for r in v if r["hit"])
    br=sum(r["universe_base_rate"] for r in v)/n
    print(f"{t}  {c:16s} n={n:5d} prec={h/n:.3f} base={br:.3f} lift={h/n-br:+.3f}")
