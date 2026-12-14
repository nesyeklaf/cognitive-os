# Holon — Domain Language, Failure Modes & Heuristics

## Convergence
- **Integral Holarchy (Koestler / Wilber / *Every Part Is a Whole*):** Every unit has `I` (comprehension), `It` (function), `We` (intent/alignment), and `They` (operations/environment).
- **Systems Thinking (Donella Meadows):** Information flows, feedback delays, and system goals outrank parameter tweaks by orders of magnitude.
- **Dependent Origination (*Pratītyasamutpāda*):** No service, queue, or gate exists in isolation; mutating one node alters the equilibrium of every coupled neighbor.

## Named Failure Modes (Anti-Patterns)
- **Local Optimization Trap:** Fixing a symptom at one node (e.g., adding retries or a cache) while amplifying load or failure upstream/downstream.
- **Boundary Leak (Broken Chesterton's Fence):** Violating an intentional invariant (e.g., making a stateless gateway stateful) without owning the resulting durability/recovery lifecycle.
- **Perverse Feedback Spiral:** Adding friction (weekly CAB gates, manual handoffs) that increases batch size, causing *more* failures and justifying *more* friction.
- **Conway Seam Mismatch:** Splitting runtime deployment boundaries (microservices/repos) to cure an organizational review bottleneck instead of fixing in-process seams and ownership.
- **Single-Quadrant Blindness:** Optimizing `It` throughput or `They` compliance theater while silently spiking `I` cognitive debt or `We` psychological unsafety.

## The Five Operational Heuristics
1. **Parent-Holon First:** Before touching a node, name the parent system whose SLA or health actually matters; reject changes that hurt the parent to flatter the child.
2. **Chesterton's Fence Test:** Ask why the current constraint exists (e.g., statelessness, monorepo, direct call) before tearing it down.
3. **Loop-Before-Knob:** Trace what happens at 10x load or after 3 cycles (`A -> B -> more A`) before tweaking any numeric knob (concurrency, timeouts, team splits).
4. **Meadows Ladder Climb:** Prefer changing *feedback signals* (backpressure, canary rollback, fast CI) or *rules/incentives* over adding queues, buffers, or approval boards.
5. **Four-Sides Conservation Check:** Debt rarely vanishes; it shifts across `I / It / We / They`. Name where the proposed change moves the pain.
