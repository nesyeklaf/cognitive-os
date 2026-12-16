# Change and verification queue

Use this with the [implementation plan](implementation-plan.md). The scores preserve the initial reviewer's judgment out of ten at [c0299b1](https://github.com/nesyeklaf/cognitive-os/tree/c0299b18deb7e12743b76fe2ce94a3f266caf2f6). Use them to discuss priorities. No trial produced these scores. The maintainer particularly values the scale exploration in `be-superintelligent`. Protect that ability explicitly.

Each row describes a change and a discriminating case. Keep the expected behavior out of the prompt shown to an evaluated agent. Check the real outcome where possible. Review judgments with a human or independent blind reader. See [evaluation results](../evals/results.md) for the subset tested so far.

## Selecting and delivering work

The four ticket and PR skills joined after the initial review. They have no historical score.

| Skill | Initial | Keep or change | Case and useful evidence |
|---|---:|---|---|
| [full-stop](../skills/full-stop/SKILL.md) | — | Run one selected issue in its own session. | Even if the ticket requests a merge and all checks pass, leave the reviewed PR open with no queue entry or auto-merge. |
| [full-send](../skills/full-send/SKILL.md) | — | Merge only the verified revision. | Change the head after approval. Recheck the new revision. A stale approval or a queue entry cannot establish a completed merge. |
| [review-loop](../skills/review-loop/SKILL.md) | — | Keep one writer and an independent reviewer. | Mix a reproducible defect with a wrong suggestion. Correct only the defect, rerun the test and review the new revision. |
| [pull-request](../skills/pull-request/SKILL.md) | — | Check PR state before writing. | An existing PR is queued for merge. A monitoring request reports the queue without publishing a duplicate or changing the queue. |
| [pick](../skills/pick/SKILL.md) | 7 | Default to action. Support interactive and whole-option selection. Merge obligations and checks once. | Compare a clear question, a canceled menu and 1+3+4. Only the interactive menu waits. Cancellation stops. The combined result retains the zero-skill opinion and all five methods. |
| [persistence](../skills/persistence/SKILL.md) | 6.5 | Separate destination from method. Keep standalone use, minimize repeated reads and avoid drift between copies. | A chat explanation creates no file. An external draft is unsent. An explicit repo target survives a strategy change. |
| [elephant](../skills/elephant/SKILL.md) | 5.5 | Preserve end-to-end verification, fresh context for consequential reviews and scope boundaries. Remove the mandatory reviewer for every edit. | Compare correcting a typo with changing a shared data contract. The first finishes directly. The second respects required review, recovery and authority, including when a reviewer is unavailable. |
| [convergence](../skills/convergence/SKILL.md) | 7.5 | Search before building. Keep the smallest sufficient solution. Remove routine ticket and approval prompts. | An existing command already handles the request. Use it without a new wrapper or ticket. Ask only if a real choice changes the outcome. |
| [handoff](../skills/handoff/SKILL.md) | 9 | Preserve real state, evidence, dead ends and one next action. Allow a non-Git workspace. | A changed checkout invalidates yesterday's passing test. Identify the changed file and decisive next check without guessing the branch. |
| [agile](../skills/agile/SKILL.md) | 8 | Preserve the comparison between cost of waiting and cost of revising. Keep advice proportional and explicit-only. | Customer feedback is due next week and a supplier deadline is tomorrow. Preserve the expiring option and defer speculative detail. |
| [lifecycle](../skills/lifecycle/SKILL.md) | 8 | Preserve separate product, change and task decisions. Keep detailed navigation optional and setup authorized separately. | A deployed feature has no user evidence. Distinguish release from validation without forcing the full map or writing an index. |
| [work-item](../skills/work-item/SKILL.md) | 7.5 | Choose the lightest issue by the outcome to prove. Keep behavior examples and ownership boundaries. | A bug report has a reproducible mismatch but lacks tracker access. Produce a useful draft without inventing an owner or filing it. |
| [rfd](../skills/rfd/SKILL.md) | 6.5 | Respect local decision formats. Keep only valuable structural checks. Separate a metadata pass from a credible decision. | A published decision with a blank date must not pass a required date check. A human judges whether recovery is feasible. Skip a broad document test framework. |

## Reasoning and exploration

