# Codex Desktop on a YCRC compute node over SSH

Use Codex Desktop's **Settings → Connections → SSH** to open a project on allocated
cluster compute. The laptop supplies the interface, the project stays at its persistent
cluster path, and Desktop starts the remote Codex app server. Choose this route from
[the shared workflow guide](agent-workflows.md) when it fits the user's work and preferred
interface. Keep a working setup. The [editor guide](editor-ssh-setup.md) is a separate route.
A terminal module does not establish Desktop's runtime, permissions or protection.

The November Mac fixture passed remote coding, a job and same-chat recall without an
allocation change. Changed-node history and sustained execution while disconnected remain
unproven for this Desktop route. Native Windows remote use remains provisional. Keep the
[dated evidence and limits](setup-validation.md) separate from the instructions below.

<a id="choose-attended-or-persistent-use"></a>

## First visit: connect the app to this project

1. **Confirm the project and reserve compute.** Reuse the account, canonical persistent
   folder and compatible environment. Choose an allocation sized for the work that
   will run together, using [workload sizing](agent-workflows.md#size-for-the-work-that-runs-concurrently)
   and [partition guidance](partitions.md). Heavy calculations use separate Slurm jobs.
   Check for an existing running or pending reservation before requesting one. Record
   the exact job ID, node, remaining time and the login host holding the reservation.
   Before project content reaches an agent, confirm
   [the approved cluster and provider](agent-workflows.md#before-opening-project-content).
2. **Keep one friendly connection name for this route.** For regular cluster use, pair a
   login-host tmux reservation with [automatic node lookup](connection-helpers.md) where
   the installed client/SSH combination supports it. The helper finds the current node
   instead of making the user add each node to Desktop. For a first trial, occasional use
   or fallback, use [the manual authenticated tunnel](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel).
   A basic attended holder must stay open. tmux can retain a holder across a disconnect,
   but neither extends Slurm walltime or keeps a laptop tunnel alive. Preserve working
   aliases and other projects' connections. Different projects can intentionally use
   different connections.
3. **Check the compute route and existing Codex first.** From the laptop, run
   `ssh -x COMPUTE_ALIAS hostname -s` using the selected alias. It must match the exact
   RUNNING allocation. Only on that verified compute node, check `command -v codex`,
   `codex --version` and `codex login status`. Confirm the remote login shell can find
   it on `PATH`. Reuse a working installation and sign-in. If either is missing, review
   the [official Linux installation](https://learn.chatgpt.com/docs/codex/cli) and
   [guided remote account login](codex-remote-account-login.md) before the needed change.
   The user completes browser sign-in, MFA and key-passphrase prompts. Never launch
   Codex or its app server on a login node.
4. **Open the saved remote connection.** In **Settings → Connections → SSH**, select
   the existing **compute** alias, or add/enable it once if absent, then choose the
   canonical remote project folder. Login aliases can appear in the same picker. Never
   select one for the remote app server. Desktop starts its own server through the remote
   login shell. Do not start terminal `codex` for this connection. Follow
   [OpenAI's SSH instructions](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host)
   and check the installed app's labels. Use the same resolved folder path each time,
   including its canonical `/nfs/...` path where applicable.
5. **Verify this app, then practise returning.** In the remote Desktop chat, have Codex
   run `hostname -f`, `id -un`, `pwd -P` and the exact-job scheduler check, and show the
   raw output before edits. Confirm its version and loaded project instructions. Compare
   with the intended allocation and folder. Complete the agreed
   [small coding exercise](setup-validation.md#coding-agent-fixture) and inspect the
   actual diff and tests. A trial Slurm job is optional. If selected, check eligible
   resources and queue headroom first. Reopen the original chat and get a response from it.
   SSH success and a ready app server alone do not establish that the app works.

Offer the short [personal return note](connection-helpers.md#start-return-and-finish-with-the-saved-connection)
in the conversation or existing setup notes, reachable while the remote chat is disconnected.
A stable alias is a saved connection recipe. It is not a guarantee of automatic connection deduplication or
a key to chat history. Verify the selected saved connection and conversation.

## Everyday use, reconnect and finish

- **Start or return:** check the recorded allocation first. Reuse a suitable RUNNING job,
  wait for a pending one, and stop on a failed or ambiguous lookup. Restore any laptop
  tunnel, open the saved Desktop connection and the same persistent project, then select
  the original chat. Check the job, execution host and path before continuing.
- **Connection dropped:** check network/VPN, the laptop tunnel or reused SSH connection,
  allocation state and authentication. Reattach the holder on its recorded login host
  if needed. A surviving tmux shell alone does not prove the job or app server survived.
  Preserve active sessions while identifying the failed stage.
- **Allocation expired:** confirm the old job ended before requesting a replacement.
  The lookup helper can find the new node when supported. For a manual tunnel, update
  its destination and the verified node-key identity. Reuse the saved app connection
  and persistent folder. Confirm a saved file and get an answer from the original chat
  before claiming history continuity on that node. Do not start competing Codex servers
  against shared runtime files as a retry strategy.
- **Finish:** save and inspect changes and submitted jobs. Disconnect the owned Desktop
  connection and close its tunnel only when their users are done. Release the exact
  verified allocation as described under [ordinary closure](#ordinary-closure).

Holding a reservation, retaining saved history and continuing an agent process are different.
None of these steps promises overnight execution. Claude Desktop's account-expiry behavior
is specific to that app and must not be inferred for Codex. Keep one active Codex server host
per shared runtime until simultaneous-host operation is established. See
[setup and diagnosis](#setup-and-diagnosis-order) for a confirmed runtime conflict.

## Ordinary closure

Finishing one chat, disconnecting Desktop or closing the tunnel does not end
the hosting allocation. Before release, save the work and handback, verify the
recorded job's owner, node and state, and check that no other chat or process
still needs it. Cancellation ends its job steps too. Low CPU use is not proof
of completion: an agent can be waiting on a model response or another job.

After the explicit allocation-release decision, disconnect its Desktop SSH host, close
any owned laptop tunnel, and run `scancel YOUR_JOB_ID` on a login node. Cancel only
the verified exact ID, never all jobs or an ambiguous job name. Re-run the
successful user queue query (`squeue --me`) and confirm that ID is absent; accounting
with `sacct -j YOUR_JOB_ID --format=JobID,State,End` can confirm its terminal
state. A failed lookup leaves release unverified. Do not automatically cancel
merely because one chat is done. See [Slurm allocation lifetime](https://slurm.schedmd.com/salloc.html)
and [job cancellation](https://slurm.schedmd.com/scancel.html).

## Earlier user-reported native Windows route to Bouchet

**Evidence status:** the September 2026 route below records a student's reported
success. This setup refresh has not independently reproduced it. Preserve that
useful recipe, then verify the selected current client/OS/version with
[setup validation](setup-validation.md) before calling a new setup tested.

First confirm [Windows login](agent-workflows.md#windows-first-connection). The reported
route used **PowerShell and Windows OpenSSH**, without WSL or
ControlMaster: Desktop → `bouchet-compute` → local port 2222 → a PowerShell SSH
tunnel through the Bouchet login host → the allocated compute node. Follow
[Yale's two-alias tunnel setup](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#ssh-tunneling-for-local-applications)
in the Windows user's `%USERPROFILE%\.ssh\config`: `bouchet-tunnel` reaches the
login host with Duo and `SessionType none`; `bouchet-compute` points to
`localhost` port `2222`. Yale's published example is for macOS; native Windows
success here is the student's reported result. These are historical transport details,
not additional steps for every Desktop user. Use the common app setup above after the
compute connection works.

This example's host-key identity is **`[localhost]:2222` in a dedicated known-hosts file**.
The shared tunnel example instead uses **`HostKeyAlias` with the physical compute node**.
Check the actual SSH settings and follow only their matching verification/remedy. Do not
apply the endpoint-removal command below to a connection using physical-node identities.

Use the [Bouchet partition reference](partitions.md#bouchet) and recheck current
limits. The `agent` partition had a one-CPU, 8G per-job cap, two running jobs per user,
a seven-day maximum and a one-hour default in November 2026. This is per job, not
per chat. Size the simultaneous workload and send heavy work to separate jobs.
For a first trial allow time for sign-in. Ask whether to keep working or release unused compute.
Check your account's eligibility and preserve working allocations.

1. On the **Bouchet login node**, check for an existing allocation before
   requesting another:

   ~~~bash
   squeue --noheader -u "$USER" --name=codex-agent --states=PENDING,RUNNING,SUSPENDED,CONFIGURING,COMPLETING -o "%.18i %.12T %.12P %.6C %.10m %.20N %.12L"
   ~~~

   Columns are job ID, state, partition, CPUs, requested memory, node and time
   left. **Stop if the lookup fails or returns multiple matching jobs.** Reuse
   a RUNNING allocation only if its workload, resources and remaining time are
   appropriate. Wait for a PENDING or CONFIGURING job; investigate SUSPENDED or
   COMPLETING rather than submitting a duplicate. Do not silently resize it,
   switch partitions or change names to bypass an existing allocation.

   Only when a successful lookup finds no active match, record the original
   login hostname with `hostname -s`. For **basic attended use**, enter the
   allocation request directly in that SSH terminal and keep it open. For
   **persistent use**, first run `tmux new -s codex` on that login host, then
   enter the request in its pane:

   ~~~bash
   salloc -p agent -t 01:00:00 --cpus-per-task=1 --mem=5G --job-name=codex-agent
   hostname -s
   echo "$SLURM_JOB_ID"
   ~~~

   The earlier student report used a longer walltime. This example allows an
   hour for setup and sign-in. Adjust to the work. Confirm release before cancelling.

   Record the job ID and node. For either a new or reused allocation, check its
   exact ID with `squeue -j YOUR_JOB_ID -o "%.18i %.12T %.20N"`. Before reading a
   host key, require **RUNNING** and confirm that the current shell's
   `hostname -s` matches that allocated compute node. **Stop on a mismatch or
   lookup failure**; the login node's key is not the compute node's key.
   If the grant left the holder on login, [enter that same allocation](compute-terminal.md)
   and verify the node there before continuing. Do not request a second reservation.
   On the confirmed compute node, obtain the ED25519 fingerprint with
   `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`; use the matching key type
   if SSH presents another type. For the persistent route, detach with
   **Ctrl+B, then D**; for the attended route, leave the holder terminal open.
   Keep heavy analysis in separate Slurm jobs.

2. In **local Windows PowerShell**, replace `YOUR_COMPUTE_NODE` with the current
   allocated node and start the tunnel:

   ~~~powershell
   ssh -o ExitOnForwardFailure=yes -L 127.0.0.1:2222:YOUR_COMPUTE_NODE:22 bouchet-tunnel
   ~~~

   Complete Duo and leave this window open. With `SessionType none`, silence
   after “Success. Logging you in…” is expected. Closing the window closes
   the tunnel. Keep
   `StrictHostKeyChecking ask` in `bouchet-compute` instead of Yale's `accept-new`;
   compare the presented fingerprint with the matching fingerprint obtained
   on the allocated node before accepting it.

3. Test the full SSH route in a **second local PowerShell window**:

   ~~~powershell
   ssh bouchet-compute hostname -s
   ~~~

   The hostname must match the allocated node; stop otherwise. Open its remote
   shell before entering the Bash commands:

   ~~~powershell
   ssh bouchet-compute
   ~~~

   On that verified compute node, check `command -v codex`, `codex --version`
   and `codex login status` first. Reuse a working setup. Only if installation is
   needed, review the destination and the official
   [standalone Linux installer](https://learn.chatgpt.com/docs/codex/cli) before
   installing. It needs neither Node.js nor npm. For an approved device sign-in,
   check that the account or workspace enables it and run `codex login --device-auth`.

   When signing in, complete the
   [device-code browser flow](https://learn.chatgpt.com/docs/auth#login-on-headless-devices)
   with your ChatGPT account. Confirm the remote user's **login shell** can find
   `codex` (the student installed it in `~/.local/bin`): Desktop starts its
   server using that shell. Exit the remote shell and verify from PowerShell:

   ~~~powershell
   ssh bouchet-compute codex login status
   ~~~

   Desktop starts the remote Codex server itself; do not launch a terminal
   `codex` session for this connection.

4. In Codex Desktop, use **Settings → Connections → SSH** to select
   `bouchet-compute`, then open the remote project folder. Use the canonical
   `/nfs/...` project path where applicable (see the main skill's path note).

For the persistent route, `tmux` can retain the allocation shell across a laptop
disconnect, but the PowerShell tunnel must be reopened. To recover that shell, reconnect
to the **recorded original login host** using your existing login SSH settings
and run `tmux attach -t codex` there; tmux sessions are local to that login
host. Verify the recorded job is still RUNNING before reconnecting Desktop.
The allocation still ends at its Slurm walltime.

A new allocation may land on a different node: update the tunnel destination.
Because SSH sees `[localhost]:2222`, that can trigger a changed host-key warning.
Obtain the new compute fingerprint using the RUNNING/hostname check above and
compare it with the fingerprint SSH presents. **Only after they match**, remove
that endpoint's stale entry only if the affected alias uses this dedicated file.
Confirm its actual `UserKnownHostsFile`, review the exact entry and keep a backup first:

~~~powershell
ssh-keygen -R "[localhost]:2222" -f "$env:USERPROFILE\.ssh\known_hosts_bouchet-compute"
ssh bouchet-compute hostname -s
~~~

Compare the new-key prompt with the verified fingerprint before accepting it,
confirm the hostname again, then reconnect Desktop. Preserve other entries and
keep host-key checking enabled.

### Troubleshooting from the earlier Windows report

- **“Corrupted MAC” with Windows OpenSSH 9.5p1:** adding
  `MACs hmac-sha2-256` to the affected Bouchet SSH aliases resolved the reported
  error. The report said the server did not offer
  `hmac-sha2-256-etm@openssh.com`; the root cause remains unverified. Apply this
  compatibility workaround only to an affected alias when needed, not as a
  universal SSH default.
- **Encrypted key:** load the user's existing key into Windows `ssh-agent` so
  Desktop can authenticate without an interactive passphrase prompt. For the
  student's MobaXterm key location, PowerShell used
  `ssh-add "$env:APPDATA\MobaXterm\home\.ssh\id_rsa"`. See
  [Yale's Windows ssh-agent steps](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#ssh-agent-on-windows).
- **Public-key format mismatch:** in this setup, loading the key was
  insufficient because Windows OpenSSH could not parse its companion public
  key and `IdentitiesOnly yes` limited selection. `ssh-add -L` lists agent
  public keys; `ssh-add -l` lists their fingerprints. Select the **single
  matching public-key line**, then save it to a **new** `.pub` file with explicit
  ASCII encoding. Windows PowerShell 5.1's `>` redirection writes UTF-16LE,
  which can recreate a parse failure:

  ~~~powershell
  $matchingPublicKey = 'PASTE_THE_SINGLE_MATCHING_PUBLIC_KEY_LINE'
  $publicKeyFile = "$env:USERPROFILE\.ssh\bouchet-agent.pub"
  if (Test-Path $publicKeyFile) {
      throw "Choose a new .pub filename; preserve the existing file."
  } else {
      $matchingPublicKey | Set-Content -Path $publicKeyFile -Encoding ascii
      ssh-keygen -lf $publicKeyFile
  }
  ~~~

  Confirm that fingerprint matches the intended key from `ssh-add -l`, then
  name the new file as `IdentityFile` in `bouchet-compute`. OpenSSH supports a
  [public-key IdentityFile with its private half in the agent](https://man.openbsd.org/ssh_config#IdentityFile).
  Preserve the original MobaXterm files. See
  [Microsoft's PowerShell encoding guidance](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding).
- **Host verification:** Yale's `StrictHostKeyChecking accept-new` example
  does not make the independent fingerprint comparison above.

## Existing helper-based route

The desktop app reads a concrete host alias from the **local machine's** SSH
config and starts the remote `codex` app server over SSH. The SSH alias is a
local connection name. It is not a Slurm job name or a compute-node hostname.
See [OpenAI's Remote connections documentation](https://learn.chatgpt.com/docs/remote-connections).

For new regular connections, [review the three compatible scripts together](connection-helpers.md):

1. On a supported login host, `allocation-session.sh JOBNAME ...` reattaches the named
   tmux holder on either supported login host. When neither has it, the wrapper starts
   its sibling `hold-allocation.sh JOBNAME ...` inside tmux.
2. The holder checks active scheduler states before requesting compute. An existing job
   means no new submission. Reattach alone does not exercise the cold-start holder path.
3. A friendly compute SSH alias such as `bouchet-work` calls
   `connect-compute-node.sh JOBNAME` through its reviewed proxy. The connector requires
   exactly one RUNNING job, then routes SSH to its compute node. Desktop starts its
   remote app server there.

Use the same explicit `JOBNAME` in the wrapper, holder and connector. Keep an established
name even if a partition changes. A shared session/job can be intentional. Inspect copied
scripts and callers, including [earlier helper names](connection-helpers.md#check-what-the-project-uses). Never replace
only the wrapper, remove a holder still in use, or copy optional updater companions as
part of a broad refresh. A documentation update changes none of those installed files.
See [laptop-only copying](connection-helpers.md#copy-from-a-laptop-only-installation) when
no HPC skill is installed remotely. A working direct tmux/holder setup can stay as it is.

Keep saved conversations and host-key checks intact. A job name selects compute for these
helpers. It has not been established as a key to Codex history. Missing or multiple matches
stop the connection. Do not rename a working job as a troubleshooting shortcut.

## Setup and diagnosis order

1. **Establish the SSH transport.** Identify the local SSH executable and config
   that **the desktop app** resolves, the concrete alias, and the exact error.
   Verify login-node access separately from the compute alias, using
   `ssh -x LOGIN_ALIAS hostname -f` from the local machine. Replace uppercase
   placeholders throughout this procedure with freshly verified values.
   A PowerShell connection made with MobaXterm's SSH executable does not by
   itself prove that another SSH executable or the desktop app uses the same
   key and config. Check the actual executable, alias, key format, and Duo
   handling rather than assuming they carry over. A sandbox-denied probe is
   not a network failure; use permitted connection evidence without bypassing
   a protected-config guard. If it blocks a needed config edit, the user applies the
   reviewed change. Leave X11 forwarding off for this route.
2. **Verify the allocation independently of tmux.** On the login node, confirm
   the intended cluster (`scontrol show config` reports `ClusterName`), then
   inspect `squeue --me` and the exact job ID's state, node and remaining time.
   Reuse a suitable RUNNING allocation. A pending job has no compute route;
   failed accounting or an ambiguous match leaves the state unknown.
   Reattaching a tmux shell does not establish a live allocation: an old holding
   shell can survive revocation and bypass the helper entirely. Follow the
   [return checks](connection-helpers.md#start-return-and-finish-with-the-saved-connection)
   and check the installed helpers before requesting a replacement.
3. **Verify the compute route and CLI.** From the local machine, run
   `ssh -x COMPUTE_ALIAS hostname -s`; require the node to match the exact RUNNING
   job. The holding shell may legitimately remain on a login node. On the
   verified compute node, check that `codex` is installed, authenticated, and
   on `PATH` in the remote login shell. Only then connect Desktop under
   **Settings → Connections → SSH** and choose the canonical remote project path.
   See the first-visit steps above for the canonical project path.
4. **If SSH succeeds but Desktop fails, read the leaf server error.** Successful
   authentication, bootstrap exit 0, or a transport-level “connected” message
   does not prove that the Codex app server is ready. Preserve the relevant
   Desktop error and remote startup-log excerpt before another retry overwrites
   it. Discover commands on the actual remote host before using them:

   ~~~bash
   codex --version
   codex app-server daemon --help
   codex doctor --help
   ~~~

   Installed 0.165.0 help was checked on a Bouchet compute node on 2026-10-28:
   daemon commands include `start`, `stop`, and `version`, **not `status`**.
   Use `codex app-server daemon version` only after confirming that command in
   the installed help. `doctor --json` can provide a redacted report; bound its
   runtime and record a timeout or missing report as incomplete.
5. **Check daemon placement when the error points at shared runtime state.**
   A missing socket can be a shared-home symlink whose `/tmp` target exists only
   on another node. Record the resolved runtime/socket paths from this occurrence;
   do not remove the socket. Inspect owned processes on the intended compute node
   **and relevant other nodes sharing that runtime, including login nodes**:

   ~~~bash
   # Run after connecting to each verified candidate host; these are remote commands.
   hostname -f
   id -un
   ps -u "$(id -un)" -o user,pid,ppid,lstart,args
   ps -p FRESH_PID -o user,pid,ppid,lstart,args
   lsof -a -p FRESH_PID -- ABSOLUTE_DB_PATH ABSOLUTE_WAL_PATH ABSOLUTE_SHM_PATH
   ~~~

   Select candidate app-server and daemon bookkeeping processes from the owned
   process list; replace `FRESH_PID` and file placeholders with their actual
   current identities and paths. Compare exact owner, start time, command,
   database holders and daemon version on that host. No holders on one node
   is not a cluster-wide clearance. Do not probe shared SQLite state from
   competing hosts merely to reproduce contention.

For a **new**, approved `agent` connection using the compatible three-file setup,
an example from an interactive login shell **outside tmux** is:

~~~bash
~/bin/allocation-session.sh bouchet-work --nodes=1 --cpus-per-task=1 --mem=5G --partition=agent --time=01:00:00
~~~

Choose resources and time for the actual workload. The corresponding compute alias's proxy must use
`connect-compute-node.sh bouchet-work`. Verify its current node and host key before the
app connects. The wrapper's holder can remain on login. The app/server must reach compute.
This is an alternative to the historical direct PowerShell tunnel, not an extra required
step. On a client or topology that cannot use the helper route, retain the manual tunnel.

Keep local SSH setup, cluster allocation, and remote Codex installation as
separate checks. A successful login-node connection establishes only the first
hop; a successful compute-node SSH connection establishes the tunnel; the
desktop connection additionally requires the remote `codex` command.

### Recover a confirmed wrong-host daemon without resetting saved state

Stop competing connection retries and disconnect the affected Desktop SSH host.
Preserve the valid allocation. Determine which other chats or processes use the
identified server before stopping it; active or unknown work needs an explicit
interruption decision. Reuse an already approved exact recovery scope.

On the **verified host that owns the unwanted daemon**, inspect installed stop
help, then use the supported command within that scope:

~~~bash
codex app-server daemon stop --help
codex app-server daemon stop
~~~

If stop refuses because daemon bookkeeping does not recognize the running server,
recheck each exact owned PID, start time and command immediately before acting.
Only within explicit recovery/interruption authority, send graceful SIGTERM to
those verified processes (`kill -TERM -- FRESH_VERIFIED_PID`). Never reuse a
historical PID, blanket-kill Codex processes, or default to SIGKILL. Confirm the
identified processes and their database holders have released on that host.

Recheck the intended job is RUNNING and the compute hostname matches it. On that
**compute node**, inspect start help, start once, and check version:

~~~bash
codex app-server daemon start --help
codex app-server daemon start
codex app-server daemon version
~~~

After the starting SSH command returns, use a separate SSH connection to the same
compute node to confirm the daemon is still running. Reconnect Desktop and verify
that an **existing chat can respond**; a ready daemon alone does not prove chat
recovery. Keep one active Codex server host per shared runtime until supported
simultaneous-host operation is established. SQLite's
[write-ahead logging](https://www.sqlite.org/wal.html) coordinates processes on
one host; shared home does not make its coordination memory portable between nodes.

If no conflict is found, or recovery fails, preserve evidence and investigate the
next concrete cause, such as storage latency, CLI compatibility or authentication.
SQLite locking errors and timed-out diagnostics do **not** establish corruption.
Never manually delete, rename, reset or migrate databases, WAL/shared-memory files,
sockets, credentials or conversations as a default recovery step. Supported daemon
commands may maintain their normal runtime files.

If Desktop remains stuck on the correct host, keep the project and chat state
intact. Report the client versions, timestamps and redacted error to support.
A slow or unavailable shared home is a separate possibility. Avoid repeated restarts.
