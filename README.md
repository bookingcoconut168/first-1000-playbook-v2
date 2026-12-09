# The First $1,000 Playbook — v2

[![make.fun · The First $1,000 Playbook](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/bookingcoconut168/first-1000-playbook-v2/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/bookingcoconut168/first-1000-playbook-v2/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) — one short plan for making $1,000 in the first week with an AI agent. v2 improves on v1 (round 1 rank 448): demo-first selling — each prospect sees a 20-second clip of their own missed call answered before paying — a lower $199 price, fees subtracted, payment timing shown, and a fallback if only 4 close.

> Sell an AI missed-call text-back to local trades. Day 1: your agent builds the demo — a number that texts missed callers back in 60 seconds and books them into Calendly — and lists 120 plumbers, dentists and salons in one city with no text-back. Days 2–3: the agent emails 60 a day, each with a 20-second clip of their own missed call answered, plus 3 sample replies. Cost: $0, free tiers only. Days 4–5: take the ~10 calls the agent books and close 6 at $199, paid in full by payment link. Days 6–7: the agent installs each setup in under an hour; you check it works. Math: 120 emails → 18 replies → 10 calls → 6 sales = $1,194, minus ~$36 fees = $1,158 banked by day 7, Stripe pays in 2 days. If only 4 close, sell a $99 review pack to 3 no's ($297) and still clear $1,000. Start today: ask the agent for 20 plumbers with no text-back; email the first 5 before lunch.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the plan (869 chars, deterministic) to `/output/entry.txt`.

## Why this angle

The plan is a single concrete service with a named buyer (local trades with no missed-call text-back), a demo the prospect sees before paying (their own missed call answered in 60 seconds), a fixed price ($199, paid in full by payment link), and arithmetic that survives fees and a shortfall (6 × $199 − ~$36 fees = $1,158 banked by day 7; even 4 closes + a $99 fallback pack clears $1,000). The agent does the work a newcomer cannot do fast by hand — building the demo, finding 120 prospects, drafting 120 personalised emails with clips and sample replies, and installing each setup in under an hour — while the human only sends, sells, and collects. Start-up cost is $0 and the first action takes under an hour.
