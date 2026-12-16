# Momentum Radar — Kitap Çıkarımları Ajan Test Kuyruğu v0.1

**Tarih:** 2026-12-10  
**Bağlam:** Master Research Roadmap v2.1; Special Agent Operating Pack v0.2  
**Durum:** Tasarım ve görev ataması kaydı. Kalıcı/bağımsız arka plan ajan runtime'ı kurulduğu anlamına gelmez. Görevler uzman rolleri üzerinden yürütülebilir; gerçek veri hesapları kaynak izinleri ve veri kalite kapılarına bağlıdır.

## 1. Amaç
Kitap arşivi incelemelerinden türetilen D-CAND-01–13 ve ilgili WTP/HEN/FPP hipotezlerini eleştirel biçimde sınanabilir görevlere dönüştürmek. Ajan rolleri kitap iddialarını tekrar etmek yerine:
- operasyonel tanım önermek,
- alternatif açıklamaları ve yanlışlama koşullarını yazmak,
- veri gereksinimi ve kaynak kısıtlarını belirtmek,
- başarısız/negatif örnekleri dahil etmek,
- bağımsız doğrulama için denetlenebilir çıktı üretmekle yükümlüdür.

## 2. Ortak görev kayıt sözleşmesi
Her görev çıktısı aşağıdaki alanları taşımalıdır:
- task_id, parent_task_id, assigned_role, task_title
- source_refs, doctrine_ids, hypothesis_ids
- question, scope_in, scope_out
- required_data, source_rights_status, data_quality_gate
- operational_definition, feature_availability_cutoff_utc
- target_definition, comparison/control_design
- evaluation_method, multiple_testing_plan
- falsification_conditions, alternative_explanations
- evidence_grade (CONFIRMED / SUPPORTED / WEAK_EVIDENCE / REJECTED / NOT_TESTED / INSUFFICIENT_DATA)
- execution_status (DESIGN_ONLY / BLOCKED / RUNNING / COMPLETE)
- artifacts, reviewer, reviewer_independence, limitations, next_action

Eksik alanlar uydurulmaz; bilinmiyorsa UNKNOWN/NOT TESTED yazılır. Bir rolün kendi çıktısını bağımsız doğrulama olarak işaretlemesi yasaktır.

## 3. İlk görev paketi

| Task ID | Atanan rol | Kapsam | Çıktı | Başlangıç durumu |
|---|---|---|---|---|
| BK-001 | Research Orchestrator | D-CAND-01–13, WTP/HEN/FPP hipotezlerini tekil ve çakışmasız test paketlerine ayır; bağımlılıkları ve öncelikleri yönet. | Ana görev manifesti, bağımlılık grafiği, açık blokajlar | DESIGN_ONLY |
| BK-002 | Knowledge & Data Provenance | FPP/kitap hipotezlerinin her biri için gerekli alanları, kaynak/izin ve lineage gereksinimlerini eşleştir. Veri erişimini izinsiz genişletme. | Kaynak-alan-hipotez matrisi; hak durumu | DESIGN_ONLY |
| BK-003 | Market Universe & OHLCV | 5m/15m/1h/6h/24h testleri için mevcut kohort ve interval uygunluğunu, ham mum kalite kapılarını ve eksik alanları tanımla; indirme yapma. | Kohort/interval uygunluk ve kalite kontrol planı | BLOCKED_FOR_EMPIRICAL_RUN |
| BK-004 | Technical & Lifecycle Science | ACF/STL/entropy/Hurst/change-point/ARCH ve hareket yaşam döngüsü hedeflerini tek yönlü, geçmişe bakmayan operasyonel tanımlara çevir. | Formül sözlüğü, cutoff, target/label sözleşmesi | DESIGN_ONLY |
| BK-005 | Behavioral & Cross-Disciplinary Science | Kahn/Selden/Straker/Gibson/Withers/Henderson fikirlerini gözlenebilir proxy'lere çevir; metaforları ölçülebilir olgudan ayır; proxy geçerliliğini eleştir. | Hipotez-proxy-alternatif açıklama matrisi | DESIGN_ONLY |
| BK-006 | News & Catalyst Intelligence | Tarihsel kitap çıkarımlarının haber/katalizörle karıştırılmasını önleyecek publish/event/retrieval timestamp sözleşmesini kur. | Haber zamanlama ve kanıt hiyerarşisi kontrol listesi | DESIGN_ONLY |
| BK-007 | Social & Attention Intelligence | Sosyal dikkat/katılım hipotezleri için izinli veri, örnekleme, temsil ve platform yanlılığı kontrolünü tasarla; veri toplama yok. | Sosyal veri erişim/kalite ve ölçüm tasarımı | BLOCKED_BY_RIGHTS_REVIEW |
| BK-008 | Case Autopsy & Archive Curator | Her hipotez için pozitif, başarısız ve matched-control vaka şablonunu; olay örtüşmesi ve post-event pencerelerini tanımla. | Vaka karşılaştırma şablonu ve seçim politikası | DESIGN_ONLY |
| BK-009 | Independent Validation | BK-001–008 planlarını originating role'den ayrı gözden geçir; leakage, survivorship, multiple testing, base rate, regime drift ve reviewer independence denetle. | PASS / FAIL / NOT TESTED metodoloji incelemesi | NOT_STARTED |
| BK-010 | Research Advisor | Bulguları yalnızca kanıt sınıfına göre sentezle; strateji/işlem emri üretme. | Karar notu: desteklenen, reddedilen, test edilmemiş fikirler | WAITING_FOR_EVIDENCE |

## 4. Kitap/inceleme kaynak sicili
Mevcut çalışma sicili: altı tarihsel kaynak ve FPP3'ün farklı bölümlerine ait dört hedefli inceleme kaydı (007–010). Bu, on ayrı kitap anlamına gelmez. Kapsamlar:
- Otto H. Kahn (1917), *The New York Stock Exchange and Public Opinion* — inceleme 001.
- G. C. Selden (1912), *Psychology of the Stock Market* — inceleme 002.
- F. Straker (1904; 3. baskı 1920), *The Money Market* — inceleme 003.
- Thomas Gibson (1907), *The Cycles of Speculation* — inceleme 004.
- Hartley Withers (1916), *International Finance* — inceleme 005; ilk geçiş eleştirel tarama.
- Hubert D. Henderson (1922), *Supply and Demand* — inceleme 006; yapılandırılmış kısmi/ilk geçiş.
- Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3. baskı (2021) — inceleme 007 Ch.5; 008 Ch.2–4 ve 13; 009 Ch.4.1–4.4 derinleştirme; 010 Ch.5.1–5.10 hedefli inceleme.

## 5. Değişmez sınırlar
- Phase 0.3 CLOSED kararı korunur; rutin olarak yeniden açılmaz.
- Phase 0.3 kapanışı yeni veri edinme/saklama izni değildir.
- Veri hakları teyit edilmeden bulk download veya sosyal veri toplama yapılmaz.
- Kitaplardan türetilen fikirler aday hipotezdir; kaynak otoritesi ampirik kanıt değildir.
- Başarılı örnekler kadar başarısız ve kontrol dönemleri de incelenir.
- %20 günlük kapanış etiketi tarihsel uyumluluk içindir; erken algılamanın alt eşiği değildir.
- OKX CryptoScalp Pro tamamen ayrı kalır; kod, parametre, log, test veya otomatik entegrasyona dokunulmaz.
- “Arka planda ajan çalıştı” ifadesi yalnızca gerçek run/çıktı kanıtı varsa kullanılır.

