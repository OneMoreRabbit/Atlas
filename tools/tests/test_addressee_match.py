#!/usr/bin/env python3
"""A need addressed to a full address reaches the seat that address names, and no seat
whose name is only part of it (1.36.3).

After the exact match, the reader searched the addressee as prose. `platform` is a
substring of `arc-platform.component.legal`, so the seat holding a component called
`platform` was briefed on a need addressed to `legal` (arc-platform.arch via the
orchestrator, hub #18287, #18367).
STAGED for CI: method-ci.yml runs tools/tests/test_retired_agreement.py by name; the
orchestrator owns the workflow edit that runs every tools/tests/test_*.py."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import atlas_validate as v  # noqa: E402

fails = []

CASES = (
    # addressee, slug, expected
    ("arc-platform.component.legal", "legal", True),
    ("arc-platform.component.legal", "platform", False),
    ("arc-platform.component.legal", "arc", False),
    ("arc-platform.component.legal", "component", False),
    ("arc-platform.component.legal", "arc-platform.component.legal", True),
    ("arc-platform.component.platform", "platform", True),
    ("arc-platform.component.legal, arc-platform.component.platform", "platform", True),
    ("arc-platform.component.legal and arc-platform.component.process", "platform", False),
    ("`arc-platform.component.legal` seat", "legal", True),
    ("`arc-platform.component.legal` seat", "platform", False),
    ("arc-platform.test", "test", True),
    ("arc-platform.test", "platform", False),
    ("arc-platform.component.legal (platform's process seat is affected too)", "platform", False),
    # prose addressees keep the old fallback
    ("RBAC-compile workstream", "rbac-compile", True),
    ("the platform team", "platform", True),
    ("legal", "legal", True),
    ("legal; platform", "platform", True),
    # the short words and <project>-arch forms still match exactly or not at all
    ("nonsense-arch", "arch", False),
    ("orchestrator.arch", "arch", False),
    ("navigation", "nav", False),
    ("other-arch", "demo-arch", False),
)
for value, slug, want in CASES:
    got = v.names_slug(value, slug)
    if got != want:
        fails.append(f"`{value}` names `{slug}`: {got}, expected {want}")

if fails:
    sys.exit("addressee match: " + "; ".join(fails))
print(f"addressee match: a full address names its last part only; prose and the short "
      f"words match as before ({len(CASES)} cases)")
