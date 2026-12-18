---
disable-model-invocation: true
name: review
description: >-
  Check a proposed diff, commit range or document independently against requirements. Report concrete defects without editing. Use stress-test for an open claim.
---

# Review a candidate

Identify the exact candidate and base, applicable rules, requirements and acceptance evidence. For an independent check, use neutral inputs without the author's justification or earlier verdict. Disclose missing access or independence.

Inspect the full change including untracked files, deletions, protected paths and modifications to tests. Look for out-of-scope behavior, suppressed failures, weaker assertions, skipped checks and fixture-specific shortcuts. Test stated risks and the most consequential plausible counterexample.

Repeat decisive checks on the reviewed version. Use an authorized disposable copy if a check could alter tracked state. Confirm critical checks detect the original failure or a representative fault. For documents check meaning and references. Avoid claiming results from other revisions.

Lead with pass, request changes for nonblocking defects, or block for broken behavior, a rule violation or missing required proof. Explain each finding by location, trigger, mechanism and impact. Include the smallest reproduction or missing evidence, actual checks and remaining gaps. A clean candidate needs no invented findings. Never edit the candidate or post externally unless separately authorized.
