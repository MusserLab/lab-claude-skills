#!/usr/bin/env bash
# connect-compute-node.sh [JOBNAME]   (legacy default JOBNAME: positron)
#
# The runtime default stays `positron` for backward compatibility: an unknown number of
# already-copied ~/.ssh/config ProxyCommands call this with no argument, and changing the
# default would silently break them. It is a LEGACY default only — current supported
# configurations pass the allocation's job name explicitly.
#
# Resolves the compute node holding the RUNNING job named JOBNAME and pipes stdio to
# its sshd on port 22. Used by the ProxyCommand in ~/.ssh/config so Positron / VS Code
# Remote-SSH can tunnel into the node (see references/editor-ssh-setup.md, Tier 2).
#
# Filters to -t RUNNING and requires exactly one matching job. A failed lookup,
# missing allocation or duplicate job name refuses the connection. Multiple jobs
# remain ambiguous even if they happen to run on the same node.
#
# ProxyCommand usage in ~/.ssh/config:
#   ProxyCommand ssh <cluster>.ycrc.yale.edu "bash -lc '~/bin/connect-compute-node.sh bouchet-work'"
job="${1:-positron}"   # legacy default; supported configs pass JOBNAME explicitly

# Capture the complete lookup and its status before choosing a node. A pipeline
# into head would hide a queue failure and silently select the first of many jobs.
if ! nodes=$(squeue -u "$USER" -n "$job" -t RUNNING -h -o %N); then
  echo "squeue lookup failed for '$job'; allocation state is UNKNOWN; not connecting." >&2
  exit 1
fi

count=0
n=''
while read -r node; do
  [ -n "$node" ] || continue
  count=$((count + 1))
  n="$node"
done <<< "$nodes"

if [ "$count" -eq 0 ]; then
  echo "no RUNNING job named '$job'" >&2
  exit 1
fi
if [ "$count" -gt 1 ]; then
  echo "$count RUNNING jobs named '$job'; check the exact job IDs and resolve the ambiguity before connecting." >&2
  exit 1
fi
exec nc "$n" 22
