import json, urllib.request
from collections import Counter
req = urllib.request.Request("https://api.kraken.com/0/public/Ticker",
                             headers={"User-Agent": "MSI-Diag/1.0"})
d = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())["result"]
c = Counter()
for pair, t in d.items():
    try:
        last = float(t["c"][0])
    except Exception:
        c["last_unparseable"] += 1; continue
    if last <= 0:
        c["last_is_zero"] += 1; continue
    bad = []
    for k, i in (("o", None), ("b", 0), ("a", 0), ("v", 1), ("p", 1), ("h", 1), ("l", 1), ("t", 1)):
        try:
            float(t[k][i] if i is not None else t[k])
        except Exception:
            bad.append(k)
    c["field_fail:" + ",".join(bad)] += 1 if bad else 0
    if not bad: c["ok"] += 1
print("total_pairs:", len(d))
for k, v in c.most_common():
    if v: print(f"  {k}: {v}")
