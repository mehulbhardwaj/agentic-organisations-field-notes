# Agentic Organisations: Field Notes

Anonymised run logs, a zero-dependency reproduction script, drop-in guardrail skills, and three field notes from running a cloud coding factory on one codebase from 14 October to 25 December 2026.

## Quickstart

```bash
python3 scripts/reproduce.py
```

Requires Python 3 standard library only. Prints the verified run counts, medians, review loop counts, post-first-review share, cross-family review share, per-model totals, and the two-week Claude Opus 5.5 burst from `data/*.csv`.

## Contents

| Path | Description |
|---|---|
| [`notes/`](notes/) | Three field notes: [fixes in review](notes/01-fixes-in-review.md), [models and cost](notes/02-models-and-cost.md), and [who decides](notes/03-who-decides.md) |
| [`skills/`](skills/) | Four generic, drop-in markdown rules: [two-strikes](skills/two-strikes.md), [three-round-escalation](skills/three-round-escalation.md), [tester-not-verified](skills/tester-not-verified.md), and [review-blame-logger](skills/review-blame-logger.md) |
| [`data/`](data/) | Anonymised CSVs: `agent-runs-anonymised.csv` (4,340 change-linked runs), `versions-by-week.csv` (5,940 factory runs), and `usage-by-week.csv` (factory columns only) |
| [`scripts/reproduce.py`](scripts/reproduce.py) | Zero-dependency Python 3 script reproducing metrics from `data/*.csv` |

## Web editions

Readable editions of the three notes live at [mehulbhardwaj.me](https://mehulbhardwaj.me/#notes):
- [In code review, our agents traced 38% of later findings to an earlier fix](https://mehulbhardwaj.me/notes/fixes-in-review.html)
- [What our coding agents cost, model by model](https://mehulbhardwaj.me/notes/models-and-cost.html)
- [Who decides when AI agents build software](https://mehulbhardwaj.me/notes/who-decides.html)
- [RSS feed](https://mehulbhardwaj.me/rss.xml)

## Honest scope note

- One team, one codebase, 14 October to 25 December 2026 (health checks excluded).
- `data/agent-runs-anonymised.csv` holds the 4,340 runs linked to a change, not all 5,940 factory runs. Because of that subset, some metrics reproduced from the CSV differ slightly from the full internal run records noted in `notes/` (for example, `qa` median 14 vs 15 minutes, 262 vs 302 qualifying write+review merged PRs, and 1,309 vs 1,301 paired reviews).
- `data/usage-by-week.csv` omits the 8 DeepSeek V4.1 Flash runs; adding them from `data/versions-by-week.csv` gives 5,940. Personal laptop usage columns were stripped before publication.
- No benchmark claims, no causal claims on unmeasured rules, and no claim that one team's setup generalizes directly to yours.

## Licenses

- `scripts/` and `skills/`: MIT License ([`LICENSE`](LICENSE)).
- `data/` and `notes/`: CC-BY-4.0 ([`DATA-LICENSE`](DATA-LICENSE)).
