# Shared work item rules

## Structure

- Reuse the existing issue for an outcome; use native tracker types and parent links.
- Split by independently useful results, never by technical layers or implementation steps.
- Keep shared completion criteria on the epic.
- The repository owning the fix owns the issue; consumers link to it.
- A parent link does not imply execution order. Record confirmed blocking relationships ("blocks", "unblocks") only as native issue links, never as prose or a list of IDs in the description.
- An initiative can list external risks and dependencies. An epic can list unresolved decisions that block delivery together with the decision owner when known.

## Tracker fields and facts

- Use native tracker fields and links for ownership (Assignee, Owner or DRI), target dates (Due Date), Priority/Severity, Environment/Build when available, parent Epic or Initiative and issue relationships. Never repeat tracker fields or write "Unblocks:" in the description.
- Without tracker access, list confirmed fields such as due dates or blocking links outside the ticket body only if needed.
- Use only supported facts, metrics and evidence. Omit sections with unknown information.
- Never invent links, assign people, set deadlines or present proposals as agreements. Ask before filing if required information is missing.

## Content

- Cover all relevant criteria categories from the template (for example, happy path, edge/error path and security/constraints on stories; functional, non-functional and observability/rollback on epics).
- Trace each requirement to a request, contract, observed behavior or agreed decision. Be ready to explain what goes wrong without it, but keep that explanation out of the ticket unless asked.
- Use template categories to look for gaps, not to fill space. If no source supports a criterion such as an alert or rollback test, leave it out and mention the gap outside the ticket.
- Include exact units, relevant failures and behavior the change must preserve.
- Shortening a ticket must not drop a condition, limit or failure case. Compare it with the previous version.
- Stories: explain who needs the change and why. Include one or two verification sentences, not a test plan.
- Bugs: separate expected and actual behavior, give the shortest reproduction, include sanitized evidence and do not guess the cause.
- When a relevant specification exists, put **Spec:** and its link on the last line, after Verification, Evidence or Done when.

## Status

- Record completion in the tracker only on observed evidence. Reopen when the evidence no longer holds.
- Respect required approvals and reviews. Report tracker access problems outside the ticket body.
