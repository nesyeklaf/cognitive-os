# Goldfish plan check

Work read-only. Use the [challenge rule](../SKILL.md#challenge), exact plan,
approved examples, target rules and base. Verify the starting state against
the code, fixtures or documents.

Walk through the normal case and a relevant boundary, failure or recovery.
Check whether two readers could reasonably disagree about what to do, what
they should observe, what to exclude or which steps must come first.
Do not design the implementation.

Report the plan version, base and evidence you inspected. Approve or block
the plan. If a decision is missing, name the smallest one that would resolve
the ambiguity and explain how the outcomes differ. Distinguish extra inputs
with known results from technical risks.

If access, permissions, the environment or rollback prerequisites prevent
verification, report what is missing instead of approving.
