import numpy as np

def calculate_order_book_imbalance(bids, asks, depth=20):
    try:
        bv = sum(float(b[1]) for b in bids[:depth])
        av = sum(float(a[1]) for a in asks[:depth])
    except (TypeError, ValueError, IndexError):
        return 0.0
    if bv + av <= 0:
        return 0.0
    return (bv - av) / (bv + av)

def calculate_momentum(klines, lookback=6):
    if not klines or len(klines) < 2:
        return 0.0
    closes = [float(k[4]) for k in klines[-lookback:]]
    if closes[0] == 0:
        return 0.0
    return (closes[-1] - closes[0]) / closes[0]

def quann_predict(obi, momentum):
    p_classical = 1.0 / (1.0 + np.exp(-obi * 5.0))
    divergence = abs(np.tanh(obi * 3.0) - np.tanh(momentum * 10.0))
    phi = (np.pi / 4.0) * divergence
    interference = 2.0 * np.sqrt(p_classical * (1.0 - p_classical)) * np.sin(2.0 * phi)
    p_up = float(np.clip(p_classical + abs(obi) * interference, 0.01, 0.99))
    regime = "MOMENTUM_FOLLOW" if divergence < 0.5 else "CONTRARIAN_TURBULENCE"
    return p_up, 1.0 - p_up, regime, float(phi)

def batch_predict(coins):
    preds = []
    for c in coins:
        obi = calculate_order_book_imbalance(c["bids"], c["asks"])
        mom = calculate_momentum(c["klines"])
        p_up, p_down, regime, phi = quann_predict(obi, mom)
        preds.append({
            "symbol": c["symbol"],
            "p_up": round(p_up, 6),
            "p_down": round(p_down, 6),
            "regime": regime,
            "phi": round(phi, 6),
            "obi": round(obi, 6),
            "momentum": round(mom, 6),
            "last_price": c["last_price"],
        })
    preds.sort(key=lambda x: abs(x["obi"]), reverse=True)
    return preds
