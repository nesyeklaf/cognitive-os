# Product and software decisions

Use these questions in any order. The numbers are addresses, not gates.
Prerequisites are useful inputs to look for, artifacts are possible places
to find them, and transitions are examples. A warning calls for investigation,
not an automatic stop. Check local skill availability before suggesting a name.

The Artifacts fields are illustrations. See the [artifact guide](artifacts.md)
for when to use a record and how to find its home in a project.

## Frame the opportunity

### 01 · Ideation

- **Purpose:** Turn a suggestion into something worth investigating.
- **Prerequisites:** A person, situation or observation that prompted the idea.
- **Decision:** Whose experience might improve, and in what way?
- **Activities:** Describe a recent occurrence. Remove the proposed technology and see what problem remains.
- **Artifacts:** A short opportunity statement or a sketch of the current workaround.
- **Evidence:** Someone can describe the affected task and an observable difference a change could make.
- **Warning:** The goal is to adopt a tool, with no identifiable beneficiary.
- **Transitions:** Take a testable concern to 02. Set it aside if no meaningful difference can be named.
- **Skills:** `divergence` for alternative framings.

### 02 · Discovery & Research

- **Purpose:** Separate a plausible story from a need worth addressing.
- **Prerequisites:** A target group and a claim about a problem or opportunity.
- **Decision:** Is the effect significant enough to pursue for this group?
- **Activities:** Observe the task, count occurrences and look for people who succeed without the proposed change.
- **Artifacts:** Interview notes, a usage sample or a comparison with existing options.
- **Evidence:** Concrete examples show frequency or severity, with the population and sampling limits stated.
- **Warning:** A sponsor's preferred solution is the only evidence of demand.
- **Transitions:** Reframe at 01 if another problem emerges, test viability at 03, or stop if the need is weak.
- **Skills:** `stress-test` to look for evidence against the claim.

### 03 · Feasibility & Initiation

- **Purpose:** Limit investment until the hardest constraint is understood.
- **Prerequisites:** An expected benefit, resource limits and a plausible approach.
- **Decision:** Is there a viable option worth funding, including a smaller experiment?
- **Activities:** Compare with doing nothing. Probe the assumption most likely to rule the option out under realistic limits.
- **Artifacts:** A cost range, benchmark result or time-boxed experiment proposal.
- **Evidence:** The result falls on a known side of a decision threshold, or a bounded trial can resolve it.
- **Warning:** A demonstration on ideal hardware is treated as proof for constrained devices.
- **Transitions:** Narrow the bet at 02, define behavior at 04 or revisit 06 if the structure drives cost.
- **Skills:** `ground` for external limits, `prove` for a discriminating experiment.

## Design the change

### 04 · Requirements Engineering

- **Purpose:** Establish what people must be able to rely on.
- **Prerequisites:** A user goal, relevant obligations and examples of existing behavior.
- **Decision:** Which outcomes are required, forbidden or deliberately out of scope?
- **Activities:** Compare normal and exceptional cases. Ask the accountable decision maker to resolve incompatible expectations.
- **Artifacts:** Acceptance examples, a quality target or a recorded scope decision.
- **Evidence:** Independent readers predict the same observable result for the disputed example.
- **Warning:** A test encodes one interpretation while an agreed example requires another.
- **Transitions:** Return to 02 for uncertain intent. Explore 05 and 06 in parallel when behavior is clear.
- **Skills:** `work-item` for concrete acceptance examples.

### 05 · Product & Feature Design

- **Purpose:** Make the intended behavior understandable and usable.
- **Prerequisites:** A task, the user's context and a way to recognize success.
- **Decision:** How should people start, track, finish and recover from the task?
- **Activities:** Try a cheap prototype with representative users. Observe hesitation, mistaken restarts and recovery without hints.
- **Artifacts:** A task flow, paper prototype or annotated observation.
- **Evidence:** Users can tell what happened and complete or safely undo the task under realistic conditions.
- **Warning:** The system is correct internally but people act on a different mental model.
- **Transitions:** Revisit 04 if the goal is wrong, coordinate constraints with 06 or validate the interaction at 10.
- **Skills:** `divergence` to compare journeys, `convergence` to narrow a trial.

### 06 · Architecture & System Design

- **Purpose:** Place responsibilities where the system can uphold its guarantees.
- **Prerequisites:** Critical behavior, current boundaries and the failure costs that matter.
- **Decision:** Which component owns each rule, state change and recovery action?
- **Activities:** Trace a request through every entry point. Compare structures when a dependency is slow or unavailable.
- **Artifacts:** A responsibility diagram or a decision record with rejected alternatives.
- **Evidence:** The chosen boundary covers every relevant writer and has a credible recovery path within constraints.
- **Warning:** One client protects a rule that other clients can bypass.
- **Transitions:** Test uncertain cost at 03, renegotiate impossible constraints at 04, or specify interactions at 07.
- **Skills:** `systems` for boundaries, `rfd` for a consequential written decision.

### 07 · Detailed Technical Design

- **Purpose:** Remove ambiguity between collaborating components.
- **Prerequisites:** Known owners, shared interfaces and an example where ordering matters.
- **Decision:** What should each participant observe on success, interruption, replay or conflict?
- **Activities:** Trace state before and after each operation. Compare simultaneous and delayed requests against the rule.
- **Artifacts:** A state table, example exchange or interface contract.
- **Evidence:** Producers and consumers agree on outputs and durable effects for boundary cases.
- **Warning:** Two reasonable implementations could yield different persistent state for the same input.
- **Transitions:** Reassign ownership at 06 if necessary. With a clear contract, plan at 08 or investigate a deviation at 09.
- **Skills:** `stress-test` for conflicting assumptions, `prove` for contract checks.

