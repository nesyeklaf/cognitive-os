---
name: review
description: >-
  Independently verify a diff, merge request (MR), pull request (PR), commit
  range, or document against its plan, ticket, or rules, without editing it.
  Repeat decisive checks, probe risks with a plausible counterexample, explain
  findings for an engineer with no prior context, and return an explicit
  verdict. USE WHEN: reviewing a candidate change directly or acting as the
  fresh reviewer invoked by elephant. NOT FOR: fixing code directly,
  adversarial security threat modeling (threat-model), root-cause debugging
  (debug), approving plans before editing (elephant's goldfish), or debating
  open claims (stress-test).
---

# Review

Check the proposed change against its requirements. Never edit the candidate or fix defects yourself. Never post comments to a tracker or forge unless someone explicitly asks.

## Inputs

- Compare the candidate with its base revision, the approved plan or ticket if one exists, the target repository's rules, and the locked test snapshot.
- When [elephant](../elephant/SKILL.md) invokes this skill, use only the neutral inputs it provides: rules, plan or examples, base, and diff. Ignore the author's justifications and earlier verdicts.

## Procedure

1. **Inspect the full diff.** Review additions, deletions, untracked files, protected paths, and locked tests. Flag work outside the agreed scope, silent behavior changes, and weakened checks.
2. **Repeat decisive checks.** Run the key test, build, or validation commands on the exact candidate revision. If a check could change tracked state, run it in an authorized disposable copy. Confirm that the tests fail on the baseline or on a real fault instead of passing vacuously.
3. **Probe risks with a counterexample.** Test every supplied risk, and the sharpest failure mode you find, with a plausible counterexample: an edge input, a concurrency or state bug, an integration gap, or a broken rollback.
4. **Explain findings without insider shorthand.** Write every finding for a capable engineer with no prior context on the repository. State what changed, the exact trigger and mechanism, and the concrete impact if it ships.

## Output

Start with one explicit verdict:

- **pass**
- **request changes** for minor or non-blocking defects
- **block** for broken behavior, missing decisive proof, or a rule violation

Include four short blocks:

- **Candidate:** the exact base and head revisions reviewed, or the file paths and SHAs.
- **Checks run:** the exact commands executed and their observed outcomes.
- **Findings:** ordered by severity. Every blocker includes the smallest reproduction, with location, input, expected result, and observed result, or names the exact missing proof.
- **Not verified:** checks, environments, or paths you could not run, and the remaining risks.
