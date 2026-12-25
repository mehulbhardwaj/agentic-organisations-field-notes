---
name: three-round-escalation
description: After three reviews with findings above low, an independent third agent decides whether to continue, redesign, or escalate to a human.
---

# Three-Round Escalation

## Rule

After three code review rounds that return findings above `low`, pause the write-and-review loop. Invoke a separate escalation agent that did neither the writing nor the reviewing.

## Who runs it

- Must not be the writer agent.
- Must not be the reviewer agent.
- Reads the pull request diff, the three rounds of raw findings, and the fix commits directly (not a summary).

## Allowed decisions

Pick exactly one verdict:

1. **continue**: The remaining issues are bounded, concrete, and shrinking. Allow one more targeted fix round, with a clear list of what must close.
2. **redesign**: The fixes are circling the same root cause or spreading patches across examples. Stop patching and propose a smaller or cleaner design (or split the change).
3. **escalate to human**: Requirements are ambiguous, risk is too high, or the agents disagree on product behavior. Stop automated loops and hand the decision to a human with the exact question to answer.

## Output template

```markdown
### Escalation Decision (after round 3+)

- **Verdict:** continue | redesign | escalate to human
- **Trend across rounds:** shrinking | flat | growing
- **Root cause summary:** <one or two sentences>
- **Next concrete step:** <single action or specific human question>
- **Re-entry condition:** <what must be true before review resumes>
```

## Guardrail

Without a round cap, review loops can stretch past 20 rounds as reviewers keep probing new wordings or edge cases. The escalation gate does not guarantee a better decision on its own; measure how often humans step in and inspect outcomes regularly.
