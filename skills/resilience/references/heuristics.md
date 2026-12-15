# Stoa failure modes and operational heuristics

## Named failure modes

- **Disguised One-Way Door.** Running blocking data definition language (DDL) statements such as `ALTER TABLE` or `DROP COLUMN`, destructive down-migrations, or unguarded external side effects without reversible stages.
- **External coupling in hot path.** An incoming webhook or request handler calls a third-party API, such as a CRM, an ERP system, or an SMTP service, synchronously. A stall in the external system then spreads into your service.
- **Panic engineering (P1 chaos).** During an active outage, several engineers restart pods, flush Redis caches with `FLUSHALL`, or patch live database state without a diagnosis, a change freeze, or a single incident commander.
- **Monitoring without thresholds.** A risky change ships with dashboards but without agreed numeric stop or rollback thresholds and without a decision owner.

## Operational heuristics

1. **Dichotomy boundary rule.** Put every external system behind signature and input validation, idempotent local persistence, and a transactional outbox with a separate asynchronous worker for each sink.
2. **Expand-contract mandate.** Split destructive database or API changes into separate reversible releases: add the new form, migrate, then remove the old form. Guard them with short `lock_timeout` and `statement_timeout` values, `CONCURRENTLY`, and `NOT VALID` followed by separate validation.
3. **Idempotency by default.** Assume external webhooks, retries, and workers deliver duplicates and out-of-order events. Enforce idempotency keys at the persistence boundary.
4. **Contain before diagnosing (P1 rule).** Declare one Incident Commander, stop uncoordinated changes, forbid cache flushes without a diagnosis, and roll back the recent reversible deployment before investigating the cause.
5. **Explicit abort ceiling.** Before you start, agree on numeric halt and rollback thresholds for lag, error rate, lock queue, and dead-letter queue (DLQ). Name the owner allowed to execute them.
