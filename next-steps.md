---
title: Next steps
owner: atlas.arch
updated: 2026-12-09
---

# Next steps

**TL;DR:** released is **v1.36.2** (2026-11-18). The estate is pinned 1.36.1. **1.36.3
is prepared on `dev` and not released**: the operator holds it (2026-12-09). The record
step of the Codex trust tool is still not proved on a real seat: the two seats tried on
2026-12-09 were ready already. Nothing is being built for memory. Nine decisions wait for the operator; they
are listed in `Nav-Atlas/_bridge/tasks.md`. This page was rewritten on
2026-12-01 in the documentation clean-up (hub #17482). The page before it is in git at
`58e84fd`; the steps of the 1.36 migration are in `release-notes.md`.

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
- **Method CI:** green on `dev`. It runs one test file by name. The other ten are run by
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

Before release:

1. The record step of `codex_trust.py` runs on one real Codex seat and ends
   `codex_trust: ready`. It has run only here, on a scratch Codex home. Tried on
   2026-12-09 on the operator's go: agent-skeleton and agent-comms were both ready
   already, so there was nothing to record (hub #18037). Still not proved. It needs a
   real Codex seat with untrusted hooks: a new seat, or arc-gis arch once its folder is
   trusted.
2. The operator's word to release. On 2026-12-09 he said to hold it.
3. Then: an entry in `release-notes.md`, the merge to `main`, the tag `v1.36.3`, the
   tests run from a clean clone of the tag, a note to the orchestrator.

What a vault does when it pins 1.36.3 from 1.36.1: component seats re-copy
`atlas-context.sh` (the 1.36.2 change); each arch seat renames its older bridge threads
once. No other seat step.

## Waits for the operator

The same list, one line each, is in `Nav-Atlas/_bridge/tasks.md`.

1. **Release of 1.36.3**: held by the operator, 2026-12-09. When vaults pin it is
   decided with the release.
2. **arc-gis arch, a Codex seat with no briefing** (hub #15995, state of 2026-11-18):
   Codex does not trust its folder. Folder trust is seat provisioning's and needs a
   person or his word that the orchestrator may write it.
3. **Three needs from projects**, each sound, each waits for his go:
   - **Contract version read as a number** (agent-eco.arch; need in Atlas-AgentEco,
     `components/arch/docs/needs/agenteco-needs-drift-version-parsing-v0_1.md`). An
     unquoted `version: 0.10` is read as 0.1, so a consumer behind reads aligned.
     Proposed: read the version as written, so no vault has to change. Second half: the
     drift label takes the most severe class among all versions after the pin.
   - **Two active versions of one interface** (agent-eco sync-compile, hub #13279; need
     in Atlas-AgentEco, `components/sync-compile/docs/needs/`). Proposed: warn in the
     release that adds the check, error from the next estate release.
   - **Card stamp on needs-only publishes** (arc-platform.arch; need in Atlas-ArcPlatform,
     `components/arch/docs/needs/arc-platform-card-stamp-conflict-finding-v0_1.md`).
     Proposed: stamp `component.md` only when the component itself changes.
4. **Feature branches in code repos** (sync-compile, hub #14459): `atlas-sync.sh` moves a
   clean code repo on any named branch to the work branch at every briefing. Proposed:
   move it only from the release branch and name any other branch in the briefing. This
   changes `AAC-method.md` section 9.
5. **`method-ci.yml`**: the change that runs every test file waits for his key
   (`Nav-Atlas/_bridge/threads/2026-11-17-method-ci-all-tests.md`).
6. **Skills repo branch**: the repo has only `main`, the orchestrator project declares
   `work: dev`. Either the repo gets a `dev` or a component may name its own work
   branch, which is a rule change. Also whether the skills repo joins the management
   repos that `development-and-release.md` does not cover.
7. **Root `.gitignore` ownership**: an arch seat cannot change its vault's root
   `.gitignore`. Rule needed: an exact-file grant, and who owns the root of a Nav vault.
8. **Version numbering protocol**: the method says patch numbers are untagged development
   states; ArcPlatform tags fix releases and uses candidates. One rule needed, apart from
   the release path (operator, 2026-11-11).
9. **Nav-AgentEco credentials**: rotate the three the scan found. Not re-checked since
   2026-10-27.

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
  not ready then, read ready with the tool from `dev` at `3b6da94` (hub #18037). Left
  from that list: arc-gis arch, not re-read.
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
- The estate-skills seat could not merge on 2026-11-18. `skills.md` says so; take the
  line out when the orchestrator says it merges.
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
- **The pitch**: one slide that says Atlas in one picture, and a diagram convention
  (notes in `Nav-Atlas/_inbox/archive/`, read 2026-12-01; both wait for the operator's
  word).

## Housekeeping, theirs

- 33 needs the method has answered still carried `status: open` in their raisers' vaults
  on 2026-11-18 (orchestrator 18). Retiring is the raiser's. Not re-counted since.
