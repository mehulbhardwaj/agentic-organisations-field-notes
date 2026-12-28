# In code review, our agents traced 38% of later findings to an earlier fix

## Summary

- Across 302 merged pull requests written and reviewed by our cloud factory, 64% of writing and reviewing time (438 of 686 hours) came after the first review.
- Across 360 pull requests with round-by-round commit trailers from local/laptop agent review loops, agents ran `git blame` and traced 38% of post-round-1 findings (695 of 1,824) to an earlier review fix, mostly narrow fixes.
- In those local review loops (the cloud factory itself runs no fix check), adding a pre-review checker agent did not move that share (39.5% vs 36.8%). Three simpler rules are what we run now.

## Background

We are a small team running a cloud coding factory since 14 October: one agent writes in a sandbox, a second reviews, and a third tests in a product copy. By 25 December we had merged 581 pull requests for the month, about 70% touched by the factory (416 of 590 counted later that day). The median merged change took 7 runs and 1.5 agent hours, with GPT doing 93% of December reviews (1,120 of 1,199) and Gemini 4 Neon doing 67% of December writing (1,154 of 1,713).

## Most of the churn was narrow fixes

Fixing agents log a reason whenever a later finding traces to an earlier fix (663 of 695 cases).

| Recorded cause | Cases | Share |
|---|---|---|
| Missed the same problem elsewhere | 209 | 32% |
| Patched one example at a time | 175 | 26% |
| Test did not prove the fix | 85 | 13% |
| Created a timing problem | 60 | 9% |
| Blocked something that should work | 19 | 3% |
| Other | 115 | 17% |

Two categories cover 384 cases (58%), both narrow fixes: 209 (32%) missed the same problem elsewhere, and 175 (26%) patched one example at a time. Another 85 (13%) had a weak test, 60 (9%) introduced a timing problem, 19 (3%) blocked something valid, and 115 (17%) were other.

One concrete example from 24 December: a fix handled calls to a number that asked us to stop, fixed it for calls, and missed the same problem in the staff list. It was caught before merge.

Our longest pull request (merged 14 November) ran through 23 review rounds (second-longest: 22) as reviewers probed assistant phrase detectors with dozens of wordings.

## Checking the agents' own labels

Because 38% is self-reported via `git blame`, edited lines take more blame and late-caught round-1 bugs slip in. On 23 December, we audited 95 post-round-1 findings from 12 hard pull requests by hand:

- 33% missed the same problem elsewhere
- 33% were new problems introduced by the previous fix
- 20% were pre-existing round-1 bugs caught late
- 13% were repeats

In hard cases, new breakage reached a third of findings, nearly triple the 12% in the agents' labels (unknown breakage may also sit in the 17% under other).

## What failed, and what we run now

In our local/laptop coding-agent review loops (the cloud factory itself runs no fix check and writes no review-round commit trailers), we split-tested a pre-review checker on the same 360 pull requests: 189 even-numbered assigned it (174 ran), 171 odd-numbered went without. It reported hundreds of catches, yet traced findings were 39.5% with it and 36.8% without (-6.3 to +11.8 points). Next time, we would compare raw counts rather than shares and balance arms.

Now we run three simpler rules:

- **Two strikes:** recurring problems in fixed lines get redesigned or deleted (used on 23 December after two failed rounds on a build-machine shutdown race, the second drawing four high findings).
- **Three-round escalation:** after three reviews above low, a separate agent decides whether to continue, redesign, or ask a person.
- **Harder-to-fake checks:** review waits until a person or agent has used the changed route, and the tester can answer "not verified", never counted as a pass.

Still unmeasured: the rules' effect on the 38%, review escapes, and whether cross-family review (78% of 1,301 reviews following a writing run) helps. Getting agents to look past one example remains the core open problem.

## Notes on the numbers

- One team, one codebase. December pull requests cover 1 to 25 December 2026. Factory runs cover 14 October to 25 December 2026 (health checks excluded).
- The 64% covers 302 merged pull requests written and reviewed by the cloud factory (from cloud run records). The 38% and split test cover 360 pull requests recorded via `review-yield.ts` commit trailers in local/laptop agent review loops (the cloud factory runs no fix check), all findings caught before merge.
- Percentages from the 23 December manual audit are rounded and sum to 99%.
- `data/agent-runs-anonymised.csv` holds the 4,340 change-linked runs (a subset of the 5,940 total factory runs). Run `python3 scripts/reproduce.py` to verify the figures derivable from the published CSVs.
