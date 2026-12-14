---
id: RFD-0000
title: "Short title"
status: draft # draft | discussion | published | implemented | rejected | superseded
date_created: YYYY-MM-DD
date_decided: null # Date MR merged
date_implemented: null # Date updated post-launch
authors: ["@name"]
deciders: ["@name1", "@name2"]
affects: ["repo-a", "service-b"] # Affected projects, or "all"
tags: ["architecture"]
reversibility: two-way-door # two-way-door | one-way-door
discussion: "" # Merge request URL
supersedes: null # Example: meta/RFD-0001
superseded_by: null
related_prs: [] # Implementation MR URLs
---

# RFD-0000: Short title

## 1. TL;DR and decision

State what we are deciding and why in 1 to 3 sentences. Use "We propose doing X." while in draft or discussion, and switch to "We do X." once published.

## 2. Context and problem statement

Describe the problem we are solving, what must be true when this is done, and what we are explicitly leaving out.

## 3. Considered options and trade-offs

Explain why we picked this option over realistic alternatives in plain prose.

### Option A: Name (chosen)

Explain why this works and which trade-offs we accept.

### Option B: Name

Explain where this helps and why we ruled it out.

### Option C: Do nothing

Explain what happens if we keep the status quo.

## 4. Consequences and risks

List ongoing operational costs, whether the decision is a one-way or two-way door, and which teams, services, or contracts are affected.

---

## 5. Design boundaries and failure modes (optional)

Delete Sections 5 and 6 for two-way-door decisions. Include only the design snapshot needed to review this choice. For a new system, that can be the full planned initial design. For an existing system, cover only what changes and which invariants must hold. Living docs and full schemas stay in `<product>/docs/` and `<product>/<component>/`.

### 5.1 Boundaries and invariants

Describe component boundaries, ownership rules, or data flows that change, and list contract invariants. Link full OpenAPI or SQL schemas in the code repo instead of copying them.

### 5.2 Security, failure modes, and observability

Cover who can do what across trust boundaries, how the system behaves on timeouts, retries, or partial failures, and which metrics, alerts, or checks verify behavior.

---

## 6. Migration and rollback constraints (optional)

Delete for two-way-door decisions. Link the tracking epic, tickets, and runbooks instead of copying task lists, dates, or runbook steps.

- Tracking epic or tickets: link to GitLab epic or Jira issue.
- Rollout constraint: feature flag, canary, or expand-contract migration.
- Abort trigger and revert path: numeric stop condition and how to roll back safely.

---

## Open questions

Resolve these before merging to published, or move unresolved items to Section 4 as accepted risks.

- [ ] Question 1?

## References

- Links to epics, benchmarks, code specs, or related RFDs.
