import base64
import unittest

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
            "decision": "supported",
            "artifacts": [{"artifact_id": "report-1", "sha256": "a" * 64}],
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
        self.hashes = {"report-1": "a" * 64}

    def envelope(self, payload=None):
        payload = payload or self.payload
        signature = self.private.sign(canonical_payload_bytes(payload))
        return {"payload": payload, "signature_base64": base64.b64encode(signature).decode("ascii")}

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
            verify_review(self.envelope(), self.registry, {"report-1": "b" * 64})

    def test_untrusted_or_provisional_key_rejected(self):
        registry = {**self.registry, "keys": [{**self.registry["keys"][0], "status": "provisional"}]}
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


if __name__ == "__main__":
    unittest.main()
