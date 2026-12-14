# FULLTEXT REVIEW 054 — Bayramyan & Hakopian, On a new property of n-poised and GC_n sets (2016)

**Review date:** 2026-12-15
**Status:** Full text read (23 pages, all sections, all 25 references listed). Sequential
manual A/B/C lenses in ONE assistant session; reviewer independence is NOT claimed.
Figure images 3.1–3.4 were NOT visually inspected; their captions and the surrounding
textual arguments were read.

## Source Identity and Scope
- **Authors:** Vahagn Bayramyan, Hakop Hakopian
- **Affiliation:** Department of Informatics and Applied Mathematics, Yerevan State
  University, A. Manukyan St. 1, 0025 Yerevan, Armenia
- **Title:** *On a new property of n-poised and GC_n sets*
- **arXiv:** 1602.03338v2 [math.NA], 20 February 2016
- **Archive path:** `research/book_archives/1602.03338.pdf`
- **Git blob SHA-1:** `d3080b53a1c8cc973900867cc04aa4ea05fb87a7`
- **Size:** 421,970 bytes
- **MSC 2010:** primary 41A05, 41A63; secondary 14H50
- **Extent:** 23 pages, 4 figures, 25 references
- **Peer-review status: UNKNOWN from this document.** No journal reference is stated in
  the paper. Unlike reviews 051 (Amer. Math. Monthly) and 052 (Proc. AMS), this is an
  arXiv preprint with no publication venue given. Publication status must be checked
  independently before any claim is promoted.
- **Rights:** arXiv preprint; author copyright retained; fair-use academic review.

## Role A — Knowledge & Provenance

**PASS WITH SCOPE LIMIT.**
Bibliographic identity, authorship, affiliation, arXiv version/date and archive location
verified. Two limits recorded: (a) peer-review/publication status not established from the
source; (b) figure images not visually inspected. The paper is pure/approximation-theory
mathematics (bivariate polynomial interpolation), not a market text.

## Role B — Scientific Contribution (source-traceable)

### B1. The existence/uniqueness distinction (§1, §1.1)
- `Π_n` = bivariate polynomials of total degree ≤ n; `N := dim Π_n = C(n+2,2)` (eq 1.1).
- **Def 1.1:** `X_s` is **n-poised** iff for ANY data there exists a **unique** `p ∈ Π_n`
  interpolating it. Necessary condition: `s = N`.
- **Prop 1.2:** `X_N` is n-poised ⟺ [`p` vanishes at all N nodes ⟹ `p ≡ 0`].
- **Def 1.3:** **n-independent** = every node has a fundamental polynomial. Via the Lagrange
  formula this is equivalent to **n-solvability**: a solution EXISTS, "not necessarily
  unique" (explicit in §1.1).
- **Def 1.4:** **essentially n-dependent** = NO node has a fundamental polynomial.

This is the paper's most transferable structural idea: *solvable ≠ uniquely solvable*.

### B2. Collinearity cap and forced factorisation (§1.1)
- **Prop 1.7:** `p ∈ Π_n` vanishing at n+1 points of a line ℓ ⟹ `p = ℓ·r`, `r ∈ Π_{n−1}`.
- **Cor 1.8:** for any n-poised X: (i) **at most n+1 nodes are collinear**; (ii) a line
  carrying n+1 nodes is **used by every node of X\ℓ** (i.e. is a factor of every such
  fundamental polynomial). Such a line is a **maximal line**.
- Two maximal lines meet at a node; three cannot meet at one node ⟹ at most n+2 maximal lines.

### B3. Dependence thresholds (§1.2)
- **Thm 1.9 (Severi):** ≤ n+1 nodes are always n-independent.
- **Prop 1.10:** ≤ 2n+1 nodes n-dependent ⟺ n+2 collinear.
- **Prop 1.11:** ≤ 3n−1 nodes n-dependent ⟺ n+2 collinear OR 2n+2 on a conic.
- **Thm 1.12:** ≤ 3n nodes n-dependent ⟺ (i) n+2 collinear, (ii) 2n+2 on a conic, or
  (iii) |X| = 3n and X = γ ∩ σ for a cubic γ and a degree-n curve σ.

