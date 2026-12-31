"""Token cost model for options A, B and C (increment 1.7). TOKENS ONLY.

Every input is an assumption documented in docs/03-options/README.md section 2.
Usage (from backend/):  uv run python scripts/token_cost_model.py
"""

from __future__ import annotations

from dataclasses import dataclass, replace

# ----------------------------------------------------------------- prices ($ per 1M tokens)
PRICES = {  # Day 4 deck teaching numbers. Replace from the Pricing Calculator
    "large": (3.00, 15.00),
    "small": (0.50, 2.00),
}
CACHE_WRITE, CACHE_READ = 1.25, 0.10  # multipliers on the input price (A, verify)
EMBED = 0.02  # $ per 1M embedding tokens (A, verify)
FX = 85  # INR per USD (A)

# ----------------------------------------------------------------- measured from data/synthetic
BREAK, TRADE, SSI, MSG, MSG_SHARE = 100, 100, 90, 60, 0.357
CHUNKS = 5 * 300  # KB: 5 results x 300-token chunks (A)

DESK = 1_200 * 22  # breaks per month (Day 4 convention)
SLICE = 576 * 22  # SSI + allocation slice at desk scale (docs/02-value E1)
CACHE_REWRITES = 12 * 9 * 22  # 5-min TTL: ~12 rewrites/hour, 9 h/day, 22 days


@dataclass(frozen=True)
class Step:
    name: str
    share: float  # calls per break
    model: str  # "large" | "small" | "none"
    inp: float = 0  # total input tokens per call (incl. cached part)
    cached: float = 0  # part of inp read from the prompt cache
    out: float = 0  # visible output tokens
    reasoning: float = 0  # reasoning / rationale tokens, billed as output
    emb: float = 0  # embedding tokens (KB query)

    def usd(self) -> float:
        p_in, p_out = PRICES.get(self.model, (0.0, 0.0))
        fresh = self.inp - self.cached
        per_call = (
            fresh * p_in
            + self.cached * p_in * CACHE_READ
            + (self.out + self.reasoning) * p_out
            + self.emb * EMBED
        ) / 1e6
        return self.share * per_call


def option_a(questions=3.0, q_share=0.8, chunks=CHUNKS) -> list[Step]:
    """Bedrock Knowledge Base, RetrieveAndGenerate. Analyst asks; no actions, no drafts."""
    inp = 500 + BREAK + 50 + chunks + 400  # KB prompt template, context, question, chunks, history
    return [Step("RetrieveAndGenerate (answer)", questions * q_share, "large", inp, 0, 300, 0, 50)]


def option_b(cov=0.6, cache=True, chunks=CHUNKS, msg=MSG, think=0.0) -> list[Step]:
    """Bedrock Flows: fixed nodes; Lambda lookups and rules cost no tokens."""
    m = MSG_SHARE * msg
    draft_static = 1_800  # instructions + policy + rubric + 2 example drafts
    return [
        Step("Classify (prompt node)", 1.05, "small", 400 + 700 + BREAK + m, 0, 60),
        Step(
            "Extract fields from email (prompt node)", MSG_SHARE, "small", 450 + msg + BREAK, 0, 100
        ),
        Step("Retrieve SOP (KB node, retrieve only)", cov, "none", emb=60),
        Step("Lookups + rule compare (Lambda nodes)", 1.0, "none"),
        Step(
            "Propose + draft (prompt node)",
            cov,
            "large",
            draft_static + BREAK + TRADE + SSI + 60 + chunks + m,
            draft_static if cache else 0,
            400,
            think,
        ),
    ]


