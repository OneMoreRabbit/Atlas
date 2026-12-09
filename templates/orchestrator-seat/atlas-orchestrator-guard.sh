#!/bin/sh
# atlas-orchestrator-guard — write guard for a PROJECT ORCHESTRATOR (method 1.37.0, §10;
# the "write" moment in templates/seat-hooks.json).
# In the project vault it writes three things: its own folder, components/<its name>/;
# registry/io-graph.yml; and the first card of a seat it creates,
# components/<new seat>/component.md, only while that file does not exist. The rest of
# the vault is the arch seat's and each seat's own.
# In the Nav vault (a launch-dir sibling with _bridge/ or _inbox/ and no io-graph) it
# writes as an arch seat does: any file, except _gps/** and an item in _inbox/.
# Refusal is exit 2 with the reason on stderr. Fail-closed: an unparseable payload
# refuses. Writes outside the two vaults are not its business.
set -e
LD=$(cd "$(dirname -- "$0")" && pwd)
CONF="$LD/.atlas-orchestrator.conf"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"
: "${ATLAS_VAULT:?atlas-orchestrator-guard: ATLAS_VAULT unset}"
: "${ATLAS_COMPONENT:?atlas-orchestrator-guard: ATLAS_COMPONENT unset}"
PY=$(command -v python3 || command -v python)

# Which files does this call write? One path per line (atlas-payload.py knows each
# runtime's payload: one path for a Write or Edit, several for a patch).
_PL=$("$PY" "$LD/atlas-payload.py" 2>/dev/null) || _PL=""
case "$_PL" in ""|*__ATLAS_PARSE_ERROR__*)
  echo "Atlas project orchestrator guard could not read the hook payload - failing closed. Retry the write." >&2
  exit 2 ;;
esac

deny() { echo "$1" >&2; exit 2; }

V=$(printf '%s' "$ATLAS_VAULT" | tr '\\' '/')

# One written path (P): exit 0 allows it, exit 2 refuses it.
check_one() {
  case "$P" in
    "$V"/*|*"/$V/"*)
      REL=${P#*"$V"/}
      case "$REL" in
        "components/$ATLAS_COMPONENT/"*) exit 0 ;;
        registry/io-graph.yml) exit 0 ;;
        components/*/component.md)
          # the first card of a new seat: allowed once, while the file does not exist
          _rest=${REL#components/}
          case "${_rest%/component.md}" in */*) ;; *)
            [ -e "$V/$REL" ] || exit 0
            deny "Atlas project orchestrator writes a seat's card only once, when it creates the seat (method 1.37.0). $REL exists: it is that seat's now. Raise a need addressed to it." ;;
          esac ;;
      esac
      deny "Atlas project orchestrator writes only components/$ATLAS_COMPONENT/, registry/io-graph.yml and the first card of a seat it creates (method 1.37.0). Refused: $REL. To ask for a change there, raise a need in components/$ATLAS_COMPONENT/docs/needs/ addressed to the seat that owns it." ;;
  esac

  for _d in "$LD"/*/; do
    [ -d "${_d}_bridge" ] || [ -d "${_d}_inbox" ] || continue
    [ -f "${_d}registry/io-graph.yml" ] && continue
    N=${_d%/}
    case "$P" in
      "$N"/_gps/*|*"/$N/_gps/"*)
        deny "Atlas: _gps/** in the Nav vault belongs to the product seat (method 1.28.10). Refused: ${P#*"$N"/}." ;;
      "$N"/_inbox/archive/*|*"/$N/_inbox/archive/"*) exit 0 ;;
      "$N"/_inbox/*|*"/$N/_inbox/"*)
        deny "Atlas: _inbox/ items are delivered, never edited in place (method 1.34.15) - turn it into a task or thread in _bridge/, or move it to _inbox/archive/. Refused: ${P#*"$N"/}." ;;
      "$N"/*|*"/$N/"*) exit 0 ;;
    esac
  done
  exit 0
}

# Every written path must pass: one refused file refuses the whole call.
_TAB=$(printf '\t')
while IFS="$_TAB" read -r P _TO; do
  [ -n "$P" ] || continue
  set +e
  ( set -e; check_one ) </dev/null
  _rc=$?
  set -e
  [ "$_rc" = 0 ] || exit "$_rc"
done <<ATLAS_PATHS
$_PL
ATLAS_PATHS
exit 0
