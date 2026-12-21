# Cognitive OS

Choose one of 41 standalone skills by name or let [Pick](skills/pick/SKILL.md) combine methods for a task. Each skill includes its own instructions and any supporting files.

## Try it

```text
$pick Find out why a green build still leaves the Save button broken.
$pick interactive We may need a second cache. Let me choose how we investigate.
$pick everything Review this design, check the evidence and give me your own verdict. No edits.
```

- **Default** chooses an approach and starts. It can skip skills.
- **Interactive** recommends an approach, offers alternatives and waits. Reply with `1`, `1 + 3 + 4, detailed` or `everything`. A choice includes every requested outcome, even an opinion with no skill attached.
- **Everything** combines complementary approaches for the task. Add numbers to restrict it to choices from the current menu. There is no skill count limit. Shared checks run once. A request to compare options does not authorize implementation.

Commands here use `$name`. Use your client's invocation syntax. For a known problem, name skills directly. For example, `$ground $stress-test Errors fell from 10 in 200 requests to 8 in 80. Did reliability improve?` should give one assessment. The observed error rate doubled from 5% to 10%. The counts alone cannot identify the cause.

In Pi use `/skill:pick`, `/skill:pick interactive` or `/skill:pick everything` followed by your task. Call `/skill:agile`, `/skill:persistence` and `/skill:rfd` explicitly. Their metadata keeps them out of Pi's automatic selection list. Use a fresh session after changing installed entries. See the [Pi experiment](evals/pi.md) for what this saved and where a direct answer was sufficient.

## Choose a method

| Question | Where to start |
|---|---|
| Where should we spend our time? | [navigator](skills/navigator/SKILL.md) sets priorities and names what can wait. [simplifier](skills/simplifier/SKILL.md) removes unnecessary work. [builder](skills/builder/SKILL.md) tests competing designs for a core problem. |
| What could block delivery? | [challenger](skills/challenger/SKILL.md) finds weak assumptions and proposes fixes. [connector](skills/connector/SKILL.md) makes the decision clear to everyone involved. [finisher](skills/finisher/SKILL.md) clears the remaining blocker and verifies the result. |
| Which threads still need attention? | [session-gardening](skills/session-gardening/SKILL.md) checks T3 Code sessions across projects without changing them unless asked. For one thread’s Git work, invoke [catch-up](skills/catch-up/SKILL.md) explicitly. It can rebase a branch or close issues and pull requests. |
| What does the system do? | [archaeology](skills/archaeology/SKILL.md) traces unfamiliar code. [systems](skills/systems/SKILL.md) follows consequences across boundaries. [unpack](skills/unpack/SKILL.md) explains the result for a reader. |
| Which direction should we take? | [divergence](skills/divergence/SKILL.md) compares alternatives. [move-37](skills/move-37/SKILL.md) challenges the best conventional option. [convergence](skills/convergence/SKILL.md) narrows scope. [subtract](skills/subtract/SKILL.md) simplifies an existing design. |
| How far can we push this? | [be-ambitious](skills/be-ambitious/SKILL.md) improves a prompt at fixed scope. [be-delusional](skills/be-delusional/SKILL.md) pushes one target to an extreme and tests its value. [be-superintelligent](skills/be-superintelligent/SKILL.md) traces intermediate steps through 1,000,000× and beyond across cost, capability, effectiveness and time. |
| Is the claim sound? | [ground](skills/ground/SKILL.md) verifies sources. [stress-test](skills/stress-test/SKILL.md) challenges the conclusion. [prove](skills/prove/SKILL.md) tests observable behavior. |
| What do we do about a failure? | [resilience](skills/resilience/SKILL.md) contains a live incident or plans recovery. [debug](skills/debug/SKILL.md) isolates a defect. [postmortem](skills/postmortem/SKILL.md) learns from a finished incident. |
| Can we ship? | [review](skills/review/SKILL.md) checks a change against requirements. [threat-model](skills/threat-model/SKILL.md) examines trust boundaries and controls. [elephant](skills/elephant/SKILL.md) implements and verifies authorized work. [handoff](skills/handoff/SKILL.md) preserves state for the next session. |
| What should we plan or record? | [agile](skills/agile/SKILL.md) weighs commitments against feedback. [lifecycle](skills/lifecycle/SKILL.md) locates project decisions. [rfd](skills/rfd/SKILL.md) records one. [work-item](skills/work-item/SKILL.md) turns a change into verifiable work. |
| How should we communicate? | [unslop](skills/unslop/SKILL.md) edits English or German. [persistence](skills/persistence/SKILL.md) selects the destination for one output. |
| Are the instructions helping? | [unhobble](skills/unhobble/SKILL.md) audits rules and runtime assumptions read-only. [earn-your-tokens](skills/earn-your-tokens/SKILL.md) compares their cost and effect. |

## Work within the project

For an existing change, [check what still needs work and choose where to stop](docs/delivery.md). The optional [PR observer](experiments/README.md#watch-one-pull-request) reads checks and approvals without changing the PR. It runs separately from the skills.

Honor permissions, project requirements and the user's scope. Check a typo with a diff. For a shared migration, verify recovery and obtain any required independent approval before changing shared data. A skill cannot grant access or supply a missing review.

Use `$lifecycle` to locate a document and `$lifecycle setup` to preview an [artifact index](skills/lifecycle/references/artifacts.md). Applying the preview needs separate approval. Use `$persistence` with `chat`, `ephemeral`, `local`, `repo` or `external:<provider>` for a requested artifact. An external destination prepares a draft. Sending needs explicit approval. Implementation edits stay in their intended files.

## Install

Copy or link the desired folders under `skills/` from the chosen revision into the client’s skill directory, for example `~/.agents/skills/`. Preserve nested references, scripts and license notices. Check for existing skills of the same name first. Reload the catalog or open a fresh session. Pick includes its own [delivery guide](skills/pick/references/persistence.md) and works without a separate installation of Persistence.

You can also install from `nesyeklaf/cognitive-os` with a skills CLI. The [optional selector](experiments/README.md) prints a plan for a small catalog or a numbered menu. It runs only when invoked and never changes the installed catalog.

## What changed

- [Be Superintelligent](skills/be-superintelligent/SKILL.md) compares usable output on the same workload. At 45 orders per shift, an 8× claim requires 360 complete orders per shift. Audit for missing items before counting an order.
- [Handoff](skills/handoff/SKILL.md) gives the next person a verified project path or shared link. If the location is unknown, it says so and omits the runner’s temporary directory.

See the [checks and limits](evals/README.md#accepted-changes) for both decisions.

## Maintain the catalog

Run the offline checks from the repository root with Python 3.10+ and Node.js.

```sh
python -B evals/check.py
python -B experiments/test_selector.py
python -B experiments/test_pr_watch.py
```

See the [architecture](docs/architecture.md), [evaluation guide](evals/README.md) and [29 cases](docs/skill-cases.md). The [original review](docs/review.md), [research](docs/evidence.md) and [implementation plan](docs/implementation-plan.md) record earlier decisions.

The [MIT License](LICENSE) covers the original work. See [third-party notices](THIRD_PARTY_LICENSES.md) for material from [t3dotgg/tstack](https://github.com/t3dotgg/tstack) and [DannyMac180/skills](https://github.com/DannyMac180/skills).