def option_c(cov=0.6, cache=True, chunks=CHUNKS, msg=MSG) -> list[Step]:
    """Bedrock Agent: ReAct orchestration loop; the full prompt is resent on every step."""
    static = 3_000  # orchestration template + instructions + action-group schemas + KB description
    c = static if cache else 0
    s1 = static + BREAK + MSG_SHARE * msg
    s2 = s1 + 200 + TRADE
    s3 = s2 + 200 + SSI
    s4 = s3 + 200 + chunks
    return [
        Step("1 Plan + call get_trade", 1, "large", s1, c, 50, 150),
        Step("2 Call get_ssi", 1, "large", s2, c, 50, 150),
        Step("3 Search knowledge base", 1, "large", s3, c, 50, 150, 60),
        Step("4 Propose + draft", 1, "large", s4, c, 450, 200),
        Step("Extra steps (20% of breaks x 2)", 0.4, "large", s4 + 200, c, 50, 150, 30),
        Step("5 Resume after approval (return of control)", cov, "large", s4 + 700, c, 100),
    ]


def totals(steps: list[Step]) -> dict:
    keys = ("inp", "cached", "out", "reasoning", "emb")
    t = {k: sum(s.share * getattr(s, k) for s in steps) for k in keys}
    t["fresh_in"] = t["inp"] - t["cached"]
    t["usd"] = sum(s.usd() for s in steps)
    return t


def cache_write_usd_month(prefix_tokens: float) -> float:
    return prefix_tokens * CACHE_REWRITES * PRICES["large"][0] * CACHE_WRITE / 1e6


def line(label: str, steps: list[Step], vol: int, cache_prefix: float = 0) -> str:
    t = totals(steps)
    month = t["usd"] * vol + cache_write_usd_month(cache_prefix)
    return (
        f"| {label} | {t['fresh_in']:,.0f} | {t['cached']:,.0f} | {t['out']:,.0f} | "
        f"{t['reasoning']:,.0f} | ${t['usd']:.4f} (₹{t['usd'] * FX:.2f}) | ${month:,.0f} | "
        f"${month * 12:,.0f} |"
    )


def main() -> None:
    head = (
        "| Case | Fresh in | Cached in | Out | Reasoning | Per break | Per month | Per year |\n"
        "|---|---|---|---|---|---|---|---|"
    )
    print("Desk-wide, 26,400 breaks/month (B, C coverage 60%)\n" + head)
    print(line("A · Knowledge Base", option_a(), DESK))
    print(line("B · Flows, no cache", option_b(cache=False), DESK))
    print(line("B · Flows, cached", option_b(), DESK, 1_800))
    print(line("C · Agent, no cache", option_c(cache=False), DESK))
    print(line("C · Agent, cached", option_c(), DESK, 3_000))
    print("\nPilot slice at desk scale, 12,672 breaks/month (coverage 80%)\n" + head)
    print(line("A · Knowledge Base", option_a(), SLICE))
    print(line("B · Flows, cached", option_b(cov=0.8), SLICE, 1_800))
    print(line("C · Agent, cached", option_c(cov=0.8), SLICE, 3_000))
    print("\nSensitivity, desk-wide, one change at a time\n" + head)
    print(line("A · retrieved text doubles", option_a(chunks=3_000), DESK))
    print(line("A · 5 questions per break", option_a(questions=5), DESK))
    print(line("B · retrieved text doubles", option_b(chunks=3_000), DESK, 1_800))
    print(line("B · emails 400 tokens", option_b(msg=400), DESK, 1_800))
    print(line("B · reasoning 1,024 on draft", option_b(think=1_024), DESK, 1_800))
    classify_large = [
        replace(s, model="large", cached=1_100) if s.name.startswith("Classify") else s
        for s in option_b()
    ]
    print(line("B · classify on large model", classify_large, DESK, 2_900))
    print(line("C · retrieved text doubles", option_c(chunks=3_000), DESK, 3_000))
    print(line("C · emails 400 tokens", option_c(msg=400), DESK, 3_000))
    for name, steps in (("A", option_a()), ("B", option_b()), ("C", option_c())):
        print(f"\nOption {name} steps (desk)")
        for s in steps:
            print(
                f"  {s.name:44} x{s.share:.3f} {s.model:5} in {s.inp:6,.0f} "
                f"cached {s.cached:5,.0f} "
                f"out {s.out:4.0f} reas {s.reasoning:4.0f} emb {s.emb:3.0f} -> ${s.usd():.5f}"
            )


if __name__ == "__main__":
    main()
