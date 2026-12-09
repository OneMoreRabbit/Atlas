#!/bin/sh
# atlas-operational-guard — write guard for an OPERATIONAL seat (method 1.37.0, §10; the
# "write" moment in templates/seat-hooks.json).
# The seat writes its own folder in the project vault, components/<its name>/, and
# nothing else there. In the Nav vault, when configured, it writes _bridge/** only.
# Refusal is exit 2 with the reason on stderr. Fail-closed: an unparseable payload
# refuses. Writes outside the two vaults are not its business.
set -e
LD=$(cd "$(dirname -- "$0")" && pwd)
CONF="$LD/.atlas-operational.conf"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"
: "${ATLAS_VAULT:?atlas-operational-guard: ATLAS_VAULT unset}"
: "${ATLAS_COMPONENT:?atlas-operational-guard: ATLAS_COMPONENT unset}"
PY=$(command -v python3 || command -v python)

# Which files does this call write? One path per line (atlas-payload.py knows each
# runtime's payload: one path for a Write or Edit, several for a patch).
_PL=$("$PY" "$LD/atlas-payload.py" 2>/dev/null) || _PL=""
case "$_PL" in ""|*__ATLAS_PARSE_ERROR__*)
  echo "Atlas operational guard could not read the hook payload - failing closed. Retry the write." >&2
  exit 2 ;;
esac

V=$(printf '%s' "$ATLAS_VAULT" | tr '\\' '/')
N=$(printf '%s' "${ATLAS_NAV:-}" | tr '\\' '/')

# One written path (P): exit 0 allows it, exit 2 refuses it.
check_one() {
  if [ -n "$N" ]; then
    case "$P" in
      "$N"/*|*"/$N/"*)
        NREL=${P#*"$N"/}
        case "$NREL" in _bridge/*) exit 0 ;; esac
        echo "Atlas operational seat writes only _bridge/** in the Nav vault (method 1.37.0). Refused: $NREL" >&2
        exit 2 ;;
    esac
  fi
  case "$P" in
    "$V"/*|*"/$V/"*) REL=${P#*"$V"/} ;;
    *) exit 0 ;;                                   # not a vault write
  esac
  case "$REL" in "components/$ATLAS_COMPONENT/"*) exit 0 ;; esac
  echo "Atlas operational seat writes only its own folder, components/$ATLAS_COMPONENT/ (method 1.37.0). Refused: $REL. To ask for a change anywhere else, raise a need in components/$ATLAS_COMPONENT/docs/needs/ addressed to the seat that owns it." >&2
  exit 2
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
