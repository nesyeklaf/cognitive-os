# Implementation plan for all 29 skills

Aim for fewer tokens and interruptions per successful task, clearer language, stronger evidence and less work for the reader. Preserve useful ambition, domain knowledge, recovery paths, permissions and the user's intended outcome. A shorter prompt that loses any of these fails.

This is the plan for the changes after [the review](review.md). The [baseline](evidence.md) records the current behavior. The [skill-by-skill checklist](skill-cases.md) supplies the work queue. The proposed commands below describe target behavior until the corresponding skills ship.

## Order of work

Work in small, independently reversible commits. Keep each changed entry, affected references, usage examples and its relevant checks together. Verify the previous behavior on the same input before judging a change. If a candidate loses a required behavior, revert that slice or restore the missing rule and repeat the failing case.

| Order | Change | Ready to move on when |
|---|---|---|
| 1 | Freeze the baseline. Select the failure, neutral prompt, nearest neighbor and hard check for each slice before editing. Include the old path and a no-skill or short-instruction control. | The original commit and effective inputs can be reproduced. A maintainer can explain what loss would block the change. |
| 2 | Change the risky defaults in `elephant`, `convergence`, `earn-your-tokens` and their references. Apply the priority and risk rules below. | A typo proceeds without a reviewer. A genuine decision or irreversible action retains its real gate. A missing reviewer cannot be reported as a pass. |
| 3 | Change `pick`, its two references, `persistence` and the README together. Separate selection from composition and delivery. | All modes, the combined review case, conflict handling and standalone use work in text. Verify a native dialog only in a host that supports it. |
| 4 | Align `ground`, `stress-test`, `systems`, `subtract`, `unpack` and `unslop`. Replace specialist labels with plain questions. | Single and combined calls preserve uncertainty, mechanisms and user intent in one answer. A requested long review survives a short default. |
| 5 | Redesign the ambition family and `move-37`. Update companion READMEs and examples, including the scale reference. | The examples below expose a new approach, a ceiling and the first useful experiment. No fixed divisor, compulsory novelty or unsupported speed promise remains. |
| 6 | Apply the same editing pass to every remaining skill and its supporting material, including the adapted catalogs in `unhobble`. Use the checklist to revisit earlier slices. | All 29 have a disposition. Common instructions work when installed alone. Optional neighbors, external links, names, licenses and invocation policies have been checked. |
| 7 | Compare the assembled catalog with the frozen baseline. Recheck near neighbors, high-consequence cases and the common reading paths. Update the public usage guide to reflect observed behavior. | Publish only measured claims with versions, failures and limitations. Keep inconclusive results visible. Roll back regressions independently. |

## Rules for every slice

Within host rules and actual authority, resolve conflicts in this order.

1. Preserve permissions, safety, privacy and irreversible boundaries. Distinguish proposing an action from performing it.
2. Honor the requested outcome, scope, audience, destination and stopping point. Keep explicit exclusions.
3. Apply actual project contracts, acceptance criteria and applicable local procedures. A real conflict with the request calls for the smallest decisive clarification.
4. Collect enough independent evidence to support the claim. If a check cannot run, report that gap and its consequences.
5. Choose methods suited to the risk and available tools. Adapt when new evidence changes the plan.
6. Apply style and format preferences last unless a parser, consumer or explicit request requires a particular form.

Use **must** for an actual obligation and explain what depends on it. Use a **default** when an alternative can produce the same result. Offer an **option** only when it helps a decision. A machine-readable schema can require a particular field. An ordinary review can lead with the main finding. A table helps when readers need to compare. Avoid pasting these principles into 29 files.

### Make effort proportional to consequences

Consider the impact of a wrong result, reversibility, uncertainty, data exposure and who bears the cost. A one-line permission change can be critical. A long internal rename can be routine.

| Situation | Least sufficient response |
|---|---|
| Clear, trivial and readily undone | Complete the authorized task. Check the resulting change. No compulsory plan review, ticket or menu. |
| Bounded and reversible | Run the decisive check. Preserve unrelated work. Explain only consequential choices. |
| Meaningful uncertainty or integration risk | Reproduce or inspect the boundary. Test a counterexample. Seek another reviewer if they can resolve a material uncertainty. |
| High impact, difficult recovery or required independent review | Check authority and recovery before exposure. Use an independent reviewer for the consequential decision. If required but unavailable, name the gap and continue safe independent work. |
| Irreversible action, sensitive disclosure or external commitment | Confirm the specific authority and remaining safeguards. Stop only the unauthorized part. An approved plan or choice of skills grants no additional power. |

A second agent should receive the facts, requirement and candidate without the author's preferred verdict. Recheck the affected result after a relevant change. Replace fixed retry quotas with a stop when no new information or authorized path remains, subject to real host limits. Never convert independent review into self-approval.

