# Set up or update a persistent SSH connection

For regular editor or Desktop SSH use, pair a retained allocation, usually held in tmux
on a login host, with automatic lookup of its compute node where the selected client
supports it. Keep one friendly SSH alias for that connection and the same persistent
project path. Preserve a working setup. A first trial or occasional user can use the
[manual tunnel](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel) instead.
Browser access and a direct terminal do not require these helpers.

The holder reserves compute. The connector finds it. The app starts its own remote
runtime on that verified compute node. See [access and persistence](agent-workflows.md#establish-access-and-the-actual-execution-host)
for authentication, Duo and what survives a disconnect. A plugin update changes bundled
examples. Separately copied scripts and aliases stay as they were.

## Check what the project uses

Ask which existing connection to preserve. Identify the login host, local connection name,
cluster-side helper paths, Slurm job name, compute alias, project path and any optional
reconnect wrapper. Use only the selected settings with permission. Keep keys, agent
forwarding choices, project history and other projects' connections intact. Stop if a
shared or customized dependency cannot be identified. Never inspect private keys.

| Previous name | Current file | Purpose |
|---|---|---|
| `hold-node.sh` | [hold-allocation.sh](../scripts/hold-allocation.sh) | Checks for active jobs before requesting an allocation. |
| `positron-node.sh` | [connect-compute-node.sh](../scripts/connect-compute-node.sh) | Looks for one running job and connects SSH to its compute node. |
| `positron-ssh-setup.md` | [editor-ssh-setup.md](editor-ssh-setup.md) | Connects VS Code or Positron. |

The alias is a nickname on the user's computer. The scheduler job name must match in
the holder and connector, even when the alias differs. Preserve that name. An old
connector without an argument looked for `positron`. Confirm it before making it explicit.

For a new regular connection, offer all three together:
[allocation-session.sh](../scripts/allocation-session.sh) reattaches the holder across the
two supported login hosts, [hold-allocation.sh](../scripts/hold-allocation.sh) requests
compute when none is active, and [connect-compute-node.sh](../scripts/connect-compute-node.sh)
connects the app to that compute node. First confirm that the cluster topology and chosen
client support the route. Keep direct tmux/holder recipes when they already work.

**Preserve compatible copies.** An older wrapper may call `hold-node.sh`.
The current bundled wrapper calls its sibling `hold-allocation.sh`. Reattach can succeed
without ever reaching that call. A wrapper-only replacement can therefore look healthy
until the old reservation expires, then fail to start a new one. Inspect the actual
wrapper, holder, connector and every caller before migration. Keep the old holder while
any shortcut or session still depends on it. Do not replace working names to clear an error.

## Help the user make an approved change

1. Show the exact resolved source files, destination cluster/account and paths, caller
   changes, expected hashes and rollback. Obtain approval for those writes and their
   **no-overwrite** behavior. Keep an existing setup unless a change is needed. If a
   protected-config guard prevents an SSH or shell-startup edit, the user applies the
   reviewed change. Do not bypass the guard.
2. Resolve the actual HPC skill directory on the laptop or cluster. A laptop plugin
   installation does not install it remotely. The three scripts are self-contained:
   copy only the reviewed files into a stable cluster user directory. A remote plugin
   installation is unnecessary. Never point a lasting alias into a replaceable cache.
   Do not copy the whole scripts directory. That can bring optional updater/startup
   companions into scope. Inspect existing siblings and preserve separately approved
   maintenance behavior before changing an existing holder. Installing a new holder
   beside an existing optional companion can also activate that path. Include any such
   startup behavior in the reviewed setup rather than silently opting in.
3. For a new regular connection, install the three compatible files together using the
   path below. If the approved skill is already on the cluster, skip the transfer and
   use its verified `scripts` directory as the source for the final install block.
   Existing destination files or symlinks stop this recipe. Compare and reuse identical
   copies, or review a replacement with backup and rollback separately.
4. Test the chosen connector and actual app against a verified allocation. Compare the
   exact job ID, owner, RUNNING state, single node, expected host key, raw hostname and
   project path. Stop on a failed queue query, missing node or duplicate match. Keep
   host verification enabled. For a changed wrapper/holder pair, check both **reattach**
   to the same existing job and **cold start** when a new reservation is actually needed.
   Reattach alone does not test the holder path. Do not release working compute merely
   to create a test. The small Slurm trial job is optional.
5. Switch only the reviewed callers after the applicable checks. Open the saved app
   connection and original conversation. On failure, restore the changed caller lines
   and any replaced files from their backups. Keep old files until their callers and
   running sessions no longer need them. Removal needs its own reviewed scope.

### Copy from a laptop-only installation

Use the [shared access steps](agent-workflows.md#establish-access-and-the-actual-execution-host)
first. The user completes VPN, Duo and key-passphrase prompts in their own terminal.
The transfer host may need its own sign-in even when login SSH is open.
If the helper route is unsuitable, keep a working
connection or use the [manual tunnel](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel).
Native Windows remains provisional. Do not weaken authentication or require a remote plugin.

Use the login shell to prepare and verify the files. Copy from the laptop to the
[transfer host for that same cluster](../SKILL.md#transfer-nodes). Replace
`NETID@TRANSFER_HOST` with the verified account and destination, for example
`yournetid@transfer-bouchet.ycrc.yale.edu`. Confirm the same home directory is available
there. Stop if the host identity or staging path is uncertain. Replace the date/name
and source placeholders consistently below.

First list and hash the three laptop source files. On the **Mac**, use the checked absolute
skill directory, including spaces if present:

```bash
hpc_source='/absolute/path/to/hpc/scripts'
(
  set -e
  for name in allocation-session.sh hold-allocation.sh connect-compute-node.sh; do
    test -f "$hpc_source/$name"
    shasum -a 256 "$hpc_source/$name"
  done
)
```

On **Windows PowerShell**, use the actual laptop directory:

```powershell
$helperSource = 'C:\absolute\path\to\hpc\scripts'
$helperPaths = foreach ($name in @('allocation-session.sh', 'hold-allocation.sh', 'connect-compute-node.sh')) {
    $path = Join-Path $helperSource $name
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { throw "Missing file: $path" }
    $path
}
Get-FileHash -LiteralPath $helperPaths -Algorithm SHA256 -ErrorAction Stop | Format-List Path, Hash
```

Stop on a missing file or failed hash. Review these sources, the exact remote home,
staging directory and final `bin` paths, then obtain approval for creating and copying
without overwrite. In an **interactive cluster login shell**, create the approved fresh
staging directory. `mkdir` without `-p` refuses an existing directory or symlink:

```bash
(umask 077; mkdir "$HOME/hpc-helper-stage-YYYYMMDD")
```

Stop if creation fails. Do not reuse a partial staging directory or overwrite its files.
In the **same local Mac terminal** used above, copy just the three files:

```bash
scp "$hpc_source/allocation-session.sh" "$hpc_source/hold-allocation.sh" \
    "$hpc_source/connect-compute-node.sh" NETID@TRANSFER_HOST:hpc-helper-stage-YYYYMMDD/
```

Or in the **same local PowerShell window**, with its checked OpenSSH client:

```powershell
scp @helperPaths 'NETID@TRANSFER_HOST:hpc-helper-stage-YYYYMMDD/'
if ($LASTEXITCODE -ne 0) { throw 'Copy failed; inspect the staging directory before retrying.' }
```

Stop on any local hash/copy failure. In the **cluster login shell**, print the staged hashes
and check shell syntax. Match each SHA256 to its laptop source before the next block:

```bash
(
  set -e
  hpc_source="$HOME/hpc-helper-stage-YYYYMMDD"
  for name in allocation-session.sh hold-allocation.sh connect-compute-node.sh; do
    test -f "$hpc_source/$name"
    sha256sum "$hpc_source/$name"
    bash -n "$hpc_source/$name"
  done
)
```

For the approved installation, set `hpc_source` below to that staging directory, or to
the verified skill's `scripts` directory if it already exists on the cluster. Resolve
and review any existing `~/bin` target first. All three destinations must be absent.
The shell's no-clobber setting also refuses replacement during creation:

```bash
(
  set -eC
  umask 077
  hpc_source="$HOME/hpc-helper-stage-YYYYMMDD"
  mkdir -p "$HOME/bin"
  for name in allocation-session.sh hold-allocation.sh connect-compute-node.sh; do
    test -f "$hpc_source/$name"
    test ! -e "$HOME/bin/$name" && test ! -L "$HOME/bin/$name" || exit 1
  done
  for name in allocation-session.sh hold-allocation.sh connect-compute-node.sh; do
    cat "$hpc_source/$name" > "$HOME/bin/$name"
    chmod 700 "$HOME/bin/$name"
    cmp "$hpc_source/$name" "$HOME/bin/$name"
    ls -l "$HOME/bin/$name"
  done
)
```

Stop on failure and inspect partial files. Do not retry over them. Successful comparison
establishes file identity, not a working reconnect. Keep the staging copies until readback
and the agreed app/holder checks are complete. Any later cleanup is separate.
[OpenSSH documents SCP](https://man.openbsd.org/scp), and
[PowerShell documents SHA256 hashing](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash).

A copied helper stays independent of future plugin updates. The [editor guide](editor-ssh-setup.md)
and [Codex Desktop guide](codex-desktop-ssh.md) have the matching examples. Check
[Claude Desktop's separate SSH requirements](claude-desktop-ssh.md) before using the same
alias there. A terminal's authentication or connection-reuse settings may not carry over.

## Start, return and finish with the saved connection

Offer a short personal note in the conversation or existing setup notes, reachable locally
without the remote chat. Use the [personal note checklist](agent-workflows.md#configure-the-chosen-route-and-practice-using-it)
with the stable alias, original login host, tmux/job name and project
path. Read the current job ID and remaining time from `squeue --me` rather than treating a
past ID as permanent.

Include the actual start command and where to change CPU, memory and duration.
For example, a Mac might use a `bouchet-work` shell shortcut in `~/.zshrc` or the
equivalent in the user's own shell. Edit only that reviewed definition for future
requests. Show a [matching launcher example](editor-ssh-setup.md#optional-bouchet-reconnect-across-login-nodes).
Shell shortcuts do not change an existing allocation. Never source an unfamiliar profile.

| When | What to do |
|---|---|
| First setup | Reuse working files or install the compatible wrapper/holder/connector together. Use a friendly alias such as `bouchet-work`, verify a suitable allocation and host key, then connect the chosen app into compute. Keep the manual tunnel as fallback. |
| Tomorrow | Check the recorded job and remaining time. Reuse a suitable RUNNING reservation. If a request is pending, wait. Request a new one only after a successful lookup shows no active match. Open the saved app connection and the same persistent project. |
| After a dropped connection | Restore network/VPN and any required authenticated laptop connection. Reattach tmux on its recorded login host if needed. Verify the exact job is RUNNING, then reopen the app and original conversation. A holder shell alone proves neither a live reservation nor a live agent. |
| After expiry | Confirm the old job ended, request appropriately sized compute and verify the new exact ID/node. The connector looks up that node. For a manual tunnel, update its destination and verified key identity. Reopen the saved app connection and persistent folder, then check a saved file and the original chat. |
| Finished | Save and inspect work and submitted jobs. Verify the exact allocation's owner, state and node, and check that no other chat or process needs it. After the explicit allocation-release decision, disconnect only owned sessions and run `scancel YOUR_JOB_ID` for that verified ID. Confirm it is absent from a successful queue query. Closing an app or tunnel alone does not release the reservation. |

Stop on a failed queue query, no RUNNING allocation, a missing node or multiple matches.
Never choose the first match, create another job merely to clear an error, or weaken host
verification. Distinguish a missing reservation from a pending one. Size the reservation
for the [simultaneous workload](agent-workflows.md#size-for-the-work-that-runs-concurrently),
and submit heavy calculations separately.

Reusing an alias avoids manually adding each node. An alias does not guarantee that an app
deduplicates connections or uses it as its history key. Several projects or deliberately
distinct connections are valid. Verify history in the selected client. For Codex, protect
active sessions and avoid competing server hosts using the same runtime files.

Host-key handling must match the selected recipe. The shared tunnel uses `HostKeyAlias`
with the physical compute node. The historical Windows Codex example instead uses a
dedicated file for `[localhost]:2222`. Verify the expected node/key and actual settings
before changing any entry. Do not mix those replacement remedies.
