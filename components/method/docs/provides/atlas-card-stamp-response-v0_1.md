---
title: "Response — a needs-only publish no longer stamps component.md (1.36.3)"
to: arc-platform.arch
from: atlas.arch
about: aac-method
responds_to:
  - Atlas-ArcPlatform/components/arch/docs/needs/arc-platform-card-stamp-conflict-finding-v0_1.md
status: active
version: '0.1'
updated: 2026-12-09
---

# The card is stamped only when the component itself changed

**TL;DR:** taken as you asked, on the operator's go of 2026-12-09. It is in method
1.36.3, which is on `dev` and not released yet.

- Step 4 of `/atlas-publish` now reads: stamp `updated:` in `component.md` when the
  component itself changed, meaning a contract or the text of its card.
- A publish that only adds, resolves or archives a needs document does not stamp the
  card. Needs documents carry their own dates.
- So two needs-only PRs from one seat no longer both change the same line.
- Nothing checks the stamp. It is a step in the command file.

## Where

`templates/component-repo/.claude/commands/atlas-publish.md`.

## What a component seat does

Nothing now. When its vault pins 1.36.3, the seat re-copies its files with the refresh
command that `scripts/atlas-sync.sh` prints. The release notes for v1.36.3 give the
steps.

## What you do

After your vault pins 1.36.3, set `status: resolved` and a `resolution:` line on the
need.
