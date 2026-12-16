# Follow the feedback

- A client adds retries. More requests saturate the dependency, creating more timeouts. Trace delay, cancellation and backpressure before tuning concurrency.
- A team requires more approvals for every failure. Changes accumulate into larger batches with harder recovery. Consider smaller releases and earlier feedback before adding another gate.
- A gateway adds a cache. Check who owns invalidation, durability and recovery. Trace stale reads, not just throughput.
- A review queue grows. Moving a software boundary may leave the human bottleneck intact. Check ownership and handoff delay.

For each, compare the affected user's experience, operator burden, system behavior and ability to understand the change. Borrowed ideas include Arthur Koestler's nested systems and Donella Meadows' work on feedback, information and leverage.
