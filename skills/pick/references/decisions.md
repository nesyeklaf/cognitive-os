# Decision dialog

Prepare the choices first. Call `ask_decisions` once, only after the user can see the recommendation and alternatives in chat. The tool handles edits, conditional rows and final confirmation. Use the user's language for the title and labels. Keep them short, on one line, free of secrets and at most 120 characters long. Decision IDs and labels must each be unique **even across hidden branches**; option IDs and labels must be unique within their row. Use lowercase IDs that start with a letter, followed by letters, digits, hyphens or underscores. IDs may have at most 64 characters. Avoid `constructor` and `prototype`.

## Match the chat numbers

Check the active tool's input schema, not its name or installed version. Include one short instruction in the chat message:

- If the schema lists `primary`, pass `"primary": {"decision":"strategy","language":"de"}` at the top level for German, otherwise use `"en"`. Keep strategy required and unconditional. For example: "Wähle direkt im Dialog Vorschlag 1, 2, 3 oder 4 und bestätige mit „Auswahl übernehmen“." Selecting a row moves ● without confirming. The recommendation stays marked.
- If the field is absent or the schema is unavailable, omit `primary`. Use the actual strategy label in the instructions, for example "Öffne „Edit Vorgehen“, wähle den Vorschlag und bestätige mit „Accept all“." Do not probe or retry.

## Build the overview

Use the same short, distinct option names as in chat. Keep skills and explanations in chat only. Set `recommended` by option id to match the displayed suggestion; omit it for unanswered rows. Do not add menu numbers, stars or recommendation suffixes to labels. Higher priorities appear first after their parent. Keep the strategy row. Omit other rows that are irrelevant, already settled or have fewer than two valid choices. Retain explicit instructions, paths and targets.

| Row | Priority | Meaning |
| --- | ---: | --- |
| `strategy` | 100 | Map `s1` through `s4` to proposals 1 through 4 in order. Recommend `s1`. |
| `delivery` | 90 | Form of the requested artifact, not an extra deliverable. |
| `persistence` | 80 | Where to deliver the artifact. Use the suggested mode from [Persistence](persistence.md). |
| `provider` | 110 | Only for `external`. Use the services below, adding a named service if needed. Recommend only a justified default; otherwise leave this required row unanswered. |
| `depth` | 70 | Optional level of detail. No answer means no preference. |
| `autonomy` | 60 | Where to pause, never permission to act. Offer only choices within the original request. |

**Destinations.** Without an artifact, omit both destination rows. With an explicit mode, omit the mode row. For explicit `external` without a provider, ask for the provider without a `when` condition; for `external:jira`, for example, omit both rows.

When the destination is open:

- If all four suggestions match, including the provider, use the shared pair below. Changing strategy keeps edits to shared rows.
- If suggestions differ, **replace** that pair with four pairs. For each strategy `sN`, give `p_sN` its own mode recommendation and `"when": {"decision":"strategy","equals":"sN"}`. Gate `provider_sN` with `"when": {"decision":"p_sN","equals":"external"}`. Substitute the actual id, such as `p_s2`, and distinguish both labels, for example "Persistence · 2" and "Provider · 2". Switching strategies discards the hidden branch's edits; returning restores its defaults.

## Read the result

Only `accepted` selects work. Match `answers.strategy` to the original proposal and read the visible option IDs, not menu numbers. Combine explicit values with the active destination answers only. For explicit `external`, use `answers.provider` if the provider was open. For example, `s2` with `p_s2: external` and `provider_s2: gitlab` means `external:gitlab`, **draft only**. Never reuse a hidden provider. Reject missing required answers or unexpected ids. For `unsupported`, use [one text reply](../SKILL.md#text-one-reply) with the same proposals. For any other non-acceptance, stop.

## Example: compare ways to prepare a migration

All four options suggest a private local artifact. The team uses Jira, but that provider stays hidden until the user selects External.

**Show in chat first:**

**1. My recommendation**

| Decision | Value |
| --- | --- |
| Strategy | Map risks |
| Skills | `systems`, then `resilience` |
| Focus | Identify dependencies and decide when to roll back |
| Deliverable | Plan |
| Destination | Local (private file) |
| Depth | Detailed |
| Stop | Plan only |

**Why:** Mapping dependencies takes longer than drafting directly, but shows where a failed migration could interrupt other services.

2. Narrow scope · `convergence` · Local. Pick the smallest first move without mapping every dependency.
3. Compare alternatives · `divergence` · Local. Explore different migration paths before choosing one.
4. Draft directly · no skills · Local. Get a first draft quickly without a separate risk review.

Select proposal 1, 2, 3 or 4 directly, then choose **Confirm selection**.

Then open the dialog with these settings:

```json
{
  "title": "How should we prepare the migration?",
  "primary": {"decision": "strategy", "language": "en"},
  "decisions": [
    {
      "id": "strategy", "label": "Strategy", "priority": 100, "recommended": "s1",
      "options": [
        {"id": "s1", "label": "Map risks"},
        {"id": "s2", "label": "Narrow scope"},
        {"id": "s3", "label": "Compare alternatives"},
        {"id": "s4", "label": "Draft directly"}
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