## 6. İlk çalışma sırası
1. BK-001 görev manifesti ve bağımlılıkları sabitle.
2. BK-002 ve BK-003 kaynak/veri uygunluğunu salt-okunur biçimde denetle.
3. BK-004 ve BK-005 operasyonel tanım ve yanlışlama tasarımlarını hazırla.
4. BK-008 pozitif/negatif/control vaka seçimini standardize et.
5. BK-009 bağımsızlık sınırlamasını açıklayarak metodoloji denetimi yapsın.
6. Ancak veri hakları + veri kalite kapıları geçerse sınırlı ampirik pilot başlat.

**Şu anki dürüst durum:** Kitap hipotezlerinin ajan rolleriyle görevleştirilmesi başlatıldı; ham OHLCV üzerinde bu görev paketinden yeni ampirik test sonucu üretilmedi.


## 7. Kademeli bilgi aktarımı ve ajan bağlamı
Kullanıcı yönlendirmesi (2026-12-10): Kitap arşivinden çıkan analizler uzman rollere bir kerede yığılmayacak; küçük, sürümlü ve kaynak bağlantılı bilgi paketleri halinde peyderpey aktarılacak. Amaç ajanların görevlerini doğru bağlamla yapması ve doktrin adaylarının daha isabetli, yanlışlanabilir hale gelmesidir.

Uygulama:
- Her paket kaynak inceleme dosyalarına referans verir; kaynak iddiası, MR yorumu, hipotez, alternatif açıklama ve yanlışlama şartlarını ayırır.
- Paketler sırayla yüklenir; bir paketin kapsamı, veri izni ve test durumu açık yazılır.
- Ajan görevleri yalnızca kendilerine gerekli pakete bağlanır; tüm arşiv tek seferde bağlam yığını yapılmaz.
- Paketler kalıcı/bağımsız ajan sistemine otomatik enjekte edildi diye iddia edilmez. Mevcut kanıt yalnızca sürümlü GitHub bilgi tabanı ve görev referansıdır.
- Her yeni paket sonrası görev çıktıları ve doktrin adayları güncellenir; bağımsız reviewer ayrılığı yoksa BK-009 PASS veremez.

İlk paket: [AGENT_KNOWLEDGE_PACKET_001_v0.1.md](AGENT_KNOWLEDGE_PACKET_001_v0.1.md) — Kahn, Selden, Straker, Gibson ve ana proje charter. Paket 002 sıradaki tarihsel kaynak kümesi: Withers + Henderson.


## 8. Comparative synthesis gate and Packet 002 (2026-12-10)

The user clarified that learning must be comparative: new knowledge is to be checked against prior knowledge, contradictions identified, weak/false claims filtered, and both supported and unproven ideas treated seriously. Therefore, no new source packet is distributed as a standalone summary. It must include overlap, tensions, evidence weight, alternative explanations and falsification criteria.

Created and read-back verified:
- [WITHERS_HENDERSON_FPP3_COMPARATIVE_MATRIX_v0.1.md](../synthesis/WITHERS_HENDERSON_FPP3_COMPARATIVE_MATRIX_v0.1.md) — detailed matrix across Withers, Henderson, Kahn, Selden, Straker, Gibson and FPP3.
- [AGENT_KNOWLEDGE_PACKET_002_v0.1.md](AGENT_KNOWLEDGE_PACKET_002_v0.1.md) — staged agent context with source scope, convergence, tensions, six NOT TESTED hypotheses and role assignments.

Key unresolved tensions: equilibrium tendency vs dynamic regime; intermediary-supported liquidity vs independent participation; transparency vs false confidence/crowd synchronization; historical cycle narratives vs statistical periodicity; economic constructs vs OHLCV proxies.

**Important scope:** Withers 005 is first-pass critical survey; Henderson 006 is structured first-pass survey; FPP3 008–010 are targeted chapter reviews. This is synthesis of those review records, not a claim that every original source has already undergone line-by-line scholarly audit. No raw OHLCV empirical run occurred. All six WH-F hypotheses remain NOT TESTED. Packet existence does not imply automatic injection into a persistent agent runtime.

Next: continue the source audit, refine proxy validity and data-rights mapping (BK-002/BK-005), then independently review operational labels and test design (BK-004/BK-009). Do not promote any doctrine to ACCEPTED based on conceptual agreement alone.

## 2026-12-10 — Open question register and staged role assignments
New governing research register: `research/synthesis/OPEN_RESEARCH_QUESTIONS_AND_AGENT_ASSIGNMENTS_v0.1.md`.

Preserve Q-001–Q-012 as OPEN questions. In particular, do not close the possibility that trend strength, Hurst persistence, low spectral entropy or cycles may carry conditional information. Equally, do not promote any of them to signal status. The task is to understand definitions, contexts, confounds, source disagreements and observability while continuing archive review.

Role allocation:
- BK-002: source provenance, exact claims, editions/pages and terminology.
- BK-003: OHLCV/market-structure observability, proxy limits and data rights.
- BK-004: trend/Hurst/entropy/change-point/cycle conceptual analysis.
- BK-005: behavioral/economic mechanisms and historical-source mapping.
- BK-006: news/event taxonomy and time alignment, no causal inference by coincidence.
- BK-007: social attention vs executed activity, provenance and platform bias.
- BK-008: existing case archive gap audit and competing explanations.
- BK-009: conceptual red-team, alternative explanations and proxy-overreach review; no immediate test mandate.
- BK-010: synthesis editor, reading order and doctrine-readiness assessment.

Assignments are staged context only, not proof of autonomous agent execution. Do not dump all materials at once.

## 9. Historical market mechanism synthesis and expanded assignments — 2026-12-10

New source-comparison artifact: [HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md](../synthesis/HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md).

Current priority is deeper historical concept comparison—not immediate empirical testing. The central research object is a coherent explanation of movement generation: initial market conditions, expectations/information, attention/participation, positioning and order flow, executable liquidity and price impact, feedback, and possible continuation/exhaustion/reversal. This is a provisional map, not an accepted causal chain.

The two-sided uncertainty principle governs every role: an unproven possibility is not rejected merely for lacking proof; a plausible possibility is not accepted merely for sounding reasonable. Unanswered questions remain in the register and must be refined rather than discarded. Q-013–Q-019 extend the existing Q-001–Q-012 register.

### Next staged assignments
1. **BK-002 + BK-005:** source-faithful deep comparison of Selden expectation/position/attention; Straker funding/collateral/liquidity network; Withers intermediation/inventory/reputation; Gibson speculative phases and event/fragility; Henderson marginal analysis.
2. **BK-003:** map observable vs proxy-only vs latent variables and data-rights boundaries for marginal participation, order flow, depth, replenishment, funding and venue concentration.
3. **BK-004:** map technical feature families to possible movement phases without defining thresholds or trade instructions.
4. **BK-006 + BK-007:** distinguish event/publication/public-availability times and social attention from executed market participation.
5. **BK-008:** audit existing cases for evidence supporting competing mechanism explanations; no new test run by default.
6. **BK-009:** red-team every causal link for reverse causality, common causes, hindsight, proxy overreach and missing alternatives.
7. **BK-010:** integrate outputs into a concept glossary, contradiction register and doctrine-readiness assessment.

Deliver work in small packets. Every packet must retain source scope, opposing interpretations, conditions, unknowns and evidence requirements. GitHub assignment records are staged context only; do not claim background execution without run evidence.


## 10. Packet 003 — five-source deep comparison (2026-12-10)

New comparative dossier:
`research/synthesis/SELDEN_STRAKER_WITHERS_GIBSON_HENDERSON_DEEP_COMPARISON_v0.1.md`

