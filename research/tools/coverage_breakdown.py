import re
from pathlib import Path
from collections import Counter
ROOT = Path(r"E:\Kripto_Projeleri\MSI")
ARCH = ROOT / "research" / "book_archives"
inv = (ARCH / "ARCHIVE_COVERAGE_INVENTORY_2026-12-19.md").read_text(encoding="utf-8")
tail = inv.split("## Unreviewed archive files")[1]
un = [l[2:].strip() for l in tail.splitlines() if l.startswith("- ")]
print("review'siz:", len(un))
for ext, c in Counter(Path(f).suffix.lower() for f in un).most_common():
    print(f"  {ext:8s} {c}")
print("\n--- refsiz review'ler ---")
for r in sorted(list(ARCH.glob("FULLTEXT_REVIEW_*.md")) + list(ARCH.glob("PARTIAL_REVIEW_*.md"))):
    txt = r.read_text(encoding="utf-8", errors="replace")
    if not re.search(r"research/book_archives/[A-Za-z0-9._\-]+", txt):
        print(" ", r.name)
print("\n--- ilk 20 review'siz ---")
for f in un[:20]:
    print(" ", f)