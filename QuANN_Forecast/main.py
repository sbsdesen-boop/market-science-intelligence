import os
import subprocess
from datetime import datetime, timezone
from data_fetcher import load_pairs, fetch_batch
from quann_engine import batch_predict
from database import init_db, save_prediction, verify_due_predictions, PRED_JSONL, OUT_JSONL

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, ".."))

def run_cycle():
    t = datetime.now(timezone.utc)
    print("[" + t.isoformat() + "] QuANN dongusu basliyor...")
    pairs = load_pairs()
    print("  hedef: " + str(len(pairs)) + " cift")
    coins = fetch_batch(pairs)
    print("  veri alinan: " + str(len(coins)) + " cift")
    if not coins:
        print("  HIC VERI YOK - dongu iptal")
        return
    prices = {c["symbol"]: c["last_price"] for c in coins}
    verified = verify_due_predictions(prices)
    if verified:
        ok = sum(1 for v in verified if v["is_correct"])
        print("  dogrulanan: " + str(len(verified)) + " (basarili " + str(ok) + ")")
    preds = batch_predict(coins)
    for p in preds:
        save_prediction(p["symbol"], p["p_up"], p["p_down"], p["regime"], p["phi"], p["last_price"])
    print("  yeni tahmin: " + str(len(preds)))
    for i, p in enumerate(preds[:10], 1):
        print("  " + str(i).rjust(2) + ". " + p["symbol"].ljust(12) + " P(UP)=" + format(p["p_up"], ".2%") + " obi=" + format(p["obi"], "+.3f") + " " + p["regime"])
    commit_to_github()

def commit_to_github():
    targets = [p for p in (PRED_JSONL, OUT_JSONL) if os.path.exists(p)]
    if not targets:
        return
    try:
        msg = "QuANN ledger update " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
        subprocess.run(["git", "-C", REPO, "add"] + targets, check=True, capture_output=True)
        subprocess.run(["git", "-C", REPO, "commit", "-m", msg], check=True, capture_output=True)
        subprocess.run(["git", "-C", REPO, "rebase", "--abort"], check=False, capture_output=True)
        subprocess.run(["git", "-C", REPO, "-c", "rebase.autostash=true", "pull", "origin", "main", "--rebase"], check=True)
        subprocess.run(["git", "-C", REPO, "push", "origin", "HEAD:main"], check=True, capture_output=True)
        print("  GitHub push basarili")
    except subprocess.CalledProcessError as e:
        print("  git uyarisi: " + str(e))

if __name__ == "__main__":
    init_db()
    run_cycle()
    print("Dongu tamamlandi. Sonraki calistirmayi Task Scheduler yapacak.")