### B4. GC_n sets and the open conjecture (§1.3)
- **Def 1.13 (Chung–Yao):** a **GC_n set** is n-poised and every n-fundamental polynomial
  factors into n linear factors — equivalently every node uses exactly n lines.
- **Conj 1.14 (Gasca–Maeztu, 1982):** every GC_n set contains n+1 collinear nodes.
  **Verified only for n ≤ 5** (n=2 evident; n=3 elementary; n=4 Busch 1990 plus four later
  proofs; n=5 Hakopian–Jetter–Zimmermann 2014). **OPEN for n ≥ 6.**
- **Thm 1.15 (Carnicer–Gasca):** if GM holds for all k ≤ n, every GC_n set has ≥ 3 maximal
  lines. This is itself conditional.
- GM is equivalent to: every GC_n set is a Berzolari–Radon set (§1.4).
- Examples (§1.4): Chung–Yao natural lattice has n+2 maximal lines; the principal lattice
  `{(i,j) ∈ Z²_+ : i+j ≤ n}` has exactly 3 (x=0, y=0, x+y=n).

### B5. Maximal curves (§1.5)
- `d(n,k) := dim Π_n − dim Π_{n−k} = ½k(2n+3−k)`; so maximal line/conic/cubic carry
  n+1 / 2n+1 / 3n nodes.
- **Prop 1.20:** q maximal ⟺ `N_q = ∅` ⟺ `X\q` is (n−k)-poised (and GC_{n−k} if X is GC_n).
- **Prop 1.21:** if `N_q ≠ ∅` it is essentially (n−k)-dependent.
- **Lemmas 1.23 / 1.24 (Carnicer–Gasca):** the two configuration lemmas that force
  `|X_ℓ| = C(n,2)` or `C(n−1,2)` respectively for an n-node line ℓ.

### B6. The paper's new results (§2, §3)
- **Prop 2.1** (n-poised, ℓ an n-node line): `|X_ℓ| ≤ C(n,2)`; if `|X_ℓ| ≥ C(n−1,2)+1` a
  maximal line disjoint from ℓ on X exists and `|X_ℓ| = C(n,2)`; in the intermediate band
  `|X_ℓ| = C(n−1,2)` with `N_ℓ` contained in a conic and `|N_ℓ| = 2n`.
- **Prop 2.2 / Cor 2.3** (n-poised, ℓ an (n−1)-node line): `|X_ℓ| ≤ C(n−1,2)`; above a
  threshold `|N_ℓ| = 2n+1`, split n+1 on a maximal line and n on an n-node line.
- **Prop 3.1 / Cor 3.2** (GC_n, conditional on GM up to ν): `X_ℓ` is (k−2)-independent;
  `|X_ℓ| ≤ C(k,2)`; ≤ k−1 collinear.
- **Thm 3.3 (MAIN, eq 3.1):** for a GC_n set with n ≤ ν and ℓ an n-node line,
  **`|X_ℓ| = C(n,2)` or `C(n−1,2)` — no intermediate value.** Case (i) yields a GC_{n−2}
  remainder; case (ii) a GC_{n−3} remainder.
- **Remark 3.6:** for **n ≤ 5** Thm 3.3 holds **without** the GM assumption.
- **Conj 3.7 (new, open):** for a k-node line, `|X_ℓ| = C(s,2)` for some
  `2k−n−1 ≤ s ≤ k` (eq 3.8).

**Conditionality is the headline caveat:** the main theorem is proved *assuming* an
unproven conjecture, and is unconditional only for n ≤ 5.

## Role C — Red-Team

