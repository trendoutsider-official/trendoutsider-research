# TrendOutsider Research Data

Open datasets maintained by the editorial team at [TrendOutsider](https://trendoutsider.com/). Each dataset is checked against the original sources and dated, and each row is labelled with how it was verified.

## Datasets

| Dataset | File | Last checked | Live page |
|---|---|---|---|
| AI Model Price Index: API prices per 1M tokens for Anthropic, OpenAI and Google models, current and historical | [`ai-model-price-index.csv`](ai-model-price-index.csv) | 1 Jan 2027 | [AI Model Price Index](https://trendoutsider.com/ai-model-price-index/) |

The [AI Model Release Tracker](https://trendoutsider.com/ai-model-release-tracker/) will be added as a dataset in a later update.

## AI Model Price Index at a glance

- 36 rows: 17 current, 11 legacy, 7 historical and 1 deprecated price point.
- Prices are in USD per 1 million tokens. Columns cover uncached input, cached input (cache reads), cache writes and output.
- **Tiers are kept apart.** Long-context rates (OpenAI above 272K input tokens), Anthropic Haiku 5.5's large-prompt rate (above 100K tokens) and introductory prices are separate rows. Do not average or compare them as if they were one price.
- **Every row names its source.** `source_type` is `Official` (provider pricing or model page), `Official (calculated)` (worked out from a rule the provider publishes) or `Secondary` (reported by a third party, because the provider page did not show it when we checked).

See [METHODOLOGY.md](METHODOLOGY.md) for the definitions and the limitations, and [CHANGELOG.md](CHANGELOG.md) for the update history.

## Columns

| Column | Meaning |
|---|---|
| `provider` | Anthropic, OpenAI or Google |
| `model` | Model name as listed by the provider |
| `status` | `Current`, `Legacy` (still listed, not the latest) or `History` (a past price) |
| `price_type` | Pricing tier, e.g. `Standard`, `Standard, over 272K input tokens`, `Introductory` |
| `input_usd_per_1m` | Uncached input price |
| `cached_input_usd_per_1m` | Cache read / cached input price (blank if not published) |
| `cache_write_usd_per_1m` | Cache write price (blank if not published or not applicable) |
| `output_usd_per_1m` | Output price |
| `effective_from` / `effective_to` | Date range the price applied, where known |
| `source_url` | The page the price was taken from |
| `source_type` | `Official`, `Official (calculated)` or `Secondary` |
| `notes` | Conditions, e.g. fast-mode multipliers |

## Not included

Batch discounts, regional or data-residency surcharges, taxes, fine-tuning, image, audio and tool-call fees, and negotiated enterprise pricing.

## Licence and attribution

The data is licensed under [Creative Commons Attribution 4.0](LICENSE). When you reuse it, credit **TrendOutsider** and link to https://trendoutsider.com/ai-model-price-index/. Prices change often, so check the provider's pricing page before making cost decisions.

## Corrections

Open an issue with the model, the price you believe is correct and an official source link, or email contact@trendoutsider.com.

*Maintained by the TrendOutsider Editorial Team. TrendOutsider is an independent publication and is not affiliated with Anthropic, OpenAI or Google.*
