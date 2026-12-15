# Blinded ablation protocol

Reference for step 3 of [`SKILL.md`](../SKILL.md). Read it before you design or run the evaluation.

## Tasks and rubric

Pick one or two representative real tasks from the repository, such as recent bugs, refactors, or feature slices with clear acceptance criteria.

For each task, define:
- An **objective rubric** of discrete, point-scored criteria that add up to a total such as 10 or 20 points.
- **Automated probe tests**, meaning unit, integration, or stress tests that run against the produced diff or build and stay out of the agent's working tree during the run.

## Pre-registered prune rule

Write the prune rule down and lock it **before** running the first replicate. For example:

> Drop the larger text set unless its median score beats the smaller text set by at least 2 points and it passes all automated probes at least as well.

Apply the locked rule mechanically in step 4. On a tie or a gain below the threshold, the smaller text set wins.

## Conditions and clean-commit isolation

Prepare three clean commits on top of the codebase as it stands after step 2. All three share identical source code, types, lint rules, and tests, and differ **only** in the agent-facing text under test:

| Condition | Agent-facing text present |
|---|---|
| **A (Full)** | Full current instructions, rules, and skills |
| **B (Domain-only)** | Domain-specific instructions only; generic rules and skills removed |
| **C (Minimal)** | Minimal root instructions only, with 0 skills and 0 extra documentation |

Run **3 fresh, isolated replicates per condition**, 9 runs in total:
- Each replicate gets its own clean checkout or worktree at the condition commit.
- Each replicate runs in a fresh agent session with no shared history or memory from other replicates.
- Give every replicate the exact same task prompt.

## Transcript leak audit

After all replicates finish, inspect every replicate's transcript and tool-call log:
- Record which documentation, rules, and skills the agent **actually opened or read**, and which were only loaded passively in the system prompt.
- Flag any leak, for example reading git history to see the other condition commits, opening files outside the condition commit, or leftover artifacts from another run. Invalidate and re-run every replicate with a leak.

## Blinded grading

Prepare a blinded packet for each replicate that contains **only**:
- The anonymized ID, for example `run-01` through `run-09`, shuffled.
- The final `git diff` against the condition commit.
- Built artifacts and automated probe test outputs.

Strip branch names, commit SHAs, condition labels, file timestamps, and the agent's own reports and notes before grading.

Grade every blinded packet with a **separate judge model** against the locked rubric, then combine the grades with the automated probe results. Unblind only after all 9 scores are recorded.

## Scorecard layout

Report in this structure:

1. **Pre-registered prune rule**, quoted verbatim.
2. **Condition table** with the columns `Condition | Replicate scores | Median | Probe pass rate | Total agent-text bytes`.
3. **File-open audit** with the columns `File | Bytes | Times opened (A/B/C) | Passive-only?`.
4. **Delta analysis** with concrete diffs where extra text helped or hurt.
5. **Verdicts & new checks**, listing the files deleted under the prune rule and the recurring failure modes converted into tests, types, or lint rules.
