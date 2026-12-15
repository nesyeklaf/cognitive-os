---
name: threat-model
description: >-
  Run an adversarial security review on a design, API, auth flow, service, or
  agent tool boundary before shipping. Map trust boundaries and concrete
  exploit paths instead of generic checklists, and recommend minimal
  mechanical controls. USE WHEN: reviewing authentication and authorization,
  multi-tenant isolation, untrusted inputs, webhooks, secret handling, or
  agent tool permissions. NOT FOR: general diff correctness (review),
  reliability or rollback planning (resilience), or logical argument audits
  (stress-test).
---

# Threat model

Think like an attacker and trace concrete ways an adversary could abuse a change, service, or tool boundary. Change no files unless someone explicitly asks you to apply fixes.

## Core rules

1. **Map boundaries before hunting bugs.** Name the assets worth protecting and the actors: unauthenticated users, authenticated tenants, privileged operators, compromised dependencies, and untrusted prompt or tool output. Then name every place where untrusted data crosses a trust boundary.
2. **Require concrete exploit paths.** Reject generic checklist warnings such as "validate inputs" or "use HTTPS". Every finding states the attacker's starting position, the exact request or sequence, the missing or bypassed control, and the real impact.
3. **Probe every high-impact class.** Check these classes:
   - authorization and tenant isolation, including insecure direct object references (IDOR), privilege escalation, and missing scope checks
   - injection into SQL, shell commands, templates, headers, or prompts
   - server-side request forgery (SSRF) and abuse of outbound network access
   - secret leakage through logs, error messages, git, or environment variables
   - path traversal and unsafe parsing
   - missing rate or resource limits
4. **Recommend mechanical, fail-closed controls.** Prefer boundary enforcement, least-privilege credentials, strict allowlists, and isolated execution over prose warnings or soft conventions.

## Output

Provide three compact blocks:

- **Scope and trust boundaries:** the assets, actors, entrypoints, and untrusted input paths you inspected.
- **Findings (ordered by severity):** for each issue, the attacker's position, the exact exploit path as `file:line` or component, the concrete impact, and the smallest mechanical fix.
- **Accepted risks and gaps:** threat classes or components you did not inspect, such as runtime infrastructure or third-party dependencies.
