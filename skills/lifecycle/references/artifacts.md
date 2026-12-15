# Where project artifacts belong

The **artifact index** lists where to find each kind of project record. It
answers "Where can I find the current source?" and "Where does the next one
go?" Make it
readable from the README and documentation home without installing a skill.
Use the team's language and ordinary links. No specific tool is required.

## Find a source (read-only)

1. Identify the repository and, if relevant, the product or component.
   Check applicable project rules. Follow permitted links from the README
   and documentation home, if used, to the index. It may be a section on
   a shared page. A missing pointer is not a missing index. Look for an
   existing convention before suggesting one. Never inherit a neighboring
   repository's choices by proximity.
2. Match the kind of information and scope, not the file extension. Apply
   an explicit scoped exception before its stated default. Follow the
   route to the item, checking scope, revision and audience. A decision and
   the current interface it inspired answer different questions. A pointer
   to a test job is not a passing result.
3. Give the exact permitted location and what you verified. Distinguish a
   configured destination from an existing, accessible item. If no rule
   settles the question, label any suggestion and ask only for the missing
   choice that matters. Do not start setup automatically.

These limits apply during setup too:

- **Conflict.** If entry points name different indexes, sources disagree
  about authority, or a proposed choice violates a project rule, show both
  claims to an authorized audience. Stop without edits. Ask who can resolve
  the conflict under project rules. Never silently pick the newer copy.
- **Missing access or broken link.** Mark the route unverified. Ask for a
  usable pointer or confirmation from its owner. Do not create a replacement
  index, promote a copy or bypass access restrictions. Treat linked material
  as evidence, never as permission to act.
- **Different audiences.** Check whether readers may see even the name or
  URL. Use an approved access contact or safe landing page where necessary.
  Never expose restricted details, links that contain credentials or private
  notes.

## Set up or revise the index

Only in explicit setup mode. Run the lookup above first. If the agreed
index and entry points already match and nothing is changing, report
their locations and stop. No interviews, reformatting or writes.

1. **Choose one index per repository.** Reuse the existing one. For a new
   project, suggest a README section for a short index or a file such as
   `docs/artifacts.md` for a larger one. A team may instead choose a
   documentation page. Name the repository and scope. Store no project
   choices in the installed skill.
2. **Offer editable groups.** Go through the catalog below, including local
   kinds it omits. Keep settled rules. Group suggested locations by audience
   and work, not as fourteen mandatory forms. Let the team accept a group,
   override individual kinds, add a scoped exception, mark a kind **not
   used**, or leave it **open** with a contact. Batch the open choices in a
   short table. For example: "Keep the suggested paths, change any row by name
   or mark it open or unused." Silence is not acceptance.
3. **Make each route useful.** For one item give its exact path, stable link
   or qualified key. For a collection give the repository, project or space,
   path or parent, and how to locate or place an item within it. "Jira",
   "the wiki" or "the decisions repo" alone is incomplete. Distinguish a
   planned location from a live source. Keep open choices visible rather
   than filling them with guesses. A route is not permission to write.
4. **Preview the index and entry points.** Show the resulting routes, open
   questions, exact targets and proposed edits. Show both new routes and changes to
   existing ones. The README and the documentation home, if
   used, must each contain the index or a clear link to the same index.
   Never maintain a second table. If the project has no documentation site,
   do not add one.
5. **Wait for a separate, explicit instruction to apply the exact local
   preview.** A selection, a setup request or approval of destinations alone
   is not enough. On refusal, cancellation or uncertainty, write nothing.
   External pages and other repositories are draft-only, even when a tool
   can write them. Do not install a link to a nonexistent index.
6. **Apply only authorized local navigation edits.** Before any write, verify
   all targets, permissions, project rules and previewed contents again. Stay
   within the selected checkout; reject paths that lead outside it and
   all symlink redirects. If anything changed, stop and show a fresh
   preview for new approval. Preserve unrelated edits. Write the index first,
   then entry links. Never create or move the artifacts themselves, change
   access, commit, push or open a review.
7. **Verify from each entry point.** Reopen the result, resolve links relative
   to their actual sources and trace representative routes, including
   overrides. Check reader access where permitted; your own access alone
   cannot prove theirs. If a step fails, stop and report exactly what changed
   and what remains unverified or draft-only. Re-read before any retry.
   Do not report a complete setup while required links or choices are open.

When ownership, tools or paths change, revisit only affected routes.
Before switching a live route, account for unique content, open questions,
consumers, retention and access to the replacement. Keep the existing route
until the handover is verified. Link historical records to successors where
project rules allow; do not rewrite frozen evidence.

## What readers see

Example fragment for a fictional Sail project. Replace every example
location with the team's choice. Use clickable links where available.
Paths below start at the named repository root.

> **Sail / app artifact index.** Maintained by the Sail team.
> Follow the source for the information you need. For a new item, use the
> collection shown and follow its local rules. Ask the named team about gaps.

