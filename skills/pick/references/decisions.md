# Decision dialog

Call `ask_decisions` once. The tool handles edits, conditional rows and final confirmation. Use the user's language for the title and labels. Keep them short, single-line and free of secrets (120 characters maximum). Decision ids and labels must each be unique **even across hidden branches**; option ids and labels must be unique within their row. Use lowercase ids starting with a letter, then letters, digits, hyphens or underscores (64 characters maximum; avoid `constructor` and `prototype`).

## Build the overview

Use the four combinations just proposed, not a fixed skill list. Recommend the best fit by option id; the tool marks recommendations itself. Higher priorities appear first after their parent. Keep the strategy row. Omit other rows that are irrelevant, already settled or have fewer than two valid choices. Retain explicit instructions, paths and targets.

| Row | Priority | Meaning |
| --- | ---: | --- |
| `strategy` | 100 | Map `s1`–`s4` to proposals 1–4 in order. Recommend `s1`. |
| `delivery` | 90 | Form of the requested artifact, not an extra deliverable. |
| `persistence` | 80 | Where to deliver the artifact. Use the suggested mode from [Persistence](persistence.md). |
| `provider` | 110 | Only for `external`. Use the services below, adding a named service if needed. Recommend only a justified default; otherwise leave this required row unanswered. |
| `depth` | 70 | Optional level of detail. No answer means no preference. |
| `autonomy` | 60 | Where to pause, never permission to act. Offer only choices within the original request. |

**Destinations.** Without an artifact, omit both destination rows. With an explicit mode, omit the mode row. For explicit `external` without a provider, ask for the provider without a `when` condition; for `external:jira`, for example, omit both rows.

When the destination is open:

- If all four suggestions match (including provider), use the shared pair below. Changing strategy keeps edits to shared rows.
- If suggestions differ, **replace** that pair with four pairs. For each strategy `sN`, give `p_sN` its own mode recommendation and `"when": {"decision":"strategy","equals":"sN"}`. Gate `provider_sN` with `"when": {"decision":"p_sN","equals":"external"}`. Substitute the actual id, e.g. `p_s2`, and distinguish both labels, e.g. “Persistence · 2” and “Provider · 2”. Switching strategies discards the hidden branch's edits; returning restores its defaults.

## Read the result

Only `accepted` selects work. Match `answers.strategy` to the original proposal and read the visible option ids, not menu numbers. Combine explicit values with the active destination answers only. For explicit `external`, use `answers.provider` if the provider was open. For example, `s2` with `p_s2: external` and `provider_s2: gitlab` means `external:gitlab`, **draft only**. Never reuse a hidden provider. Reject missing required answers or unexpected ids. For `unsupported`, use [one text reply](../SKILL.md#text-one-reply) with the same proposals. For any other non-acceptance, stop.

## Example: compare ways to prepare a migration

All four options suggest a private local artifact. This example assumes the team uses Jira; adapt the choices and recommendations to the task.

```json
{
  "title": "How should we prepare the migration?",
  "decisions": [
    {
      "id": "strategy", "label": "Strategy", "priority": 100, "recommended": "s1",
      "options": [
        {"id": "s1", "label": "Map risks (systems + resilience)"},
        {"id": "s2", "label": "Narrow scope (convergence)"},
        {"id": "s3", "label": "Compare alternatives (divergence)"},
        {"id": "s4", "label": "Draft directly (no skills)"}
      ]
    },
    {
      "id": "delivery", "label": "Deliverable", "priority": 90, "recommended": "plan",
      "options": [{"id": "plan", "label": "Plan"}, {"id": "checklist", "label": "Checklist"}]
    },
    {
      "id": "persistence", "label": "Persistence", "priority": 80, "recommended": "local",
      "options": [
        {"id": "chat", "label": "Chat"},
        {"id": "ephemeral", "label": "Temporary file"},
        {"id": "local", "label": "Local"},
        {"id": "repo", "label": "Repository"},
        {"id": "external", "label": "External"}
      ]
    },
    {
      "id": "provider", "label": "Provider", "priority": 110, "recommended": "jira",
      "when": {"decision": "persistence", "equals": "external"},
      "options": [
        {"id": "jira", "label": "Jira"},
        {"id": "gitlab", "label": "GitLab"},
        {"id": "confluence", "label": "Confluence"},
        {"id": "openproject", "label": "OpenProject"}
      ]
    },
    {
      "id": "depth", "label": "Depth", "priority": 70, "recommended": "detailed", "required": false,
      "options": [{"id": "brief", "label": "Brief"}, {"id": "detailed", "label": "Detailed"}]
    },
    {
      "id": "autonomy", "label": "Autonomy", "priority": 60, "recommended": "plan-only",
      "options": [{"id": "plan-only", "label": "Plan only"}, {"id": "ask", "label": "Ask before each step"}]
    }
  ]
}
```
