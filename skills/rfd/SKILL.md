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

# Request for Discussion

Record one technical decision in a numbered Markdown file. Start with a draft. Freeze the record after publication and implementation.

## Find the right repository

Before choosing a repository or claiming a number, follow permitted links from the originating project's README and documentation home to its artifact index. Look up the repository and folder for Requests for Discussion. Prefer the component's entry over the project default. If there is no index, follow the project's conventions.

Check the target repository's `README.md` and `TEMPLATE.md` for paths, numbering, metadata keys and index scripts. If you cannot access the index, the sources disagree or you cannot verify the location, ask the owner before claiming a number or writing. Explain the problem without revealing restricted details. An index entry grants no write permission.

## Workflow

1. Claim the next four-digit number under the target repository's rules. See the [example layouts](references/lifecycle.md#4-repository-layout-options).
2. Decide [how much design detail to include](references/lifecycle.md#3-snapshot-versus-living-documentation). For a reversible decision with `reversibility: two-way-door`, keep sections 1 to 4 and delete sections 5 and 6. For a `one-way-door` decision, new service or breaking migration, keep sections 5 and 6. Describe the design boundaries, failure modes and rollback constraints needed for approval. Link to current documentation and work items instead of copying them.
3. Use the target repository's `TEMPLATE.md` or the [bundled template](references/template.md). Fill in `status`, `affects`, `authors`, `deciders` and `reversibility`. Write "We propose..." in the TL;DR when `status` is `draft` or `discussion`. Switch to "We do..." when `status` changes to `published`.
4. Use [two merge requests](references/lifecycle.md). Resolve all open questions or move them to section 4 as accepted risks. In the first merge request, publish the approved decision with `status: published` and `date_decided` set. After launch, use the second merge request to record deviations, link `related_prs`, set `date_implemented` and `status: implemented`, and freeze the record.

## Verification

Run the target repository's validator if it has one. Otherwise, run the [bundled validator](scripts/validate-rfd.mjs) from this skill's directory:

```bash
node <path-to-validate-rfd.mjs> <rfd-file.md>
```

Check for `PASS` and exit code `0`.
