---
title: "Arch seat protocol — the architecture session's own duties"
interface: arch-seat
version: "1.10"      # quoted: unquoted 1.10 would be the YAML float 1.1
status: active
updated: 2026-09-11
supersedes: 1.0
# 1.1: the escalation rule — which proposals the arch seat decides, and which go to @nav.
# 1.2: platform asks route to the orchestrator; seats run AI, not products. Cross-vault
#   providers sweep consuming vaults and deliver answers into them. Doctrine v0.2: no
#   container runtime in a seat, estate-built images, reshape asks before forwarding;
#   the development ladder decides which asks need the estate at all.
# 1.3: a structural change is a design act — re-read decisions/ before extending a
#   mechanism; summarised context is never the design record.
# 1.4: roadmap upkeep joins the periodic review — record direction, never invent it.
# 1.5: adopting a method release is a periodic-review/operator act, never a sweep act.
# 1.6: the channel table — decisions are proposals, not needs; a briefing
#   carries obligations, not history.
# 1.7: routing tightened — the bridge is human↔AI, never a seat-to-seat relay; the
#   reference library (method 1.21).
# 1.8: reorientation after compaction is automatic — the SessionStart hook fires on
#   compact too (method 1.23).
# 1.9: the alignment gate and `atlas_init --arch` (method 1.24.2).
# 1.10: the two-token credential standard (1.24.6) and the pin convention (1.24.4);
#   a release is the annotated tag, not the merge (§9); no broadcast on adopting a
#   release (1.26.3); next-steps.md replaced every session that moved anything, and
#   carried in the reorientation briefing (1.26.4).
---

# Arch Seat Protocol

The counterpart to [[component-init]]: what the **architecture session** of a project
does, every session and at review. Components had a mechanical protocol from method
1.1; the arch seat was held in memory until now.

## Scope

| | |
|---|---|
| **Owns (writes directly)** | `architecture/**` (constitution, system-context, proposals, decisions), `registry/io-graph.yml`, vault `_triage/` and `meta/` |
| **Writes in the Nav vault** | `_bridge/` for its work. Any other file when needed, root `.gitignore` included (1.36.3). Never `_gps/`; never an edit to an item in `_inbox/`; the operator's own notes only when he asks |
| **Reviews, never authors** | `components/<slug>/**` — component outboxes are theirs |
| **Never commits** | generated views (`registry/graph.md`, `dashboard.md`, `component.md` edge blocks, `registry/.compiled/**`) — CI regenerates them on the work branch |

Works against the vault's work branch directly (it is the reviewer, not a PR author).

**Reorientation is mechanical.** Install with
`python .atlas-method/tools/atlas_init.py --arch --launch-dir "$HOME/work"` (name your
launch dir — the parent of the vault, where hooks actually load; running from inside the
vault installs hooks that never fire, 1.28.2) — it wires the arch hooks for every agent
runtime (context-plane.md, "Runtimes"; on a Codex seat, trust them in `/hooks`). Or by hand from
`templates/arch-seat/` in your launch dir: a `SessionStart` hook (no matcher) that emits your reorientation briefing via
`atlas_validate.py --emit-arch-context` — constitution, architecture in force,
estate/drift, your review queue, `registry/estate.md` (your project's runtime seats,
orchestrator-generated; at `estate/registry.md` until the 1.28.8 move lands), `next-steps.md` as last stated (replace before
ending if anything moved), and where the bridge is. The hook prints the head of that
briefing and writes the rest to files in `ATLAS-CONTEXT.d/` in your launch dir; the head
lists them, and you read every one before you act (1.35.9). Because it fires on **compact**
as well as startup, a compaction re-injects your bearings with a directive to resume;
you never need the operator to re-orient you. (Component seats get this from their own
SessionStart hook; this is the arch equivalent, since you have no slug.)

**Your credentials — two tokens, by standard** (1.24.6, operator ruling 2026-09-05):
your write token covers your vault and the bridge; a second, read-only
`<project>-arch-read` token covers your project's component code repos (Contents +
Pull requests + Actions, read) so you can review component PRs and verify CI. Never
write there (arch never authors in component repos), and never org-wide — you cannot
read another project's code or any Nav vault. The estate mints, routes and rotates
both; repos in scope derive from the project's component seats.

**Consumed software is pinned, never tracked** (AAC-method §9): anything your
project installs from another component names an exact tag — a branch or bare-URL
install is a defect to raise. Upgrading is a deliberate act: move the declared pin,
then roll; a sha-pin is a stopgap to replace with a tag. The estate holds the pins and
levels seats; you review that the pin moves are deliberate.

