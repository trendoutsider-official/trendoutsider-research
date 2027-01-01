# Changelog

## 2027-01-01

- Checked every current row against the official pricing pages of Anthropic, OpenAI and Google. All current input, cached-input and output prices matched.
- Gemini 4 Hydrogen: status changed back to Current, price type Standard. Google's Gemini API pricing page lists it at $1.50 input, $0.075 cached input and $7.50 output per 1M tokens. Returned to the website calculator and cost example.
- Gemini 4 Carbon (current row): price type changed from "Standard (reported)" to "Standard" and source changed to Google's pricing page, which now lists $4 / $0.20 / $20. The introductory history row is unchanged.
- OpenAI current rows: `cache_write_usd_per_1m` filled with the 30-minute cache-write price now listed on OpenAI's pricing page (GPT-6.3 Astra $10 / $20 long, GPT-6.2 Sol $2.50 / $5, GPT-6.1 Terra $1.25 / $2.50, GPT-6 Luna $0.125 / $0.25). The 12-hour write price is in `notes`. For Anthropic rows the column is the 5-minute write.
- Google's Gemini 4 cache-write change (1.25x base input from 12 January 2027) is not applied: it is not yet in effect.
- Status counts: 17 current, 11 legacy, 7 historical, 1 deprecated (36 rows).
- Matches the 2027-01-01 v2 CSV on trendoutsider.com. Earlier versions stay in this repository's commit history.

## 2026-12-31

- Gemini 4 Argon: status changed to Deprecated (effective_to 2026-12-14). Google deprecated gemini-4-argon on 2026-12-15; API requests from existing projects route to gemini-4-carbon at Carbon rates.
- Gemini 4 Hydrogen: status changed to "Available (price unverified)". It is still listed in Google's model documentation on 2026-12-31 but no longer on the pricing page; 1.50 / 7.50 is kept as the launch price, not a confirmed current price. Both models removed from the website calculator; historical rows unchanged. Matches the 2026-12-31 CSV on trendoutsider.com.

## 2026-12-25

- First public release of `ai-model-price-index.csv` with 36 rows: 18 current, 11 legacy and 7 historical.
- Covers current Anthropic, OpenAI and Google prices as listed on their official pricing pages on 25 December 2026.
- Matches the live table and CSV download at https://trendoutsider.com/ai-model-price-index/.
