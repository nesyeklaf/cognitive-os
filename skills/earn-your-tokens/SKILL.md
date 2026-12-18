---
disable-model-invocation: true
name: earn-your-tokens
description: >-
  Decide which agent instructions or workflow checks earn their cost. Audit rules, reduce documentation or design paired trials. For a read-only scan of stale prompts use unhobble.
---

# Evaluate instructions by their effect

Start with the decision or observable error each instruction should improve. Inspect who relies on it and what would fail without it. Preserve permissions, recovery paths, required formats and domain facts unavailable elsewhere.

## Audit

Check actual behavior, the intended outcome, reader understanding and operational consequences. Compare the cost of the rule with the risk it prevents. A passing check establishes only the property it tested. Treat an unverified claim or expired result as a gap.

For each disputed rule choose a concrete action. Keep useful judgment. Shorten wording and duplicated steps. Link to authoritative details when rarely needed. Move deterministic obligations into an appropriate check when it catches a real failure. Remove redundant rules only when their useful behavior survives. For straightforward reversible edits, verify directly. Reserve mandatory independent review for consequential decisions or real policy.

Keep instructions needed on every run inline by default. Splitting an 80-line entry into 60 plus a mandatory 20 saves no reading and adds a tool call. Move conditional detail when readers can usually skip it. Compare total tokens, reads, delay, output quality and missed exceptions. Ignore arbitrary length limits unless a consumer requires them.

## When asked to change or evaluate

Separate recommendations from authorized edits. Inventory affected files and preserve a baseline. Verify new enforcement on a clean control and a deliberate violation before removing the corresponding prose. Check the integrated result for lost behavior.

For causal claims, follow the [comparison protocol](references/ablation-protocol.md). Test one change at a time or declare the bundle as the unit. Do not infer file-level effects from bundle results or delete an untested rule automatically.

Return the decision, evidence, uncertainty and smallest useful next action. For edits, report what changed, what now enforces the rule and any remaining human decision.
