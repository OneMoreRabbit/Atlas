#!/usr/bin/env python3
"""The operational seat and the project orchestrator (1.37.0).

An operational seat is a component with no code repository: `role: operational`, the
address `<project>.component.<name>`, its own folder and nothing else. The project
orchestrator is `role: orchestrator`, `<project>.orchestrator`, at most one per
project. This checks the validator's reading of both, the two briefings, the
installer's refusals, and the two write guards.
STAGED for CI: method-ci.yml runs tools/tests/test_retired_agreement.py by name; the
orchestrator owns the workflow edit that runs every tools/tests/test_*.py."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
VALIDATE = ROOT / "tools" / "atlas_validate.py"
INIT = ROOT / "tools" / "atlas_init.py"
sys.path.insert(0, str(ROOT / "tools"))
import atlas_init  # noqa: E402

fails = []


def expect(good, what):
    if not good:
        fails.append(what)


def run(*args, cwd=None):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True,
                          text=True, cwd=cwd)


def graph(*entries):
    lines = ["project: demo", "method:", "  repo: https://example.invalid/Atlas.git",
             "  pinned: '1.37.0'", "branching:", "  work: dev", "  release: main",
             "components:"]
    for name, role in entries:
        lines += [f"  - component: {name}", f"    role: {role}", f"    name: {name}",
                  "    description: test entry", "    maturity: 0.1"]
    return "\n".join(lines) + "\nedges: []\n"


def vault(tmp, name, *entries):
    v = Path(tmp) / name
    (v / "registry").mkdir(parents=True)
    (v / "architecture").mkdir()
    (v / "registry" / "io-graph.yml").write_text(graph(*entries), encoding="utf-8")
    (v / "architecture" / "constitution.md").write_text("# Constitution\n\nBe plain.\n")
    for comp, role in entries:
        d = v / "components" / comp
        d.mkdir(parents=True)
        (d / "component.md").write_text(
            f"---\nname: {comp}\ncomponent: {comp}\ntype: {role}\nupdated: 2026-12-09\n---\n"
            f"# {comp}\n\n<!-- atlas:edges:begin -->\n<!-- atlas:edges:end -->\n")
    return v


def fire(ld, script, path):
    rt = atlas_init.seat_hooks()["runtimes"]["claude"]
    return atlas_init.fire_write(f'sh "{ld}/{script}"', rt["sample_write"], str(path), ld)


with tempfile.TemporaryDirectory() as tmp:
    v = vault(tmp, "one", ("ledger", "operational"), ("desk", "orchestrator"))
    need = v / "components" / "ledger" / "docs" / "needs" / "demo-orchestrator-second-seat-need-v0_1.md"
    need.parent.mkdir(parents=True)
    need.write_text("---\ntitle: A second seat\ntype: need\nfrom: demo.component.ledger\n"
                    "to: demo.orchestrator\nstatus: open\nversion: 0.1\n---\n# A second seat\n")

    # ---- the validator reads both roles ------------------------------------------------
    r = run(VALIDATE, v)
    expect(r.returncode == 0, f"a vault with both roles fails the validator: {r.stdout[-400:]}{r.stderr[-400:]}")
    expect("demo.component.ledger" not in r.stdout + r.stderr or "unknown" not in (r.stdout + r.stderr).lower(),
           "the operational seat's own address is reported unknown")

    two = vault(tmp, "two", ("desk", "orchestrator"), ("desk2", "orchestrator"))
    r = run(VALIDATE, two)
    expect(r.returncode != 0 and "orchestrator" in r.stdout + r.stderr,
           "two project orchestrators in one vault pass the validator")

    # ---- the two briefings -------------------------------------------------------------
    r = run(VALIDATE, v, "--emit-context", "ledger")
    expect(r.returncode == 0 and "You are an operational seat." in r.stdout,
           f"the operational briefing does not say what the seat is (exit {r.returncode})")
    expect("components/ledger/" in r.stdout, "the operational briefing does not name its folder")

    r = run(VALIDATE, v, "--emit-orchestrator-context")
    expect(r.returncode == 0 and "project orchestrator (demo.orchestrator)" in r.stdout,
           f"the project orchestrator's briefing has no head (exit {r.returncode})")
    for text, what in (("`demo.component.ledger`", "the operational seat's address"),
                       ("demo-orchestrator-second-seat-need-v0_1.md", "the need addressed to it"),
                       ("You never remove a seat.", "its limits"),
                       ("You hold no keys.", "its limits")):
        expect(text in r.stdout, f"the project orchestrator's briefing lacks {what}")
    r = run(VALIDATE, v, "--emit-orchestrator-context", "--orchestrator-half")
    expect(r.returncode == 0 and r.stdout.startswith("# Project orchestrator: your second role"),
           "the part added to an arch briefing has the wrong title")

    none = vault(tmp, "none", ("ledger", "operational"))
    r = run(VALIDATE, none, "--emit-orchestrator-context")
    expect(r.returncode == 2 and len(r.stderr.strip().splitlines()) == 1 and not r.stdout,
           f"no project orchestrator entry: exit {r.returncode}, not one line and exit 2")

    # ---- the installer refuses a seat that is not declared -----------------------------
    ld = Path(tmp) / "ld-refused"
    ld.mkdir()
    for args, why in ((["--operational", "--repo", v], "no --component"),
                      (["--operational", "--component", "nope", "--repo", v], "no such entry"),
                      (["--operational", "--component", "desk", "--repo", v], "entry of another role"),
                      (["--orchestrator", "--repo", none], "no orchestrator entry"),
                      (["--orchestrator", "--repo", two], "two orchestrator entries"),
                      (["--arch", "--orchestrator", "--repo", none], "both roles, no entry")):
        r = run(INIT, *args, "--launch-dir", ld)
        expect(r.returncode == 2 and "REFUSED:" in r.stderr, f"installer, {why}: exit {r.returncode}")
        expect(not any(ld.iterdir()), f"installer, {why}: wrote into the launch dir")
        for f in list(ld.iterdir()):
            f.unlink() if f.is_file() else None

    # ---- installed, each guard allows and refuses --------------------------------------
    nav = Path(tmp) / "ld-op" / "Nav-Demo"
    (nav / "_bridge").mkdir(parents=True)
    ld = Path(tmp) / "ld-op"
    r = run(INIT, "--operational", "--component", "ledger", "--repo", v, "--launch-dir", ld,
            "--nav", nav)
    expect(r.returncode == 0 and "all checks passed" in r.stdout,
           f"operational install: exit {r.returncode}: {r.stdout[-300:]}{r.stderr[-300:]}")
    for want, path in ((0, v / "components/ledger/docs/manual/weekly.md"),
                       (0, v / "components/ledger/component.md"),
                       (2, v / "components/desk/component.md"),
                       (2, v / "registry/io-graph.yml"),
                       (2, v / "architecture/constitution.md"),
                       (0, nav / "_bridge/tasks.md"),
                       (2, nav / "notes.md"),
                       (0, Path(tmp) / "elsewhere/x.md")):
        rc = fire(ld, "atlas-operational-guard.sh", path)
        expect(rc == want, f"operational guard, {path.relative_to(tmp)}: exit {rc}")

    ld = Path(tmp) / "ld-orch"
    nav = ld / "Nav-Demo"
    (nav / "_bridge").mkdir(parents=True)
    r = run(INIT, "--orchestrator", "--repo", v, "--launch-dir", ld)
    expect(r.returncode == 0 and "all checks passed" in r.stdout,
           f"project orchestrator install: exit {r.returncode}: {r.stdout[-300:]}{r.stderr[-300:]}")
    for want, path in ((0, v / "components/desk/component.md"),
                       (0, v / "registry/io-graph.yml"),
                       (0, v / "components/new-seat/component.md"),
                       (2, v / "components/ledger/component.md"),
                       (2, v / "components/new-seat/docs/needs/x.md"),
                       (2, v / "architecture/constitution.md"),
                       (0, nav / "_bridge/tasks.md"),
                       (0, nav / "notes.md"),
                       (2, nav / "_gps/draft.md"),
                       (2, nav / "_inbox/item.md")):
        rc = fire(ld, "atlas-orchestrator-guard.sh", path)
        expect(rc == want, f"project orchestrator guard, {path.relative_to(tmp)}: exit {rc}")
    block = (ld / "AGENTS.md").read_text(encoding="utf-8")
    expect("## Atlas project orchestrator seat" in block,
           "the seat instructions do not name the project orchestrator")

    # ---- one seat, both roles ----------------------------------------------------------
    ld = Path(tmp) / "ld-both"
    ld.mkdir()
    r = run(INIT, "--arch", "--orchestrator", "--repo", v, "--launch-dir", ld)
    expect(r.returncode == 0 and "all checks passed" in r.stdout,
           f"both-roles install: exit {r.returncode}: {r.stdout[-300:]}{r.stderr[-300:]}")
    conf = ld / ".atlas-arch.conf"
    expect(conf.exists() and 'ATLAS_ORCHESTRATOR="1"' in conf.read_text(),
           "the both-roles install does not record the second role")
    r = subprocess.run(["sh", str(ld / "atlas-arch-context.sh")], capture_output=True,
                       text=True, input="", cwd=ld)
    part = ld / "ATLAS-CONTEXT.d" / "9-project-orchestrator.md"
    expect(part.exists(), "the arch briefing of a both-roles seat has no project orchestrator part")
    expect("9-project-orchestrator.md" in r.stdout,
           "the head of a both-roles briefing does not list the project orchestrator part")

    # ---- the component write guard knows the two role words ----------------------------
    guard = (ROOT / "templates/component-repo/scripts/atlas-guard-write.sh").read_text()
    expect('"operational", "orchestrator"' in guard and '_named = ("component", "operational")' in guard,
           "the component write guard does not list the two roles")

if fails:
    sys.exit("named roles: " + "; ".join(fails))
print("named roles: validator, briefings, installer refusals and guards hold for the "
      "operational seat and the project orchestrator")
