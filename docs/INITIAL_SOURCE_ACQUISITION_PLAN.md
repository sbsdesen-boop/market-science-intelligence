# MSI Initial Source Acquisition Plan

**Status:** Candidate plan from the uploaded source-inventory seed; not approval to bulk-download or redistribute content.

## Discovery infrastructure
- OpenAlex: discover works, authors, institutions and topic links.
- Crossref: resolve DOI metadata and bibliographic records.
- Preserve provider identifiers; deduplicate scholarly works by DOI, then normalized title/author/year.
- Treat metadata services as discovery tools, not quality ratings of underlying research.

## Official macro and financial data
- FRED / ALFRED: economic series and historical vintages.
- BIS: banking, credit, derivatives, FX, liquidity and central-bank statistics.
- IMF, World Bank and OECD: international macroeconomic and country-level indicators.
- SEC EDGAR: corporate filings and XBRL fundamentals.

For every series or filing, retain dataset/series/accession IDs, units, frequency, geography, release and revision/vintage timestamps, source agency and source-specific terms.

## Initial research themes
1. Information theory: Claude Shannon (1948), signal/noise and uncertainty.
2. Decision-making under risk: Kahneman and Tversky (1979), prospect theory.
3. Quantitative investment practice: primary materials from Jim Simons and Ed Thorp.
4. Social signals: investor attention, sentiment, social contagion and volatility spillovers.

## Acquisition and rights rules
Begin with metadata and lawful links; full-text acquisition is a separate rights-reviewed step. Record title, author/organization, publication date, DOI/URL, version, access date, license/rights status and discipline. Extracted passages retain source ID, URL/DOI, page/section, extraction timestamp and content hash. Do not infer permission from public availability. Do not store full copyrighted books, paid papers or restricted platform content without permission. Check corrections, retractions, publication status, methods and independent corroboration.

## Initial pilot idea — E0 only
A rise in measurable public attention may be associated with changes in trading activity and volatility, with direction and lead/lag potentially varying by asset class and market regime.

This is a hypothesis-generating idea, not a validated predictive signal. It requires point-in-time social and market data, pre-defined attention measures, manipulation/bot controls, multiple assets and regimes, out-of-sample validation, and transaction-cost/liquidity context if a trading interpretation is attempted.
