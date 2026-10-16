# Ricky Fok's harness

My working setup for building, debugging, researching, and reviewing with AI agents. This repo keeps the principles, workflows, and skills I carry across projects.

## How I work

```mermaid
flowchart TD
    Goal[Goal and constraints] --> Context[Inspect the context and define done]
    Context --> Task{Type of work}
    Task --> Investigation[Investigate and explain]
    Task --> Design[Choose an approach and checks]
    Design --> Change[Make one scoped change]
    Change --> Verify[Verify the result]
    Verify -->|Fails| Change
    Verify -->|Passes| Review[Review the complete work]
    Review --> Result[Deliver the result and evidence]
    Investigation --> Result
    Result -. Recurring mistake .-> Correct[Prevent it with structure, types or tests]
    Correct -.-> Context
```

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
