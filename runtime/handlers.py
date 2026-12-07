"""Deterministic, reviewed handlers for bounded MSI metadata tasks.

No handler performs network access, bulk collection, trading, or arbitrary file reads.
"""
from __future__ import annotations

import json
from typing import Any

from runtime.models import WorkerOutput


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


def _evidence_records(payload: dict[str, Any]) -> tuple[list[dict[str, Any]], tuple[str, ...]]:
    records = payload.get("evidence_records")
    if not isinstance(records, list) or not records:
        raise ValueError("evidence_records must be a non-empty list")
    refs = _refs(payload)
    allowed = set(refs)
    for item in records:
        if not isinstance(item, dict):
            raise ValueError("each evidence record must be an object")
        ref = item.get("source_reference")
        if not isinstance(ref, str) or ref not in allowed:
            raise ValueError("every evidence record must cite a task source_reference")
        if not str(item.get("claim", "")).strip():
            raise ValueError("every evidence record requires a non-empty claim")
    return records, refs


def science_evidence_synthesis(payload: dict[str, Any]) -> WorkerOutput:
    """Classify supplied research evidence; never invent or fetch literature."""
    records, refs = _evidence_records(payload)
    normalized = []
    for item in records:
        status = item.get("evidence_status")
        if status not in {"CONFIRMED", "HYPOTHESIS", "UNVERIFIED"}:
            raise ValueError("evidence_status must be CONFIRMED, HYPOTHESIS, or UNVERIFIED")
        normalized.append({
            "claim": item["claim"],
            "source_reference": item["source_reference"],
            "evidence_status": status,
            "observed_at_utc": item.get("observed_at_utc"),
        })
    result = {
        "task_type": "SCIENCE_EVIDENCE_SYNTHESIS",
        "synthesis_scope": "SUPPLIED_EVIDENCE_ONLY",
        "findings": normalized,
        "causality_established": False,
        "limitations": ["No external literature search was performed.",
                        "Evidence classifications are supplied by the task author and are not independently validated."],
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def news_event_register(payload: dict[str, Any]) -> WorkerOutput:
    """Normalize supplied dated event records; do not assert causal impact."""
    records, refs = _evidence_records(payload)
    normalized = []
    for item in records:
        timestamp = item.get("observed_at_utc")
        if not isinstance(timestamp, str) or not timestamp.endswith("Z"):
            raise ValueError("news events require observed_at_utc in UTC ending Z")
        normalized.append({
            "event": item["claim"],
            "observed_at_utc": timestamp,
            "source_reference": item["source_reference"],
            "event_status": item.get("evidence_status", "UNVERIFIED"),
            "price_causality": "NOT_ESTABLISHED",
        })
    result = {"task_type": "NEWS_EVENT_REGISTER", "events": normalized,
              "limitations": ["No live news retrieval was performed.",
                              "Temporal proximity does not establish causation."]}
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def social_signal_assessment(payload: dict[str, Any]) -> WorkerOutput:
    """Assess only explicitly supplied social observations after permission checks."""
    if payload.get("collection_authorized") is not True or payload.get("source_terms_confirmed") is not True:
        raise PermissionError("social assessment requires explicit collection_authorized and source_terms_confirmed=true")
    records, refs = _evidence_records(payload)
    normalized = []
    for item in records:
        normalized.append({
            "observation": item["claim"],
            "source_reference": item["source_reference"],
            "observed_at_utc": item.get("observed_at_utc"),
            "evidence_status": item.get("evidence_status", "UNVERIFIED"),
        })
    result = {"task_type": "SOCIAL_SIGNAL_ASSESSMENT",
              "assessment_scope": "USER_SUPPLIED_PERMISSIONED_RECORDS_ONLY",
              "observations": normalized,
              "collection_performed": False,
              "limitations": ["No accounts, private groups, or social platforms were accessed.",
                              "No collection or scraping was performed."]}
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def advisor_synthesis(payload: dict[str, Any]) -> WorkerOutput:
    """Summarize only supplied PASS-reviewed evidence; preserve unresolved items."""
    records, refs = _evidence_records(payload)
    accepted, unresolved = [], []
    for item in records:
        review = item.get("validation_status")
        entry = {"claim": item["claim"], "source_reference": item["source_reference"],
                 "validation_status": review or "NOT_TESTED"}
        (accepted if review == "PASS" else unresolved).append(entry)
    result = {"task_type": "ADVISOR_SYNTHESIS",
              "records_marked_pass_by_input": accepted,
              "unresolved_or_rejected": unresolved,
              "recommendation_authority": "RESEARCH_PRIORITIZATION_ONLY",
              "trading_instruction": False,
              "limitations": ["Only supplied records marked validation_status=PASS are treated as verified.",
                              "This synthesis does not independently validate evidence."]}
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


HANDLERS.update({
    "SCIENCE_EVIDENCE_SYNTHESIS": science_evidence_synthesis,
    "NEWS_EVENT_REGISTER": news_event_register,
    "SOCIAL_SIGNAL_ASSESSMENT": social_signal_assessment,
    "ADVISOR_SYNTHESIS": advisor_synthesis,
})
