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

A Request for Discussion records one technical decision in a numbered Markdown file. It starts as a draft. After publication and implementation, the record freezes.

Before choosing a repository or claiming a number, check the originating project's artifact index. Follow permitted links from its README and documentation home, if used. Find the RFD repository and folder for this project or component. Use a component's own entry before the project default. If the project has no index, follow its established conventions.

Check the target repository's `README.md` and `TEMPLATE.md` for paths, numbering, frontmatter keys and index scripts. If the index is inaccessible, sources disagree or you cannot verify the location, describe the problem without revealing restricted details. Ask the owner before claiming a number or writing. An index entry grants no write permission.

- Template: [references/template.md](references/template.md)
- Lifecycle and snapshot boundary: [references/lifecycle.md](references/lifecycle.md)
- Validator: [scripts/validate-rfd.mjs](scripts/validate-rfd.mjs)

## Workflow

1. **Claim the next four-digit number** under the target repository's rules. See the [example layouts](references/lifecycle.md#4-repository-layout-options).
2. **Size by reversibility.**
   - Two-way-door decision: keep Sections 1 to 4 and delete Sections 5 and 6.
   - One-way-door change, new service, or breaking migration: keep Sections 5 and 6 to capture the design boundaries, failure modes, and rollback constraints needed to approve the decision. Link to [current documentation and work items](references/lifecycle.md#3-snapshot-versus-living-documentation) instead of copying them.
3. **Draft from the template.** Use the target repo's `TEMPLATE.md` (or [references/template.md](references/template.md)). Fill in `status`, `affects`, `authors`, `deciders`, and `reversibility`. Write the TL;DR as "We propose..." while in `draft` or `discussion`, and switch to "We do..." when moving to `published`.
4. **Run the two-MR lifecycle.** MR 1 merges the approved decision as `published` with `date_decided` set and all open questions resolved or moved to Section 4. After launch, MR 2 notes any deviations, links `related_prs`, sets `date_implemented` and `status: implemented`, and freezes the RFD.

## Verification

Run the target repository's RFD validator if one exists, or run [scripts/validate-rfd.mjs](scripts/validate-rfd.mjs) from this skill's directory:

```bash
node <path-to-validate-rfd.mjs> <rfd-file.md>
```

Expected result: exit code `0` (`PASS`).