New staged context:
`research/agents/AGENT_KNOWLEDGE_PACKET_003_v0.1.md`

Incremental role work:
- BK-002: claim-to-source traceability, editions/passages, scope and attribution audit.
- BK-003: OHLCV vs trades/L2/derivatives/news observability and data-rights matrix; no acquisition.
- BK-004: past-only operational definitions for lifecycle phases, marginal-impact proxies and regime-conditioned transitions; no thresholds or tests.
- BK-005: concept ontology and mechanism/alternative-explanation matrix across the five sources.
- BK-006: event/publication/revision/ingestion timestamps and expectation-evidence standard.
- BK-008: read-only mapping of historical case archive gaps.
- BK-009: adversarial review for proxy overreach, hindsight, selection, confounding and alternative explanations.
- BK-010: doctrine-readiness memo after role outputs; no doctrine acceptance.

All new tasks remain DESIGN_ONLY or NOT_STARTED. Q-020–Q-027 are OPEN / NOT TESTED. No OHLCV, trade, L2 or derivatives data was analyzed in this step. The packet is staged GitHub context, not automatic injection into a persistent runtime. Do not describe any role as RUNNING or COMPLETE without its actual output artifact and commit.


## 11. BK-004 operational concept draft (2026-12-10)

New draft:
`research/synthesis/OPERATIONAL_CONCEPTS_LIFECYCLE_AND_MARGINAL_IMPACT_v0.1.md`

The draft separates decision cutoff, lookback window and future assessment horizon; defines candidate lifecycle vocabulary (precondition, activation, initial reaction, propagation, continuation, decay, absorption candidate, terminal outcome, re-activation candidate); and distinguishes trade volume, trade count, aggressor flow, signed notional, OFI, displayed depth, executable depth, replenishment and price-impact proxies.

This is a **design draft**, not an empirical result or accepted state-label specification. No thresholds, weights, event labels, tests or data acquisition were created. BK-004 remains DESIGN_ONLY pending source/role review. All open decisions in section 8 of the draft remain open.


## 12. FPP3 Chapters 5–8 integrated forecasting method — 2026-12-10

New integrated framework: research/synthesis/FPP3_CH5-7_INTEGRATED_FORECAST_EVALUATION_FRAMEWORK_v0.1.md.
New source review: research/book_archives/FULLTEXT_REVIEW_013_HYNDMAN_ATHANASOPOULOS_2021_CH8_EXPONENTIAL_SMOOTHING.md.
New staged context packet: research/agents/AGENT_KNOWLEDGE_PACKET_004_FPP3_CH5-8_FORECASTING_METHOD_v0.1.md.

Incremental assignments: BK-001 owns dependency/cutoff/baseline sequencing; BK-002 exact source locators and scope; BK-003 target-series/units/positivity/frequency suitability; BK-004 past-only feature/lifecycle mapping; BK-005 mechanism vs predictive association and confounders; BK-006 event-time and ex-ante availability; BK-007 point-in-time social data and revision bias; BK-008 positive/failed/non-event/matched-control cases; BK-009 adversarial leakage/baseline/selection/regime/reviewer audit; BK-010 readiness synthesis.

EVAL-H1–H6 and ETS-H1–H6 are OPEN / NOT TESTED. SES, Holt, damped Holt, Holt-Winters and ETS are candidate comparison families, not accepted models. No data acquisition, empirical run, model fit or forecast is authorized by this context packet. The packet is staged context only; no autonomous role execution is claimed. BK-009 remains NOT TESTED absent a genuinely separate reviewer.


## 13. Target-series and Chapter 8 suitability map — 2026-12-10

New conceptual map: `research/synthesis/CH8_TARGET_SERIES_AND_SMOOTHING_SUITABILITY_MAP_v0.1.md`.
New staged agent context: `research/agents/AGENT_KNOWLEDGE_PACKET_005_TARGET_SERIES_AND_MODEL_SUITABILITY_v0.1.md`.

The map separates four jobs: state description/detection; forecasting a measurable series; event probability/timing; and causal/mechanism explanation. It maps price/log-price, signed return, absolute return/realized volatility, venue/quote-specific volume, normalized activity, count/flow, liquidity proxies, binary event labels and cross-sectional breadth to candidate smoothing-method suitability and limitations.

The candidate baseline ladder is design-only. SES, Holt, damped Holt, Holt-Winters and ETS remain unselected candidates. Signed returns must not be paired with multiplicative-error ETS; seasonality must not be assumed; AICc does not replace chronological outer evaluation. The note retains TSM-H1–H7 as OPEN / NOT TESTED.

Incremental role assignments are in Packet 005. No empirical work, data acquisition, model fit, forecast, event study, backtest, threshold optimization or OKX change occurred. Packet 005 is staged GitHub context, not proof of autonomous agent execution. BK-009 remains NOT TESTED absent a genuinely separate reviewer.


## 14. FPP3 Chapter 9 ARIMA targeted review — 2026-12-10

New source review: `research/book_archives/FULLTEXT_REVIEW_014_HYNDMAN_ATHANASOPOULOS_2021_CH9_ARIMA_MODELS.md`.
New staged agent context: `research/agents/AGENT_KNOWLEDGE_PACKET_006_FPP3_CH9_ARIMA_v0.1.md`.

The review covers stationarity/differencing, AR/MA/ARIMA, MLE, AICc order selection, automatic Hyndman–Khandakar selection, residual diagnostics, forecast intervals, seasonal ARIMA and ARIMA-vs-ETS. Core cautions: minimal interpretable differencing; over-differencing can induce artificial autocorrelation; AICc does not select d reliably and cannot directly compare ETS with ARIMA; automatic selection does not replace diagnostics or chronological outer evaluation; intervals may be too narrow.

ARIMA-H1–H7 are OPEN / NOT TESTED. ARIMA is a complementary candidate family, not accepted. Conditional-volatility methods remain a separate candidate family for volatility targets. No empirical data work or OKX change occurred. Packet 006 is staged context only; autonomous agent execution is not claimed.


## 15. Conditional-volatility literature review — 2026-12-10

New source review: `research/book_archives/FULLTEXT_REVIEW_015_CONDITIONAL_VOLATILITY_ARCH_GARCH.md`.
New staged agent context: `research/agents/AGENT_KNOWLEDGE_PACKET_007_CONDITIONAL_VOLATILITY_ARCH_GARCH.md`.

The review covers Engle ARCH (1982), Bollerslev GARCH (1986), asymmetric volatility extensions (including GJR), heavy-tail innovation distributions, realized-volatility/HAR families and bounded cryptocurrency-volatility literature. It separates conditional variance, conditional standard deviation, absolute/squared return, realized variance, range-based measures and event probability. Volatility magnitude is not direction; GARCH is not an event classifier. Daily OHLCV does not reconstruct high-frequency realized variance. Persistence can be confounded by structural breaks and regime mixture.

VOL-H1–H8 are OPEN / NOT TESTED. No data acquisition, ARCH-LM, residual diagnostics, model fit, forecast, model comparison, event study, backtest or threshold optimization occurred. Existing source-specific rights decisions remain unchanged; this packet grants no permission. Packet 007 is staged context only, not evidence of autonomous agent execution. BK-009 remains NOT TESTED without a genuinely separate reviewer. No OKX changes.

Incremental role assignments are in Packet 007. Next conceptual work: compare volatility candidates with the complete target ontology and identify candidate event-probability/count-flow families before doctrine synthesis.


## 16. KYD ve Terazi ön çalışmalarının karşılaştırmalı denetimi — 2026-12-10

