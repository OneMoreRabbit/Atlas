# Operational seat template

Installed by `python <method>/tools/atlas_init.py --operational --component <name> --repo <vault> --launch-dir <dir>`.
Manual: `operational-init.md` at the method root. The seat does work for a business
and has no code repository. It writes its own folder `components/<name>/` only; the
card shape is `operational-component.md`. Declare the seat in the vault first: an entry
with `role: operational` in `registry/io-graph.yml`. The installer refuses without it.
