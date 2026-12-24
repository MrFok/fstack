# Focused checks

Use only the applicable section within the current workflow. Stop when the decision has sufficient evidence.

## Onboarding

Inspect project instructions, build definitions, CI and existing documentation first. Reuse relevant product, design, security, verification and nearest subsystem review guidance. On request to document setup, put durable project facts in existing docs. Use VERIFY.md only when useful. Record exact commands only after observing them succeed on the stated platform. Separate prerequisites from verified results. Recheck affected instructions when scripts, hardware requirements or build targets change. Never store credentials, machine paths or transient state.

## Performance

Set the metric, target, fixture, resource budget and stopping condition before running measurements. Record artifact, platform, warm-up and sample spread. Identify a bottleneck, change one factor, rerun under matched conditions and check behavioral regressions. Report uncertainty where noise may explain the difference. Stop at the budget or when evidence no longer supports the approach.

## Architecture

For a consequential choice compare the smallest viable design with a materially different alternative. Trace the same caller, failure and migration across both. Identify irreversible decisions, compatibility costs and recovery. Test the assumption that could reverse the recommendation. Ask only about unresolved material tradeoffs.

## Independent scrutiny

When a significant claim still lacks proof, state what would disprove it. Try that check against a real boundary. For independent investigations isolate evidence and avoid shared writes. Delegate only within the host's authorization and budget. A second pass in the same context is sequential. Resolve competing findings against observable evidence.
