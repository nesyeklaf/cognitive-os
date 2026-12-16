# cognitive-os

Cognitive OS gives Pi, Claude Code, Codex, and Antigravity 29 Markdown skills you can call by name. Each call adds one set of instructions to the model's context. Copy or symlink the skill folders into your agent's skill directory. There's no daemon or automatic router.

## How to use them together

Skip skills for a one-line fix. For a harder task, choose a skill for the mistake you want to avoid. Without specific instructions, coding models tend to add unnecessary wrappers, try several fixes at once, test only against mocks, or propose overly cautious changes. They can also write long process documents and review notes that leave out the context.

If you're unsure which skills fit, ask [pick](skills/pick/SKILL.md). It suggests four approaches, each with 0 to 4 skills and a destination. Once you choose, it combines the instructions into one plan and resolves conflicts before starting.

## When two skills look similar

| Decision | How to choose |
|---|---|
| Next decision | [lifecycle](skills/lifecycle/SKILL.md) identifies the decision. [agile](skills/agile/SKILL.md) helps you decide how much to promise before feedback. [work-item](skills/work-item/SKILL.md) turns a specific outcome into a ticket. |
| Destination | `$lifecycle setup` proposes where the project should keep each kind of document. [persistence](skills/persistence/SKILL.md) chooses where to deliver one output. |
| Understanding a change | Use [archaeology](skills/archaeology/SKILL.md) for a repository, [unpack](skills/unpack/SKILL.md) for one change and [systems](skills/systems/SKILL.md) for its effects elsewhere. |
| Scope and alternatives | Use [divergence](skills/divergence/SKILL.md) for 3 to 4, [move-37](skills/move-37/SKILL.md) for one unconventional option and [convergence](skills/convergence/SKILL.md) to narrow the scope. |
| Prompt quality or ambition | [be-ambitious](skills/be-ambitious/SKILL.md) asks for better methods at the same scope. [be-delusional](skills/be-delusional/SKILL.md) raises the target. [be-superintelligent](skills/be-superintelligent/SKILL.md) asks what would have to change to finish in a thirtieth of the time. |
| Failure response | [resilience](skills/resilience/SKILL.md) helps contain a live incident. [debug](skills/debug/SKILL.md) isolates the cause. After recovery, [postmortem](skills/postmortem/SKILL.md) helps prevent a repeat. |
| Evidence | [ground](skills/ground/SKILL.md) checks sources, [stress-test](skills/stress-test/SKILL.md) checks reasoning and [prove](skills/prove/SKILL.md) tests behavior. |
| Review focus | [review](skills/review/SKILL.md) checks the requirements. [threat-model](skills/threat-model/SKILL.md) looks for ways to exploit the change. |
| Finishing or pausing | [elephant](skills/elephant/SKILL.md) runs authorized work now. [handoff](skills/handoff/SKILL.md) records how to resume it later. |
| Writing | [unpack](skills/unpack/SKILL.md) explains a change. [rfd](skills/rfd/SKILL.md) records a decision. [unslop](skills/unslop/SKILL.md) edits the prose. |
| Agent instructions | [unhobble](skills/unhobble/SKILL.md) proposes edits without applying them. [earn-your-tokens](skills/earn-your-tokens/SKILL.md) can also automate rules or test their effect. |

## Skills

### Reasoning

Use one or two of these for a hard decision. During planning or review, each returns a summary under 350 words. When editing files, the agent applies the rules first and adds a brief note. When combining `systems` with another skill, list `systems` first. That sets the boundaries before the agent combines the checks without repeating sections.

| Skill | Use when | Output |
|---|---|---|
| [systems](skills/systems/SKILL.md) | A local fix could affect its parent system or shift work to operations | A map of component boundaries, feedback loops, new work for operators and a fix that addresses the cause |
| [subtract](skills/subtract/SKILL.md) | You need a simpler service, command line, wrapper or interface to an upstream API | A table of what to delete or keep, a design using native tools and a list of what to leave out |
| [stress-test](skills/stress-test/SKILL.md) | A proposal rests on an unstated assumption, people agree too readily or a metric rewards the wrong behavior | The aim of the debate, hidden assumptions, fallacies, the strongest objection and a test that could disprove the claim |
| [prove](skills/prove/SKILL.md) | Tests pass but you still doubt production behavior | Gaps in coverage, rules that must hold, a protocol test and a deliberate fault the test must catch |
| [resilience](skills/resilience/SKILL.md) | You plan a risky database migration, webhook or other external integration, or need to contain a priority 1 incident | Who controls what, likely failures, steps to introduce a change before retiring the old version and a numeric threshold for rollback |

### Investigation, debugging, and security

