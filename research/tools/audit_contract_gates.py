"""Contract gate audit. Read-only. Schema measured 2026-12-19, not guessed."""
import json, sys
from pathlib import Path
from datetime import datetime, timedelta, timezone
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "MomentumRadarCollector" / "logs" / "prediction_outcomes.jsonl"
CUTOFF = datetime.fromisoformat("2026-12-18T23:02:39+00:00")  # contract cutoff_utc
HORIZON_H = 6.0          # contract frozen horizon_hours
TOL_H = 0.25             # scheduler jitter tolerance
COHORTS = ["LIQ_DN", "LIQ_STRICT_DN"]

def ts(v):
    if not v: return None
    try:
        d = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except Exception: return None

if not OUT.exists():
    raise FileNotFoundError("outcomes yok: %s" % OUT)
rows = []
for i, line in enumerate(OUT.open(encoding="utf-8"), 1):
    line = line.strip()
    if not line: continue
    try: rows.append(json.loads(line))
    except Exception as e: raise ValueError("satir %d bozuk: %s" % (i, e))
if not rows: raise ValueError("outcomes bos")
need = {"issued_at_utc","verified_at_utc","cohort","hit","universe_base_rate"}
missing = need - set(rows[0].keys())
if missing: raise ValueError("sema uyusmuyor, eksik: %s" % sorted(missing))
print("satir=%d  alanlar=%s" % (len(rows), ",".join(sorted(rows[0].keys()))))

seg = defaultdict(list); hor = defaultdict(int)
for r in rows:
    a, b = ts(r.get("issued_at_utc")), ts(r.get("verified_at_utc"))
    if a is None or b is None:
        seg["ZAMAN_OKUNAMADI"].append(r); continue
    h = (b - a).total_seconds() / 3600.0
    hor[round(h, 2)] += 1
    flex = abs(h - HORIZON_H) > TOL_H
    s = "CONFIRMATION" if a > CUTOFF else "DISCOVERY"
    seg[(s, "FLEX_HORIZON" if flex else "STRICT_6H")].append(r)

print("\nUFUK DAGILIMI (saat -> satir):")
for h in sorted(hor): print("  %6.2f -> %d" % (h, hor[h]))
print("\nSEGMENTLER:")
for k in sorted(seg, key=str): print("  %-40s %d" % (str(k), len(seg[k])))

conf = seg.get(("CONFIRMATION","STRICT_6H"), [])
print("\n" + "="*66)
print("SOZLESME §7 — SADECE CONFIRMATION + STRICT_6H")
print("="*66)
if not conf:
    print("  VERI YOK — karar verilemez. Ilk temiz pencere: grid issuance + 6h grid verify.")
for c in COHORTS:
    rs = [r for r in conf if r.get("cohort") == c]
    print("\n  " + c)
    if not rs:
        print("    veri yok"); continue
    n = len(rs); hits = sum(1 for r in rs if r.get("hit") in (True, 1))
    bs = [r["universe_base_rate"] for r in rs if isinstance(r.get("universe_base_rate"), (int,float))]
    base = sum(bs)/len(bs) if bs else None
    prec = hits/n; lift = prec - base if base is not None else None
    per = defaultdict(lambda: [0,0,0.0,0])
    for r in rs:
        t = ts(r["issued_at_utc"]); p = per[t]; p[0] += 1
        if r.get("hit") in (True,1): p[1] += 1
        v = r.get("universe_base_rate")
        if isinstance(v,(int,float)): p[2] += v; p[3] += 1
    stamps = sorted(per); picked = []
    for t in stamps:
        if not picked or (t - picked[-1]) >= timedelta(hours=HORIZON_H): picked.append(t)
    lifts = []; up = dn = 0
    for t in picked:
        p = per[t]
        if p[3] == 0: continue
        bb = p[2]/p[3]; lf = p[1]/p[0] - bb; lifts.append(lf)
        if bb >= 0.5: up += 1
        else: dn += 1
    pos = sum(1 for x in lifts if x > 0)
    cons = pos/len(lifts) if lifts else 0.0
    print("    n=%d hits=%d precision=%.4f base=%s lift=%s" % (
        n, hits, prec, ("%.4f"%base) if base is not None else "YOK",
        ("%+.4f"%lift) if lift is not None else "YOK"))
    print("    ortusmeyen pencere=%d  ileri-UP=%d ileri-DOWN=%d  isaret=%.2f" % (len(picked), up, dn, cons))
    print("    lift>=0.05      : %s" % ("SAGLANDI" if lift is not None and lift>=0.05 else "SAGLANMADI"))
    print("    pencere>=12     : %s" % ("SAGLANDI" if len(picked)>=12 else "VERI YETERSIZ"))
    print("    her rejim>=3    : %s" % ("SAGLANDI" if up>=3 and dn>=3 else "VERI YETERSIZ"))
    print("    tutarlilik>=0.75: %s" % ("SAGLANDI" if cons>=0.75 else "SAGLANMADI"))
    print("    p-degeri        : HESAPLANMADI")
print("\nNOT: FLEX_HORIZON satirlari §7 sayimina girmez. Motor kodu degismedi.")