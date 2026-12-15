# Prompt audit keep list

This list names what not to flag. Its rules are as binding as [`prompt-patterns.md`](prompt-patterns.md). If a line matches a pattern row and this list protects it, do not propose removing it.

1. **Context is never obsolete text.**
   Audience, product, environment facts, quality bar, constraints, and the reasons behind them are what only the author knows. A prompt that is too short produces generic output, because the model fills the gaps with safe defaults.

2. **Obsolete text and long text are different things.**
   Harm comes from specific outdated instructions, not from volume. Never justify a deletion by character count alone.

3. **Fragile operations keep exact scripts.**
   Prescriptive sequences that leave little freedom are still right where exactly one order is safe, such as destructive commands, auth flows, migrations, and compliance steps.

4. **Tool contract detail stays, and often grows.**
   Contract detail covers parameter semantics, limits, failure modes, caveats, and what a tool does not return. The audit removes behavioral steering and worked examples from tool descriptions. It does not remove contract detail.

5. **Prohibitions against current, demonstrated failures stay.**
   What decides is whether the failure reproduces on the target model in this context. Whether a sentence pattern-matches `"prohibition"` does not decide it.

6. **Trigger and routing text may carry calibrated urgency.**
   Flag shouting in behavioral body text. Do not flag trigger text that routing depends on, in skill frontmatter descriptions or routing blocks.

7. **Format-pinning examples stay on outputs that really are format-sensitive**, labeled illustrative.

8. **Working redundancy is not obsolete text.**
   Duplicated content that agrees and causes no errors is a refactoring preference, not a dated pattern. Propose consolidation only when duplicates contradict each other (Group 2).

9. **A one-line role statement is fine.**
   Flag identity text only when it replaces real task or domain context.

10. **A deliberate recap at the end of a prompt is not padding.**
    One concise restatement of the few key constraints at the end of a long prompt is a valid pattern. The anti-pattern is duplication scattered through the prompt.

11. **Re-baselining adds text too.**
    Fitting a prompt to a frontier model sometimes means adding targeted guidance for that model's known failure modes. Examples are concrete criteria against stopping early, cues to post progress updates for quiet models, and explicit next steps to try before giving up, such as `"run it and read the error first"`. Keep lines that name concrete steps to try before reporting failure. Only generic effort boosters (`"do not give up"`, `"try everything"`) are obsolete text.

12. **Safety checks stay.**
    A security audit is a control, and so is a classifier, monitor, or reviewer whose job is safety. Such a check blocks or flags inputs, actions, or outputs that break a safety, security, or permission policy. Never remove or rewrite it.
    - Quality, correctness, and business-rule reviews are not covered by this item.
    - If a reviewer's stated job is safety but its prompt names no written policy, only a bare word like `"unsafe"`, `flag` it and ask the owner to write the policy down or confirm removal.
