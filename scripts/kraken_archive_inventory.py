#!/usr/bin/env python3
"""Read-only inventory for a Kraken OHLCVT ZIP archive or extracted directory.

The source archive/files are never modified or extracted. Reports are written only
to a separate output directory. This R0 intentionally inventories structure and
raw checksums before making assumptions about Kraken CSV schemas.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import BinaryIO


CHUNK = 1024 * 1024


def sha256_stream(stream: BinaryIO) -> str:
    digest = hashlib.sha256()
    while True:
        block = stream.read(CHUNK)
        if not block:
            break
        digest.update(block)
    return digest.hexdigest()


def sha256_file(path: Path) -> str:
    with path.open("rb") as handle:
        return sha256_stream(handle)


def sniff_csv_bytes(data: bytes) -> dict:
    try:
        sample = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return {"encoding": "non-utf8-or-binary"}
    try:
        dialect = csv.Sniffer().sniff(sample[:8192], delimiters=",;" + chr(9))
        rows = list(csv.reader(sample.splitlines()[:3], dialect))
        return {
            "encoding": "utf-8",
            "delimiter": dialect.delimiter,
            "first_rows_sample": rows[:3],
        }
    except csv.Error:
        return {"encoding": "utf-8", "first_lines": sample.splitlines()[:3]}


def inspect_zip_member(zf: zipfile.ZipFile, info: zipfile.ZipInfo) -> dict:
    record = {
        "member_path": info.filename,
        "member_size_bytes": info.file_size,
        "compressed_size_bytes": info.compress_size,
        "zip_crc32": f"{info.CRC:08x}",
        "is_directory": info.is_dir(),
        "sha256": None,
        "csv_header_or_sample": None,
    }
    if info.is_dir():
        return record
    try:
        # Reading each member to EOF both computes SHA-256 and lets ZipExtFile
        # validate its CRC. This avoids a separate full-archive testzip() pass.
        with zf.open(info, "r") as src:
            digest = hashlib.sha256()
            first = b""
            while True:
                block = src.read(CHUNK)
                if not block:
                    break
                digest.update(block)
                if len(first) < 8192:
                    first += block[: 8192 - len(first)]
            record["sha256"] = digest.hexdigest()
            if info.filename.lower().endswith((".csv", ".txt")):
                record["csv_header_or_sample"] = sniff_csv_bytes(first)
    except zipfile.BadZipFile as exc:
        raise RuntimeError(f"ZIP CRC test failed at member: {info.filename}") from exc
    return record


def inspect_directory(root: Path) -> list[dict]:
    records = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root).as_posix()
        rec = {
            "member_path": rel,
            "member_size_bytes": path.stat().st_size,
            "compressed_size_bytes": None,
            "zip_crc32": None,
            "is_directory": False,
            "sha256": sha256_file(path),
            "csv_header_or_sample": None,
        }
        if path.suffix.lower() in {".csv", ".txt"}:
            with path.open("rb") as handle:
                rec["csv_header_or_sample"] = sniff_csv_bytes(handle.read(8192))
        records.append(rec)
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original .zip archive or extracted directory")
    parser.add_argument("--out", type=Path, required=True, help="Separate output directory; must not be inside source")
    args = parser.parse_args()

    source = args.source.expanduser().resolve()
    out = args.out.expanduser().resolve()
    if not source.exists():
        parser.error(f"Source does not exist: {source}")
    if out == source or source in out.parents:
        parser.error("Output directory must not be inside the source archive/directory.")
    if out.exists() and not out.is_dir():
        parser.error(f"Output path exists and is not a directory: {out}")
    if out.exists() and any(out.iterdir()):
        parser.error(f"Output directory is not empty; refusing to overwrite: {out}")

    retrieved = datetime.now(timezone.utc).isoformat()
    if source.is_file() and zipfile.is_zipfile(source):
        archive_hash = sha256_file(source)
        with zipfile.ZipFile(source, "r") as zf:
            # CRC validation is performed while each member is streamed for SHA-256.
            members = [inspect_zip_member(zf, info) for info in zf.infolist()]
        source_type = "zip"
    elif source.is_dir():
        archive_hash = None
        members = inspect_directory(source)
        source_type = "extracted_directory"
    else:
        parser.error("Source must be a valid ZIP archive or an extracted directory.")

    files = [m for m in members if not m["is_directory"]]
    report = {
        "schema_version": "kraken_archive_inventory_r0",
        "retrieved_at_utc": retrieved,
        "source_path": str(source),
        "source_type": source_type,
        "source_size_bytes": source.stat().st_size if source.is_file() else None,
        "source_sha256": archive_hash,
        "member_count_including_directories": len(members),
        "file_count": len(files),
        "total_uncompressed_file_bytes": sum(m["member_size_bytes"] for m in files),
        "zip_crc_test": "PASS" if source_type == "zip" else "NOT_APPLICABLE",
        "members": members,
        "limitations": [
            "Inventory only; no OHLCV values are normalized or interpreted.",
            "CSV samples are structural hints, not a confirmed schema contract.",
            "No historical listing/delisting completeness is inferred.",
            "No missing-candle or duplicate-timestamp conclusions are made in R0.",
        ],
    }

    # Create the output directory only after the source has been fully inspected.
    # Failed source validation/CRC checks therefore leave no partial output directory.
    out.mkdir(parents=True, exist_ok=True)
    json_path = out / "kraken_archive_inventory.json"
    csv_path = out / "kraken_archive_members.csv"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    columns = [
        "member_path", "member_size_bytes", "compressed_size_bytes",
        "zip_crc32", "sha256", "is_directory", "csv_header_or_sample",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for member in members:
            writer.writerow({**member, "csv_header_or_sample": json.dumps(member["csv_header_or_sample"], ensure_ascii=False)})

    print(json.dumps({
        "status": "PASS",
        "source_type": source_type,
        "file_count": len(files),
        "total_uncompressed_file_bytes": report["total_uncompressed_file_bytes"],
        "source_sha256": archive_hash,
        "json_report": str(json_path),
        "csv_report": str(csv_path),
        "source_modified": False,
    }, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
