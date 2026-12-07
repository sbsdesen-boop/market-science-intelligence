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

## Offline operator sequence

1. Create or obtain an Ed25519 PKCS#8 private key in the reviewer's own
   controlled key-custody environment. Prefer an encrypted PEM file. The
   repository does not generate, store, back up, or escrow private keys.
2. Provision the corresponding public key only through a separately reviewed
   registry change. Record the key fingerprint, stable key ID, exact reviewer
   identity, role `human_reviewer`, and status `active`. Verify reviewer
   identity out of band before activation.
3. Prepare an unsigned payload JSON containing the exact review decision,
   review/target task IDs, target artifact ID, and exactly two artifact ID /
   SHA-256 pairs (target and Validation report). Obtain hashes from the task
   database/artifact inspection, not by retyping them.
4. Sign locally, without sending the private key to MSI:
   ```powershell
   py -m scripts.sign_review_envelope --payload review-payload.json --private-key reviewer-ed25519.pem --output signed-review-envelope.json
   ```
   The signer checks the payload shape, decision, two distinct artifact IDs,
   and that the private key fingerprint matches the payload. It refuses to
   overwrite an existing envelope. For encrypted PEM keys it prompts for the
   passphrase without echoing it.
5. Transfer only the signed envelope to the trusted MSI operator workstation.
   Independently inspect the decision and all bound IDs/hashes before applying.
6. Finalize through the consumer CLI:
   ```powershell
   py -m scripts.finalize_signed_review --database path\\to\\msi.sqlite --registry config/trusted-review-keys.json --envelope signed-review-envelope.json --review-task-id TASK-REVIEW-ID --target-task-id TASK-TARGET-ID --target-artifact-id ART-TARGET-ID --review-artifact-id ART-REVIEW-ID
   ```
7. Verify the returned review ID/decision and inspect the persisted signed
   receipt plus both task audit trails. Preserve the envelope as an audit
   record. Do not retry with a modified payload; a consumed review ID or
   signature is intentionally non-replayable.

The signing and finalization commands are separate by design. The Validation
worker never receives the private key and cannot sign or finalize its own
report. The signing command does not establish real-world identity by itself;
the operator's out-of-band identity check and registry approval remain
mandatory.

## Current limitations / operator work still required

- No real reviewer key is provisioned.
- No private-key generation, custody, rotation, revocation ceremony, or identity
  proof workflow is provided by this code change.
- No automated key provisioning, private-key custody, rotation, revocation,
  or independent identity-proof ceremony is implemented.
- Human review must remain outside the Validation worker. Validation produces
  a report but cannot sign or finalize it.
- Validation scope remains structural integrity and evidence linkage only;
  it does not establish semantic truth or independently authenticate external
  source claims.
- This is not production readiness. Windows smoke, independent review, and the
  full security regression suite must pass before merge or deployment.
