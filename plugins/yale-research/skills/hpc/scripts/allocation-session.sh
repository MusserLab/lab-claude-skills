#!/usr/bin/env bash
# allocation-session.sh JOBNAME [salloc options...]
#
# Run OUTSIDE tmux on a YCRC login node. Reattach the named allocation holder on
# this login node or its peer before asking hold-allocation.sh to start a new one.
# The holder stays on its original host. This script never cancels a job, moves
# a session, or changes the compute-node SSH route.
#
# Install beside hold-allocation.sh in ~/bin, then call through an SSH alias, e.g.:
# ssh -t bouchet.ycrc.yale.edu '~/bin/allocation-session.sh bouchet-work --partition=devel ...'
set -u
job="${1:?usage: allocation-session.sh JOBNAME [salloc options...]}"; shift

# SSH joins its remote command into shell text. Keep the interpolated session
# name to the characters used by our allocation aliases, rather than eval/escape it.
case "$job" in
  *[!a-zA-Z0-9_-]*)
    echo "Session names must contain only letters, digits, underscores and hyphens." >&2
    exit 2 ;;
esac

# '=' requires an exact tmux session name, avoiding prefix matches such as day/day2.
if tmux has-session -t "=$job" 2>/dev/null; then
  exec tmux attach-session -t "=$job"
else
  local_status=$?
  if [ "$local_status" -ne 1 ]; then
    echo "[$job] local tmux check failed (status $local_status); no session started." >&2
    exit 1
  fi
fi

# Only these two login-node names are supported. The internal hop avoids trying
# to reach a per-node address directly from the laptop.
case "$(hostname -s)" in
  login1|login1.*) other=login2 ;;
  login2|login2.*) other=login1 ;;
  *) echo "[$job] run this on login1 or login2; no session started." >&2; exit 1 ;;
esac

# Probe without consuming terminal input. A normal 'no session' is status 1;
# authentication/transport/command errors are unknown state, so refuse to start.
if ssh -n -o BatchMode=yes -o ConnectTimeout=10 "$other" \
    "tmux has-session -t =$job 2>/dev/null"; then
  echo "[$job] reconnecting to the existing tmux session on $other..."
  exec ssh -t -o BatchMode=yes -o ConnectTimeout=10 "$other" \
    "tmux attach-session -t =$job"
else
  remote_status=$?
  if [ "$remote_status" -ne 1 ]; then
    echo "[$job] could not check $other (status $remote_status); no session started." >&2
    exit 1
  fi
fi

# Neither login node has this session. Keep the existing scheduler lookup,
# duplicate-job refusal, resources and allocation-expiry behavior.
# Multiple command arguments let tmux execute the launcher without another shell.
helper_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || exit 1
exec tmux new-session -A -s "$job" "$helper_dir/hold-allocation.sh" "$job" "$@"
