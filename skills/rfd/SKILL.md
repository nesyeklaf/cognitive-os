---
name: rfd
description: >-
  Draft, update, and validate numbered Requests for Discussion (RFDs) with YAML
  frontmatter, optional design and rollback sections for one-way-door changes,
  and a two-MR lifecycle from draft to frozen implemented record. USE WHEN:
  explicitly asked to draft, update, or validate an RFD (/rfd or $rfd). NOT
  FOR: clarity critiques (unpack), logic audits (stress-test), or doc pruning
  (earn-your-tokens).
---

# Request for discussion (RFD)

One numbered Markdown file carries a technical decision from `draft` through `published` to a frozen `implemented` record. Inspect the target repository's `README.md` and `TEMPLATE.md` first so paths, frontmatter keys, and index scripts match local conventions.

- Template: [references/template.md](references/template.md)
- Lifecycle and snapshot boundary: [references/lifecycle.md](references/lifecycle.md)
- Validator: [scripts/validate-rfd.mjs](scripts/validate-rfd.mjs)

## Workflow

1. **Match repo layout and claim the next ID.** Check the target repo (`rfds/<project>/<NNNN>-<slug>.md` in a multi-project RFD repo, or `docs/<NNNN>-<slug>.md` in a single repo) and claim the next 4-digit number.
2. **Size by reversibility.**
   - Two-way-door decision: keep Sections 1 to 4 and delete Sections 5 and 6.
   - One-way-door change, new service, or breaking migration: keep Sections 5 and 6 to capture the design boundaries, failure modes, and rollback constraints needed to approve the decision. Keep living architecture in `<product>/docs/`, mutable schemas in `<product>/<component>/`, and tasks or runbooks in the issue tracker, linked rather than copied.
3. **Draft from the template.** Use the target repo's `TEMPLATE.md` (or [references/template.md](references/template.md)). Fill in `status`, `affects`, `authors`, `deciders`, and `reversibility`. Write the TL;DR as "We propose..." while in `draft` or `discussion`, and switch to "We do..." when moving to `published`.
4. **Run the two-MR lifecycle.** MR 1 merges the approved decision as `published` with `date_decided` set and all open questions resolved or moved to Section 4. After launch, MR 2 notes any deviations, links `related_prs`, sets `date_implemented` and `status: implemented`, and freezes the RFD.

## Verification

Run the target repository's RFD validator if one exists, or run [scripts/validate-rfd.mjs](scripts/validate-rfd.mjs) from this skill's directory:

```bash
node <path-to-validate-rfd.mjs> <rfd-file.md>
```

Expected result: exit code `0` (`PASS`).
