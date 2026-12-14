# Pramana — Failure Modes & Operational Heuristics

## Named Failure Modes (Anti-Patterns)
- **Mock Tautology:** Testing mocked clients/timers/transports that merely echo the author's assumptions while real TCP/SMTP/HTTP framing fails in production.
- **Coverage Mirage:** High line coverage from static happy-path examples that misses concurrency races, partial failures, and malformed wire inputs.
- **Disconnected Spec Lint:** Validating `openapi.yaml` or JSON schemas statically while the compiled server drifts on live status codes, headers, or error shapes.
- **Unverified Oracle:** Writing a test suite without ever injecting a deliberate bug/mutation to prove the suite actually turns red when an invariant breaks.

## Operational Heuristics
1. **Real-Boundary Rule:** Run at least one live verification rig against the real compiled binary and a real local protocol sink (TCP/HTTP/SMTP/child process), not just in-process mocks.
2. **Laws Over Examples:** Replace brittle static examples with universal behavioral laws (invariants) tested across randomized or fuzzed inputs (`go test -fuzz`, `rapid`, `fast-check`).
3. **Reference-Model Oracle:** For stateful dispatchers, pools, or protocol engines, drive randomized async command sequences against both real code and a tiny ~30-line reference state machine.
4. **Contract Coupling:** Generate strict server types from OpenAPI/JSON schemas and fuzz live valid plus invalid/boundary payloads against the running binary (`schemathesis`) in CI.
5. **Mutation Sanity Check:** Inject one intentional bug, race yield, or contract violation as a negative proof to confirm the oracle and live rig fail red.
