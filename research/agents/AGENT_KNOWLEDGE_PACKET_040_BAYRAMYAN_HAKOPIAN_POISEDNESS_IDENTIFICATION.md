# Agent Knowledge Packet 040 — Bayramyan & Hakopian: Poisedness, Identification, Conditional Theorems

**Source:** Vahagn Bayramyan, Hakop Hakopian, *On a new property of n-poised and GC_n sets*,
arXiv:1602.03338v2 [math.NA], 20 Feb 2016.
**Archive:** `research/book_archives/1602.03338.pdf`
**Git blob SHA-1:** `d3080b53a1c8cc973900867cc04aa4ea05fb87a7` (421,970 bytes)
**Review:** `research/book_archives/FULLTEXT_REVIEW_054_BAYRAMYAN_HAKOPIAN_N_POISED_GC_SETS.md`

## Provenance
Yerevan State University, Dept. of Informatics and Applied Mathematics. Bivariate
polynomial interpolation / approximation theory. **Full text read** (23 pp., 25 refs).
Limits: figure images 3.1–3.4 not visually inspected; **no journal venue stated in the
document — peer-review status not established**. arXiv preprint, fair-use academic review.

## Manual role outputs
- **A — PASS WITH SCOPE LIMIT:** identity verified; publication status and figure inspection open.
- **B — CONCEPTUAL CONTRIBUTION FOUND; MARKET APPLICATION NOT TESTED.**
- **C — MANUAL ADVERSARIAL PASS WITH LIMITATIONS:** main theorem conditional on an open
  conjecture; GC_n condition implausible for real grids. Same-session pass; NOT independent.

## Concepts and candidate mappings

### 1. n-poised vs n-independent (Def 1.1, Def 1.3, Prop 1.2)
- **Source:** n-poised = unique interpolant for any data; n-independent = interpolant exists,
  "not necessarily unique". n-poised ⟺ no nonzero degree-n polynomial vanishes on all nodes.
- **Mapping:** calibration/estimation **identifiability**. A model that fits is not thereby identified.
- **Danger:** reporting fit quality without a rank/uniqueness check.

### 2. Collinearity cap (Prop 1.7, Cor 1.8)
- **Source:** at most n+1 collinear nodes in an n-poised set; a line with n+1 nodes is a
  factor of every other node's fundamental polynomial.
- **Mapping:** design constraint on a bivariate calibration grid (e.g. strike × maturity):
  no more than n+1 calibration points on one line.
- **Danger:** over-populating a single maturity/strike slice and assuming the surface is
  still determined.

### 3. Dependence thresholds (Thm 1.9, Prop 1.10, Prop 1.11, Thm 1.12)
- **Source:** explicit degeneracy characterisations for ≤ n+1, ≤ 2n+1, ≤ 3n−1, ≤ 3n nodes.
- **Mapping:** a checklist of *why* a small calibration grid can fail to be identifying.
- **Danger:** treating "we have enough points" as sufficient without checking configuration.

### 4. Conditional main theorem (Thm 3.3, Conj 1.14, Rem 3.6)
- **Source:** `|X_ℓ| ∈ {C(n,2), C(n−1,2)}` for GC_n sets, **assuming GM** (open for n ≥ 6);
  unconditional for n ≤ 5.
- **Mapping:** **methodological only** — how to label a result that rests on an unproven premise.
- **Danger:** citing a conditional theorem as established fact.

## BH-H1 … BH-H4 — OPEN / NOT TESTED
- **H1 (unisolvence):** full-rank / n-poised grid required for a unique surface.
  *Falsifier:* regularisation makes rank-deficient grids stably unique.
- **H2 (collinearity cap):** > n+1 collinear calibration points break uniqueness.
  *Falsifier:* unique unregularised fits despite excess collinearity. Synthetic-grid test;
  **no market data required.**
- **H3 (existence ≠ identification):** methodological guard, not a market signal.
- **H4 (conditional-theorem labelling):** methodological guard, not a market signal.

**Deliberate non-claim:** no market hypothesis is derived from Thm 3.3's quantisation.
GC_n requires every fundamental polynomial to split into n linear factors; real quote grids
are not plausibly GC_n sets, and the theorem is conditional. Deriving "forbidden count"
market rules from it would violate the packet quality rubric §3.

## Cross-source position
- **Rubric (KNOWLEDGE_PACKET_QUALITY_RUBRIC_v1):** this packet is the first prepared with
  the rubric's §3 in view — a rigorous theorem was explicitly **refused** as a market transfer.
- **Poincaré (043):** conventions vs laws; here the GC_n condition is a strong structural
  convention, not an empirical property of markets.
- **Jevons (045):** inverse probability and competing hypotheses; poisedness is the
  algebraic analogue of "is the inverse problem well-determined at all?".
- **Langlois & Seignobos (047):** external criticism applied — publication venue absent,
  recorded as NOT ESTABLISHED rather than assumed.
- **Nathanson (051) / Baricz (052) / Bertola (053):** those transfers were weaker analogies;
  this packet's H1–H2 are grid-design constraints checkable without market data, and H3–H4
  are explicitly methodological.

## Empirical preparation
- **Observability:** H1 needs the collocation matrix rank and condition number for a chosen
  grid and degree; H2 needs a collinearity count per line in the calibration plane.
- **Data class:** **synthetic grids only** for the first test. No historical market data.
- **Nulls:** random grids of matched size; deliberately degenerate grids (all points on one
  line; points on a conic) as positive controls for dependence.
- **Controls:** degree n, node count N, regularisation on/off, floating-point tolerance.
- **Pre-registration:** define the rank tolerance and the uniqueness criterion BEFORE running.
- **Blockers:** no calibration object chosen yet; no grid generator written; publication
  status of the source unverified.

## Manual task handoff
- **BK-001:** deduplicate BH-H1…H4 against NAT/BAR/BKT and the method-guard set; H3/H4 likely
  merge with existing identification and conditionality guards.
- **BK-002:** verify publication venue and peer-review status of arXiv:1602.03338 independently.
- **BK-003:** observability matrix for grid rank, collinearity counts, regularisation effect.
- **BK-004:** define rank tolerance, uniqueness criterion, collinearity counting procedure.
- **BK-005:** design synthetic-grid nulls and degenerate positive controls.
- **BK-006:** timestamp and version any grid generator; UTC provenance.
- **BK-007:** no market-data acquisition; synthetic-only gate.
- **BK-008:** positive / failed / near-miss / matched-control grid cases only after gates.
- **BK-009:** red-team GC applicability, conditionality, regularisation confound, numerical
  tolerance, static-vs-time-varying grids.
- **BK-010:** doctrine remains WAITING_FOR_EVIDENCE.

## Evidence and Action Boundary
No OHLCV, trades, order book, derivatives, funding, liquidations, news or social data
retrieved or analysed. Historical market data remains HOLD. No model fit, backtest, event
study, replay, paid API, trade, or OKX/Kraken change. No hypothesis promoted. Manual
sequential role passes in one assistant session; no independent validation claimed.

---

*Manual roles only; no autonomous background execution.*
