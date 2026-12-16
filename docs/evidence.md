# Evidence for the Cognitive OS review

Snapshot of [c0299b1](https://github.com/nesyeklaf/cognitive-os/tree/c0299b18deb7e12743b76fe2ce94a3f266caf2f6), 16 December 2026. The measurements below describe files and one validator. None of the cited studies evaluated this revision of Cognitive OS. They motivate comparisons to run here. No model performance gain has been measured here.

## What was measured locally

Used the [Skill Eval Suite](https://github.com/nesyeklaf/agent-workflows/blob/0dba5b7aa1f7ac66225238e844d14c5596e0efc2/evals/skill-eval-suite.md) at the structure level. Waza 0.42.4 and [Reach 0.1.0 at c083894](https://github.com/google/skill-reach/tree/c0838946370100fb3881c271ed79216eeb6e51c2) ran against the checkout. Waza checks can contact external URLs. URL results are point-in-time observations.

| Observation | Interpretation |
|---|---|
| 29 entry files, 67 files under skills, 313,913 bytes. The 64 Markdown files contain 46,953 whitespace-separated words including 17,687 in entry files. | Distribution size. A normal invocation reads only a subset. |
| Waza reports 261/261 specification checks passing, 23 entry files above its 500-token threshold and zero bundled eval manifests. Reach lint reports zero errors and warnings across 29 skills. | Valid metadata says little about usefulness. The budget flags are review prompts. A separate eval workspace is legitimate. |
| Waza counts 75/87 links as valid. Ten links leave a single skill folder and resolve in a complete checkout. Two Attention Heads pages returned HTTP 404 in the `move-37` and `be-superintelligent` READMEs. | Check standalone installation and optional neighbors. Recheck external links before replacing them. Retain attribution. |
| Reach overlap ranks `be-ambitious` nearest `be-delusional` (0.34), `earn-your-tokens` nearest `unhobble` (0.28) and `debug` nearest `prove` (0.26). | Lexical competition suggests neighboring test prompts. Only actual selection records establish a routing error. |
| Seven skills mention a 350-word limit in at least one mode. Nine entry files exceed 60 lines including frontmatter, seven excluding it. | Formatting affects line counts. A useful limit must have a reader or a technical constraint. |

Reproduce from the reviewed checkout. Keep private reports outside the repository. Waza can return readiness warnings when the manifest passes.

```sh
reach lint skills
reach overlap skills
waza --no-telemetry --no-update-check check --format json
waza --no-telemetry --no-update-check tokens count skills/pick/SKILL.md
```

**Reading cost.** Waza's entry-file counts sum to 25,844 tokens. An independent count with tiktoken 0.14.0, `o200k_base`, agrees. Encode each UTF-8 file separately at the pinned revision with LF endings and sum lengths. The 64 Markdown files total 68,260 tokens. Encoding only the parsed YAML description values separately gives 2,845. A host may expose a different subset or representation.

The original Pick path costs 1,552 tokens for its entry plus 727 for the required persistence reference. The five skills in the combined review add 3,367, giving 5,646 before other references, client packaging, duplicated prompt text, tool outputs or the answer. This is a file-based estimate. Compare measured session input, output, tool traffic, cache use and elapsed time separately. An 80-line entry can beat 60 lines plus a mandatory read.

## A bounded validator check

Ran the [bundled RFD validator](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/rfd/scripts/validate-rfd.mjs#L70-L116) with Node 24.14.1 on eight disposable documents. The control was a published one-way decision with both dates, deciders, required lists and sections 1–6. Each variation started from the control.

| Input | Observed |
|---|---|
| Complete control | PASS |
| Invalid status | FAIL |
| Missing date_decided line | FAIL |
| Present date_decided with no value | PASS |
| Sections 5 and 6 removed | PASS |
| Deciders omitted | PASS |
| Reversibility omitted | PASS |
| Only headings for sections 1–4, no sections 5–6 | PASS |

The parser initializes an empty value as an array. An empty array is truthy in JavaScript, so the published-date presence check misses it. This is a reproducible false pass. Other rows show limits of coverage relative to [the writing instructions](https://github.com/nesyeklaf/cognitive-os/blob/c0299b18deb7e12743b76fe2ce94a3f266caf2f6/skills/rfd/SKILL.md#L22-L37). Decide which structure is genuinely required before expanding checks. A parser cannot decide whether a rollback plan is credible. Keep only a cheap positive and a meaningful negative case if maintaining this validator.

## Research and consequences for this revision

### Curated procedures can help and can hurt

[SkillsBench v4, tables 3, 8 and 9 and sections 5–6](https://arxiv.org/html/2602.12670v4) compares curated skills with matched controls across 87 tasks, eight domains and 18 model and harness combinations. Mean pass rate rose from 33.9% to 50.5%. Software engineering rose from 37.6% to 49.2%. Thirteen tasks had a negative delta. Reported gains for one, two to three and at least four skills were 18.0, 19.0 and 10.1 percentage points. The longest documentation group gained 0.7 points.

**Application.** Compare a focused skill, a composed path and the unaided agent. Keep concrete procedures and constraints that the agent otherwise misses. These groups differ by task and content. They establish neither an optimal skill count nor a universal length limit. Many benchmark skills contain domain-specific procedures absent from this general-purpose catalog.

### Following more instructions can cost more without solving more tasks

[Evaluating AGENTS.md v3, section 4 and tables 2–3](https://arxiv.org/html/2602.11988v3) reports no statistically clear general improvement from generated context files. Average execution costs for generated files rose by 20% and 23% on the two benchmarks. Developer files beat generated files, but their advantage over no file was uncertain.

**Application.** Keep review history outside normal agent context. Avoid copying all the rules into a global file. Persistent context and an explicitly invoked skill are different interventions. Measure both if considering either.

### Selection and execution need separate evidence

[Demystifying Agent Skills v1](https://arxiv.org/abs/2608.14036v1) reports 8,135 normalized trials and 238 retained qualitative labels. Procedural stabilization accounted for 65.7% of the analyzed skill cases and explicit knowledge injection for 4.5%. Actual-use precision fell from 29.6% to 3.3% as the tested pool grew from five to 100. Downstream success could remain stable despite poorer identification.

**Application.** Measure which client opens which skill and what it accomplishes. Test near neighbors and a no-skill case. Do not extrapolate a failure rate for a catalog of 29.

[Skill Following v1](https://arxiv.org/abs/2609.00549v1) compares matched outcomes on tasks where retrieval occurred. Across 17 models, apparent aggregate gains sometimes coincided with worse performance on retrieved tasks, including examples on MBPP+.

**Application.** Compare the same task with and without a candidate. Also evaluate Pick end to end, including tasks where it abstains. Comparing hard tasks that used a skill with easy tasks that skipped it confounds difficulty and effect.

### Evidence matters more than a confident second pass

[Large Language Models Cannot Self-Correct Reasoning Yet v2](https://arxiv.org/abs/2310.01798v2) found unreliable intrinsic correction and occasional degradation without external feedback. [CRITIC v4](https://arxiv.org/abs/2305.11738v4) found benefits from tool feedback on question answering, mathematical program synthesis and toxicity reduction. These studies used different setups and earlier models.

**Application.** Prefer a decisive observation, original source or failure-sensitive check to a repeated confidence judgment. Neither paper establishes the value of a mandatory second agent for every edit.

[Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) found agreement bias across five assistants in four free-form tasks. Human and model preferences sometimes favored persuasive agreement over a correct response.

**Application.** Give the same evidence with opposite user preferences. The factual conclusion should survive. A real change in user priorities can legitimately change a recommendation. Test whether `ground` plus `stress-test` preserves that distinction.

## What remains a hypothesis

The [Lauren Tan prompt](https://x.com/poteto/status/2126754224843473374) and [Addy Osmani essay](https://x.com/addyosmani/status/2128026328871952420) are inspirations credited in the skills. They are practitioner sources. The maintainer's experience with extreme targets justifies preserving them in comparisons. No cited experiment establishes a universal multiplier. Compare a routine target and an extreme one on the same initial problem, invariants and budget. Score the verified end-to-end benefit, any newly discovered approach and the cost of exploring dead ends.
