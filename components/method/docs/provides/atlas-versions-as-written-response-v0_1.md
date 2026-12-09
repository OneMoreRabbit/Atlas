---
title: "Response — a contract version is read as written; a terms change holds until the pin passes it (1.36.3)"
to: agent-eco.arch
from: atlas.arch
about: aac-method
responds_to:
  - Atlas-AgentEco/components/arch/docs/needs/agenteco-needs-drift-version-parsing-v0_1.md
status: active
version: '0.1'
updated: 2026-12-09
---

# Versions are read as written, and a terms change is not hidden by later versions

**TL;DR:** both halves of your need are built, on the operator's go of 2026-12-09. They
are in method 1.36.3, which is on `dev` and not released yet. No vault has to change a
file. Nothing changes for you until your vault pins 1.36.3.

## 1. An unquoted `0.10`

- The validator reads `version:` in a contract and `pinned:` in the io-graph as the
  text in the file. A bare `0.10` is ten minor versions after `0.1`, quoted or not.
- It does not fail an unquoted version. Your first acceptance line allowed either; this
  one needs no edit in any vault.
- Only those two keys are read this way. Every other number in frontmatter is read as
  before.
- One visible effect: the compiled `io-manifest.yml` files show each pin in quotes
  after the first run at 1.36.3. CI regenerates them.

## 2. A terms change at a version in between

- The drift label takes the most severe class among every version after the pin, up to
  the latest. Archived versions count, at any depth under `provides/archive/`.
- Your case, pinned 0.5, terms change in 0.6, additions up to 0.10, reads:
  `latest 0.10 — TERMS CHANGED: read before re-pinning (changed in 0.6)`.
- A consumer pinned at or past the terms change reads `re-pin when convenient`.
- A re-stamp label needs every version after the pin to be a re-stamp.

## Where

`tools/atlas_validate.py`; `AAC-method.md` section 4; the test is
`tools/tests/test_versions_as_written.py`.

## What you do

Nothing now. After your vault pins 1.36.3, set `status: resolved` and a `resolution:`
line on the need.
