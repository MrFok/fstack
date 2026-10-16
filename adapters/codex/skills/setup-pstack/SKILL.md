---
name: setup-pstack
description: Choose an effort tier for the Windows Codex pstack adaptation when explicitly requested.
---

# Setup pstack for Codex

Adapted from Lauren Tan's pstack. See [NOTICE](NOTICE.md) and [LICENSE](LICENSE).

Ask the user which tier to use, preferably through the host question UI. Offer exactly these choices and name the current selection when it exists:

- Small: medium reasoning.
- Medium: high reasoning.
- Large: xhigh reasoning.

Wait for the choice before writing selection state. Keep all current models, providers, permissions, and security settings. Do not infer a tier from task size or change worker counts. Read [runtime](../poteto-mode/references/runtime.md) to explain what the choice actually affects.

After selection, run the installed Windows helper `scripts/Select-Tier.ps1 -Tier <small|medium|large>`. It writes only adapter-owned effort profiles and the local tier selection. Inspect its returned paths and report success only after the helper succeeds. An existing file with conflicting content is a conflict, not permission to overwrite it.

Explain the fresh CLI launch command using `scripts/Start-Pstack.ps1` with the project directory. Setup does not launch a model, select a new provider/model, or change the current desktop conversation. If invoked on a non-Windows host, report that its adapter is not implemented; Mac is deferred.
