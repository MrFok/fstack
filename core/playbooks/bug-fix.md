# Bug fix

1. Use the designated diagnosis owner to reproduce the exact symptom on its original surface. Establish one rerunnable failing signal. If the driver cannot reach the target, name the action, target, reason, and evidence gap; continue independent investigation without claiming reproduction.
2. Test causal hypotheses against runtime evidence. Instrument only the scoped path when needed. Remove changes motivated by refuted hypotheses. Reuse the same diagnosis evidence in planning and final review.
3. Name the root mechanism and smallest justified fix. Use the planning/design owner for consequential interface changes and the domain owner for changed terms or state. Keep coupled writes with one owner.
4. Use the test owner for a cheap behavioral failing test before the fix when a useful seam exists. Preserve the failing-before evidence. If no valid seam exists, state why and keep the original surface check.
5. Apply the fix, then rerun the original reproduction and relevant regression checks. Preserve passing-after evidence. Follow [verification](../verification.md) for health, action/result, side effects, and cleanup. Wrong-surface or inconclusive results stay unverified.
6. Run the scoped [Comment Sicko pass](../comment-review.md), preserving its keep exceptions and verifying any accepted refactor. Then use the final review owner to inspect the complete scoped change. Remove temporary instrumentation, inspect the final diff, and report what broke, its cause, the fix, and actual red/green evidence. Publish only if separately authorized.
