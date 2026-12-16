# Optional tools

## Watch one pull request

Run `python experiments/pr_watch.py --repo OWNER/REPO --pr 42 --require unit --require lint` with Python 3.10+ and an authenticated GitHub CLI. Supply exact check names for the project. This reads one snapshot. Add `--polls 10 --interval 30` to sample at most ten times, 30 seconds apart. Each query has a 30-second timeout. The command only reads GitHub and prints JSON lines. Pass `--snapshot PATH` instead of the repository and number to inspect one normalized record offline.

The first sample and each changed snapshot produce an event. Only WAIT keeps polling. A quiet final interval leaves the previous WAIT in force.

| Signal | Meaning |
| --- | --- |
| WAIT | Pending, absent or inconclusive evidence. The budget may expire in this state. |
| UPDATE, REVIEW, FIX | Recheck base drift, review feedback or a failed check respectively. |
| READY | Open, current, clean, out of draft, successful rollup and named checks, approved review decision, a current-head approval and no open threads. |
| MERGED, CLOSED | The PR has already reached that state. |
| UNKNOWN | Failed read, incomplete page, ambiguous name or malformed evidence. Investigate before continuing. |

Exit 0 means READY or MERGED. Read the signal to distinguish them. Exit 1 covers other known states. Exit 2 covers invalid arguments and unknown evidence. READY grants no authority. Confirm the exact base and head before any action. The observer cannot verify custom policy, reviewer identity requirements, approval of a particular base revision or external evidence. Repositories without recorded approvals may stay in WAIT. The tool rejects pages over 100 items and duplicate check names. Polling can miss transitions between samples.

Run `python -B experiments/test_pr_watch.py` for offline controls.

## Catalog and menu experiment

This Python 3 script prints a JSON plan. It does not start an agent, load a skill, change a setting or authorize a side effect. Call it only after identifying the applicable task or the current three-option menu.

| Command from the repository root | Result |
| --- | --- |
| `python experiments/selector.py plain` | No catalog and no forced expansion |
| `python experiments/selector.py small` | Review, Debug, Ground, Prove and Stress Test for a narrow engineering request |
| `python experiments/selector.py review` | Direct Review expansion with no unrelated entries |
| `python experiments/selector.py menu "3 + 1 + 3"` | Select 3 and 1 in that order. Publication remains unauthorized. |
| `python experiments/selector.py menu "2 + 5"` | Return null for clarification. No partial selection. |
| `python -B experiments/test_selector.py` | Check all valid sequences through length five, invalid inputs and catalog plans |

The other four methods in the small set also accept direct invocation. A host would have to resolve each name against its own trusted installation. No skill content is distributed here. The menu assumes options 1 compare, 2 draft and 3 propose publication. It accepts a list of IDs separated by spaces, commas or plus signs. It has no context, cancellation history or localized wording. Never apply this to stale menus or to free-form preferences.

## What the experiment found

In four scoped trials using Pi 1.10.0 and GPT-6-Sol high with a separate frozen skill snapshot, a catalog of five names cost 7,012 tokens versus 12,547 with all available descriptions. The smaller catalog had two exact answers versus three. A correct counterexample with an extra label accounts for the difference. Only one target root was read across the two catalogs. For duplicate menu choices the local parser, a single instruction and the full router each passed four examples. The unassisted model repeated identifiers twice.

This comparison measures specific configurations and the deterministic parser. It does not establish that a host can identify these cases automatically, or that five entries suffice for general work. The proposed selector is opt-in. The existing default is unchanged.
