import json, collections
from pathlib import Path
H = Path(__file__).resolve().parent
preds = [json.loads(l) for l in (H/"predictions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
outs  = [json.loads(l) for l in (H/"outcomes.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
g = collections.defaultdict(list); bad = 0
for o in outs:
    i = o.get("prediction_id")
    p = preds[i-1] if isinstance(i, int) and 1 <= i <= len(preds) else None
    if not p or p["pair"] != o["pair"]:
        bad += 1; key = ("ESLESMEYEN", o.get("verified_time","?")[:19])
    else:
        key = (p["issue_time"][:16], o.get("verified_time","?")[:19])
    g[key].append(o)
print("eslesmeyen kayit:", bad)
for (iss, ver), rows in sorted(g.items()):
    n = len(rows)
    up = sum(1 for r in rows if r.get("actual") == "UP")
    br = up / n if n else 0.0
    U = [r for r in rows if r.get("predicted") == "UP"]
    D = [r for r in rows if r.get("predicted") == "DOWN"]
    print(f"\nissue={iss}  verify={ver}  n={n}  evren_yukari={br:.3f}")
    if U:
        h = sum(1 for r in U if r.get("is_correct")) / len(U)
        print(f"  UP   n={len(U):3d} isabet={h:.3f} base={br:.3f} lift={h-br:+.3f}")
    if D:
        h = sum(1 for r in D if r.get("is_correct")) / len(D)
        print(f"  DOWN n={len(D):3d} isabet={h:.3f} base={1-br:.3f} lift={h-(1-br):+.3f}")
