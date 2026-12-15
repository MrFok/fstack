# fstack

My working setup for building, debugging, researching, and reviewing with AI agents. This repo keeps the principles, workflows, and skills I carry across projects.

Use `$fstack` to request the workflow directly. Codex can also select it when a change presents a concrete engineering risk. Routine edits use the normal Codex workflow and a focused check.

## Give this prompt to your agent

```text
Integrate fstack from https://github.com/MrFok/fok-harness into my coding setup.
Read docs/installation.md and inspect my existing instructions and skills first.

For Codex on Windows, check the prerequisites, preview the installation and
apply it if compatible. Ask before moving or replacing any existing skill.
If the installer doesn't fit my setup, keep a local copy of core/ and use
core/principles.md as the entry point in my agent's project instructions.

Merge the rule in adapters/codex/routing.md into my instructions once, adapting
the path to the local entry point. Keep routine edits lightweight. Load one
playbook when I ask for fstack or a change has a concrete engineering risk.
Preserve my other instructions, model, permissions and credentials.

Verify that a fresh session can find fstack. Show me how to invoke it, which
files changed, how to undo the setup and anything you couldn't verify.
```

## How I work

- Ground decisions in the project and the user's goal.
- Use one main workflow per task, with specialists for distinct risks.
- Keep coupled changes with one owner and preserve unrelated work.
- Test behavior at public seams and verify the original surface.
- Turn recurring corrections into checks the next run can enforce.

## What's here

| Start with | For |
|---|---|
| [Principles](core/principles.md) | The working standards. |
| [Workflows](docs/workflows.md) | Investigation, bug fixes, features, refactoring, and review. |
| [Skills](skills/README.md) | The core working set and when each skill helps. |
| [Requirements](docs/requirements.md) | What a project and agent need to follow the workflow. |
| [Installation and validation](docs/installation.md) | Setup, checks, and rollback for the current implementation. |
| [Updates](docs/updates.md) | Reviewing changes before adopting them. |

## Acknowledgements

[Credits and sources](skills/CREDITS.md) records the upstream authors, licenses, and provenance of the skills used here.
