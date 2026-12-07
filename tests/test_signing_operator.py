import unittest

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from runtime.review_signatures import (
    ReviewVerificationError, canonical_payload_bytes, public_key_fingerprint,
    verify_review,
)
from scripts.sign_review_envelope import sign_payload


class SigningOperatorTests(unittest.TestCase):
    def setUp(self):
        self.private = Ed25519PrivateKey.generate()
        self.fingerprint = public_key_fingerprint(self.private.public_key())
        self.payload = {
            "protocol_version": "1.0",
            "review_id": "REVIEW-OPERATOR-001",
            "reviewer_identity": "human-reviewer-1",
            "key_id": "operator-key-1",
            "key_fingerprint": self.fingerprint,
            "decision": "PASS",
            "review_task_id": "TASK-REVIEW-1",
            "target_task_id": "TASK-TARGET-1",
            "target_artifact_id": "ART-TARGET-1",
            "artifacts": [
                {"artifact_id": "ART-TARGET-1", "sha256": "a" * 64},
                {"artifact_id": "ART-REVIEW-1", "sha256": "b" * 64},
            ],
        }
        self.registry = {
            "schema_version": "1.0",
            "keys": [{
                "key_id": "operator-key-1",
                "algorithm": "Ed25519",
                "public_key_pem": self.private.public_key().public_bytes(
                    __import__("cryptography").hazmat.primitives.serialization.Encoding.PEM,
                    __import__("cryptography").hazmat.primitives.serialization.PublicFormat.SubjectPublicKeyInfo,
                ).decode("ascii"),
                "fingerprint": self.fingerprint,
                "status": "active",
                "reviewer_identity": "human-reviewer-1",
                "reviewer_role": "human_reviewer",
            }],
        }

    def test_operator_signature_verifies_and_binds_payload(self):
        envelope = sign_payload(self.payload, self.private)
        result = verify_review(
            envelope, self.registry,
            {"ART-TARGET-1": "a" * 64, "ART-REVIEW-1": "b" * 64},
            expected_reviewer_identity="human-reviewer-1",
            author_identity="producer-1",
        )
        self.assertEqual(result["cryptographic_signature"], "valid")
        self.assertEqual(
            self.private.public_key().verify(
                __import__("base64").b64decode(envelope["signature_base64"]),
                canonical_payload_bytes(self.payload),
            ), None,
        )

    def test_wrong_private_key_fingerprint_rejected(self):
        with self.assertRaisesRegex(ReviewVerificationError, "does not match"):
            sign_payload(self.payload, Ed25519PrivateKey.generate())

    def test_invalid_decision_rejected(self):
        payload = {**self.payload, "decision": "MAYBE"}
        with self.assertRaisesRegex(ReviewVerificationError, "decision"):
            sign_payload(payload, self.private)

    def test_duplicate_or_missing_artifact_rejected(self):
        payload = {
            **self.payload,
            "artifacts": [
                {"artifact_id": "ART-TARGET-1", "sha256": "a" * 64},
                {"artifact_id": "ART-TARGET-1", "sha256": "b" * 64},
            ],
        }
        with self.assertRaisesRegex(ReviewVerificationError, "distinct"):
            sign_payload(payload, self.private)


if __name__ == "__main__":
    unittest.main()
