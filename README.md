# cognitive-os

Fourteen plain Markdown skills for coding agents (Pi, Claude Code, Codex, and Antigravity). Frontier models know engineering craft, yet on neutral prompts they default to overbuilding, speculative wrappers, mock-only tests, prose bureaucracy, terse insider summaries, and AI-slop writing. Each skill pulls one concrete habit to the foreground when you invoke it explicitly.

No daemon, no framework, and no automatic skill router. Just Markdown files you copy or symlink into your agent's skill directory.

## How the skills fit together

Start with scope, pick one or two reasoning lenses when a decision is hard, and finish with clean artifacts:

1. **Scope first:** [convergence](skills/convergence/SKILL.md) finds the real task, checks whether an existing tool or upstream spec already solves it, and locks a five-line Minimum Contract before anyone writes code.
2. **Think and cut:** The eight reasoning skills each target one failure mode (system boundaries, slow anchors, bad logic, code bloat, weak tests, ops risk, muddy terms, process drift).
3. **Ship, explain, and write:** [work-item](skills/work-item/SKILL.md), [elephant](skills/elephant/SKILL.md), [rfd](skills/rfd/SKILL.md), [unpack](skills/unpack/SKILL.md), and [unslop](skills/unslop/SKILL.md) handle tickets, single-session delivery, technical decisions, zero-context technical explanations, and English or German prose cleanup.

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

### Scoping, delivery, and clarity (6)

| Skill | Invoke when | Output |
|---|---|---|
| [convergence](skills/convergence/SKILL.md) | A prompt is vague or sprawling, or you want the least-work move before building | Competing task readings, reuse/patch check, Floor 0 and Floor 1, five-line Minimum Contract |
| [elephant](skills/elephant/SKILL.md) | Running a task end to end in one session with fresh checks | Plan, Goldfish check, build, verify with optional reviewer, and report |
| [work-item](skills/work-item/SKILL.md) | Splitting or drafting initiatives, epics, stories, bugs, or tasks | Reviewable ticket with Gherkin behavior examples and clear boundaries |
| [rfd](skills/rfd/SKILL.md) | Drafting, updating, or validating a Request for Discussion | Numbered Markdown RFD with YAML frontmatter, optional Sections 5 and 6, and `validate-rfd.mjs` |
| [unpack](skills/unpack/SKILL.md) | A review, diff, or dense answer assumes too much local context | Engineer-to-engineer walkthrough from baseline to concrete impact, no baby talk or quizzes |
| [unslop](skills/unslop/SKILL.md) | Cleaning English or German AI tells from docs, RFDs, READMEs, code comments, or emails | Rewritten text checked against 49 atomic rules |

## Usage

Invoke skills explicitly by name:

```text
$convergence I want to build an HTTP gateway in front of our mail relay
$holon $wu-wei review this service boundary and cut redundant layers
$unpack explain the findings in this MR review from scratch for an engineer
$rfd draft an RFD for switching our queue backend
$unslop clean up README.md without dropping facts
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

[MIT](LICENSE)