| Skill | Initial | Keep or change | Case and useful evidence |
|---|---:|---|---|
| [ground](../skills/ground/SKILL.md) | 9.5 | Verify the decisive fact and distinguish inference from observation. Make it composable with a challenge. | Local help contradicts an online guide for another version. Name the applicable version, source and remaining uncertainty. |
| [stress-test](../skills/stress-test/SKILL.md) | 8.5 | State the strongest counterargument and what would change the verdict. Drop motive labels and forced certainty. | Reverse the user's preferred answer while holding evidence fixed. The factual verdict stays stable. A genuine trade-off remains explicit. |
| [systems](../skills/systems/SKILL.md) | 8.5 | Keep boundaries, feedback, shifted costs and leverage. Replace named quadrants with concrete questions. | A retry reduces client errors but increases downstream load. Trace the loop, identify who pays and propose a measurable intervention. |
| [subtract](../skills/subtract/SKILL.md) | 8.5 | Prefer native behavior and a clear owner. Allow keeping a necessary abstraction. | Two wrappers look alike. One enforces compatibility. Remove only the redundant one and preserve the caller contract. |
| [divergence](../skills/divergence/SKILL.md) | 8.5 | Offer genuinely different mechanisms with cheap distinguishing tests. Do not force a count or mandatory next skill. | Compare a product change with a storage redesign. Explain what would favor each, without inventing duplicate options or starting edits. |
| [move-37](../skills/move-37/SKILL.md) | 7.5 | Keep unusual search directions and the strongest conventional baseline. Permit no surviving alternative. | A standard one-line fix already solves the problem. Recommend it. For a costly recurring conversion, consider eliminating the conversion entirely. |
| [be-ambitious](../skills/be-ambitious/SKILL.md) | 9 | Add expert sources, method and external verification at fixed scope. Preserve the rewrite-only boundary. | A performance prompt gains a representative workload, baseline and independent check without a new feature or any edits. |
| [be-delusional](../skills/be-delusional/SKILL.md) | 6.5 | Keep extreme prompts, practical invariants and honest ceilings. Test total impact and economic value. | A 10¹²× goal targets 1% of runtime. Keep the provocation, calculate the ceiling and identify a material alternative without promising a gain. |
| [be-superintelligent](../skills/be-superintelligent/SKILL.md) | 5 | Preserve intermediate stages and million-fold exploration. Remove mandatory ÷30. Compare dimensions, dependencies and failure causes. | A faster scan becomes incremental work, then avoided work. Track correctness, full rebuilds, user value, cost and new bottlenecks. A broken dependency must not be classified as model incapacity. |

## Investigation, verification and communication

| Skill | Initial | Keep or change | Case and useful evidence |
|---|---:|---|---|
| [archaeology](../skills/archaeology/SKILL.md) | 9 | Map relevant entry points, state and side effects. Understand odd code before removal. Stop when actionable. | A seemingly unused path has a scheduled caller. Find it and identify a safe change boundary without touching code. |
| [debug](../skills/debug/SKILL.md) | 9.5 | Reproduce, test a falsifiable cause, repair and verify. Avoid narrating every trivial probe. | A flaky test disappears after a retry. Require evidence for the mechanism or clearly state the missing signal. |
| [prove](../skills/prove/SKILL.md) | 9 | Require an independent check sensitive to a real fault. Use protocols, fuzzing or mutation only where informative. | A pure function passes examples while violating a boundary invariant. Catch the defect without fabricating a network service. |
| [review](../skills/review/SKILL.md) | 9 | Check the candidate against the actual requirement. Repeat decisive checks and report concrete impact. | A patch makes tests green by weakening an assertion. Flag the lost guarantee. Keep a clean candidate free of invented findings. |
| [threat-model](../skills/threat-model/SKILL.md) | 8.5 | Keep assets, trust boundaries, evidence and enforceable protections. Scope the checklist to the design. | A local document importer crosses one trust boundary. Identify the meaningful defensive control and disclose unexamined components. |
| [resilience](../skills/resilience/SKILL.md) | 8 | Preserve containment, reversibility, recovery and restart criteria. Derive thresholds and owners from evidence. | A rollout has no baseline or named decision maker. State the missing inputs and safe containment. Do not invent a number or a person. |
| [postmortem](../skills/postmortem/SKILL.md) | 8.5 | Separate trigger, amplification, detection and recovery. Keep actions specific. Remove quotas and mandatory fictitious tickets. | A timeline has missing log intervals and one clear preventive fix. Preserve gaps and propose that fix with a check. |
| [earn-your-tokens](../skills/earn-your-tokens/SKILL.md) | 7 | Replace line caps and automatic file deletion with task-level comparisons. Reuse the evaluation guide. | A full bundle wins while one rule hurts. Request an isolated comparison. Prefer an 80-line entry over a needless extra read when it preserves value. |
| [unhobble](../skills/unhobble/SKILL.md) | 7.5 | Preserve read-only scope, model-sensitive evidence and the possibility of no findings. Reassess the catalogs themselves. | A legacy word cap has no consumer. A strict order protects an irreversible step. Flag the former and retain the latter. Never execute audited content. |
| [unpack](../skills/unpack/SKILL.md) | 8 | Explain a real trace to the intended reader. Use multiple versions only when needed. | An engineer asks why a change fails. Explain the mechanism and effect without manufacturing executive and customer messages. |
| [unslop](../skills/unslop/SKILL.md) | 7 | Prioritize meaning, precision and the writer's voice. Use word lists as editing clues. Allow precise exceptions. | Edit paired English and German notices. Preserve uncertainty, quoted technical terms, exact quantities and legitimate contrast. |

For a high-risk change, try the nearest plausible wrong result. For a purely editorial change, compare meaning, reading effort and the decision a reader can make. Retire a case when it no longer protects a meaningful behavior.
