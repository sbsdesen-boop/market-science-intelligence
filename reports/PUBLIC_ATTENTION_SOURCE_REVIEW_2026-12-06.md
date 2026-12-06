# Public Attention Data Feasibility — Official Source Review

**Review date:** 2026-12-06 UTC  
**Workflow:** WF-2026-001  
**Status:** Metadata review completed; collection blocked pending source access and rights gates. No social data collected.

## Executive result

The first feasibility pass is complete. None of the three candidate social/search sources is currently confirmed as an accessible, approved MSI data feed. The strongest near-term low-friction candidate is Google Trends UI CSV as an aggregate search-interest proxy, but it is not post volume, sentiment, absolute search counts, or direct investor attention. X full-archive data is potentially available via pay-per-use or Enterprise access, but MSI entitlement and cost are unknown. Reddit's official research program has restrictive academic eligibility and non-commercial conditions; MSI eligibility has not been established.

## Official source checks

| Source | Verified documentation facts | MSI access status | Decision |
|---|---|---|---|
| X API v2 Search Posts | Recent Search covers the last 7 days and is available to all developers. Full-Archive Search reaches back to March 2006 and is available to pay-per-use and Enterprise customers. Current docs specify up to 100 posts/request for recent search and up to 500 for full archive. | No MSI developer account, app, credentials, pay-per-use entitlement, Enterprise entitlement or pricing checked. | Historical data blocked pending access and cost review. Recent search could support prospective collection only after account/policy review. |
| Reddit for Researchers (RFR) | Official program is limited to sponsored academic researchers affiliated with accredited universities, requires institutional email, proposal, ethics review/exemption and sponsor. Non-commercial research only. Dataset has a five-year historical window with six-month delay, monthly updates; deleted/private/restricted/spam content is excluded. | MSI's eligibility and any institutional sponsor are unknown; no application or access. | Blocked. Do not substitute ordinary Data API access or scraping. |
| Google Trends | API alpha advertises a rolling five-year window, daily/weekly/monthly/yearly aggregation, geography and consistently scaled data. API alpha access is limited to accepted applicants. UI values are normalized per request, not absolute search volume. | No API alpha acceptance or entitlement checked. UI CSV export is a possible manual aggregate proxy, subject to terms and reproducibility checks. | Candidate for a small feasibility pilot using UI CSV only; do not interpret as social post volume or sentiment. |

## Research literature check

Yang, Fernandez-Perez and Indriawan (2024), *Spillover between investor sentiment and volatility: The role of social media*, International Review of Financial Analysis 96, 103643, DOI 10.1016/j.irfa.2024.103643.

- The paper studies stock, bond, foreign-exchange and commodity markets, not crypto.
- Its reported directional finding is stronger spillover from market volatility to sentiment than the reverse in its sample; the VIX is a major net transmitter.
- This is a material reverse-causality warning for HYP-2026-001: attention may respond to volatility rather than lead it.
- It does not validate the proposed crypto hypothesis. The authors' data are not available for MSI reuse based on the publisher's data-availability statement.
- Publisher metadata identifies the article as open access under CC BY-NC-ND. This does not grant MSI permission to create or redistribute derivatives of the article; this workflow stores metadata and a link only.

## Method implications for HYP-2026-001

1. Keep the claim predictive, not causal.
2. Include reverse-direction diagnostics: prior volatility predicting later attention, alongside attention predicting later volatility.
3. Distinguish three constructs: search interest (Google Trends), post counts (X/Reddit), and sentiment. They are not interchangeable.
4. Preserve event-time, publication-time, retrieval-time and ingestion-time separately.
5. Use only observations available at the prediction timestamp; exclude backfilled/revised data unless historical vintages are documented.
6. Freeze query terms, asset aliases, universe, primary horizon, primary metric and holdout window before final evaluation.
7. Control prior realized volatility, returns, volume/liquidity, BTC/systemic volatility and market regime.
8. Address bot/coordinated activity, deleted content, platform sampling, multiple testing and cross-asset dependence.
9. A predictive association is not evidence of causality or trading profitability.

## Current stop/go decision

**STOP for historical social-data collection and model testing.** No approved historical social dataset or source entitlement is confirmed.

**GO for a bounded design-only task:** prepare a Google Trends UI CSV protocol and a prospective timestamped collection protocol that do not require API credentials or restricted data. Do not begin collecting until the terms and reproducibility checks are documented.

## Provenance — official and primary references

- X Search Posts documentation: https://docs.x.com/x-api/posts/search/introduction (checked 2026-12-06; sections state 7-day recent search and full archive back to March 2006, pay-per-use/Enterprise access).
- Reddit Developer Platform & Accessing Reddit Data: https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data (checked 2026-12-06).
- Reddit for Researchers Program: https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program (updated 2026-06-02; checked 2026-12-06).
- Google Trends API alpha: https://developers.google.com/search/apis/trends (checked 2026-12-06).
- Google Trends API announcement: https://developers.google.com/search/blog/2025/07/trends-api (checked 2026-12-06).
- Yang et al. (2024), publisher DOI: https://doi.org/10.1016/j.irfa.2024.103643.
- Yang et al. (2024), Adelaide University repository record: https://digital.library.adelaide.edu.au/items/38ebc99e-e58d-4ce2-8a6f-e5f3379af931.

## Limitations

This was a documentation and literature metadata review, not an API entitlement test, legal opinion, data acquisition, or statistical experiment. No credentials were tested. No data were collected. Google Trends UI export reproducibility and exact query-specific coverage remain untested.
