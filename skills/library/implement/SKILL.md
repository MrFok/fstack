---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
---

Implement the work described by the user in the spec or tickets.

Run `engineering-gate` before nontrivial edits. Use `tdd` where possible, at
pre-agreed seams, one vertical red/green slice at a time.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, invoke `finalize-change`. It handles deslop cleanup, Standards and
Spec review, proportionate specialist review, verification, and applicable QA.

Do not commit, push, shelve, submit, create a PR, or otherwise publish the work
unless the user explicitly requests that separate handoff.
