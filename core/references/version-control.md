# Review the intended change

Resolve the comparison for the affected paths from the request and project conventions. Check a nested workspace separately. Inspect only relevant files. Preserve other work, locks and changelist ownership. Inspection grants no permission to sync, revert, reconcile, publish or submit.

- **Git**. For working changes inspect status, staged and unstaged diffs and relevant untracked contents. For a branch or review request verify the requested base and head first. Check the original commit or review description when intent matters. Git does not imply any particular hosting provider.
- **Perforce**. Confirm the client and mapping with `p4 where` for scoped paths. Distinguish a live pending changelist from a shelf or submitted revision. For pending work inspect `p4 opened -c CHANGE`, appropriate workspace diffs and added files. Use scoped `p4 reconcile -n PATH` for offline edits when in scope. For a shelf use `p4 describe -S CHANGE`, for a submission use `p4 describe CHANGE`. Do not substitute current workspace contents for a requested shelf. Follow local checkout and locking rules for edits.
- **Other or unavailable**. Use the project's equivalent or an authorized before/after snapshot. Identify any unverified base, excluded paths or inaccessible history. Continue independent checks. Never infer a clean workspace from a failed command.
