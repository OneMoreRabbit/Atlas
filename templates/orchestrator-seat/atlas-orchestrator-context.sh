#!/bin/sh
# atlas-orchestrator-context — session-start hook for a PROJECT ORCHESTRATOR (method
# 1.37.0, §10): the seat that creates and looks after the seats of one project.
# It prints the head of the briefing and writes the rest to files in ATLAS-CONTEXT.d/
# beside this script, rewritten at every start.
# A seat that is also the arch seat does not run this script: it is installed with
# --arch --orchestrator, and atlas-arch-context.sh adds the project orchestrator's part.
set -e
LD=$(cd "$(dirname -- "$0")" && pwd)
CONF="$LD/.atlas-orchestrator.conf"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"
: "${ATLAS_VAULT:?atlas-orchestrator-context: ATLAS_VAULT unset (set in .atlas-orchestrator.conf)}"
: "${ATLAS_COMPONENT:?atlas-orchestrator-context: ATLAS_COMPONENT unset (set in .atlas-orchestrator.conf)}"
: "${ATLAS_METHOD:?atlas-orchestrator-context: ATLAS_METHOD unset (set in .atlas-orchestrator.conf)}"
if [ ! -f "$ATLAS_METHOD/tools/atlas_validate.py" ]; then
  echo "atlas-orchestrator-context: ERROR — no method checkout at $ATLAS_METHOD. Set ATLAS_METHOD in $CONF" >&2
  exit 2
fi

# bounded stdin (never block on a held-open pipe — 1.28.6 rule)
SRC=""
if [ ! -t 0 ]; then
  if command -v timeout >/dev/null 2>&1; then P=$(timeout 2 cat 2>/dev/null || true)
  else P=""; read -t 2 -r P 2>/dev/null || true; fi
  SRC=$(printf '%s' "$P" | sed -n 's/.*"source"[[:space:]]*:[[:space:]]*"\([a-z]*\)".*/\1/p' | head -1)
fi

git -C "$ATLAS_VAULT" pull -q --ff-only 2>/dev/null || \
  echo "atlas-orchestrator-context: WARN vault pull failed — briefing may be stale" >&2

PY=$(command -v python3 || command -v python)
"$PY" -c "import yaml" 2>/dev/null || "$PY" -m pip install -q -r "$ATLAS_METHOD/tools/requirements.txt" 2>/dev/null || true

# The briefing files. Local-only: excluded if the launch dir is itself a git repo.
ART="$LD/ATLAS-CONTEXT.d"
rm -rf "$ART"
if [ -d "$LD/.git" ] && ! grep -qs '^ATLAS-CONTEXT.d/$' "$LD/.git/info/exclude" 2>/dev/null; then
  mkdir -p "$LD/.git/info" && echo 'ATLAS-CONTEXT.d/' >> "$LD/.git/info/exclude"
fi
OUT=$("$PY" "$ATLAS_METHOD/tools/atlas_validate.py" "$ATLAS_VAULT" \
  --emit-orchestrator-context --parts-dir "$ART")
case "$OUT" in
  "# ATLAS-CONTEXT"*) ;;
  *) echo "atlas-orchestrator-context: ERROR — no briefing produced. registry/io-graph.yml needs one entry with role: orchestrator." >&2; exit 2 ;;
esac

case "$SRC" in compact|resume|clear)
  if [ -f "$ATLAS_METHOD/templates/reorient.md" ]; then
    OUT=$(printf '%s\n\n%s' "$(cat "$ATLAS_METHOD/templates/reorient.md")" "$OUT")
  else
    OUT=$(printf '%s\n\n%s' "> REORIENT — session was $SRC. Re-orient from durable state before your next action: your briefing, your card, the bridge, needs. Read, don't recall." "$OUT")
  fi ;;
esac

# The card and the seat's own manual pages are read in full, with the briefing files.
set -- --compose-head --parts-dir "$ART" \
  --also-read "$ATLAS_VAULT/components/$ATLAS_COMPONENT/component.md=Your card"
for _m in "$ATLAS_VAULT/components/$ATLAS_COMPONENT/docs/manual"/*.md; do
  [ -f "$_m" ] || continue
  set -- "$@" --also-read "$_m=Your manual: $(basename "$_m" .md)"
done
set -- "$@" --also-read "${HOME:-~}/.atlas/needs-open.md=Needs addressed to you, filed in other vaults"
printf '%s\n' "$OUT" | "$PY" "$ATLAS_METHOD/tools/atlas_validate.py" "$@"