Yeni sentez: research/synthesis/KYD_TERAZI_COMPARATIVE_DOCTRINE_AUDIT_v0.1.md.

- KYD (R/T, SMA/ATR, MACD, RSI, mum-hacim, seviyeler, canlı L2) ile Terazi (altı kapı, dört aday hâl, sabırlı/akıntı modları) ayrı araştırma çerçeveleri olarak tutuldu; skorları veya kuralları birleştirilmedi.
- Ortak ilkeler: attention/position/flow ayrımı; price progress/activity ayrımı; piyasa rejimi ve quote/venue bağlamı; event/publication/revision/ingestion ayrımı; önceden tanımlı risk ve hindsight kontrolü.
- KYD proxy sınırları: SMA ortalama maliyet değildir; RSI/MACD doğrudan crowd psychology ölçmez; düşük hacim/büyük hareket otomatik düşük direnç değildir; yüksek hacim/düşük ilerleme OHLCV ile absorpsiyon kanıtlamaz; canlı L2 duvar indirimi ve spoofing yorumu doğrulanmış değildir.
- Terazi sınırları: funding/OI/liquidation/flows/on-chain ayrı veri katmanlarıdır ve mevcut hak matrisiyle onaylanmış değildir; zorunlu satış/pozisyon yoğunluğu spot OHLCV'den çıkarılamaz. Dört hâl evrensel sıra değildir.
- KTD-H1–H4 ve TER-H1–H4 OPEN / NOT TESTED. Sentetik test beyanı performans kanıtı değildir.
- KYD kod dosyası bu oturumdaki GitHub aramasında bulunamadı; kod incelemesi bekliyor. Terazi'nin 74 kitap/7.5m sözcük beyanı manifest/SHA ile henüz eşleştirilmedi.
- Doktrin kararı: NOT READY FOR IMPLEMENTATION. Hak matrisi değişmedi; OKX'e dokunulmadı.


## 17. George Graham Rice — publicity, promotion, financing and market fragility (2026-12-10)

New full-text first-pass review: research/book_archives/FULLTEXT_REVIEW_018_RICE_MY_ADVENTURES_WITH_YOUR_MONEY.md.
New staged agent packet: research/agents/AGENT_KNOWLEDGE_PACKET_008_RICE_PROMOTION_PUBLICITY_FINANCING_v0.1.md.

Source: George Graham Rice, My Adventures With Your Money (1913), Project Gutenberg #44274; archived object research/book_archives/pg44274-images.html; source blob SHA 525bd0dbc1418c3af8a53286dea3138f0fd0031f. Foreword and Chapters I–XII were inspected in a full-text first pass. The author is a participant/promoter/publicist with clear self-interest; autobiographical claims, numerical totals, accusations and quoted conversations remain unverified until independently corroborated.

RICE-01–15 capture publicity, selective success reporting, prestige/technical language, mining promotion, press narratives, short/borrowed stock, credit/margin, sponsor support, conflicts of interest and the author's normative conclusion about productive capital formation.

**Cross-source comparison:**
- Le Bon: prestige/repetition/contagion overlap; psychological crowd and deliberate promotional campaign are different mechanisms.
- Kahn/Selden: public opinion/attention versus effective position; publicity is not executed demand.
- Butler: float, short interest, margin and stop conditions; distinguish issued supply, float, borrow, collateral and turnover.
- Straker/Withers: credit, collateral, intermediation and inventory; displayed liquidity is not financing liquidity.
- Gibson/Henderson: boom/bust, breadth and marginal conditions; retrospective episodes do not prove cycles or causal order.
- FPP3/ARCH-GARCH: evaluation and conditional variance do not identify intent or positive direction.

**Data comparison boundary:** no direct data-backed overlap or contradiction was established. The current repository handoff does not identify a verified reusable raw OHLCV cohort artifact; isolated PORTAL/ACE candle checks do not test publicity/financing mechanisms. No independent historical fact-check, crypto dataset analysis or empirical test was performed.

RICE-H1–H8 are OPEN / NOT TESTED. The staged packet assigns work to BK-001–BK-010, including source locator/corroboration, observability/rights, lifecycle decomposition, cross-source critique, event timestamps, social measurement design, positive/negative/control cases, adversarial review and evidence-graded synthesis. Packet existence is not autonomous agent execution. BK-009 remains NOT TESTED absent a genuinely separate reviewer.

No new data rights, thresholds, scores, strategy or OKX changes. The BK-003 rights matrix remains binding and unchanged.


## 18. Mandatory repeatable protocol for every archive source

This is a standing workflow requirement, not a one-book exception. No book is marked complete on summary alone. For every source, the orchestrator must:
1. Read the current handoff, this queue, BK-002 traceability register, BK-003 rights/observability matrix, source inventory and all directly relevant prior reviews before starting.
2. Record bibliographic identity, edition, archive path, immutable source blob SHA, source/edition rights caveat and actual review scope.
3. Extract a source-faithful claim register with stable IDs; separate author assertion, review-record statement, MR interpretation and independently corroborated fact.
4. Compare each relevant claim with prior books, technical literature, existing project case records and available historical/market data. State explicitly whether comparison is conceptual, source-corroborated or data-backed; if the data are absent or unsuitable, mark NOT AVAILABLE / NOT TESTED rather than infer.
5. Record convergence, contradiction, scope mismatch, time-scale mismatch, alternative mechanisms, source bias and falsification conditions. Preserve unresolved conflicts; do not force a single narrative.
6. Map claims to observable, proxy-only and latent variables; identify minimum data, UTC cutoff, source lineage, quality gates and source-specific rights. No data acquisition is authorized by a book review or agent packet.
7. Create role-specific staged tasks for BK-001–BK-010 using the shared task schema. Assign only the relevant material; no autonomous execution is claimed without actual run evidence and output artifacts.
8. Update the source inventory, agent queue and handoff; create a synthesis/packet only when the new source adds substantive information.
9. Read back every GitHub write and verify exact markers, content and SHA. Do not mark a source or task complete if any required layer is missing.

Minimum evidence labels: SOURCE-ASSERTED; REVIEW-RECORDED; INDEPENDENTLY-CORROBORATED; PROJECT-DATA-SUPPORTED; HYPOTHESIS; NOT-TESTED; INSUFFICIENT-DATA; CONTRADICTED. Conceptual overlap is never empirical confirmation. The user's archive-first gate remains in force; no test phase is advanced merely because a hypothesis has been written.


## 19. John Francis — Chronicles and Characters of the Stock Exchange (1850)

New full-text first-pass review: `research/book_archives/FULLTEXT_REVIEW_019_FRANCIS_CHRONICLES_CHARACTERS_STOCK_EXCHANGE.md`.
New staged agent packet: `research/agents/AGENT_KNOWLEDGE_PACKET_009_FRANCIS_STOCK_EXCHANGE_HISTORY_AND_INFORMATION_ASYMMETRY_v0.1.md`.

Source: John Francis, *Chronicles and Characters of the Stock Exchange* (1850), Project Gutenberg #70656; archive `research/book_archives/pg70656-images.html`; source blob SHA `13b69cdffd4858d235aa7aee676ef68212f26ace`. Full archived HTML was inspected in a structured first pass: Preface, Chapters I–XVIII, Appendix, index and transcriber notes. Francis explicitly says the main work is popular narrative, not statistical. Chapter XVII warns that some Exchange legends are difficult to prove. Appendix *The Anatomy of Exchange Alley* is a separate polemical text; Gutenberg contributor metadata lists Daniel Defoe, but exact authorship/date/edition provenance remains unresolved.

