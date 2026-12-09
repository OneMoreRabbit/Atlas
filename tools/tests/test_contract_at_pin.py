#!/usr/bin/env python3
"""The contract a consumer is briefed on is the one at its pin, patch included (1.36.3).

The reader matched MAJOR.MINOR only and took the first live file. With 2.9.3 and 2.9.4
of one contract both live, a consumer pinned at 2.9.4 was briefed on 2.9.3's terms
(agent-comms via agent-eco.arch, hub #18341, #18356).
STAGED for CI: method-ci.yml runs tools/tests/test_retired_agreement.py by name; the
orchestrator owns the workflow edit that runs every tools/tests/test_*.py."""
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import atlas_validate as v  # noqa: E402

fails = []


def expect(good, what):
    if not good:
        fails.append(what)


def contract(folder, name, iface, version, status="active"):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(
        f"---\ninterface: {iface}\nversion: {version}\nstatus: {status}\n---\nbody\n",
        encoding="utf-8")


def at(folder, iface, pin):
    path, ver, note = v.contract_at_pin(folder, iface, pin)
    return (path.name if path else None), ver, note


with tempfile.TemporaryDirectory() as tmp:
    v.ROOT = Path(tmp)
    seat = Path(tmp) / "components" / "seat" / "docs" / "provides"
    contract(seat, "seat-v2_9_3.md", "seat", "2.9.3")
    contract(seat, "seat-v2_9_4.md", "seat", "2.9.4")
    contract(seat / "archive", "seat-v2_9_2.md", "seat", "2.9.2", "superseded")
    contract(seat / "archive", "seat-v2_8.md", "seat", "2.8", "superseded")

    name, ver, note = at(seat, "seat", "2.9.4")
    expect((name, ver, note) == ("seat-v2_9_4.md", "2.9.4", ""),
           f"pinned 2.9.4 with 2.9.3 also live: briefed on {ver} ({note!r})")
    name, ver, note = at(seat, "seat", "2.9.3")
    expect((name, ver, note) == ("seat-v2_9_3.md", "2.9.3", ""),
           f"pinned 2.9.3: briefed on {ver} ({note!r})")
    name, ver, note = at(seat, "seat", "2.9")
    expect((name, ver, note) == ("seat-v2_9_4.md", "2.9.4", ""),
           f"a pin with no patch takes the newest live 2.9: got {ver} ({note!r})")
    name, ver, note = at(seat, "seat", "2.9.2")
    expect(name == "seat-v2_9_2.md" and "ARCHIVED COPY" in note and "2.9.4" in note,
           f"an archived pin with a newer live version: {name}, {note!r}")
    name, ver, note = at(seat, "seat", "2.9.5")
    expect(name == "seat-v2_9_4.md" and "pinned 2.9.5 not found" in note,
           f"a pin that exists nowhere: {name}, {note!r}")

    # two-part contracts, the method's usual numbering, read as before
    plan = Path(tmp) / "components" / "rbac" / "docs" / "provides"
    contract(plan, "plan-v0_10.md", "plan", "0.10")
    contract(plan / "archive", "plan-v0_9.md", "plan", "0.9", "superseded")
    expect(at(plan, "plan", "0.10")[:2] == ("plan-v0_10.md", "0.10"), "pinned 0.10, live 0.10")
    expect(at(plan, "plan", "0.10.0")[:2] == ("plan-v0_10.md", "0.10"),
           "a pin of 0.10.0 does not find the contract at 0.10")
    name, ver, note = at(plan, "plan", "0.9")
    expect(name == "plan-v0_9.md" and "ARCHIVED COPY" in note, f"pinned 0.9, archived: {note!r}")
    expect(at(plan, "plan", "0.1")[0] == "plan-v0_10.md" and "not found" in at(plan, "plan", "0.1")[2],
           "pinned 0.1 is taken for 0.10")

    gone = Path(tmp) / "components" / "old" / "docs" / "provides"
    contract(gone / "archive", "x-v1_2.md", "x", "1.2", "superseded")
    name, ver, note = at(gone, "x", "1.2")
    expect(name == "x-v1_2.md" and "NOT in this folder" in note,
           f"nothing live, pin archived: {note!r}")
    expect(at(gone, "nope", "1.0")[0] is None, "an unknown interface returns a file")

if fails:
    sys.exit("contract at pin: " + "; ".join(fails))
print("contract at pin: the full version is matched; a pin with no patch takes the newest "
      "live patch; an archived pin is named as archived")
