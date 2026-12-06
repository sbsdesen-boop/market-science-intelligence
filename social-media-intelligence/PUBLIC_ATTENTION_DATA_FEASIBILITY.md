# Public Attention Data Feasibility

**Status:** source and access review; no social feed is connected or collected.

## Candidate sources reviewed

| Source | Potential use | Current feasibility | Key restriction |
|---|---|---|---|
| X API v2 | Timestamped public posts and search counts | Recent search covers 7 days; full archive is access-tier restricted | Approved developer app, tier/pricing and developer policy |
| Reddit for Researchers | Community discussion and attention | Application/eligibility required | Reddit states this is the authorized route for research; retention/deletion and use rules apply |
| Google Trends | Search-interest proxy | CSV export available; API is alpha with application | Normalized index, not absolute search volume |

## Evidence from official documentation

- X documents recent search for the last 7 days and full-archive search for historical posts; full archive requires eligible access.
- Reddit's official developer-access guidance says research use should go through Reddit for Researchers, not ordinary Data API access or unauthorized third-party tools.
- Google documents CSV export from Trends. Its Trends API is currently described as an alpha with limited tester access and up to five years of rolling data.

## MSI decision

1. Do not collect Reddit research data through standard developer API as a workaround.
2. Do not assume MSI has X full-archive or Google Trends API access.
3. Start with public Google Trends CSV exports only where terms permit, preserving query, geography, retrieval time, interval and normalization caveats.
4. Treat X and Reddit as blocked pending explicit access approval and terms review.
5. Never store personal profiles or infer sensitive personal attributes. Prefer aggregate counts and remove identifiers unless strictly necessary and permitted.
6. Do not train models on user-generated content unless the relevant rights and platform terms explicitly permit it.

## Next feasibility gate

Before any statistical experiment, confirm:
- market data and attention data have overlapping periods;
- both have trustworthy event timestamps;
- attention series can be reconstructed as they were known at each historical time;
- query design and asset aliases are frozen before the holdout test;
- retention, deletion, attribution and redistribution requirements are implementable.

## Official sources

- X API Search Posts: https://docs.x.com/x-api/posts/search/introduction
- Reddit developer access and research: https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data
- Reddit Data API Terms: https://redditinc.com/policies/data-api-terms
- Google Trends export: https://support.google.com/trends/answer/4365538
- Google Trends API alpha: https://developers.google.com/search/apis/trends