FRA-01–15 record public borrowing, false intelligence, strategic signaling, time bargains, speculative credit, settlement/default discipline, crisis transmission, promotion, foreign-loan conflicts, political news and productive-capital tensions. FRA-H1–H8 are OPEN / NOT TESTED.

**Cross-source comparison:** Rice overlaps on publicity/false news/intermediary conflicts and financing fragility; Le Bon on repetition/prestige but not strategic misinformation; Kahn/Selden on attention versus executed position; Butler on time bargains/credit; Straker/Withers on financing/intermediation; Gibson/Henderson on historical crisis narratives without universal phase proof. Similarity among historical narratives is not independent corroboration.

**Evidence boundary:** no historical fact-check or crypto data test was performed. No OHLCV, trades, L2, derivatives, news, social, ownership, financing or settlement data were acquired or analyzed. The handoff does not establish approved data sufficient for these tests. Rights matrix unchanged; no new acquisition rights; no signal/threshold/strategy; OKX untouched. BK-002 remains PARTIAL / OPEN; BK-009 remains NOT TESTED without separate reviewer.

**Next archive candidate:** inspect and select the next source based on actual metadata and likely incremental value; `pg44052-images.html` (*Profitable Stock Exchange Investments*, Henry Voorce Brandenburg) is a shorter candidate, but must be read before claims are made.


## 20. Henry Voorce Brandenburg & Co. — *Profitable Stock Exchange Investments* (1901)

New full-text first-pass review: `research/book_archives/FULLTEXT_REVIEW_020_BRANDENBURG_PROFITABLE_STOCK_EXCHANGE_INVESTMENTS.md`.
New staged agent context: `research/agents/AGENT_KNOWLEDGE_PACKET_010_BRANDENBURG_AVERAGING_DIVERSIFICATION_GUARANTEES_v0.1.md`.

Source: Project Gutenberg #44052; `research/book_archives/pg44052-images.html`; source blob SHA `05eb186d0aac6970f8b18cbc9f4789931d79b31c`. The first-pass review inspected cover/title, preface, core investment pitch, averaging/insurance analogy, Western Union and American Sugar examples, $500,000 debenture offer, operating claims, dictionary, conclusion, Q&A and company solicitation.

BRA-01–15 record the source claims; BRA-H1–H8 are OPEN / NOT TESTED. The source is a promotional booklet and company prospectus. It solicits funds for three-year debenture bonds and claims to guarantee principal and 5% interest, while forecasting 25–50% annual returns. The issuer's claims do not establish independent collateral, audited solvency, actual issuance, realized performance or payment history.

**Arithmetic check:** Ten-share lots at each price 90 through 70 inclusive produce 210 shares, $16,800 cost, $80 average price and $2,100 gross mark-to-market gain if price returns to 90. This is internally consistent under the stated schedule, but excludes prices below 70, permanent impairment, non-recovery, dividend cuts, costs, taxes, slippage, time and capital constraints. A $5 annual dividend per share implies $1,050 / $16,800 = 6.25% gross yield under the source's par/dividend assumptions. The advertised “more than 43% annual income” cannot be reproduced from the presented schedule. The American Sugar “4,900 times par value” metric is undefined.

**Cross-source comparison:** Butler (intrinsic value/dividends/positioning), Rice (promotion/selective success/self-interest), Francis (securities promotion/intermediary incentives), Le Bon (authority/repetition as conceptual context), Kahn/Selden (attention vs effective capital/position), Straker/Withers (financing/collateral/intermediation), FPP3/ARCH-GARCH (time-series/variance not proof of recovery). Conceptual overlap is not corroboration.

**Observability and limits:** A path-dependent averaging-down test would require corporate-action-adjusted prices, delisted/failed securities, dividends, finite capital, correlation and execution assumptions. Collateral, custody, beneficial ownership, investor funding and issuer solvency require non-OHLCV records. No market data, issuer history, contract, collateral or performance verification was acquired. No rights status changed; BK-003 remains binding. No OKX change.

Packet 010 stages BK-001–BK-010 role assignments. No autonomous agent run is claimed; BK-009 remains NOT_TESTED without an independent reviewer. BK-002 remains PARTIAL / OPEN.


## 21. William Cotton — dealer quotes, spread, carry and intermediary incentives (2026-12-10)

**Source review:** `research/book_archives/FULLTEXT_REVIEW_021_COTTON_EVERYBODYS_GUIDE_TO_MONEY_MATTERS.md`. William Cotton, *Everybody's Guide to Money Matters* (London, 1898), Project Gutenberg #1903; archive `research/book_archives/pg1903-images.html`; source blob SHA `207c07b4df9d84bab9233b4e0db0afc9825468c4`. Full HTML first-pass inspection; Preface, Chapters I–XI, Appendix, interest table, correspondence and transcriber/license notes; deeper focus on Ch. III, IV, VII, VIII and X.

**Claim register:** COT-01–COT-20. Key additions: historical broker/jobber two-way quotes, bid/offer spread plus separate brokerage, bill discounting, deposit maturity, contango/backwardation and settlement, rumour-driven booms/distribution, intermediary conflicts, partly paid capital, collateral/title, claim seniority, common shocks and withdrawal/governance risk.

**Cross-source comparison:** Cotton adds an explicit execution path to Selden/Kahn's attention-versus-position distinction; complements Straker/Withers on funding and intermediary liquidity; connects to Butler on float/short/carry, Rice/Francis/Le Bon on publicity and information asymmetry, and FPP3/ARCH-GARCH on the limits of time-series features. Historical jobbers are not modern market makers; historical settlement terminology is not perpetual funding. Similarity is conceptual, not independent corroboration.

**Hypotheses:** COT-H1–H8 OPEN / NOT TESTED. Spread-conditioned price progress; funding/carry context; attention-versus-execution gap; distribution/concentration fragility; venue-specific settlement calendar; issuer/collateral fragility; common-factor exposure; intermediary incentive asymmetry.

**Observability/rights:** OHLCV cannot reveal spread, executable depth, replenishment, aggressor flow, funding/borrow, ownership/inventory, collateral quality or solvency. Those require distinct source classes and approvals. No data acquisition or rights change. The Gutenberg source's transcriber warns that table errors were retained; numeric table use requires print-source verification.

**Agent packet:** `research/agents/AGENT_KNOWLEDGE_PACKET_011_COTTON_DEALER_QUOTES_SPREAD_CARRY_v0.1.md` stages BK-001–BK-010 assignments. Packet existence is not autonomous execution; BK-009 remains NOT TESTED without a separate auditable reviewer.

**No empirical work:** no crypto data, quotes, trades, L2, funding, news/social or issuer records acquired or analyzed; no model, event study, backtest, thresholds or strategy. No OKX CryptoScalp Pro changes.


## 22. Archive-closed completion objective and deferred agent activation (2026-12-10)

**Binding project direction:** User confirms the current archive is sufficient and no further archive additions can be provided. Freeze the existing corpus for this research cycle. Do not ask for more books/files or opportunistically expand the book archive. Complete inventory reconciliation, deduplication, integrity classification and review of every eligible unique in-scope source. Corrupt, empty, inaccessible, duplicate, auxiliary and out-of-scope objects receive explicit dispositions; they are not silently counted as reviewed.

**Governing plan:** `research/governance/ARCHIVE_CLOSED_RESEARCH_COMPLETION_AND_RELEASE_PLAN_v0.1.md` (version 0.1). It defines corpus freeze, source review, scientific synthesis, rights-cleared empirical validation, doctrine candidate/red-team review, deferred agent activation, separate scalp release gates and definition of done.

