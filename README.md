# cognitive-os

Twenty-three plain Markdown skills for coding agents (Pi, Claude Code, Codex, and Antigravity). Frontier models know engineering craft, yet on neutral prompts they default to overbuilding, speculative wrappers, mock-only tests, prose bureaucracy, terse insider summaries, timid incrementalism, and AI-slop writing. Each skill pulls one concrete habit to the foreground when you invoke it explicitly.

No daemon, no framework, and no automatic skill router. Just Markdown files you copy or symlink into your agent's skill directory.

## How the skills fit together

Open options only when the framing feels boxed in, converge before editing, pick one or two reasoning lenses when a decision is hard, and verify with a fresh reviewer:

1. **Open or shrink scope:** [divergence](skills/divergence/SKILL.md) opens 3 to 4 orthogonal directions when a framing feels narrow; [convergence](skills/convergence/SKILL.md) finds the real task, checks whether an existing tool or upstream spec already solves it, and locks a five-line Minimum Contract before anyone writes code.
2. **Think and cut:** The eight reasoning skills each target one failure mode (system boundaries, slow anchors, bad logic, code bloat, weak tests, ops risk, muddy terms, process drift).
3. **Ship, review, explain, and write:** [work-item](skills/work-item/SKILL.md), [elephant](skills/elephant/SKILL.md), [review](skills/review/SKILL.md), [rfd](skills/rfd/SKILL.md), [unpack](skills/unpack/SKILL.md), and [unslop](skills/unslop/SKILL.md) handle tickets, single-session delivery, independent verification, technical decisions, zero-context technical explanations, and English or German prose cleanup.
4. **Push ambition and audit harnesses:** Seven MIT-licensed skills from [DannyMac180/skills](https://github.com/DannyMac180/skills) (Attention Heads) push past consensus thinking (`move-37`, `be-ambitious`, `be-delusional`, `be-superintelligent`) and prune stale agent prose or harness workarounds (`earn-your-tokens`, `harness-audit`, `prompt-audit`).

Skip every skill on trivial one-line fixes.

## Skills

### Reasoning (8)

| Skill | Invoke when | Output |
|---|---|---|
| [holon](skills/holon/SKILL.md) | A local fix might create feedback loops, cross a parent boundary, or dump work onto ops | Holon card: boundary, loops, spillover, structural fix |
| [kairos](skills/kairos/SKILL.md) | Timelines feel anchored to manual speed or a debate drags on without a prototype | Triage sheet: divide-by-30 target, cut versus build-first, kill switch |
| [elenchus](skills/elenchus/SKILL.md) | An RFD, metric, or debate hides weak premises, sycophancy, or Goodhart gaming | Audit sheet: debate mode, fallacies, steelman, falsification gate |
| [wu-wei](skills/wu-wei/SKILL.md) | Designing, pruning, or adapting services, CLIs, wrappers, or upstream API specs | Subtraction audit: delete/keep table, flat native design, explicit non-goals |
| [pramana](skills/pramana/SKILL.md) | CI is green yet does not prove production behavior | Proof plan: blind spots, behavioral laws, live wire rig, mutation probe |
| [stoa](skills/stoa/SKILL.md) | Planning risky DB migrations, webhooks, external side effects, or incident containment | Control matrix: control split, pre-mortem, expand-contract steps, abort trigger |
| [phronesis](skills/phronesis/SKILL.md) | Terms are overloaded, an RFD buries the decision, or agent-written code needs human clarity | Clarity sheet: canonical terms, decision-first rewrite, whiteboard gate |
| [eudaimonia](skills/eudaimonia/SKILL.md) | Rules, docs, or review gates are turning into prose bureaucracy | 3-block audit: four-sides diagnosis, delete/push-down/keep verdicts, net complexity |

### Scoping, delivery, review, and clarity (8)

| Skill | Invoke when | Output |
|---|---|---|
| [divergence](skills/divergence/SKILL.md) | The first framing feels boxed in and you want real options before locking scope | 3 to 4 orthogonal directions with broken assumptions, sharpest risks, cheapest tests, and handoff to `convergence` |
| [convergence](skills/convergence/SKILL.md) | A prompt is vague or sprawling, or you want the least-work move before building | Competing task readings, reuse/patch check, Floor 0 and Floor 1, five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | Running a task end to end in one session with fresh checks | Plan, Goldfish check, build, verify with optional `review`, and report |
| [review](skills/review/SKILL.md) | Independently verifying a diff, MR/PR, commit range, or document (standalone or via `elephant`) | Read-only verdict (`pass`, `request changes`, or `block`), checks run, zero-context findings, and unverified gaps |
| [work-item](skills/work-item/SKILL.md) | Splitting or drafting initiatives, epics, stories, bugs, or tasks | Reviewable ticket with Gherkin behavior examples and clear boundaries |
| [rfd](skills/rfd/SKILL.md) | Drafting, updating, or validating a Request for Discussion | Numbered Markdown RFD with YAML frontmatter, optional Sections 5 and 6, and `validate-rfd.mjs` |
| [unpack](skills/unpack/SKILL.md) | A review, diff, or dense answer assumes too much local context | Engineer-to-engineer walkthrough from baseline to concrete impact, no baby talk or quizzes |
| [unslop](skills/unslop/SKILL.md) | Cleaning English or German AI tells from docs, RFDs, READMEs, code comments, or emails | Rewritten text checked against 49 atomic rules |

### Breakthroughs and harness audits (7, from Dan McAteer / Attention Heads)

Imported verbatim from [DannyMac180/skills](https://github.com/DannyMac180/skills) under the MIT License (see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)).

| Skill | Invoke when | Output |
|---|---|---|
| [move-37](skills/move-37/SKILL.md) | Searching for one unconventional, high-payoff move past consensus thinking | Non-obvious breakthrough proposal that breaks an inherited constraint |
| [be-ambitious](skills/be-ambitious/SKILL.md) | Answers feel timid, over-hedged, or settled for safe incrementalism | Higher-bar framing and bolder execution plan |
| [be-delusional](skills/be-delusional/SKILL.md) | You want unconstrained first-principles ambition before grounding it | Audacious end-state vision ignoring conventional limits |
| [be-superintelligent](skills/be-superintelligent/SKILL.md) | Tackling a hard problem where standard reasoning stops too early | Deeper multi-step analysis and sharper synthesis |
| [earn-your-tokens](skills/earn-your-tokens/SKILL.md) | Auditing agent-facing prose in a repo and proving what earns its context window | Claim inventory, code/lint enforcement, and blinded ablation scorecard |
| [harness-audit](skills/harness-audit/SKILL.md) | Auditing agent loop code, tools, orchestration, and request settings after a model upgrade | Read-only audit report (`file:line`, provenance, confidence) plus proposed diff |
| [prompt-audit](skills/prompt-audit/SKILL.md) | Auditing system prompts, tool descriptions, `AGENTS.md`, or skills for dated patterns and contradictions | Read-only audit report (`file:line`, quoted evidence, confidence) plus proposed diff |

## Usage

Invoke skills explicitly by name:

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

The eight reasoning skills adapt to three phases. Before building or during review, they emit a compact card under 350 words. When editing files directly, they apply their rules inside the files first and add a short note. When combined, put `holon` first if selected; the response merges both lenses without repeating sections.

## Install

Install with the Agent Skills CLI:

```bash
npx skills add nesyeklaf/cognitive-os
```

Or clone the repo and symlink into your agent's skill directory (`~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `~/.gemini/config/skills/`):

```bash
git clone https://github.com/nesyeklaf/cognitive-os.git
for s in cognitive-os/skills/*; do
  ln -sfn "$(realpath "$s")" "$HOME/.agents/skills/$(basename "$s")"
done
```

## License

Original skills and documentation are licensed under [MIT](LICENSE). Imported skills from Dan McAteer ([DannyMac180/skills](https://github.com/DannyMac180/skills)) remain under their original MIT License; see [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).
