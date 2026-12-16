# Pi follow-up to the local evaluation

The [earlier screen](results.md) used local models and injected instructions. A separate development screen used stock Pi 1.10.0, `openai-codex/gpt-6-sol` and high reasoning. The Agent Workflows checkout contains the reproducible runner, per-case records and caveats under `evals/pi/`. Treat the two experiments separately.

## Choosing the level of assistance

| Need | Start here | Evidence or caution |
|---|---|---|
| A direct transformation | Plain request | All variants translated the control correctly. |
| A predictable omission | Add a short instruction describing the required observation | On 29 development tasks the hint used 36,331 tokens across all turns versus 34,743 without guidance. |
| A specific method | Invoke that skill directly | At 7de9658, 25 of 29 responses covered all four task-specific checks with literal excerpts from a same-model judge. Vanilla covered 16, with one additional disputed quotation. |
| Choosing an investigation | `/skill:pick interactive` | A task can need a decision before action. Cancellation or an unselected edit must survive composition. |
| Multiple complementary outcomes | `/skill:pick everything` | The final combined case preserved rates, review time and judgment. Three small changes cost 74,548 tokens via Everything and 21,403 unassisted in the earlier file comparison. |

The catalog screen used one example per skill. The grader sometimes misclassified adequate answers. These are exploratory signals. A response that covers a rubric can still violate a word limit or make an unsupported claim. For a consequential change, verify the outcome separately.

## Changes retained

- **Agile, Persistence and RFD.** Pi's explicit-only flag preserved direct calls. Across six matched requests it reduced total tokens from 18,596 to 8,798 and duplicate reads from four to zero. A similar Lifecycle trial lost a decision criterion. Leave that one available in the catalog.
- **Archaeology and Unhobble.** Keep self-contained advice within the supplied evidence. A broader investigation can still use the full reference catalogs. Avoided reads varied significantly.
- **Debug and Prove.** Ask what each explanation predicts for the same experiment. Derive equality from the requirement. A candidate got the 4,096-byte inclusive limit wrong. After revision four exact boundary cases passed, as they did in the other two conditions. Keep a direct check for the original failure.
- **Pick.** Treat a complete attached entry as already read. This cannot guarantee the host will skip a fetch. Measure the actual tool calls.

The previous risk-based Elephant remains. Earlier versions requiring a fresh plan reviewer blocked both authorized documentation edits in the workspace check. A proposed follow-up also lost the distinction between an approved private edit and a blocked import. The release retained the more reliable wording. Subtract also kept its previous implementation.

## Architecture choice

Use the [existing standalone folders](../docs/architecture.md) as the portable default. Agent Workflows includes an offline composition prototype that validates selected numbers and scope, preserves method-free outcomes, and deduplicates repeated steps before generating a short instruction. It runs only when explicitly invoked. A development trial carried irrelevant version language into a logistics question. Generalized the affected reminder and preserved the original test input. No background service, automatic profile or extension is installed.

For scale, measure total cost per verified result. An explicit-only instruction can avoid a repeated read. A deterministic check can avoid an entire grading call. A previously verified outcome can avoid a rerun only when inputs, authority, dependencies and the required result are unchanged. Recheck after drift. Cache hits or fewer tokens alone do not prove a better decision.
