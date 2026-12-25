# Who decides when AI agents build software

## Summary

- On 3 November we deleted our relay routing code. Now agents request the next role on the PR, and code holds only hard limits.
- Four failures shaped it: strict schema validation dropping good work (2 Nov), dead routing code overruling an agent (4 Nov), six-handover churn (10 Nov), and twelve silent mornings (6 to 17 Dec).
- Skill files carry role learning across Claude, GPT, and Gemini. Low-risk PRs can auto-merge since 17 December, while releases stay human-gated.

## Background

Small team, one codebase, cloud factory running since 14 October 2026 (~70% of merged December PRs). October relay code chose who ran next, when steps started, and what stops meant. On 3 November we handed routing to the agents and kept boundaries in code.

## Roles and hard limits

| Role | What it does |
|---|---|
| Product manager | Talks to people in Slack, writes the request, and starts work |
| Program manager | Ranks open work at 07:30 and 21:00 and picks low-risk items to start |
| Sorting agent | Marks each open item with a risk level |
| Writer | Makes the code change and opens the pull request |
| Reviewer | Reads the code and leaves findings |
| Tester | Tries the change in a test copy of the product |
| Escalation agent | Steps in after three reviews with serious findings to decide what happens next |
| Merge checker | Reads cleared low-risk diffs and merges or escalates to a person |

Agents request the next role on the PR. Code checks limits and starts it without choosing: who can start what, credentials, sandbox/network reach, one writer per branch, run budget, completion checks, and merge rights. On 2 November, strict schema validation threw away good work over an empty or extra field, so we guard only those boundaries.

## Three ways it broke

**Dead code overruled an agent.** On 4 November, the PM asked for the writer three times on approved work and got the tester each time. Two leftover pieces of relay code silently overrode it, and the prompt had already picked up a workaround. We deleted both.

**Six-handover telephone game.** By 10 November, a fix round took ~6 handovers through the PM, who summarised findings for the writer. Now the writer calls test and review directly, reads raw findings whole, and loops up to 3 rounds while verdicts stay independent.

**Twelve silent mornings.** From 6 to 17 December, the morning scheduled job failed daily and reported success. Meanwhile the sorting agent errored across two runs and marked 859 issues high risk (the incident note does not record whether those were distinct issues). Now 11:00 and 22:00 alerts explain silence, and failed reads keep the old label.

## Approval, auto-merge, and shared skill files

The writer never signs off its own work. Across 1,301 reviews following a writing run, 78% used a different model family (untested against same-family review). After three reviews with serious findings, an independent agent decides whether to continue, redesign, or ask a person (without a cap, our longest pull request reached 23 reviews). The tester can answer "not verified", never counted as a pass.

Since 17 December, low-risk work merges into the shared branch without a person once checks, review, and (for UI changes) the tester pass and the merge checker clears the diff. No low-risk auto-merged change has caused a problem so far. Releases stay with a person, who supplies the requirements and the taste.

There is no per-agent memory. What a role learns lives in a written skill file loaded before every run, reused across Claude, GPT, and Gemini so model switches keep team knowledge intact.

## Notes on what is still unmeasured

- Handover impact: only 7 qualifying PRs started before 11 Nov (no baseline). Post-first-review time moved from 71% (74 PRs, 11 to 30 Nov) to 58% (221, Dec), alongside a writer switch from Opus/Codex to Gemini.
- Incident caveat: the sorting-agent count of 859 issues spans two runs and does not state whether those issues were distinct.
- Unmeasured: human step-in rate, escalation agent quality, and whether cross-family review improves defect detection. Scope: 14 Oct to 25 Dec 2026, design docs and incident notes.
