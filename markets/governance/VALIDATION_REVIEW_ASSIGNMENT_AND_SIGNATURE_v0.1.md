# Validation Reviewer Assignment and Signature Gate v0.1

**Status:** Design defined; no reviewer assigned and no signature accepted yet.

## Separation rule
The reviewer must be a named natural person distinct from the artifact author, task executor, hypothesis author, and anyone who materially prepared the conclusion. A role label or a second model/session is not independence. The project owner may nominate a reviewer but cannot sign as independent reviewer when they authored the work.

## Assignment record
Record review_id, workflow_id, task_id, artifact IDs and SHA-256 hashes, reviewer identity, affiliation/conflict declaration, assignment timestamp UTC, assigner identity, scope, deadline, reviewer public-key fingerprint and key validity interval, and review standard/version.

Assignment status: unassigned, assigned, accepted, declined, expired.

## Signed review artifact
The reviewer signs a canonical UTF-8 JSON payload using RFC 8785/JCS canonicalization. Include review/workflow/task IDs, exact artifact IDs and hashes, decision (supported, supported_with_conditions, rejected, inconclusive), findings, blockers, limitations, required corrections, reviewer identity, public-key fingerprint, signed_at_utc, independence statement, conflict disclosure and protocol version.

Use Ed25519 detached signatures. Store canonical payload, detached signature (base64), public-key fingerprint and verification result. Private keys stay with reviewers and never enter this repository, task database, logs or chat. Public keys require a separate trusted-key approval; a self-submitted key is not trusted merely because it verifies.

## Acceptance gate
Accept only if reviewer identity is assigned and distinct from author/executor/hypothesis author; key was trusted before signing and valid at signed_at_utc; signature verifies; artifact hashes match; decision is not rejected/inconclusive; conditions are closed; and key-to-person binding is confirmed by a second person where governance requires it.

Changed artifacts invalidate prior review for those hashes. Reviews are append-only; corrections create a superseding review.

## Current state
No independent reviewer identity or public key has been supplied or verified. Validation remains OPEN. This document defines a control; it does not claim appointment or signature.