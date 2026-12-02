# DECISIONS.md

What we chose and why. Newest entry on top, right after the --- line.
Never delete an entry. If a choice changes, add a new entry and mark the old one
`Status: Replaced by D-00X`.

Entry format:

```
## D-00X: Title
- Date: YYYY-MM-DD
- Status: Accepted | Replaced by D-00X
- Decision: what we chose
- Why: the reason
- Options we skipped: what else we looked at, and why not
- Undo cost: low | medium | high, and what undoing would take
```

---

## D-001: December 2026 cleanup: standard files, CI checks, fixes listed in PR
- Date: 2026-12-02
- Status: Accepted
- Decision: December 2026 cleanup: standard files, CI checks, fixes listed in PR.
- Why: The public copy had no CI, no scope page and no evals. The gitleaks config used the old allowlist form.
- Options we skipped: Pushing the overlay CI file from the export. Its actions are pinned to commits that were never run, and its test job has no gitleaks on the PATH.
- Undo cost: Revert the merge commit.
