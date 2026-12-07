"""Permission-aware retrieval from the canonical MSI source metadata registry.

This module reads only the checked-in source registry. It does not fetch URLs,
download full text, infer licences, or upgrade review states.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def registry_path() -> Path:
    return Path(__file__).resolve().parents[1] / "sources" / "registry" / "sources.json"


def search_registry(payload: dict[str, Any]) -> dict[str, Any]:
    query = str(payload.get("source_query", "")).strip().casefold()
    source_ids = payload.get("source_ids", [])
    domains = payload.get("domains", [])
    limit = payload.get("limit", 10)
    approved_only = payload.get("approved_only", False)

    if not isinstance(source_ids, list) or not isinstance(domains, list):
        raise ValueError("source_ids and domains must be arrays")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 20:
        raise ValueError("limit must be an integer from 1 to 20")
    if not query and not source_ids and not domains:
        raise ValueError("provide source_query, source_ids, or domains")

    path = registry_path()
    registry = json.loads(path.read_text(encoding="utf-8"))
    records = registry.get("records")
    if not isinstance(records, list):
        raise ValueError("source registry records must be an array")

    terms = [term for term in query.split() if term]
    results = []
    for record in records:
        if not isinstance(record, dict):
            continue
        state = record.get("review_state")
        if state in {"restricted", "deprecated"}:
            continue
        if approved_only and state != "approved_for_research":
            continue
        if source_ids and record.get("source_id") not in source_ids:
            continue
        record_domains = record.get("domains", [])
        if domains and not set(domains).intersection(record_domains):
            continue
        haystack = " ".join(str(record.get(key) or "") for key in (
            "source_id", "title", "publisher", "source_type", "coverage", "notes"
        )).casefold() + " " + " ".join(str(x).casefold() for x in record_domains)
        if terms and not all(term in haystack for term in terms):
            continue
        results.append({
            "source_id": record.get("source_id"),
            "title": record.get("title"),
            "publisher": record.get("publisher"),
            "canonical_url": record.get("canonical_url"),
            "source_type": record.get("source_type"),
            "domains": record_domains,
            "coverage": record.get("coverage"),
            "access_method": record.get("access_method"),
            "license_or_terms": record.get("license_or_terms"),
            "review_state": state,
            "reliability_assessment": record.get("reliability_assessment"),
            "limitations": record.get("limitations", []),
            "notes": record.get("notes"),
        })
        if len(results) >= limit:
            break

    return {
        "registry_version": registry.get("registry_version"),
        "registry_updated_at_utc": registry.get("updated_at_utc"),
        "query": payload.get("source_query"),
        "results_count": len(results),
        "approved_only": approved_only,
        "results": results,
        "limitations": [
            "Metadata-only retrieval from the checked-in registry.",
            "A candidate or metadata_checked record is not approval for every research use.",
            "No external page or full text was retrieved.",
            "No licence, factual claim, or source quality was independently verified by this lookup.",
        ],
    }