### Edit for the full reading path

For each paragraph ask what the agent would miss, when it needs the information and which observable mistake it prevents. Preserve exceptions, disconfirming evidence, external formats and recovery steps. Remove repetition, slogans, ceremonial headers and arbitrary counts. Rewrite dense passages before splitting them. Preserve section anchors when referenced or update every caller.

Keep a short always-used example or exception inline. Extract a substantial branch only when ordinary tasks can skip it. Compare entry tokens, expected reference reads, additional calls, repeated context, output size and human turns. Test a cold standalone installation as well as a complete checkout. Readability and task success outrank a smaller file. Keep legal attribution and historical provenance outside routine instructions.

Apply `unhobble` to its own rules too. Check dated model assumptions, redundant warnings, hidden prerequisites, forced delegation, fixed word and section counts, unnecessary sequences, compulsory confidence and examples that bias the answer. Preserve ordering that protects a migration, permission boundary or measurable contract. Reject changes justified only by a linter score.

## Pick should combine outcomes

| Invocation | Proposed behavior |
|---|---|
| `$pick <task>` | Choose the strongest useful approach and proceed within scope. Zero skills is valid. Ask only if the answer changes authority, scope or a consequential choice. |
| `$pick interactive <task>` | Show materially different approaches, recommend one and wait. Accept one or several selections in one reply, with overrides. Do not invent extra options to reach a quota. |
| `$pick everything <task>` | Combine every compatible whole approach for the task. Reuse an existing option set when present. Without a menu, form complementary approaches and proceed. Never load the entire installed catalog just because it exists. |
| `$pick everything 1+3+4` or `1, 3 und 4` after a menu | Use exactly those complete options. Preserve wording, depth, constraints and any outcome with zero skills. Resolve identifiers against the applicable menu only. |

**Composition procedure.** Identify each option's outcome, unique checks, dependencies, exclusions, destination and stop condition. Merge equivalent obligations once. Keep distinct uses of a repeated skill when they cover different artifacts. Verify facts before challenging conclusions. Order by real dependencies. Resolve competing templates into one deliverable. Prefer an explicit user override to a soft default. Ask only about irreconcilable requirements, unknown option IDs or missing decisive inputs. A canceled selection stops that request.

Allow any number of relevant skills. Read shared material once. When the task exceeds available context, stage related work and carry forward only evidence, unmet obligations and limits. Never silently drop a selected outcome or treat a staged check as completed. If the necessary capability is missing, complete the feasible parts and identify what remains. A skill name, a selection or an external destination is never approval to send or publish.

Keep ordinary text selection self-contained. Load dialog details only when needed. A single-choice host must still support combinations in text. Keep the destination rules for explicit artifacts and preserve the existing default to chat for ordinary answers. Remove the mandatory full persistence read for a plain question. Check that the standalone and bundled destination rules agree where both apply.

**Acceptance example.** Option 1 combines systems, stress-test and earn-your-tokens. Option 3 combines ground, stress-test and prove. Option 4 supplies an independent opinion without a skill. Selecting 1+3+4 yields five distinct methods, one supported opinion and one answer. Do not add option 2. Selecting both a plan-only request and actual execution without a clear override must protect the stopping point and clarify the conflict before edits.

## Raise ambition without faking a result

Keep three distinct decisions. `be-ambitious` raises the standard at fixed scope. `be-delusional` pushes a chosen target far enough to force a different search. `be-superintelligent` traces how both the problem and the solution could evolve. Preserve prompt-only modes. A stretch target never authorizes extra work.

### Test whether an extreme target matters

What is the current baseline, unit, denominator and user outcome? Which fraction is addressable? How much does even an infinite local improvement change the whole? What else becomes the bottleneck? Would the change justify build, compute, verification, adoption, maintenance and opportunity costs? Which behavior, quality, safety or fairness invariant must survive? Which measurement would expose a shortcut?

Allow 10×, 10¹²× or an unbounded challenge as a search prompt. Separate the provocation, the credible ceiling and the measured result. If the original target is immaterial, propose a more valuable dimension with a reason. Keep the user's goal and get agreement before changing scope. A negative result that rules out an expensive dead end is useful.

### Explore the intermediate stages

Start at 1×. Explore 10×, 100×, 1,000×, 10,000×, 100,000×, 1,000,000× and useful intermediate stages when the problem warrants it. Keep a meaningful transition even if its ratio is small. If the unit changes, start a new comparison. Do not manufacture a numeric gain for a qualitative change.

For each meaningful transition, name the new capability, mechanism, limiting resource, evidence, cost, risk and first cheap experiment. Ask what could be eliminated, simplified, automated, moved earlier, parallelized or changed at the source. Identify the critical path and the next constraint after each move. Preserve external lead times and mandatory checks. Use deadlines supplied by the problem. Remove compulsory division by 30.