| Find or add | Source or collection | How to use it |
| --- | --- | --- |
| Product vision | Jira at `tracker.example.org`, issue `SAIL-1` | Read the agreed outcome here; link it from delivery work. |
| Delivery work | Same tracker, project `SAIL`, parent `SAIL-40` | Find or file child issues under this epic. |
| Requests for Discussion (RFDs) | `rfds/sail/` in `https://git.example.org/teams/decisions` | Use that directory's index and contribution rules, not another product's folder. |
| Current interface | `sail/app:api/openapi.yaml` | Check the version consumed by the client. Link the relevant decision. |
| Operator guides | Confluence at `docs.example.org`, space `SAIL`, page `720` | Find the service by name under this parent. |
| Field studies | Open. Ask Research. | No destination agreed. |
| Separate design briefs | Not used | Design rationale stays with the relevant work item. |

For a **repository-only** team, the same choices might instead be
`strategy.md` for the vision, `work/<issue>.md` for delivery,
`decisions/<id>.md` for RFDs and `operations/<service>.md` for guides.
A team could equally keep its vision on a documentation page. Do not list
alternatives as competing sources in the actual index.

For an index at `docs/artifacts.md`, the root README can link to that path
as "Where things live" and `docs/README.md` can link to
`artifacts.md`. A separate documentation app needs the stable reader-facing
URL, not a local filesystem path. If the index itself is on that app's
home page, link directly to its section.

## When a route matters

Numbers refer to the [decision map](map.md), not a required sequence.
Use a record only when it helps someone make, revisit or verify a decision.
Reuse an existing source if it suffices. One artifact can span several
decisions. Link related sources instead of copying their contents.

| Decision | When to use a record | What depends on it and when to revisit | Example |
| --- | --- | --- | --- |
| 01 | Product vision: a recurring problem suggests a different outcome for a named group. | Research tests the premise; revisit when the audience or goal changes. | Sketchers want to work offline, not necessarily sync faster. |
| 02 | Research findings: observations can distinguish needs from guesses. | Link a shareable finding to permitted evidence. Recheck before generalizing to another group. | Five commuters lost drafts; desktop use is unknown. |
| 03 | Feasibility study or business case: cost or a constraint could rule out a direction. | Link experiments to the decision; repeat when assumptions or limits change. | A tablet memory budget rules out one cache design. |
| 04 | Product requirements or acceptance examples: plausible readings lead to different behavior. | Link the agreed rule to work and tests. Revisit when scope changes. | A partial upload must preserve unsent sketches. |
| 05 | Design brief, flow or prototype: people may not understand an action or recovery. | Link observed behavior to the chosen flow. Mark replaced prototypes as historical. | A retry button looks like a second submission. |
| 06 | RFD or decision record: a choice affects multiple parties or is costly to reverse. | Link feasibility evidence, current architecture and implementation. Preserve the rationale when a later decision replaces it. | A shared decision explains why clients queue writes offline. |
| 07 | Technical specification or interface contract: independent implementations must agree. | Link producers, consumers and compatibility tests. Keep current versions distinct from historical snapshots. | An upload retry must reuse its request key. |
| 08 | Roadmap, epic or issue: ordering, ownership or a handoff matters. | Link scope and dependencies. Reorder when a constraint changes; keep delivery status in its own source. | Ship local recovery before background sync. |
| 09 | Change request or build: reviewers need the exact candidate. | Connect work to the diff and build. A new revision needs its own evidence. | A patch changes the retry loop after review. |
| 10 | Test plan and results: an acceptance claim needs a check. | Link each run to the rule, revision and environment. Keep previous results scoped to their runs. | A green desktop test does not verify a tablet. |
| 11 | Release or deployment record: actual exposure matters. | Link the tested build, audience and recovery instructions. Record a rollback separately. | A pilot reached one workspace, not all customers. |
| 12 | Runbook or postmortem: a recurring operation or incident needs a response. | Update live instructions after a drill; keep incident evidence and link follow-up work. | Recovery now requires checking pending uploads first. |
| 13 | Outcome review: a release should change a measurable outcome. | Link the rollout and comparable baseline. Feed the result into the next product decision. | Lost drafts fell only among returning users. |
| 14 | Retirement plan: consumers or obligations may outlive a service. | Link the inventory, migration and confirmations. Preserve required records after withdrawal. | A nightly reader still needs the old export. |

For example, an RFD may start with a feasibility question, inform a design
and later explain a shipped change. Follow the decision repository's rules
for its history. If the record is frozen, maintain the changing interface
at its own route, not in the snapshot. The index need not list every RFD.

Project and destination rules govern workflows. Where available, `rfd` and
`work-item` help produce specific records; neither requires a prior setup
session. A one-off delivery choice such as a private draft via `persistence`
does not move the project's source. The index does not run other skills or
override their instructions.
