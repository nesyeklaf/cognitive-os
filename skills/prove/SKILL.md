---
disable-model-invocation: false
name: prove
description: >-
  Design or run checks that expose real behavioral failures. Use debug for a specific unexplained defect and ground for a source lookup.
---

# Test the claim

State the behavior, observation boundary and important inputs or interleavings. Explain what existing checks establish and what they could miss. Coverage, generated types, mocks and a green build alone cannot establish runtime behavior.

Choose the least expensive independent check that can fail for the right reason.

- For pure logic, derive expected results from the requirement before inspecting the implementation. At a cutoff, decide whether equality qualifies. Check the boundary and its neighbors. The faulty code must fail and the correct code must pass the same expectations.
- For stateful work, compare operation sequences with a small independent model. Include retries, failure and recovery where relevant.
- For external contracts, exercise the actual client or binary against a controlled peer over the real protocol. Couple specification checks to observed responses.
- For documents and decisions, check only enforceable structure mechanically. Have a reader judge meaning.

When testing is authorized, run the control and challenge the most important assertion with a known bad input or deliberate fault in a disposable copy. Verify it fails for the expected reason. Preserve the original and rerun the corrected case. If the task calls only for a plan, specify the discriminating observation without claiming execution.

Report the evidence, scope, limitations and any missing environment. See [test examples](references/heuristics.md) for protocol and property checks.
