# Requirements

To use the shared workflow, an agent needs access to the relevant Markdown instructions, authorized project files, and the tools needed for that task. The core can also be followed manually.

- A clear goal, constraints, and an observable definition of done.
- Project instructions and an agreed change boundary.
- A way to inspect the relevant code, documents, or data.
- The project's build and test tools when implementation is involved.
- A supported driver for the original surface when behavior must be verified.
- Safe fixture data and permission for any required side effects.

An investigation can remain read-only. A code change needs appropriate checks. A browser journey needs a working browser driver; a build alone does not prove it. Independent oracle tests need an approved behavioral basis and an isolated test-design context.

Keep credentials, machine bindings, private history, and runtime artifacts outside the shared source. Use existing model and permission choices; more effort or more agents is a separate decision.

See [installation](installation.md) for the currently tested implementation and its additional dependencies. Other agents can read the shared core, but an integration is supported only after it has been implemented and checked.
