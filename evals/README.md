# Test the decision a skill changes

Use the [Agent Workflows suite](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/skill-eval-suite.md). Keep reports outside the skill tree. The [cases](cases.json) test selected high-risk changes. The [catalog checklist](../docs/skill-cases.md) covers the other decisions. Add cases for observed failures, not wording preferences.

For a **text screen**, send only the prompt, never its scoring rule. Compare an unaided answer with the frozen entry files and the candidate entries in separate chats. The entries are supplied outside the user message. This isolates the text actually supplied. No tools, references or reviewers are available to the model. Reorder conditions between tasks. Keep the model, settings and budget fixed. Blind the labels before inspecting answers. Score every clause in the case. A missed requirement fails that case. Flag broken infrastructure or truncated answers separately. Inspect any loss to a passing baseline and retest a correction on another input. A tie favors the cheaper reading path when safeguards survive. A screen on a single model cannot establish a general effect.

For **discovery**, use a fresh catalog and ordinary prompts without naming the candidate. Try a positive, a nearby alternative and a trivial request. Check actual client selections separately from description matching. For **execution**, use independent checks on a disposable workspace. Try one meaningful failure as well as a control. A prompt claiming it would edit correctly provides no evidence about files on disk.

Measure input and output tokens, reference reads, user turns and elapsed time per accepted outcome. Keep incompatible model and client versions separate. Include failed attempts. Inspect each regression even when the average improves. Do not rank skills by text length or reward longer explanations.

## Reproduce a screen

Run the following from the repository root with Git, Python 3.10+ and Node.js. The first command checks standalone references, matching delivery rules and five RFD cases. The second requires a model already loaded on a local Chat Completions server at `127.0.0.1:1234`. Substitute its identifier. Use a fresh output directory for each run.

```sh
python evals/check.py
python evals/screen.py MODEL ../screen-output --case direct --case interactive --case combine
```

Omit the case filters for the full set. The runner reads committed entries from `--old` (default `c0299b1`) and `--new` (default `HEAD`). Provide both revisions in a full clone. Cases come from the current checkout. The default completion cap is 2,600 tokens. Record the server build, model file and context separately. A server alias can point at different weights.

Give a grader only the `blind-*.json` files. Record decisions and evidence before revealing the `key-*.json` mappings. Inspect numeric claims, invented actions and authorization separately. Incomplete triples have no blind file. A fixed sequence makes conditions reproducible, so keep the code and keys away from graders. The original prompt can itself reveal a goal or make a method easy to recognize.

See [results](results.md) for what was tried, which comparisons failed and which conclusions are still open.
