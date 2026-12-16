# Interactive selection

Present the numbered recommendation and alternatives in the user's language before opening a form. Give the user a text path for multiple selections. If the interface cannot represent the requested combinations, use text from the start.

In Pi prefer `ask_decisions` for supported choices. In Claude Code or Antigravity use text. Elsewhere require confirmed form support. A tool listing alone is insufficient. Inspect the active schema before using a supported dialog. Call it once. Never expose private content in labels.

Match the visible options, order and defaults. Use distinct, short, single-line labels (up to 120 characters). Use unique lowercase IDs beginning with a letter, followed by letters, digits, underscores or hyphens. Avoid `constructor` and `prototype`. Keep IDs and decision labels unique across hidden branches.

- Keep strategy required and unconditional. Recommend the first proposal. If supported, use `primary` with strategy and language `de` for German or `en` otherwise. On older schemas explain how to open the strategy menu.
- Include format, destination, depth and stopping point only for real choices. Without an artifact omit destination and provider. Use the same defaults as in chat. For different destinations, use separate rows conditioned on the strategy. Show the provider only for external delivery. Keep unresolved requirements open.
- Accept only a confirmed selection. Resolve visible answers against offered IDs. Ignore hidden choices. An external destination prepares a draft. If the tool returns `unsupported`, switch once to text using the same options. Stop on cancellation, timeout, invalid result or error.

For a migration, the menu might offer comparing designs, checking recovery, or both. Where native multiple selection is unavailable, support text such as `1 + 2, plan only` and `everything`. Never interpret a highlighted default as consent.
