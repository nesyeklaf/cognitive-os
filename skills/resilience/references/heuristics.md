# Stoa — Failure Modes & Operational Heuristics

## Named Failure Modes (Anti-Patterns)
- **Disguised One-Way Door:** Running blocking DDL (`ALTER TABLE`, `DROP COLUMN`), destructive down-migrations, or unguarded external side effects without reversible staging.
- **External Coupling in Hot Path:** Calling third-party APIs (CRM, ERP, SMTP) synchronously inside an incoming webhook or request handler so external stalls cascade inward.
- **Panic Engineering (P1 Chaos):** Multiple engineers blindly restarting pods, flushing Redis caches (`FLUSHALL`), or patching live DB state during an active outage without change freeze or single IC.
- **Metricless "Add Monitoring" Hand-Wave:** Shipping risky changes with dashboards but zero pre-agreed numeric stop/rollback thresholds or decision owner.

## Operational Heuristics
1. **Dichotomy Boundary Rule:** Isolate every external system behind signature/input validation, idempotent local persistence, and a transactional outbox with isolated async per-sink workers.
2. **Expand-Contract Mandate:** Split destructive DB or API changes into separate reversible releases guarded by short `lock_timeout`/`statement_timeout`, `CONCURRENTLY`, and `NOT VALID` validation.
3. **Idempotency by Default:** Assume external webhooks, retries, and workers will deliver duplicates and out-of-order events; enforce idempotency keys at the persistence boundary.
4. **Contain Before Diagnosing (P1 Rule):** Declare one Incident Commander, freeze uncoordinated mutations, ban blind cache flushes, and roll back the recent Two-Way deploy before root-cause hunting.
5. **Explicit Abort Ceiling:** Lock pre-agreed numeric halt/rollback thresholds (lag, error rate, lock queue, DLQ) and the named owner authorized to execute them before starting.
