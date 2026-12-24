# fstack

One portable setup for Codex and Cursor. Install once to get the full collection. The agent opens individual guides on demand. There is no profile selection, cloud setup or model change.

Use `$fstack` to request the workflow directly. Codex can also select it when a change presents a concrete engineering risk. Routine edits use the normal Codex workflow and a focused check.

## Give this prompt to your agent

```text
Install fstack from https://github.com/MrFok/fstack using the full portable
installer in docs/installation.md. Inspect my current instructions and skills,
preview the changes, then apply if compatible. Preserve my custom skills,
credentials, model, permissions and existing project rules. Use local execution.

Merge the short routing rule in adapters/codex/routing.md once where appropriate.
Run doctor, check discovery in a fresh session if available, and verify
fstack can find tdd, browse and oracle-testing. Distinguish installed guides
from working external tools. Show me how to invoke, update and undo it.
```

## Try it

- “Use fstack to investigate why a retry creates duplicate records.”
- “Use fstack with tdd to fix this regression.”
- “Use oracle-testing to derive independent tests from this approved API spec.”

The two discoverable entries are `fstack` and `oracle-testing`. Request a specialist through fstack by name. The [installer](docs/installation.md) also builds a self-contained offline ZIP.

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
