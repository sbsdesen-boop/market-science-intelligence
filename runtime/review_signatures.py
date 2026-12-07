"""Ed25519 review-signature verification for MSI.

The canonical JSON routine intentionally accepts a restricted JCS-compatible
payload subset: strings, booleans, null, integers, arrays and string-keyed
objects. Floating-point values are rejected to avoid cross-runtime number
serialization ambiguity.
"""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


class ReviewVerificationError(ValueError):
    """Raised when a signed review fails a required verification gate."""


def _validate_jcs_subset(value: Any, path: str = "$") -> None:
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        raise ReviewVerificationError(f"floating-point values are not allowed in signed payloads: {path}")
    if isinstance(value, list):
        for index, item in enumerate(value):
            _validate_jcs_subset(item, f"{path}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ReviewVerificationError(f"object keys must be strings: {path}")
            _validate_jcs_subset(item, f"{path}.{key}")
        return
    raise ReviewVerificationError(f"unsupported value type in signed payload: {path}")


def canonical_payload_bytes(payload: Mapping[str, Any]) -> bytes:
    """Serialize the supported JSON subset deterministically as UTF-8."""
    if not isinstance(payload, dict):
        raise ReviewVerificationError("signed payload must be a JSON object")
    _validate_jcs_subset(payload)
    return json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def public_key_fingerprint(public_key: Ed25519PublicKey) -> str:
    der = public_key.public_bytes(
        serialization.Encoding.DER,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return hashlib.sha256(der).hexdigest()


def load_public_key(pem_text: str) -> Ed25519PublicKey:
    try:
        key = serialization.load_pem_public_key(pem_text.encode("ascii"))
    except Exception as exc:
        raise ReviewVerificationError("invalid public-key PEM") from exc
    if not isinstance(key, Ed25519PublicKey):
        raise ReviewVerificationError("trusted key is not Ed25519")
    return key


def load_trusted_registry(path: str | Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception as exc:
        raise ReviewVerificationError("could not read trusted-key registry") from exc
    if data.get("schema_version") != "1.0" or not isinstance(data.get("keys"), list):
        raise ReviewVerificationError("unsupported trusted-key registry schema")
    return data


def verify_review(
    envelope: Mapping[str, Any],
    registry: Mapping[str, Any],
    expected_artifact_hashes: Mapping[str, str],
    *,
    expected_reviewer_identity: str | None = None,
    author_identity: str | None = None,
    require_active_key: bool = True,
) -> dict:
    """Verify the complete MSI signed-review envelope and its artifact bindings.

    The protocol requires exactly two distinct artifact records: target output
    and independent Validation report. Task-specific ownership is checked by
    finalize_signed_review() inside its database transaction.
    """
    if not isinstance(envelope, dict) or not isinstance(envelope.get("payload"), dict):
        raise ReviewVerificationError("envelope must contain a payload object")
    payload = envelope["payload"]
    required = {
        "protocol_version", "review_id", "reviewer_identity", "key_id",
        "key_fingerprint", "decision", "review_task_id", "target_task_id",
        "target_artifact_id", "artifacts",
    }
    missing = required - set(payload)
    if missing:
        raise ReviewVerificationError(
            "payload missing required fields: " + ", ".join(sorted(missing))
        )
    if payload["protocol_version"] != "1.0":
        raise ReviewVerificationError("unsupported signed-review protocol_version")
    if payload["decision"] not in {"PASS", "FAIL", "NOT_TESTED"}:
        raise ReviewVerificationError("decision must be PASS, FAIL, or NOT_TESTED")
    for field in (
        "review_id", "reviewer_identity", "key_id", "key_fingerprint",
        "review_task_id", "target_task_id", "target_artifact_id",
    ):
        value = payload[field]
        if not isinstance(value, str) or not value.strip():
            raise ReviewVerificationError(field + " must be a non-empty string")
    if author_identity is not None and (
        not isinstance(author_identity, str) or not author_identity.strip()
    ):
        raise ReviewVerificationError("author_identity must be a non-empty string when supplied")

    if not isinstance(registry, Mapping) or not isinstance(registry.get("keys"), list):
        raise ReviewVerificationError("trusted registry keys must be an array")
    key_id = payload["key_id"]
    entries = [
        item for item in registry["keys"]
        if isinstance(item, Mapping) and item.get("key_id") == key_id
    ]
    if len(entries) != 1:
        raise ReviewVerificationError("key_id is missing or duplicated in trusted registry")
    entry = entries[0]
    if entry.get("algorithm") != "Ed25519":
        raise ReviewVerificationError("registry key algorithm is not Ed25519")
    if require_active_key and entry.get("status") != "active":
        raise ReviewVerificationError("reviewer key is not active/trusted")

    public_key = load_public_key(entry.get("public_key_pem", ""))
    fingerprint = public_key_fingerprint(public_key)
    if fingerprint != entry.get("fingerprint") or payload["key_fingerprint"] != fingerprint:
        raise ReviewVerificationError("public-key fingerprint mismatch")

    reviewer_identity = payload["reviewer_identity"]
    if expected_reviewer_identity and reviewer_identity != expected_reviewer_identity:
        raise ReviewVerificationError("reviewer identity does not match assigned identity")
    if entry.get("reviewer_identity") and entry["reviewer_identity"] != reviewer_identity:
        raise ReviewVerificationError("reviewer identity does not match trusted-key registry")
    if entry.get("reviewer_role") and entry["reviewer_role"] != "human_reviewer":
        raise ReviewVerificationError("trusted key is not authorized for human review")
    if author_identity and reviewer_identity == author_identity:
        raise ReviewVerificationError("self-review is prohibited")

    artifacts = payload["artifacts"]
    if not isinstance(artifacts, list) or len(artifacts) != 2:
        raise ReviewVerificationError("payload must bind exactly two artifacts")
    seen = set()
    for artifact in artifacts:
        if not isinstance(artifact, dict) or set(artifact) != {"artifact_id", "sha256"}:
            raise ReviewVerificationError("each artifact must contain artifact_id and sha256 only")
        artifact_id, digest = artifact["artifact_id"], artifact["sha256"]
        if not isinstance(artifact_id, str) or not artifact_id.strip() or artifact_id in seen:
            raise ReviewVerificationError("missing or duplicate artifact_id")
        if not isinstance(digest, str) or len(digest) != 64 or any(
            char not in "0123456789abcdef" for char in digest
        ):
            raise ReviewVerificationError("artifact sha256 must be 64 lowercase hexadecimal characters")
        seen.add(artifact_id)
        if expected_artifact_hashes.get(artifact_id) != digest:
            raise ReviewVerificationError("artifact hash mismatch: " + artifact_id)

    signature_text = envelope.get("signature_base64")
    if not isinstance(signature_text, str):
        raise ReviewVerificationError("missing detached signature")
    try:
        signature = base64.b64decode(signature_text, validate=True)
        public_key.verify(signature, canonical_payload_bytes(payload))
    except (ValueError, InvalidSignature) as exc:
        raise ReviewVerificationError("Ed25519 signature verification failed") from exc

    return {
        "cryptographic_signature": "valid",
        "key_trust": entry.get("status"),
        "reviewer_identity": reviewer_identity,
        "review_decision": payload["decision"],
        "artifact_count": len(artifacts),
        "acceptance": "not_accepted" if entry.get("status") != "active" else "requires_policy_review",
    }
