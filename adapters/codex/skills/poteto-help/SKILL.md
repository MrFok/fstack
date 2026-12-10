---
name: poteto-help
description: Explain fstack and give one example invocation.
---

# Poteto help

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

Answer the user's help question and give at most one concrete example prompt. Read the linked local document before citing its details. Help performs no writes, setup, launches, model runs, or repository changes. A separate explicit work request can start the corresponding skill.

- To choose cost/effort, explain [setup-pstack](../setup-pstack/SKILL.md) and the three tiers in [runtime](../fstack/references/runtime.md). Selection does not alter an existing desktop chat or prove child effort.
- To investigate, fix, build, refactor, or review, explain [fstack](../fstack/SKILL.md) and its selective routing. A sample prompt is `Use $fstack to fix the retry bug and verify that a second attempt creates no duplicate records.`
- To prevent repeat mistakes, explain [correct](../correct/SKILL.md), including the authentic prior-failure requirement.
- For missing proof, explain [verification](../fstack/core/verification.md) and the blocked driver rule.

`$poteto-mode` is a compatibility alias. The standalone [no-comments](../no-comments/SKILL.md) skill is available for a dedicated review.
