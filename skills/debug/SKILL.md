---
name: debug
description: >-
  Isolate the root cause of a bug before editing code. Reproduce first, narrow
  the failing scope, test one falsifiable hypothesis at a time, and close with
  a root-cause fix plus regression test. USE WHEN: investigating a failing
  test, runtime error, regression, flaky check, or broken build. NOT FOR: live
  incident containment (resilience), designing test suites or wire rigs (prove),
  mapping an unfamiliar repo before feature work (archaeology), or read-only
  diff verification (review).
---

# Debug

Find the root cause of a failure before changing production code. Never make shotgun edits across multiple files hoping the error disappears.

## Core rules

1. **Reproduce first.** Capture the exact command, input, revision, and observed error before touching source files. If you cannot reproduce the failure locally, name the exact missing signal or environment detail instead of guessing.
2. **Shrink the failing scope.** Cut away unrelated code, inputs, or commits (`git bisect`, minimal test case, single component run) until only the failing path remains.
3. **State one falsifiable hypothesis at a time.** Before every probe or edit, name the suspected mechanism, what observation confirms it, and what observation rules it out. Revert probes that do not confirm the hypothesis.
4. **Fix the root cause and lock a regression check.** Do not patch only the visible symptom (such as silencing an error or adding an arbitrary retry). Add or tighten the smallest test that fails before the fix and passes after.

## Output

Keep the final report compact and verifiable:

- **Reproduction:** exact command, input, and observed versus expected output.
- **Root cause:** exact `file:line` and mechanism, plus key hypotheses ruled out along the way.
- **Fix and proof:** what changed, and the exact regression test output before and after the fix.
- **Not verified:** environments, paths, or related callers not checked.
