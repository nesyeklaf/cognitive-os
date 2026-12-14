---
name: earn-your-tokens
description: >-
  Prevent prose bureaucracy and prove what agent-facing text earns its context
  window. Supports both fast 3-block Eudaimonia governance/runbook audits
  (Four-Sides diagnosis, Proof Lights, DELETE/PUSH-DOWN/DEMOTE/KEEP verdicts)
  and full code/lint enforcement with 9-replicate blinded ablation evals. USE
  WHEN: auditing repo governance, AGENTS.md, runbooks, review gates, or
  running blinded ablations to prune agent prose. NOT FOR: code abstraction
  cutting (subtract), test oracles (prove), read-only static prompt pattern
  audits (unhobble), or logic debates (stress-test).
---

# Earn Your Tokens (with Eudaimonia Governance Audit)

Hold the **Golden Mean** between *slop* (under-verification) and *bureaucracy* (prose pretending to be deterministic): push verifiable proof down into code, types, lints, and tests, keep irreducible human prose thin, and prove empirically what earns its context window.

- Governance principles & Proof Lights (`●`/`◐`/`◌`/`◇`): [references/eudaimonia-principles.md](references/eudaimonia-principles.md)
- Fast 3-block audit protocol: [references/eudaimonia-audit-protocol.md](references/eudaimonia-audit-protocol.md)
- Blinded ablation protocol: [references/ablation-protocol.md](references/ablation-protocol.md)

## Choose the right mode

- **Mode A — Fast Governance & Gate Audit (Eudaimonia, <= 350 words):** Use when auditing repo governance, runbooks, review gates, duplicated docs, or evaluating a proposed new rule/template without running a full repo ablation. Follow [references/eudaimonia-audit-protocol.md](references/eudaimonia-audit-protocol.md) and emit only three compact blocks: (1) **Four-Sides Diagnosis** (`It`/`We`/`I`/`They`: deficiency vs. Golden Mean vs. bureaucracy excess), (2) **Artifact & Gate Verdicts** (`DELETE` / `PUSH-DOWN` / `DEMOTE` / `KEEP` applying the Seven Heuristics: Four-Sides, Duplication Razor, One-Screen Cap, Scar-Tissue Test, Subtraction-First Budget, Poison-Text Audit, Two-Way Fast Path), and (3) **Net Complexity Check** (Removed/Simplified, Hardened on `It`/`They`, Human-Only Remainder with owner/expiry). Do not force a 9-replicate ablation in Mode A.
- **Mode B — Deep Enforce & Blinded Ablation (Steps 1 to 4 below):** Use when actively pruning agent-facing repo files and proving empirically which irreducible prose beats a smaller baseline.

Work on a dedicated branch or worktree for Mode B so every cut and eval condition stays reproducible.

## 1. Inventory

Find every agent-facing text file in the repo (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/**`, `.claude/**`, `SKILL.md` and sibling skill docs, and architecture/spec markdown docs written for agents). Skip dependency and build directories (`node_modules`, `.venv`, `dist`, `.git`).

For each file, record its path, byte size, and classify **every claim** into one of three buckets:

- **Restates code** — duplicates types, signatures, directory layout, scripts, or config the environment already answers. Action: *delete*.
- **Enforceable** — mechanically checkable by a linter, compiler flag, typed API, CI check, or test. Action: *enforce, then delete*.
- **Irreducible** — a genuine judgment call or unwritten convention no automated check can catch. Action: *candidate to keep, tightened to bare essentials*.

**Done when:** every discovered file is listed with its byte size and every claim inside it is assigned to one bucket.

## 2. Enforce and prune

Convert every **enforceable** claim into an automated check (lint rule, type constraint, CI gate, or test) and verify the check passes on the clean repo and catches a violation. Only after the check is live, delete its prose.

Delete all **restates code** prose. Shrink root instructions to the **irreducible** candidates only.

**Done when:** zero *restates code* claims remain, every *enforceable* claim has a live passing check before its prose is deleted, and the before/after byte delta is recorded.

## 3. Blinded ablation eval

Before keeping any remaining instructions or skills, read [`references/ablation-protocol.md`](references/ablation-protocol.md) and execute the full protocol.

**Done when:** the prune rule is pre-registered before replicate 1, all 9 isolated replicates (`A`/`B`/`C` × 3) are completed, the transcript leak audit is clean, and every replicate has a blinded judge score and automated probe result.

## 4. Scorecard and final cut

Deliver the scorecard:
- Condition medians and per-replicate scores (`A` vs `B` vs `C`) plus probe pass rates.
- Which docs and skills were opened vs. never opened across replicates.
- Specific cases where extra text helped or hurt.
- Keep/delete verdict for every tested surface under the pre-registered prune rule.

Delete everything that fails the pre-registered prune rule. Encode every recurring failure mode observed during the eval as a test, type, or lint rule.

**Done when:** every failing surface is deleted, every recurring failure mode is encoded as an executable check, and the final byte count and scorecard are reported.
