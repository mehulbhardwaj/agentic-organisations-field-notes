# What our coding agents cost, model by model

## Summary

- In one tracked week (3 to 9 December, 215 merged PRs, 155 factory-touched), list price hit about $2,020, or roughly $13 per factory PR.
- Model tokens were over three quarters of that bill ($1,570). Agent machines were 3% ($60, measured at ~$0.06/run across 1,428 November runs).
- Over ten weeks (5,940 runs), Claude Opus 5.5 ran 8% of jobs yet drove over half of recorded token spend ($9,110 of ~$16,800). Subscriptions covered most of it.

## Background

From 14 October to 25 December 2026, our cloud factory ran 5,940 jobs (1,581 hours) across ten models from five providers: sandbox writer, reviewer, and product-copy tester. It wrote 99 of the 155 PRs it touched in the tracked December week.

## Where the $13 per pull request goes

One week at list price (3 to 9 December 2026):

| Cost category | List price |
|---|---|
| Model tokens | $1,570 |
| Automated checks on GitHub | $231 |
| Building and testing in our cloud | $137 |
| Machines the agents ran on | $60 |
| Other cloud services | $21 |

That $2,020 covers unmerged runs and GitHub checks on the 60 non-factory PRs (38,518 minutes fit inside our allowance, $0 charged). List price shows where weight sits: tokens dominate, machines barely register. Excludes engineering time, laptop usage, live hosting, and untraceable Google Vertex AI charges (Rs 14,329).

## Model by model: caching and the 20x spread

Runs with token counts total ~$16,800 at list price (~$19,500 imputing missing runs at model averages). Prompt caching dominates input volume: Opus read 4,853M cached tokens vs 80M new, and Gemini 4 Neon read 4,050M vs 200M. Model choice swings spend: Opus ran 8% of jobs (492 of 5,940 total, 393 of 5,477 with recorded token counts) yet drove over half of recorded spend. Writing medians (Claude Code): $15.54 for Opus (Nov) vs $0.76 for Sonnet 5.5 (23 Nov to 25 Dec).

| Model | Runs with token counts | New tokens read | Tokens read from cache | Tokens written | List price | For each run |
|---|---|---|---|---|---|---|
| Claude Opus 5.5 | 393 | 80M | 4,853M | 13.2M | $9,110 | $23.18 |
| Claude Sonnet 5.5 | 634 | 50M | 2,370M | 9.0M | $1,140 | $1.80 |
| GPT-6.1 Sol and Terra | 3,116 | 545M, including written | not recorded | in the first figure | about $4,300 | about $1.40 |
| Gemini 4 Neon | 1,093 | 200M | 4,050M | 35.3M | $1,738 | $1.59 |
| Gemini 4 Hydrogen | 63 | 15M | 352M | 2.4M | $67 | $1.06 |
| Gemini 3.8 Flash | 47 | 45M | 549M | 1.7M | $163 | $3.47 |
| GLM 5.3 | 131 | 23M | 899M | 4.8M | $245 | $1.87 |

Codex omits cached reads, so GPT is estimated at $7.88/M uncached tokens from 261 Terra runs (within 8% of 58 Sol sessions at $7.28). GLM and Gemini Flash were pay-per-use. The rest ran on subscriptions. Per-run figures reflect usage mix, not pure value.

Gemini 3.8 Flash at $3.47/run is confirmed, not a pricing error: 45M new tokens ($1.50/M) plus 549M cached ($0.15/M) plus 1.7M written ($7.50/M) across the 47 runs with token counts sums to $163. All 55 Gemini 3.8 Flash runs occurred on 20 to 22 November.

Thank God for subscriptions, because we did not have to pay most of that.

## Why our model mix shifted

GPT in Codex held 93% of December reviews (1,120 of 1,199, mostly Sol, Terra from 17 Nov to 1 Dec). Writers moved for billing and quotas: GLM 5.3 (136 runs on 18 to 19 Nov, 3 on 18 Dec) was dropped because it was billed by use, and Gemini 4 Neon (67% of December writing, 1,154 of 1,713; every Neon run was a December writing run, none on 30 Nov) hit its cap on 7 Dec before Sonnet covered until 12 Dec. Opus ran 468 jobs over two weeks starting 9 Nov, then dropped from 151 runs on 17 Nov to 24 on 18 Nov (the exact reason was not logged; likely credit limits). Gemini 3.1 Pro (38) and DeepSeek V4.1 Flash (8) rounded out the count.

On December changes matched on size and reviewed by Codex, Sonnet (36) drew ~1 more serious finding than Neon (192, range 0.4 to 1.5), while Codex (47, reviewing its own family) overlapped Neon (-0.8 to +0.6). Not randomly assigned.

## Notes on the numbers

- Scope: 14 Oct to 25 Dec 2026 (health checks excluded). Cloud bills before credits at Rs 92.74/USD (3 to 9 Dec average).
- December week: 58 of 1,152 runs lacked usable counts/prices (50 imputed, 8 Gemini 3.1 Pro/DeepSeek excluded).
- Excluded: image storage (Rs 1,742), untraceable Vertex AI (Rs 14,329), live hosting.
- `data/usage-by-week.csv` omits the 8 DeepSeek V4.1 Flash runs, which appear in `data/versions-by-week.csv`. Run `python3 scripts/reproduce.py` to verify totals and the 468-run Opus burst.