### 08 · Delivery Planning

- **Purpose:** Choose the smallest useful result that informs the next commitment.
- **Prerequisites:** Desired behavior, dependencies and the biggest remaining uncertainty.
- **Decision:** Which increment should go first, and what would change the order?
- **Activities:** Compare slices by learning value, reversibility and dependencies. Identify who can resolve a real blocker.
- **Artifacts:** An ordered set of examples or a short implementation plan.
- **Evidence:** The first increment has an observable result, a realistic check and a reason to precede the others.
- **Warning:** Every technical layer gets a task but nothing can be exercised until the last one finishes.
- **Transitions:** Clarify contested scope at 04 or move into 09 once the next increment is clear.
- **Skills:** `work-item` for splitting, `elephant` for authorized delivery.

## Build and release

### 09 · Implementation & Integration

- **Purpose:** Make the intended behavior work across real component boundaries.
- **Prerequisites:** A concrete example, a target revision and the relevant integration points.
- **Decision:** Does the assembled change implement the agreed behavior?
- **Activities:** Reproduce the starting behavior and exercise a narrow path through the changed parts with realistic dependencies.
- **Artifacts:** A candidate diff, runnable build or reproduction trace.
- **Evidence:** The target build produces the expected effects at the boundary, with a reproducible check.
- **Warning:** Isolated checks pass but the combined system violates a known rule.
- **Transitions:** Revisit 07 for an ambiguous contract. For a known violation, isolate it here and check the correction at 10.
- **Skills:** `debug` for a reproduced defect, `elephant` for authorized implementation.

### 10 · Verification & Validation

- **Purpose:** Distinguish conformance to a specification from usefulness to people.
- **Prerequisites:** An identifiable candidate, acceptance examples and the task users need to perform.
- **Decision:** What has been verified for this candidate, and what has been validated for its audience?
- **Activities:** Exercise changed paths against a known expectation. Observe task completion separately. Check whether a plausible regression would be caught.
- **Artifacts:** Results tied to a revision and environment, or a session observation tied to a task.
- **Evidence:** Each conclusion names the covered behavior, version or audience and what remains untested.
- **Warning:** Checks on an earlier version are used to vouch for a changed path, or passing tests stand in for user success.
- **Transitions:** Route a defect to 09, confusion to 05 or a missing expectation to 04. Consider exposure at 11 with known limits.
- **Skills:** `prove` for behavioral checks, `review` for an independent inspection.

### 11 · Release & Deployment

- **Purpose:** Introduce a change without exposing more people than intended.
- **Prerequisites:** A candidate, target environment, intended audience and recovery constraints.
- **Decision:** Should exposure start, grow, pause or reverse?
- **Activities:** Distinguish installed versions from enabled features. Check migration compatibility, early warning signals and recovery options.
- **Artifacts:** A deployment receipt, feature configuration or recovery rehearsal.
- **Evidence:** Observations identify the running version, who can use it and whether the agreed limits hold.
- **Warning:** A deployment succeeded but the feature is disabled, or a data change prevents the assumed rollback.
- **Transitions:** Recheck the candidate at 10, address current harm at 12 and examine benefits at 13 once exposed.
- **Skills:** `resilience` for rollout limits and recovery.

## Run, learn and retire

### 12 · Operations & Maintenance

- **Purpose:** Keep the service dependable while it and its dependencies change.
- **Prerequisites:** A running service, affected users and an expectation of normal operation.
- **Decision:** Does anything need immediate containment, restoration or preventive maintenance?
- **Activities:** Assess current impact, distinguish symptoms from causes and verify recovery from the user's side.
- **Artifacts:** An incident timeline, service indicator or recovery drill result.
- **Evidence:** Recent observations cover the affected population and show whether the user-visible failure persists.
- **Warning:** An aggregate looks healthy while one region or customer group remains unable to work.
- **Transitions:** Consider reducing exposure at 11 during harm. After recovery, feed recurring failures into 06 or 09 and assess impact at 13.
- **Skills:** `resilience` during disruption, `postmortem` after recovery.

### 13 · Evaluation & Evolution

- **Purpose:** Learn whether the change delivered its intended benefit.
- **Prerequisites:** A success measure, exposure information and a baseline or credible comparison.
- **Decision:** Keep, expand, revise or withdraw the change?
- **Activities:** Compare similar groups and periods. Check for shifted costs, selection effects and harm hidden by averages.
- **Artifacts:** An outcome comparison, follow-up interview or decision to change direction.
- **Evidence:** The observed difference and its uncertainty support a choice, or show what measurement is still needed.
- **Warning:** Installation, activity or uptime is offered as proof that the original problem improved.
- **Transitions:** Reopen 02 if the need changed, try a revision at 05, expand via 11 or consider retirement at 14.
- **Skills:** `stress-test` for misleading measures, `systems` for effects elsewhere.

### 14 · Retirement

- **Purpose:** End a capability without abandoning users, data or obligations.
- **Prerequisites:** A retirement candidate, known consumers and retention constraints.
- **Decision:** Which parts can be withdrawn, and what still depends on them?
- **Activities:** Check scheduled and indirect consumers, communicate alternatives and confirm migration, retention and recovery responsibilities.
- **Artifacts:** A dependency inventory, transition record or confirmation from a consumer.
- **Evidence:** Checks spanning relevant usage cycles show no required access remains, and outstanding obligations have owners.
- **Warning:** No interactive traffic is mistaken for no dependencies.
- **Transitions:** Keep required paths operating at 12, plan migrations at 08 or finish when independent operation is established.
- **Skills:** `systems` for indirect dependencies, `resilience` for irreversible steps.
