---
name: oracle-testing
description: Design independent black-box conformance tests from an approved specification when the user explicitly requests oracle testing.
---

# Oracle testing

1. Establish the public interface, permitted observations, normative requirements and scope with the requester. Use only approved requirements, examples and interface documentation to derive expectations. Record the version and cite the requirement behind each expected observation.
2. Work in a clean context without implementation, diff, private tests or prior execution results. If already exposed, use an authorized isolated reviewer with only that material or report the test as code-informed. Never claim independence based on a fresh prompt in the same conversation.
3. Specify the stimulus, fixture, expected observation, tolerances and cleanup for each case. Include a boundary and a negative case when defined. Mark ambiguous or unspecified behavior as a question. Do not invent a required result.
4. Freeze the case definitions and expected results before exercising the candidate. Have the execution context bind only the driver to the real interface. Run against a known counterexample when available. Report driver failures separately from product mismatches.
5. Return per-case evidence, uncovered requirements, the basis revision and any contamination. Change expected results only for a documented specification correction and identify the new test revision. Never tune expectations to make the candidate pass.
