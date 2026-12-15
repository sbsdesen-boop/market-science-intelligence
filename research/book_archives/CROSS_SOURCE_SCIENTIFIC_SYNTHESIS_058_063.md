# Cross-Source Scientific Synthesis — Six Sources (2026-12-15)

**Scope:** Yura et al. (2014), Gao et al. (2014), Vidmer et al. (2015), William James (1890; Vol. I), John Venn (1888; 3rd ed.), and John Stuart Mill (1843; Vol. II). Based on repository full-text reviews 058–063 and agent packets 045–050. Conceptual crosswalk only; not a new empirical study.

**Status:** SOURCE-GROUNDED SYNTHESIS / RESEARCH HYPOTHESES ONLY. No crypto market data, live feeds, historical OHLCV, backtest, or bot interaction was used.

## 1. Executive conclusion

The six sources form a disciplined observation-to-inference chain, but do not jointly establish a crypto-market signal:

1. **James — attention and habit:** distinguish information being available from it being selected, attended to, retained, and converted into observable behavior.
2. **Gao — directed information-flow topology:** distinguish who communicates with whom and in which direction from the content, meaning, or effect of communication.
3. **Vidmer — evolving network links:** distinguish prediction of a future edge from prediction of a price move or return.
4. **Yura — order-book microstructure:** distinguish observable depth/order histories and statistical association with price velocity from causal impact or a prospective forecast.
5. **Venn — probability and reference classes:** define the population and sampling series before assigning event probabilities; distinguish frequency evidence from arithmetic applied to it.
6. **Mill — induction, analogy, causation and fallacies:** prevent resemblance, co-occurrence, confidence, or a plausible narrative from becoming a causal or predictive conclusion.

The strongest combined contribution is a **research-control architecture**: observe distinct stages, preserve event direction and time, define the target population, state the inference level, and actively search for counterexamples.

## 2. Source-by-source evidence boundaries

### 2.1 James — attention, habit, stream of thought

The reviewed Volume I discusses habit/plasticity, introspective method and its errors, continuity of thought, selective attention, and perceived continuity/identity. It is a historical psychology text, not modern neuroscience or behavioral-finance evidence.

**Use:** keep separate (a) information available, (b) exposure, (c) attention, (d) interpretation/belief, (e) observable action, and (f) capital/order commitment. Raw post or message volume cannot stand in for attention, conviction, or trading action.

### 2.2 Gao — communication during emergencies

The paper studies mobile-call/SMS metadata during emergencies in one European country and one carrier, not financial markets. G0/G1/G2 represent contact generations; C10 is callback (G1→G0), C12 forward communication (G1→G2), and C11 within-G1 communication. Directional communication and reciprocity are measured; message content is not.

**Correction to overbroad readings:** the paper does not directly establish same-dyad repeated-call counts, graph communities, whale behavior, or a leading market indicator. Its event/normal comparisons are observational, not randomized causal identification.

**Use:** if studying public information propagation, define source, recipient cohort, edge direction, event window, and observable interaction separately. Do not infer content or intent from metadata.

### 2.3 Vidmer — prediction of new trade-network links

The paper predicts future country–product export links in a yearly bipartite network (65 countries, 770 products; RCA≥1 defines links). It does not predict asset prices, returns, trader skill, or wallet behavior. The paper's “causality” score is a temporal conditional association in link formation, not an identified causal effect.

**Use:** link-prediction methods may motivate a separate hypothesis about future ecosystem connections (e.g., asset–protocol or asset–venue links), but edge prediction and price prediction must remain distinct targets. Any adaptation requires point-in-time graph snapshots, reporting-delay controls, survivorship controls, chronological holdouts, and simple popularity/persistence baselines.

### 2.4 Yura — layered order-book fluid and FDR

The paper analyzes EBS USD/JPY order-book data. It models mid-price as a Brownian particle and resting limit orders as fluid particles; reports depth-dependent order-flow/price-velocity association, different inner/outer memory behavior, and order-history lifetime patterns. The inner/outer cutoff is sample-specific.

**Correction to overbroad readings:** the paper does not demonstrate a profitable strategy, a general crypto signal, or a prospective price forecast. Its FDR claim is based on a spectral response-kernel/Langevin construction; it should not be paraphrased as a separately measured conventional noise-autocorrelation/friction identity without qualification. Association is not causal proof.

**Use:** order identity, event history, depth, add/modify/cancel/execute semantics, and timestamp availability are essential if this idea is ever tested. A single aggregate bid/ask imbalance would not reproduce the paper's richer event-history object.

### 2.5 Venn — probability, series and reference classes

Venn's historical frequency-oriented account makes the reference class and observed series central. It distinguishes the empirical basis of a probability statement from the formal calculation based on that premise; rarity is not impossibility; averages do not describe every individual case.

**Use:** every event-rate or probability claim must state its target event, unit, eligible universe, inclusion/exclusion rules, sampling process, observation window, and sensitivity to alternative reference classes. Preserve tail behavior and dispersion alongside averages.

### 2.6 Mill — induction, analogy, causality and fallacies

Mill distinguishes analogy from complete induction, emphasizes grounds for disbelief, and discusses approximate generalizations, causation, observation/classification errors, and complexity in social-science inference.

**Use:** maintain a claim ladder: raw observation → measurement/classification → empirical regularity → analogy/model interpretation → causal claim → prediction. Each transition needs additional evidence. Similarity between physical, social, network, and financial systems is a hypothesis generator, not proof of mechanism transfer.

