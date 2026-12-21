# Shared work item rules

## Structure

- Reuse the existing issue for an outcome; use native tracker types and parent links.
- Split by independently useful results, never by technical layers or implementation steps.
- Keep shared completion criteria on the epic.
- The repository owning the fix owns the issue; consumers link to it.
- A parent link does not imply execution order. Record confirmed blocking relationships ("blocks", "unblocks") only as native issue links, never as prose or a list of IDs in the description.
- An initiative can list external risks and dependencies. An epic can list unresolved decisions that block delivery together with the decision owner when known.

## Tracker fields and facts

- Put ownership (Assignee / DRI), target dates (Due Date), Priority/Severity, Environment/Build (when available), parent links and issue links in the issue tracker's native fields. Do not repeat them in the ticket description.
- When drafting without tracker access, list confirmed tracker field values (such as a known Due Date or blocking link) outside the ticket body rather than pasting them into the prose.
- Use only supported facts, metrics and evidence. Omit unknown or empty sections and placeholders.
- Never invent links, assign people, set deadlines or present proposals as agreements. Ask before filing if required information is missing.

## Content

- Cover all relevant criteria categories from the template (for example, happy path, edge/error path and security/constraints on stories; functional, non-functional and observability/rollback on epics).
- Describe observable results: exact units, relevant failures and protected behavior.
- Stories: start with plain context without a heading. Keep verification to one or two sentences, not a test plan.
- Bugs: separate expected and actual behavior, give the shortest reproduction, include sanitized evidence and do not guess the cause.
- Always place **Spec:** last when a relevant specification exists.

## Status

- Record completion in the tracker only on observed evidence. Reopen when the evidence no longer holds.
- Respect required approvals and reviews. Report tracker access problems outside the ticket body.
