---
name: poteto-help
description: Explain the installed Codex pstack subset and give a prompt without starting work.
---

# Poteto help

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

Answer the user's help question and give at most one concrete example prompt. Read the linked local document before citing its details. Help performs no writes, setup, launches, model runs, or repository changes. A separate explicit work request can start the corresponding skill.

- To choose cost/effort, explain [setup-pstack](../setup-pstack/SKILL.md) and the three tiers in [runtime](../poteto-mode/references/runtime.md). Selection does not alter an existing desktop chat or prove child effort.
- To investigate, fix, build, refactor, or review, explain [poteto-mode](../poteto-mode/SKILL.md) and its five internal playbooks. Example: `Use $poteto-mode to reproduce and fix <symptom>; verify <original journey>.`
- To prevent repeat mistakes, explain [correct](../correct/SKILL.md), including the authentic prior-failure requirement.
- For missing proof, explain [verification](../poteto-mode/core/verification.md) and the blocked driver rule.

Five explicit entry skills ship: `setup-pstack`, `poteto-mode`, `poteto-help`, `correct`, and [no-comments](../no-comments/SKILL.md). Existing domain/TDD/review/browser specialists remain the owners in [bindings](../poteto-mode/references/bindings.md). The Comment Sicko pass reviews scoped changed code before final review; review-only requests produce findings only. There is no Cursor Custom Mode, persistent loop, automatic merge, or default multi-model panel in this subset. Invoke `$poteto-mode` for each new task that needs it. Do not suggest omitted upstream skills as installed functionality.
