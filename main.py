#!/usr/bin/env python3
"""Write the First $1,000 Playbook plan (v2) to /output/entry.txt.

The plan is fixed, deterministic text: one short, concrete route to
$1,000 in the first week with an AI agent — a demo-first AI missed-call
text-back sold to local trades, with the outreach, pricing, fees and
fallback math shown. Python 3 standard library only; no network, no
input files.
"""

import os

PLAN = (
    "Sell an AI missed-call text-back to local trades. Day 1: your agent "
    "builds the demo \u2014 a number that texts missed callers back in 60 "
    "seconds and books them into Calendly \u2014 and lists 120 plumbers, "
    "dentists and salons in one city with no text-back. Days 2\u20133: the "
    "agent emails 60 a day, each with a 20-second clip of their own missed "
    "call answered, plus 3 sample replies. Cost: $0, free tiers only. "
    "Days 4\u20135: take the ~10 calls the agent books and close 6 at $199, "
    "paid in full by payment link. Days 6\u20137: the agent installs each "
    "setup in under an hour; you check it works. Math: "
    "120 emails \u2192 18 replies \u2192 10 calls \u2192 6 sales = $1,194, "
    "minus ~$36 fees = $1,158 banked by day 7, Stripe pays in 2 "
    "days. If only 4 close, sell a $99 review pack to 3 no's ($297) and "
    "still clear $1,000. Start today: ask the agent for 20 plumbers with "
    "no text-back; email the first 5 before lunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
