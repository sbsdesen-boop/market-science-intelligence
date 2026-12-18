import requests
import time
import json
import os

BASE_URL = "https://api.kraken.com/0/public"
UA = {"User-Agent": "MSI-QuANN/1.0"}

def _first_key(result, exclude=()):
    for k in result.keys():
        if k not in exclude:
            return k
    raise ValueError("Beklenmeyen Kraken yaniti")

def fetch_coin_data(pair):
    depth = requests.get(BASE_URL + "/Depth", params={"pair": pair, "count": 100}, timeout=20, headers=UA).json()
    ohlc = requests.get(BASE_URL + "/OHLC", params={"pair": pair, "interval": 60}, timeout=20, headers=UA).json()
    ticker = requests.get(BASE_URL + "/Ticker", params={"pair": pair}, timeout=20, headers=UA).json()
    for p in (depth, ohlc, ticker):
        if p.get("error"):
            raise RuntimeError("Kraken API hatasi: " + str(p["error"]))
    d = depth["result"][_first_key(depth["result"])]
    o = ohlc["result"][_first_key(ohlc["result"], exclude=("last",))]
    t = ticker["result"][_first_key(ticker["result"])]
    return {
        "symbol": pair,
        "bids": d["bids"],
        "asks": d["asks"],
        "klines": o,
        "last_price": float(t["c"][0]),
    }

def load_pairs(fallback=("XBTUSD", "ETHUSD", "SOLUSD")):
    cfg = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
    if os.path.exists(cfg):
        try:
            with open(cfg, encoding="utf-8") as f:
                pairs = json.load(f).get("pairs", [])
            if pairs:
                return [p.strip() for p in pairs]
        except Exception:
            pass
    return list(fallback)

def fetch_batch(pairs, pause=0.4):
    out = []
    for i, pair in enumerate(pairs, 1):
        try:
            out.append(fetch_coin_data(pair))
        except Exception as e:
            print("  veri yok " + pair + ": " + str(e))
        time.sleep(pause)
    return out
