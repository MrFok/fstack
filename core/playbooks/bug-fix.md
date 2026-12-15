# Bug fix

1. Reproduce the symptom on its original surface. If reproduction or cause remains unclear, use the diagnosis specialist. When blocked, pursue independent evidence and state what remains unverified.
2. Test the suspected cause against the failing behavior. Remove temporary instrumentation and discard changes that relied on refuted assumptions.
3. Use the smallest justified fix. Keep coupled writes with one owner. Consult design or domain guidance only for consequential unresolved choices.
4. When a behavioral regression test can expose the bug, see it fail before applying the fix. Use the testing specialist if the test design needs it. Otherwise preserve the original reproduction.
5. Rerun the reproduction and relevant regression checks. Use that evidence in [final acceptance](../verification.md#final-acceptance). Report the cause, fix and observed change.
