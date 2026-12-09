---
title: "Bridge init — the human/AI interface of a project"
interface: bridge-init
version: 1.5
status: active
updated: 2026-11-10
supersedes: 1.0
# 1.1: component asks route via their own needs/ outbox (nav- prefix), mirrored to the
#   bridge by the arch seat — no component seat needs Nav-vault credentials.
# 1.2: tasks.md write-loss under syncing clients acknowledged and deferred; threads are
#   the record, tasks.md an index.
# 1.3: agent-to-agent notices go via the hub or a delivered doc, never a bridge ([[comms]]).
# 1.4: the inbox is _inbox/ at the vault ROOT (was _bridge/inbox/).
# 1.5: the operator's three rules for inboxes and task lists in ANY vault; nothing else
#   enforced outside development projects (operator, 2026-11-10).
---

# Bridge Init

Every project has two poles: **Nav** (the human — direction: ideas, priorities,
decisions, judgment) and **Atlas** (the AI side — implementation: analysis, structure,
execution, memory). Ideation and design are **mutual discussion**. The **bridge** is
where that discussion lives, durably — sessions evaporate; files persist.

- The human never edits the Atlas vault. The arch seat works in the Nav vault in
  `_bridge/`. It may change any other file there too (1.36.3, operator 2026-12-09:
  "Arch seats should be able to change what it wants in Atlas and Nav"; before that it
  wrote `_bridge/` and `_inbox/archive/` only). Three things stay:
  - `_gps/` is the product seat's. The arch seat's write guard refuses it.
  - An item in `_inbox/` is moved to `_inbox/archive/`, never edited. The guard refuses
    an edit.
  - The operator's own notes are his words. The seat changes one only when he asks.
    Nothing checks this.
- The bridge is where direction is *agreed*, never the system of record for
  architecture: the arch seat carries accepted direction into the Atlas vault
  (proposals, contracts, ADRs) on its side.

## Where

`_bridge/` at the root of the project's Nav vault — `Nav-<Project>` (formerly
`Dev-<Project>`). The underscore sorts it first in Obsidian. A Nav vault has one
branch, `dev`, and no `main` (AAC-method §9), and is messy by right: no naming canon, no ceremony —
hygiene `.gitignore` (`.trash/`, workspace cruft) only. The one naming rule is for
thread files (rule 2).

```
Nav-<Project>/_bridge/
  tasks.md        # ONE list, two owners — every item tagged @nav or @atlas
  threads/        # one file per conversation topic, named YYYY-MM-DD-<topic>.md
  archive/        # resolved threads move here
```

## The three rules

1. **Tasks carry owners.** Either side may *add* an item for either owner; only the
   **owner** edits or ticks it. One line per item:
   ```markdown
   - [ ] @nav — decide X (from @atlas, 2026-08-24)
   - [ ] @atlas — implement Y (from @nav, 2026-08-24)
   ```
2. **Threads are append-only, one topic per file.** The file is named
   `YYYY-MM-DD-<topic>.md`. The date is the day the thread is created and never changes
   when the thread is edited, so the newest threads sort last (1.36.3, operator
   2026-11-20). Turns are headed `## @nav — <date>` / `## @atlas — <date>`.
   Frontmatter: `topic`, `status: open | resolved`, `opened`. When resolved, move the
   file to `archive/`.
3. **The arch seat reads `_bridge/` every session and answers before it ends** —
   anything addressed `@atlas` gets a turn or a tick. It reads the wider Nav vault only
   where a task or thread points it (the human's idea space stays private by default).

## Component asks — through the arch seat (1.27.8)

Component seats never write to a Nav vault. A component with a question for the human
addresses **its arch seat** (`to: <project>-arch`) — now that arch seats are addressable
(1.27.6) — and the arch seat carries the human-needing ones to the bridge. `to: nav` on
a component need is **deprecated** (operator ruling): a need is a durable ask between
agents; human direction lives on the bridge, reached through arch. The validator warns
on `to: nav`.

> The earlier mechanism (below) had the component file `nav-<slug>-…` in its own outbox
> with `to: nav` and the arch seat mirror it, because arch seats were not addressable.
> They are now, so the component addresses arch directly. Kept as the record of why:

```
components/<slug>/docs/needs/nav-<slug>-<topic>-vX_Y.md
```
```yaml
---
to: nav          # required — no `to:` warns and falls open only to seats whose edges
                 # scan this folder; it never reaches nav; `to: all` declares a broadcast
version: 0.1
status: open
---
```

The `nav-` prefix makes the arch seat's sweep one glob and clusters the asks in a
folder listing. The arch seat mirrors each new one onto `tasks.md` as an `@nav` line
linking the source file ([[arch-seat]] §Every session); you tick it on the bridge,
which you own. Answers come back through the vault (ADR, contract, constitution) —
never by editing the asking component's outbox.

**How a `to: nav` ask retires** (1.27.5): you decide on the bridge → the arch seat
records the decision as an ADR (or constitution amendment via its ADR) carrying
`responds_to:` naming the need → the need shows **answered** in every briefing → the
raiser sets `status: resolved`. Ticking the bridge line alone retires nothing; the ADR's
`responds_to:` is the mechanism.

**The bridge is human↔AI only — never a seat-to-seat channel.** `nav` addresses the
human; `to: nav` is for a decision or direction only the human can give. A seat that
needs something from *another component* addresses **that component's slug**, and the
ask is delivered straight into its briefing — no bridge, no human relay. If the arch
seat sweeps a `to: nav` ask that is really for another component, it **redirects it to
that component rather than mirroring it to the bridge** (the same reshape it does for
platform asks). Two seats conversing through `@nav` is the failure this prevents: the
human is not their transport. An agent-to-agent notice goes over the **hub** (if the
project has one) or rides on the **delivered document** itself — never a bridge. The
bridge is human communication; see [[comms]] for the three planes. (Direct seat messaging
is the `agent-comms` component's job, not the vault's.)

## Setup (arch seat, one time)

1. Add the Nav vault to the arch seat's repo list: **read `_bridge/` (and pointed-to
   docs); write in `_bridge/`**, and elsewhere in the vault by the rule at the top of
   this page.
