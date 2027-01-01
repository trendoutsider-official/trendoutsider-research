# Findings: version 2026.12.25

All figures are reproduced by `python findings.py` from `ai-model-price-index.csv` (run it from the repository root). Prices are USD per 1 million tokens, checked against the providers' official pricing pages on 25 December 2026.

## 1. List-price parity at standard rates

| Tier | Anthropic | OpenAI | Input / output | Cached input |
|---|---|---|---|---|
| Flagship | Claude Fable 5.2 | GPT-6.3 Astra (requests up to 272K input tokens) | $8 / $40 on both | $0.20 vs $0.40 |
| Mid-tier | Claude Sonnet 5.6 | GPT-6.2 Sol (up to 272K) | $2 / $10 on both | $0.10 on both |
| Budget | Claude Haiku 5.5 (prompts up to 100K tokens) | GPT-6 Luna (up to 272K) | $0.10 / $0.50 on both | $0.01 on both |

## 2. Change from predecessor

| Change | Input | Output | Cached input |
|---|---|---|---|
| Claude Fable 5 → Fable 5.2 | -20% | -20% | -80% |
| Claude Opus 5 → Opus 5.6 | -20% | -20% | -60% |
| GPT-6 Astra → GPT-6.3 Astra | -20% | -20% | -60% |

## 3. Workload cost: Claude Fable 5.2 vs GPT-6.3 Astra

| Workload | Fable 5.2 | GPT-6.3 Astra | Ratio |
|---|---|---|---|
| Short request: 10K fresh input, 1K output | $0.120 | $0.120 | 1.00x |
| Cached agent step: 200K input (90% cache hits), 2K output | $0.276 | $0.312 | 1.13x |
| Long-context step: 400K input (90% cache hits), 4K output | $0.552 | $1.168 | 2.12x |

**Assumptions**

- OpenAI's long-context rates ($16 input, $0.80 cached input, $60 output) apply to all tokens in a request with more than 272,000 input tokens, including cached input, as stated on OpenAI's pricing page.
- Anthropic's pricing page lists a prompt-size tier only for Haiku 5.5; no long-context or prompt-size tier is listed for Fable 5.2, so its standard rate is used for all workloads.
- Cache-write charges are excluded. Cache lifetimes and write prices differ between the providers.
- Batch, priority, fast-mode and regional pricing are excluded.
- Token counts are treated as equal on both models. The providers use different tokenizers, so the same text can produce different token counts.

## Google (caveat)

Gemini 4 Argon and Gemini 4 Carbon were listed at an introductory $2 / $10 until 30 November 2026. Gemini 4 Carbon's $4 / $20 list price from 1 December 2026 was reported by secondary sources on 25 December 2026 and was confirmed on Google's official pricing page on 1 January 2027. Gemini 4 Argon was deprecated on 15 December 2026.
