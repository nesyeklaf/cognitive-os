# Optional catalog and menu experiment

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
