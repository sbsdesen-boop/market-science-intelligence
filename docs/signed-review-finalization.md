# Signed human review finalization gate

## Status

This is an initial R0 implementation. The trusted registry at
`config/trusted-review-keys.json` is intentionally empty. Therefore no signed
review can be finalized until an authorized human reviewer public key is
provisioned through an independently reviewed operational process.

No private key belongs in this repository, the SQLite database, CI secrets, or
task artifacts. CI tests use ephemeral keys only.

## Trusted registry

The JSON registry has schema version `1.0` and a `keys` array. Each active
entry used for finalization must include:

- `key_id`: unique stable key identifier
- `algorithm`: `Ed25519`
- `public_key_pem`: public key only
- `fingerprint`: SHA-256 fingerprint of DER SubjectPublicKeyInfo
- `status`: `active`
- `reviewer_identity`: exact assigned human reviewer identity
- `reviewer_role`: `human_reviewer`

The review task must contain `assigned_reviewer_identity`. The registry key
identity must match that assignment. The identity string is an authorization
binding, not independent proof of a person's real-world identity; key custody
and reviewer identity verification remain operational responsibilities.

## Signed envelope binding

The detached Ed25519 signature covers the canonical JSON payload. The supported
canonical JSON subset allows strings, booleans, null, integers, arrays and
string-keyed objects; floating-point values are rejected. This implementation
uses deterministic sorted-key compact JSON and does not claim full RFC 8785
JCS conformance.

The payload must bind:

- protocol version `1.0`
- unique `review_id`
- reviewer identity, key ID and key fingerprint
- decision: `PASS`, `FAIL`, or `NOT_TESTED`
- review task ID, target task ID and target artifact ID
- exactly two artifact ID/SHA-256 pairs: the target artifact and Validation
  review artifact

The Validation report must agree with the signed decision and target artifact
digest.

## Transaction and replay protection

`finalize_signed_review()` verifies the receipt and writes the signed review
record, updates target and Validation task statuses, and appends both audit
events inside one SQLite `BEGIN IMMEDIATE` transaction. The database enforces
unique `review_id` and signature SHA-256 values.

- `PASS`: target task becomes `completed`; dependent tasks may become claimable.
- `FAIL`: target task becomes `rejected`.
- `NOT_TESTED`: target task becomes `blocked`.

Role handoff requires a persisted signed `PASS` receipt; mutable review fields
in task JSON are not accepted as proof.

## Current limitations / operator work still required

- No real reviewer key is provisioned.
- No private-key generation, custody, rotation, revocation ceremony, or identity
  proof workflow is provided by this code change.
- No dedicated operator CLI or UI for signing/finalization is provided yet;
  the current gate is a Python API.
- Human review must remain outside the Validation worker. Validation produces
  a report but cannot sign or finalize it.
- Validation scope remains structural integrity and evidence linkage only;
  it does not establish semantic truth or independently authenticate external
  source claims.
- This is not production readiness. Windows smoke, independent review, and the
  full security regression suite must pass before merge or deployment.