**End-state requested:** (1) evidence-based Momentum Radar doctrine; (2) BK-001–BK-010 agent operating system prepared now and activated only after the research readiness gate; (3) a final scalp-system readiness outcome in parallel. “Prepared” is not “running”; no agent status may be advanced without runtime logs and inspectable outputs. Agent activation order and contracts must be completed and tested before execution.

**Scalp boundary:** OKX CryptoScalp Pro remains a separate project. This queue does not authorize changes to its code, parameters, thresholds, credentials, logs or deployment, nor automatic integration of Momentum Radar. A separate code/data-rights/risk/paper-shadow/walk-forward/monitoring/rollback/approval release review is required before any use-ready claim. If required code or test evidence is unavailable, mark NOT AVAILABLE / NOT TESTED.

**Immediate queue priority:** (1) reconcile frozen archive denominator and canonical unique source list; (2) triage every source; (3) review all eligible unreviewed sources using the mandatory source-review workflow; (4) close claim traceability and observability/rights registers; (5) adjudicate hypotheses and run only rights-cleared empirical tests; (6) draft and red-team doctrine; (7) validate agent contracts/runtime and activate only after gate; (8) keep scalp readiness as a separate gated workstream. No empirical completion, doctrine validation, agent deployment or scalp readiness is implied by this planning entry.


## 23. Charles Duguid — *The Stock Exchange* (1904; 3rd ed. 1913), market structure and price-record limits

**Source review:** `research/book_archives/FULLTEXT_REVIEW_022_DUGUID_THE_STOCK_EXCHANGE.md`. Project Gutenberg #59042; archive `research/book_archives/pg59042-images.html`; blob SHA `ca2cf49b307f998453c78942293f16b6bb5e0b35`; 268,165 HTML characters, 205 non-empty paragraph blocks, 23 headings. Full archived HTML first-pass inspection, with focused review of broker/jobber structure, quote/execution, settlement/clearing, carry, bull/bear/options, market-making, failures and price records.

**Claim register:** DUG-01–DUG-22. Main incremental content: broker-agent/jobber-dealer split; competing two-way quotes; spread widening in inactive/stressed securities; transaction charges; settlement and netting; contango/backwardation; bull/bear position overhang and covering; stags/new-issue distribution; staged market-making and press promotion; default/hammer-price; official list prestige and incomplete “business done”/volume records.

**Cross-source:** Cotton (spread/quotes), Butler/Rice/Francis (promotion, positioning, rumours and conflicts), Selden/Kahn/Le Bon (attention vs position/execution), Straker/Withers (funding/settlement), FPP3/ARCH-GARCH (price-only inference limits). Conceptual overlap is not independent corroboration. 1913 London market practices are not modern crypto microstructure.

**Hypotheses:** DUG-H1–H10 OPEN / NOT TESTED: spread-conditioned price progress; position-overhang reversal; attention/turnover authenticity; new-listing distribution; funding/settlement calendar; liquidity-layer co-stress; price-record completeness; listing prestige; forced-close cascade; time-of-day/cross-market information transmission.

**Rights/observability:** OHLCV cannot establish spread, depth, aggressor flow, dealer inventory, borrow/funding, settlement/default exposure or manipulation intent. Separate rights and data quality gates remain. No data acquisition or rights change.

**Agent packet:** `research/agents/AGENT_KNOWLEDGE_PACKET_012_DUGUID_MARKET_STRUCTURE_SETTLEMENT_VOLUME_v0.1.md`; staged BK-001–BK-010 role context only. No autonomous execution claim.

**Inventory:** `pg59042-images.html` now metadata_checked / full_text_reviewed / first_pass_coded; inventory readback blob SHA `0a49863e4d75129573dc98c7cd9547b59a37da86`.

**Not performed:** independent historical fact-check, crypto data analysis, quotes/trades/L2/derivatives/news/social acquisition, event study, backtest, thresholds, strategy or OKX change. BK-002 remains PARTIAL / OPEN; BK-009 NOT TESTED.


## 24. Packet 013 — Xenophon, *On Revenues* (2026-12-10)

New full-text review: `research/book_archives/FULLTEXT_REVIEW_023_XENOPHON_ON_REVENUES.md`.
Source: Xenophon, *Poroi* / *On Revenues* / *Ways and Means*, translated by H. G. Dakyns; Project Gutenberg #1179; archived object `research/book_archives/pg1179-images.html`; source blob SHA `6a4380beec56e3805e100e86c0d7dca97ed537ff`. All six numbered sections of the archived English translation were inspected.

Source claim register XEN-01–XEN-13 covers natural endowments, resident-foreigner participation, commercial/harbour infrastructure, silver and trade, public capital, mining capacity, slave labour, risk pooling, staged investment, public/private complementarity, peace and linked revenue channels. The source is a historical policy pamphlet and advocacy argument; its projected returns are not audited outcomes. Its proposed slave-labour model is explicitly documented as a historical/ethical boundary and is not transferable.

Candidate hypotheses XEN-H1–H5 (participation conditions, activity/capacity, staged activity, diversification/common shocks, regime conditioning) are OPEN / NOT TESTED. Cross-source comparisons are conceptual only; no crypto market data, empirical test, rights change, threshold, score, strategy or doctrine acceptance occurred.

New staged role context: `research/agents/AGENT_KNOWLEDGE_PACKET_013_XENOPHON_PUBLIC_INFRASTRUCTURE_PARTICIPATION.md`. BK-001–BK-010 assignments are staged; no autonomous execution is claimed. BK-002 remains PARTIAL / OPEN; BK-009 remains NOT TESTED.

Adjacent archive triage: `pg11262-images.html`, SHA `77f28fbae1a4d905ce62b0535fb2d9711c95787b`, identifies *Cyclopedia of Economics* by Samuel Vaknin, edited by Lidija Rangelovska, and explicitly labels itself copyrighted (C) 2007. Metadata was recorded; substantive review was deferred pending rights review. It is not classified as public domain merely because it is hosted by Project Gutenberg.

Inventory updates:
- `SOURCE_READING_INVENTORY_2026-12-09.csv`: pg1179 now metadata_checked / full_text_reviewed / first_pass_coded; pg11262 metadata_checked but not read / not coded with rights restriction. Readback blob SHA: `7ec0239212e54217896f871c7db11c767803fb70`.
- `SOURCE_UNIQUE_OBJECT_MANIFEST_2026-12-10.csv`: corresponding unique-object dispositions updated. Readback blob SHA: `e4e067cd9be600dcbc9e1d728ef7f4ad415a39a8`.

No agent runtime activation, market-data access, OKX CryptoScalp Pro changes or scalp integration.


## 25. Packet 014 — Richard Cantillon, *Essai sur la nature du commerce en général* (2026-12-10)

New full-text review: `research/book_archives/FULLTEXT_REVIEW_024_CANTILLON_ESSAI_SUR_LE_COMMERCE.md`.
Source: Richard Cantillon, written c. 1730–1734, first published 1755; French text, Henry Higgs ed., Harvard University reprint (1892); Project Gutenberg #62318; archived object `research/book_archives/pg62318-images.html`; source blob SHA `debf648b079c5cd586ef2aa7b040bc9f3273c58a`. All 35 chapters across three parts inspected.

Claim register CAN-01–CAN-16 covers production/intrinsic value vs market price, market clearing, entrepreneur uncertainty, spatial trade frictions, circulation velocity, heterogeneous money-entry effects, interest, bills/FX, bank liabilities/reserves/runs, specie valuation and competitive/regime drift. Hypotheses CAN-H1–CAN-H10 are OPEN / NOT TESTED. Cross-source comparisons made with Cotton, Duguid, Straker, Withers, Henderson and FPP3. This is historical theory, not crypto-market empirical evidence.

