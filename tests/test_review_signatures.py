import base64
import hashlib
import tempfile
import unittest
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from runtime.review_signatures import (
    ReviewVerificationError,
    canonical_payload_bytes,
    public_key_fingerprint,
    verify_review,
)


class ReviewSignatureTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        self.public = self.private.public_key()
        self.pem = self.public.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("ascii")
        self.fingerprint = public_key_fingerprint(self.public)
        self.payload = {
            "protocol_version": "1.0",
            "review_id": "TEST-REVIEW-001",
            "reviewer_identity": "reviewer-human-1",
            "key_id": "test-key",
            "key_fingerprint": self.fingerprint,
            "decision": "PASS",
            "review_task_id": "TASK-REVIEW-001",
            "target_task_id": "TASK-TARGET-001",
            "target_artifact_id": "target-1",
            "artifacts": [
                {"artifact_id": "report-1", "sha256": "a" * 64},
                {"artifact_id": "review-1", "sha256": "b" * 64},
            ],
        }
        self.registry = {
            "schema_version": "1.0",
            "keys": [{
                "key_id": "test-key",
                "algorithm": "Ed25519",
                "public_key_pem": self.pem,
                "fingerprint": self.fingerprint,
                "status": "active",
            }],
        }
        self.hashes = {"report-1": "a" * 64, "review-1": "b" * 64}

    def envelope(self, payload=None):
        payload = payload or self.payload
        signature = self.private.sign(canonical_payload_bytes(payload))
        return {
            "payload": payload,
            "signature_base64": base64.b64encode(signature).decode("ascii"),
        }

    def test_valid_signature_and_artifact_binding(self):
        result = verify_review(
            self.envelope(), self.registry, self.hashes,
            expected_reviewer_identity="reviewer-human-1",
            author_identity="author-1",
        )
        self.assertEqual(result["cryptographic_signature"], "valid")

    def test_tampered_payload_rejected(self):
        envelope = self.envelope()
        envelope["payload"]["decision"] = "rejected"
        with self.assertRaises(ReviewVerificationError):
            verify_review(envelope, self.registry, self.hashes)

    def test_artifact_hash_mismatch_rejected(self):
        with self.assertRaises(ReviewVerificationError):
            verify_review(self.envelope(), self.registry, {"report-1": "c" * 64, "review-1": "b" * 64})

    def test_untrusted_or_provisional_key_rejected(self):
        registry = {
            **self.registry,
            "keys": [{**self.registry["keys"][0], "status": "provisional"}],
        }
        with self.assertRaises(ReviewVerificationError):
            verify_review(self.envelope(), registry, self.hashes)

    def test_self_review_rejected(self):
        with self.assertRaises(ReviewVerificationError):
            verify_review(
                self.envelope(), self.registry, self.hashes,
                author_identity="reviewer-human-1",
            )

    def test_wrong_assigned_identity_rejected(self):
        with self.assertRaises(ReviewVerificationError):
            verify_review(
                self.envelope(), self.registry, self.hashes,
                expected_reviewer_identity="someone-else",
            )

    def test_float_payload_rejected(self):
        with self.assertRaises(ReviewVerificationError):
            canonical_payload_bytes({"metric": 0.25})


    def test_duplicate_key_id_rejected(self):
        registry = {
            **self.registry,
            "keys": [self.registry["keys"][0], self.registry["keys"][0]],
        }
        with self.assertRaisesRegex(ReviewVerificationError, "missing or duplicated"):
            verify_review(self.envelope(), registry, self.hashes)

    def test_inactive_key_rejected(self):
        registry = {
            **self.registry,
            "keys": [{**self.registry["keys"][0], "status": "revoked"}],
        }
        with self.assertRaisesRegex(ReviewVerificationError, "not active"):
            verify_review(self.envelope(), registry, self.hashes)

    def test_signature_from_different_key_rejected(self):
        other = Ed25519PrivateKey.generate()
        envelope = {
            "payload": self.payload,
            "signature_base64": base64.b64encode(
                other.sign(canonical_payload_bytes(self.payload))
            ).decode("ascii"),
        }
        with self.assertRaisesRegex(ReviewVerificationError, "verification failed"):
            verify_review(envelope, self.registry, self.hashes)

    def test_duplicate_artifact_id_rejected(self):
        payload = {
            **self.payload,
            "artifacts": [
                {"artifact_id": "report-1", "sha256": "a" * 64},
                {"artifact_id": "report-1", "sha256": "a" * 64},
            ],
        }
        with self.assertRaisesRegex(ReviewVerificationError, "duplicate"):
            verify_review(self.envelope(payload), self.registry, self.hashes)

    def test_missing_signature_rejected(self):
        envelope = {"payload": self.payload}
        with self.assertRaisesRegex(ReviewVerificationError, "missing detached signature"):
            verify_review(envelope, self.registry, self.hashes)

    def test_non_protocol_decision_rejected_even_with_valid_signature(self):
        payload = {**self.payload, "decision": "supported"}
        with self.assertRaisesRegex(ReviewVerificationError, "decision must be"):
            verify_review(self.envelope(payload), self.registry, self.hashes)

    def test_single_artifact_envelope_rejected(self):
        payload = {**self.payload, "artifacts": self.payload["artifacts"][:1]}
        with self.assertRaisesRegex(ReviewVerificationError, "exactly two artifacts"):
            verify_review(self.envelope(payload), self.registry, self.hashes)

    def test_malformed_registry_shape_fails_closed(self):
        with self.assertRaisesRegex(ReviewVerificationError, "keys must be an array"):
            verify_review(self.envelope(), {"schema_version": "1.0", "keys": {}}, self.hashes)

    def test_non_string_object_key_rejected(self):
        with self.assertRaisesRegex(ReviewVerificationError, "keys must be strings"):
            canonical_payload_bytes({"outer": {1: "invalid"}})

    def test_file_artifact_hash_is_bound_to_signed_review(self):
        artifact_bytes = b"Momentum Radar test review artifact\\n"
        actual_hash = hashlib.sha256(artifact_bytes).hexdigest()
        payload = {
            **self.payload,
            "artifacts": [
                {"artifact_id": "file-backed-report", "sha256": actual_hash},
                {"artifact_id": "review-1", "sha256": "b" * 64},
            ],
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            artifact_path = Path(temp_dir) / "review-artifact.txt"
            artifact_path.write_bytes(artifact_bytes)
            observed_hash = hashlib.sha256(artifact_path.read_bytes()).hexdigest()
            self.assertEqual(observed_hash, actual_hash)
            result = verify_review(
                self.envelope(payload),
                self.registry,
                {"file-backed-report": observed_hash, "review-1": "b" * 64},
                expected_reviewer_identity="reviewer-human-1",
                author_identity="author-1",
            )
        self.assertEqual(result["cryptographic_signature"], "valid")
        self.assertEqual(result["artifact_count"], 2)


if __name__ == "__main__":
    unittest.main()
