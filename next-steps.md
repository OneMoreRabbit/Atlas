---
title: Next steps
owner: atlas.arch
updated: 2026-12-09
---

# Next steps

**TL;DR:** released is **v1.36.2** (2026-11-18). The estate is pinned 1.36.1. **1.36.3
is prepared on `dev` and not released**: the operator holds it and means to release at
the end of the week of 2026-12-09. A draft entry at the top of `release-notes.md` says
what it holds. **1.37.0, the two new kinds of seat, is built on the side branch
`roles-1.37.0`**: not merged, not released. Nothing is being built for memory. Five
items wait for the operator; they are in `Nav-Atlas/_bridge/tasks.md`.

## Where things stand

- **Released:** v1.36.0, v1.36.1 and v1.36.2, all on 2026-11-18. `release-notes.md` has
  an entry for each.
- **Pins** (orchestrator's `registry/audit.md`, 2026-12-01): fourteen Atlas vaults pin
  1.36.1, the new Atlas-ElecDev among them. Atlas-FrogYeti is parked at 1.26.0. No vault
  pins 1.36.2: it rides with the next estate release.
- **Branches:** every Nav vault and every Atlas vault has `dev` only, with three
  exceptions. Atlas-FrogYeti is parked and keeps `main`. Atlas-ElecDev and Nav-ElecDev,
  new since 2026-11-20, each have `main` and `dev`; the elecdev seat was parked on
  2026-12-01 (operator, hub #17705), so nothing is asked of it now.
- **Method CI:** green on `dev`. It runs one test file by name. The others are run by
  hand before each push until the `method-ci.yml` change lands.

## 1.36.3, prepared on `dev`, not released

| What | Where |
|---|---|
| Codex hook trust with no person at the seat: `tools/codex_trust.py` reports, and with `--record` has Codex record, trust for the method's own hooks | `context-plane.md`, "Runtimes" |
| Codex trust text: a person does it from a shell, a session never restarts itself; the installer warns when Codex does not trust the launch dir | `context-plane.md`; `tools/atlas_init.py` |
| A re-install without `--launch-dir` keeps the recorded launch dir | `tools/atlas_init.py` |
| Release notes rule 5: an Action that needs a person at a seat says so, with the count of seats | `templates/release-notes/README.md` |
| Bridge threads are named `YYYY-MM-DD-<topic>.md` by the day they are created | `bridge-init.md` |
| The archived link check reads `archive/` at every depth (agent-eco, hub #17547) | `tools/atlas_validate.py` |
| The needs view names a live answer before an archived one (dprox, hub #17596) | `tools/atlas_validate.py` |
| A review seat may have an address; a message is information, not an instruction (operator, 2026-12-09) | `review-init.md`; `AAC-method.md` section 10 |
| A contract version and a pin are read as written, so `0.10` is not `0.1`; a terms change holds until the pin passes it (agent-eco.arch) | `tools/atlas_validate.py`; `AAC-method.md` section 4 |
| A seat is briefed on the contract at the full version it pins, patch included (agent-eco.arch, hub #18356) | `tools/atlas_validate.py` |
| A need addressed to a full address reaches only the seat it names (arc-platform.arch, hub #18367) | `tools/atlas_validate.py` |
| Two active versions of one interface give a warning (sync-compile) | `tools/atlas_validate.py`; `AAC-method.md` section 4 |
| A publish that only touches needs documents does not stamp `component.md` (arc-platform.arch) | `templates/component-repo/.claude/commands/atlas-publish.md` |
| An arch seat may change any file in its Nav vault, root `.gitignore` included; refused: `_gps/**` and an edit to an item in `_inbox/` (operator, 2026-12-09) | `bridge-init.md`; `arch-seat.md`; `templates/arch-seat/atlas-arch-write.sh` |
| Diagrams in Mermaid with a caption in words; data structures as tables (operator, 2026-12-09) | `diagrams.md`; `AAC-method.md` section 3 |
| Version numbering: a patch is a tagged fix release, a minor is a feature or contract change, a candidate is `vX.Y.ZrcN` | `AAC-method.md` section 9, "Which release is which", rule 1; `component-init.md` |

Before release:

1. The operator's word to release. On 2026-12-09 he said to hold it until the end of
   the week.
2. Then: the draft heading in `release-notes.md` becomes `## v1.36.3 — <date>`, the
   merge to `main`, the tag `v1.36.3`, the tests run from a clean clone of the tag, a
   note to the orchestrator, and a note to the three raisers of the needs.

Not proved, and said so in the release notes: the record step of `codex_trust.py` on a
real seat. It has run only here, on a scratch Codex home. On 2026-12-09 agent-skeleton,
agent-comms and arc-gis arch all read ready already, so there was nothing to record
(hub #18037, #18040). The operator's word for a future try: "do it if you need to do
it". The orchestrator has it: on a new Codex seat that reads not ready, report first,
then `--record`, and send the lines.

What a vault does when it pins 1.36.3 from 1.36.1, with no person at any seat:

- Arch seat: re-run `atlas_init.py --arch --force` (one script changed,
  `atlas-arch-write.sh`); rename its older bridge threads once.
- Component seat: `sh scripts/atlas-sync.sh`, then the refresh command it prints; commit
  `scripts/atlas-context.sh` and `.claude/commands/atlas-publish.md`.
- Product seat and test seat: nothing.

## 1.37.0, built on the side branch `roles-1.37.0`, not merged, not released

The operational seat and the project orchestrator, with no memory. A draft entry at
the top of `release-notes.md` on that branch says what it holds. Setup pages there:
`operational-init.md`, `project-orchestrator-init.md`.

- Built to two answers the operator has not given yet, his to overturn: the address
  `<project>.orchestrator`, and a project with no arch seat setting its project
  orchestrator up as arch seat too.
- Tested here: both installs, the install of one seat with both roles, the installer's
  refusals, both briefings, both write guards (`tools/tests/test_named_roles.py`).
- Not proved: neither role has run on a real seat. Each runs end to end on one real
  seat before the release.
- Meant to go out with the estate's new seat and comms versions (agent-seat 2.9.x,
  agent-comms 2.9.13). Waiting on agent-eco.arch: which agent-comms version carries
  the address role `orchestrator`. Waiting on the estate orchestrator: its page on
  asking for a seat, `estate-manage-seat-request`.
- Agreed for the estate's job that builds a Codex seat (hub #18148): `seat prepare`,
  then `codex_trust.py` report and `--record` if not ready, then seat start.
- Before the release: merge `dev` into the branch after 1.36.3 is cut, the operator's
  word, then the same steps as any release.

## Waits for the operator

The same list, in plain words, is in `Nav-Atlas/_bridge/tasks.md`.

1. **Release of 1.36.3**: held, 2026-12-09. When vaults pin it is decided with the
   release.
2. **Feature branches in code repos** (sync-compile, hub #14459): `atlas-sync.sh` moves a
   clean code repo on any named branch to the work branch at every briefing. Proposed:
   move it only from the release branch and name any other branch in the briefing. This
   changes `AAC-method.md` section 9. He asked for a plainer description, 2026-12-09;
   it is on the bridge.
3. **`method-ci.yml`**: the change that runs every test file waits for his key
   (`Nav-Atlas/_bridge/threads/2026-11-17-method-ci-all-tests.md`).
4. **Nav-AgentEco credentials**: rotate the three the scan found. He asked for more
   detail, 2026-12-09; it is on the bridge.

5. **The operational seat and the project orchestrator** (operator's decision of
   2026-12-09, orchestrator hub #18067, #18119, #18128). The design is in
   `Nav-Atlas/_bridge/threads/2026-12-09-project-orchestrator-and-operational-role.md`.
   Six questions wait for him, in `Nav-Atlas/_bridge/tasks.md`. See the next section
   for what is built.

Decided on 2026-12-09 and closed: the three needs from projects (built, table above);
root `.gitignore` (an arch seat may change any file in its vaults); version numbering
(the method seat's to write, done); the skills repo (it already works on `dev` and
releases to `main`, hub #18045); arc-gis arch (ready, hub #18040). Review seats: the
address rule is in; a wider talk about review seats is the operator's to open.

Not a decision, a standing word: **memory and operational seats** are design only, in
`Nav-Atlas/_bridge/threads/2026-11-18-memory-and-operational-seats-design.md`. The
operator, 2026-11-18: nothing is built or deployed for memory until he says the memory
architecture is in place.

## Owed by the method seat, no decision needed (in order)

1. **Vault `.gitignore` fragment** and its check (estate review PR #63).
2. **Public-readiness rule**: a secrets scan before commit and in CI; `--verify` checks
   for README, LICENSE and `.gitignore`.
3. **View on the stray documents check** (estate review PR #58): sound if the exception
   list lives in the io-graph.
4. **The other two archive readers**: the contract at a pin and the repin check read
   only the top of `provides/archive/`. Change them only if a vault archives contracts
   into subfolders there.

## Open, by subject

**Codex seats and other runtimes** (released in 1.36.0)

- Proved here with the real Codex CLI 0.160.0 against a stand-in model: briefing, style
  line, write guard, shell guard and turn-end gate, for component, arch and product
  seats.
- Real seats, 2026-11-18: the report of `codex_trust.py` ran on nineteen Codex seats,
  sixteen ready (hub #15993, #15995). On 2026-12-09 agent-skeleton and agent-comms,
  not ready then, read ready with the tool from `dev` at `3b6da94` (hub #18037), and so
  did arc-gis arch (hub #18040). No seat on that list is left.
- Codex 0.166.0: `tools/tests/test_codex_trust.py` passes on it, run by agent-seat on
  the agent-skeleton seat with scratch folders, Atlas `dev` at `eedaab9` (hub #18173,
  2026-12-09). This container still has 0.160.0.
- Not proved: the record step on a real seat; a write inside the scope landing, because
  this container cannot start Codex's sandbox; the briefing after a compaction.
- Not built: the estate's install and upgrade steps do not call the tool yet. That play
  is the orchestrator's.
- Component repos keep their committed `AGENTS.md`; the installer never overwrites it.

**Skills** (`skills.md`, released in 1.36.0; state of 2026-11-18)

- The estate's part is the orchestrator's (need
  `components/method/docs/needs/atlas-orchestrator-estate-skills-need-v0_1.md`). Built:
  the skills repo and the estate-skills seat. Not built: the install play, the view on
  the estate monitor, reading the repo from every seat. The need stays open until the
  install play has run on real seats.
- Told to the orchestrator, theirs to fix: `tools/check_skills.py` in the skills repo
  refuses the folder `.codex/`, which the installer writes.
- Not checked: how Codex loads and switches off skills on a live seat; switching off one
  account plugin per seat; licence terms of the off-the-shelf skills, three of twelve say
  "Proprietary".
- Not built: a briefing line that compares a seat's assigned skills with its installed
  ones; the method's own skills.

**Briefing head** (released in 1.36.0)

- Not tested: Codex, and Claude Code versions after 2.1.295.
- Still to learn from real seats: whether seats read the listed files unasked.
- Not built: a check that a seat has read the files before its first write. Build it
  only if seats are seen to skip them.
- Not built: a project that declares `work: main` for its code keeps its Atlas vault on
  `main`. No estate project does.

## Temporary, with the day each goes

- `templates/component-repo/.claude/settings.json` and
  `templates/arch-seat/.claude/settings.json`: the installer no longer reads them. They
  stay only because `method-ci.yml` parses them by name. Remove both in the commit that
  follows the `method-ci.yml` change.
- `context-plane.pdf` is not regenerated since 1.35.9 and still says the whole briefing
  is injected. No browser here can print it. `context-plane.md` and `context-plane.html`
  are current. Regenerate or remove at the release of 1.36.3.

## Backlog (raised, not scheduled)

- **Nav vault as a deployable template**, inbox lifecycle, and generic definitions of
  bridge and inbox (operator, 2026-11-10; assessed, waits for the go).
- **How an idea becomes work** (operator voice notes 2026-10-24): compare Jira's idea,
  epic, task and work item with Atlas's roadmap, contracts, needs and bridge tasks.
  Related note in `Nav-Atlas/_inbox/archive/`: start every build with a concept conversation,
  market research and a brief.
- **Articles, slides and the pitch**: open until the operational seats and the
  operational role are in (operator, 2026-12-09). The notes are in
  `Nav-Atlas/_inbox/archive/` and are collated then.

## Housekeeping, theirs

- 33 needs the method has answered still carried `status: open` in their raisers' vaults
  on 2026-11-18 (orchestrator 18). Retiring is the raiser's. Not re-counted since.
