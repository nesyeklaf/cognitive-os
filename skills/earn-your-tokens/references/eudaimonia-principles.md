# Eudaimonia: domain language, principles, and heuristics

## 1. Terms

### The four sides and where verification belongs
A holon is a system, service, skill or workflow that is both a whole and part of a larger system. Check all four sides of each holon:

| Side | Question | Debt When Missing | Appropriate Proof |
|---|---|---|---|
| **It** (Behavior) | Does it do what it promises? | Technical debt | `● Hard`: schemas, types, behavioral laws or oracles, live verification |
| **We** (Intent) | Are we building the *right* thing? | Intent debt | `◐ Soft` plus outcomes: short Requests for Discussion (RFDs) but never architecture decision records (ADRs), metrics, owner sign-off on contracts |
| **I** (Understanding) | Can a human still explain it without AI? | Cognitive debt | `◐ Soft`: whiteboard test, questions with an expiry date, short visual maps |
| **They** (Operations) | Does it hold up in its environment? | Operational debt | `● Hard` probes, alerts, and runnable scripts, plus minimal trigger context at `◐` |

### Proof Lights
- **`● Hard`.** A machine verified it with tests, schemas, contracts, behavioral oracles, live rig runs, or metrics. It is valid only for the contract, build, and environment it ran on.
- **`◐ Soft`.** A dated confirmation by someone other than the author, or an LLM judgment. It is always a **hint**, never hard proof, and it decays into drift when it expires.
- **`◌ Claimed`.** Asserted without evidence.
- **`◇ Drift`.** The model or document and reality diverged through an orphan, a break, an expired proof, or a contradiction.

### The three content classes
Everything in a repository must belong to exactly one class, never to a blend of two:
1. **Executable Contract (`It`).** OpenAPI or JSON schemas, types, behavioral laws or oracles, and live verification loops. *A machine checks them; prose never repeats them.*
2. **Executable Procedure (`They`).** Runnable scripts, CLI recipes, and `verify` skills. *You run them as proof; prose covers only when to invoke them and their blast radius.*
3. **Human Card (`We` / `I` / `They`-context).** The Why, non-goals, the reasons behind One-Way Doors, and repository rules in `AGENTS.md`, a short `README`, and RFDs, never ADRs. *It fits on one screen, repeats no system facts, and carries an owner and review date or a Living Document rule.*

### Core terms and anti-patterns
- **Single Source of Truth (SSoT).** The one authoritative home for a fact.
- **Derived View.** A document or diagram that a script generates from the SSoT; nobody edits it by hand.
- **Poison Text.** Duplicated, stale, or contradictory prose in a repository that misleads coding agents without anyone noticing.
- **Scar-Tissue Rule.** A new prose rule, checklist bullet, or LLM gate added after a mishap instead of fixing the underlying seam, the boundary where the failure got in, or adding a deterministic check.
- **Prose-on-Prose Theater.** Running an LLM reviewer or a heavyweight template linter over natural language to imitate determinism on the wrong side.
- **MDA Trap.** The agent software, review process or specification becomes as complex as the product it governs, or more so.
- **Golden Mean (*Eudaimonia*).** Proportionate governance: as much machine proof as possible on `It`, runnable procedures on `They`, and thin, honest human text on `We` and `I`.

---

## 2. The six principles

1. **Match the Proof to the Side**
   Only `It` takes `● Hard` proofs. Never fake determinism on `We` or `I` with process bureaucracy, and never rely on prose specs to verify `It`.
2. **Push Proof Down, Keep Prose Thin**
   Move every verifiable claim down into schemas, types, behavioral laws or oracles, or live verification rigs. As the proof on `It` gets stronger, strip ceremony *out* of the layer above.
3. **One Fact, One Home**
   Every concrete system fact lives in exactly one SSoT. Everywhere else it appears as a Derived View or a link. Hand-copied facts become Poison Text.
4. **Governance Must Stay Lighter Than the Product**
   Reject the MDA Trap. Keep a gate, template, or rule only if its maintenance and cognitive cost is clearly smaller than the failure mode it prevents.
5. **Fix the Seam, Not the Rulebook**
   When the same drift repeats, harden the architectural seam, contract, or deterministic check. Do not append another Scar-Tissue Rule to `AGENTS.md`.
6. **Honest Softness Beats Fake Determinism**
   Irreducible human text such as the Why, boundaries, and runbook triggers is legitimately `◐ Soft`. Keep it short, honest, and set to expire instead of wrapping it in LLM review ceremonies.

---

## 3. The seven heuristics

1. **Four-Sides Triage**
   Before adding any rule, gate, review, or document, name the side it serves: `I`, `It`, `We`, or `They`. If it verifies `It` with prose or an LLM judge and no execution or measurement, reject it and build a deterministic check instead.
2. **Duplication Razor**
   Scan any document, such as a `README`, `AGENTS.md`, runbook, or brief, for concrete system facts: endpoints, flags, paths, limits, commands, rule IDs. If a fact already lives in code, configuration, or a schema, cut it from the prose and replace it with a link or a Derived View.
3. **One-Screen Cap**
   Any Human Card, such as a `README`, `AGENTS.md`, `SKILL.md`, RFD, or brief, that runs past about 60 lines or one screen either duplicates facts or hides a holon that should be split. Compress it, split it, or push the facts down.
4. **Scar-Tissue Test**
   Before adding a new policy bullet or workflow gate, ask: *"Could a type, schema, contract test, or simpler boundary make this failure impossible?"* If yes, fix the seam and add zero prose.
5. **Subtraction-First Budget**
   Every proposed addition to process, rules, or governance must name what it **deletes or simplifies**. Stronger verification of `It` should shrink the surrounding bureaucracy, not grow it.
6. **Poison-Text Audit**
   For every prose paragraph in a repository, ask: *"If a cold agent reads this in 3 months after code changed, could one stale word make it build the wrong thing?"* If yes, it is an `It` fact in disguise. Move it to the SSoT or delete it.
7. **Two-Way Door Fast Path**
   If one commit can reverse a change and the change alters no public contracts, data, or trust boundaries, add no extra ceremony: run the `It` checks and ship. Keep human and cross-model review for **One-Way Doors** and for **Contract Review**, which asks *"Is this the right contract?"* Never spend it on nitpicks about the implementation.