## 3. Integrated research architecture

| Layer | Source contribution | Observable object | What it does not establish |
|---|---|---|---|
| Attention/behavior | James | exposure, attention proxies, repeated behavior | private belief or intent |
| Information propagation | Gao | directed interaction edges and temporal cohorts | message meaning or market causality |
| Network evolution | Vidmer | new links in a defined graph | asset price/return direction |
| Market microstructure | Yura | order-level depth, lifetimes, cancellations/executions, mid-price | universal FDR or profitable forecast |
| Probability calibration | Venn | event frequencies within explicit reference classes | validity of a poorly selected sample |
| Inference audit | Mill | evidence ladder, analogy limits, counterevidence | causal proof from resemblance/co-occurrence |

These layers are not automatically commensurable. Their units differ (mental constructs, communication edges, annual export links, high-frequency orders, event frequencies, and logical inference). They can only be joined through explicit operational definitions and common timestamps where the data genuinely support them.

## 4. Falsifiable research hypotheses — not findings

- **H1 — Attention vs exposure:** among permitted, timestamped public information sources, attention proxies may contain information beyond raw exposure volume. Reject if attention proxies add no out-of-sample value over exposure baselines or fail measurement-validity checks.
- **H2 — Directed propagation:** directed interaction/reshare pathways may describe how public information spreads. This is not a price-direction claim. Reject if directionality adds no stable descriptive value over volume and network-size controls.
- **H3 — Network-link evolution:** point-in-time ecosystem graphs may rank future link formation better than popularity/persistence baselines. This concerns new links only; any price/return relationship is a separate hypothesis.
- **H4 — Order-history dynamics:** order lifetimes and depth transitions may describe microstructure states beyond aggregate imbalance. Any predictive value must be tested independently and prospectively; the Yura paper itself does not establish it for crypto.
- **H5 — Combined explanatory value:** the constructs may provide complementary descriptions, but no composite score should be created until each construct has valid measurement, independent incremental value, and leakage-safe validation.

## 5. Required design controls before any empirical test

1. **Rights/access gate:** verify terms and permitted collection before acquisition; accessible endpoints do not imply reuse rights.
2. **Target definition:** distinguish price return, volatility, event classification, information propagation, and future-edge prediction. Never substitute one target for another.
3. **Point-in-time availability:** store event time, publication time, retrieval time, and feature-availability time separately; prevent look-ahead.
4. **Universe/reference class:** specify venue, market type, asset/contract identity, quote currency, eligibility, delisted/survivorship treatment, and sampling frame.
5. **Controls and baselines:** compare with simple volume, popularity, persistence, market-wide, and regime baselines as appropriate.
6. **Validation:** chronological walk-forward and untouched holdout; predefine hypotheses and metrics; account for multiple testing, overlap, regime drift, latency, costs, and missingness.
7. **Negative evidence:** include failed moves, non-events, counterexamples, and reasons for disbelief.
8. **Independence:** a second lens performed by the same model/session is not independent validation. Record reviewer limitations.

## 6. Evidence classification

**Confirmed from the source texts:** the six works study different constructs and domains as described above. Yura is the only direct market-microstructure paper among these six; Gao is human communication, Vidmer is trade-link prediction, and James/Venn/Mill are methodological/theoretical works.

**Research hypotheses:** attention-vs-exposure separation, directed public-information propagation, ecosystem link prediction, order-history features, and any multi-layer combination in crypto.

**Not established / insufficient evidence:** a common leading indicator; a validated crypto price-direction model; an early-warning signal; causal transfer from emergency communication or trade networks to crypto; a profitable strategy; universal thresholds.

## 7. Agent instructions

- **Behavioral & Cross-Disciplinary Science:** use James and Mill to separate constructs from interpretations; label analogies explicitly.
- **News & Catalyst Intelligence / Social & Attention Intelligence:** use James and Gao to distinguish exposure, attention, interaction, direction, and content; do not infer private mental states.
- **Network Science / Research Orchestrator:** use Vidmer only for edge/link prediction tasks unless a separate price target is preregistered.
- **Market Microstructure:** use Yura to define order-history data requirements; do not import sample-specific constants as universal thresholds.
- **Independent Validation:** use Venn and Mill to audit reference classes, sampling, inference steps, alternative explanations, and counterevidence.
- **All agents:** no live or historical crypto-market data access, collection, replay, or testing under the current project restriction. No OKX CryptoScalp Pro changes or integration. Do not claim autonomous agents ran; these packets are knowledge resources for future authorized work.

## 8. Provenance

Repository source reviews:
- research/book_archives/FULLTEXT_REVIEW_058_YURA_FINANCIAL_BROWNIAN_PARTICLE.md
- research/book_archives/FULLTEXT_REVIEW_059_GAO_INFORMATION_FLOW_EMERGENCIES.md
- research/book_archives/FULLTEXT_REVIEW_060_VIDMER_TRADE_NETWORK_PREDICTION.md
- research/book_archives/FULLTEXT_REVIEW_061_JAMES_PRINCIPLES_OF_PSYCHOLOGY_VOL1.md
- research/book_archives/FULLTEXT_REVIEW_062_VENN_LOGIC_OF_CHANCE.md
- research/book_archives/FULLTEXT_REVIEW_063_MILL_SYSTEM_OF_LOGIC_VOL2.md

Corresponding agent packets: 045–050. This synthesis does not replace the source reviews.
