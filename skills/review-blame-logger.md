---
name: review-blame-logger
description: Record whether each post-round-1 review finding traces via git blame to an earlier review fix, along with a structured cause label.
---

# Review Blame Logger

## Rule

When fixing any review finding from round 2 onward, run `git blame` on the affected lines before editing. Record whether the defect sits on lines introduced or modified by an earlier review fix on the same pull request, and assign one cause label.

## Steps

1. Run `git blame -L <start>,<end> <file>` on the lines cited by the reviewer.
2. Check if the commit hash belongs to an earlier fix commit on this pull request.
3. Log a structured entry in the fix commit message or PR comment using the fields below.

## Cause labels

Use exactly one label when `traced_to_prior_fix` is `true`:

| Label | Meaning |
|---|---|
| `same_problem_elsewhere` | The earlier fix corrected one place and missed a sibling path with the same defect. |
| `patched_one_example` | The earlier fix handled one reported example instead of the underlying rule. |
| `weak_test` | The test added with the earlier fix did not actually prove the defect was closed. |
| `timing_or_race` | The earlier fix introduced a concurrency, ordering, or timing problem. |
| `blocked_valid_case` | The earlier fix was too broad and rejected valid input or behavior. |
| `other` | None of the above applies; add a brief one-line explanation. |

## Record template

```yaml
round: 2
finding_id: "<id or short title>"
file: "path/to/file"
lines: "42-55"
traced_to_prior_fix: true # or false
prior_fix_commit: "<sha>" # omit if false
cause: "same_problem_elsewhere" # required if traced_to_prior_fix is true
note: "Fixed in main handler; missed parallel list endpoint."
```

## Caveats to remember when analyzing logs

- These labels are **self-reported** by the fixing agent.
- `git blame` over-attaches to recently edited lines, and late-caught round-1 bugs can slip in.
- Periodically audit a sample of hard pull requests by hand to separate unfinished fixes from genuinely new breakage introduced by earlier fixes.
