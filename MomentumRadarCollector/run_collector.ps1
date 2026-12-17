"""
MSI Forecast Loop — ex-ante prediction ledger + outcome verification.
GitHub basis: Packet 044 (Martin: ex-ante/freeze/baseline),
              Packet 045 (Yura: liquidity gates),
              Packet 049 (Venn: reference class / base rate),
              Packet 050 (Mill: matched comparison, no post-hoc rewrite).
Append-only. Never rewrite an issued prediction.
"""
import json, urllib.request, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs"; LOGS.mkdir(exist_ok=True)
SNAPS   = LOGS / "universe_snapshots.jsonl"
LEDGER  = LOGS / "prediction_ledger.jsonl"
OUTCOME = LOGS / "prediction_outcomes.jsonl"
BOARD   = LOGS / "cohort_scoreboard.json"
HORIZON_H = 6
RULE_VERSION = "mr-forecast-v0.1"
GITHUB_BASIS = ["PKT-044", "PKT-045", "PKT-049", "PKT-050"]

def now(): return datetime.now(timezone.utc)
def iso(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")

def append(p, obj):
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")

def read(p):
    if not p.exists(): return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

def fetch_universe():
    req = urllib.request.Request(
        "https://api.kraken.com/0/public/Ticker",
        headers={"User-Agent": "MSI-ForecastLoop/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        payload = json.loads(r.read().decode())
    if payload.get("error"):
        raise RuntimeError(f"Kraken error: {payload['error']}")
    out = {}
    for pair, t in payload["result"].items():
        try:
            last = float(t["c"][0]); op = float(t["o"])
            bid = float(t["b"][0]); ask = float(t["a"][0])
            vol = float(t["v"][1]); vwap = float(t["p"][1])
            if op <= 0 or last <= 0: continue
            mid = (bid + ask) / 2 if bid > 0 and ask > 0 else 0.0
            out[pair] = {
                "last": last, "utc_day_open": op,
                "change_pct": (last - op) / op * 100.0,
                "volume_base": vol, "vwap": vwap,
                "notional_usd_approx": vol * vwap,
                "trades": int(t["t"][1]),
                "bid": bid, "ask": ask,
                "spread_pct": (ask - bid) / mid * 100.0 if mid > 0 else None,
                "high": float(t["h"][1]), "low": float(t["l"][1]),
            }
        except (KeyError, ValueError, IndexError):
            continue
    return out

def cohorts(f):
    """Each gate set is a separate competing cohort. All are logged."""
    tags = []
    if abs(f["change_pct"]) >= 1.0:
        tags.append("RAW")
        liq = (f["trades"] >= 500 and f["spread_pct"] is not None
               and f["spread_pct"] <= 2.0 and f["notional_usd_approx"] >= 50_000
               and f["bid"] > 0 and f["ask"] > 0)
        if liq:
            tags.append("LIQ")
            if f["trades"] >= 2000 and f["spread_pct"] <= 1.0:
                tags.append("LIQ_STRICT")
    return tags

def verify_due(universe, t_now):
    """Close predictions whose horizon has elapsed. Base rate from same window."""
    issued = read(LEDGER)
    done = {o["prediction_id"] for o in read(OUTCOME)}
    snaps = {s["snapshot_id"]: s for s in read(SNAPS)}
    closed = 0
    for p in issued:
        if p["prediction_id"] in done: continue
        due = datetime.strptime(p["due_at_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        if t_now < due: continue
        pair = p["pair"]
        base_snap = snaps.get(p["issue_snapshot_id"], {}).get("prices", {})
        if pair not in universe or pair not in base_snap:
            append(OUTCOME, {"prediction_id": p["prediction_id"], "pair": pair,
                             "cohort": p["cohort"], "status": "NO_DATA",
                             "verified_at_utc": iso(t_now)})
            continue
        p0 = base_snap[pair]; p1 = universe[pair]["last"]
        realized = (p1 - p0) / p0 * 100.0
        # Venn reference class: base rate over the SAME window, SAME universe
        common = [k for k in base_snap if k in universe]
        ups = sum(1 for k in common if universe[k]["last"] > base_snap[k])
        base_rate = ups / len(common) if common else None
        append(OUTCOME, {
            "prediction_id": p["prediction_id"], "pair": pair, "cohort": p["cohort"],
            "rule_version": p["rule_version"],
            "issued_at_utc": p["issued_at_utc"], "due_at_utc": p["due_at_utc"],
            "verified_at_utc": iso(t_now),
            "price_at_issue": p0, "price_at_due": p1,
            "realized_change_pct": round(realized, 6),
            "hit": realized > 0.0,
            "universe_n": len(common), "universe_ups": ups,
            "universe_base_rate": round(base_rate, 6) if base_rate is not None else None,
            "status": "VERIFIED",
        })
        closed += 1
    return closed

def rebuild_scoreboard():
    rows = [o for o in read(OUTCOME) if o["status"] == "VERIFIED"]
    board = {"rule_version": RULE_VERSION, "updated_at_utc": iso(now()), "cohorts": {}}
    for c in ("RAW", "LIQ", "LIQ_STRICT"):
        sub = [r for r in rows if r["cohort"] == c]
        if not sub:
            board["cohorts"][c] = {"n": 0, "note": "no verified predictions yet"}
            continue
        hits = sum(1 for r in sub if r["hit"])
        prec = hits / len(sub)
        brs = [r["universe_base_rate"] for r in sub if r["universe_base_rate"] is not None]
        avg_br = sum(brs) / len(brs) if brs else None
        board["cohorts"][c] = {
            "n": len(sub), "hits": hits, "precision": round(prec, 6),
            "avg_universe_base_rate": round(avg_br, 6) if avg_br is not None else None,
            "lift_vs_base": round(prec - avg_br, 6) if avg_br is not None else None,
            "mean_realized_pct": round(sum(r["realized_change_pct"] for r in sub) / len(sub), 6),
            "verdict": ("NOT_YET_INTERPRETABLE_n_lt_30" if len(sub) < 30
                        else "LIFT_POSITIVE" if avg_br is not None and prec > avg_br
                        else "NO_EDGE_VS_BASE_RATE"),
        }
    BOARD.write_text(json.dumps(board, indent=2, ensure_ascii=False), encoding="utf-8")
    return board

def main():
    t = now()
    universe = fetch_universe()
    snap_id = str(uuid.uuid4())
    append(SNAPS, {"snapshot_id": snap_id, "taken_at_utc": iso(t),
                   "source": "Kraken Spot public REST /0/public/Ticker",
                   "n": len(universe),
                   "prices": {k: v["last"] for k, v in universe.items()}})

    closed = verify_due(universe, t)          # 1) close first
    board = rebuild_scoreboard()

    due = t + timedelta(hours=HORIZON_H)      # 2) then issue new
    issued = 0
    for pair, f in universe.items():
        for c in cohorts(f):
            append(LEDGER, {
                "prediction_id": str(uuid.uuid4()),
                "rule_version": RULE_VERSION, "github_basis": GITHUB_BASIS,
                "issued_at_utc": iso(t), "due_at_utc": iso(due),
                "horizon_hours": HORIZON_H,
                "issue_snapshot_id": snap_id,
                "pair": pair, "cohort": c,
                "predicted_direction": "UP", "predicted_min_change_pct": 0.0,
                "features_frozen": f, "status": "OPEN",
            })
            issued += 1

    print(json.dumps({"at": iso(t), "universe_n": len(universe),
                      "closed": closed, "issued": issued,
                      "cohorts": board["cohorts"]}, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()