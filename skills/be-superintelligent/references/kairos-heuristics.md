# Kairos: domain language, failure modes, and heuristics

## Source traditions
- **Kairos, from Greek philosophy.** Recognize the decisive moment to act and use it, instead of passively following *Chronos*, plain calendar time.
- **Śūnyatā or the empty cup, from Zen.** Let go of inherited mental frames such as full-parity rewrites and sign-off phases that last several weeks. Then work out from first principles what creates value.
- **Empirical ambition (Addy Osmani).** Raise the target only when automated checks detect failures and you can stop the experiment.

## Named failure modes
- **Steam-Engine Motor Swap.** The team trims an 8-week waterfall plan to 6 weeks instead of collapsing the inherited phases into days.
- **Premature 10x Ceiling.** The work stops at a comfortable 10x optimization without testing whether a 100x, 1,000x, 100,000x, or 1,000,000x inversion removes the whole class of problem.
- **Meeting-More-Expensive-Than-Code.** The team spends weeks on scoring matrices or stakeholder debates when building 3 working throwaway prototypes takes one afternoon.
- **Feature-Parity Rewrite Trap.** The rewrite rebuilds 100% of a legacy system's dead branches and quirks instead of isolating the 20% hot path that causes 90% of the pain.
- **Unchecked Magnitude Slop.** The team adds zeros, anywhere from 10x to 1,000,000x, without first building the shadow-traffic diff, load test, or canary check.
- **Immortal Prototype.** The team ships speculative experiments without a written success threshold and a default deletion date.

## Six operational heuristics
1. **Divide by 30 Diagnostic.** Take the stated timeline, divide it by about 30, and ask *"What would have to be true to prove this by that date?"* The answer exposes fake constraints.
2. **Orders-of-Magnitude Ladder, 10x up to 1,000,000x.** Raise one target until you reach a physical limit. Choose the highest target you can verify. At 10x, remove unnecessary steps. At 100x, automate end to end. At 1,000x, change the representation or protocol. At 100,000x to 1,000,000x, dissolve or invert the class of problem.
3. **Build Beats Debate.** When building a working sandbox takes less time than another alignment meeting, skip the meeting. Test the alternatives with users or have the team try them.
4. **First-Principles Scope Cut.** Ask which 20% of paths cause 90% of user pain. Delete parity work for dead paths before writing the first line.
5. **Verify Before Velocity.** Never shorten a timeline by cutting proof. Replace *slow manual quality assurance (QA)* with *automated shadow-traffic or dry-run checks* built in Step 0.
6. **Pre-Committed Kill Rule.** Set a numeric threshold for keeping each experiment, prototype or incremental replacement of a legacy system. Pick a date to delete the options that fail.
