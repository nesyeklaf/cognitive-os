# Wu Wei failure modes and operational heuristics

## Named failure modes

- **Speculative interface factory.** Adding `Provider` or `Repository` interfaces, registries, or plugin loaders for a single concrete backend.
- **Shadow cache drift.** Keeping a local SQLite or JSON copy of state that a native tool such as Git, Kubernetes, or Postfix already tracks atomically.
- **Leaky platform DSL.** Inventing a proprietary YAML translator or wrapper over transparent native tools such as Helm, Terraform, or the standard library. The wrapper hides the places where you would debug.
- **Unnecessary reconciler.** Adding a background daemon or sync loop to repair drift that an unnecessary wrapper created, instead of deleting the wrapper.

## Operational heuristics

1. **Rule of three (delete at one).** Never keep an interface factory, plugin loader, or generic pipeline for a single implementation. Extract an interface only after real consumers need the same interface.
2. **Native single source of truth test.** If an underlying tool such as `git worktree`, the Postfix queue, or the Kubernetes API already tracks state atomically, delete your shadow cache and query the native state.
3. **Patch-or-delete check.** Before you design a reconciler, retry engine, or wrapper to fix a buggy layer, test what breaks if you delete that layer outright.
4. **Prefer transparent native tools.** Use small, inspectable golden templates on native tools and the language's standard library instead of proprietary translators or multi-layer frameworks.
5. **Explicit *Ma*.** Ma is deliberate empty space. Name 2 or 3 things you refuse to abstract or build today, so future contributors and agents know what to leave out.
