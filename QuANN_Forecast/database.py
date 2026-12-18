"""SQLite ledger + JSONL mirror"""
import sqlite3
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "quann_ledger.db"
PRED_JSONL = HERE / "predictions.jsonl"
OUT_JSONL = HERE / "outcomes.jsonl"

def init_db():
    """Veritabanı tablolarını oluştur"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS predictions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  issue_time TEXT, due_time TEXT, pair TEXT,
                  p_up REAL, p_down REAL, regime TEXT, phi REAL,
                  base_price REAL, status TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS outcomes
                 (id INTEGER PRIMARY KEY,
                  actual_price REAL, actual_direction TEXT,
                  is_correct INTEGER, verified_time TEXT)''')
    
    conn.commit()
    conn.close()

def save_prediction(pair: str, p_up: float, p_down: float, 
                     regime: str, phi: float, base_price: float):
    """Tahmini DB + JSONL'e kaydet"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    now = datetime.now(timezone.utc)
    due = now + timedelta(hours=6)
    
    c.execute("""INSERT INTO predictions 
                 (issue_time, due_time, pair, p_up, p_down, regime, phi, base_price, status) 
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'OPEN')""",
              (now.isoformat(), due.isoformat(), pair, p_up, p_down, regime, phi, base_price))
    
    conn.commit()
    conn.close()
    
    # JSONL mirror
    record = {
        "issue_time": now.isoformat(),
        "due_time": due.isoformat(),
        "pair": pair,
        "p_up": p_up,
        "p_down": p_down,
        "regime": regime,
        "phi": phi,
        "base_price": base_price,
        "status": "OPEN"
    }
    
    with open(PRED_JSONL, 'a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')

def verify_due_predictions(current_prices: dict) -> list:
    """Vadesi gelen tahminleri doğrula"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    now = datetime.now(timezone.utc)
    
    # Vadesi gelenleri bul
    c.execute("""SELECT id, pair, base_price, p_up 
                 FROM predictions 
                 WHERE status='OPEN' AND due_time <= ?""",
              (now.isoformat(),))
    
    due_preds = c.fetchall()
    results = []
    
    for pred_id, pair, base_price, p_up in due_preds:
        if pair not in current_prices:
            continue
        
        actual_price = current_prices[pair]
        actual_dir = "UP" if actual_price > base_price else "DOWN"
        predicted_dir = "UP" if p_up > 0.5 else "DOWN"
        is_correct = 1 if actual_dir == predicted_dir else 0
        
        # DB güncelle
        c.execute("UPDATE predictions SET status='VERIFIED' WHERE id=?", (pred_id,))
        c.execute("""INSERT OR REPLACE INTO outcomes 
                     (id, actual_price, actual_direction, is_correct, verified_time) 
                     VALUES (?, ?, ?, ?, ?)""",
                  (pred_id, actual_price, actual_dir, is_correct, now.isoformat()))
        
        results.append({
            "prediction_id": pred_id,
            "pair": pair,
            "predicted": predicted_dir,
            "actual": actual_dir,
            "is_correct": is_correct,
            "base_price": base_price,
            "actual_price": actual_price
        })
        
        # JSONL mirror
        out_record = {
            "prediction_id": pred_id,
            "pair": pair,
            "predicted": predicted_dir,
            "actual": actual_dir,
            "is_correct": is_correct,
            "verified_time": now.isoformat()
        }
        
        with open(OUT_JSONL, 'a', encoding='utf-8') as f:
            f.write(json.dumps(out_record, ensure_ascii=False) + '\n')
    
    conn.commit()
    conn.close()
    
    return results