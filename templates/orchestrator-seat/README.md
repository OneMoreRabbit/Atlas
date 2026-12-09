# Project orchestrator template

Installed by `python <method>/tools/atlas_init.py --orchestrator --repo <vault> --launch-dir <dir>`;
add `--arch` for a seat that is also the arch seat. Manual: `project-orchestrator-init.md`
at the method root. The seat creates and looks after the seats of one project. It
writes its own folder, `registry/io-graph.yml` and the first card of a seat it creates;
the card shape is `orchestrator-component.md`. Declare the seat in the vault first: one
entry with `role: orchestrator` in `registry/io-graph.yml`. The installer refuses
without it.
