"""Ed25519 review-signature verification for MSI.
The canonical JSON routine intentionally accepts a restricted JCS-compatible
payload subset: strings, booleans, null, integers, arrays and string-keyed
objects. Floating-point values are rejected to avoid cross-runtime number
serialization ambiguity.

Hardened 2026-12-12 (audit K3): artifact sha256 digests (and the expected
digests they are compared against) must be 64-character lowercase hex strings,
and every bound artifact_id must exist in the expected-hash map. A missing or
malformed digest can no longer pass as a match (None != None is not a match).
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

_SHA256_HEX_RE = re.compile(r"[0-9a-f]{64}")


class ReviewVerificationError(ValueError):
    """Raised when a signed review fails a required verification gate."""


def _validate_jcs_subset(value: Any, path: str = "$") -> None:
    if value is None or isinstance(value, (str, bool, int)):
        return
    if isinstance(value, float):
        raise ReviewVerificationError(
            f"floating-point values are not allowed in signed payloads: {path}")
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


def _require_sha256_hex(value: Any, label: str, artifact_id: str) -> str:
    if not isinstance(value, str) or not _SHA256_HEX_RE.fullmatch(value):
        raise ReviewVerificationError(
            f"{label} sha256 must be 64 lowercase hex chars for artifact {artifact_id}")
    return value


def verify_review(
    envelope: Mapping[str, Any],
    registry: Mapping[str, Any],
    expected_artifact_hashes: Mapping[str, str],
    *,
    expected_reviewer_identity: str | None = None,
    author_identity: str | None = None,
    require_active_key: bool = True,
) -> dict:
    """Verify signature, trusted-key status, reviewer identity and artifact hashes.

    Envelope shape: {"payload": {...}, "signature_base64": "..."}.
    Each payload artifact is {"artifact_id": "...", "sha256": "..."}.
    """
    if not isinstance(envelope, dict) or not isinstance(envelope.get("payload"), dict):
        raise ReviewVerificationError("envelope must contain a payload object")
    payload = envelope["payload"]
    key_id = payload.get("key_id")
    if not key_id:
        raise ReviewVerificationError("payload is missing key_id")
    entries = [item for item in registry.get("keys", []) if item.get("key_id") == key_id]
    if len(entries) != 1:
        raise ReviewVerificationError("key_id is missing or duplicated in trusted registry")
    entry = entries[0]
    if entry.get("algorithm") != "Ed25519":
        raise ReviewVerificationError("registry key algorithm is not Ed25519")
    if require_active_key and entry.get("status") != "active":
        raise ReviewVerificationError("reviewer key is not active/trusted")
    public_key = load_public_key(entry.get("public_key_pem", ""))
    fingerprint = public_key_fingerprint(public_key)
    if fingerprint != entry.get("fingerprint") or payload.get("key_fingerprint") != fingerprint:
        raise ReviewVerificationError("public-key fingerprint mismatch")
    reviewer_identity = payload.get("reviewer_identity")
    if not reviewer_identity:
        raise ReviewVerificationError("payload is missing reviewer_identity")
    if expected_reviewer_identity and reviewer_identity != expected_reviewer_identity:
        raise ReviewVerificationError("reviewer identity does not match assigned identity")
    if author_identity and reviewer_identity == author_identity:
        raise ReviewVerificationError("self-review is prohibited")
    artifacts = payload.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise ReviewVerificationError("payload must bind at least one artifact hash")
    seen = set()
    for artifact in artifacts:
        if not isinstance(artifact, dict):
            raise ReviewVerificationError("invalid artifact entry")
        artifact_id, digest = artifact.get("artifact_id"), artifact.get("sha256")
        if not artifact_id or artifact_id in seen:
            raise ReviewVerificationError("missing or duplicate artifact_id")
        seen.add(artifact_id)
        digest = _require_sha256_hex(digest, "artifact", artifact_id)
        if artifact_id not in expected_artifact_hashes:
            raise ReviewVerificationError(
                f"artifact not present in expected hash map: {artifact_id}")
        expected = _require_sha256_hex(
            expected_artifact_hashes[artifact_id], "expected", artifact_id)
        if expected != digest:
            raise ReviewVerificationError(f"artifact hash mismatch: {artifact_id}")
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
        "review_decision": payload.get("decision"),
        "artifact_count": len(artifacts),
        "acceptance": "not_accepted" if entry.get("status") != "active" else "requires_policy_review",
    }
