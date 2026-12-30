# VS Code and Positron on allocated compute

Choose this route when the user wants an editor for code, Git, debugging, terminals and
project inspection. Positron also offers R/Python consoles, variables and plots. Start with
the project's work and the person's preferred interface in [agent workflows](agent-workflows.md).
Standalone [Desktop apps](codex-desktop-ssh.md) and [compute terminals](compute-terminal.md)
have their own entry points.

The assistant helps inspect settings and carry out approved terminal steps. The user selects
GUI menus/folders and completes account, Duo and passphrase prompts. Follow the shared
[content and permission check](agent-workflows.md#before-opening-project-content) before
opening the project. Check raw command output from the chosen tool rather than relying
on a host or success claim alone.

## Open or return to the project

1. **Reuse access and files.** Preserve working keys, aliases and the agreed persistent
   project folder. For a first visit, use [access and authentication](agent-workflows.md#establish-access-and-the-actual-execution-host),
   including [native Windows](agent-workflows.md#windows-first-connection) where relevant.
2. **Reserve or reuse compute.** Check running and pending jobs before requesting another.
   Use [basic and persistent connections](agent-workflows.md#basic-and-persistent-use) for
   a short attended visit or a retained allocation with node lookup. Regular users normally
   benefit from the retained route. Choose resources from [workload sizing](agent-workflows.md#size-for-the-work-that-runs-concurrently)
   and [partition limits](partitions.md). Never start the editor server or agent on login.
3. **Open a separate remote window.** Use the installed editor's entry point:

   | Editor | Entry point |
   |---|---|
   | VS Code | Reuse/install Microsoft's **Remote - SSH** extension, then **Remote-SSH: Connect to Host**. |
   | Positron | Use its built-in **Remote SSH**, through **Show Remote Menu** where supported. Check the installed version's label. |

   Select the verified compute alias, then **Open Folder** at the persistent project path.
   Check the window's connection label. Local and remote windows can look alike.
4. **Let the ordinary server install finish.** Positron normally uses
   `~/.positron-server`; VS Code installs its own remote server. Earlier measured Positron
   builds added about 1.6 GB and 50,000 files per server version. Check both home-space and
   file-count quota before another install. The exact footprint varies by build. A slow
   first install is not a reason to adopt the advanced `/tmp` route. Use [installation diagnosis](#the-positron-remote-server--and-what-to-do-if-it-wont-install)
   only after a demonstrated failure.
5. **Verify the chosen terminal or extension.** From that exact terminal or agent panel,
   run `hostname -f`, `id -un` and `pwd -P`. Compare their raw output with the RUNNING
   allocation and canonical folder. Stop on a login host, wrong path or ambiguous job. A terminal pass does not
   validate an extension. An extension may bundle its own runtime, and loading a terminal
   module does not configure the panel. Check its actual model, account and permissions.
6. **Try a small task.** Run the selected client's [bounded edit/test exercise](setup-validation.md).
   The practice Slurm submission is optional. Include it when submission needs checking and
   a suitable partition has capacity, as described there. Inspect the saved edit/tests and
   any submitted job's actual result. If the panel fails, offer the verified terminal route or the
   [browser desktop](browser-workspace.md). Setup finishes when the editor and chosen
   agent work and the user knows how to return. Kernel, plot and analysis-environment setup
   are separate work when requested.
7. **On return, select the saved conversation.** Restore access, verify the job/node and
   reopen the same folder. For Claude in VS Code, open **Session history**, select the
   earlier conversation and check its last exchange before adding a follow-up. An empty
   new chat says nothing about whether the old one survived. A hostname in an old reply
   describes the earlier execution host, so verify the current one before running tools.
8. **Leave a short local note.** Use the shared [start, return and finish note](connection-helpers.md#start-return-and-finish-with-the-saved-connection)
   with stable connection/project details, and refresh the current job with `squeue --me`.
   Keep it reachable without the remote connection. Save work and release only an owned,
   unneeded allocation by its [verified job ID](#release-one-verified-allocation).

The terminal and each extension have separate session controls and continuation behavior.
Check the selected client rather than promising feature parity or one agent per editor.
A retained allocation, saved history and an agent still executing are different things.

**Evidence to keep in mind:** Mac VS Code Claude passed local and Bouchet `devel` edits/tests
and a Slurm job, then recovered the selected original chat on a changed node. A temporary
copy outside the requested folder meant that the functional pass did not establish write
containment or use of the YCRC module. Mac Positron's editor/terminal passed on an existing
`day` allocation, while its remote Codex panel failed. That is not a fresh `devel` setup
pass. Windows remote combinations remain provisional. McCleary examples are documented-only
and Misha's route is unverified. See [setup validation](setup-validation.md) for dated versions,
full results and limits.

## Choose resources and a permitted partition

[YCRC's VS Code guidance](https://docs.ycrc.yale.edu/clusters-at-yale/access/ood-vscode/)
specifies `devel` or `gpu_devel` and warns that VS Code jobs elsewhere may be terminated.
Recommend `devel` for ordinary editor use. Apply the same precaution to Positron because it
is a similar workload, while distinguishing this inference from written Positron policy.
Use another arrangement only when it is confirmed for that person's workload.

Count concurrently active tools, kernels and data in memory. For ordinary interactive
work offer the full eligible session time, typically six hours on `devel`. A short test
can use less. Check aggregate per-user and job-count limits and submit heavy analysis separately.
There is no universal 4-CPU/32G editor request or one node per chat. Several windows may
share a suitable allocation, while each adds load. Use the [single sizing discussion](agent-workflows.md#size-for-the-work-that-runs-concurrently)
and dated [partition reference](partitions.md) rather than treating the examples as defaults.

## Duo MFA: choose a route the client can authenticate

Use the shared [authentication and tunnel instructions](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel).
A simple authenticated tunnel fits a first trial or occasional work. For regular use, a
retained allocation and stable alias with node lookup reduce daily changes. Keep the same
alias and folder when the node changes, then verify the new node and saved conversation.
The alias itself does not establish chat identity.

The macOS/Linux templates below reuse an interactive Duo-authenticated SSH connection with
`ControlMaster`. Clients that show MFA directly and native Windows have other routes.
Keep host-key verification and inspect the installed transport. Account sign-in, Duo and
key-passphrase entry remain with the user. Follow [helper setup/migration](connection-helpers.md)
for reviewed copies of the existing holder and connector. Preserve a working setup.

## Platform notes (macOS / Linux / Windows)

The detailed multiplexing templates are written for macOS. Current Positron documentation
supports originating macOS, Linux and Windows desktop clients with Linux remote hosts.
That product support is distinct from a successful Yale MFA/compute-node test.

### macOS
Use the selected macOS/Linux example below after reusing or establishing access.

### Linux
Adapt the selected `~/.ssh/config` with these changes:
- **Keep `ControlMaster` / `ControlPath` / `ControlPersist`** — these are upstream OpenSSH
  (since 2004), not macOS-specific, so the Duo-once-then-reuse behavior carries over
  unchanged. Keep the `%r@%h:%p` tokens in `ControlPath` so each master socket is unique.
- **Remove `UseKeychain`** — it's an Apple-only option; stock OpenSSH aborts the *entire*
  connection with `Bad configuration option: usekeychain`. Delete the line, or to keep one
  cross-platform config, put `IgnoreUnknown UseKeychain` on the line **immediately before** it
  (order matters).
- **Shell rc:** put the aliases in `~/.bashrc` (bash) instead of `~/.zshrc`. If you run zsh
  on Linux, `~/.zshrc` is fine as-is.
- **Persist the key passphrase** (the Keychain equivalent): keep `AddKeysToAgent yes`, then
  either bound the agent cache with `ssh-add -t 8h`, or for persistence across logins use the
  [`keychain`](https://www.funtoo.org/Funtoo:Keychain) utility or GNOME Keyring / KWallet.
  (GNOME Keyring's SSH agent is **off by default since v46** — enable the
  [`gcr-ssh-agent.socket`](https://www.adamsdesk.com/posts/fix-gnome-keyring-ssh-auth-sock/)
  user unit.)

### Native Windows — test the chosen client first

Use native Windows OpenSSH and the existing `%USERPROFILE%\.ssh\config` first. Check
`ssh -V` and an interactive connection to the selected cluster. Windows ssh-agent can cache
the key passphrase; it does not supply Duo authentication. YCRC documents its setup under
[SSH Agent on Windows](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#ssh-agent-on-windows).

**VS Code:** YCRC documents a native Windows `ProxyJump` route to allocated compute.
If its Duo prompt is hidden, open the connection's details/Terminal panel. Microsoft's
diagnostic settings are `remote.SSH.showLoginTerminal: true` and, if needed,
`remote.SSH.useLocalServer: false`. A separately authenticated local tunnel is another
route. Neither requires ControlMaster or WSL. Follow the
[YCRC VS Code instructions](https://docs.ycrc.yale.edu/clusters-at-yale/access/ood-vscode/)
and verify the actual client connection.

**Positron:** its default SSH transport is built in. Current Positron also offers
`remoteSSH.transport: "native"`, added in the
[2026-10 release](https://positron.posit.co/release-notes/release-2026-10.html).
Native mode uses system OpenSSH; `remoteSSH.path` selects a specific executable.
It supports advanced configurations such as ProxyJump and certificates, but cannot
prompt for passwords, key passphrases or host-key confirmation and cannot forward an
SSH agent. Authenticate the login-hop tunnel and verify the compute host key in a terminal
first; then trial the application against that tunnel. Do not copy VS Code's `remote.SSH.*`
settings into Positron's distinct `remoteSSH.*` settings.

These current native Windows GUI combinations are **documented, UNTESTED here**. If the
chosen combination fails, report its exact client/version/transport and retain the working
compute-terminal or browser route. WSL is an optional alternative to test separately for
someone who wants a Linux client environment; launching a Windows editor from WSL does
not itself prove that the editor uses WSL's SSH.

## macOS/Linux connection examples

These examples cover Bouchet and McCleary. Select only the chosen cluster's exact entries,
resolve the actual key path and preview a scoped diff. Preserve other SSH settings and
active sessions. Put exact `Host` entries before broader defaults because OpenSSH takes
the first value for most options. Ordinary editor SSH needs no X11.

Replace every `<netid>`. These are new-connection examples using the stable aliases and
matching job/tmux names `bouchet-work` or `mccleary-work`. Do not rename an existing
connection to match them. The holder and connector names must agree. A local shell alias
that reserves compute differs from the same-named SSH target the editor uses.

```sshconfig
Host bouchet.ycrc.yale.edu mccleary.ycrc.yale.edu
    User <netid>
    ForwardX11 no
    ForwardX11Trusted no
    ControlMaster auto
    ControlPath ~/.ssh/cm-%r@%h:%p

# Resolve the user's key, for these exact targets only.
Host bouchet.ycrc.yale.edu mccleary.ycrc.yale.edu bouchet-work mccleary-work
    User <netid>
    IdentityFile PATH_TO_YOUR_EXISTING_KEY
    AddKeysToAgent yes
    UseKeychain yes                 # macOS only; omit on Linux

Host bouchet-work mccleary-work
    ForwardAgent no
    ForwardX11 no
    ForwardX11Trusted no
    ServerAliveInterval 60
    ServerAliveCountMax 5
```

Forwarding is off in new templates. Preserve an existing separately approved choice rather
than changing it while applying another fix. If remote Git needs SSH credentials, use the
[optional Git authentication guidance](agent-workflows.md#git-authentication-when-the-project-needs-it)
for the narrow choice that fits the project.

## Tier 1 — Basic interactive session

For a short attended visit, keep the allocation-holding SSH terminal open. A dropped
connection can end that allocation. Inspect the recorded job before requesting another.

Add the selected compute target to the common config:

```sshconfig
Host bouchet-work
    ProxyCommand ssh bouchet.ycrc.yale.edu "bash -lc 'set -f; nodes=\$(squeue -u <netid> -n bouchet-work -t RUNNING -h -o %%N) || exit 1; set -- \$nodes; test \$# = 1 && exec nc \$1 22'"
# McCleary: documented-only.
Host mccleary-work
    ProxyCommand ssh mccleary.ycrc.yale.edu "bash -lc 'set -f; nodes=\$(squeue -u <netid> -n mccleary-work -t RUNNING -h -o %%N) || exit 1; set -- \$nodes; test \$# = 1 && exec nc \$1 22'"
```

The lookup refuses a failed query or anything other than one running match. Preserve
escaped `\$` variables so lookup runs on login, and `%%N` so SSH passes `%N` to `squeue`.
`ssh -G` prints config but does not execute the proxy or test escaping. Use the public
`<cluster>.ycrc.yale.edu` address for the laptop hop; individual login-node names may time out.

When a stable alias reaches a newly assigned node, a host-key warning can be legitimate
but still requires verification. Match the job, node and expected fingerprint before
changing the specific saved key. Follow the shared [host-key guidance](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel)
for the connection's actual arrangement. Keep a working node-named or dedicated localhost
identity intact. Never disable verification or apply the other arrangement's replacement steps.

After checking existing jobs and choosing resources, replace `CPUS`, `MEMORY` and `TIME`
below with the agreed request. These placeholders are not runnable defaults. Keep only the
selected alias in `~/.zshrc` (or `~/.bashrc` for bash), preserving a working one if it fits.

```bash
alias bouchet-work='ssh bouchet.ycrc.yale.edu -t "salloc --nodes=1 --cpus-per-task=CPUS --mem=MEMORY --partition=devel --time=TIME --job-name=bouchet-work"'
alias mccleary-work='ssh mccleary.ycrc.yale.edu -t "salloc --nodes=1 --cpus-per-task=CPUS --mem=MEMORY --partition=devel --time=TIME --job-name=mccleary-work"'
```

Reload the selected shell file or open a new terminal. Run the alias once, complete Duo,
wait for RUNNING and record the job ID/node. From another terminal test `ssh bouchet-work`
(or McCleary), match `hostname -s` to the job, then follow the [editor steps](#open-or-return-to-the-project).
The holder may still be on login. Agent and analysis work belong in the verified remote
editor/panel or compute terminal.

## Tier 2 — Persistent session (survives disconnects)

This holds the allocation inside login-host tmux, bounded by Slurm walltime. The laptop
and editor can reconnect while the job remains RUNNING. It does not by itself preserve
kernels, renew credentials or keep an agent process alive.

Use [connection-helpers](connection-helpers.md) for review, installation, migration and
rollback of `hold-allocation.sh` and `connect-compute-node.sh` in each cluster's stable
`~/bin`. Keep permanent aliases out of replaceable plugin caches. The holder checks active
job states before submitting and refuses on failed lookup. The connector requires one
running match and stops on missing or ambiguous nodes. Start once and let it settle:
this reconnect guard is not an atomic lock against simultaneous first starts.

Add these settings to the common login-host block above:

```sshconfig
    ControlPersist 30m
    ServerAliveInterval 30
    ServerAliveCountMax 3
```

This retains authenticated transport for a limited time and detects a dead connection.
Longer offline gaps can need fresh Duo. Preserve a working longer persistence choice.
Replace the selected basic ProxyCommand with its helper form:

```sshconfig
Host bouchet-work
    ProxyCommand ssh bouchet.ycrc.yale.edu "bash -lc '~/bin/connect-compute-node.sh bouchet-work'"
Host mccleary-work
    ProxyCommand ssh mccleary.ycrc.yale.edu "bash -lc '~/bin/connect-compute-node.sh mccleary-work'"
```

Replace the selected allocation alias with the retained version after substituting the
agreed `CPUS`, `MEMORY` and `TIME` values:

```bash
alias bouchet-work='ssh bouchet.ycrc.yale.edu -t "tmux new-session -A -s bouchet-work \"~/bin/hold-allocation.sh bouchet-work --nodes=1 --cpus-per-task=CPUS --mem=MEMORY --partition=devel --time=TIME\""'
alias mccleary-work='ssh mccleary.ycrc.yale.edu -t "tmux new-session -A -s mccleary-work \"~/bin/hold-allocation.sh mccleary-work --nodes=1 --cpus-per-task=CPUS --mem=MEMORY --partition=devel --time=TIME\""'
alias bouchet-ls='ssh bouchet.ycrc.yale.edu -t "tmux ls"'
alias mccleary-ls='ssh mccleary.ycrc.yale.edu -t "tmux ls"'
```

Run once, record the login host, job ID and assigned node, and wait for RUNNING. A PENDING
job has no compute node. Detach with **Ctrl-b then d**, or leave the terminal open. Then
verify the compute alias and [open the editor](#open-or-return-to-the-project).

### Return to the original terminal on either login node

Tmux is local to its login host while the scheduler record is cluster-wide. A fresh public
login can reach either YCRC login host. Direct `tmux new-session -A` aliases have these outcomes:

| Result | Meaning and next step |
|---|---|
| Original pane reattaches | Same login host. The helper was not invoked. Verify the recorded job is still RUNNING. |
| Helper reports RUNNING and exits | Other login host. It submitted nothing. The compute alias can reach that job without reattaching tmux. |
| Helper reports PENDING | Wait. Do not connect or submit again. |
| No active job, new request | New allocation. Verify its node and redo any optional node-local preflight. |
| Failed query | State unknown. Investigate before another request. |

If the pane closes before the message is readable, check `squeue --me` over a normal
login. Verify the exact matching job and holder before retrying. An exited pane alone
cannot establish that no job exists.

An empty `bouchet-ls`/`mccleary-ls` means no tmux on that login host, not that the allocation
ended. From the laptop inspect `ssh <cluster>.ycrc.yale.edu "squeue --me"`.

### Optional Bouchet reconnect across login nodes

The existing [allocation-session.sh](../scripts/allocation-session.sh) can find and reattach
the exact tmux session across YCRC's two login hosts. Review it through
[helper setup](connection-helpers.md), install it beside the matching holder and call it
outside tmux. Preserve the existing name and request. After replacing resource placeholders:

```bash
alias bouchet-work='ssh -t bouchet.ycrc.yale.edu "~/bin/allocation-session.sh bouchet-work --nodes=1 --cpus-per-task=CPUS --mem=MEMORY --partition=devel --time=TIME"'
```

It checks both login hosts and refuses on failed internal SSH, creating a session only when
both find none. Keep host-key checks and working noninteractive authentication between
login hosts. Use names containing only letters, digits, underscores and hyphens.
This wrapper does not cover AICR. Installation and alias changes remain separate reviewed
actions. Updating this guide does not update copied helpers.

### Managing it & reconnecting after a drop

Restore VPN if needed, run the same allocation alias and answer Duo to restore the master.
Read its outcome above and verify the exact job/node. Reconnect the editor to the same
compute alias and folder, then select the saved chat. Try **Reload Window** or the installed
remote menu if needed. A new allocation needs fresh host checks and, only for the opt-in
`/tmp` target, a new preflight. An old pane can survive expiry; use the
[stale-holder check](#tmux-reattaches-but-the-allocation-is-gone-tier-2).

Keep every step on one cluster. Bouchet and McCleary have separate schedulers, homes and
tmux sessions. Walltime, cancellation, node failure and login-host maintenance can end the
reservation. Batch jobs run independently after submission. Neither holder nor saved chat
proves that an agent or kernel kept running.

### Release one verified allocation

Closing the laptop or detaching tmux can leave CPUs, memory and any GPUs reserved.
Ask whether the user plans to keep working or wants to release the allocation.
For a calculation that needs to continue independently, submit the calculation as a batch job.

Save work and check every editor window, agent, R/Python kernel and other task sharing this
allocation. Close or finish those dependents before releasing it. Do not cancel an allocation
merely to clean up a test if existing work still uses it.

Use the job ID recorded when this allocation was created. From the laptop, freshly inspect
it on the correct cluster; replace `CHECKED_JOB_ID` below with that numeric ID:

```bash
ssh bouchet.ycrc.yale.edu "squeue --me -o '%.18i %.24j %.12T %.20N'"
ssh bouchet.ycrc.yale.edu "scontrol show job CHECKED_JOB_ID"
```

Confirm the owner, job name, node and state identify the intended allocation, and that no
active client or task still needs it. If the ID is missing or the match is uncertain, stop
and inspect accounting; do not substitute cancellation by name. Once those checks pass:

```bash
ssh bouchet.ycrc.yale.edu "scancel CHECKED_JOB_ID"
```

Use `mccleary.ycrc.yale.edu` consistently for a McCleary allocation. From an existing shell
on that cluster, the same `scontrol` and exact-ID `scancel` commands need no SSH wrapper.
Check the job leaves the active queue; use `sacct -j CHECKED_JOB_ID` for its final state.
`exit` releases an allocation only from its original `salloc` holder, so avoid it in an
uncertain reattached shell. Leave any SSH master used by other sessions running.

### Several IDE sessions within one resource budget

As a capacity example, two separate 4-CPU Bouchet `devel` allocations
would total 8 CPUs and exceed the 4-CPU aggregate per-user cap; the two-submitted-job limit
does not double that CPU budget. Smaller separate requests can fit Bouchet's current caps
when their combined CPUs and memory fit, for example two 2-CPU requests with memory totaling
at most 60G. Size them for measured work and use distinct lookup names so the helper can
select the intended allocation. Preserve existing working names. McCleary's documented
one-submitted-`devel`-job limit prevents that two-allocation arrangement there.

Another editor window can instead share the existing allocation. It requests no second job,
but its extensions and kernels add CPU/memory use; authentication depends on the connection.
Several smaller sessions or waiting conversations may fit one allocation. For four to six
simultaneous tasks, measure the actual tools/kernels before promising capacity; see
[concurrent work](agent-workflows.md#size-for-the-work-that-runs-concurrently).
Neither one node per task nor one small allocation for every workload is a general rule.
Move substantial analysis to separately sized batch jobs.

---

## Troubleshooting (both tiers)

### `Warning: untrusted X11 forwarding setup failed: xauth key data not generated`

SSH could not obtain authentication data for untrusted graphical forwarding.
For a terminal or IDE connection, follow the
[X11 opt-in guidance](#x11-forwarding-is-optional-for-graphical-programs): identify
the emitting hop and use `-x` or the reviewed exact-target `ForwardX11 no` setting.
Do not enable global trusted forwarding to silence it. A successful login still
needs separate allocation and compute-route checks; this warning does not diagnose
a Codex database failure. For a deliberate GUI session, inspect its actual display
and XQuartz context before changing it. A warning-free diagnostic shell with
`DISPLAY` unset does not reproduce the original cookie-generation failure.

### tmux reattaches but the allocation is gone (Tier 2)

A holding terminal and a Slurm allocation have separate lifetimes. On Bouchet,
the holding prompt can legitimately be on a login node; compute work uses the
separate SSH compute alias. A login-node prompt is therefore not proof of a stale
session. Conversely, reattaching an old tmux pane bypasses `hold-allocation.sh`, so the
pane may survive after its former allocation has been revoked.

Use the recorded job ID and original login host. **On the cluster**, check current
scheduler state and accounting, then inspect the exact tmux pane and its process:

```bash
squeue --me -o '%.18i %.12T %.24j %.20N %.12L'
sacct -j RECORDED_JOB_ID --format=JobID,JobName,State,ExitCode,Start,End,NodeList
# On the original login host; tmux state is local to that host.
tmux list-panes -a -F '#S:#I.#P pid=#{pane_pid} command=#{pane_current_command} dead=#{pane_dead}'
ps -p FRESH_PANE_PID -o user,pid,ppid,lstart,args
ps -u "$(id -un)" -o user,pid,ppid,lstart,args
```

Replace placeholders from the current record/output. Match the pane's PID and its
owned child processes to distinguish an idle leftover shell from an active `salloc`
or other work. A failed lookup leaves state unknown; do not submit another job or
terminate a pane on that basis. An accounting entry showing cancellation by the
account does not identify which person or program initiated it.

If successful checks show no active matching allocation, accounting confirms the
recorded job ended, and the exact pane is an idle leftover you own, `exit` that
shell deliberately, then run the normal alias once to request a fresh allocation.
Do not send `exit` into active/unknown work or automatically kill tmux sessions.
Confirm the new job is RUNNING and the separate compute alias reaches its node
before reconnecting the IDE or Codex.

The bundled holder requests `salloc --kill-command=HUP` on both launch paths. In earlier
Bouchet pilots, exact-ID cancellation and natural expiry closed the tested holding shells
and tmux sessions. That evidence covers the tested versions, not every separately copied
helper or old pane. Confirm the installed wrapper/holder pair before relying on a fresh
launch. A documentation update does not migrate either file. For working SSH followed by
a Codex daemon error, use the
[Desktop diagnosis](codex-desktop-ssh.md#setup-and-diagnosis-order).

### Fails in ~5 s with `ERR_STREAM_PREMATURE_CLOSE`, no `Trying publickey authentication` line
For the multiplexed route this can mean the proxy cannot complete Duo because no live authenticated master is available.
- Confirm the selected exact login-host ControlMaster block is in `~/.ssh/config`.
- Confirm you have an **open, Duo-authenticated** connection — i.e. you ran the alias and
  (Tier 1) left it open, or (Tier 2) it's within the `ControlPersist` window. If not, run the
  alias (or `ssh <cluster>.ycrc.yale.edu`) to create a master.
- On the authenticated login host run `squeue --me`. Verify exactly one matching
  running job and the assigned node. Test the actual alias, then compare the host
  and path. A working tunnel alone cannot establish which agent runs there.

### `ssh: connect to host login1.<cluster>.ycrc.yale.edu port 22: Operation timed out`
A connection to an individual login-node hostname may be unreachable from outside the
cluster. This timeout happens before Duo; it is not evidence of an authentication failure.
The new examples use the public name `<cluster>.ycrc.yale.edu` for both launcher and proxy.
Preserve an existing verified login alias instead of replacing it to match this template.
You don't need to pin a login node: ControlMaster keeps reused connections on one node, and
`hold-allocation.sh`'s cluster-wide `squeue` check stops it submitting a second job even if a fresh
connection lands on the other login node (see [return to the original terminal](#return-to-the-original-terminal-on-either-login-node) for what that check does
and does not guarantee).

### `Couldn't install Positron server ... install script returned non-zero exit status`
Also appears as `Error server did not start successfully` / `Error server log file not found`. In
the previously investigated Positron build these were **the same generic message**, so it does not tell you which stage failed.
The previously inspected installer (exact bundled extension version not retained here)
exited non-zero on: `mkdir` failure, `tar` failure, incomplete extraction,
token-file creation failure, or the server not logging `Extension host agent listening on` within
**2.5 s**. In that build a failed *download* exited 66 with a different message. Inspect the current
installer/logs before using that distinction to rule out a download problem.

- **First, just reconnect** — a couple of retries clear most single failures, and a partly
  extracted commit resumes rather than restarting from scratch.
- **Read the real reason on the node:** the log is `.<commit>.log` inside the server install
  directory — `~/.positron-server/.<commit>.log` on the default. (If you adopted the optional
  Bouchet-only `/tmp` route it is `/tmp/$USER/positron-server/.<commit>.log`; when unsure, run
  `ls -d ~/.positron-server /tmp/$USER/positron-server 2>/dev/null` on the node.) A clean
  `Extension host agent listening on` followed ~5 min later by `all consumers inactive, shutting
  down` supported the startup-timeout diagnosis in that investigated build. Confirm the
  installed script and current log sequence before assigning the same cause to a new failure.
- **If it fails repeatedly on Bouchet**, consider the optional [node-local `/tmp` route](#the-positron-remote-server--and-what-to-do-if-it-wont-install).
  Read its preflight and caveats first — it is not the
  default for a reason.
- A **GLIBC** error means the node OS is too old for that Positron version — use the other cluster.
- **Ignore** `navigator is now a global in nodejs` (`PendingMigrationError`) in the console. Logged
  at extension load, caught internally, unrelated.
- **Manual seed — macOS only as written** (and only if you must stay on NFS home). The URL is
  deterministic:
  `https://cdn.posit.co/positron/releases/reh/x86_64/positron-reh-linux-x64-<version>-<build>.tar.gz`
  extracted with `tar -xf ... --strip-components 1` into `~/.positron-server/bin/<commit>/` (or
  the optional `/tmp` path, if you adopted it). Take `<version>`, `<build>` and `<commit>`
  from `positronVersion`, `positronBuildNumber` and `commit` in the **local** Positron's
  `product.json` — on macOS that is
  `/Applications/Positron.app/Contents/Resources/app/product.json`. **That path is macOS-specific.**
  On Linux or WSL the same three fields live in the `product.json` of that platform's Positron
  installation, but its location has **not been verified here** — locate it yourself rather than
  assuming this path works unchanged. Run the extract as a background job so a stray Ctrl-C cannot
  kill it; in the one session measured it took 20–40 minutes with no output, which is an
  observation rather than an expected duration for every node.
- **Old server builds accumulate under `~/.positron-server/bin/` and nothing removes them**, which
  matters because home is quota-limited on both bytes and file count. (Under the optional `/tmp`
  route they instead consume that node's local disk until `/tmp` is cleaned.) Reclaiming the space
  is a deliberate cleanup task, not part of this setup: **close
  every remote session first, then confirm which commit is live** before deleting anything.
  Deleting "all old versions" blindly is how you pull the server out from under **another Positron
  window still connected under your own account** — the install tree is per-user, so the session
  you break is your own, on any node still running one.
- Inspect `~/.positron-server.trash` as well as the live server tree when diagnosing quota
  pressure. Bytes and file counts both matter. Use `du --inodes -sh` where supported,
  alongside `du -sh` and `getquota`. Old/superseded names do not establish safe removal.
- Adopting `/tmp` does not establish that the shared-home server tree is unused. Keep it
  when another window/node or fallback uses it. `pgrep -u "$USER" -af positron-server`
  checks only your processes on the current node. Cleanup is a separate exact-path task
  after checking all relevant sessions, nodes and retained/fallback uses. Deleting the NFS
  tree makes a future fallback pay a fresh installation. Setup itself removes no server files.

### The alias hangs, or a reconnect doesn't recover (Tier 2)
A stale half-open master can hang after a drop. Keepalives may clear it. Check the exact
master and whether other clients depend on it before `ssh -O exit <cluster>.ycrc.yale.edu`,
then reauthenticate and verify the job. Do not remove wildcard control sockets or close
masters used by active sessions as a general recovery step.

### "Connection refused" / timeout to the compute node, or blank node
- Is the allocation still running? From the laptop: `ssh <cluster>.ycrc.yale.edu "squeue --me"`
  (bare `squeue --me` only from a shell already on the cluster). Did it hit walltime? Re-run the
  alias.
- Blank node from squeue → the job is PENDING (wait) or the name doesn't match
  (alias `--job-name` ↔ config `-n`/`connect-compute-node.sh` argument).

### `remote.SSH.showLoginTerminal` setting doesn't exist
Positron uses **open-remote-ssh**, which doesn't expose it. Use **Output → "Remote - SSH"** for
the connection log instead.

### Connection works in a terminal but not in Positron
Check the installed transport, effective target and connection log. For the multiplexed
recipes here, confirm a live authenticated master. For native transport, first establish
that the route requires no interactive prompt, including host-key confirmation. A terminal
success does not establish that the GUI used the same SSH executable or configuration.

### Claude's bundled runtime and process wrapper

The [Claude VS Code extension](https://code.claude.com/docs/en/vs-code) bundles its own Claude
binary. Its `claudeCode.claudeProcessWrapper` executable receives that binary path as an
argument when present. It is an executable path, not a shell command. Pointing it directly
at the YCRC `claude` launcher would pass the bundled path as a spurious argument.
An adapter needs a focused remote-editor compatibility test and review of any changed
access boundary. No module-backed extension pass is established here. Do not rename or
replace a binary to evade site controls. Until verified, label the panel/module combination
untested and offer the supported terminal route instead.

### Git operations fail on the compute node
Cluster login, the coding-agent account and Git authentication are separate. First inspect
the Git remote and the project's approved authentication method. If it does not need
remote Git access, leave this alone. If it does, use the shared
[Git authentication choices](agent-workflows.md#git-authentication-when-the-project-needs-it),
including their scope and risks. Preserve an existing approved route. If that route uses
forwarding, inspect `ssh-add -l` on the node and the exact target's settings. Positron's
native transport does not support forwarding into the extension host. Do not copy private
keys or enable blanket forwarding as a repair.

### `tmux ls` errors *inside* the session shell (Tier 2)
Expected — `$TMUX` points at the login node's socket, not visible from the compute node. List
sessions with `bouchet-ls` from your laptop (it runs `tmux ls` on the login node). Remember that
it only sees the login node *that* connection reached — an empty listing does not mean the
allocation is gone; check `ssh <cluster>.ycrc.yale.edu "squeue --me"`.

### An extension breaks right after a fresh connection — reload the webview before you touch versions

An "Oops" panel with a `React.lazy`/`Lazy` frame can indicate a failed webview asset load.
That signature alone does not establish the cause or a version regression. The laptop
renderer fetches remote assets, so cluster logs can show a healthy backend while the panel
fails to load.

1. Try **Developer: Reload Window**, then **Developer: Reload Webviews** if available.
2. Save other work, then fully quit and reopen the IDE (⌘Q on macOS).
3. If it persists, use **Developer: Open Webview Developer Tools** where supported to inspect
   the failing Network request with the extension's logs. Confirm the host, account and
   actual server path/version before inspecting your own installation.
4. Preserve relevant logs and verify installation completeness against the intended release
   before blaming its version. If a reinstall is warranted, try the same verified release
   first through the client's supported route. Reinstalling or downgrading can change asset
   URLs and invalidate caches, so rollback success alone does not establish version causation.
   Treat a version pin as temporary and record its reason.

## X11 forwarding is optional for graphical programs

Terminals, Codex Desktop and Positron / VS Code Remote-SSH do not need X11 to
connect. Keep ordinary login and compute-proxy connections at `ForwardX11 no`
and `ForwardX11Trusted no`, as in the connection templates. X11 forwards a remote
program's graphical window to your laptop; it is separate from SSH authentication,
the allocation and the IDE's own interface.

For an existing setup, inspect the **exact invocation target**, including FQDNs
used by shell aliases and the login target inside each ProxyCommand. An SSH alias
and a direct FQDN can receive different settings. From the laptop:

```bash
ssh -G EXACT_TARGET | awk '$1 ~ /^forwardx11/ {print}'
ssh -G -x EXACT_TARGET | awk '$1 ~ /^forwardx11/ {print}'
ssh -x EXACT_TARGET hostname -f
```

`ssh -G` shows effective configuration; it does not execute a proxy or check the
inner hop. The one-command `-x` override disables X11 for an ordinary terminal
connection without editing configuration. A shell alias can use that same narrow
override, but a Desktop/IDE connection uses its SSH target's configuration instead.
Place exact matching `Host` settings **before** broader defaults: OpenSSH uses
the first obtained value, and command-line options take precedence. Preserve
working keys, proxies, multiplexing and keepalives. See
[OpenSSH's configuration rules](https://man.openbsd.org/ssh_config).

For a **deliberate graphical session**, start XQuartz on macOS and use a separate
connection so the ordinary master need not be interrupted. For example:

```bash
# From the laptop; replace the target with the selected cluster/login account.
ssh -S none -X -o ForwardX11Trusted=no <netid>@mccleary.ycrc.yale.edu
```

`-X` requests untrusted forwarding. [YCRC's GUI route](https://docs.ycrc.yale.edu/clusters-at-yale/access/x11/)
uses explicit `ssh -Y`; that enables trusted forwarding, giving remote graphical
clients full access to the local X display. Use it only for a graphical workflow
whose remote programs you trust, never as a global fix for a warning. Follow the
site's `xclock` check and approved `salloc --x11` route when compute-node graphics
are needed. This graphical route is documented here, not a report of an XQuartz test.

---

## The Positron remote server — and what to do if it won't install

Earlier measured Positron builds installed a **per-commit** remote server (~600 MB download;
~1.6 GB and **50,000 files** extracted) into `$HOME/.positron-server/bin/<commit>/`. A different build can therefore need another
complete server installation. Check the selected version and quotas.

On YCRC's NFS home that install is slow: the cost is per-file metadata round-trips rather than
bytes, and Positron can time out before the extract finishes. In the previously inspected installer (exact bundled extension version not retained here),
the generated script gave the server only **2.5 seconds** (five × `sleep 0.5`) to log
`Extension host agent listening on`, which a cold NFS start can also miss.

**NFS home is the supported default, although it may be slow or time out.** Reconnecting a few
times usually gets you there, and once a commit is installed it is reused until the next Positron
update. **If your install succeeds, you are done — skip the rest of this section.**

<details>
<summary><b>Optional · advanced · Bouchet-only — move the server to node-local <code>/tmp</code> after repeated install failures</b></summary>

This is a **workaround for repeated NFS install failures on Bouchet**, not part of the normal
setup. Do not adopt it pre-emptively, and do not hand it to someone whose install is merely slow.

**Bouchet only; optional and not independently student-tested.** NFS extraction/startup
metadata traffic can dominate installation time. Inspect the actual node's filesystem,
space and mount type before relying on local temporary storage. McCleary and Misha were
not checked for this route.

Node-local `/tmp` is not durable. A fresh allocation can land on a different node without
its previous server or extensions. Reinstalling is routine on a new node. Set the chosen
`defaultExtensions` alongside `serverInstallPath`, or install your extensions manually.

#### 1. Give it its own SSH target — never change `bouchet-work`

Keep the ordinary connection on NFS. For this optional route, review a separate target such
as `bouchet-work-tmp` that reaches the same verified job/node. Copy the actual key and lookup
settings. Both new examples below leave forwarding off. If the existing trusted target has
a separately approved choice, preserve it consistently rather than granting or removing
access during this workaround. Preserve existing saved connections; these are new-target examples:

```sshconfig
# Tier 1 form — use the same checked lookup as bouchet-work
Host bouchet-work-tmp
    User <netid>
    IdentityFile PATH_TO_YOUR_EXISTING_KEY
    AddKeysToAgent yes
    UseKeychain yes                 # macOS only
    ProxyCommand ssh bouchet.ycrc.yale.edu "bash -lc 'set -f; nodes=\$(squeue -u <netid> -n bouchet-work -t RUNNING -h -o %%N) || exit 1; set -- \$nodes; test \$# = 1 && exec nc \$1 22'"
    ForwardAgent no                 # preserve a separately approved forwarding choice
    ForwardX11 no
    ForwardX11Trusted no
    ServerAliveInterval 60
    ServerAliveCountMax 5
```

```sshconfig
# Tier 2 form — same helper-script ProxyCommand as bouchet-work
# Copy the ordinary alias's resolved key and compute options onto this exact target.
Host bouchet-work-tmp
    User <netid>
    IdentityFile PATH_TO_YOUR_EXISTING_KEY
    AddKeysToAgent yes
    UseKeychain yes                 # macOS only
    ForwardAgent no                 # preserve a separately approved forwarding choice
    ForwardX11 no
    ForwardX11Trusted no
    ServerAliveInterval 60
    ServerAliveCountMax 5
    ProxyCommand ssh bouchet.ycrc.yale.edu "bash -lc '~/bin/connect-compute-node.sh bouchet-work'"
```

Use whichever matches your working connection, preserving its resolved key and forwarding choices. Both point at the same `bouchet-work` job — the only
difference is which `serverInstallPath` Positron applies.

#### 2. Map the setting to that exact target only

In Positron's **user** `settings.json`:

```json
"remoteSSH.serverInstallPath": {
    "bouchet-work-tmp": "/tmp/$USER/positron-server"
}
```

**Use the exact host name as the key.** A wildcard such as `bouchet-*` would also send
ordinary `bouchet-work` and future Bouchet targets to an unchecked `/tmp` path.

`$USER` is expanded **on the node**, not by Positron: the extension writes the configured value
into a shell script (`SERVER_DATA_DIR="…"`, then `mkdir -p $SERVER_DIR`) run through `bash -c`, so
the remote shell resolves it. That `mkdir -p` uses **whatever umask the node's login shell has**
and does not `chmod` — which is why the preflight below has to create and lock the directory down
first. *(This describes a previously inspected `open-remote-ssh` bundle whose exact version was
not retained here. Recheck the installed build before relying on these internals. If the
setting does not resolve to the guarded path, use the ordinary NFS connection.)*

#### 3. Run the preflight on every newly allocated node, before connecting

`/tmp` is world-writable and **per compute node**, so a fresh allocation means a fresh check.

**Getting onto the right shell matters more than it looks.** The alias/tmux terminal may leave
you on a **login node** rather than the compute node (this guide says so elsewhere), and every
login node has its own `/tmp`. Running the preflight there would check and lock down the wrong
machine while telling you everything is fine. Use this sequence, minding which terminal each
command belongs in:

**Laptop terminal A** — leave the allocation alias / ControlMaster running. Don't close it.

**Laptop terminal B** — open a second terminal and connect to the compute node:

```bash
ssh bouchet-work          # rides the existing master; no second Duo
```

**Now in that compute-node shell** (terminal B, after the `ssh` above) run both of these bare —
they are cluster-side commands and need no `ssh` wrapper here:

```bash
hostname -s
squeue --me -n bouchet-work -o '%i %T %R'
```

**Confirm the `hostname -s` output is the node listed for the RUNNING `bouchet-work` job.**
Only if they positively match, run the preflight **in this same shell**.

**Do not run the preflight if you cannot make that match** — the job is still PENDING (no node
yet), `hostname -s` shows a login node, or the names don't line up. If it is PENDING, wait for
RUNNING and start this sequence again; otherwise connect through ordinary `bouchet-work` and
stay on NFS for this session.

The preflight itself is fail-closed:

```bash
#!/usr/bin/env bash
# Preflight for /tmp/$USER/positron-server. Run ON THE NEWLY ALLOCATED BOUCHET NODE.
set -u
me=$(id -un); parent="/tmp/$me"; dir="$parent/positron-server"

# 1. Pre-check what already exists — never write through a symlink or another user's directory.
for p in "$parent" "$dir"; do
  if [ -L "$p" ]; then echo "REFUSE: $p is a symlink"; exit 1; fi
  if [ -e "$p" ]; then
    if [ ! -d "$p" ]; then echo "REFUSE: $p exists and is not a directory"; exit 1; fi
    if [ ! -O "$p" ]; then echo "REFUSE: $p is not owned by $me"; exit 1; fi
  fi
done

# 2. Create what's missing, privately.
( umask 077 && mkdir -p "$dir" ) || { echo "REFUSE: cannot create $dir"; exit 1; }

# 3. Enforce mode 700, then VERIFY — never trust the chmod silently.
chmod 700 "$parent" "$dir" || { echo "REFUSE: cannot set mode 700 on $parent / $dir"; exit 1; }
for p in "$parent" "$dir"; do
  if [ -L "$p" ]; then echo "REFUSE: $p became a symlink"; exit 1; fi
  mode=$(stat -c '%a' "$p")  || { echo "REFUSE: cannot stat $p"; exit 1; }
  owner=$(stat -c '%U' "$p") || { echo "REFUSE: cannot stat $p"; exit 1; }
  if [ "$mode" != "700" ] || [ "$owner" != "$me" ]; then
    echo "REFUSE: $p is mode $mode owned by $owner (want 700 $me)"; exit 1
  fi
done
echo "OK: $dir is private (mode 700, owner $me) — safe to connect bouchet-work-tmp"
```

- **`OK`** → connect Positron to **`bouchet-work-tmp`**.
- **Anything starting with `REFUSE`** → connect to ordinary **`bouchet-work`** and stay on NFS
  for this session. Do not work around the refusal; ask.

*(This is a preflight, not a security boundary: it establishes that the directory is yours and
private at the moment it runs. It does not defend against someone actively racing you on a shared
node.)*

After connecting, confirm on the node:

```bash
ls -ld /tmp/$USER /tmp/$USER/positron-server   # still 700 and yours?
ls /tmp/$USER/positron-server/bin              # the installed commit(s)
df -h /tmp; mount | grep ' /tmp '              # is this node's /tmp local, and how big
```

#### 4. Pin your own extensions with `defaultExtensions` — or reinstall them by hand on every node

A new node starts a fresh extension profile. Bundled/bootstrapped extensions reinstall,
while marketplace additions may need installation in the remote Extensions pane. The
optional setting below requests them automatically on a new server. Check each selected
extension's support and account requirements.

The fix is one setting, in Positron's **user** `settings.json`:

```json
"remoteSSH.defaultExtensions": [
    "anthropic.claude-code",
    "openai.chatgpt"
]
```

**Earlier implementation evidence** — the inspected `open-remote-ssh` bundle generated this
install script from `dist/extension.js`. Its exact version was not retained here, so verify
the installed build before relying on these internals. Each entry becomes an
`--install-extension` flag collected into `SERVER_INITIAL_EXTENSIONS`, which is passed on the
server launch line:

```bash
$SERVER_SCRIPT --start-server --host=127.0.0.1 $SERVER_LISTEN_FLAG $SERVER_INITIAL_EXTENSIONS \
  --connection-token-file $SERVER_TOKENFILE --server-data-dir $SERVER_DATA_DIR ...
```

That line sits inside `if [[ -z $SERVER_RUNNING_PROCESS ]]` — it runs **whenever no server is
already running**, not just on first download. A new node is exactly that case, so the extensions
install themselves before the window opens. Reconnecting to a node whose server is still alive
takes the `else` branch and skips it harmlessly.

Two things to know before you set it:

- **It is global, not per-host.** The description is *"installed automatically on all SSH hosts"* —
  unlike `serverInstallPath`, it is a plain array with no host map. Every SSH target you use gets
  these extensions. For Claude Code and Codex that is usually what you want; do not use it as a
  place to park host-specific tooling.
- **It re-downloads from the marketplace each time**, so it needs the node to have outbound
  network. On Bouchet compute nodes it does.

> **Check that `serverInstallPath` matches the guarded path.** A value of
> `/tmp/positron-server` does not use the private `/tmp/$USER/positron-server` checked above.
> On the verified compute host, inspect only your own process command line with
> `pgrep -u "$USER" -af server-data-dir`. Match the actual server and node when several
> sessions appear. A private directory check for another path supplies no protection.

</details>

---

<details>
<summary>Optional kernel and agent continuation</summary>

### Kernel and agent continuation

Positron ends R/Python sessions when the application closes by default. Its
`kernelSupervisor.shutdownTimeout` setting can allow them to continue; restart Positron
for a change to take effect. A reopened workspace can reconnect to surviving kernels.
This cannot preserve kernels after allocation expiry or cancellation. A CLI agent or an
extension has its own continuation/resume behavior; test that separately. See
[Positron Remote SSH](https://positron.posit.co/remote-ssh.html#long-running-sessions).

---

</details>

## How ControlMaster works here (why one Duo is enough)

`ControlMaster auto` makes the first connection to a host a "master"; later connections reuse
its socket (`ControlPath`) without re-authenticating.

- **Tier 1:** your allocation alias (`ssh <cluster> -t "salloc …"`) keeps an authenticated
  connection open for the whole allocation — so it *is* the master. Positron's ProxyCommand
  finds that socket and reuses it, skipping Duo. Close the terminal and you lose both the master
  and the allocation.
- **Tier 2:** `ControlPersist` makes the master a **separate background process** that outlives
  the foreground ssh, so the allocation (held by tmux) and the master are independent. A
  reconnect re-establishes the master with one Duo; the allocation was never at risk.
- **Implicit node pinning:** reused connections ride the master's existing TCP session rather
  than re-resolving DNS, so they all stick to whichever login node the master first landed on —
  no need to address an individual login node by name. After the master dies and `ControlPersist`
  expires, a fresh connection may land on the other login node; `hold-allocation.sh`'s cluster-wide
  `squeue` guard stops that from submitting a second job (it is a reconnect guard, not an atomic
  lock — see [return to the original terminal](#return-to-the-original-terminal-on-either-login-node)).
- **`ControlPath` must be consistent** so the alias and the Positron ProxyCommand resolve to the
  *same* socket. Keep the full path under ~104 chars (a macOS unix-socket limit). If you hit that
  limit, `ControlPath ~/.ssh/cm-%C` is the short form — `%C` is a hash of
  connection/host/port/user, so it stays a fixed length. **Change it only if you re-verify the
  whole flow afterwards**: the alias and the ProxyCommand must still produce the *same* socket, and
  the `ssh -O check` / `ssh -O exit` commands elsewhere in this guide assume the `%r@%h:%p` form.
