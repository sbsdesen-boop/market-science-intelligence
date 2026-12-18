import re
from pathlib import Path
from collections import Counter, defaultdict
ROOT = Path(r"E:\Kripto_Projeleri\MSI")
ARCH = ROOT / "research" / "book_archives"
inv = (ARCH / "ARCHIVE_COVERAGE_INVENTORY_2026-12-19.md").read_text(encoding="utf-8")
tail = inv.split("## Unreviewed archive files")[1]
un = [l[2:].strip() for l in tail.splitlines() if l.startswith("- ")]

def canon(f):
    return re.sub(r"\s*\(\d+\)(?=\.[A-Za-z]+$)", "", f)

groups = defaultdict(list)
for f in un:
    groups[canon(f)].append(f)
dupes = {k: v for k, v in groups.items() if len(v) > 1}

print("ham review'siz :", len(un))
print("tekil          :", len(groups))
print("kopya fazlasi  :", len(un) - len(groups))
print()
for e, c in Counter(Path(k).suffix.lower() for k in groups).most_common():
    print(f"  {e:8s} {c}")
print()
arx = [k for k in groups if re.match(r"^\d{4}\.\d{4,5}", k)]
pg = [k for k in groups if k.lower().startswith("pg")]
oth = [k for k in groups if k not in arx and k not in pg]
print("arXiv makale :", len(arx))
print("Gutenberg pg :", len(pg))
print("diger        :", len(oth))
print("\n--- diger (ilk 15) ---")
for k in sorted(oth)[:15]:
    print(" ", k)
print("\n--- kopya ornekleri (ilk 8) ---")
for k, v in list(sorted(dupes.items()))[:8]:
    print(" ", k, "<-", len(v), "dosya")