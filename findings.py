"""Reproduce the published findings of the TrendOutsider AI Model Price Index.

Usage: python findings.py [path/to/ai-model-price-index.csv]
Standard library only. Prices are USD per 1 million tokens.
"""
import csv, os, sys

default = "ai-model-price-index.csv" if os.path.exists("ai-model-price-index.csv") else "data/ai-model-price-index.csv"
path = sys.argv[1] if len(sys.argv) > 1 else default
rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))

def price(model, tier_contains="Standard"):
    for r in rows:
        if r["model"] == model and tier_contains in r["price_type"]:
            f = lambda k: float(r[k]) if r[k] else None
            return {"in": f("input_usd_per_1m"), "cached": f("cached_input_usd_per_1m"), "out": f("output_usd_per_1m")}
    raise KeyError((model, tier_contains))

print("1. List-price parity at standard rates (input / output per 1M tokens)")
pairs = [
    ("Flagship", ("Claude Fable 5.2", "Standard"), ("GPT-6.3 Astra", "up to 272K")),
    ("Mid-tier", ("Claude Sonnet 5.6", "Standard"), ("GPT-6.2 Sol", "up to 272K")),
    ("Budget", ("Claude Haiku 5.5", "up to 100K"), ("GPT-6 Luna", "up to 272K")),
]
for tier, a, b in pairs:
    pa, pb = price(*a), price(*b)
    same = (pa["in"], pa["out"]) == (pb["in"], pb["out"])
    print(f"   {tier}: {a[0]} ${pa['in']}/${pa['out']} vs {b[0]} ${pb['in']}/${pb['out']} -> {'identical' if same else 'different'}; cached {pa['cached']} vs {pb['cached']}")

print("2. Change from predecessor (standard rates)")
for old, new, tier in [("Claude Fable 5", "Claude Fable 5.2", "Standard"),
                       ("Claude Opus 5", "Claude Opus 5.6", "Standard"),
                       ("GPT-6 Astra", "GPT-6.3 Astra", "up to 272K")]:
    po, pn = price(old, tier), price(new, tier)
    pct = lambda k: (pn[k] / po[k] - 1) * 100
    print(f"   {old} -> {new}: input {pct('in'):+.0f}%, output {pct('out'):+.0f}%, cached input {pct('cached'):+.0f}%")

print("3. Workload cost (assumptions: no cache-write charges, equal token counts, no batch/fast/regional pricing)")
fab = price("Claude Fable 5.2")                       # Anthropic lists no long-context tier for Fable 5.2
ast_std, ast_long = price("GPT-6.3 Astra", "up to 272K"), price("GPT-6.3 Astra", "over 272K")
def cost(p, fresh, cached, out):
    return (fresh * p["in"] + cached * p["cached"] + out * p["out"]) / 1e6
for name, fresh, cached, out in [("Short request 10K in / 1K out", 10_000, 0, 1_000),
                                 ("Cached step 200K in (90% cached) / 2K out", 20_000, 180_000, 2_000),
                                 ("Long-context step 400K in (90% cached) / 4K out", 40_000, 360_000, 4_000)]:
    a = cost(fab, fresh, cached, out)
    b = cost(ast_long if fresh + cached > 272_000 else ast_std, fresh, cached, out)
    print(f"   {name}: Fable 5.2 ${a:.3f} | GPT-6.3 Astra ${b:.3f} | ratio {b / a:.2f}x")
