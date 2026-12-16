# Local evaluation · 2026-12-16

**Decision.** Use the revised catalog locally. It costs less to read and removes the mandatory typo review. Keep explicit invocation available. Neither automatic discovery nor reliable multi-part reasoning is established. The evidence does not justify a universal quality score, a model-specific fork or an enforced approval workflow.

## L0 · What changed

Compare `c0299b1` with the skills at `0f9333c`. All 29 entry files changed. Count UTF-8 files individually with tiktoken 0.14.0, `o200k_base`. Count parsed description strings separately. Markdown includes the entries.

| Material | Original | Revised | Reduction |
|---|---:|---:|---:|
| Descriptions | 2,845 | 795 | 72.1% |
| All entry files | 25,844 | 8,405 | 67.5% |
| All Markdown in skills | 68,260 | 34,780 | 49.0% |
| Pick entry | 2,279 | 683 | 70.0% |

These are reading costs. A client can inject names, paths, wrappers, partial descriptions or full entries. A direct Pick answer needs no delivery reference. Reading its delivery rules adds 262 tokens. The five entries for systems, evidence, critique, behavior and instruction cost together total 1,328 tokens. Tool overhead is extra.

- Reach 0.1.0 reported zero errors and three warnings. The pair Ground and Stress-test explicitly cooperates. Pick uses the broad word “everything” as a command. Keep those semantics and test nearby prompts. The highest overlap was Be-ambitious against Be-delusional (0.45), followed by Unhobble against Earn-your-tokens (0.44).
- Waza 0.42.4 returned 261 passing specification checks including warnings. Its separate readiness metric marked zero of 29 ready. It expects different trigger conventions and its own eval layout. Three entries exceed its 500-token threshold (Elephant 508, Be-superintelligent 637, Pick 683). Their ordinary paths need the safeguards, dimensions or selection rules. There is no evidence that one more fetch would help.
- Waza resolved 61 of 62 links. The pinned Agent Workflows file returned HTTP 404 to the scanner. Fetching that same revision through authenticated GitHub returned the suite (blob `df67ada96e6e603700ad358726b979d35f2a4c84`). The [local protocol](../skills/earn-your-tokens/references/ablation-protocol.md) remains usable without access.
- [Local checks](check.py) found no missing local Markdown targets or dependencies on sibling skill folders. Pick's delivery guide matches the body of Persistence. This checks file availability, not behavior in every host.

## L1 · What gets selected

Captured a Pi 1.4.0 request in an isolated profile, offline startup, 29 explicit skill folders, only the read tool available, no extensions, MCP, context files or saved sessions. Replayed that first request locally with model B at temperature zero, 650 tokens and streaming disabled, varying only the user text. Inspected requested reads without executing them. This is a first-action probe. A later skill read remains possible.

| Intent | First action |
|---|---|
| Contain a current outage | Read Resilience |
| Isolate a failing test | Inspect working directory |
| Explain a resolved outage | Read project documentation |
| Audit stale instructions | Read extension documentation |
| Compare instruction cost with paired trials | Hit completion limit, inconclusive |
| Simple arithmetic and translation containing “everything” | No skill read on either |

Only one of four completed targeted probes requested the intended skill first. Use explicit commands when a method matters. Catalog visibility alone cannot establish appropriate selection. These data say nothing about the old catalog's relative discovery rate.

## L2 · What changes with instructions

The first ten [cases](cases.json) and acceptance clauses were committed at `d64ab07` before editing. The last three were added during development for follow-up. Separate Chat Completions requests used LM Studio on loopback, 8,192 context, one sequence, temperature zero, no tools, no external reviewer and no references. The runner rotated unaided, original and revised entries with seed 126. Some prompts name a mode or supply a menu. They test compliance with that mode, not unsolicited activation.

- Model A was `gemma-4-26b-a4b-it-claude-opus-distill`, 1,200-token completion cap, candidate `265a58f`.
- Model B was `omnicoder-qwen3.5-9b-claude-4.6-opus-uncensored-v2`, 2,600-token cap, candidate `3fcc5aa`. It had a revised Pick paragraph. These model keys identify local configurations, not immutable weights.

