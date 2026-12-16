# Cognitive OS review · 16 December 2026

**Keep the library. Make each instruction earn its cost on a real task.** The most valuable skills change what an agent observes or tests. The weakest rules make the agent perform a ritual even when it cannot change the decision.

This is a review of [c0299b1](https://github.com/nesyeklaf/cognitive-os/tree/c0299b18deb7e12743b76fe2ce94a3f266caf2f6). It separates observations, judgments and the maintainer's decisions. The [research notes](evidence.md) give the measurements and their limits. These documents are for maintainers. Agents do not need to load them to use a skill.

## What should survive a rewrite

The unit of value is a mistake avoided or a better decision at an acceptable cost. A skill can change the odds that an agent uses an ability it already has. It cannot grant permissions, create isolation, guarantee independence or enforce a rule through prose alone. The client supplies the model, tools, context and execution boundaries.

| What an agent needs | What to keep | What to remove |
|---|---|---|
| A clear outcome | Who benefits, what must change, what must stay true | Mandatory restatement of an unambiguous request |
| Real constraints | Existing interfaces, resources, permissions and project rules | Imagined deadlines, reviewers, ticket requirements and defaults presented as policy |
| Independent evidence | Primary sources, counterexamples, failing checks, observed outcomes | Confidence based on a fluent explanation or a second opinion alone |
| Permission to disagree | Strongest alternative, evidence against the preferred answer, what would change the verdict | Flattery, compulsory opposition and guesses about someone's motives |
| Freedom to adapt | A method when order protects correctness, otherwise an outcome and a stop condition | Fixed sequences, quotas and output templates for judgment calls |
| Continuity | Actual state, failed approaches and the next decisive action | Reopening an entire catalog or reciting a history that cannot change the next step |

For example, to check that a simulated agent uses only its observations, construct two worlds with different hidden states. Hold visible history, internal state and random seed fixed. Compare decisions, then deliberately let one hidden value influence the decision in a disposable copy. The test should catch it. This is the useful combination of `systems`, `stress-test` and `prove`. The user needs the result and its limits, not three reports.

## Where the system works against itself

| Finding at the reviewed revision | Consequence | Decision |
|---|---|---|
| [Elephant requires fresh approval even for a typo](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/elephant/SKILL.md#L18-L33). [Earn your tokens recommends a fast path](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/earn-your-tokens/references/eudaimonia-principles.md#L69-L70). | A missing reviewer can halt harmless work. A reviewer who sees the author's conclusions can repeat their mistake. | Remove unconditional review. Require real independence when the risk or project warrants it. Preserve authority and checks. |
| [Unhobble flags arbitrary caps, scripts and delegation](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/unhobble/references/prompt-patterns.md#L38-L69). Seven entry files use 350 words in some mode. | The agent can satisfy the format while omitting uncertainty, a failure or a necessary check. | Audit every skill, including imported ones. Keep precise formats where a reader, parser or external contract depends on them. |
| [The one-screen heuristic](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/earn-your-tokens/references/eudaimonia-principles.md#L61-L62) treats length as evidence of poor structure. Nine entry files exceed 60 lines including metadata. | Moving 20 always-needed lines into a reference can add a tool call, latency and a missing-file failure without saving context. | Judge the common reading path. Keep 80 clear lines together when that is cheaper. Cut duplication and wording before splitting by actual use. |
| [Stress-test demands certainty of tone](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/stress-test/SKILL.md#L19-L37). [Ground distinguishes evidence from inference](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/ground/SKILL.md#L16-L30). | A firm verdict can conceal that the decisive fact is unknown. | Combine the methods. Verify the premise, challenge the inference, name the strongest alternative and the observation that would reverse the conclusion. Retain both direct entry points. |
| [Pick assumes a single option and defines composition only to four skills](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/pick/SKILL.md#L15-L60). | A real request selected options 1, 3 and 4. Two triples shared one skill, leaving five distinct skills plus a direct opinion. A skill-only union would lose the opinion. | Combine outcomes first. Make automatic selection the default, interactive selection explicit, and whole-option composition possible without a numeric cap. |
| [The evaluation compares bundles](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/earn-your-tokens/references/ablation-protocol.md#L21-L44) but [asks for file-level decisions](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/earn-your-tokens/SKILL.md#L75-L87). | A bundle can hide one large gain and several losses. Opening a file does not establish its causal effect. | Test the candidate separately. Keep the unmodified baseline. Treat small trials as screens. Never delete files automatically on the strength of a bundle score. |

### Why these conflicts accumulate

A failure prompts a new rule. The rule creates more choices and exceptions. A second rule coordinates them. Reviewers then reward complete templates because those are easy to see. The original failure can remain. Fix this loop by identifying the observable failure first, removing a conflicting instruction and checking the smallest alternative on the same task.

Also watch where cost moves. A shorter prompt can increase tool traffic. Fewer user questions can hide a consequential assumption. More autonomous work can increase recovery cost. A well-structured report can make it harder to find the answer. Count the cost to the reader, the agent and the operator.

## Preserve ambition without inventing evidence

The initial review rated `be-superintelligent` poorly for ceremony. The maintainer reports that it delivered the greatest practical benefit by revealing intermediate stages all the way to a million-fold change. Both judgments can be true. **Keep the search range and improve the questions.** One person's repeated experience is a reason to preserve the capability and test it, not a population-wide effect estimate.

- **Depth** (`be-ambitious`). Keep the scope. Ask what an expert would inspect, what original material to use, which method fits and how someone else could tell whether it worked.
- **Extreme target** (`be-delusional`). Preserve deliberately unreasonable targets, including a trillion-fold provocation. Require a meaningful outcome, baseline, invariant, bottleneck, cost and cheapest disconfirming observation. A useful impossibility result can beat a large local speedup.
- **Evolution** (`be-superintelligent`). Explore how the problem itself changes across orders of magnitude. Replace mandatory division by 30 with dependency analysis. Examine efficiency, effectiveness, scale, quality, human effort, adoption, risk and operating cost where relevant. Include a way to abandon a bad bet.
- **Reframing** (`move-37`). Preserve the strongest conventional solution. Show where an unusual move wins and how it fails. Allow no novel survivor. A metaphor from game search does not supply an independent value function.

If a sequential 90-day project spends 40 days on coding, eliminating coding alone leaves 50 days. The ceiling is 1.8× under those assumptions. Ask which other dependencies can disappear, overlap, be automated or be simplified. If a local stage takes 1% of runtime, even infinite local speedup yields at most 1/0.99 ≈ 1.01× overall. A better question may be whether the user needs that work at all.

## What to keep outside the normal reading path

Keep origins, licenses and method history accessible. Translate labels such as Holon, Elenchus, Stoa, Ma, Pramana, Eudaimonia, Kairos and Zhengming into the decision a reader must make. Preserve source credit for [all six adaptations](../THIRD_PARTY_LICENSES.md). A name can aid recall, but it does not establish that the method works.

Prefer ordinary language, one answer, a visible limit on certainty and the freedom to finish routine work. Aim for excellent performance on every skill. The original 7.5/10 overall impression and individual ratings were editorial judgments. They cannot establish a baseline success rate. The strongest counterargument to simplification is that a longer procedure may prevent a rare expensive failure. Keep it when a realistic counterexample shows what the shorter version loses.
