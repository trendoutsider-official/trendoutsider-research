# Methodology: AI Model Price Index

## Sources and checking

1. **Official pages first.** Prices are taken from the providers' own pages: [Anthropic pricing](https://claude.com/pricing), [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) and the OpenAI model pages, and [Google AI Studio pricing](https://aistudio.google.com/docs/pricing). The current dataset was checked on **25 December 2026**.
2. **Secondary sources only to fill gaps.** If a model or historical price was not shown on the provider's page when we checked, we used a dated third-party report and labelled the row `Secondary`. These rows should be treated as reported, not confirmed.
3. **Calculated values are labelled.** One row (`Official (calculated)`) applies a pricing rule the provider publishes, here OpenAI's long-context multiplier, to a price shown on the provider's page.
4. **No invented history.** A historical row is included only if a dated source shows the earlier price. Gaps are left empty.

## Keeping tiers apart

Prices for different tiers are not comparable as single numbers:

- **Long-context tiers:** OpenAI charges higher rates when a request has more than 272K input tokens.
- **Large-prompt tiers:** Anthropic Haiku 5.5 has a higher rate for prompts over 100K tokens.
- **Introductory prices:** launch prices for a limited period, marked `Introductory`, with dates where known.
- **Cache pricing:** cache reads and cache writes are separate columns. Some providers do not publish a cache-write rate, or charge one only in certain conditions; those cells are blank.

When estimating costs, use the row that matches your request size and conditions.

## Known limitations

- Prices are point-in-time and can change without notice.
- Batch, priority or fast modes, regional pricing, taxes and enterprise agreements are not covered.
- Model names follow the providers' own naming, which can change.
- Rows marked `Secondary` have not been confirmed on an official page.

## Update policy

The dataset is re-checked when a provider announces a price change or launches a model, and at least once a month. Every change is recorded in [CHANGELOG.md](CHANGELOG.md) with its date.
