---
name: elephant
description: >-
  Carry an authorized change through implementation and verification. Use for delivery, not a standalone review, handoff or plan-only request.
---

# Deliver a change

Honor the requested outcome, exclusions, project rules and authority. A plan or skill selection grants no new access, publication, merge or deployment rights. Check the starting state and preserve unrelated work. For tracked work, use its existing issue for ownership and decisions. Otherwise keep progress in the conversation.

## Match effort to consequences

- For a clear, reversible correction, make the change and inspect the diff for exactly the intended edit. Skip a separate plan, ticket and reviewer unless required.
- For a behavioral change, state the intended effect and decisive check. Reproduce the failure on the starting revision. Hold acceptance tests and fixtures fixed during implementation. If the behavior already works, demonstrate the check catches a plausible fault in a disposable copy before changing working code.
- For shared data, public contracts, trust boundaries or difficult recovery, establish authority, scope, recovery and stop conditions before exposure. Use an [independent plan check](references/plan-review.md) for high-impact decisions or when required. An approved design does not authorize a live change.

## Build and verify

Do the work directly unless independent tasks justify delegation and the host permits it. Respect model, permission and concurrency limits. Separate concurrent writers by checkout. Never give a helper broader authority. If a necessary input is missing, continue safe independent work and name the blocked action.

Inspect the full change including untracked files, protected paths and test changes. Repeat decisive and required checks on the integrated revision. For documentation check links, contracts and a real use case. For consequential results, material unresolved uncertainty or required review, ask a fresh reviewer to check the exact revision with neutral inputs. Use `review` if available. Supply rules, base, expected behavior, examples and diff without the author's verdict.

When independent approval is required, keep shared changes blocked until it arrives. Urgency, a smaller rollout and self-review cannot substitute. Rehearse on an isolated copy meanwhile. Recheck affected evidence after a change. Retry when new information justifies it. On resume, verify ownership, revision and approvals. Stop the affected work if authority or recovery is unclear.

Report only observed changes and checks. Without file access, describe the proposed edit and how to verify it in conditional language. Never claim completion from an example diff. Mention unresolved risks and any required decision. Keep routine confirmations short.