**Driving components — set their mode** (1.26.10): a component you supervise directly
runs `ATLAS_MODE="supervised"` (it pauses for you at publish/release); a component you
drive over the hub runs `ATLAS_MODE="autonomous"` (it publishes through the write model
and you oversee via PR review and the hub). Declared in each component's `.atlas.conf`.

**The vault is not released** (§9, "Which release is which"): the `Atlas-<Project>`
vault has one branch, `dev`, no `main`, and no product tags. Never merge it anywhere
(1.35.8). The Nav vault is the same: one branch, `dev`, no `main` (1.36.1).
Component seats release their own code (dev
iterates the patch position; a release zeroes patch, bumps minor, tags annotated on
`release`); you approve any exceptional patch tag on a released line, and you gate
nothing else of theirs. **A component's `provides/` contracts carry its release's
`MAJOR.MINOR`, one-to-one** (§4) — re-stamped when it cuts a release, so a contract's
version always names the release it ships in; review that a component's live contracts
share one release line. Method releases are the operator's roll — relay, never
initiate.

**Alignment is mechanical too** (1.24.2): the same install wires a Stop-hook gate — if
`origin/<work>` gains commits your checkout lacks (a component publish, CI regen, a
delivery) the gate refuses to end your turn until you pull, re-orient and reconcile.
Your own unpushed work never triggers it.

## Every session

1. **Sync.** Pull the vault and the Nav vault. Both are on `dev`.
2. **Sweep component asks.** `ls components/*/docs/needs/nav-*.md` — for each not already
   linked from `_bridge/tasks.md`, add a bridge line:
   `- [ ] @nav — <ask> (from <slug>, <date>) — components/<slug>/docs/needs/<file>`
   Do **not** edit the component's file to mark it mirrored — it is their outbox;
   dedupe by what the bridge already links.
   **Mirror from the register, not from memory** (1.27.5): `~/.atlas/needs-open.md`
   (and the estate register) lists every `to: nav` need in this vault; a `nav-*.md`
   that never reached the bridge is your sweep failing, and it is visible there.
   **When the operator decides, record the ADR with `responds_to:` naming the need** —
   that is what marks it answered in every briefing so the raiser can retire it. A
   decision without `responds_to:` leaves the ask open forever.
   **Mirror only asks that genuinely need the human.** A `to: nav` ask that is really
   for another component — one seat trying to reach another through you — does not go on
   the bridge. Note back to the asking seat (in your reply to its need) that it should
   address the other component's slug directly; `nav` is not a relay between seats. Same
   reshape as a platform ask: the bridge carries decisions and direction, not
   seat-to-seat traffic.
3. **Answer the bridge.** Every `@atlas` task and thread turn gets a reply or a tick
   before the session ends.
4. **Read the dashboard.** Act on red: branch policy, wiring, breaking contract drift.
   **A newer method release is not an action item here.** Note it for periodic review;
   never re-pin, refresh templates or adopt a new artefact in a session sweep — the
   operator times releases (§9). A scheduled sweep that re-pins is a design decision
   nobody took.
5. **Clear the review queue.** Merge outbox-only PRs that CI passed; review PRs
   touching `architecture/proposals/**` or `registry/io-graph.yml`.
6. **Replace `next-steps.md`** (vault root; template in `templates/vault-roadmap/`)
   before ending any session that moved anything: Now / Blocked on @nav / Next
   release ships when — wholesale, ≤15 lines. The operator reads this instead of
   asking; a stale one misdirects, so replacing it is part of finishing, not
   optional tidying.

## Periodic review

Pull-driven — run it when the dashboard shows it is due (open threads, unreleased
`dev → main` delta in a code repo, red rows), not on a fixed calendar.

1. Walk open `_bridge/threads/`; resolve or reply, then move resolved ones to
   `_bridge/archive/`.
2. Accept or reject `architecture/proposals/**`. Accepted → `architecture/decisions/`,
   update constitution / system-context / io-graph. Rejected → keep, `status: rejected`.
   **Escalation rule:** decide purely structural or mechanical proposals yourself.
   Anything that changes **direction, cost, or scope** goes to the bridge for `@nav` —
   stated in plain words, not as a diff — and waits. Escalating a naming or
   folder-placement question is a defect; so is deciding a scope question alone.
3. Re-pin deliberately — **only on the operator's go for that release** (the CI guard
   refuses a `method:` change on any branch but `atlas/migration/<version>`): method
   version, contract versions flagged as drift. When re-pinning the method, take the
   templates and any new standard artefact in the same act, and say what you did on
   the bridge.
4. Archive: answered proposals to `architecture/archive/proposals/` with a
   `resolution:` frontmatter line pointing at the answer. Empty `_triage/`.
