# Pramana failure modes and operational heuristics

## Named failure modes

- **Mock tautology.** Tests run against mocked clients, timers, or transports that only echo the author's assumptions, while real TCP, SMTP, or HTTP framing fails in production.
- **Coverage mirage.** Static happy-path examples reach high line coverage but miss concurrency races, partial failures, and malformed wire inputs.
- **Disconnected specification lint.** A static check validates `openapi.yaml` or JSON schemas while the compiled server drifts on live status codes, headers, or error shapes.
- **Unverified oracle.** Nobody has injected a deliberate bug or mutation into the code under test, so nobody knows whether the suite fails when an invariant breaks.

## Operational heuristics

1. **Real-boundary rule.** Run at least one live verification rig against the real compiled binary and a real local protocol sink, such as TCP, HTTP, SMTP, or a child process. In-process mocks alone are not enough.
2. **Laws over examples.** Replace brittle static examples with invariants. Test them across randomized or fuzzed inputs with tools such as `go test -fuzz`, `rapid`, or `fast-check`.
3. **Reference-model oracle.** For stateful dispatchers, pools, or protocol engines, drive randomized asynchronous command sequences against both the real code and a tiny reference state machine of about 30 lines.
4. **Contract coupling.** Generate strict server types from OpenAPI or JSON schemas. In CI, fuzz the running binary with valid, invalid, and boundary payloads, for example with `schemathesis`.
5. **Mutation sanity check.** Inject one intentional bug, race yield, or contract violation as a negative proof. Confirm that both the oracle and the live rig fail.
