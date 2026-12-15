# How a Request for Discussion changes

This process draws on Oxide RFD 1, Teleport RFD 0000, MADR, Google design documents and `g3doc`, the DACI decision model, Amazon's one-way and two-way doors, and `llms.txt`.

## 1. Status changes

The diagram uses MR for merge request and PR for pull request.

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> discussion: Open MR/PR for review
    discussion --> published: Approved and merged
    discussion --> rejected: Declined and merged
    published --> implemented: Follow-up MR/PR post-launch
    published --> superseded: Replaced by newer RFD
    implemented --> superseded: Replaced by newer RFD
```

| Value of `status` | Git action | What it means | What agents should do |
|---|---|---|---|
| `draft` | Local branch or draft request | Not ready for review | Ignore it |
| `discussion` | Open request ready for review | Reviewers discuss the proposal in comments | Read it only on request |
| `published` | Merge into the default branch | Approved, implementation pending or underway | Follow the approved decision |
| `implemented` | Merge the follow-up after launch | The frozen record lists deviations and links `related_prs` | Check the project's current architecture documentation |
| `rejected` | Merge with `status: rejected` | The record helps avoid repeating a rejected proposal | Use it to understand why the option was rejected |
| `superseded` | Update in the request for the successor | The replacement must appear in `superseded_by` | Ignore it when assessing the current state |

## 2. Two merge requests

1. Change `status` from `discussion` to `published`. Set `date_decided`, resolve open questions or move accepted risks to section 4, and change "We propose..." to "We do..." in the TL;DR. Merge the approved decision.
2. After launch, make a short follow-up commit. Record any deviations, link `related_prs`, set `date_implemented` and change `status` from `published` to `implemented`. Freeze the file.

## 3. Snapshot versus living documentation

A Request for Discussion explains why the team chose an option at the time. Once the team implements it, keep that record intact.

- For a reversible decision, keep sections 1 to 4 and delete sections 5 and 6.
- For a decision that is hard to reverse, use sections 5 and 6 only for the design boundaries, failure modes and rollback constraints reviewers need. Section 5 can describe the full initial design of a new system. For an existing system, state only what changes and what must stay true.
- Link to the project's current sources instead of copying them into the RFD. For example, a team might keep the architecture in `<product>/docs/`, OpenAPI or SQL schemas and service internals in `<product>/<component>/`, tasks and dates in the issue tracker, and runbooks in the operations guide.

## 4. Repository layout options

Follow the target repository's conventions. These layouts are examples.

- A shared repository can use `rfds/<project>/<NNNN>-<slug>.md` and `rfds/meta/`. Its scripts may generate `INDEX.md` and `llms.txt`.
- A project can keep `TEMPLATE.md` and `docs/<NNNN>-<slug>.md` in its own repository. If the build generates `INDEX.md` and `llms.txt` for this layout, include only published and implemented records.
