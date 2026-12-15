---
name: debug
description: >-
  Isolate the root cause of a bug before editing code. Reproduce first, narrow
  the failing scope, test one falsifiable hypothesis at a time, and finish with
  a root-cause fix and a regression test. USE WHEN: investigating a failing
  test, runtime error, regression, flaky check, or broken build. NOT FOR: live
  incident containment (resilience), designing test suites or live protocol
  test rigs (prove), mapping an unfamiliar repository before feature work
  (archaeology), or read-only diff verification (review).
---

# Debug

Find the root cause of a failure before you change production code. Never edit several files at random in the hope that the error disappears.

## Core rules

1. **Reproduce first.** Capture the exact command, input, revision, and observed error before you touch source files. If you cannot reproduce the failure locally, name the exact missing signal or environment detail instead of guessing.
2. **Shrink the failing scope.** Remove unrelated code, inputs, or commits until only the failing path remains. Use `git bisect`, a minimal test case, or a run of a single component.
3. **State one falsifiable hypothesis at a time.** Before every probe or edit, name the suspected mechanism, the observation that would confirm it, and the observation that would rule it out. Revert probes that do not confirm the hypothesis.
4. **Fix the root cause and add a regression check.** Do not patch only the visible symptom, for example by silencing an error or adding an arbitrary retry. Add or tighten the smallest test that fails before the fix and passes after it.

## Output

Keep the final report compact and verifiable:

- **Reproduction:** exact command, input, and observed versus expected output.
- **Root cause:** exact `file:line` and mechanism, and the main hypotheses you ruled out.
- **Fix and proof:** what changed, and the exact regression test output before and after the fix.
- **Not verified:** environments, paths, or related callers that you did not check.