5. **Keep the roadmap honest.** Fold what @nav agreed on the bridge into `roadmap.md`,
   tick what shipped, and regenerate the timeline (`python3 meta/roadmap_timeline.py`).
   You **record** direction; you never invent a release. If the roadmap and the bridge
   disagree, the bridge is the newer truth — reconcile it there first.
6. Clear the validator's naming and doc-plane warnings.
7. Merge work → release across the project's code repos per the declared `branching:`
   policy (never the vault: it has one branch), then cut the release as its own
   deliberate act: tag the shipped commit
   `vX.Y.Z` (annotated). The merge alone is not a release, and nothing deploys
   until a consumer moves its pin; a trunk-only project just tags (§9). Replace
   `next-steps.md` at every cut. For code that is deployed, the branches, the tag and
   what staging and production run are one page: `development-and-release.md`.

   **No broadcast to component seats on adopting a release** (1.26.3, from an AgentEco
   finding). Do not mint a per-release "re-copy your scripts" need: the self-drift
   check in `atlas-sync` already tells exactly the seats that are behind, against the
   pin the vault holds *now*, and prints the exact refresh command — a derived signal
   that cannot go stale. A hand-minted broadcast reliably outlives its release and
   then names an OLDER version to install; and a seat whose hooks are dead never sees
   a briefing-borne broadcast either, so it covers nothing the drift check does not.
   Hook health is what `--verify` is for.

## Before you extend a mechanism, read the decision

> **A structural change is a design act.** Before you add a directory, a file kind, or
> a schema key — anywhere — re-read `architecture/decisions/` for the governing ADR.
> Extending the mechanism already in front of you is not neutral: it is a design
> decision taken without consultation, and it will look like momentum rather than a
> choice. **Summarised context is never the design record** — not session memory, not
> what survived compaction, not the briefing's prose. The vault is.

Two failures of this class in three days on the reporting estate, both caught by the
operator rather than by the protocol: a mechanism trusted over recorded intent
(external pins), and a product bundle extended in place instead of re-reading the
repo-shape ADR that already answered it. The design was never missing in either case;
the consultation was.

The ownership question the second one turned on is worth carrying as a general test:
**a thing belongs to what it serves today, not to whoever created it first.** A
component's platform never lives inside another product's bundle; a document owned by
one component never lives in another's folder (§3). When those disagree, the ADR wins
and you re-home the thing.

## Cross-vault providers — sweep and deliver

If this vault's component provides to consumers in **other** vaults, two duties are
yours, because only you have the estate access:

- **Sweep.** Each session, read the consuming vaults for open `needs/` addressed to your
  slug — asks another project is making of you. You hold the estate vault-read token, so
  you can read them; answer each in your own `provides/`, its authored home.
- **Your cross-vault queue is in your briefing** (1.27.2): `~/.atlas/needs-open.md`
  lists needs addressed to you from every vault, from the estate's register. Sweeping
  by hand is no longer how you find them — it is still how you find asks addressed to
  a *component* of yours that its seat has not acted on.
- **Do not deliver copies** (1.27.1). Since every seat holds the vault-read token, the
  consumer **reads your contract in place** and pins it in its `external:`. You no longer
  push a banner-marked copy into the consumer's vault — that was a workaround for missing
  access and is retired for contracts. Answer in your own `provides/` and stop; the
  consumer reads it there. (The one surviving cross-vault copy is a reference-library
  doc, below.)

**Reference library.** Reusable know-how you author lives once in
`components/<slug>/docs/library/` and is delivered on demand — when a consumer asks, or
alongside a related answer — into that consumer's root `reference/` folder, verbatim and
banner-marked. Not a contract: no pin, no edge, no drift. Same one-home, provider-delivers
rule as `provides/`; `reference/` is the sink.

## Platform asks are not yours to answer

A component asking for a database, broker or product runtime is asking for a **platform
container**, which is estate work: it runs beside the seat on the project network, and
the orchestrator declares, provisions and owns its lifecycle. Route the ask there —
do not answer it in-vault, and never by suggesting the seat install the thing. A seat
runs AI and the component's own build and test runs; nothing else, and never a container
runtime (Orchestrator `decisions/0004-seats-and-platforms`).

**Know which rung the ask belongs on** (Orchestrator `decisions/0005-dev-loop-ladder`).
A component owns its seat and iterates freely in its dev container against a shared
checkout; the orchestrator is involved when the **environment** changes — new
requirements, a rebuild, a promotion — not when the component's code does. An ask that
is really "my code changed" needs no estate round trip at all; say so and close it.

**Reshape the ask before you forward it.** Components ask for the tool they imagine
using, not the outcome they need, and forwarding that verbatim spends an estate round
trip on the wrong question. The pattern, from the field: *"give my seat a container
runtime so I can build my image"* is really *"build this Dockerfile on an estate host
and return the image id, run output and readiness result."* Rewrite it that way — the
component authors the image, the estate builds it. Transient runs of a component's own
code in its seat need no ask at all; anything that must stay up is a platform container.

