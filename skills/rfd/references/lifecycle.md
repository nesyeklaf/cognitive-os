# RFD Lifecycle, 2-Tier Rule & AI Readiness

Synthesized from Oxide RFD 1, Teleport RFD 0000, MADR, Google Design Docs, DACI, Amazon Type 1/Type 2 Doors, and `llms.txt`.

## 1. Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> discussion: Open MR/PR for review
    discussion --> published: Approved & Merged
    discussion --> rejected: Declined & Merged (historical record)
    published --> implemented: Follow-up PR post-launch
    published --> superseded: Replaced by newer RFD
    implemented --> superseded: Replaced by newer RFD
```

| Status | Git Action | Meaning for Humans | Meaning for AI Agents |
|---|---|---|---|
| `draft` | Local branch or Draft MR/PR | Work in progress; not ready for feedback | Ignore completely |
| `discussion` | Open MR/PR (Ready for Review) | Active proposal; review happens in MR/PR comments | Load only if explicitly asked |
| `published` | Merged to default branch | Decision final; implementation pending/active | **Active Spec / Guardrail** |
| `implemented` | Follow-up MR/PR merged post-launch | Shipped; deviations reconciled; `related_prs` linked | **Authoritative System Truth** |
| `rejected` | Merged with `status: rejected` | Declined; prevents re-litigating the same idea | Historical negative context |
| `superseded` | Updated via successor RFD's MR/PR | Replaced (`superseded_by` required) | Ignore for current state |

## 2. Two-PR Anti-Rot Mechanism
1. **PR 1 (`discussion` → `published`):** Merges the approved decision and plan.
2. **PR 2 (`published` → `implemented`):** Short post-launch commit reconciling real-world deviations, linking `related_prs`, setting `date_implemented`, and updating TL;DR to factual present tense (*"We do X."*).

## 3. Two-Tier Rule for Design Docs
- **80–90% of cases (Small/Medium):** Technical design lives inside Section 5 of the RFD.
- **10–20% of cases (Large specs > 2 pages):** Keep the architectural decision & boundaries in the RFD; place detailed OpenAPI specs, SQL migrations, or protocol docs in `<target-repo>/docs/specs/` and link from Section 5.

## 4. Repository Layout Options
- **Multi-project RFD repo:** Uses `rfds/<project>/<NNNN>-<slug>.md` and `rfds/meta/` (plus generated `INDEX.md` and `llms.txt`). Check the target repo's `README.md` and template before opening a PR/MR; reconcile frontmatter (`status` vs. Oxide `state`) with repo conventions.
- **Standalone single-repo `rfds`:** Uses `TEMPLATE.md`, `docs/<NNNN>-<slug>.md`, plus CI-generated `INDEX.md` and `llms.txt` (filtered strictly to `status: published | implemented`, grouped by `affects`).
