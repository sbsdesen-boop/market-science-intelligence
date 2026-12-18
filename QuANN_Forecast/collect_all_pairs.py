"""Kraken'den tüm çiftleri topla, volume'e göre sırala, top 100'ü seç."""
import json
import urllib.request
from pathlib import Path

API_URL = "https://api.kraken.com/0/public/Ticker"
USER_AGENT = "MSI-ForecastLoop/1.0"

def fetch_all_pairs():
    """Kraken'den tüm çiftlerin ticker verisini çek."""
    req = urllib.request.Request(API_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        payload = json.loads(r.read().decode())
    
    if payload.get("error"):
        raise RuntimeError(f"Kraken API hatasi: {payload['error']}")
    
    pairs = []
    for pair, data in payload["result"].items():
        try:
            volume_24h = float(data["v"][1])  # 24h volume (quote currency)
            last_price = float(data["c"][0])
            pairs.append({
                "pair": pair,
                "volume_24h": volume_24h,
                "last_price": last_price,
                "notional_24h": volume_24h * last_price
            })
        except (KeyError, ValueError, IndexError):
            continue
    
    # Volume'e göre sırala (azalan)
    pairs.sort(key=lambda x: x["notional_24h"], reverse=True)
    return pairs

def main():
    print("Kraken'den tüm çiftler toplanıyor...")
    all_pairs = fetch_all_pairs()
    print(f"Toplam {len(all_pairs)} çift bulundu.")
    
    # Top 100'ü seç
    top_100 = all_pairs[:100]
    
    # config.json'a yaz
    config = {
        "pairs": [p["pair"] for p in top_100],
        "metadata": top_100
    }
    
    config_path = Path("config.json")
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"\nTop 100 çift config.json'a yazıldı.")
    print(f"En yüksek volume: {top_100[0]['pair']} (${top_100[0]['notional_24h']:,.0f})")
    print(f"En düşük volume (top 100): {top_100[-1]['pair']} (${top_100[-1]['notional_24h']:,.0f})")

if __name__ == "__main__":
    main()