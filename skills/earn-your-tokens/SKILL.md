---
name: earn-your-tokens
description: >-
  Determine which instructions improve an agent's work. Run a fast
  3-block Eudaimonia audit of governance or runbooks, with a Four-Sides diagnosis, Proof Lights, and
  DELETE, PUSH-DOWN, DEMOTE, or KEEP verdicts. Alternatively, enforce
  rules in code and run a blinded ablation study with 9 independent trials.
  USE WHEN: auditing repository governance, AGENTS.md, runbooks, review
  gates, or running blinded ablations to prune agent prose. NOT FOR: cutting code abstractions
  (subtract), test oracles (prove), read-only static audits of prompt patterns
  (unhobble), or logic debates (stress-test).
---

# Earn your tokens, with the Eudaimonia governance audit

Check for two problems. Too little verification lets errors through.
Written instructions alone cannot enforce a rule. Move verifiable claims
into code, types, lint rules and tests. Keep instructions short where
people still need to decide. Test whether those instructions help.

- [references/eudaimonia-principles.md](references/eudaimonia-principles.md) has the governance principles and the Proof Lights `●`, `◐`, `◌`, and `◇`.
- [references/eudaimonia-audit-protocol.md](references/eudaimonia-audit-protocol.md) has the fast 3-block audit protocol.
- [references/ablation-protocol.md](references/ablation-protocol.md) has the blinded ablation protocol.

## Choose the right mode

- **Mode A, Fast Governance & Gate Audit (Eudaimonia), at most 350 words.**
  Use it to audit repository governance, runbooks, review gates, or duplicated documentation,
  or to judge a proposed new rule or template, when a full repository ablation is
  not needed. Follow [references/eudaimonia-audit-protocol.md](references/eudaimonia-audit-protocol.md)
  and emit only three compact blocks:
  1. **Four-Sides Diagnosis.** For each side, `It`, `We`, `I`, and `They`,
     place the subject between deficiency, the Golden Mean, and bureaucratic
     excess.
  2. **Artifact & Gate Verdicts.** Give each artifact `DELETE`, `PUSH-DOWN`,
     `DEMOTE`, or `KEEP` by applying the seven heuristics: Four-Sides Triage,
     Duplication Razor, One-Screen Cap, Scar-Tissue Test, Subtraction-First
     Budget, Poison-Text Audit, and Two-Way Door Fast Path.
  3. **Net Complexity Check.** List what was removed or simplified, what was
     hardened on `It` or `They`, and the human-only remainder with its owner
     and expiry date.

  Do not force a 9-replicate ablation in Mode A.
- **Mode B, Deep Enforce & Blinded Ablation, steps 1 to 4 below.** Use it to
  prune agent-facing repository files and to prove with experiments which
  instructions improve results over a shorter version.

For Mode B, work on a separate branch or worktree so you can reproduce every
cut and every evaluation condition.

## 1. Inventory

Find every agent-facing text file in the repository: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/**`, `.claude/**`, `SKILL.md` and the documentation next to it in each skill, and architecture or specification Markdown written for agents. Skip dependency and build directories such as `node_modules`, `.venv`, `dist`, and `.git`.

For each file, record its path and byte size, and put **every claim** in one of three categories:

- **Restates code.** The claim repeats types, signatures, directory layout, scripts, or configuration that the agent can inspect directly. *Delete* it.
- **Enforceable.** A linter, compiler flag, typed API, CI check, or test can check it mechanically. *Enforce it, then delete* the prose.
- **Irreducible.** A real judgment call or unwritten convention that no automated check can catch. It is worth testing in its shortest useful form.

**Done when** every file you found is listed with its byte size and every claim in it has exactly one category.

## 2. Enforce and prune

Turn every **enforceable** claim into an automated check: a lint rule, type constraint, CI gate, or test. Verify that the check passes on the clean repository and catches a violation. Delete the prose only after the check is live.

Delete all **restates code** prose. Shrink the root instructions to the **irreducible** candidates only.

**Done when** no *restates code* claims remain, every *enforceable* claim had a live, passing check before its prose was deleted, and the byte difference between before and after is recorded.

## 3. Blinded ablation evaluation

Before keeping any remaining instructions or skills, read [`references/ablation-protocol.md`](references/ablation-protocol.md) and run the full protocol.

**Done when** the prune rule was registered before replicate 1, all 9 isolated replicates are complete, three each for conditions `A`, `B`, and `C`, the transcript leak audit is clean, and every replicate has a blinded judge score and an automated probe result.

## 4. Scorecard and final cut

Deliver the scorecard:
- Condition medians and per-replicate scores for `A`, `B`, and `C`, plus probe pass rates.
- Which documentation and skills the replicates opened and which they never opened.
- Specific cases where extra text helped or hurt.
- A keep or delete verdict for every tested document and skill under the pre-registered prune rule.

Delete everything that fails the pre-registered prune rule. Encode every recurring failure mode you saw during the evaluation as a test, type, or lint rule.

**Done when** every failing document and skill is deleted, every recurring failure mode is an executable check, and the final byte count and scorecard are reported.
