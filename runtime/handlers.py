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


def technical_lifecycle_analysis(payload: dict[str, Any]) -> WorkerOutput:
    """Normalize supplied lifecycle observations; calculate no indicators or predictions."""
    refs = _refs(payload)
    observations = payload.get("lifecycle_observations")
    if not isinstance(observations, list) or not observations:
        raise ValueError("lifecycle_observations must be a non-empty list")
    allowed_states = {
        "WATCH", "MOVEMENT_CANDIDATE", "HYPOTHETICAL_IN_POSITION",
        "WEAKENING_OR_EXIT_RISK", "WATCH_AFTER_EXIT", "REENTRY_CANDIDATE",
    }
    normalized = []
    for item in observations:
        if not isinstance(item, dict):
            raise ValueError("each lifecycle observation must be an object")
        if item.get("state") not in allowed_states:
            raise ValueError("unsupported lifecycle state")
        timestamp = item.get("observed_at_utc")
        if not isinstance(timestamp, str) or not timestamp.endswith("Z"):
            raise ValueError("lifecycle observations require UTC timestamps ending Z")
        if item.get("source_reference") not in refs:
            raise ValueError("lifecycle observation must cite a task source_reference")
        features = item.get("features")
        if not isinstance(features, dict):
            raise ValueError("features must be a supplied object; indicators are not computed here")
        normalized.append({
            "state": item["state"],
            "observed_at_utc": timestamp,
            "timeframe": item.get("timeframe"),
            "features_as_supplied": features,
            "source_reference": item["source_reference"],
        })
    result = {
        "task_type": "TECHNICAL_LIFECYCLE_ANALYSIS",
        "analysis_scope": "SUPPLIED_FEATURES_AND_OBSERVATIONS_ONLY",
        "lifecycle_observations": normalized,
        "prediction_made": False,
        "universal_threshold_defined": False,
        "limitations": [
            "No OHLCV was downloaded and no technical indicator was calculated.",
            "Historical >=20% daily close-to-close classification is distinct from early movement monitoring.",
            "Lifecycle labels are supplied observations, not validated entry or exit rules.",
        ],
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def behavioral_hypothesis_register(payload: dict[str, Any]) -> WorkerOutput:
    """Register falsifiable cross-disciplinary hypotheses without asserting causality."""
    refs = _refs(payload)
    hypotheses = payload.get("hypotheses")
    if not isinstance(hypotheses, list) or not hypotheses:
        raise ValueError("hypotheses must be a non-empty list")
    required = (
        "hypothesis_id", "mechanism", "measurable_proxy", "expected_direction",
        "boundary_conditions", "alternative_explanations", "disconfirmation_test",
        "source_reference",
    )
    normalized = []
    for item in hypotheses:
        if not isinstance(item, dict):
            raise ValueError("each hypothesis must be an object")
        missing = [key for key in required if not item.get(key)]
        if missing:
            raise ValueError("hypothesis missing fields: " + ", ".join(missing))
        if item["source_reference"] not in refs:
            raise ValueError("hypothesis must cite a task source_reference")
        if not isinstance(item["alternative_explanations"], list) or not item["alternative_explanations"]:
            raise ValueError("alternative_explanations must be a non-empty list")
        normalized.append({key: item[key] for key in required})
    result = {
        "task_type": "BEHAVIORAL_HYPOTHESIS_REGISTER",
        "hypotheses": normalized,
        "causality_established": False,
        "validation_status": "NOT_TESTED",
        "limitations": ["Hypotheses are task-supplied and require empirical testing against controls."],
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


def case_autopsy_archive(payload: dict[str, Any]) -> WorkerOutput:
    """Validate and normalize a supplied case record without filling missing outcomes."""
    refs = _refs(payload)
    record = payload.get("case_record")
    if not isinstance(record, dict):
        raise ValueError("case_record object is required")
    required = (
        "case_id", "instrument_id", "event_class", "event_at_utc",
        "price_source_quality", "pre_event_windows", "post_event_outcomes",
        "lifecycle_transitions",
    )
    missing = [key for key in required if key not in record]
    if missing:
        raise ValueError("case_record missing fields: " + ", ".join(missing))
    if record["event_class"] not in {"DAILY_CLOSE_GE_20PCT", "INTRADAY_ONLY", "OTHER_OR_UNCLASSIFIED"}:
        raise ValueError("unsupported event_class")
    if not isinstance(record["event_at_utc"], str) or not record["event_at_utc"].endswith("Z"):
        raise ValueError("event_at_utc must be UTC ISO-8601 ending Z")
    for key in ("pre_event_windows", "post_event_outcomes"):
        if not isinstance(record[key], dict):
            raise ValueError(key + " must be an object; unavailable values must remain explicitly unavailable")
    transitions = record["lifecycle_transitions"]
    if not isinstance(transitions, list) or not transitions:
        raise ValueError("lifecycle_transitions must be a non-empty list")
    normalized_transitions = []
    for item in transitions:
        if not isinstance(item, dict) or item.get("source_reference") not in refs:
            raise ValueError("each lifecycle transition must cite a task source_reference")
        if not isinstance(item.get("observed_at_utc"), str) or not item["observed_at_utc"].endswith("Z"):
            raise ValueError("each lifecycle transition requires a UTC timestamp ending Z")
        normalized_transitions.append(item)
    result = {
        "task_type": "CASE_AUTOPSY_ARCHIVE",
        "case_record": record,
        "lifecycle_transitions": normalized_transitions,
        "coverage": "SUPPLIED_FIELDS_ONLY",
        "missing_values_inferred": False,
        "price_causality_established": False,
        "limitations": [
            "No price or OHLCV values were retrieved or recomputed.",
            "Pre-event windows and post-event horizons are preserved as supplied.",
            "Case classification and source quality require independent validation.",
        ],
    }
    return WorkerOutput(json.dumps(result, ensure_ascii=False, sort_keys=True), refs)


HANDLERS.update({
    "TECHNICAL_LIFECYCLE_ANALYSIS": technical_lifecycle_analysis,
    "BEHAVIORAL_HYPOTHESIS_REGISTER": behavioral_hypothesis_register,
    "CASE_AUTOPSY_ARCHIVE": case_autopsy_archive,
})
