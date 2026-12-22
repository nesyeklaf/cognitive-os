# How Cognitive OS makes a decision

Pick selects and combines skills based on what the user wants to achieve. Each skill describes a method. The host controls tools and permissions. Independent checks establish what actually happened.

## One task, one answer

Suppose a user asks for a design review of a proposed release process, a check of the evidence and an independent opinion. The user rules out a rewrite. Combining only the skill names would drop the opinion because no skill covers it. Pasting three reports together would repeat evidence and could leave the reader with conflicting conclusions.

Pick handles the request in this order:

1. Keep the requested decision, exclusions, constraints, destination and stopping point. Preserve the selected option numbers while resolving the current menu. Ignore duplicates.
2. Identify the evidence needed for each outcome. Combine overlapping checks. Preserve independent confirmation where it serves a purpose.
3. Put prerequisites first. For example, check the original counts and period before interpreting a rate. Compare plausible explanations and review costs before recommending a policy.
4. Act only within scope. When editing is disputed, continue the authorized analysis. Keep actual approval, privacy and recovery requirements ahead of convenience.
5. Check every requested outcome against the response or resulting files. State what could not be verified. Apply style preferences last, unless a consumer requires a specific format.

With eight reports across 80 releases followed by four across 20, reports per release rose from 0.10 to 0.20. These rates count reports, not affected releases. One release can generate several reports. A 20-minute review on each of 20 releases costs 400 person-minutes for one reviewer. Check severity, reporting practices, change size, comparable periods and avoided losses before attributing a benefit. The numbers justify questioning the claim. They cannot establish that the review caused harm. The [screen](../evals/results.md) shows why even a clear instruction needs independent verification.

## Why this structure

| Design | Benefit | Cost or failure mode | Decision |
|---|---|---|---|
| One permanent instruction file | Predictable availability | Every task pays the reading cost. Unrelated rules compete. | Keep project-specific requirements in the project. |
| Independent skills with optional composition | Users can choose skills directly and usually install one folder. | A model can miss a skill or a selected outcome. | Use this design. Test selection separately from how well the agent follows the instructions. |
| Shared library of small instruction fragments | One edit updates many skills. | Installing one skill alone can leave files missing. Each use requires another fetch. | Keep common steps inline. Check that the two delivery guides agree. |
| Compiled menu with a typed result | A host can preserve exact choices, exclusions and pending decisions. | More client integration and fragile schemas. Text replies still need interpretation. | Use a native form only when it represents the choice. Preserve a text path. |
| Mandatory workflow engine | Enforces reproducible sequencing and records evidence. | Slows trivial work and may create false confidence in a bad gate. | Enforce concrete project invariants in the relevant tools. Keep judgment in the task. |
| Learned routing by task and environment | Could reduce unnecessary context and missed checks. | Cold start, drift, sensitive data and mistaken correlations. | Require repeated, held-out benefit over explicit selection and abstention first. |

Work Item is an exception to single-folder installation. It reads Unslop's writing rules rather than keeping a second copy. [Install both folders together](../README.md#install).

A parser can check whether a published record has a decision date. It cannot certify who approved the decision. A script can compare file hashes and check a broken fixture. It cannot determine that a migration is economically worthwhile. Keep executable constraints near the artifact, and test a failure that the check must catch. The [local checks](../evals/check.py) and [comparison runner](../evals/screen.py) need no installation in an agent's skill directory.

## Beyond shorter prompts

Consider a future system with one million repeated verification requests. Use one fixed denominator, the number of full, expensive reruns needed to answer them correctly. The table sets target budgets for an experiment. Each row starts from the same million requests. No row predicts elapsed time, token savings or quality. New work to prove equivalence, index decisions and check freshness counts against the business case.

| Target | Full runs allowed | Necessary change | First way to disprove it |
|---|---:|---|---|
| 1× | 1,000,000 | Record the actual workload, decisions and unknowns. | Audit whether a recorded pass means a user outcome succeeded. |
| 10× | 100,000 | Deduplicate identical requests inside a trusted scope. | Count unique inputs including revision and policy. More than 100,000 unique inputs defeats exact reuse. |
| 100× | 10,000 | Use deterministic checks for routine, decidable properties. | Inject missing fields, stale timestamps and plausible wrong values. An undetected invalid result blocks that shortcut. |
| 1,000× | 1,000 | Reuse unaffected evidence using a dependency graph. | Perturb shared dependencies, model settings and external data. Compare with full recomputation. |
| 10,000× | 100 | Move stable guarantees into a producer or build contract. | Try bypass paths and incompatible consumers. Measure residual exceptions. |
| 100,000× | 10 | Verify a batch through shared evidence and independently checked exceptions. | Introduce a rare failure affecting only one tenant. Require isolation and recovery. |
| 1,000,000× | 1 | Prove all requests depend on one immutable, authorized result. | Any distinct permission, input, version, expiry or decision can invalidate the target. |

A unique design discussion may have no reusable evidence. One million identical reads of an immutable artifact might. Never share private data or approval across scopes. Stale or incomplete dependency information requires fresh verification. Keep a test that can invalidate the reuse mechanism. If the full path takes fraction `f` of end-to-end time, eliminating it can speed up that serial task by at most `1/(1-f)` with everything else fixed. If that fraction is tiny, even a million-fold local speedup barely changes total latency.

Measure useful outcomes per unit of attention, tail latency, failed changes, cost per verified success and who carries maintenance. For a fixed build cost `B`, avoided cost per run `A` and new recurring cost `R`, simple break-even requires more than `B/(A-R)` runs with `A > R`. Include review, failures, recovery, storage and invalidation. If an invariant fails, cost cannot justify deployment.

## Adapt only on evidence

Use an explicit task or observed failure to propose a change. A missing tool is a capability constraint. A skipped step is an observation about one run. Compare matched cases and a nearby negative under the same client, model revision, context, tools, policy and budget. Keep the shared default for unknown configurations. Test each candidate on fresh tasks, including abstention. Reject a policy that weakens a required gate or increases total cost without a compensating user benefit.

An initial experiment needs only opt-in, sanitized records of the task class, verified outcome, effort, revisions and failed checks. Keep raw prompts and private paths out of shared reports. Run a candidate in observation mode first, compare it with direct invocation and with doing nothing, then review the differences. Make it easy to revert. A routing recommendation cannot authorize an edit. No background collection, daemon or automatic rewriting is installed.