| Dimension | Question that could change the solution |
|---|---|
| Effectiveness | Does the user get the right outcome more often? Could a different product remove the task? |
| Efficiency | What does each successful outcome cost in time, money, compute, tokens and human attention? |
| Scale and capability | What becomes possible at the next order of magnitude? What saturates or fails first? |
| Quality and reliability | What happens in the tail, under failure, or for users absent from the sample? |
| Coordination and adoption | Which handoffs can disappear? Who must learn, trust, verify or operate the result? |
| Economics and reversibility | What is the break-even use level? What is expensive to undo? When should exploration stop? |

For example, consider processing a million unchanged records. Faster loops, batching, parallel workers, incremental updates, checking a trusted change index and avoiding the scan altogether are different stages. Measure full runs and changed records separately. A fast no-change case cannot stand in for a full rebuild. An invalid index must trigger a safe recovery. No stage earns a multiplier without data.

**When progress stalls**, distinguish a false premise, missing decision, wrong metric, bad baseline, poor method, unsuitable tool, broken dependency, absent access, data quality, missing check, infrastructure failure, coordination delay, physical or algorithmic bound, uneconomic return and model limitation. Allow multiple causes and unknowns. Name the observation that separates them, what to try next, what to stop and what would justify a retry. Preserve useful failure history without forcing a new file or recording sensitive prompts.

## Evaluation and learning

Use the [Skill Eval Suite](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/skill-eval-suite.md) and [comparison playbook](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/testing-skills.md). That revision documents procedures. Supply a compatible runner, tasks and checks for each comparison. Keep model transcripts, temporary fixtures and scoring material outside ordinary skill discovery.

1. **L0, structure.** Check manifests, required paths, standalone loading and file counts. Use Reach lint and overlap, Waza check and token counts on individual files. Investigate flags. Skip a scanner that cannot change a decision.
2. **L1, discovery.** Leave the catalog available. Use a positive prompt, its closest neighbor and a routine case. Record what the client actually selects, including abstention. For explicit-only skills, check both ordinary and named invocation.
3. **L2, usefulness.** Compare fresh sessions on identical neutral prompts. Hold input, tools, budget and settings constant. Vary order. Check actual context for leakage. Blind the grading, require evidence, count ties and invalidate broken runs separately. Compare the old skill, candidate and no-skill control where useful. Exclude an unchanged common dependency from any claim about the candidate's effect.
4. **L3, execution.** For edits only, use a disposable starting tree with [independent behavior checks](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/behavior.md). Inject a relevant fault to verify the check when the risk warrants it. Skip tests of preferred phrasing, philosophical labels and the exact number of bullets.

**Scale with the decision.** Screen a promising change on three independent paired tasks. Predeclare failure conditions and scoring before collecting outputs. A required safety, user-intent or correctness failure cannot be offset by a better style score. Expand mixed or consequential results across another task family. For decisions about enforced workflows, use the [four-condition design](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/joint-evaluation.md) to isolate the effect of the skill, the workflow and their interaction. For a single rule, vary that rule. A full-versus-minimal comparison answers a different question.

The earlier large-study proposal would use five tasks each for debugging, refactoring, architecture, performance, review and implementation. Comparing no skill, short guidance, a directed skill and Pick with three repetitions gives 360 runs per configuration. Reserve that design for a catalog-wide decision that merits the cost. A three-per-group binary comparison can score 3/3 versus 0/3 and still yield a two-sided Fisher exact p-value of 0.10 for independent groups. Choose a paired analysis for paired tasks. Report uncertainty, individual regressions and heterogeneous effects.

**Track verified outcomes.** Record task and fixture revisions, client and model identifiers as exposed, reasoning setting, tools, permissions, effective skill versions, run order, outcome, independent checks, false positives, regressions, unintended edits, user turns, time, total tokens and cost including reviewers. Compare cost per accepted result, counting failed attempts too. Report zero successes as such. Avoid averaging away a critical failure.

**Model adaptation.** Start with one shared skill. Distinguish a missing capability from an observed behavior gap. An absent review tool is a host fact. A model omitting a check is a hypothesis until matched trials reproduce it. Compare each configuration against its own control. Retain the smallest conditional instruction only when the benefit repeats on held-out tasks and exceeds its costs. Retest on model, runner or policy changes. Unknown or changing model IDs get the shared default. Never guess ability from a brand, parameter count or marketing tier.

Use accumulated evidence to suggest better defaults by task and risk. Test those suggestions on held-out cases against the simpler policy, including doing nothing. Avoid a new router, daemon, automatic deletion or persistent profiling until the evidence justifies one.
