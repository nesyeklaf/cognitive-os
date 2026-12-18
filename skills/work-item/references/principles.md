# Shared issue rules

## One owner per outcome

Use native parents in this order: Initiative, Epic, Story, Task. Put a Bug
under the affected Story or, for a shared defect, Epic. A Bug may have Tasks.
Stop at an executable Story or Bug if splitting adds no independently
checkable result. Split vertically by what works, not by technical layer.

A parent link shows contribution, not execution order. Link blockers separately
with direction, what can proceed and what removes the block. The repository
that owns a fix gets the issue; consumers link it and verify integration. Use
the target repository's tracker rules for type and status.

## Write for a fresh reader

Use the [English plan template](Plan-Template.md) unless the user or project specifies another format. Fill in the six sections in order. Remove prompts and unused examples. Keep enough detail for a new reader to act without chat history.

- **Goal** names the beneficiary, current problem and desired effect.
- **Standing rules** keep scope, exclusions, invariants, restart checks and decision authority separate from progress. Include compatibility, recovery and stop conditions for risky changes.
- **Acceptance criteria** are checkboxes for observable results. Cover the main case, a plausible wrong result and protected behavior when relevant. Use as many rows as the behavior needs. Include units and exact boundary values where they change the outcome.
- **Verification** names the entry point, fixture, action, expected observation and an independent check or negative control. Identify missing tests as work to do. Link reachable parent examples by revision rather than copying them.
- **Current state** records status, verified evidence, its revision or environment and remaining gaps. Start new drafts open with unchecked criteria unless there is actual evidence. Respect native workflow labels and required reviews.
- **Next step** gives one action or a blocker with its owner and what can proceed. After verified completion state explicitly that nothing remains.

Use plain Markdown by default. Write Gherkin only when requested or required by the project. In that case put scenarios where the project expects them, reference them from the criteria, and account for each example row in the runner. Distinguish parsing from actual execution. Do not duplicate the plan.

## Keep the record trustworthy

At a handoff, replace the current state and next step. Preserve standing rules. Update checkboxes only against observations. When a named check disappears or a result goes stale, reopen the affected criterion even if the remaining suite passes. Apply authorized changes across all affected criteria and verification steps. Retain decision history where the project requires it.

An inaccessible source, contradictory example or missing prerequisite blocks only the step that needs it. Say what would resolve it. A draft grants no authority to implement, file or publish.