Agent packet 014: `research/agents/AGENT_KNOWLEDGE_PACKET_014_CANTILLON_MARKET_MONEY_BANKING.md`; staged BK-001–BK-010 context only. No autonomous execution is claimed. No new data permissions, thresholds, scores, strategy or doctrine acceptance.


## 26. Packet 015 — Henry Howard Harper, *After the Stock Market Crash of November, 1929* (2026-12-10)

New full-text review: `research/book_archives/FULLTEXT_REVIEW_025_HARPER_AFTER_1929_CRASH.md`.
Source: Henry Howard Harper, *After the Stock Market Crash of November, 1929: A Supplementary Chapter to The Psychology of Speculation* (privately printed 1930); Project Gutenberg #73648; archived object `research/book_archives/pg73648-images.html`; source blob SHA `e45db4f30646af3f6ee973005d646c2c2a6f4651`. Entire pamphlet, printed pages 3–25, inspected.

Claim register HAR-01–HAR-15 covers crowd participation/new-era confidence, investment trusts, low yield vs financing costs, commissions, short-side hostility, execution/reporting delay, margin pyramiding, broker loans, forced liquidation, policy liquidity and post-crash anchoring. Harper is a contemporary participant and polemical commentator; anecdotes and causal attribution are not independently verified. Hypotheses HAR-H1–HAR-H8 OPEN / NOT TESTED.

Agent packet 015: `research/agents/AGENT_KNOWLEDGE_PACKET_015_HARPER_1929_LEVERAGE_EXECUTION.md`; staged BK-001–BK-010 context only. No autonomous execution, market-data test, rights expansion, threshold, score, strategy or doctrine acceptance.


## 5. Review 026 — Fetter targeted chapter packet (2026-12-10)

**Source:** Frank A. Fetter (1904), *The Principles of Economics, with Applications to Practical Problems*; archive object `research/book_archives/pg40077-images.html`; SHA `3cfc29ed8e974c3ee0e94e531d72123504302a37`.  
**Scope:** Chapters 4–5, 13–19, 28–31 and 33–37 only. Not a full-book review.  
**Review:** `research/book_archives/FULLTEXT_REVIEW_026_FETTER_PRINCIPLES_OF_ECONOMICS_TARGETED.md`  
**Packet:** `research/agents/AGENT_KNOWLEDGE_PACKET_016_FETTER_DEMAND_CAPITAL_SPECULATION_CYCLES.md`

New hypothesis family FET-H1–FET-H10:
- demand/attention vs executed flow; substitution and peer-relative demand;
- depth/spread and price impact;
- full cost and net return;
- float/supply shocks conditional on demand and depth;
- coordination and market-structure observability;
- leverage/information asymmetry and fragility;
- breadth/liquidity/leverage regime-break interactions.

All ten remain OPEN / NOT TESTED. No market data were downloaded or analyzed. No source permission is extended by this review.

### BK task implications
- BK-001: add FET-H1–H10 to deduplication and dependency graph.
- BK-002: page-locator audit and retain targeted scope/rights caveat.
- BK-003: observability matrix for attention, flow, depth, spread, float, costs, funding, OI and liquidation.
- BK-004/005: operationalize demand-vs-attention, net return, supply/depth interaction and fragility; require alternative explanations.
- BK-006/007: timestamp and rights gates remain binding.
- BK-008: include failed and matched-control supply/liquidity/leverage cases.
- BK-009: independently red-team historical-to-crypto analogy, proxy validity, leakage and multiple testing.
- BK-010: WAITING_FOR_EVIDENCE.

## Task 018 — Gilbreth measurement and market morphology handoff (Review 033)

**Source review:** `research/book_archives/FULLTEXT_REVIEW_033_GILBRETH_PSYCHOLOGY_OF_MANAGEMENT.md`
**Knowledge packet:** `research/agents/AGENT_KNOWLEDGE_PACKET_017_GILBRETH_MEASUREMENT_RECORDS_STANDARDS.md`

- **Role A — Knowledge & Provenance:** record 1921 edition / 1914 copyright, hash, USA rights caveat, inspected ten-chapter scope, author standpoint, and unresolved manifest-vs-fetch byte discrepancy. Do not certify every historical claim.
- **Role B — Technical Science:** translate event decomposition, measurement resolution, standards revision, useful records, actor-environment interaction and incentives into falsifiable candidate market constructs. Propose data schemas and tests; do not claim they have been run.
- **Role C — Red-Team:** challenge measurement error, candle aggregation loss, order-book visibility vs intent, feed semantics, venue bias, regime overfit, look-ahead leakage, false positives and literal factory/market equivalence.
- **Orchestrator:** reconcile A/B first, then C; preserve hypotheses as NOT TESTED until raw market data validates them.

**Execution boundary:** Manual role passes in ChatGPT, not persistent/background independent agents. No paid API, no trading, no OKX modification.


## 24. Review 034 — Roger W. Babson, Fundamentals of Prosperity (1920)
**Status:** targeted first-pass completed; Packet 018 staged. BAB-H1–H8 OPEN / NOT TESTED.
- BK-001: deduplicate BAB-H1–H8 against Q-001–Q-027 and existing cycle/composite candidates.
- BK-002: locate original Babson chart, component series, weights and statistical bulletins; preserve 518-byte manifest/fetch discrepancy.
- BK-003: observability/rights map for point-in-time macro, OHLCV, breadth, funding, liquidity and institutional reliability.
- BK-004/005: operationalize composite state, component divergence, lead/lag, cumulative signed area and cycle hypotheses; specify nulls and falsifiers.
- BK-006/007: specify release/vintage/ingestion/revision timestamps and permission gates; no data acquisition.
- BK-008: later identify positive, failed and matched-control episodes only after corpus and rights gates.
- BK-009: adversarial review of weights, retrospective dating, correlated inputs, multiple testing, leakage and causal overreach.
- BK-010: doctrine readiness remains WAITING_FOR_EVIDENCE / archive completion.
Manual A/B/C passes only; no persistent agent execution or paid API.


## 25. Next source triage — Frederic Bastiat, Sophisms of the Protectionists
- Source object: research/book_archives/pg20161-images.html; Gutenberg #20161; blob SHA 9909d71a25f691d740f2b824e9c92bad583ce80d; manifest size 602503 bytes.
- Triage only: title page, 1870 English edition / translated from 1863 Paris edition, rights header, preface and contents inspected. Parts I–IV cover protection, balance of trade, absolute prices, labor, post hoc reasoning, spoliation/law, capital and interest.
- **Next task / Review 035:** perform Knowledge & Provenance and Technical Science as separate parallel manual passes; then Red-Team; then Orchestrator. Evaluate argument quality, historical context, economic fallacies, counterexamples and source/editorial bias. Do not assume the author's free-trade conclusions are correct merely because the text is in the archive.
- Status: metadata_checked / not_read / not_coded; no substantive review yet. BAB-H1–H8 remain open. No market data or rights changes.