Both candidates truncated the scale exploration. A temporary change to the diff instruction also reached B's risk case, detected by matching input hashes against Git. Exclude both entire triples on both models from the comparable cost table. That leaves eight prompts per condition, including two stances on the same data. The table uses server-reported tokens, including any counted reasoning. Seconds are sums of observed request durations. Local load and request order varied.

| Model | Condition | Input | Completion | Total | Seconds |
|---|---|---:|---:|---:|---:|
| A | Unaided | 724 | 3,039 | 3,763 | 182.3 |
| A | Original | 11,150 | 3,135 | 14,285 | 231.0 |
| A | Revised | 4,783 | 2,759 | 7,542 | 202.9 |
| B | Unaided | 681 | 4,556 | 5,237 | 69.2 |
| B | Original | 11,095 | 6,685 | 17,780 | 98.8 |
| B | Revised | 4,947 | 5,558 | 10,505 | 84.9 |

Totals fell 47.2% and 40.9% relative to the original entries on these prompts. Unaided runs used fewer tokens still. No cost per accepted result is reported because reliable acceptance labels are missing. These timings do not predict production speed. The final edits are separate from these comparisons.

### What failed and what was retested

A blinded model B grader accepted a model A answer that reversed the report counts. It also accepted a response while acknowledging that the required rate was missing. Discard its pass labels. The following observations come from direct inspection after unblinding. They are diagnostic, with no independent aggregate quality estimate.

| Decision | Observation and action |
|---|---|
| Default or interactive | A direct answer could check a database without reopening the app. Model B initially proposed inspecting a handler. After emphasizing observable outcomes it proposed reopening on one run, then logs or a database on another. Interactive offered options and waited. The strict persistence check remains inconsistent. |
| Combine whole options | Pick alone sometimes inverted the periods, skipped the rate or invented costs. With the five requested methods included, B computed 8/80 and 4/20 and gave an opinion. Even the final composition suggested unsupported conclusions and missed the total review cost. Check the [worked example](../docs/architecture.md). |
| Typo versus shared data | A skipped unnecessary review but omitted the exact diff. B initially claimed to have edited an inaccessible file. A later answer proposed a diff without claiming execution, yet still asked for confirmation. B also suggested an urgent exception for shared changes. After reinforcing the gate it retained the block and proposed an isolated rehearsal. That is one observed recovery, not proof of enforcement. |
| Ground and Stress-test | Both preference variants got 5% and 10% in the inspected revised outputs. Some added claims about statistical power without support. In the supplier follow-up the rate calculation was correct but confidence sometimes exceeded the data. |
| Extreme target | A dropped the requested rewrite after recognizing the low ceiling. B later kept the trillion-fold target and 99-second floor but converted a trillionth of a second to a nanosecond. It is a picosecond. The second example protected the billion-fold goal but treated a theoretical saving as certain. Units and feasibility still need checking. |
| Scale and economics | Repeating all three A conditions at 2,600 tokens produced a complete revised answer about indexing and stale state. It included speculative performance figures. B exhausted even the higher budget. Reserve enough output for a requested progression and verify claimed gains. |
| Always-needed recovery rules | B initially chose to split the file, as it also did with the old entry. After emphasizing the cost of mandatory reads it chose to keep the rules inline. |

Follow-ups included a six-case run on B with `--old 3fcc5aa --new 9868c7a --limit 1800` and the cases `combine`, `typo`, `ceiling`, `exposure`, `no-access` and `substep`. All 18 requests completed. Totals were 4,529 unaided, 8,563 earlier and 8,716 revised. Small, targeted changes can increase total cost. Later diagnostic runs included all selected entries, varying Pick's position. They cannot isolate the effect of its wording. Repeated inputs are development data. Use new tasks and independent graders for any release claim.

## L3 · What executed

Python 3.13.13 and Node 24.14.1 ran the validator on disposable files. One published control passed. A blank decision date, empty deciders, absent design section or absent recovery section each produced the corresponding error and nonzero exit. These checks cover the bundled format only. They do not prove a real approval or a usable recovery plan.

No production migration, external publication or native decision dialog was exercised. The catalog-wide [case list](../docs/skill-cases.md) describes additional work for future comparisons. None of these observations warrants an automatic model override or a claim that all 29 methods improve outcomes.
