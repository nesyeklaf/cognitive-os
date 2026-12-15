---
name: be-superintelligent
description: >
  Challenge a project, task, roadmap or backlog when the user and model both
  assume human timelines. Apply Addy Osmani's ÷30 constraint triage, choose
  a 10x to 100x approach, set kill criteria and design the 4-layer anti-slop
  harness.
  Return a Kairos triage card of at most 350 words or a full prompt that
  leaves the method open. Log and retry failed attempts in IMPOSSIBLE.md. USE
  WHEN: /be-superintelligent, "divide by 30", "move the machines", "why not
  tomorrow", challenging slow roadmaps or debates without prototypes, or
  logging to or rerunning IMPOSSIBLE.md. NOT FOR: tiny edits, system feedback
  loops (systems), logic audits (stress-test), craft depth (be-ambitious), or
  reframing (move-37).
---

# Be superintelligent

Inspired by Addy Osmani's essay [*Your Ambition is your Agent's Bottleneck*](https://x.com/addyosmani/status/2128026328871952420):

> Pretend your agent is a superintelligence. It doesn't matter if you believe
> it's true, just run that superintelligent version of the task. ... Give the
> agent the bigger goal, guardrails, and a clear definition of done. Don't
> script the steps. Let a real thought-out check help decide.
>
> 10x production is easy these days, but 10x validated production is the goal
> now.

Finishing a 90-day plan in 30 days still leaves the original plan intact.
Check for dual conservatism. A person estimates how long the work would
take by hand. A model trained on human examples repeats the same cautious
estimate and limits the scope.

A 10x reduction in the cost of good work also makes errors 10x cheaper to
produce. Build checks before the feature, set kill criteria in advance
and log failed attempts in `IMPOSSIBLE.md`.

## Modes and input

Choose the mode from the user's input. [Kairos heuristics and failure modes](references/kairos-heuristics.md)
lists the scale ladder from 10x to 1,000,000x and the named failure modes.

0. **Fast triage mode (Kairos), at most 350 words.** Use it for a quick triage
   card on a roadmap or debate, to challenge a slow timeline in place when the
   user wants no prompt rewrite, or together with other skills. Emit only
   these four compact blocks:
   1. **Frame Break.** The rejected human-speed anchor and the divide-by-30
      target. Tie Step-0 to that divide-by-30 target; do not pad it back to 10
      or more days.
   2. **Triage Table.** A `Pile | Blockers | Action` table with the rows
      `Real`, `Inherited -> Cut`, and `Verification -> Build First`.
   3. **Scale Play & Step-0.** The highest rung you can verify out of 10x,
      100x, 1,000x, and 100,000x to 1,000,000x, plus the automated proof,
      profiling, or prototype built inside Step-0.
   4. **Kill Switch.** The metric, a numeric abort threshold, and an explicit
      calendar kill date in `YYYY-MM-DD` form.

   When you build directly, ship the Step-0 proof or throwaway prototype first,
   together with the kill switch.
1. **Upgrade mode, the default.** `/be-superintelligent <task, plan, roadmap, backlog, or estimate>`
   starts it. If nothing follows the command, use the user's most recent plan
   or task in this conversation. If there is none, ask for the task or plan in
   one line and stop.
2. **`IMPOSSIBLE.md` log mode.** `/be-superintelligent log ...`, "hit a wall",
   or "add to IMPOSSIBLE.md" starts it, and so does an ambitious run that fails
   a verification check. It creates or updates `IMPOSSIBLE.md` in the
   repository root.
3. **`IMPOSSIBLE.md` re-run mode.** `/be-superintelligent rerun [item]` or
   "re-test the impossible list" starts it. It reads `IMPOSSIBLE.md`, sharpens
   the input and the check for an open entry, and prepares a new run to see
   whether the ceiling moved.

In a codebase or project, first take a short look at the relevant files, test
suite, continuous integration (CI) config, or roadmap and backlog documents.
Every constraint, check, and file path you name must exist there.

---

## Core rules

- **Break dual conservatism.** Name the user's human-speed assumption and your
  own reflex as a model to hedge, pad timelines, or shrink scope. Never weaken
  the answer to fit the team's current pace.
- **Reconsider the plan.** A 3x speedup on an unchanged plan still fits the
  2x category. You did the same work faster. Ask: *if
  building cost a tenth as much, would we still make this same plan?*
- **Check the higher target.** Never start
  a 10x build without the automated checks that catch slop before it ships.
- **Limit maintenance costs.** Every speculative build gets a
  success threshold and a default kill date before it starts, so cheap
  experiments do not turn into permanent maintenance work.
- **Give intent, limits, and a Definition of Done; never script the steps.**
  Prescribing how the agent works puts the human-speed ceiling back.

---

## Mode 1: Upgrade mode for a task, project, roadmap, or backlog

Work through these five steps, briefly and concretely, before you write the
final prompt.

### 1. Diagnose the rung and dual conservatism

Place the current request on the **2x, 5x, 10x, 100x ladder**:
- **2x.** The same work, faster. Review is the bottleneck.
- **5x.** Parallel streams with no waiting on handoffs. Coordination is the
  bottleneck.
- **10x.** Different work: 10 features instead of 3, or a quarter's roadmap in
  weeks. Automated checking is the bottleneck.
- **100x.** Different questions: 20 experiments instead of 1 meeting, or
  building the next product. Judgment, taste, and deciding what to kill are
  the bottleneck.

Then state, in two or three short bullets:
- **User's conservative anchor.** Which assumption from the era of human
  typing speed caps the scope or timeline.
- **Model's conservative reflex.** How an AI assistant would normally hedge
  or shrink this exact request.

### 2. Run the divide-by-30 constraint triage

Take the stated or implied timeline or effort and divide it by about 30. For
example, 90 days becomes 3 days, 3 weeks becomes tomorrow, and 1 week becomes
2 hours. The new date is a diagnostic test that exposes which constraints are
real. It is not a promise.

Ask "Why not tomorrow?" and "What would have to be true to hit that date?"
Then sort every blocker into three piles:

| Pile | What belongs here | Action |
| :--- | :--- | :--- |
| **Real constraints** | External reviews such as legal or security, the runtime of a physical migration, customer notice windows, third-party dependencies | **This is your real plan.** Start these in parallel today, before anyone writes code. |
| **Inherited constraints** | Design documents with several review rounds, "QA needs a week", sprint ceremonies, sequential handoffs, "the agent said it takes a week" | **Cut or bypass.** They are sized for human-speed work; try the project without them. |
| **Verification constraints** | "We wouldn't know if it worked", "nobody could review that much in a day", missing sandboxes, missing evals | **Build these first.** They set the true ceiling on how fast you can go. |

### 3. Pick the superintelligent play

Pick the play that fits the user's scope, or combine two. The scope can be a
single feature or project or a full quarterly roadmap:

- **End-to-End Collapse**, for a single project or feature. Give the agent the
  whole end-to-end outcome instead of one safe slice. Replace a spec document
  or wireframe with a working prototype in a sandbox.
- **Risk × Verification Batching**, for a backlog or maintenance work. Split
  the list into two groups. Give low-risk, easy-to-verify items to agents in
  batches, gate them with automated checks, ship them behind feature flags,
  and hold no meetings about them. Keep human judgment for high-risk,
  hard-to-verify items such as pricing, core user experience (UX), and trust
  boundaries.
- **Experiment Funnel**, for a debated decision or UX question when building
  takes less time than the meeting. Skip the meeting. Build 5 to 10 working
  prototypes and have the team use all of them; kill half right away. Test the
  survivors with 5 users, then with a small cohort or a fake-door test, which
  offers the feature before it exists and measures who tries it. Finally, A/B
  test the finalist.
- **Build-to-Learn with Kill Switch**, for an uncertain feature bet. Ship a
  reasonable first version behind a flag to a small cohort. Agree on a
  **written success threshold** and a **default kill date** before launch.
- **2-Person AI-Native Competitor**, for a roadmap or product strategy. This
  is the Andy Grove test. Ask what a two-person startup that starts today with
  the newest agents would build in 2 weeks to take your users. Ask what they
  would choose *not* to build, and which user pain they would remove.

### 4. Design the 4-layer anti-slop harness and build it first

Before anyone writes feature code, specify all four layers for this
repository or project. Name real commands, files, flags, or metrics; vague
descriptions do not count.

1. **Written "good" spec.** State what separates a shippable result from
   plausible slop, and write it down *before* building.
2. **Automated rejection.** Name the exact tests, evals, type checks, contract
   tests, visual diffs, or performance budgets that reject bad output without
   a human reading it line by line.
3. **Safe exposure.** Choose a preview environment, a feature flag, a staged
   rollout, or an instant rollback or kill switch.
4. **Real signal and kill rule.** Say how real users or telemetry validate the
   result, which metric decides keep or kill, and the **kill date** for an
   experiment. Name the health signals to watch afterwards: **revert rate**,
   which measures slop, the time from evidence to decision, and the share of
   kills that happen on time.

Name every **missing verification check** that someone must build *before*
the main build runs.

### 5. Emit the unscripted superintelligence prompt and stop

Write the upgraded execution prompt in a single fenced block the user can copy
or run directly. Keep it short, direct, and in the user's voice. It must
include:

- **The superintelligent goal**, with the full scope and target, not reduced
- **Step 0: Verification harness first**, the specific checks or sandboxes to
  build, or to confirm as passing, before shipping changes
- **Guardrails & blast-radius limits**, covering what cannot break, the
  feature flag and rollback requirements, and kill criteria for an experiment
- **Clear Definition of Done**, with the objective evidence required, such as
  tests, screenshots, benchmarks, or telemetry, not "looks good"
- **No micromanaged implementation steps**, only the outcome and the
  constraints, so the agent finds the path
- **Honest wall protocol.** If the task cannot pass the checks without faking
  them, stop and log the attempt to `IMPOSSIBLE.md` with the root cause:
  *underspecified*, *missing check*, or *model ceiling*.

Stop after the fenced prompt. Offer in one line to:
1. Run it now, starting with any missing verification checks, or
2. Adjust the target rung or constraints first.

Do not start executing until the user confirms.

---

## Mode 2: `IMPOSSIBLE.md` log mode

When an ambitious run fails at a hard limit, or the user invokes
`/be-superintelligent log ...`, create `IMPOSSIBLE.md` at the repository
root. If the file already exists, update it.

Before writing, classify the failure honestly as one of three categories:
- **`underspecified`.** The goal or the "good" spec was vague, so the agent
  guessed.
- **`missing-check`.** The agent had no runnable check, sandbox, or feedback
  loop to verify its own work.
- **`model-ceiling`.** The goal and the check were clear, and the current
  model could not yet pass the bar.

Append an entry in exactly this template. If the file is missing, create it
with a short header:

```markdown
# IMPOSSIBLE.md

Empirical log of ambitious tasks the agent tried and failed to pass under real
verification. Re-run entries as checks, prompts, and models improve.

---

## [YYYY-MM-DD] <Short task title>

- **Status:** `OPEN` | `SOLVED`
- **Diagnosis:** `underspecified` | `missing-check` | `model-ceiling`
- **Model / Harness:** <model name and agent harness, if known>
- **Goal:** <What we tried to achieve>
- **Prompt used:**
  > <Exact or condensed prompt>
- **Context:** <Repo commit / key files / environment>
- **Failing check:** <Exact command, test, eval, or criterion that failed, plus observed result>
- **Next time, try:** <Better input, tighter spec, or missing check to add before re-running>
```

Report the file path you wrote. In one sentence, say whether the faster way to
make the entry pass is to fix the spec or check now or to wait for the next
model.

---

## Mode 3: `IMPOSSIBLE.md` re-run mode

When the user invokes `/be-superintelligent rerun [item]`:

1. Read `IMPOSSIBLE.md` from the repository root. If it does not exist, say so
   in one line and offer to start one after the next ambitious run.
2. List all `OPEN` entries, or select the one the user asked for.
3. For the chosen entry, review its `Diagnosis` and `Next time, try` fields:
   - Sharpen the prompt, tighten the verification check, or both, so the re-run
     does not repeat an underspecified prompt.
   - Present the upgraded re-run prompt and ask for confirmation before
     running it.
4. After the run:
   - If it **passes** all checks, set the entry's `Status` to `SOLVED` and add
     a `Solved on` line with the date, the model, and what made it pass.
   - If it **still fails**, append a short dated note on the attempt with the
     new model and the observed change, so progress over time stays visible.
