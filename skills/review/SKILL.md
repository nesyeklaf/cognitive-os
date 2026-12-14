---
name: review
description: >-
  Read-only independent verification of a diff, MR/PR, commit range, or
  document against its plan, ticket, or rules. Repeat decisive checks, probe
  risks with a plausible counterexample, explain findings clearly for a
  zero-context engineer, and return an explicit verdict. USE WHEN: reviewing a
  candidate change directly or acting as the fresh reviewer invoked by
  elephant. NOT FOR: fixing code directly, adversarial security threat modeling
  (threat-model), root-cause debugging (debug), approving plans before editing
  (elephant's goldfish), or debating open claims (stress-test).
---

# Review

Read-only verification of a candidate change (diff, commit range, MR/PR, or document). Never edit the candidate, never fix defects yourself, and never post comments to a tracker or forge unless explicitly asked.

## Inputs

- Match the candidate against its base revision, approved plan or ticket (if present), target repository rules, and locked test snapshot.
- When invoked by [elephant](../elephant/SKILL.md), rely only on the neutral inputs provided (rules, plan or examples, base, and diff). Ignore writer rationalizations and prior verdicts.

## Procedure

1. **Inspect the full diff.** Review additions, deletions, untracked files, protected paths, and locked tests. Flag unasked scope creep, silent behavior changes, or weakened checks.
2. **Repeat decisive checks.** Run the key test, build, or validation commands on the exact candidate revision (use an authorized disposable copy if running a check could mutate tracked state). Verify that tests actually distinguish the baseline or a real fault instead of passing vacuously.
3. **Probe risks with a counterexample.** Test every supplied risk plus the sharpest failure mode you spot using a plausible counterexample (edge input, concurrency or state bug, integration gap, or broken rollback).
4. **Explain findings without insider shorthand.** Write every finding for a capable engineer with zero prior context on the repo: state what changed, the exact trigger and mechanism, and the concrete impact if shipped.

## Output

Start with one explicit verdict: **pass**, **request changes** (minor or non-blocking defects), or **block** (broken behavior, missing decisive proof, or rule violation).

Include four short blocks:

- **Candidate:** exact base and head revisions (or file paths and SHAs) reviewed.
- **Checks run:** exact commands executed and observed outcomes.
- **Findings:** ordered by severity. Every blocker must include the smallest reproduction (location, input, expected result, observed result) or the exact missing proof.
- **Not verified:** checks, environments, or paths you could not run, plus remaining risks.
