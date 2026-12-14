# cognitive-os

This repository contains 30 Markdown skills for Pi, Claude Code, Codex, and Antigravity. On neutral prompts, coding models default to overbuilding, speculative wrappers, shotgun debugging, mock-only tests, verbose process docs, cryptic review notes, and cautious patches. Invoking a skill loads one explicit rule set into the context.

There is no daemon or automatic router. Copy or symlink the Markdown files into your agent's skill directory and call them by name.

## How to use them together

Use skills selectively and skip all of them for a one-line fix. If you are unsure which combination fits, start with [pick](skills/pick/SKILL.md) to compare four tailored combinations (0 to 4 skills each) and compile multi-skill picks into one conflict-free contract before running.

1. **Map or scope before editing.** Run [archaeology](skills/archaeology/SKILL.md) to map an unfamiliar repo, [ground](skills/ground/SKILL.md) to verify specs or versions against primary sources, [divergence](skills/divergence/SKILL.md) to open orthogonal options when the framing is narrow, and [convergence](skills/convergence/SKILL.md) to cut to a five-line Minimum Contract before editing.
2. **Apply one or two reasoning skills on hard decisions.** The eight reasoning skills each target one failure mode: system boundaries, slow timeline anchors, weak logic, code bloat, weak tests, ops risk, overloaded terms, or process bureaucracy.
3. **Deliver, debug, verify, and transfer.** Use [work-item](skills/work-item/SKILL.md) for tickets, [elephant](skills/elephant/SKILL.md) for single-session delivery, [debug](skills/debug/SKILL.md) for root-cause bug isolation, [review](skills/review/SKILL.md) for read-only diff verification, [threat-model](skills/threat-model/SKILL.md) for adversarial security checks, [handoff](skills/handoff/SKILL.md) for pausing unfinished work, [postmortem](skills/postmortem/SKILL.md) for learning from failures, [rfd](skills/rfd/SKILL.md) for technical decisions, [unpack](skills/unpack/SKILL.md) for zero-context technical walkthroughs, and [unslop](skills/unslop/SKILL.md) for English or German prose cleanup.
4. **Raise the bar or audit agent setups.** Seven MIT-licensed skills imported from [DannyMac180/skills](https://github.com/DannyMac180/skills) rewrite timid prompts for depth or scale and audit stale agent prose or loop code.

## When two skills look similar

| Pair or group | Use the first when | Use the others when |
|---|---|---|
| `archaeology` vs. `unpack` vs. `holon` | Mapping an unfamiliar repo and Chesterton's Fences before editing | `unpack` explains a specific diff, review, or error; `holon` traces feedback loops and spillover of a proposed change |
| `divergence` vs. `move-37` | Exploring 3 to 4 orthogonal directions before converging | `move-37` hunts one unconventional breakthrough move past consensus |
| `kairos` vs. `be-superintelligent` | Fast reasoning summary (<350 words) on a slow timeline or debate | `be-superintelligent` rewrites the prompt at 10x to 100x scale and logs ceilings in `IMPOSSIBLE.md` |
| `debug` vs. `stoa` vs. `postmortem` | Isolating the root cause of a bug and adding a regression test | `stoa` contains a live P1 incident or plans rollback triggers; `postmortem` turns a past failure into systemic fixes |
| `review` vs. `threat-model` vs. `pramana` | Read-only pass, request changes, or block verdict on a diff or MR | `threat-model` traces adversarial security exploit paths; `pramana` designs automated test oracles and live wire rigs |
| `ground` vs. `elenchus` | Verifying flags, APIs, versions, or specs against primary sources | `elenchus` audits logical fallacies, hidden premises, and Goodhart metrics |
| `elephant` vs. `handoff` | Driving an authorized task to completion in one session | `handoff` pauses unfinished work cleanly across sessions, compaction, or teammates |
| `phronesis` vs. `rfd` vs. `unslop` | Resolving conflicting domain terms or multi-audience framing | `rfd` writes and validates a numbered RFD file; `unslop` removes AI writing tells from prose |
| `eudaimonia` vs. `prompt-audit` vs. `earn-your-tokens` | Cutting repo governance or process bureaucracy in a short audit | `prompt-audit` runs a read-only static prompt pattern audit plus diff; `earn-your-tokens` replaces prose with lints/tests and runs a 9-replicate blinded ablation |

## Skills

### Reasoning

| Skill | Invoke when | Output |
|---|---|---|
| [holon](skills/holon/SKILL.md) | A local fix could create feedback loops, cross a parent boundary, or push work onto ops | Boundary map, feedback loops, ops spillover, and structural fix |
| [kairos](skills/kairos/SKILL.md) | Timelines assume manual speed or a debate stalls without a prototype | Divide-by-30 target, cut versus build-first triage, and kill switch |
| [elenchus](skills/elenchus/SKILL.md) | An RFD, metric, or debate hides weak premises, sycophancy, or Goodhart gaming | Debate mode, named fallacies, steelman, and falsification gate |
| [wu-wei](skills/wu-wei/SKILL.md) | Designing, pruning, or adapting services, CLIs, wrappers, or upstream API specs | Delete or keep table, flat native design, and explicit non-goals |
| [pramana](skills/pramana/SKILL.md) | CI is green yet fails to prove production behavior | Blind spots, behavioral laws, live wire rig, and mutation probe |
| [stoa](skills/stoa/SKILL.md) | Planning risky DB migrations, webhooks, external side effects, or live P1 containment | Control split, pre-mortem, expand-contract steps, and abort trigger |
| [phronesis](skills/phronesis/SKILL.md) | Domain terms conflict or multi-audience updates bury the decision | Canonical terms, decision-first framing, and whiteboard check |
| [eudaimonia](skills/eudaimonia/SKILL.md) | Rules, docs, or review gates are turning into prose bureaucracy | Four-sides diagnosis, delete/push-down/keep verdicts, and net complexity check |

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
| [pick](skills/pick/SKILL.md) | You are unsure which skill or combination fits a task | Four distinct combinations (0 to 4 ordered skills each), one marked recommended, then compiles chosen skills into one unified contract and runs |
| [divergence](skills/divergence/SKILL.md) | The initial framing is too narrow and you want distinct options before locking scope | 3 to 4 orthogonal directions with broken assumptions, sharpest risks, cheapest tests, and a handoff to convergence |
| [convergence](skills/convergence/SKILL.md) | A prompt is vague or sprawling, or you want the least-work move before building | Competing task readings, reuse or patch check, Floor 0 and Floor 1, and a five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | Running a task end to end in one session with fresh checks | Plan, Goldfish check, build, verification with optional independent review, and final report |
| [handoff](skills/handoff/SKILL.md) | Pausing unfinished work before compaction, shift end, or passing to another agent | Verified git state, dead ends ruled out, verified versus unverified work, and exact next command |
| [review](skills/review/SKILL.md) | Independently verifying a diff, MR/PR, commit range, or document | Read-only pass, request changes, or block verdict, commands run, zero-context findings, and unverified gaps |
| [work-item](skills/work-item/SKILL.md) | Splitting or drafting initiatives, epics, stories, bugs, or tasks | Reviewable ticket with Gherkin behavior examples and explicit boundaries |
| [rfd](skills/rfd/SKILL.md) | Drafting, updating, or validating a Request for Discussion | Numbered Markdown RFD with YAML frontmatter, optional Sections 5 and 6, and `validate-rfd.mjs` |
| [unpack](skills/unpack/SKILL.md) | A review, diff, or dense reply assumes local context the reader lacks | Walkthrough covering the baseline, mechanism, and concrete impact with no baby talk or quizzes |
| [unslop](skills/unslop/SKILL.md) | Cleaning English or German AI tells from docs, RFDs, READMEs, code comments, or emails | Rewritten text checked against 49 atomic rules |

### Prompt escalation and agent audits

Imported verbatim from Dan McAteer's [DannyMac180/skills](https://github.com/DannyMac180/skills) under the MIT License; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

| Skill | Invoke when | Output |
|---|---|---|
| [move-37](skills/move-37/SKILL.md) | You want one unconventional option beyond obvious answers | Five-axis search that picks one grounded proposal over the baseline, then stops for choice |
| [be-ambitious](skills/be-ambitious/SKILL.md) | A prompt needs deeper craft and rawer sources rather than more scope | Expert additions, raw sources, an external check, and a deeper rewritten prompt |
| [be-delusional](skills/be-delusional/SKILL.md) | A task stays stuck at safe incremental improvements | Tame ceiling, 10x to 100x escalation with a hard invariant and proof bar, and a rewritten prompt |
| [be-superintelligent](skills/be-superintelligent/SKILL.md) | Challenging a slow roadmap, backlog, or technical ceiling | Divide-by-30 constraint triage, 10x to 100x play with kill criteria, unscripted prompt, and `IMPOSSIBLE.md` log |
| [earn-your-tokens](skills/earn-your-tokens/SKILL.md) | Auditing agent-facing prose in a repo to prove what earns its context window | Claim inventory, code or lint enforcement, and a blinded ablation scorecard |
| [harness-audit](skills/harness-audit/SKILL.md) | Auditing agent loop code, tools, orchestration, and request settings after a model upgrade | Read-only audit report with `file:line`, provenance, and confidence plus a proposed diff |
| [prompt-audit](skills/prompt-audit/SKILL.md) | Auditing system prompts, tool descriptions, `AGENTS.md`, or skills for dated patterns and contradictions | Read-only audit report with `file:line`, quoted evidence, and confidence plus a proposed diff |

## Usage

Call any skill explicitly by name:

```text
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

The eight reasoning skills change format by phase. During planning or review, they output a short summary under 350 words. When editing files, they apply their rules directly in the files first and add a brief note. If you combine skills and include `holon`, list it first so the output merges both sets of checks without repeating sections.

## Install

Use the Agent Skills CLI:

```bash
npx skills add nesyeklaf/cognitive-os
```

Or clone the repo and symlink each folder into `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `~/.gemini/config/skills/`:

```bash
git clone https://github.com/nesyeklaf/cognitive-os.git
for s in cognitive-os/skills/*; do
  ln -sfn "$(realpath "$s")" "$HOME/.agents/skills/$(basename "$s")"
done
```

## License

Original skills and docs are under the [MIT License](LICENSE). The seven imported skills from Dan McAteer's [DannyMac180/skills](https://github.com/DannyMac180/skills) remain under his MIT License in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
