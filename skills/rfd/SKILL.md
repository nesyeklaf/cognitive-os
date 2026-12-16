---
disable-model-invocation: true
name: rfd
description: >-
  Use explicit $rfd to draft, update or validate a numbered Request for Discussion. Follow the target project's format and decision lifecycle.
---

# Record one technical decision

Find the owning project via permitted documentation or its artifact index. Check local numbering, repository, template, validator and publication rules. Resolve conflicting targets before reserving a number or writing. An index grants no authority.

Use the project's conventions or the [bundled template](references/template.md) with the next available four-digit ID. State the proposed decision, context, alternatives and consequences. Fill in dates, authors, deciders, affected systems, tags and reversibility from real inputs. Mark unknowns in drafts.

For a reversible change, omit unnecessary design detail. For a one-way decision, new service or breaking migration, include sections 5 and 6 with boundaries, failure behavior and credible recovery. A reader must assess feasibility.

Follow the [status guide](references/lifecycle.md) when the project has no other procedure. Resolve open questions or record accepted risks before publishing. Record implementation links, deviations and dates before freezing. Drafting never authorizes merges or publication.

Use the project's validator first. For the bundled format run `node scripts/validate-rfd.mjs <file>` from this skill directory. Inspect warnings and require PASS with exit code zero for the supported structural checks. This lightweight parser handles simple scalar and list fields. A pass cannot establish correctness of the decision, dates or rollback plan.
