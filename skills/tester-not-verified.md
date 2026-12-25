---
name: tester-not-verified
description: Require a three-state QA verdict (pass, fail, not verified) where "not verified" never counts as a pass.
---

# Tester Three-State Verdict

## Rule

Every testing or QA run must end with exactly one of three verdicts:

- `pass`: The tester exercised the changed route in a running copy of the product and observed the expected behavior.
- `fail`: The tester exercised the changed route and observed broken or wrong behavior.
- `not verified`: The tester could not exercise the changed route end to end (missing fixture, broken environment, blocked login, missing permissions, or inconclusive state).

## Hard constraint

**`not verified` never counts as a pass.**

- A pull request with a `not verified` verdict cannot auto-merge.
- A reviewer or orchestrator must not rewrite `not verified` into a pass based on unit tests or code inspection alone.
- Code review waits until a person or agent has actually used the changed route where the workflow requires live verification.

## Required report format

```markdown
### QA Verdict

- **Verdict:** pass | fail | not verified
- **Route or flow exercised:** <exact path, command, or screen>
- **Observed behavior:** <what actually happened>
- **If not verified, blocker:** <missing data, environment issue, or step that could not run>
- **Evidence:** <screenshot path, log snippet, or response status>
```

## Why

Binary pass/fail systems push agents to guess "pass" when an environment is unavailable or a test cannot run. Giving the tester an explicit `not verified` outcome makes unverified work visible instead of silently shipping it.
