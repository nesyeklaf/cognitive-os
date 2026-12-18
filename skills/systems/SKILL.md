---
disable-model-invocation: true
name: systems
description: >-
  Trace how a change affects boundaries, feedback, incentives and neighboring systems. Use archaeology to map unknown code first.
---

# Trace the effect beyond the component

Start with the user outcome and the larger system that owns it. Identify what the component controls, what it depends on and what existing constraints protect. Check callers and history before recommending removal.

Follow a plausible change through repeated cycles or heavier load. What makes the effect grow? What limits it? Include delayed feedback, incentives and transferred work. For a retry policy, compare client success with queue growth, downstream load and recovery time.

Check who understands the result, who agrees on the purpose, how the system behaves and who operates it. Focus on the affected parties. A local improvement can leave more work, risk or confusion elsewhere.

Recommend the smallest intervention that changes the cause. Compare feedback, ownership, incentives and flow control with parameter tuning. Show the decisive boundary, mechanism, trade-off and observable result. Use [examples](references/heuristics.md) for difficult cases. When combined, establish boundaries before other checks.
