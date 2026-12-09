#!/usr/bin/env python3
"""Versions are read as written, a terms change is not lost behind a later version, and
two active versions of one interface are named (1.36.3).

A bare `version: 0.10` is the YAML float 0.1: a contract at 0.10 read as older than
every pin, so each consumer behind it read aligned. The drift label read `repin:` from
the latest version only, so a terms change at 0.6 was lost once 0.7 was additive (both
agent-eco, 2026-11-12). Two documents of one interface, both `status: active`, drew no
warning (sync-compile, 2026-11-12)."""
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


def write(rel, text):
    p = v.ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def contract(iface, version, status="active", repin=None):
    extra = f"repin: {repin}\n" if repin else ""
    return f"---\ninterface: {iface}\nversion: {version}\nstatus: {status}\n{extra}---\nbody\n"


def label(graph, iface):
    rows = v.edge_rows(graph, v.latest_contract_versions())
    return next(f"{r['emoji']} {r['label']}" for r in rows if r["interface"] == iface)


with tempfile.TemporaryDirectory() as tmp:
    v.ROOT = Path(tmp)

    # read as written: block style, flow style, a comment after the value; other keys
    # and prose are left alone
    fm = v.parse_frontmatter_text("---\ninterface: plan\nversion: 0.10   # two digits\n"
                                  "maturity: 0.10\nabout: 'was pinned: 0.5, wrong'\n---\nbody\n")
    expect(fm.get("version") == "0.10", f"a bare version 0.10 is read as {fm.get('version')!r}")
    expect(fm.get("maturity") == 0.1, "another key is no longer read as a number")
    expect(fm.get("about") == "was pinned: 0.5, wrong", "prose was changed")
    expect(v.parse_frontmatter_text("---\nversion: '0.10'\n---\n").get("version") == "0.10",
           "a quoted version changed")
    expect(v.parse_frontmatter_text("---\nversion: 2\n---\n").get("version") == 2,
           "a whole-number version changed")

    plan = "components/rbac/docs/provides/"
    write(plan + "plan-v0_10.md", contract("plan", "0.10"))
    write(plan + "archive/plan-v0_9.md", contract("plan", "0.9", "active"))
    write(plan + "archive/plan-v0_8.md", contract("plan", "0.8", "active"))
    write(plan + "archive/plan-v0_7.md", contract("plan", "0.7", "superseded"))
    write(plan + "archive/2026-09/plan-v0_6.md", contract("plan", "0.6", "superseded", "terms-change"))
    write(plan + "archive/plan-v0_5.md", contract("plan", "0.5", "superseded"))
    write("registry/io-graph.yml",
          "edges:\n"
          "  - from: rbac\n    to: ingstr\n    interface: plan\n    pinned: 0.5\n"
          "  - {from: rbac, to: dprox, interface: plan, pinned: 0.10}\n"
          "  - {from: rbac, to: late, interface: plan, pinned: '0.7'}\n"
          "  - {from: rbac, to: at6, interface: plan, pinned: 0.6}\n")
    graph = v.load_graph()
    expect([e["pinned"] for e in graph["edges"]] == ["0.5", "0.10", "0.7", "0.6"],
           f"pins are not read as written: {[e['pinned'] for e in graph['edges']]}")
    rows = {r["to"]: f"{r['emoji']} {r['label']}"
            for r in v.edge_rows(graph, v.latest_contract_versions())}

    # the case of the need: pinned 0.5, 0.6 terms-change, 0.7 to 0.10 additive
    expect("TERMS CHANGED: read before re-pinning" in rows["ingstr"] and "0.6" in rows["ingstr"],
           f"a terms change behind a later version is lost: {rows['ingstr']}")
    expect(rows["ingstr"].startswith("🟠 latest 0.10"), f"0.10 is not read as the latest: {rows['ingstr']}")
    expect(rows["dprox"] == "🟢 aligned", f"a pin of 0.10 on a contract at 0.10: {rows['dprox']}")
    # a consumer already past the terms change is not told to read it again
    expect(rows["late"].endswith("re-pin when convenient"), f"pinned past the terms change: {rows['late']}")
    expect(rows["at6"].endswith("re-pin when convenient"), f"pinned at the terms change: {rows['at6']}")

    # restamp only when every version after the pin is a restamp
    stamp = "components/rbac/docs/provides/"
    write(stamp + "stamp-v0_3.md", contract("stamp", "0.3", repin="restamp"))
    write(stamp + "archive/stamp-v0_2.md", contract("stamp", "0.2", "superseded", "restamp"))
    write(stamp + "mixed-v0_3.md", contract("mixed", "0.3", repin="restamp"))
    write(stamp + "archive/mixed-v0_2.md", contract("mixed", "0.2", "superseded"))
    write(stamp + "newest-v0_3.md", contract("newest", "0.3", repin="terms-change"))
    g2 = {"edges": [{"from": "rbac", "to": "a", "interface": i, "pinned": "0.1"}
                    for i in ("stamp", "mixed", "newest")]}
    expect("re-stamp" in label(g2, "stamp"), f"all restamps: {label(g2, 'stamp')}")
    expect(label(g2, "mixed").endswith("re-pin when convenient"),
           f"a restamp after a version with something to read: {label(g2, 'mixed')}")
    expect(label(g2, "newest") == "🟠 latest 0.3 — TERMS CHANGED: read before re-pinning",
           f"the label for a terms change in the latest version changed: {label(g2, 'newest')}")

    # two active versions of one interface
    expect(v.two_active_warnings() == [], f"one active version each, yet: {v.two_active_warnings()}")
    write("components/sync/docs/provides/sync-plan-v0_5.md", contract("sync-plan", "0.5"))
    write("components/sync/docs/provides/sync-plan-v0_4.md", contract("sync-plan", "0.4"))
    write("components/sync/docs/provides/sync-plan-v0_6.md", contract("sync-plan", "0.6", "draft"))
    write("components/sync/docs/provides/archive/sync-plan-v0_3.md", contract("sync-plan", "0.3"))
    write("components/other/docs/provides/sync-plan-v0_1.md", contract("sync-plan", "0.1"))
    warns = v.two_active_warnings()
    expect(len(warns) == 1 and "`sync-plan` has 2 active versions" in warns[0]
           and "sync-plan-v0_4.md, sync-plan-v0_5.md" in warns[0] and "components/sync/" in warns[0],
           f"two active versions of one interface: {warns}")

if fails:
    print("FAIL")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("versions: read as written; a terms change holds until the consumer pins past it; "
      "two active versions of one interface are named")
