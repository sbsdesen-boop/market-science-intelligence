# External Evidence Audit — Design Note v0.1

**Date:** 2026-12-07 UTC  
**Status:** Design proposal; not implemented or tested.  
**Related issue:** [MR-P1-021 / Issue #15](https://github.com/sbsdesen-boop/market-science-intelligence/issues/15)

## 1. Purpose and separation of claims

The current Validation PASS is limited to structural integrity and evidence linkage: artifact ownership, stored SHA-256 integrity, acceptance-criteria coverage, producer/reviewer separation, provenance structure, and binding of evidence references to the artifact's provenance or identity.

It does **not** establish that an external source exists, is authentic, is current, or semantically supports a factual claim.

The next capability must be a separate Validation-only task type, `EVIDENCE_AUDIT`. It must not silently broaden or rename the existing structural PASS.

Required result dimensions:
- `STRUCTURAL_INTEGRITY`
- `SOURCE_IDENTITY`
- `RETRIEVAL_INTEGRITY`
- `LOCATOR_VALIDITY`
- `CLAIM_SUPPORT` (future, separate semantic review)

A result in one dimension must not imply a pass in another. Overall state is `PASS` only when every preregistered required dimension passes; otherwise `FAIL` or `NOT_TESTED` with explicit reason.

## 2. Trust boundary and permitted inputs

The task payload may contain only:
- registered `source_id` from the checked-in Knowledge source registry;
- expected canonical URL taken from that registry, never accepted as an arbitrary destination;
- exact locator (page, section, paragraph, timestamp/timecode) and expected source identity;
- audit criteria and maximum retrieval budget.

The worker resolves the source ID itself from the registry. It rejects unknown IDs, mismatched URLs, candidate sources not eligible for retrieval, and sources whose access/reuse state forbids the requested operation.

A successful fetch never upgrades rights, licence, source-review state, or permission to retain full text. Store only metadata, hashes, and the minimum permitted excerpt/locator evidence.

## 3. Network safety requirements

Implement retrieval only behind a narrow adapter with:
- HTTPS-only URLs and explicit hostname allowlist derived from reviewed registry policy;
- DNS resolution and IP checks rejecting loopback, private, link-local, multicast, reserved and metadata-service ranges;
- redirect-by-redirect validation of scheme, hostname, resolved IP and port; no redirect may escape the allowlist;
- no ambient cookies, user credentials, authorization headers, or browser session;
- strict connect/read timeouts, response byte ceiling, redirect ceiling and concurrency/rate budget;
- accepted content types explicitly enumerated per source adapter; reject HTML masquerading as PDF or unexpected binary;
- no automatic decompression beyond bounded limits;
- isolated parsing with resource limits; no execution of downloaded scripts, macros, embedded files or instructions;
- safe error handling that records status without leaking local paths, credentials or response bodies.

A general-purpose `fetch(url)` tool exposed to task payloads is prohibited. Source-specific adapters are preferred over arbitrary URL retrieval.

## 4. Evidence record

Each attempt should create an immutable retrieval record containing:
- task ID, source ID, registry version/hash and source review state;
- requested URL and final canonical URL;
- retrieval timestamp in UTC;
- HTTP status, content type, byte count and redirect chain (sanitized);
- response-body SHA-256 and, where meaningful, normalized-content SHA-256;
- ETag, Last-Modified and source version/date when supplied;
- exact locator and locator-validation method;
- adapter/version, parser/version and criteria version;
- outcome: `RETRIEVED`, `CHANGED`, `UNAVAILABLE`, `REJECTED_POLICY`, `INVALID_LOCATOR`, or `NOT_TESTED`;
- reason codes and links to the immutable artifact/provenance chain.

Do not store a full response body unless source terms explicitly permit it and retention has been approved. A hash proves byte identity, not truth or authorship.

## 5. Validation sequence

1. Validate task schema and Validation-role authorization.
2. Resolve source ID and registry snapshot; reject payload-supplied destination mismatch.
3. Check source eligibility, access terms and allowed retrieval method.
4. Resolve and validate destination network addresses.
5. Fetch through the bounded adapter; revalidate every redirect.
6. Enforce response size and media-type policy before parsing.
7. Compute hashes and record HTTP/source metadata.
8. Validate exact locator against the retrieved representation where permitted.
9. Compare identity/version/freshness only against preregistered criteria.
10. Emit an audit artifact and append-only event; keep semantic claim support as a separate review.
11. Require a different reviewer identity for any subsequent acceptance, and preserve human acceptance as a separate state.

## 6. Mandatory negative tests

- unknown or fabricated source ID;
- URL not matching the registry canonical URL;
- HTTP downgrade, non-HTTPS scheme or nonstandard port;
- redirect to unapproved hostname;
- DNS rebinding / private or link-local address;
- redirect loop or excessive redirect count;
- unexpected content type and misleading content-type header;
- oversized body and decompression bomb;
- timeout, TLS failure, 404/410, rate limit and server error;
- changed content, stale version and missing validators;
- fabricated page/section/timecode locator;
- source access/reuse state that disallows requested storage;
- prompt-injection text embedded in fetched page;
- attempted credential/cookie forwarding;
- attempted self-review or evidence artifact not bound to the retrieval record.

## 7. Interpretation rules

- `RETRIEVED` means a bounded response was obtained from an allowlisted registered endpoint; it is not proof of source authorship or factual accuracy.
- `SOURCE_IDENTITY` may pass only against a documented publisher-controlled identity signal or independently curated canonical mapping.
- `LOCATOR_VALIDITY` means the cited locator exists in the retrieved representation; it does not mean the locator supports the claim.
- `CLAIM_SUPPORT` requires a separate claim-level assessment quoting/paraphrasing only within applicable rights limits and recording counter-evidence.
- Inaccessible, blocked, changed or unverifiable sources are `NOT_TESTED` unless a preregistered criterion explicitly defines the condition as a failure.
- No result may be described as scientific truth or causal proof solely because retrieval succeeded.

## 8. Delivery stages

**E0 — Offline contract:** schemas, registry resolution, outcome taxonomy, threat model and deterministic fixtures. No network access.

**E1 — Safe retrieval adapter:** one or two explicitly reviewed public metadata endpoints; network sandbox and redirect/DNS protections; response limits; hash/provenance records.

**E2 — Locator validation:** source-specific PDF/HTML locators, deterministic fixtures and negative tests.

**E3 — Claim-support review:** separate claim/evidence matrix, counter-evidence and human acceptance. No automatic semantic PASS from retrieval.

Do not start E1 until E0 tests and threat-model review pass. Do not connect retrieval to Market workers. Do not add arbitrary web browsing, authenticated sessions, full copyrighted-book ingestion, trading, or OKX integration.

## 9. Acceptance checklist

- [ ] Existing structural PASS label remains explicitly scoped.
- [ ] `EVIDENCE_AUDIT` is Validation-only and schema-validated at enqueue and execution.
- [ ] Task payload cannot supply arbitrary network destinations.
- [ ] Every retrieval is tied to registered source ID and immutable hashes.
- [ ] DNS, redirects, content type, size, timeout and parser limits are enforced.
- [ ] Rights/access state is preserved, never inferred or promoted.
- [ ] Negative tests above pass.
- [ ] Retrieval, locator and claim-support outcomes remain separate.
- [ ] Human acceptance remains separate from agent review.
- [ ] Runbook and durable project ledger document actual tested scope.

**Current conclusion:** this is a design only. No external-source retrieval capability is claimed as implemented.
