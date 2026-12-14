---
name: rfd
description: >-
  Draft, reconcile, and validate unified AI-ready Requests for Discussion
  (RFDs) with strike-first sizing, YAML frontmatter, 2-tier design specs, and
  2-PR anti-rot lifecycle. USE WHEN: explicitly asked to draft, reconcile, or
  validate an RFD (/rfd or $rfd). NOT FOR: clarity critiques (phronesis), logic
  audits (elenchus), or doc pruning (eudaimonia).
metadata:
  invocation: manual-preferred
  kill-date: "2027-01-09"
---

# RFD — Unified AI-Ready Request for Discussion

One numbered Markdown file carries a decision from `draft` to `implemented`
(RFDs only, never separate ADRs or RFCs). Inspect the target repo's
`readme.md` first to match local paths and frontmatter conventions.

- Template: [references/template.md](references/template.md)
- Lifecycle & 2-tier rule: [references/lifecycle.md](references/lifecycle.md)
- Validator: [scripts/validate-rfd.mjs](scripts/validate-rfd.mjs)

## Workflow
1. **Repo Seam & ID:** Check layout (`adr`: `rfd/<project>/<NNNN>-<slug>.md`;
   standalone: `docs/<NNNN>-<slug>.md`). Claim next 4-digit ID.
2. **Strike-First Sizing:**
   - *Two-Way Door:* Sections 1–4 only; delete Sections 5–6.
   - *One-Way Door / service / migration:* Keep Sections 5–6; put specs >2 pages
     in `<code-repo>/docs/specs/` and link from Section 5.
3. **Draft:** Use [references/template.md](references/template.md); set
   `status`, `affects`, `authors`, `deciders`, `reversibility`, and tense-matched
   TL;DR (`We propose…` vs. `We do…`).
4. **2-PR Anti-Rot:** PR 1 merges `published`; PR 2 reconciles deltas, links
   `related_prs`, sets `implemented`.

## Verification
Run `node ~/.agents/skills/rfd/scripts/validate-rfd.mjs <file>` (exit `0`).
