# RFD lifecycle and snapshot boundary

Synthesized from Oxide RFD 1, Teleport RFD 0000, MADR, Google design docs and `g3doc`, DACI, Amazon one-way and two-way doors, and `llms.txt`.

## 1. Lifecycle state machine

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

| Status | Git action | Meaning for humans | Meaning for coding agents |
|---|---|---|---|
| `draft` | Local branch or draft MR/PR | Work in progress, not ready for review | Ignore |
| `discussion` | Open MR/PR ready for review | Active proposal under review in MR/PR comments | Load only if asked |
| `published` | Merged to default branch | Decision approved, implementation pending or active | Active approved decision |
| `implemented` | Post-launch follow-up MR/PR merged | Shipped, deviations noted, `related_prs` linked, frozen | Frozen decision record; check the project's current architecture documentation |
| `rejected` | Merged with `status: rejected` | Declined; kept so rejected ideas are not re-litigated | Historical negative context |
| `superseded` | Updated in the successor RFD's MR/PR | Replaced (`superseded_by` required) | Ignore for current state |

## 2. Two-MR lifecycle

1. **MR 1 (`discussion` to `published`):** Merges the approved decision, sets `date_decided`, closes open questions (or moves accepted risks to Section 4), and switches the TL;DR from "We propose..." to present tense ("We do...").
2. **MR 2 (`published` to `implemented`):** Short post-launch commit that notes any real-world deviations, links `related_prs`, sets `date_implemented`, and freezes the file.

## 3. Snapshot versus living documentation

An RFD records why a decision was made at one point in time. Once `implemented`, it freezes and is not maintained as a living doc.

- **Two-way-door decisions:** Keep Sections 1 to 4 and delete Sections 5 and 6.
- **One-way-door decisions:** Keep Sections 5 and 6 to hold only the design boundaries, failure modes, and rollback constraints needed to review the choice. For a greenfield system, Section 5 may cover the planned initial design; for an existing system, include only what changes and which invariants must hold.
- Link to the project's current sources instead of copying them into the RFD. For example, a team might keep the architecture in `<product>/docs/`, OpenAPI or SQL schemas and service internals in `<product>/<component>/`, tasks and dates in the issue tracker, and runbooks in the operations guide.

## 4. Repository layout options

Follow the target repository's conventions. These layouts are examples.

- A shared repository can use `rfds/<project>/<NNNN>-<slug>.md` and `rfds/meta/`. Its scripts may generate `INDEX.md` and `llms.txt`.
- A project can keep `TEMPLATE.md` and `docs/<NNNN>-<slug>.md` in its own repository. If the build generates `INDEX.md` and `llms.txt` for this layout, include only published and implemented records.