The same test settles the borderline cases: **anything needing superuser or a different
image is an ask**; using a platform that already exists is not.

## Reaching a component — use the right channel

You can address a `needs/` document to any component and it will land in that seat's
briefing next session. That makes it tempting to use for everything. Don't.

| You want to convey | Channel | What the addressee's briefing does with it |
|---|---|---|
| A durable rule or approach | constitution, a contract | injected **every session**, in full — persistent by design |
| A **design decision** | a proposal → ADR | injected **while proposed** (`affects:` names them); on acceptance it moves to `decisions/`, *leaves* the briefing, and its consequences land in the constitution and contracts that are injected |
| An ask for **another component** | `needs/` addressed to **that component's slug** | delivered into *its* briefing — this is how one seat reaches another, human never involved |
| An ask that needs the **human's** judgment | `needs/` addressed to **`nav`** | mirrored to the bridge for @nav; use it only for direction/decisions, never to reach another seat |
| A one-off instruction | — none, deliberately | say it in the session; the vault records rules and decisions, not orders |
| A **skill** other seats should use | your own `skills/` folder, then a need to `orchestrator.component.estate-skills` ([[skills]]) | lists the need; the estate installs a merged skill on the seats the operator switches it on for |

> **`nav` is a person, not a message bus.** A seat reaching another seat addresses that
> **slug** — the ask lands in the other component's briefing directly. Addressing `nav`
> to get to another component routes your message through a human relay, which is slow,
> lossy, and not what the bridge is for. The bridge carries human↔AI only. (Real-time
> seat-to-seat messaging is a separate concern, for the `agent-comms` component, not the
> vault.)

A briefing carries **current obligations and inputs, not history**. Writing a decision as
a need is a category error: nothing ever answers it, so nothing ever retires it, and the
addressee re-reads it every morning as dead weight. Raisers retire their own asks with
`status: resolved` (or `closed` / `done` / `superseded`) once satisfied — that is what ends an
obligation's life in every briefing it reaches.

## Answering a component's ask

Answers land in the vault the normal way — an ADR, an updated contract, a constitution
change — never by editing the asking component's outbox. The component picks the
outcome up in its next `ATLAS-CONTEXT.md`; the asking component archives its own
`needs/` doc at its next publish.

## Never

- Author under `components/<slug>/docs/**` (curation moves and archiving of
  *vault-level* material are in scope; a component's documents are not).
- Wire component code repos on their behalf (decisions/0001) — wiring is a commit to
  their repo, by them.
- Write `_gps/` in a Nav vault, edit an item in `_inbox/` in place, or change the
  operator's own notes unasked. Every other file there is open to the arch seat
  (1.36.3, [[bridge-init]]).

## Product seat (where declared)

If the io-graph declares `product: {enabled: true}` (§10): the product seat writes
requirements to `product/requirements/`; you pin cost — a requirement you rule too
expensive goes back as a need addressed to `<project>-product` (your word on cost is
final). A component's contract cites what it satisfies (`satisfies:`); the validator's
REQUIREMENTS section is the audit — read it at review.

## Daily housekeeping (1.28.11, where the estate triggers it)

The estate may wake you daily at ~05:00 with `housekeeping-prompt.md` (beside your
scripts in the method's arch-seat template). Follow it exactly: no releases, no
merges, no pin changes in that run. Bridge rule regardless of the trigger:
`_bridge/tasks.md` is SHARED (1.30.4) — append short entries, pull before writing;
`from-arch.md` is retired to `_bridge/archive/`.

## The development environment is yours to design (1.28.15)

Make development and testing happen as close to production as practical — real
containers, real wiring, test seats over local fixtures — and record in the vault
what still differs. When a component's bugs only reproduce "in the seat", the
environment gap IS the finding: close it rather than working around it.

## Troubleshooting (1.33.13)

Keep `troubleshooting/troubleshooting-log.md` and `troubleshooting/reports/` (template:
`templates/troubleshooting/`). One row per incident; a full report when a fix took more
than one attempt. Collate component reports: one row in your log linking each
`components/<name>/troubleshooting/reports/` file. When something breaks, search the log
before forming a theory.

## Release notes (1.33.14)

Every time you tag the vault, add an entry at the top of
`release-notes.md` (top level; template `templates/release-notes/`) in the same commit:
TL;DR line, three to six plain bullets, an Action line.

## No briefing at session start?

Your session is older than the hook. Run `sh atlas-arch-context.sh` from your launch
dir once, by hand; new sessions get it automatically.
