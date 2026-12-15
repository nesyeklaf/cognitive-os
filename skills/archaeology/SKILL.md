---
name: archaeology
description: >-
  Map an unfamiliar repository or legacy module before proposing changes or
  deletions. Trace entrypoints, state ownership, side effects, build and test
  commands, and workarounds that other code depends on (Chesterton's Fence) in
  one compact pass. USE WHEN: onboarding onto an unknown codebase, inspecting
  legacy code before refactoring, or checking why strange code exists before
  deleting it. NOT FOR: explaining a single diff, review, or error (unpack),
  tracing system feedback loops of a proposed change (systems), or cutting
  known abstractions (subtract).
---

# Archaeology

Map an unfamiliar codebase before you plan edits, refactors, or deletions. Work read-only and change no files.

## Core rules

1. **Read the outer boundary first.** Start with `README.md`, `AGENTS.md`, build and CI configs, dependency manifests, and the top-level directory layout. Open deep implementation files only after that.
2. **Trace real execution and state paths.** Find the main entrypoints, such as HTTP handlers, CLI commands, queue consumers, and scheduled jobs. Note which module owns each persistent store, such as a table, file, or cache, and where the code causes external side effects.
3. **Respect Chesterton's Fence.** When code looks redundant, oddly ordered, or overly defensive, check `git log` or `git blame` and its callers before you call it dead. Name each workaround that other code or behavior depends on.
4. **Stop reading once the map is actionable.** Do not load whole directories into context. Stop as soon as you can explain how to build, test, and safely change the target area.

## Output

Provide five compact blocks:

- **System map:** entrypoints, main modules, and external dependencies, with exact paths.
- **State and side effects:** persistent stores, the modules that own them, and external writes or network calls.
- **Build and test commands:** exact commands confirmed from CI or build files, and whether they ran here.
- **Chesterton's Fences and traps:** non-obvious invariants, legacy compatibility shims, coupled files, and hidden configuration dependencies.
- **Safe entry point:** where the planned change belongs and which files or tests to inspect next.
