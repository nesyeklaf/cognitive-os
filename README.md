# cognitive-os

This repository contains 29 Markdown skills for Pi, Claude Code, Codex, and Antigravity. On neutral prompts, coding models default to overbuilding, speculative wrappers, shotgun debugging, mock-only tests, verbose process docs, cryptic review notes, and cautious patches. Invoking a skill loads one explicit rule set into the context.

There is no daemon or automatic router. Copy or symlink the Markdown files into your agent's skill directory and call them by name.

## How to use them together

Use skills selectively and skip all of them for a one-line fix. If you need to locate the next decision before choosing a task, use [lifecycle](skills/lifecycle/SKILL.md). Use [agile](skills/agile/SKILL.md) to decide how much to prepare or promise before you get feedback. If you are unsure which combination fits, start with [pick](skills/pick/SKILL.md) to compare four tailored combinations (0 to 4 skills each) and compile multi-skill picks into one conflict-free contract before running.

1. **Map or scope before editing.** Run [archaeology](skills/archaeology/SKILL.md) to map an unfamiliar repo, [ground](skills/ground/SKILL.md) to verify specs or versions against primary sources, [divergence](skills/divergence/SKILL.md) to open orthogonal options when the framing is narrow, and [convergence](skills/convergence/SKILL.md) to cut to a five-line Minimum Contract before editing.
2. **Apply one or two reasoning skills on hard decisions.** The five core reasoning skills each target one failure mode: system feedback loops ([systems](skills/systems/SKILL.md)), code bloat ([subtract](skills/subtract/SKILL.md)), weak logic ([stress-test](skills/stress-test/SKILL.md)), weak tests ([prove](skills/prove/SKILL.md)), and operational risk ([resilience](skills/resilience/SKILL.md)).
3. **Deliver, debug, verify, and transfer.** Use [work-item](skills/work-item/SKILL.md) for tickets, [elephant](skills/elephant/SKILL.md) for single-session delivery, [debug](skills/debug/SKILL.md) for root-cause bug isolation, [review](skills/review/SKILL.md) for read-only diff verification, [threat-model](skills/threat-model/SKILL.md) for adversarial security checks, [handoff](skills/handoff/SKILL.md) for pausing unfinished work, [postmortem](skills/postmortem/SKILL.md) for learning from failures, [rfd](skills/rfd/SKILL.md) for technical decisions, [unpack](skills/unpack/SKILL.md) for zero-context technical walkthroughs and terminology/audience clarity, and [unslop](skills/unslop/SKILL.md) for English or German prose cleanup.
4. **Raise the bar or audit agent setups.** Six MIT-licensed skills imported or adapted from [DannyMac180/skills](https://github.com/DannyMac180/skills) rewrite timid prompts for depth or scale (`move-37`, `be-ambitious`, `be-delusional`, `be-superintelligent`), prune governance and agent prose (`earn-your-tokens`), and audit stale agent loops or prompts (`unhobble`).

## When two skills look similar

| Pair or group | Use the first when | Use the others when |
|---|---|---|
| `lifecycle setup` vs. `persistence` | Agreeing where this project maintains each kind of artifact | `persistence` chooses delivery for one output |
| `agile` vs. `lifecycle` vs. `work-item` | Deciding which work merits detail now and which can wait | `lifecycle` identifies the next decision. `work-item` helps split, draft or check a specific ticket |
| `lifecycle` vs. `pick` vs. `elephant` | Identifying which product or software decision matters next and why | `pick` helps choose how to tackle a task; `elephant` plans and executes authorized work |
| `archaeology` vs. `unpack` vs. `systems` | Mapping an unfamiliar repo and Chesterton's Fences before editing | `unpack` explains a specific diff, rectifies terms, or calibrates updates; `systems` traces feedback loops and spillover of a proposed change |
| `divergence` vs. `move-37` | Exploring 3 to 4 orthogonal directions before converging | `move-37` hunts one unconventional breakthrough move past consensus |
| `be-ambitious` vs. `be-delusional` vs. `be-superintelligent` | Deepening craft and raw primary sources without expanding scope | `be-delusional` pushes one task 10x to 100x with a hard invariant; `be-superintelligent` runs divide-by-30 constraint triage (fast Kairos card or full upgrade + `IMPOSSIBLE.md`) |
| `debug` vs. `resilience` vs. `postmortem` | Isolating the root cause of a bug and adding a regression test | `resilience` contains a live P1 incident or plans rollback triggers; `postmortem` turns a past failure into systemic fixes |
| `review` vs. `threat-model` vs. `prove` | Read-only pass, request changes, or block verdict on a diff or MR | `threat-model` traces adversarial security exploit paths; `prove` designs automated test oracles and live wire rigs |
| `ground` vs. `stress-test` | Verifying flags, APIs, versions, or specs against primary sources | `stress-test` audits logical fallacies, hidden premises, and Goodhart metrics |
| `elephant` vs. `handoff` | Driving an authorized task to completion in one session | `handoff` pauses unfinished work cleanly across sessions, compaction, or teammates |
| `unpack` vs. `rfd` vs. `unslop` | Explaining a diff, unifying domain terms, or calibrating multi-audience updates | `rfd` writes and validates a numbered RFD file; `unslop` removes AI writing tells from prose |
| `unhobble` vs. `earn-your-tokens` | Read-only static audit of agent loop code, prompts, or `AGENTS.md` plus proposed diff | `earn-your-tokens` runs fast Eudaimonia governance audits (`DELETE`/`PUSH-DOWN`) or enforces rules in code with a 9-replicate blinded ablation |

## Skills

### Reasoning

| Skill | Invoke when | Output |
|---|---|---|
| [systems](skills/systems/SKILL.md) | A local fix could create feedback loops, cross a parent boundary, or push work onto ops | Holon boundary map, feedback loops, ops spillover, and structural fix |
| [subtract](skills/subtract/SKILL.md) | Designing, pruning, or adapting services, CLIs, wrappers, or upstream API specs | Wu Wei delete or keep table, flat native design, and explicit non-goals (Ma) |
| [stress-test](skills/stress-test/SKILL.md) | An RFD, metric, or debate hides weak premises, sycophancy, or Goodhart gaming | Elenchus debate mode, named fallacies, steelman, and falsification gate |
| [prove](skills/prove/SKILL.md) | CI is green yet fails to prove production behavior | Pramana blind spots, behavioral laws, live wire rig, and mutation probe |
| [resilience](skills/resilience/SKILL.md) | Planning risky DB migrations, webhooks, external side effects, or live P1 containment | Stoa control split, pre-mortem, expand-contract steps, and abort trigger |

### Investigation, debugging, and security

| Skill | Invoke when | Output |
|---|---|---|
| [archaeology](skills/archaeology/SKILL.md) | Entering an unfamiliar repo or checking legacy code before changing or deleting it | Entrypoints, state ownership, verified build/test commands, Chesterton's Fences, and safe entry point |
| [ground](skills/ground/SKILL.md) | Checking CLI flags, library behavior, RFCs, or version claims before acting | Grounded answer split into observed (with provenance), inferred, and unverified claims |
| [debug](skills/debug/SKILL.md) | Isolating a failing test, runtime error, regression, or broken build | Minimal reproduction, ruled-out hypotheses, root cause at `file:line`, and regression proof |
| [threat-model](skills/threat-model/SKILL.md) | Reviewing auth flows, tenant isolation, untrusted inputs, webhooks, secrets, or tool permissions | Trust boundaries, severity-ordered concrete exploit paths, and mechanical fail-closed fixes |
| [postmortem](skills/postmortem/SKILL.md) | Reviewing a production incident, failed rollout, or broken session after recovery | Impact summary, UTC timeline, contributing system conditions, and 3 to 5 mechanical follow-ups |

### Scoping, delivery, review, and clarity

| Skill | Invoke when | Output |
|---|---|---|
| [agile](skills/agile/SKILL.md) | You may be planning too far ahead, starting too much or leaving a critical dependency too late | Advice on what to prepare, start or defer and when to reconsider. [Practices and examples](skills/agile/references/practices.md) |
| [lifecycle](skills/lifecycle/SKILL.md) | You need to distinguish where the product, a change and the current task stand | Evidence, a challenge to premature action or needless delay when warranted, and the next decision; full 14-decision map on request. [Artifact lookup and setup](skills/lifecycle/references/artifacts.md) for a project-owned index |
| [pick](skills/pick/SKILL.md) | You are unsure which skill or combination fits a task | Four combinations (0 to 4 skills each), a suggested destination per option, and one unified execution contract |
| [persistence](skills/persistence/SKILL.md) | You want to choose where an artifact goes, with or without another skill | A delivery mode, never a reasoning step or a slot in Pick |
| [divergence](skills/divergence/SKILL.md) | The initial framing is too narrow and you want distinct options before locking scope | 3 to 4 orthogonal directions with broken assumptions, sharpest risks, cheapest tests, and a handoff to convergence |
| [convergence](skills/convergence/SKILL.md) | A prompt is vague or sprawling, or you want the least-work move before building | Competing task readings, reuse or patch check, Floor 0 and Floor 1, and a five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | Running a task end to end in one session with fresh checks | Plan, Goldfish check, build, verification with optional independent review, and final report |
| [handoff](skills/handoff/SKILL.md) | Pausing unfinished work before compaction, shift end, or passing to another agent | Verified git state, dead ends ruled out, verified versus unverified work, and exact next command |
| [review](skills/review/SKILL.md) | Independently verifying a diff, MR/PR, commit range, or document | Read-only pass, request changes, or block verdict, commands run, zero-context findings, and unverified gaps |
| [work-item](skills/work-item/SKILL.md) | Splitting or drafting initiatives, epics, stories, bugs, or tasks | Reviewable ticket with Gherkin behavior examples and explicit boundaries |
| [rfd](skills/rfd/SKILL.md) | Drafting, updating, or validating a Request for Discussion | Numbered Markdown RFD with YAML frontmatter, optional Sections 5 and 6, and `validate-rfd.mjs` |
| [unpack](skills/unpack/SKILL.md) | A review, diff, or dense reply assumes local context, terms conflict, or updates need Eng/Exec/Customer calibration | Zero-context walkthrough, canonical terms table (Zhengming), altitude-split updates, and human causal model |
| [unslop](skills/unslop/SKILL.md) | Cleaning English or German AI tells from docs, RFDs, READMEs, code comments, or emails | Rewritten text checked against 49 atomic rules |

### Prompt escalation and agent audits

Imported or adapted from Dan McAteer's [DannyMac180/skills](https://github.com/DannyMac180/skills) under the MIT License; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

| Skill | Invoke when | Output |
|---|---|---|
| [move-37](skills/move-37/SKILL.md) | You want one unconventional option beyond obvious answers | Five-axis search that picks one grounded proposal over the baseline, then stops for choice |
| [be-ambitious](skills/be-ambitious/SKILL.md) | A prompt needs deeper craft and rawer sources rather than more scope | Expert additions, raw sources, an external check, and a deeper rewritten prompt |
| [be-delusional](skills/be-delusional/SKILL.md) | A task stays stuck at safe incremental improvements | Tame ceiling, 10x to 100x escalation with a hard invariant and proof bar, and a rewritten prompt |
| [be-superintelligent](skills/be-superintelligent/SKILL.md) | Challenging a slow roadmap, backlog, or technical ceiling | Compact Kairos divide-by-30 triage card or full 10x to 100x play with kill criteria, unscripted prompt, and `IMPOSSIBLE.md` log |
| [earn-your-tokens](skills/earn-your-tokens/SKILL.md) | Auditing repo governance bureaucracy or proving which agent-facing prose earns its context window | Fast 3-block Eudaimonia governance audit (`DELETE`/`PUSH-DOWN`/`DEMOTE`/`KEEP`) or full code enforcement and 9-replicate blinded ablation |
| [unhobble](skills/unhobble/SKILL.md) | Auditing agent loop code, tools, prompts, `AGENTS.md`, or skills for stale workarounds and contradictions | Read-only static audit report with `file:line`, provenance, and confidence plus a proposed diff (loads only matching harness or prompt catalogs) |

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

The five reasoning skills change format by phase. During planning or review, they output a short summary under 350 words. When editing files, they apply their rules directly in the files first and add a brief note. If you combine skills and include `systems`, list it first so the output merges both sets of checks without repeating sections.

### Where project artifacts belong

Each project decides where it keeps its product vision, requirements, decisions, work items and operating instructions. Keep one [artifact index](skills/lifecycle/references/artifacts.md) per repository. Link to it from the README and the documentation home if you use one. Anyone with access can follow the links without installing a skill.

Use `$lifecycle` to find an artifact or decide which one you need. Run `$lifecycle setup` to preview the index and its links. The skill needs separate approval to apply local edits. It can only draft changes to external pages.

Each skill can read the index directly. For example, suppose a team keeps decisions in a shared repository under `rfds/sail/` and tracks work in Jira project SAIL.

- `$rfd` checks the rules in the shared repository before numbering a Request for Discussion.
- `$work-item` checks which project and parent issue apply to a new ticket.
- `$persistence local` saves a private draft without changing where the team keeps the original.

Each skill also works without an index.

### Where to deliver one output

Invoke [persistence](skills/persistence/SKILL.md) explicitly to set the destination for one output. Use `chat` for an inline answer, `ephemeral` for a temporary file or `local` for a private file you want to keep. Use `repo` for a project document or `external:<provider>` to draft content for a service. External writes still require explicit approval.

```text
$persistence local Create an implementation plan for sign-in.
$convergence $persistence repo Plan the migration in docs/migration.md.
$divergence $persistence external:jira Compare rollout strategies.
$pick $persistence repo Plan the rollout.
```

The mode stays with the requested artifact through clarifying questions, not future tasks. Each `$pick` option suggests a mode without using a skill slot. An explicit mode applies to all four options.

`$pick` shows [its recommendation](skills/pick/references/decisions.md#example-compare-ways-to-prepare-a-migration) in chat first: the skills, focus, destination, initial settings, why they fit and three alternatives. Fixed requirements and unanswered choices are marked separately.

In Pi, [ask-decisions](https://github.com/nesyeklaf/ask-decisions) then opens one dialog. Choose a proposal directly (1–4, as in chat), adjust other settings and confirm. With older tools, open **Edit Strategy** first. Claude Code and Antigravity use text directly. Other clients use the dialog only if the host confirms interactive form support or the dialog previously worked in the same runtime. If the tool is missing or returns `unsupported`, `$pick` asks for a text reply without repeating the proposals. Cancelling stops the task.

In text mode, the four proposals and any open settings appear together. A number accepts that option's displayed suggestions. In the last example, `2` keeps `repo`; `2 local` changes only the destination. You can combine choices in one reply, e.g. `2, local, brief` when depth is open.

## Install

Use the Agent Skills CLI:

```bash
npx skills add nesyeklaf/cognitive-os
```

Install `persistence` for direct use. `pick` also works on its own: its bundled [delivery rules](skills/pick/references/persistence.md) mirror the body of `persistence/SKILL.md` so either folder can be installed independently.

Alternatively, clone the repo and symlink each folder into `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `~/.gemini/config/skills/`:

```bash
git clone https://github.com/nesyeklaf/cognitive-os.git
for s in cognitive-os/skills/*; do
  ln -sfn "$(realpath "$s")" "$HOME/.agents/skills/$(basename "$s")"
done
```

## License

Original skills and docs are under the [MIT License](LICENSE). Imported and adapted skills from Dan McAteer's [DannyMac180/skills](https://github.com/DannyMac180/skills) remain under his MIT License in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
