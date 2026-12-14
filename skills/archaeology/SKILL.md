---
name: archaeology
description: >-
  Map an unfamiliar repository or legacy module before proposing changes or
  deletions. Trace entrypoints, state ownership, side effects, build and test
  commands, and load-bearing workarounds (Chesterton's Fence) in one compact
  pass. USE WHEN: onboarding onto an unknown codebase, inspecting legacy code
  before refactoring, or checking why strange code exists before deleting it.
  NOT FOR: explaining a single diff, review, or error (unpack), tracing system
  feedback loops of a proposed change (systems), or cutting known abstractions
  (subtract).
---

# Archaeology

Build a reliable working map of an unfamiliar codebase before planning edits, refactors, or deletions. Read-only.

## Core rules

1. **Read the outer boundary first.** Start with `README.md`, `AGENTS.md`, build and CI configs, dependency manifests, and top-level directory structure before opening deep implementation files.
2. **Trace real execution and state paths.** Identify main entrypoints (HTTP, CLI, queues, scheduled jobs), who owns each persistent store (tables, files, caches), and where external side effects happen.
3. **Respect Chesterton's Fence.** Whenever code looks redundant, oddly ordered, or overly defensive, check `git log` or `git blame` and callers before calling it dead. Flag load-bearing workarounds explicitly.
4. **Stop reading once the map is actionable.** Do not dump entire directories into context. Stop as soon as you can explain how to build, test, and safely modify the target area.

## Output

Provide five compact blocks:

- **System map:** entrypoints, main modules, and external dependencies with exact paths.
- **State and side effects:** persistent stores, owning modules, and external writes or network calls.
- **Build and test commands:** exact commands confirmed from CI or build files (plus whether they ran here).
- **Chesterton's Fences and traps:** non-obvious invariants, legacy compatibility shims, coupled files, or hidden config dependencies.
- **Safe entry point:** where the planned change belongs and which files or tests to inspect next.
