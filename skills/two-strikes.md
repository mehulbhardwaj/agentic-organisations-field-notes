---
name: two-strikes
description: Stop patching when a bug recurs in lines an earlier review fix already touched. Redesign or delete that piece instead.
---

# Two Strikes

## Rule

If a review finding recurs on code that an earlier review fix already touched, stop patching it. Either redesign the piece cleanly or delete it and file the replacement separately.

## When to apply

- A second review round finds the same defect, or a new defect caused by the previous fix, in lines changed during an earlier fix commit.
- A timing, locking, or state-machine fix fails to close the race after two attempts.
- A detector or filter keeps missing new examples right after being patched for an earlier example.

## Required action

1. Stop making a third incremental edit to the same lines.
2. Check which option fits:
   - **Redesign**: replace the mechanism so the class of bug cannot happen, rather than adding another special case.
   - **Delete**: remove the contested code from this pull request, merge the rest if it stands on its own, and track the removed piece as separate design work.
3. Post a short note on the pull request before continuing:
   - What failed twice (link the two rounds or commits).
   - Whether you chose `redesign` or `delete`.
   - What invariant or separate task replaces the patch.

## Why

Patching one example at a time leaves the same problem in sibling code paths and invites new breakage on edited lines. Two failed fixes in the same spot are a signal that the shape of the fix is wrong, not that it needs one more guard.
