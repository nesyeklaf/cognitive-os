# Eudaimonia: audit protocol and output shape

Use this output shape whenever you run `eudaimonia` in one of two ways. As a
**design gate**, it runs before someone adds a rule, gate, document, or workflow. As
a **repository or factory audit**, it trims bureaucracy and rebalances verification.

## 1. Golden Mean diagnosis, a three-column check

Before recommending changes, place the subject on the spectrum for each of the four sides:

| Side | Deficiency (Slop / Blind Flight) | Golden Mean (*Eudaimonia*) | Excess (Byzantine Bureaucracy) | Current State |
|---|---|---|---|---|
| **It** | No contracts, example-only tests, "build is green" | Schemas, behavioral laws or oracles, live `verify` loop | Prose specs and LLM judges that try to verify code | *diagnose* |
| **We** | Building without a clear Why or non-goals | One-sentence Why, contract review for One-Way Doors | 500-line specs, 6-section templates for trivial fixes | *diagnose* |
| **I** | Nobody can explain the system without AI | One-screen maps or cards, whiteboard test, focus on the diff | Giant wikis or documentation nobody reads or trusts | *diagnose* |
| **They** | Knowledge that lives only in people's heads, no probes or alerts | Runnable runbooks or scripts, alerts, and 5-line triggers | Long prose runbooks that go stale unnoticed | *diagnose* |

## 2. Artifact and gate verdict table

Assign **exactly one** action to every inspected document, rule, check, or gate:

| Artifact / Rule / Gate | Side | Current Class / Light | Diagnosis (Heuristic Hit) | Action | Concrete Move |
|---|---|---|---|---|---|
| *Example: `Brief prose linter`* | `It` / `We` | Prose-on-Prose Theater (`◐`) | #1 Four-Sides, #7 Fast Path | **`DEMOTE`** | Keep a one-sentence Why and an executable Done; skip it on Two-Way Doors |
| *Example: `Endpoint list in README`* | `It` | Poison Text (`◌`) | #2 Duplication Razor, #6 Poison Text | **`PUSH-DOWN`** | Delete the hand-written list; link to the OpenAPI SSoT or generate the list from it |
| *Example: `Rule H14 in AGENTS.md`* | `It` | Scar-Tissue Rule (`◌`) | #4 Scar-Tissue Test | **`PUSH-DOWN`** | Replace the prose bullet with a lint rule or test; delete the bullet |
| *Example: `Stale architecture doc`* | `I` | `◇ Drift` | #3 One-Screen Cap, #6 Poison Text | **`DELETE`** | Delete it; if needed, replace it with a one-screen living card or diagram |

### Allowed actions
- **`DELETE`.** The item adds noise, duplicates the SSoT, or costs more than the risk it reduces.
- **`PUSH-DOWN`.** The concern is valid but sits in the wrong layer. Convert the prose or LLM gate into a schema, type, behavioral oracle, or runnable script, and delete the prose rule.
- **`DEMOTE`.** A valid `We`, `I`, or `They` concern is dressed up as a hard bureaucratic rule. Shrink it to a one-screen `◐` Human Card with a named owner and expiry date.
- **`KEEP`.** The item already sits at the Golden Mean: proportionate, on the right side, and a single source of truth.

## 3. Net Complexity Check, the mandatory closing block

Every `eudaimonia` run must close with:
- **Removed / Simplified.** An explicit list of the rules, gates, or prose sections deleted or shortened.
- **Hardened (`It` / `They`).** An explicit list of the behavioral checks, contracts, or runnable scripts added or upgraded.
- **Human-Only Remainder (`We` / `I`).** The short cards that stay `◐ Soft` on purpose, with their owners and expiry dates.

> An audit that proposes 3 new rules and deletes 0 has failed its own **Subtraction-First Budget**.