## 25. Next source triage — Frederic Bastiat, Sophisms of the Protectionists
- Source object: research/book_archives/pg20161-images.html; Gutenberg #20161; blob SHA 9909d71a25f691d740f2b824e9c92bad583ce80d; manifest size 602503 bytes.
- Triage only: title page, 1870 English edition / translated from 1863 Paris edition, rights header, preface and contents inspected. Parts I–IV cover protection, balance of trade, absolute prices, labor, post hoc reasoning, spoliation/law, capital and interest.
- Next task / Review 035: perform Knowledge & Provenance and Technical Science as separate parallel manual passes; then Red-Team; then Orchestrator. Evaluate argument quality, historical context, economic fallacies, counterexamples and source/editorial bias. Do not assume the free-trade conclusions are correct merely because the text is in the archive.
- Status: metadata_checked / not_read / not_coded; no substantive review yet. BAB-H1–H8 remain open. No market data or rights changes.


## 26. Review 035 — Frédéric Bastiat, Sophisms of the Protectionists (1870 edition)
**Status:** targeted substantive first-pass completed; Packet 019 staged. BAS-H1–H8 OPEN / NOT TESTED.
- Manual Role A: provenance, translation, publisher advocacy and rights caveat.
- Manual Role B: effort/result, nominal-vs-real, gross-vs-net flows, post hoc causality, friction incidence and interdependence vs concentration.
- Manual Role C: challenge advocacy bias, missing counterarguments, externalities, market power, strategic security, distribution and crypto analogy limits.
- BK-001 deduplicate BAS-H1–H8 against Q-001–Q-027 and BAB-H1–H8.
- BK-002 independently source historical tariff/wage/price/trade claims; text is not verification.
- BK-003 map crypto observables/permissions for execution costs, depth, flows, event timestamps and counterparty concentration.
- BK-004/005 define execution-efficiency and causal event-study measures, controls and falsifiers.
- BK-006/007 point-in-time provenance and rights gates; no acquisition.
- BK-008 positive/failed/control episodes only after gates; BK-009 adversarial bias review; BK-010 doctrine remains WAITING_FOR_EVIDENCE.
Manual role passes only; no persistent agent execution.


## 27. Next source triage — William Henry Pyle, The Science of Human Nature (1917)
- Object: research/book_archives/pg18477-images.html; Gutenberg #18477; blob SHA a4d919f624320b401e04f436ae10a9c3e6fa3f7a; manifest size 473438 bytes.
- Triage inspected title, author, copyright notice, author preface, teacher/student guidance and contents. Ten chapters cover introduction; development; mind/body; inherited tendencies; feeling/attention; habit; memory; thinking; individual differences; applied psychology.
- Author explicitly frames this as an introductory practical manual for high-school/normal-school students and encourages observation and experiments to verify claims. Treat historical claims as dated; do not import as modern clinical/scientific consensus.
- **Review 036 next:** separate manual A/B/C passes. Focus on habit, attention, memory, learning, decision/action, individual differences and the book's own observation/experiment guidance. Red-team dated concepts, weak operational definitions, educational context, self-report/observer bias and lack of modern replication. No direct market signal presumed.
- Status: metadata_checked / not_read / not_coded; no substantive review yet. Rights header and 1917 notice require provenance note; no legal conclusion.


## 28. Project-wide operating protocol — mandatory for all subsequent work
- Follow the six-step manual A/B/C → orchestrator → packet/task queue → GitHub read-back sequence in `research/agents/RESEARCH_OPERATING_PROTOCOL_MANUAL_AGENTS_AND_MARKET_READINESS.md`.
- Every investigation must also advance empirical-readiness preparation: source/venue/asset observability and rights, UTC/time provenance, raw OHLCV quality, measurable feature definitions, pre/post windows, BTC/regime and matched controls, failed/near-miss controls, nulls/falsifiers, fees/slippage and leakage safeguards.
- Record preparation progress and blockers without pretending it is market validation. Preserve distinction between >=20% UTC daily close event-study inclusion and lower-threshold exploratory movement detection.
- Keep OKX CryptoScalp Pro strictly separate; no code/parameter/log changes or integration.
- Manual sequential role execution only; no claim of autonomous background agents.


## 29. Review 036 — William Henry Pyle, The Science of Human Nature (1917)
- Review: \`research/book_archives/FULLTEXT_REVIEW_036_PYLE_SCIENCE_OF_HUMAN_NATURE_1917.md\`; Packet 020: \`research/agents/AGENT_KNOWLEDGE_PACKET_020_PYLE_HABIT_ATTENTION_MEMORY.md\`.
- PYL-H1–H6 OPEN / NOT TESTED. Habit/cue-response, attention proxies, memory/path dependence, association, heterogeneity; explicit warning that aggregate proxies do not establish cognition.
- BK-001 deduplicate PYL-H1–H6 against existing research hypotheses.
- BK-002 independently validate/revise historical psychology claims using modern sources.
- BK-003 map OHLCV/trades/quotes/L2/news observables and rights; cognition-measurement limits explicit.
- BK-004/005 operational definitions, nulls, controls, out-of-sample design and falsifiers.
- BK-006/007 UTC/provenance and rights gates; BK-008 positive/failed/near-miss/control cases after gates; BK-009 ecological inference, mechanical execution, nonstationarity, leakage, multiple testing and costs; BK-010 doctrine remains WAITING_FOR_EVIDENCE.
Empirical readiness advanced only at design level; no market dataset analyzed.


## 30. Uploaded project-document intake — 2026-12-16
The following user-supplied documents were inspected as project context. They are dated snapshots, not automatically newer authority than later GitHub records:
- Master Research Roadmap v2.1 (28 Nov 2026): directional lifecycle scope, UTC event distinctions, MR-01–MR-18 architecture, evidence discipline and OKX separation.
- Information Center v1.2 (06 Dec 2026): source inventory, governance, Binance universe snapshots and unresolved coverage/quality limitations. Its scope table is a dated partial snapshot, not a current market scan.
- Special Agent Operating Pack v0.2: ten logical roles and task/handoff contracts; explicitly not evidence of deployed autonomous agents.
- Phase 0.3 scope matrix v0.3: dated source-universe snapshot; Binance Spot, Margin, USDⓈ-M, COIN-M, Options and Massive scopes are distinct and marked partial/limited. Do not combine counts across market types.
- 2016–2026 historical events archive: separate historical event chronology and BTC reaction reference; source and price-return claims remain unverified until event timestamps and OHLC series are independently checked.

### Staged assignments
- **BK-001 / Orchestrator:** reconcile these uploaded snapshots against the latest main-branch roadmap, continuity record, open-question register and existing book queue; preserve newer repo decisions and record conflicts rather than overwriting history.
- **BK-002 / Provenance:** audit source editions, event URLs, publication/event/retrieval timestamps, rights status and exact support for each claim in the historical-events file.
- **BK-004 / Technical science:** translate the event archive's suggested variables into definitions and testable, non-causal research questions; no thresholds or trade rules.
- **BK-005 / Behavioral science:** compare the archive's narrative mechanisms with book-derived mechanisms; mark analogy vs observable proxy.
- **BK-006 / News intelligence:** normalize event taxonomy and timestamp hierarchy; distinguish announcement, legal decision, implementation and realized flow.
- **BK-008 / Case curator:** design positive, negative, near-miss and matched-control event records; preserve missing timestamps and unverified returns.
- **BK-009 / Independent validation:** red-team chronology, source reliability, hindsight, selected-event bias, overlapping events and return-window conventions. Same-session review is not independent external approval.
- **BK-010 / Advisor:** synthesize only after role outputs; no trading instruction or bot modification.

### Guardrails
No Kraken download, historical tracking job, new market-data acquisition or source-rights expansion is authorized by this intake. The historical events archive is a separate bot-context archive and must not be merged into Momentum Radar's scientific case database without explicit mapping and provenance review. OKX CryptoScalp Pro code, parameters, logs, tests and live runtime remain untouched.
