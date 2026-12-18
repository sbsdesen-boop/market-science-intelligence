"""QuANN ledger: ex-ante freeze + reference-class-aware verification.
PKT-044 (freeze), PKT-049 (base rate), PKT-050 (no post-hoc rewrite).
"""
import sqlite3
import json
import os
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "quann_ledger.db")
PRED_JSONL = os.path.join(HERE, "predictions.jsonl")
OUT_JSONL = os.path.join(HERE, "outcomes.jsonl")
HORIZON_H = 6

def _append_jsonl(path, obj):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")

def _ensure_columns(c, table, cols):
    have = {r[1] for r in c.execute("PRAGMA table_info(" + table + ")")}
    for name, decl in cols:
        if name not in have:
            c.execute("ALTER TABLE " + table + " ADD COLUMN " + name + " " + decl)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS predictions
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         issue_time TEXT, due_time TEXT, pair TEXT,
         p_up REAL, p_down REAL, regime TEXT, phi REAL,
         base_price REAL, status TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS outcomes
        (id INTEGER PRIMARY KEY,
         actual_price REAL, actual_direction TEXT,
         is_correct INTEGER, verified_time TEXT)""")
    _ensure_columns(c, "outcomes", [
        ("verified_time", "TEXT"),
        ("base_price", "REAL"),
        ("universe_n", "INTEGER"),
        ("universe_base_rate", "REAL"),
    ])
    conn.commit()
    conn.close()

def save_prediction(pair, p_up, p_down, regime, phi, base_price):
    now = datetime.now(timezone.utc)
    due = now + timedelta(hours=HORIZON_H)
    rec = {
        "issue_time": now.isoformat(),
        "due_time": due.isoformat(),
        "pair": pair,
        "p_up": round(float(p_up), 6),
        "p_down": round(float(p_down), 6),
        "regime": regime,
        "phi": round(float(phi), 6),
        "base_price": base_price,
        "status": "OPEN",
    }
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""INSERT INTO predictions
        (issue_time, due_time, pair, p_up, p_down, regime, phi, base_price, status)
        VALUES (?,?,?,?,?,?,?,?, 'OPEN')""",
        (rec["issue_time"], rec["due_time"], rec["pair"], rec["p_up"],
         rec["p_down"], rec["regime"], rec["phi"], rec["base_price"]))
    conn.commit()
    conn.close()
    _append_jsonl(PRED_JSONL, rec)

def verify_due_predictions(current_prices):
    """Referans sinifi = ayni dakika-partisinde issued edilen ciftler
    (config evreni, ~100 cift). Tum borsa evreni DEGIL - Motor 1'in
    1300'luk sinifindan dar. Bu sinir kayda geciyor."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    vt = datetime.now(timezone.utc).isoformat()
    c.execute("""SELECT id, issue_time, pair, base_price, p_up
                 FROM predictions WHERE status='OPEN' AND due_time <= ?""", (vt,))
    rows = c.fetchall()
    pending = []
    for pid, issue_time, pair, base_price, p_up in rows:
        if pair not in current_prices:
            continue
        ap = current_prices[pair]
        actual = "UP" if ap > base_price else "DOWN"
        predicted = "UP" if p_up > 0.5 else "DOWN"
        pending.append({
            "prediction_id": pid,
            "issue_time": issue_time,
            "pair": pair,
            "predicted": predicted,
            "actual": actual,
            "is_correct": 1 if predicted == actual else 0,
            "base_price": base_price,
            "actual_price": ap,
            "verified_time": vt,
        })
    groups = {}
    for r in pending:
        groups.setdefault(r["issue_time"][:16], []).append(r)
    for g in groups.values():
        n = len(g)
        ups = sum(1 for r in g if r["actual"] == "UP")
        br = round(ups / n, 6)
        for r in g:
            r["universe_n"] = n
            r["universe_base_rate"] = br
    for r in pending:
        c.execute("UPDATE predictions SET status='VERIFIED' WHERE id=?", (r["prediction_id"],))
        c.execute("""INSERT OR REPLACE INTO outcomes
            (id, actual_price, actual_direction, is_correct, verified_time,
             base_price, universe_n, universe_base_rate)
            VALUES (?,?,?,?,?,?,?,?)""",
            (r["prediction_id"], r["actual_price"], r["actual"], r["is_correct"],
             r["verified_time"], r["base_price"], r["universe_n"], r["universe_base_rate"]))
        _append_jsonl(OUT_JSONL, r)
    conn.commit()
    conn.close()
    return pending
