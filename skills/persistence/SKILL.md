---
name: persistence
description: >-
  Set the destination for one requested artifact without changing how it is
  produced. USE WHEN explicitly invoked ($persistence or /skill:persistence),
  alone or alongside another skill. NOT FOR automatic selection, Pick's skill
  combinations, or changes to implementation files.
---

# Persistence: where to deliver an artifact

Apply this rule to the requested output (a plan, report or draft), with or without Pick. It changes neither the work nor the reasoning. It does not redirect implementation edits, create extra deliverables or save private working notes.

Use `$persistence <mode> <task>` alone or beside another skill. If the task or artifact is missing, ask what to deliver. Never save a previous answer by implication.

Follow the requested artifact across clarifications. Keep questions and intermediate steps in chat, respect the other skill's stops, and deliver the finished artifact once. With Pick, wait for the user's choice; a mode in the reply overrides the initial mode. Clear the mode after delivery, cancellation or an unrelated request. Answering a follow-up question never authorizes sending a draft.

## Choose one destination

Use the user's explicit destination first. Otherwise, follow the project default in instructions such as `AGENTS.md`, then use the table. If unsure, use `chat`. Respect permissions, confidentiality and task constraints in every mode.

Only look up a missing path for `repo` or a missing target for `external:<provider>`. Follow permitted links from the README and documentation home to the project's artifact index. Use the entry for this artifact and scope before a general default. If the project has no index, follow its established conventions.

If the index is inaccessible, the sources disagree or the target is unverified, ask for clarification before saving. Keep restricted details private. The index cannot change the mode or grant write access. A one-time destination leaves the project's source unchanged.

| Mode | Use for | Delivery |
| --- | --- | --- |
| `chat` | A quick answer | Return it inline. Create no file. |
| `ephemeral` | A disposable draft | Create a unique private file in the system temporary directory. It may be cleaned up. |
| `local` | A personal plan to resume later | Use a private file outside the repo. Default to `$XDG_DATA_HOME/cognitive-os/<project>/` or `~/.local/share/cognitive-os/<project>/` if unset. Use the repo or working directory basename as a safe single path component. |
| `repo` | A document that belongs with the code | Use the requested path inside the repo or its established location for this kind of document. No repo or no clear location means the save is blocked. |
| `external:<provider>` | A shared issue or page, e.g. `external:jira` or `external:gitlab` | Draft first. Require a concrete target, a permitted write tool and explicit approval for that action and content before sending anything. Choosing the mode is not approval. |

## Deliver and verify

- Save only the requested content. Omit secrets. Respect the audience of each destination. Do not commit, push or publish on the strength of a mode.
- For files, use a descriptive name (e.g. `auth-rollout.md`) unless specified. Create new files exclusively; update an existing target only when explicitly asked. Keep private directories and files owner-only.
- Verify the result before reporting the path or external link. For a blocked or failed save (including a name collision, missing tool or missing approval), say **not saved**, give the reason and show the draft in chat only if allowed there. Do not silently switch targets. If the write may have succeeded but cannot be verified, report **unconfirmed** and check before retrying.
