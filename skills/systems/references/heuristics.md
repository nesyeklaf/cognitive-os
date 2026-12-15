# Holon domain language, failure modes, and heuristics

## Source traditions

- **Integral holarchy.** Arthur Koestler and Ken Wilber describe systems in which every part is also a whole. Every unit has four sides: I (comprehension), It (function), We (intent and alignment), and They (operations and environment).
- **Systems thinking (Donella Meadows).** Changes to information flows, feedback delays, and system goals have orders of magnitude more effect than parameter tweaks.
- **Dependent origination (*pratītyasamutpāda*).** No service, queue, or gate exists in isolation. Changing one node shifts the balance of every coupled neighbor.

## Named failure modes

- **Local optimization trap.** Fixing a symptom at one node, for example by adding retries or a cache, while increasing load or failure upstream or downstream.
- **Boundary leak (broken Chesterton's Fence).** Breaking an intentional invariant, for example by making a stateless gateway stateful, without taking ownership of the durability and recovery lifecycle that follows.
- **Perverse feedback spiral.** Adding friction, such as weekly change advisory board (CAB) approvals or manual handoffs, that increases batch size. Larger batches cause more failures, and the failures justify more friction.
- **Conway seam mismatch.** Splitting runtime deployment boundaries into microservices or separate repositories to fix an organizational review bottleneck, instead of fixing in-process seams and ownership.
- **Single-quadrant blindness.** Increasing throughput (It) or the appearance of compliance (They) while people lose track of how the system works (I) or feel less safe speaking up (We).

## Operational heuristics

1. **Parent holon first.** Before you touch a node, name the parent system whose SLA or health matters. Reject changes that help the child at the parent's expense.
2. **Chesterton's Fence test.** Before you remove a current constraint, such as statelessness, a monorepo, or a direct call, ask why it exists.
3. **Trace the loop first.** Before you tweak any numeric setting, such as concurrency, timeouts, or team splits, trace what happens at 10x load or after 3 cycles of the loop in which A causes B and B causes more A.
4. **Meadows' leverage points.** Prefer changing feedback signals, such as backpressure, canary rollback, or fast CI, or changing rules and incentives, over adding queues, buffers, or approval boards.
5. **Four-sides conservation check.** Debt rarely disappears. It moves between I, It, We, and They. Name where the proposed change moves it.
