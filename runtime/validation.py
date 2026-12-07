"""Bounded independent review for MSI artifact tasks.

This performs structural integrity and evidence-linkage checks only. It does not
claim semantic truth or independently fetch external sources.
"""
from __future__ import annotations

import hashlib
import json
import uuid

from runtime.task_queue import get_task, get_artifact, complete_validation_review


def run_independent_review(db, review_task: dict, payload: dict, reviewer_id: str) -> dict:
    target_task_id = str(payload.get("target_task_id", "")).strip()
    target_artifact_id = str(payload.get("target_artifact_id", "")).strip()
    checks = payload.get("criteria_checks")
    if not target_task_id or not target_artifact_id:
        raise ValueError("target_task_id and target_artifact_id are required")
    if not isinstance(checks, list) or not checks:
        raise ValueError("criteria_checks must be a non-empty list")

    target = get_task(db, target_task_id)
    if target is None or target["status"] != "review_required":
        raise ValueError("target task must exist and be review_required")
    target_payload = json.loads(target["payload_json"])
    if target_payload.get("agent_role") == "validation":
        raise PermissionError("validation tasks cannot review other validation tasks")
    if target_payload.get("producer_id") == reviewer_id:
        raise PermissionError("producer cannot review its own artifact")
    artifact = get_artifact(db, target_artifact_id)
    if artifact is None or artifact["task_id"] != target_task_id:
        raise ValueError("target artifact does not belong to target task")

    content = artifact["content"]
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    if digest != artifact["content_sha256"]:
        raise ValueError("artifact SHA-256 integrity check failed")
    provenance = json.loads(artifact["provenance_json"])
    if not isinstance(provenance, list) or not provenance or any(
        not isinstance(x, str) or not x.strip() for x in provenance
    ):
        raise ValueError("artifact provenance is missing or malformed")

    criteria = target_payload.get("acceptance_criteria")
    if not isinstance(criteria, list) or not criteria:
        raise ValueError("target task has no acceptance criteria")
    allowed_evidence_refs = set(provenance)
    allowed_evidence_refs.add(f"artifact:{target_artifact_id}")
    allowed_evidence_refs.add(f"artifact-sha256:{digest}")
    by_criterion = {}
    for item in checks:
        if not isinstance(item, dict):
            raise ValueError("each criteria check must be an object")
        criterion = str(item.get("criterion", "")).strip()
        if not criterion or criterion in by_criterion:
            raise ValueError("criterion names must be non-empty and unique")
        outcome = item.get("outcome")
        if outcome not in {"PASS", "FAIL", "NOT_TESTED"}:
            raise ValueError("criterion outcome must be PASS, FAIL, or NOT_TESTED")
        rationale = str(item.get("rationale", "")).strip()
        refs = item.get("evidence_references")
        if not rationale or not isinstance(refs, list) or not refs or any(
            not isinstance(ref, str) or not ref.strip() for ref in refs
        ):
            raise ValueError("each check requires rationale and evidence_references")
        unknown_refs = sorted(set(refs) - allowed_evidence_refs)
        if unknown_refs:
            raise ValueError(
                "evidence references are not linked to the target artifact provenance: "
                + ", ".join(unknown_refs)
            )
        by_criterion[criterion] = {
            "criterion": criterion, "outcome": outcome,
            "rationale": rationale, "evidence_references": refs,
        }
    if set(by_criterion) != set(criteria):
        missing = sorted(set(criteria) - set(by_criterion))
        extra = sorted(set(by_criterion) - set(criteria))
        raise ValueError(f"criteria coverage mismatch; missing={missing}; extra={extra}")

    ordered = [by_criterion[c] for c in criteria]
    outcomes = {item["outcome"] for item in ordered}
    decision = "FAIL" if "FAIL" in outcomes else (
        "NOT_TESTED" if "NOT_TESTED" in outcomes else "PASS"
    )
    review_artifact_id = "ART-" + uuid.uuid4().hex
    report = {
        "task_type": "INDEPENDENT_REVIEW",
        "review_scope": "STRUCTURAL_INTEGRITY_AND_EVIDENCE_LINKAGE_ONLY",
        "semantic_truth_claim": False,
        "target_task_id": target_task_id,
        "target_artifact_id": target_artifact_id,
        "target_artifact_sha256": digest,
        "reviewer_id": reviewer_id,
        "decision": decision,
        "criteria_checks": ordered,
        "limitations": [
            "No independent external source retrieval was performed.",
            "Evidence references were required to match the target artifact provenance or its artifact ID/digest; external sources were not independently authenticated.",
            "PASS is limited to the declared structural/evidence-linkage scope.",
        ],
    }
    evidence = json.dumps({
        "review_artifact_id": review_artifact_id,
        "decision": decision,
        "criteria_checks": ordered,
        "scope": report["review_scope"],
    }, ensure_ascii=False, sort_keys=True)
    result = complete_validation_review(
        db=db,
        review_task_id=review_task["task_id"],
        target_task_id=target_task_id,
        target_artifact_id=target_artifact_id,
        reviewer_id=reviewer_id,
        review_artifact_id=review_artifact_id,
        content=json.dumps(report, ensure_ascii=False, sort_keys=True),
        provenance=list(provenance) + [f"artifact-sha256:{digest}"],
        decision=decision,
        evidence=evidence,
    )
    return {
        "task_id": review_task["task_id"],
        "target_task_id": target_task_id,
        "artifact_id": review_artifact_id,
        "decision": decision,
        "status": result["status"],
    }
