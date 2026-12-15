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

In 1 to 3 sentences, state the decision and why it matters. Use "We propose doing X." during draft and discussion. Use "We do X." once published.

## 2. Context and problem statement

Describe the problem, what must be true when the work is done and what lies outside the scope.

## 3. Considered options and trade-offs

Explain in plain language why we chose this option over realistic alternatives.

### Option A: Name (chosen)

Explain why this works and what we give up.

### Option B: Name

Describe where this helps and why we ruled it out.

### Option C: Do nothing

State what happens if we change nothing.

## 4. Consequences and risks

List ongoing operating costs. State whether this is a one-way or two-way door and which teams, services or contracts it affects.

---

## 5. Design boundaries and failure modes (optional)

Delete sections 5 and 6 for a `two-way-door` decision. Include only the design details reviewers need. For a new system, that can mean the full initial design. For an existing system, describe only what changes and what must stay true. Link to the current project documentation.

### 5.1 Boundaries and invariants

Describe component boundaries, ownership rules, or data flows that change, and list contract invariants. Link to the current OpenAPI or SQL schemas instead of copying them.

### 5.2 Security, failure modes, and observability

State who can do what across each trust boundary. Describe how the system handles timeouts, retries and partial failures. Name the metrics, alerts or checks that verify this behavior.

---

## 6. Migration and rollback constraints (optional)

Delete this section for a `two-way-door` decision. Link to the tracking epic or tickets, such as a GitLab epic or Jira issue, and to the runbooks. Do not copy task lists, dates or runbook steps.

- Rollout constraint: feature flag, canary, or expand-contract migration.
- Abort trigger and revert path: numeric stop condition and how to roll back safely.

---

## Open questions

Resolve each question before merging the decision for publication, or move it to section 4 as an accepted risk.

- [ ] Question 1?

## References

- Link to epics, benchmarks, code specifications or related RFDs.