| Issue | Status | Challenge |
|---|---|---|
| Bibliographic identity | PASS | Authors, affiliation, arXiv id/version/date, archive path all match. |
| Peer-review status | **NOT ESTABLISHED** | No journal reference in the document. Preprint only. |
| Figure inspection | **NOT DONE** | Figs 3.1–3.4 not visually checked; base-case geometry read in text only. |
| Main theorem conditionality | **CONDITIONAL** | Thm 3.3 assumes Conj 1.14, OPEN for n ≥ 6. Unconditional only n ≤ 5 (Rem 3.6). |
| GC_n applicability to real grids | **FAIL AS DIRECT RULE** | GC requires every fundamental polynomial to split into n lines — a very special algebraic condition. Real calibration grids are not plausibly GC_n sets. |
| Poisedness vs regularisation | **NOT TESTED** | Production surfaces are usually regularised; a rank-deficient grid may still yield a stable unique fit. Strict poisedness may not be the binding requirement. |
| Non-stationarity | NOT TESTED | The paper is static geometry; quote grids arrive and expire in time. |
| Methodological contribution | PASS WITH LIMITATION | Existence≠uniqueness and conditional-theorem labelling are directly transferable discipline. |

## Orchestrator Reconciliation

Retain as a **methodological and calibration-design source**, not a market-mechanism source.

Adopt:
1. **Solvable ≠ identified.** The paper's own n-independent / n-poised split is a clean
   template for MSI's estimation standards.
2. **Grid degeneracy is checkable from the grid alone** — no market data needed, so this
   line of work does not touch the historical-data HOLD.
3. **Conditional results must be labelled conditional**, with the exact unconditional scope.

Refuse:
- **No market hypothesis is derived from Thm 3.3's quantisation.** The GC_n hypothesis is
  not plausibly satisfied by real quote grids, and the theorem is conditional on an open
  conjecture. Deriving a "forbidden counts" market rule from it would be exactly the
  over-interpretation the packet quality rubric prohibits. Recorded here as a deliberate
  non-claim.

## Candidate Hypotheses — BH-H1 … BH-H4 (OPEN / NOT TESTED)

**BH-H1 (unisolvence of calibration).** A bivariate degree-n calibration grid must be
n-poised — equivalently the collocation matrix has full rank `N = C(n+2,2)` — for the
fitted surface to be uniquely determined by the quotes.
*Falsifier:* rank-deficient grids still yield a unique, stable surface because
regularisation pins the null space; then the binding requirement is regularised
identifiability, not poisedness.

**BH-H2 (collinearity cap).** By Cor 1.8(i), a degree-n bivariate calibration grid cannot
carry more than n+1 nodes on a single line in the calibration plane; exceeding it makes
the set n-dependent (Prop 1.7) and the fit non-unique along that slice.
*Falsifier:* grids with more than n+1 collinear nodes produce unique fits without
regularisation. **Testable on synthetic grids; requires no market data.**

**BH-H3 (existence ≠ identification — methodological guard).** n-solvability guarantees a
solution, not a unique one. Every MSI fitted object must report a uniqueness/rank check
separately from fit quality.
*Falsifier:* none as a market signal; retained as a methodological guard.

**BH-H4 (conditional-theorem discipline — methodological guard).** A result resting on an
open conjecture is not an established fact. Thm 3.3 is conditional for n ≥ 6 and
unconditional only for n ≤ 5; MSI must carry the same distinction for its own results.
*Falsifier:* none as a market signal; retained as a methodological guard.

No thresholds, scores, signals, weights or trading rules are derived.

## Evidence and Action Boundary

No OHLCV, trades, order book, derivatives, funding, liquidations, news or social data
retrieved or analysed. Historical crypto-market data remains under owner HOLD. No model
fit, event study, backtest, replay, paid API, trade, or OKX CryptoScalp Pro / Kraken Pilot
change. No doctrine acceptance. No hypothesis promoted. Manual sequential A/B/C passes in
one assistant session; no persistent agent runtime; no independent human review.

---

*Full text read; figures not visually inspected; peer-review status not established from
the source. Artifacts staged for repository commit by the founder.*
