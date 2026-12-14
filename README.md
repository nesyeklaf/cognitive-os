# cognitive-os

This repository contains 23 Markdown skills for Pi, Claude Code, Codex, and Antigravity. On neutral prompts, coding models default to overbuilding, speculative wrappers, mock-only tests, verbose process docs, cryptic review notes, and cautious patches. Invoking a skill loads one explicit rule set into the context.

There is no daemon or automatic router. Copy or symlink the Markdown files into your agent's skill directory and call them by name.

## How to use them together

Use the skills selectively. Skip all of them for a one-line fix.

1. **Widen or cut scope first.** Run [divergence](skills/divergence/SKILL.md) when the first framing is too narrow and you need distinct alternatives. Run [convergence](skills/convergence/SKILL.md) to find the real task, check existing tools or upstream specs, and lock a five-line Minimum Contract before editing.
2. **Apply one or two reasoning skills on hard decisions.** The eight reasoning skills each target a single failure mode: system boundaries, slow timeline anchors, weak logic, code bloat, weak tests, ops risk, overloaded terms, or process bureaucracy.
3. **Deliver, verify, explain, and clean up.** Use [work-item](skills/work-item/SKILL.md) for tickets, [elephant](skills/elephant/SKILL.md) for single-session delivery, [review](skills/review/SKILL.md) for independent verification, [rfd](skills/rfd/SKILL.md) for technical decisions, [unpack](skills/unpack/SKILL.md) for zero-context technical explanations, and [unslop](skills/unslop/SKILL.md) for English or German prose cleanup.
4. **Raise the bar or audit agent setups.** Seven MIT-licensed skills imported from [DannyMac180/skills](https://github.com/DannyMac180/skills) rewrite timid prompts for depth or scale and audit stale agent prose or loop code.

## Skills

### Reasoning

| Skill | Invoke when | Output |
|---|---|---|
| [holon](skills/holon/SKILL.md) | A local fix could create feedback loops, cross a parent boundary, or push work onto ops | Boundary map, feedback loops, ops spillover, and structural fix |
| [kairos](skills/kairos/SKILL.md) | Timelines assume manual speed or a debate stalls without a prototype | Divide-by-30 target, cut versus build-first triage, and kill switch |
| [elenchus](skills/elenchus/SKILL.md) | An RFD, metric, or debate hides weak premises, sycophancy, or Goodhart gaming | Debate mode, named fallacies, steelman, and falsification gate |
| [wu-wei](skills/wu-wei/SKILL.md) | Designing, pruning, or adapting services, CLIs, wrappers, or upstream API specs | Delete or keep table, flat native design, and explicit non-goals |
| [pramana](skills/pramana/SKILL.md) | CI is green yet fails to prove production behavior | Blind spots, behavioral laws, live wire rig, and mutation probe |
| [stoa](skills/stoa/SKILL.md) | Planning risky DB migrations, webhooks, external side effects, or incident containment | Control split, pre-mortem, expand-contract steps, and abort trigger |
| [phronesis](skills/phronesis/SKILL.md) | Terms conflict, an RFD buries the decision, or agent-written code needs human clarity | Canonical terms, decision-first rewrite, and whiteboard check |
| [eudaimonia](skills/eudaimonia/SKILL.md) | Rules, docs, or review gates are turning into prose bureaucracy | Four-sides diagnosis, delete/push-down/keep verdicts, and net complexity check |

### Scoping, delivery, review, and clarity

| Skill | Invoke when | Output |
|---|---|---|
| [divergence](skills/divergence/SKILL.md) | The initial framing is too narrow and you want distinct options before locking scope | 3 to 4 orthogonal directions with broken assumptions, sharpest risks, cheapest tests, and a handoff to convergence |
| [convergence](skills/convergence/SKILL.md) | A prompt is vague or sprawling, or you want the least-work move before building | Competing task readings, reuse or patch check, Floor 0 and Floor 1, and a five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | Running a task end to end in one session with fresh checks | Plan, Goldfish check, build, verification with optional independent review, and final report |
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
$divergence how should we handle async webhook retries without adding another queue?
$convergence I want to build an HTTP gateway in front of our mail relay
$holon $wu-wei review this service boundary and cut redundant layers
$review check this commit range against the ticket and repo rules
$unpack explain the findings in this MR review from scratch for an engineer
$rfd draft an RFD for switching our queue backend
$unslop clean up README.md without dropping facts
$prompt-audit audit AGENTS.md and skills/ in this repo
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
