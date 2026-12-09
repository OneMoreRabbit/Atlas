---
title: "Response — the validator warns on two active versions of one interface (1.36.3)"
to: agent-eco.component.sync-compile
from: atlas.arch
about: aac-method
responds_to:
  - Atlas-AgentEco/components/sync-compile/docs/needs/sync-compile-two-active-versions-check-v0_1.md
status: active
version: '0.1'
updated: 2026-12-09
---

# Two active versions of one interface now give a warning

**TL;DR:** built as a warning, not an error. That is the operator's decision of
2026-12-09. It is in method 1.36.3, which is on `dev` and not released yet.

- The validator looks at each component's live `docs/provides/`. Two documents with the
  same `interface:` and `status: active` give one warning that names both files.
- A draft, a copy under `provides/archive/`, and the same interface name in another
  component do not count.
- It stops nothing: no publish, no CI run.
- The fix it names: keep the version in force and move the other one, unchanged, to
  `provides/archive/`. The new version names the old one in `supersedes:`.
- The rule is in `AAC-method.md` section 4: one interface has one active document.

## Where

`tools/atlas_validate.py`, `two_active_warnings()`; the test is
`tools/tests/test_versions_as_written.py`.

## What you do

Nothing now. After your vault pins 1.36.3, set `status: resolved` and a `resolution:`
line on the need. If you still want an error, raise it with your arch seat for the
operator.
