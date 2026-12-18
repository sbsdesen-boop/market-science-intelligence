import re
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
ARCH = ROOT / "research" / "book_archives"
AGENTS = ROOT / "research" / "agents"
OUT = ARCH / "ARCHIVE_COVERAGE_INVENTORY_2026-12-19.md"

exts = (".pdf", ".html", ".htm", ".epub", ".txt")
files = sorted(p.name for p in ARCH.iterdir() if p.suffix.lower() in exts)

rev_map = {}
norefs = []
reviews = sorted(list(list(ARCH.glob("FULLTEXT_REVIEW_*.md")) + list(ARCH.glob("PARTIAL_REVIEW_*.md"))) + list(ARCH.glob("PARTIAL_REVIEW_*.md")))
for r in reviews:
    txt = r.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"(?:FULLTEXT|PARTIAL)_REVIEW_(\d+)", r.name)
    no = m.group(1) if m else "?"
    refs = set(re.findall(r"research/book_archives/([A-Za-z0-9._\-]+)", txt))
    if not refs:
        norefs.append(r.name)
    for ref in refs:
        rev_map.setdefault(ref, []).append(no)

pkt_map = {}
packets = sorted(AGENTS.glob("AGENT_KNOWLEDGE_PACKET_*.md"))
for p in packets:
    txt = p.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"AGENT_KNOWLEDGE_PACKET_(\d+)", p.name)
    no = m.group(1) if m else "?"
    for rn in set(re.findall(r"(?:FULLTEXT|PARTIAL)_REVIEW_(\d+)", txt)):
        pkt_map.setdefault(rn, []).append(no)

reviewed = [f for f in files if f in rev_map]
unreviewed = [f for f in files if f not in rev_map]

L = []
L.append("# Archive Coverage Inventory — 2026-12-19\n")
L.append("Generated: " + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") + "\n")
L.append("Method: review headers' `research/book_archives/<file>` references joined to the actual archive listing. No fuzzy name matching.\n")
L.append("## Summary\n")
L.append("| metric | count |")
L.append("|---|---|")
L.append("| archive files (pdf/html/epub/txt) | " + str(len(files)) + " |")
L.append("| referenced by >=1 review | " + str(len(reviewed)) + " |")
L.append("| NOT referenced by any review | " + str(len(unreviewed)) + " |")
L.append("| FULLTEXT_REVIEW files | " + str(len(reviews)) + " |")
L.append("| reviews with no archive reference | " + str(len(norefs)) + " |")
L.append("| AGENT_KNOWLEDGE_PACKET files | " + str(len(packets)) + " |")
L.append("")
L.append("## Reviewed sources\n")
L.append("| archive file | review | packet |")
L.append("|---|---|---|")
for f in reviewed:
    rs = sorted(set(rev_map[f]))
    ps = sorted({p for r in rs for p in pkt_map.get(r, [])})
    L.append("| " + f + " | " + ",".join(rs) + " | " + (",".join(ps) if ps else "-") + " |")
L.append("")
if norefs:
    L.append("## Reviews with no parseable archive reference\n")
    for n in norefs:
        L.append("- " + n)
    L.append("")
L.append("## Unreviewed archive files (" + str(len(unreviewed)) + ")\n")
for f in unreviewed:
    L.append("- " + f)
L.append("")

OUT.write_text("\n".join(L), encoding="utf-8")
print("arsiv dosyasi :", len(files))
print("review'li     :", len(reviewed))
print("review'SIZ    :", len(unreviewed))
print("review dosyasi:", len(reviews))
print("refsiz review :", len(norefs))
print("packet        :", len(packets))
print("yazilan       :", OUT.name, OUT.stat().st_size, "bayt")