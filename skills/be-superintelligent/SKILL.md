---
name: be-superintelligent
description: >-
  Explore step changes from 1× through 1,000,000× and beyond across capability, cost, effectiveness and time. Challenge a roadmap, design an experiment or revisit IMPOSSIBLE.md.
---

# Explore what the next scale makes possible

Start with the user's problem, the current result and who experiences it. Ask what would still be worth doing if execution became almost free. Challenge both the team's estimate and your own assumptions. A multiplier is a search direction, never a promised result.

## Trace the stages

Establish 1× with units, workload, constraints and evidence. Explore meaningful intermediate steps, including 10×, 100×, 1,000×, 10,000×, 100,000×, 1,000,000× and further when useful. Keep smaller transitions that unlock a new approach. For a requested ladder, show the stages through the target, marking speculative or infeasible rungs. Do not assign invented gains to mechanisms. Restart the baseline when the unit or problem changes. When comparing throughput, calculate the target in the original unit. Name one specific defect that would make an output unusable and how to detect it. Count only usable outputs on the same workload.

At each transition explain what becomes possible, which assumption gives way, what limits the next stage and the cheapest test. Compare the dimensions that matter.

- **Effectiveness.** Can we improve accuracy, reliability, coverage or the user's actual outcome? Could we remove the original need?
- **Efficiency.** Compare time, money, compute, tokens and attention per successful outcome. Where do verification and maintenance costs move?
- **Capability and scale.** What new users, workloads or experiences become possible? What breaks under peak load, bad inputs or partial failure?
- **Delivery.** Trace the critical path. Which remaining steps can we eliminate, simplify, automate, move earlier or parallelize? Which external waits, dependencies and safety checks remain real?
- **Economics and adoption.** Who pays, operates and learns the new approach? At what volume does it pay back? What becomes hard to reverse?

## Choose the next experiment

Compare the strongest conventional solution with a structural change. For example, progress from a full scan to batching, incremental updates, then avoiding work via a trusted index. Measure full rebuilds separately from unchanged cases and check stale-index recovery. See [more strategies and failure diagnosis](references/scale.md) when needed.

Recommend the highest-value transition with a credible test. Specify success, failure, invariants, independent checks, safe exposure, recovery and a justified stop condition before a costly bet. Separate measured gains from hypotheses and hard bounds. If blocked, distinguish false assumptions, poor tooling, broken dependencies, missing evidence, physical limits, weak economics and model limitations.

## Deliver what was requested

For advice, comparisons or combined work, give the useful stages and next action directly. For a prompt upgrade, return a copyable outcome, constraints and verification criteria while leaving implementation open. Do not execute a rewrite by default. When implementation is authorized, test the decisive assumption before scaling.

For explicit log or retry requests use [the failure record](references/scale.md#failure-record). Report obstacles in chat unless a file was requested or already authorized.
