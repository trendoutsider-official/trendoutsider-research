# AI agent startups: 14-company comparison (v1.3)

Dataset behind TrendOutsider's guide: https://trendoutsider.com/ai-agent-startups-guide/

## Files
- `trendoutsider-ai-agent-startups-v1-3-2027-01-01.csv`: 14 companies, 16 columns. The `sources` column lists the URLs that support each row.
- `trendoutsider-ai-agent-startups-source-ledger-v1-3-2027-01-01.csv`: one row per claim (company, claim, source URL, source type, access date). 52 rows.

## Columns (dataset)
company, founded, headquarters, status_1_jan_2027, what_it_sells, trendoutsider_category, product_type, primary_customers, latest_confirmed_financing, financing_date, lead_investors, reported_valuation_at_that_financing, cumulative_funding_reported, public_pricing_found, sources, verified_on

## Methodology
- Verified on 1 January 2027 against company announcements, regulatory filings (ServiceNow 10-K) and news reports. Each source is linked in the ledger.
- We record the latest confirmed financing, not every round.
- A round amount is not total funding, and a valuation is not an investment amount. Valuations are those reported for the named round, and most are self-reported.
- Acquisitions are recorded as completed only when a completion announcement or filing exists (Cursor/SpaceX, 14 Aug 2026; Moveworks/ServiceNow, 15 Dec 2025).
- Missing data is written as "Not disclosed", "Not verified", "Not independently confirmed", "Not applicable" or "Not source-linked in v1.1". It is never written as zero.
- Public pricing was checked only for Yuma AI, Devin (Cognition) and Make.

## Limitations
- Some figures come from a single report or from third-party trackers. The ledger's `source_type` column says which.
- Moveworks founding year and headquarters are not verified. Some profile facts rely on research profiles rather than company pages; the ledger labels them.
- Cursor: ownership (SpaceX acquisition) and the Grok Build app rename are separate facts with separate evidence.
- Cumulative funding counts company raises only. Tender offers and other secondary sales (for example SAP's n8n stake, Harvey's Dec 2025 tender) are not counted as company funding.
- Company-stated figures (for example Yuma AI's valuation of over $30M) are not independently audited.
- This is not a ranking. Funding is not a measure of product quality.

## Versions
- v1.3 (1 Jan 2027): linked sources for the founding year and HQ of Cursor, Replit and Glean (Replit HQ: the company's Nov 2026 release says San Francisco, after a 2024 move to Foster City); Harvey funding note (tallies differ; secondaries excluded); Cursor ownership and rename evidence separated.
- v1.2 (1 Jan 2027): Cursor row notes the 30 Nov 2026 rename of the Cursor desktop app to Grok Build (source: grok.com announcement).
- v1.1 (1 Jan 2027): added source URLs and the ledger. Corrected Yuma AI's valuation (company-stated over $30M), the nature of SAP's n8n stake (secondary share sale; no new primary capital reported), Harvey's reported total (more than $1.5B) and Make's pricing note (official page showed no prices; a third-party listing is labelled).
- v1.0 (1 Jan 2027): https://trendoutsider.com/wp-content/uploads/2027/01/trendoutsider-ai-agent-startups-2027-01-01.csv

License: CC BY 4.0 (see repository LICENSE) covers TrendOutsider's own compilation, classifications, wording and documentation. It does not cover the linked third-party articles, filings or pages, which remain the property of their publishers; the ledger only points to them. Please credit "TrendOutsider".
