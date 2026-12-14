# Wu Wei — Failure Modes & Operational Heuristics

## Named Failure Modes (Anti-Patterns)
- **Speculative Interface Factory:** Introducing `Provider`/`Repository` interfaces, registries, or plugin loaders for a single concrete backend.
- **Shadow Cache Drift:** Storing a local SQLite/JSON mirror of state that an underlying native tool (Git, Kubernetes, Postfix) already tracks atomically.
- **Leaky Platform DSL:** Inventing a proprietary YAML translator or wrapper over transparent native tools (Helm, Terraform, stdlib) that hides debugging seams.
- **Reconciler Band-Aid:** Adding a background daemon or sync loop to repair drift created by an unnecessary wrapper instead of deleting the wrapper.

## Operational Heuristics
1. **Rule of Three (Delete at One):** Never keep an interface factory, plugin loader, or generic pipeline for a single implementation; extract an interface only after real concrete consumers prove the seam.
2. **Native-SSoT Test:** If an underlying tool already tracks state atomically (`git worktree`, Postfix queue, K8s API), delete your shadow cache and query native state directly.
3. **Patch-vs-Delete Check:** Before designing a reconciler, retry engine, or wrapper to fix a buggy layer, test what breaks if you delete that layer outright.
4. **Transparent Primitive Preference:** Prefer small, inspectable golden templates directly on native tools and language stdlib over proprietary translators or multi-layer frameworks.
5. **Explicit *Ma* (Deliberate Empty Space):** Declare 2–3 things you deliberately refuse to abstract or build today so future contributors and agents do not re-add ceremony.
