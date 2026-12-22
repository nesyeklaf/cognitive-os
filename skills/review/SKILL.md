---
disable-model-invocation: false
name: review
description: >-
  Review a diff, commit range or document against requirements without editing. For merge requests, pull requests and questions like "Ist das mergebar?", check actual test coverage and report only merge blockers. Use stress-test for an open claim.
---

# Review a candidate

Identify the exact candidate and base, applicable rules, requirements and acceptance evidence. For an independent check, use neutral inputs without the author's justification or earlier verdict. Disclose missing access or independence.

Inspect the full change including untracked files, deletions, protected paths and modifications to tests. Look for out-of-scope behavior, suppressed failures, weaker assertions, skipped checks and fixture-specific shortcuts. Test stated risks and the most consequential plausible counterexample.

Repeat decisive checks on the reviewed version. Use an authorized disposable copy if a check could alter tracked state. Confirm critical checks detect the original failure or a representative fault. For documents check meaning and references. Avoid claiming results from other revisions.

Before reporting a defect, try to disprove it. Check the strongest alternative explanation against the code and tests. Distinguish binding requirements from guidance. For a departure from a guide, check the ticket, current templates and comparable implementations. Accept justified differences. Precedent alone cannot waive a requirement.

Never edit the candidate or post externally unless separately authorized.

## Merge readiness

Use this mode for merge and pull requests unless the user asks for a broader critique.

Derive the expected scenarios and platforms from the requirements and diff. Match each changed behavior to an assertion that would catch a regression. Read job logs and reports for the tested revision. Check what actually ran, what skipped and which failures the pipeline tolerates. For Ansible roles, see [Molecule and Goss](references/ansible.md).

Check job rules before treating an absent job as missing coverage. A release job may run only on tags. Comparable runs can explain the design but cannot prove this revision works. Distinguish branch tests from tests on the combined revision with the current target. A clean merge proves no runtime behavior.

Lead with a technical recommendation. Report only blockers: a concrete failure introduced or exposed by the change, a binding requirement it violates, or missing proof required for acceptance. If access prevents a verdict, say what you could not verify rather than claiming a defect. Otherwise, when no blocker remains, recommend approval. State formal merge conditions such as outstanding approvals separately.

Support the verdict with the decisive checks and their limits. For each blocker give the location, trigger, failure mechanism, impact and smallest fix or missing proof. Omit optional improvements and unrelated debt.

## Other reviews

Lead with pass, request changes or block. Report concrete defects within the requested scope, their location, trigger, impact and the shortest reproduction or missing evidence. State what you checked and what remains uncertain. Do not invent findings.
