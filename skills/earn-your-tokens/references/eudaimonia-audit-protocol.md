# Eudaimonia — Audit Protocol & Output Shape

Use this output shape whenever running `eudaimonia` as a **design gate** (before adding
a rule/gate/doc/workflow) or as a **repo/factory audit** (trimming bureaucracy and
rebalancing verification).

## 1. Golden Mean Diagnosis (3-Column Check)

Locate the subject on the spectrum for each of the four sides before recommending changes:

| Side | Deficiency (Slop / Blind Flight) | Golden Mean (*Eudaimonia*) | Excess (Byzantine Bureaucracy) | Current State |
|---|---|---|---|---|
| **It** | No contracts, example-only tests, "build is green" | Schemas, behavioral laws/oracles, live `verify` loop | Prose specs + LLM judges trying to verify code | *diagnose* |
| **We** | Building without a clear `Why` or non-goals | One-sentence `Why`, One-Way Door contract review | 500-line specs, 6-section templates for trivial fixes | *diagnose* |
| **I** | Nobody can explain the system without AI | One-screen maps/cards, whiteboard test, diff focus | Giant wikis/docs nobody reads or trusts | *diagnose* |
| **They** | Tribal knowledge, no probes or alerts | Runnable runbooks/scripts + alerts + 5-line triggers | Long prose runbooks that silently rot | *diagnose* |

## 2. Artifact & Gate Verdict Table

Assign **exactly one** action to every inspected document, rule, check, or gate:

| Artifact / Rule / Gate | Side | Current Class / Light | Diagnosis (Heuristic Hit) | Action | Concrete Move |
|---|---|---|---|---|---|
| *e.g. `Brief prose linter`* | `It` / `We` | Prose-on-Prose Theater (`◐`) | #1 Four-Sides, #7 Fast Path | **`DEMOTE`** | Keep 1-sentence `Why` + executable Done; skip on Two-Way Doors |
| *e.g. `Endpoint list in README`* | `It` | Poison Text (`◌`) | #2 Duplication Razor, #6 Poison Text | **`PUSH-DOWN`** | Delete hand-written list; link or generate from OpenAPI SSoT |
| *e.g. `Rule H14 in AGENTS.md`* | `It` | Scar-Tissue Rule (`◌`) | #4 Scar-Tissue Test | **`PUSH-DOWN`** | Replace prose bullet with lint/test; delete bullet |
| *e.g. `Stale architecture doc`* | `I` | `◇ Drift` | #3 One-Screen Cap, #6 Poison Text | **`DELETE`** | Delete; replace with 1-screen living card or diagram if needed |

### Allowed Actions
- **`DELETE`**: Adds noise, duplicates SSoT, or costs more than the risk it mitigates.
- **`PUSH-DOWN`**: Valid concern, wrong layer—convert prose/LLM gate into a schema, type, behavioral oracle, or runnable script, and delete the prose rule.
- **`DEMOTE`**: Valid `We`/`I`/`They` concern wrapped in fake hard bureaucracy—shrink to a one-screen `◐` Human Card with explicit owner/expiry.
- **`KEEP`**: Already at the Golden Mean (proportionate, right side, single source of truth).

## 3. Net Complexity Check (Mandatory Closing Block)

Every `eudaimonia` run must close with:
- **Removed / Simplified:** explicit list of rules, gates, or prose sections deleted or shortened.
- **Hardened (`It` / `They`):** explicit list of behavioral checks, contracts, or runnable scripts added/upgraded.
- **Human-Only Remainder (`We` / `I`):** the short cards that remain intentionally `◐ Soft`, with who owns them and when they expire.

> Rule of thumb: If an audit proposes adding 3 new rules and deleting 0, the audit itself has failed the **Subtraction-First Budget**.
