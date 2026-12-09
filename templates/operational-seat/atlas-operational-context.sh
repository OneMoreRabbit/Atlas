#!/bin/sh
# atlas-operational-context — session-start hook for an OPERATIONAL seat (method 1.37.0,
# §10): a seat that does work for a business and has no code repository.
# It prints the head of the briefing and writes the rest to files in ATLAS-CONTEXT.d/
# beside this script, rewritten at every start. The briefing is the component briefing
# for the seat's own entry in registry/io-graph.yml; the validator replaces the lines
# about code with the operational seat's rules.
set -e
LD=$(cd "$(dirname -- "$0")" && pwd)
CONF="$LD/.atlas-operational.conf"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"
: "${ATLAS_VAULT:?atlas-operational-context: ATLAS_VAULT unset (set in .atlas-operational.conf)}"
: "${ATLAS_COMPONENT:?atlas-operational-context: ATLAS_COMPONENT unset (set in .atlas-operational.conf)}"
: "${ATLAS_METHOD:?atlas-operational-context: ATLAS_METHOD unset (set in .atlas-operational.conf)}"
if [ ! -f "$ATLAS_METHOD/tools/atlas_validate.py" ]; then
  echo "atlas-operational-context: ERROR — no method checkout at $ATLAS_METHOD. Set ATLAS_METHOD in $CONF" >&2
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
  echo "atlas-operational-context: WARN vault pull failed — briefing may be stale" >&2

PY=$(command -v python3 || command -v python)
"$PY" -c "import yaml" 2>/dev/null || "$PY" -m pip install -q -r "$ATLAS_METHOD/tools/requirements.txt" 2>/dev/null || true

# The briefing files. Local-only: excluded if the launch dir is itself a git repo.
ART="$LD/ATLAS-CONTEXT.d"
rm -rf "$ART"
if [ -d "$LD/.git" ] && ! grep -qs '^ATLAS-CONTEXT.d/$' "$LD/.git/info/exclude" 2>/dev/null; then
  mkdir -p "$LD/.git/info" && echo 'ATLAS-CONTEXT.d/' >> "$LD/.git/info/exclude"
fi
OUT=$("$PY" "$ATLAS_METHOD/tools/atlas_validate.py" "$ATLAS_VAULT" \
  --emit-context "$ATLAS_COMPONENT" --parts-dir "$ART")
case "$OUT" in
  "# ATLAS-CONTEXT"*) ;;
  *) echo "atlas-operational-context: ERROR — no briefing produced for $ATLAS_COMPONENT" >&2; exit 2 ;;
esac

case "$SRC" in compact|resume|clear)
  if [ -f "$ATLAS_METHOD/templates/reorient.md" ]; then
    OUT=$(printf '%s\n\n%s' "$(cat "$ATLAS_METHOD/templates/reorient.md")" "$OUT")
  else
    OUT=$(printf '%s\n\n%s' "> REORIENT — session was $SRC. Re-orient from durable state before your next action: your briefing, your card, the bridge, needs. Read, don't recall." "$OUT")
  fi ;;
esac

# The card says what the seat is for, so it is read with the briefing files. The manual
# pages are linked from the card and read when a job calls for them.
printf '%s\n' "$OUT" | "$PY" "$ATLAS_METHOD/tools/atlas_validate.py" --compose-head \
  --parts-dir "$ART" \
  --also-read "$ATLAS_VAULT/components/$ATLAS_COMPONENT/component.md=Your card: what this seat is for" \
  --also-read "${HOME:-~}/.atlas/needs-open.md=Needs addressed to you, filed in other vaults"
