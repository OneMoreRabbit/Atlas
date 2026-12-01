#!/usr/bin/env python3
"""Archive folders are read at every depth, and an archived answer never hides a live
one (1.36.3). The archived link check used to see only documents directly inside an
`archive/` folder, so a link to a document in `archive/triage-2026-07/` read as clean
(agent-eco, hub #17547). The needs view named an archived response while a newer live
one answered the same need (dprox, hub #17596)."""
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


def response(version, need="needs/app-needs-search-v0_1.md"):
    return f"---\nversion: {version}\nresponds_to: {need}\n---\nbody\n"


with tempfile.TemporaryDirectory() as tmp:
    v.ROOT = Path(tmp)

    # the archived link check
    write("architecture/archive/flat-note.md", "old\n")
    write("architecture/archive/triage-2026-07/dated-note.md", "old\n")
    write("components/app/docs/archive/closed-2026-11-27/deep/deep-note.md", "old\n")
    write("archive/top-note.md", "old, links [[flat-note]]\n")
    write("architecture/live.md", "see [[flat-note]], [[dated-note]], [[deep-note|the deep one]],\n"
                                  "[[top-note]] and [[other]].\n")
    write("architecture/marked.md", "was [[dated-note]] **(archived)** and [[deep-note]] **(archived)**\n")
    warns = v.archived_link_warnings()
    for name in ("flat-note", "dated-note", "deep-note", "top-note"):
        expect(any(w.startswith("architecture/live.md") and f"[[{name}]]" in w for w in warns),
               f"live link to archived {name} not reported: {warns}")
    expect(len(warns) == 4, f"expected four warnings, got {len(warns)}: {warns}")
    expect(not [w for w in warns if "marked.md" in w], f"a marked link was reported: {warns}")
    expect(not [w for w in warns if w.startswith("archive/")], f"an archived document was read as live: {warns}")

    # the needs view: which document is named as the answer
    prov = "components/dprox/docs/provides"
    write(f"{prov}/archive/dprox-search-response-v0_1.md", response("0.1"))
    write(f"{prov}/dprox-search-response-v0_2.md", response("0.2"))
    write(f"{prov}/dprox-search-response-v0_3.md", response("0.3"))
    write(f"{prov}/archive/2026-11/dprox-old-response-v0_9.md", response("0.9", "needs/app-needs-old-v0_1.md"))
    write(f"{prov}/archive/dprox-both-response-v0_2.md", response("0.2", "needs/app-needs-both-v0_1.md"))
    write(f"{prov}/archive/dprox-both-response-v0_1.md", response("0.1", "needs/app-needs-both-v0_1.md"))
    index = v.responds_to_index("dprox")
    expect(index["app-needs-search-v0_1"].name == "dprox-search-response-v0_3.md",
           f"live and newest should answer: {index['app-needs-search-v0_1']}")
    expect(index.get("app-needs-old-v0_1") is not None
           and index["app-needs-old-v0_1"].name == "dprox-old-response-v0_9.md",
           f"an answer given and later archived still counts: {index.get('app-needs-old-v0_1')}")
    expect(index["app-needs-both-v0_1"].name == "dprox-both-response-v0_2.md",
           f"newest of two archived answers: {index['app-needs-both-v0_1']}")

if fails:
    sys.exit("archive depth: " + "; ".join(fails))
print("archive depth: links into any depth of archive/ are reported; a live answer is named before an archived one")
