"""Deterministic, reviewed handlers for bounded MSI metadata tasks.

No handler performs network access, bulk collection, trading, or arbitrary file reads.
"""
from __future__ import annotations

import json
from typing import Any

from runtime.worker import WorkerOutput


def _refs(payload: dict[str, Any]) -> tuple[str, ...]:
    refs = payload.get("source_references")
    if not isinstance(refs, list) or not refs or any(
        not isinstance(x, str) or not x.strip() for x in refs
    ):
        raise ValueError("source_references must be a non-empty list of strings")
    return tuple(refs)


def source_metadata_review(payload: dict[str, Any]) -> WorkerOutput:
    """Check completeness of a supplied source record; do not assert legal rights."""
    refs = _refs(payload)
    record = payload.get("source_metadata")
    if not isinstance(record, dict):
        raise ValueError("source_metadata object is required")
    required = ("source_id", "provider", "dataset", "retrieved_at_utc",
                "version_or_terms", "rights_status", "storage_classification")
    missing = [key for key in required if not str(record.get(key, "")).strip()]
    if missing:
        raise ValueError("source metadata missing: " + ", ".join(missing))
    if not str(record["retrieved_at_utc"]).endswith("Z"):
        raise ValueError("retrieved_at_utc must be UTC ISO-8601 ending in Z")
    result = {
        "task_type": "SOURCE_METADATA_REVIEW",
        "source_id": record["source_id"],
        "completeness": "PASS",
        "rights_decision": "NOT_PERFORMED",
        "note": "Metadata completeness only; this handler does not interpret or approve provider terms.",
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def provenance_register(payload: dict[str, Any]) -> WorkerOutput:
    """Produce a normalized provenance stub from explicit task-supplied metadata."""
    refs = _refs(payload)
    record = payload.get("source_metadata")
    if not isinstance(record, dict) or not str(record.get("source_id", "")).strip():
        raise ValueError("source_metadata.source_id is required")
    result = {
        "task_type": "PROVENANCE_REGISTER",
        "source_id": record["source_id"],
        "source_references": list(refs),
        "provider": record.get("provider"),
        "dataset": record.get("dataset"),
        "retrieved_at_utc": record.get("retrieved_at_utc"),
        "version_or_terms": record.get("version_or_terms"),
        "rights_status": record.get("rights_status", "UNRESOLVED"),
        "storage_classification": record.get("storage_classification", "UNCLASSIFIED"),
        "verification": "METADATA_ONLY_NOT_INDEPENDENTLY_VERIFIED",
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def market_data_contract_review(payload: dict[str, Any]) -> WorkerOutput:
    """Check a supplied market-data contract without downloading or inspecting candles."""
    refs = _refs(payload)
    contract = payload.get("market_contract")
    if not isinstance(contract, dict):
        raise ValueError("market_contract object is required")
    required = ("venue", "market_type", "symbol", "base", "quote",
                "interval", "timezone", "volume_semantics")
    missing = [key for key in required if not str(contract.get(key, "")).strip()]
    if missing:
        raise ValueError("market contract missing: " + ", ".join(missing))
    if contract["timezone"] != "UTC":
        raise ValueError("canonical market contract timezone must be UTC")
    result = {
        "task_type": "MARKET_DATA_CONTRACT_REVIEW",
        "contract_status": "STRUCTURALLY_COMPLETE",
        "contract": contract,
        "data_rows_downloaded": 0,
        "price_or_coverage_claim": "NOT_MADE",
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


HANDLERS = {
    "SOURCE_METADATA_REVIEW": source_metadata_review,
    "PROVENANCE_REGISTER": provenance_register,
    "MARKET_DATA_CONTRACT_REVIEW": market_data_contract_review,
}


def knowledge_library_retrieval(payload: dict[str, Any]) -> WorkerOutput:
    """Retrieve source metadata from the canonical local MSI registry."""
    from runtime.source_library import search_registry
    result = search_registry(payload)
    refs = tuple(
        item["canonical_url"] for item in result["results"]
        if item.get("canonical_url")
    )
    if not refs:
        refs = ("registry:sources/registry/sources.json",)
    return WorkerOutput(
        json.dumps(result, ensure_ascii=False, sort_keys=True),
        refs,
    )


HANDLERS["KNOWLEDGE_LIBRARY_RETRIEVAL"] = knowledge_library_retrieval
