import os
import time
import subprocess
import schedule
from datetime import datetime, timezone

from data_fetcher import fetch_kraken_data
from quann_engine import calculate_order_book_imbalance, calculate_momentum, quann_predict
from database import init_db, save_prediction, verify_due_predictions, PRED_JSONL, OUT_JSONL

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, ".."))
ASSETS = ["XBTUSD", "ETHUSD", "SOLUSD"]


def run_cycle():
    print(f"\n[{datetime.now(timezone.utc).isoformat()}] QuANN dongusu basliyor...")

    # 1) TEK snapshot: dogrulama ve tahmin ayni veriye dayanir, API yarilanir
    snapshots = {}
    for asset in ASSETS:
        try:
            snapshots[asset] = fetch_kraken_data(asset)
        except Exception as e:
            print(f"Veri cekme hatasi ({asset}): {e}")

    # 2) Vadesi gelen tahminleri dogrula
    current_prices = {a: s[3] for a, s in snapshots.items()}
    verified = verify_due_predictions(current_prices)
    if verified:
        print(f"{len(verified)} tahmin dogrulandi:")
        for v in verified:
            tag = "BASARILI" if v["is_correct"] else "BASARISIZ"
            print(f"   -> {v['pair']}: Tahmin {v['predicted']}, Gercek {v['actual']} ({tag})")

    # 3) Yeni ex-ante tahminler uret ve dondur
    for asset, (bids, asks, klines, last_price) in snapshots.items():
        try:
            obi = calculate_order_book_imbalance(bids, asks)
            mom = calculate_momentum(klines)
            p_up, p_down, regime, phi = quann_predict(obi, mom)
            save_prediction(asset, p_up, p_down, regime, phi, last_price)
            print(f"{asset} | Fiyat: {last_price} | OBI: {obi:.3f} | Mom: {mom:.4f} | Rejim: {regime}")
            print(f"   -> P(UP): {p_up:.2%} | P(DOWN): {p_down:.2%} | Faz(phi): {phi:.3f}")
        except Exception as e:
            print(f"Model hatasi ({asset}): {e}")

    commit_to_github()


def commit_to_github():
    """Sadece append-only JSONL'leri commit eder; binary .db yerelde kalir."""
    targets = [p for p in (PRED_JSONL, OUT_JSONL) if os.path.exists(p)]
    if not targets:
        print("Git: commit edilecek JSONL yok.")
        return
    try:
        msg = f"QuANN ledger update {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')}"
        subprocess.run(["git", "-C", REPO, "add"] + targets, check=True)
        subprocess.run(["git", "-C", REPO, "commit", "-m", msg], check=True)
        subprocess.run(["git", "-C", REPO, "push", "origin", "verify/final-2026-12-15"], check=True)
        print("GitHub push basarili.")
    except subprocess.CalledProcessError as e:
        print(f"Git islemi atlandi veya hata: {e}")


if __name__ == "__main__":
    print("QuANN Market Intelligence Sistemi baslatiliyor...")
    init_db()
    run_cycle()
    print("Dongu tamamlandi. Bir sonraki calistirmayi Task Scheduler yapacak.")