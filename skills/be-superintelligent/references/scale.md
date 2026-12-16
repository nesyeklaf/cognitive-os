# Strategy and limits

## Choosing a mechanism

Try different structures before adding capacity. Choose only the ones that could change the decision.

- Collapse slow handoffs into a working sandbox when a cheap prototype resolves a debate. Give alternatives the same workload, trials and failure criteria. Discard throwaway implementations after learning from them.
- Separate a backlog by consequence and verifiability. Batch independently checkable low-risk changes. Keep decisions about user trust, pricing and irreversible effects with their owners.
- For a product bet, compare with what a small team starting today could omit. Preserve migration obligations to current users. Preview reversibly. Involve real users only within permission, with a success measure and an explicit end to exposure.
- Ask whether the service can stop performing work altogether. Counting avoided work requires evidence that demand, integrity and recovery still hold. Include the cost of maintaining any index or cache.

## Example ladder

Suppose a nightly reconciliation reads one million records to find a few changes. These are hypotheses about work avoided, in record-equivalents per run. They are alternative targets against the same starting point. They are neither compounded gains nor elapsed-time forecasts.

| Target | Work budget | Candidate mechanism | What could defeat it |
|---|---:|---|---|
| 1× | 1,000,000 | Measure the full scan and recovery baseline | A warm cache distorts the reference |
| 10× | 100,000 | Check changed partitions | Changes touch every partition |
| 100× | 10,000 | Use indexed dirty ranges | Index updates shift cost to writers |
| 1,000× | 1,000 | Coalesce updates per key | Intermediate states matter |
| 10,000× | 100 | Maintain incremental summaries | A correction invalidates prior totals |
| 100,000× | 10 | Verify changed groups against a trusted log | Late events or missing offsets |
| 1,000,000× | 1 | Verify a trusted no-change marker | Invalid marker requires fallback |

For 100 independently changed records requiring individual checks, a budget of 10 cannot handle the same task without a new guarantee or changed unit. Separate that case from a no-change run. Beyond this, ask whether work can move to the source transaction. Count its cost there. Verify the result against a full rebuild including missing, duplicate and reordered events.

## Failure record

For a failed attempt, identify all plausible contributors and a distinguishing observation. Allow unresolved causes.

- Wrong problem, false premise, invalid baseline or bad metric. Recreate the user outcome and test the assumption.
- Missing specification, authorization, observation or representative fixture. Name the smallest missing fact or independent check.
- Unsuitable method or tool, broken dependency, data quality, infrastructure or queue delay. Compare a known-good control and isolate the failing boundary.
- Physical or algorithmic bound. Show the derivation and assumptions. For weak economic returns, estimate break-even and the best alternative.
- Suspected model limit. Rule out context loss, unavailable tools and bad checks first. Compare matched trials before generalizing.

On a requested log, reuse the project's convention or `IMPOSSIBLE.md` at the repository root. Record date, status, goal, constraints, sanitized prompt, model and environment when known, revision, check and actual result, likely causes, evidence and what would justify a retry. Avoid secrets and raw private logs. On a retry, read open entries, preserve the original evidence and change the suspected cause. Run only if authorized. Mark solved only after passing the original acceptance criteria or clearly recording an agreed change to them.