| Skill | Use when | Output |
|---|---|---|
| [archaeology](skills/archaeology/SKILL.md) | You need to change or delete unfamiliar code | Entry points, who owns state, verified build and test commands, workarounds to preserve and a safe place to start |
| [ground](skills/ground/SKILL.md) | You need to verify a command-line flag, library behavior, specification or version | Observed facts with sources, inferences and claims still to verify |
| [debug](skills/debug/SKILL.md) | A test, build or running program fails or a bug returns | A minimal reproduction, explanations ruled out, the cause at `file:line` and a test for recurrence |
| [threat-model](skills/threat-model/SKILL.md) | You need to check authentication, access between tenants, untrusted inputs, webhooks, secrets or tool permissions | Trust boundaries, ways to exploit them ranked by severity and specific controls that deny access on failure |
| [postmortem](skills/postmortem/SKILL.md) | You have recovered from an incident, failed rollout or broken session | Impact, a timeline in UTC, contributing conditions and 3 to 5 concrete changes to prevent a repeat |

### Scoping, delivery, review, and clarity

| Skill | Use when | Output |
|---|---|---|
| [agile](skills/agile/SKILL.md) | You may be planning too far ahead, starting too much or leaving a critical dependency too late | What to prepare, start or defer and when to reconsider. [Practices and examples](skills/agile/references/practices.md) |
| [lifecycle](skills/lifecycle/SKILL.md) | You need to distinguish the state of a product, a change and the current task | Evidence for the next decision and reasons to act sooner or wait, if warranted. Ask for the full map of 14 decisions or [help finding and indexing project documents](skills/lifecycle/references/artifacts.md). |
| [pick](skills/pick/SKILL.md) | Several skills could fit | Four approaches, each with a destination and up to four skills in order, then one set of instructions for the chosen approach |
| [persistence](skills/persistence/SKILL.md) | You want to choose where a result goes | A delivery mode that takes no skill slot in Pick and adds no reasoning step |
| [divergence](skills/divergence/SKILL.md) | The proposed solution rules out other approaches too early | 3 to 4 distinct options, each with the assumption it challenges, its biggest risk and the cheapest test, ready for convergence |
| [convergence](skills/convergence/SKILL.md) | A broad request leaves the actual task unclear | Possible interpretations, what to reuse, what you can do without building anything, the smallest change and a five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | You want to complete an authorized task in one session | A plan, an independent Goldfish plan check, implementation, verification, independent review when needed and a report |
| [handoff](skills/handoff/SKILL.md) | You need to pause, shorten the session history or transfer work | Verified Git state, approaches ruled out, what remains unverified and the next command to run |
| [review](skills/review/SKILL.md) | You need an independent check of a diff, merge request, pull request, commit range or document | A read-only verdict of pass, request changes or block, with commands run, findings that explain the context and gaps in verification |
| [work-item](skills/work-item/SKILL.md) | You need to split or draft an initiative, epic, story, bug or task | A ticket with Gherkin examples of expected behavior and explicit limits on scope |
| [rfd](skills/rfd/SKILL.md) | You need to draft, update or validate a Request for Discussion | A numbered Markdown file with YAML metadata, optional sections 5 and 6 and a check with `validate-rfd.mjs` |
| [unpack](skills/unpack/SKILL.md) | A review assumes local knowledge, terms conflict or different readers need different details | An explanation of how the change works, a table resolving ambiguous terms and separate updates for engineers, executives and customers |
| [unslop](skills/unslop/SKILL.md) | You want to remove formulaic English or German from documentation, code comments or emails | Revised text checked against 49 rules |

### Prompt rewrites and agent audits

These six skills adapt Dan McAteer's [DannyMac180/skills](https://github.com/DannyMac180/skills) under the MIT License. See [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

| Skill | Use when | Output |
|---|---|---|
| [move-37](skills/move-37/SKILL.md) | You want one unconventional alternative | One proposal that beats the baseline after a search in five directions. The agent waits for your choice. |
| [be-ambitious](skills/be-ambitious/SKILL.md) | You need better evidence or technique without more scope | A rewritten prompt with expert methods, original sources and an independent check |
| [be-delusional](skills/be-delusional/SKILL.md) | A small improvement falls short | A rewritten prompt with the current limit, a target 10 to 100 times the baseline, what must stay true and how to verify the result |
| [be-superintelligent](skills/be-superintelligent/SKILL.md) | You want to challenge a slow schedule, backlog or technical limit | A Kairos triage card or a prompt for an improvement by a factor of 10 to 100. The full version leaves the method open, sets kill criteria and logs results in `IMPOSSIBLE.md` |
| [earn-your-tokens](skills/earn-your-tokens/SKILL.md) | You need to know which project rules help an agent | A three-part audit with DELETE, PUSH-DOWN, DEMOTE or KEEP decisions, or automated checks and 9 blinded trials that vary the instructions |
| [unhobble](skills/unhobble/SKILL.md) | You suspect stale workarounds or contradictions in an agent loop, tools, prompts, `AGENTS.md` or skills | A read-only report with location, source, confidence and a proposed diff. The agent loads only the relevant catalogs. |

