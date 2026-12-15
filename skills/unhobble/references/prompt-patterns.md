# Prompt audit anti-pattern catalog

Reference for Step 4 of [`prompt-procedure.md`](prompt-procedure.md). Check every candidate match against [`prompt-keep-list.md`](prompt-keep-list.md) before you record a finding. Run **Signals** case-insensitively, except the all-caps signals (`MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT`, `STEP [0-9]`, `OCR`).

---

## Group 1. Dated prompt text

### 1a. Pressure language (boosters and hedges)

State each requirement once, at normal emphasis. Older models were harder to steer and needed shouting. Frontier models follow system instructions closely, so inflated emphasis causes over-triggering, rigid behavior, and extra tool calls and output. The model reads leftover hedges such as `"try to"` and `"if possible"` literally, as permission to skip requirements.

| Before (written for older models) | After (frontier models) |
|---|---|
| `CRITICAL: You MUST use this tool when...` | `Use this tool when...` |
| `IMPORTANT: NEVER do X` (repeated throughout the prompt) | State the 1 or 2 real constraints plainly, with the reason |
| `If in doubt, use [tool]` / `Default to [tool]` | Delete it, or write `Use [tool] when it improves X` |
| `Be thorough. Do not be lazy. Do not stop early.` | Delete generic boosters. Keep a stop-early line only when the target model is known to stop early on this workload, and rewrite it to name the concrete stop to avoid. Keep lines that name specific steps to try before giving up (keep list #11) |
| `Try to include a summary if possible` (where the summary is actually required) | `Include a summary.` |
| `You have a tendency to over-X...` / `Don't be too verbose` | State the desired behavior positively: `Keep responses to the length the question needs.` |
| `Be extra cautious on this task.` / `A demanding editor will read this.` | Name the actual risk and action (`Deleting records can't be undone; confirm the IDs first.`) or the real audience (`Write plainly for a general reader.`) |

When you remove a booster, note once in the report, not in the diff: if reasoning looks shallow after the cleanup, raise the model's `effort` or reasoning-effort setting, measured on evaluations, instead of adding the shouting back.

**Signals:** density of all-caps `MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT`; `!!`; emphasis without an adjacent `"because"`; `try to|if possible|ideally` on real requirements; `you (tend to|often|sometimes)`; `don't be too [adjective]`; `(be|stay) (extra|very|especially) (careful|cautious)`; `demanding (editor|reader|reviewer)`.

### 1b. Scaffolds replaced by API or model features

Replace these with the feature instead of rewording them. In coding-agent configuration files where the user does not write request code, still `remove` or `rewrite` the prose workaround. Propose a parameter replacement only if that agent supports a frontmatter field for it, such as `effort` or `model`. Never propose edits to request code for a configuration file. Leave keywords that the coding agent itself parses as configuration.

| Workaround in prompt or request code | Replacement |
|---|---|
| `"Think step by step"`, instructions for `<scratchpad>`, `<thinking>`, or `<brainstorm>` tags | Native thinking or reasoning mode plus the `effort` parameter. On reasoning models, tag instructions make the model write its reasoning twice, as extra output tokens |
| `"Use the think tool to plan"` / `"plan before acting"` | Delete. Frontier models plan natively, and these lines cause over-planning. If the model is still over-eager, lower `effort` |
| Prose that steers thinking depth (`"think harder"`, `"think less"`, `"don't overthink"`, `"do not think"`) | The provider's `effort` or reasoning-effort parameter. Prose rarely overrides always-on reasoning cleanly |
| `"Show your thinking"`, or required reasoning fields (`reasoning`, `thinking`, `trace`) in JSON or tool inputs. This row excludes user-facing worked explanations that the product delivers | Read the provider's thinking or reasoning blocks through the API, or ask for a short user-facing explanation of the answer. On some frontier models, demanding a reproduction of internal reasoning can trigger refusals |
| Assistant-turn prefill (`{"role": "assistant", "content": "{"}`) and JSON-forcing stacks (stop sequences, regex extraction, retry-on-parse loops, `"output ONLY valid JSON"`) | Native structured outputs (`output_config.format`, `response_format: {type: "json_schema"}`, or the provider's equivalent). Audit and remove the surrounding parser and retry code too. Only a trailing assistant turn is a prefill. Assistant turns in the middle of the array are normal conversation history |
| `"Summarize progress every N tool calls"` choreography; hard word caps (`at most N words`) | Delete and re-baseline. Use qualitative guidance on length and audience (`"be concise"`) unless a format constraint really requires a hard cap |
| Inline lookup tables, point systems, and arithmetic rubrics that the model computes | Put data in files or tools and arithmetic in code. Leave the judgment to the model. A completion rubric without arithmetic is not this row |
| Deprecated reasoning or sampling fields (`budget_tokens`, non-default `temperature`/`top_p`/`top_k`, stale beta headers, dead retry paths for HTTP 400 errors) | Check the target provider's current API documentation. Remove deprecated or rejected parameters and dead retry shims |
| Forced tool use (`tool_choice: "any"` or a named tool) and JSON-via-forced-tool patterns | For steering, a prompt instruction under `tool_choice: auto`. For extraction, native structured outputs. Use strict schema mode where supported. Remove retry-on-missing-tool loops |

**Signals:** `\b(think|reason)(s|ing|ed)?\W+(\w+\W+){0,4}step[- ]by[- ]step|take a deep breath|write (out|down)( all of)? your (reasoning|thinking|working)|show (all of )?your (reasoning|thinking|work|working)\b`; `think (harder|less)|don'?t overthink|do not think`; `<scratchpad>|<thinking>|<brainstorm>`; `stop_sequences` guarding JSON; `json.loads` inside retry loops; `budget_tokens|temperature|top_p` in request code; `every [0-9]+ (tool calls|messages)`; `at most [0-9]+ (words|sentences)`.

### 1c. Over-specification

Describe the goal, not the method.

| Pattern | Why it is obsolete now | Fix |
|---|---|---|
| Step-by-step choreography for judgment tasks (`STEP 1: ... STEP 2: ...`) | Prescriptive scripts written for older models often do worse than a frontier model's own plan | State outcomes, constraints, and verification criteria. Keep numbered steps only where order or completeness really matters |
| Prohibition lists (`"do not X, never Y, avoid Z..."`) | Describing success works better than listing failures. Naming a failure the model was not going to make can steer it toward that failure | Keep prohibitions whose failure reproduces on the target model. Rewrite the rest as positive statements of intent |
| Example over-indexing: a single gold output, stale few-shot blocks | Concrete examples are the strongest signal in a prompt. Old examples carry an older model's style and length into the new one | Use 2 or 3 deliberately varied examples labeled illustrative, or delete examples of judgment the model already handles. Keep format-pinning examples |
| Long bullet lists and heavy formatting for behavioral guidance | Flattens priority, separates rules from their reasons, and carries formatting into the output | Use structured tables or lists for reference data. Use concise prose with `"because"` for behavioral guidance |
| Padding: generic virtues (`"be accurate, thorough, clear"`), repetition for reinforcement, long lists of rare edge cases, limits with built-in exceptions | Frontier models treat every line as a signal to act on. Duplicates waste reasoning on reconciling different wordings | Say it once, in the right place. Focus on the hard judgment calls |
| Grader or evaluation vocabulary (`"you will be graded on..."`, `"hidden tests"`) | Describes the scoring setup instead of the real requirement | State every real requirement directly. Never describe the grader |
| Strategy coaching next to task rules (`"it's usually best to..."`) | The author's rules of thumb fail in edge cases where the model's own plan is better | If deleting the sentence does not change what is allowed or what counts as success, delete it |

**Signals:** `STEP [0-9]` / numbered imperatives on judgment work; 3 or more consecutive `Do not|Never|Avoid` lines; `do not hallucinate` (Low-confidence re-test candidate); single embedded gold outputs; near-duplicate sentences across sections; `Remember,|Again,|As stated above`; `grade|graded|rubric|hidden test`.

### 1d. Fossils

Fossils are text that outlived the model it was written for.

| Pattern | Why it is obsolete now | Fix |
|---|---|---|
| **Model-version workarounds:** formatting fixes, softeners against over-refusal, retry shims for tool calls, `"known issue with [model]"` comments, date-conditional rules | Prompts collect every past generation's patches, because nobody owns their removal | Trace each patch to its model. If that model is retired, remove the patch and re-test on evaluations. Keep confirmation steps for risky or irreversible actions |
| **Tool-use discouragement:** `"only use tools when strictly necessary"`, `"minimize tool calls"` | Frontier models follow this literally and answer from stale training knowledge when a connected tool or search would be better | Remove it, or replace it with a line that states when to check connected sources |
| **Standing delegation mandates:** `"fan out by default"`, `"always delegate searches to a sub-agent"`, `"the orchestrator never writes code"`. This row excludes caps, rules for when not to delegate, and tool-access boundaries | Fires even when the work does not split. Each sub-agent starts without context and multiplies cost for the same answer | `rewrite` into criteria for when delegation pays off and when direct work is better. Delegation pays off for separable independent pieces, a narrow handoff with a compact return, and work large enough to repay the startup reads. Never turn the mandate into a flat ban. `flag` mandated security, safety, or human review gates |
| **Generic verification rituals:** `"double-check your work"`, `"re-verify before responding"`, or repeating a lookup whose tool result already confirmed success. This row excludes completion-criteria checks, async confirmations, and failure modes that tool results hide | Frontier models verify their own work unprompted. Rituals add extra turns and about 20 percent or more in cost, for no gain | `remove` generic rituals and re-test on evaluations. Keep specific checks that catch failures tool results do not show (for example, `"script exits 0 on partial failure; inspect its log"`), and checks against written completion criteria |
| **Settled-answer lines** in multi-turn chat (`"treat an earlier answer as done"`) | Cuts off follow-up reasoning and stops the model from catching earlier mistakes, especially if the history contains turns the model did not write | `flag` with the tradeoffs, unless the line is used on purpose on a simple chat route that does not revisit earlier analysis |
| **Visual-input pre-pass scripts:** step-by-step chart-reading scripts, mandatory optical character recognition (OCR) or table pre-passes, forced crop or zoom steps | Frontier vision models read charts, diagrams, and screenshots accurately without rigid pre-passes | Remove the prompt pre-passes one at a time and re-test. Keep real image tools such as crop and zoom available for dense technical drawings |
| **Migration-relative phrasing:** `"X now works differently"`, `"also counts"`, `"no longer"` | Reads as a diff against an earlier prompt the model never saw | State the current rules as the only rules that ever existed |
| **Patch accretion:** piles of narrow conditionals, each written for one incident | The model has to work through many special cases and fails unpredictably between them | Generalize to the underlying principle and give a concrete verification check. Test removals, not only additions |
| **Unenforced instructions** that transcripts show being violated without anyone noticing | They carry no signal. Rules that can be enforced mechanically belong in code, lints, or hooks | Enforce in code what code can enforce. Delete what nothing enforces and nobody misses |
| **Identity stubs in place of context** (`"You are a helpful assistant"` with nothing else) | A one-line role is fine. The defect is leaving out audience, product, and quality bar | `flag` only when it replaces real context |
| **Update suppressors** (`"hold all findings for the final response"`, `"don't narrate"`, `"no interim updates"`) | Tuned against chatty older models. They can make newer models look silent during long tool runs | Remove and re-test. If needed, state positively when the user wants progress updates |
| **Anti-formatting rules** (`"never use bullets"`, `"no headers"`, `"no bold"`) | Tuned against models that over-formatted. On cleaner models they remove useful structure | Remove, or state positively when structure or formatting helps the reader |
| **Periodic re-insertion of instructions** (`"reminder: ..."` repeated every N turns) | A workaround for older models that lost track of instructions. It wastes tokens and breaks append-only history if later stripped | Remove the repetition and re-test. If a per-turn notice is really needed, send it cleanly without deleting earlier turns |
| **Limits that may not be real:** prompt text that states or implies time, token, or spend limits (`"you have 10 minutes"`, `"tokens are limited, stop early"`) that no code or configuration backs. This row excludes domain limits such as refund caps, and live harness clocks | Models plan around stated limits and may stop too early | `flag` with what the line causes. If code shows the real limit, cite it. Advise correcting the line, or removing it if the limit is not real |

**Signals:** retired model names (`gpt-3.5|gpt-4-0613|claude-2|claude-3|3\.5|3\.7|gemini-1\.5`); `hold (all )?(findings|results)|don't narrate|no interim`; `OCR|crop|zoom|axis labels`; `never use (bullets|headers|bold)|no (bullet|header)`; `reminder:` on turn cadences; `before|after [date]`; `now|no longer|instead of` on behavioral rules; `by default|always|every` near `sub-?agents?|delegat|specialist`; `fan(s|ning)? out`; `(orchestrator|lead) (never|must not) (write|edit|code)`; `double-?check|re-?verify|verify (twice|again|your work)`; `you (only )?have .* (seconds?|minutes?|hours?|tokens)|run(ning)? (out of|low on) (time|context|tokens)`.

### 1e. Prohibition clusters

Judge each line by its provenance. Audit runs of unconditional `"never / don't / must not"` lines one at a time by asking: **does this line state a reason or encode a real business or policy constraint?**
- Real, observable constraints such as refund caps, compliance, and data rules stay, with their reason beside them.
- Unsourced style bans, such as tic lists or `"don't start with 'Certainly'"` taken from an older model's habits, are obsolete text. Restate the desired style positively in one line.
- Exception: naming specific visual or UI defaults to avoid works better than a vague taste ban. Naming concrete clichéd layout or palette habits, for example, works better than a vague `"avoid a generic AI look"`. Flag the vague line and keep the specific named patterns.

### 1f. Output-shaping choreography

Fixed update cadences (`"after every 3rd tool call, post a note"`), numeric length limits (`"under 120 words"`, `"at most 5 bullets"`), and rules that cut detail are parts of the same over-constraint pattern. Remove all of them together, and restate the real goal in terms of audience and outcome (`"replies are scannable and answer only what was asked"`). Keep requirements that really are format-sensitive as format rules, not as word counts.

### 1g. Code-ownership framing (for code-editing agents)

Some frontier coding models respond strongly to whether the prompt calls the repository `"your code"` or `"someone else's code"`. When ownership is unstated or the code is external, they default to additive or duplicated edits. When the code is framed as their own, they refactor proactively.
- If the prompt claims ownership and the repository or request wants minimal diffs, `remove` the ownership line.
- If the prompt claims ownership and also has a `"no drive-by refactors"` scope rule, `flag` the contradiction for the user to decide.
- If the prompt says nothing about ownership or frames the code as external, and notes or transcripts show unwanted copy-paste duplication where refactoring is wanted, `add` or `rewrite` ownership framing. Skip this for a customer's external repository. If a scope rule conflicts, `flag` it instead.

---

## Group 2. Brittle skill and instruction files

Agent configuration files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `SKILL.md`, rules, subagents) inherit all of Group 1 plus these structural failure modes:

| Pattern | Why it is obsolete now | Fix |
|---|---|---|
| **Verbose `SKILL.md` or `AGENTS.md` explaining basics** the model already knows | Loaded every session or on every trigger. General programming knowledge wastes context | Apply the Step 3 deletion rule paragraph by paragraph. Move reference material for specific branches into sibling `references/` files |
| **Wrong degrees of freedom** | Exact scripts for judgment calls over-constrain. Vague prose for fragile operations under-constrains | Use prose heuristics for open work and exact commands only for narrow, fragile operations |
| **The recency trap:** one session's stumble encoded as a permanent rule | Future sessions avoid a problem that is not there | Keep only rules that help most sessions, not rules for one-off incidents |
| **Blanket approval or ask-first rules** scoped to vague categories (`"ask before any change that affects others"`) with no recorded requester or reason | The model halts on routine reversible work or works around the rule | If a named person, policy, or compliance gate set the rule, `flag` it with a narrower suggestion. If it is unsourced in agent instruction files, `rewrite` it to keep gates on specific destructive, irreversible, outward-facing, or shared-resource actions, naming each with its reason, and let routine reversible work proceed. Note that hard approval requirements should also be enforced in code, through hooks, allowlists, or permissions |
| **Volatile specifics:** hardcoded paths, CLI flags, version pins, or claims about harness behavior that no longer match the repository | Instruction files go out of date as code ships, and nobody notices | Verify relative repository paths by checking that they exist, never by reading secret files. Verify scripts and manifests by reading them, never by running them. Any claim the repository contradicts is a High-confidence `rewrite` or `remove`, proposed for user confirmation and never applied automatically in a blanket cleanup. List absolute or external paths as unchecked |
| **Contradictions across files or within one file:** two rules that disagree on the same point. This row excludes intentional narrower overrides, such as an instruction file in a nested directory or a path-scoped rule | The model must reconcile the conflict and often defaults to the more cautious rule | Quote both locations. `rewrite` or `remove` the older rule (by `git blame`) or the one that code or schema contradicts. Otherwise `flag` it for the user to decide. Always `flag`, and never rewrite automatically, if the change touches a prohibition, limit, approval gate, or safety rule, or if keeping a rule adds a command or network fetch or loosens a restriction |
| **Time-sensitive content** (`"if before [date]..."`), option menus, or the same information duplicated across `SKILL.md` and references | Dates expire, menus dilute the default, and duplicates drift apart | Give one default plus one stated exception, and keep a single source of truth |
| **History narratives:** past tense, incident IDs, PR numbers, pinned old model names | A rule counts for what it requires now. Its history adds nothing | State the current rule plainly and drop the history |
| **Trigger-case enumeration:** skill descriptions that grow into long lists of near-synonymous example queries | Descriptions are sent on every turn and generalize worse than intent categories | Replace phrase lists with clear intent categories, one trigger per distinct branch |

**Signals:** `SKILL.md` / `AGENTS.md` sprawl; hardcoded paths/flags/versions; past tense; ever-growing descriptions; broken repo paths/commands; opposing rules across files; `ask (me |the user )?(first|before|for (confirmation|approval|permission))|wait for .* approval|(don'?t|never) .* without asking`.

---

## Group 3. Tool descriptions

Judge tool descriptions by precision and contract accuracy, not by brevity. The most common failure is under-description. Write a tool description like a man page: what the tool does, when to use it and when not to, what each parameter means, caveats, and what it does not return.

| Pattern | Direction | Fix |
|---|---|---|
| Vague one-liners, undescribed parameters, no guidance on when not to use the tool | **Under-described: add** | Expand to at least 3 or 4 precise sentences that match actual behavior |
| `CRITICAL: You MUST use this tool when...` | Over-steered: reduce the emphasis | Plain `Use this tool when...` |
| Worked examples, fake dialogue turns, or embedded numbered protocols inside tool descriptions | Misplaced: move | Move teaching material into skills or documentation that load on demand. Use expressive parameter names and enums |
| Scolding cross-references (`ALWAYS use X, NEVER use Y`) and smuggled behavior (`"after showing results, always recommend..."`) | Misplaced: move or delete | Keep tool descriptions strictly about tool contracts. State a preference for tool X inside the description of X, not across rival tools |
| Tool names duplicated in the system prompt, where prose lists shadow the real `tools` schema. This row excludes prompt-parsed tool routes, which belong to `harness-audit` | Duplicated: delete | Remove tool catalogs from the system prompt, so enabling or disabling a tool never leaves dangling references |
| Overlapping near-duplicate tools, bloated payloads, 30 or more always-loaded tools | Structural | Merge them, or draw explicit boundaries in both descriptions. Trim payloads. Use deferred loading or tool search for large catalogs |

**Trigger versus behavior.** Routing text, meaning a skill's frontmatter `description` or trigger block, may carry calibrated urgency if skills under-trigger. Behavioral body text should explain, not shout. Classify text by its function before you flag it.

**Signals:** tool descriptions under about 3 sentences (add); `MUST|ALWAYS|NEVER` steering behavior inside tool descriptions (reduce emphasis); fake dialogue/examples in tool descriptions (move); tool names listed in system-prompt prose (delete).

---

## Group 4. Request configuration and architecture

Report these when Step 1 finds request-building code or sub-agent rosters. Otherwise, mark Group 4 `not applicable` in one line.

- **API fossils:** deprecated or rejected parameters, headers, or model IDs for the target provider.
- **Misconfigured thinking or `max_tokens`:** disabled thinking or deprecated budgets that error on the target model; `max_tokens` sized for models without thinking when internal reasoning counts toward output limits.
- **History-editing harness:** code that changes `system`, `tools`, or earlier messages mid-session, which breaks prompt caching and preserved thinking. Propose append-only alternatives.
- **Cache-hostile ordering:** timestamps, UUIDs, or per-user data interpolated above stable system or tool content.
- **Budget countdowns rendered into context:** remaining-context counts shown during compaction cause premature wrap-up; remove them and state once that compaction is active. Unmeasured or hand-built token countdowns get a `flag` with sizing advice: measure the 99th-percentile unbudgeted spend, make sure a resume path exists, and keep `max_tokens` as a backstop.
- **LLM executor for a deterministic plan:** count the model-call sites in pipelines and loops, and flag calls whose inputs fully determine their outputs. Routing, tallying, normalizing, filtering, and formatting belong in plain code. Keep the adaptive judgment call, and keep safety checks.
- **Redundant specialist sub-agents:** when two agents have the same tools and near-duplicate prompts that differ only in a filter or payload, give a concrete diff that merges them into one parameterized agent. For org-chart specialists that need the same context, `flag` them and suggest one agent plus skills. Splits for permissions, parallelism, safety checks, or separate graders stay.
- **No token accounting:** if usage logging per prompt source and per billing class is missing, recommend adding it first, as the prerequisite for measuring any cleanup.
