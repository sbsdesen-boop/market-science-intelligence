# Ed25519 Review Signature Verification v0.1

## Implemented behavior
- Verifies detached Ed25519 signatures over deterministic UTF-8 JSON payload bytes.
- Accepts a restricted JSON subset (strings, booleans, null, integers, arrays and objects); floating-point values are rejected to avoid cross-runtime number serialization ambiguity.
- Recomputes SHA-256 over the public key's DER SubjectPublicKeyInfo and compares it with both the trusted registry and signed payload.
- Binds each review to exact artifact IDs and SHA-256 hashes.
- Can enforce assigned reviewer identity and rejects reviewer/author identity equality.
- Rejects keys not marked `active` by default.

## Important limitations
- The canonical serializer is a restricted deterministic JSON profile, not a complete general-purpose RFC 8785 implementation. Payload producers must use the same profile.
- A valid signature proves possession of the private key, not the real-world identity of its holder.
- The currently registered project-owner key remains provisional and is not active for independent validation.
- This code verifies signatures; it does not itself grant approval or replace human review.

## Envelope format
```json
{
  "payload": {
    "protocol_version": "1.0",
    "review_id": "REVIEW-001",
    "reviewer_identity": "reviewer-id",
    "key_id": "trusted-key-id",
    "key_fingerprint": "64 lowercase hex characters",
    "decision": "supported",
    "artifacts": [
      {"artifact_id": "artifact-id", "sha256": "64 lowercase hex characters"}
    ]
  },
  "signature_base64": "base64 detached Ed25519 signature"
}
```

Run tests with `python -m unittest tests.test_review_signatures -v`.