## Usage

Call any skill explicitly by name:

```text
$agile We have 15 epics. Which stories need detail before next week's customer trial?
$agile Support requests keep interrupting our sprints. Would Kanban help?
$lifecycle The pilot is live but we have no usage data. Should we expand it?
$lifecycle setup Propose an artifact index for this repository. We share a decisions repo.
$lifecycle Where do we keep the product vision and file a new RFD?
$pick we need to rebuild webhook retries in our relay because events are getting dropped
$archaeology map the auth and retry path in this service before we touch it
$divergence how should we handle async webhook retries without adding another queue?
$convergence I want to build an HTTP gateway in front of our mail relay
$debug isolate why the webhook worker drops retries under load
$threat-model review the new multi-tenant token endpoint before merge
$review check this commit range against the ticket and repo rules
$handoff summarize exact branch state and dead ends before I compact
$unslop clean up README.md without dropping facts
```

### Where project artifacts belong

Each project decides where it keeps its product vision, requirements, decisions, work items and operating instructions. Keep one [artifact index](skills/lifecycle/references/artifacts.md) per repository. Link to it from the README and the documentation home if you use one. Anyone with access can follow the links without installing a skill.

Use `$lifecycle` to find an artifact or decide which one you need. Run `$lifecycle setup` to preview the index and its links. The skill needs separate approval to apply local edits. It can only draft changes to external pages.

Each skill can read the index directly or work without it. For example, suppose a team keeps decisions in a shared repository under `rfds/sail/` and tracks work in Jira project SAIL.

- `$rfd` checks the rules in the shared repository before numbering a Request for Discussion.
- `$work-item` checks which project and parent issue apply to a new ticket.
- `$persistence local` saves a private draft without changing where the team keeps the original.

### Where to deliver one output

Invoke [persistence](skills/persistence/SKILL.md) explicitly to set the destination for one output. Use `chat` for an inline answer, `ephemeral` for a temporary file or `local` for a private file you want to keep. Use `repo` for a project document or `external:<provider>` to draft content for a service. External writes still require explicit approval.

```text
$persistence local Create an implementation plan for sign-in.
$convergence $persistence repo Plan the migration in docs/migration.md.
$divergence $persistence external:jira Compare rollout strategies.
$pick $persistence repo Plan the rollout.
```

The mode applies to this output, even if the agent asks follow-up questions. It expires when the task ends. Each `$pick` option suggests a mode without using a skill slot. If you specify a mode, all four options use it.

`$pick` starts in chat with [a recommendation](skills/pick/references/decisions.md#example-compare-ways-to-prepare-a-migration) and three alternatives. It lists the skills, focus, destination and initial settings, and explains why they fit. It distinguishes fixed requirements from unanswered choices.

In Pi, [ask-decisions](https://github.com/nesyeklaf/ask-decisions) opens one dialog. Choose option 1, 2, 3 or 4 as shown in chat, adjust the settings and confirm. In older versions, open Edit Strategy first.

Claude Code and Antigravity use text. Other clients use the dialog only if the host confirms support for interactive forms or the dialog has already worked in that runtime. If the tool is missing or returns `unsupported`, `$pick` asks for a text reply without repeating the proposals. Cancelling stops the task.

In text mode, you see all four proposals and any open settings together. Reply with a number to accept that option and its suggested settings. In the last example, `2` keeps `repo`, while `2 local` changes only the destination. If depth is open, you can set it in the same reply with `2, local, brief`.

## Installation

Use the Agent Skills command:

```bash
npx skills add nesyeklaf/cognitive-os
```

Install `persistence` to call it directly. You can install `pick` on its own. Its bundled [delivery rules](skills/pick/references/persistence.md) match the body of `persistence/SKILL.md`.

To install by hand, clone the repository and symlink each skill folder into `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `~/.gemini/config/skills/`:

```bash
git clone https://github.com/nesyeklaf/cognitive-os.git
for s in cognitive-os/skills/*; do
  ln -sfn "$(realpath "$s")" "$HOME/.agents/skills/$(basename "$s")"
done
```

## Improving the skills

The [review](docs/review.md) explains what to preserve and where instructions conflict. The [evidence](docs/evidence.md) separates local checks from published research. For proposed changes, follow the [implementation plan](docs/implementation-plan.md) and [cases for all 29 skills](docs/skill-cases.md).

## License

The [MIT License](LICENSE) covers the original skills and documentation. Dan McAteer's [MIT License](THIRD_PARTY_LICENSES.md) covers the skills adapted from [DannyMac180/skills](https://github.com/DannyMac180/skills).
