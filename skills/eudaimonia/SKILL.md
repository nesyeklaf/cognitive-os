---
name: eudaimonia
description: >-
  Prevent slop and bureaucracy (over-process, prose-on-prose LLM gates,
  duplicated docs) across agent workflows, repos, AGENTS.md, runbooks, and
  gates. USE WHEN: auditing repo governance or doc drift, pruning prose-on-prose
  gates, or evaluating new rules/templates. NOT FOR: code abstractions
  (wu-wei), test oracles (pramana), static prompt pattern audits
  (prompt-audit), blinded ablation evals (earn-your-tokens), or logic debates
  (elenchus).
---

# Eudaimonia — Proportionate Proof & Anti-Bureaucracy

Hold the **Golden Mean** between *slop* (under-verification) and *bureaucracy*
(prose pretending to be deterministic).

- [references/principles.md](references/principles.md) · [references/audit-protocol.md](references/audit-protocol.md)

## Core Law & Compression Rule
**Push proof down, keep prose thin, store every fact once.** Only `It` takes
machine proofs (`●`); `We`/`I`/`They` stay short `◐` Cards (**RFDs, never ADRs**)
and runnable procedures.

**Compression Rule (<= 350 words):** Emit only the 3 blocks below—zero template
dumps or repeated facts.

## Workflow
1. **Diagnose:** **Deficiency** (missing contracts) vs. **Excess** (scar-tissue, duplication, LLM theater, MDA trap).
2. **Classify:** `It`/`We`/`I`/`They`, Contract/Procedure/Card, Proof (`●`/`◐`/`◌`/`◇`).
3. **7 Heuristics:** Four-Sides · Duplication · One-Screen · Scar-Tissue · Subtraction · Poison-Text · Two-Way Fast Path.
4. **3-Block Audit:** (1) 4-Sides Diagnosis, (2) Verdicts (`DELETE`/`PUSH-DOWN`/`DEMOTE`/`KEEP`), (3) Net Complexity (Removed, Hardened, Human Remainder + owner/expiry).

*Exceptions:* When editing files directly, push checks to code/CI first (brief note). When combined, merge axes without repeats.