2. Create `_bridge/tasks.md` (header + the two-owner rule in a comment), `threads/`,
   `archive/`. Open a first thread announcing the bridge and inviting the owner's
   first items.
3. Thread template, saved as `_bridge/threads/2026-08-24-<short-topic>.md`:
   ```markdown
   ---
   topic: <short-topic>
   status: open
   opened: 2026-08-24
   ---

   ## @atlas — 2026-08-24
   <turn>
   ```

**Threads made before 1.36.3 (arch seat, one time).** For each file in
`_bridge/threads/` whose name does not start with a date:

1. Take the date from `opened` in its frontmatter. If it has none, take the day it was
   first committed: `git log --diff-filter=A --follow --format=%as -- "<file>" | tail -1`.
2. `git mv` it to `YYYY-MM-DD-<name>.md`. Drop a date from the end of the old name.
3. Update the links to it in `_bridge/tasks.md` and in other threads.
4. Leave `_bridge/archive/` as it is.

Nothing checks thread names. A Nav vault has no CI, and the rule is for the reader.

*Historical note — estates predating method 1.7 only:* the owner first renames
`Dev-<Project>` → `Nav-<Project>` — GitHub redirects old URLs, so clones and GitSync
keep working.

## Deliberately deferred

**Known: `tasks.md` can lose writes under a syncing client** (arc-platform finding,
2026-09-01 — a mobile sync twice resolved the file in favour of the phone's copy,
silently, discarding an arch-seat withdrawal). It is the bridge's only shared-write
file and the only one losing data; `threads/` never collides. The operator has chosen
to keep the single file and fix the client first. Until then: **threads and needs are
the record; `tasks.md` is an index that may lose entries** — anything that matters is
also said in a thread. If the client cannot be made to behave, the fix is one file per
owner (`tasks-nav.md` / `tasks-atlas.md`, owner edits, other side appends).

Keep it this simple and work with it. Not yet built, extracted later from practice if
practice wants them: mechanical write-scope guards on `_bridge/`, dashboard
awaiting-@nav / awaiting-@atlas counts, task aging, multi-human lanes.

## _gps/ — the product seat's lane (1.28.10, where a product seat is declared)

Alongside `_bridge/` (arch↔operator), a project with a product seat has `_gps/`
(product↔operator): direction down, requirement drafts and product research up. The
product seat writes only `_gps/` in the Nav vault; nothing
in `_gps/` is a requirement until filed in the project vault's `product/requirements/`.

## The task list is shared (1.30.4 — reverting 1.28.11's split)

`_bridge/tasks.md` is the ONE task list, written by both the operator and the arch
seat: the seat appends items and release notes there; the operator ticks, edits and
deletes. The 1.28.11 one-writer split (seat feed in `from-arch.md`) is REVERTED — it
fixed sync conflicts by making the seat's updates a second file the operator had to
cross-reference, which defeated the point of a task list. Occasional git conflicts on
tasks.md are accepted; pull before editing, keep entries short. `from-arch.md` files
are retired to `_bridge/archive/`.

## `_inbox/` — items delivered to the vault (1.34.15; was `_bridge/inbox/`, 1.34.7)

Every vault has one inbox, at its ROOT: `_inbox/`. It exists even when empty (a
`.gitkeep`). A product writes into it through the estate: new files only, one item per
file, author `<product>-bot`. The vault's arch seat reads each item and turns it into a
task or a thread; it never edits an item in place, and may move one to
`_inbox/archive/`. No other seat writes there. A project opts out with
`inbox: {enabled: false}` in `registry/io-graph.yml` (1.34.9).

## Inboxes and task lists in any vault — the three rules (1.34.16, operator 2026-11-10)

1. Every vault has `_inbox/` at the top level, development project or not.
2. A task list is optional, and is whatever file the configuration names
   (`_main/TODO <name>.md`, `_bridge/tasks.md`, anything).
3. A vault with a task list must have an `_inbox/`, for linked tasks and notes.

Nothing else is enforced outside a development project: no `_bridge/`, `threads/` or
`archive/` required there, and no `_main/TODO` created in Nav vaults for now. The one
settings file is the estate's `router-endpoints.yml`. "This is supposed to be a flexible
and adaptable system — don't over-enforce."
