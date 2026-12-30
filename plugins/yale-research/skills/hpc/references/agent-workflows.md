# Choose and connect an HPC agent workflow

This guide helps choose an interface for work on YCRC clusters. Start with the user's
workload and working setup, then compare the one or two routes that fit. Keep the project
on its agreed persistent storage; changing compute nodes need not move the repository.
Project location, command-execution host, inference provider and interface are four separate
choices. An allocation and a sandboxed module can be parts of the same route.

Read [setup validation](setup-validation.md) for the check procedure and dated
route/client/OS/version results. Documented support and a prior test have different limits.
Check current site guidance before configuring a client. Preserve existing keys, aliases,
allocation names, project paths and provider preferences. Account sign-in, MFA and key
passphrases remain the user's actions. Present configuration changes before installing them.

## Before opening project content

Even when the user arrives through a client guide, first confirm their access to the
intended files and the data's risk class. Check that both the cluster and selected
model service/account are approved for those data before reading or sending content.
Reuse a settled project decision. If unclear, resolve it with the user or YCRC first.
A synthetic connection check can proceed without project data.
Check [Yale’s current commercial coding-agent policy](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/#data-classification).
An approval for a specific managed service does not extend to a personal subscription.

## Choose by the work

For a first visit, start with [the project questions](project-setup.md#first-visit).
For [a returning user](project-setup.md#coming-back), reuse the project's settled choices
and check only what is missing or changed. A person can use different routes for different
projects. Infer the preferred interface from the conversation and existing setup. If it is
unclear, offer concrete options and help the user decide. Then explain one or two routes
within that preference, with their useful features and limitations.

- **Mostly local work, occasional cluster jobs:** keep the project and current agent local.
  A Desktop app, editor extension or terminal agent can use short SSH calls to help stage,
  submit and check a Slurm job. Use [the local project recipe](local-ssh.md).
- **Regular cluster work or cluster-resident data:** normally keep files in persistent
  cluster project storage and run tools in a suitable allocation. For a preferred Desktop
  app, explain its SSH project. For an editor, compare the supported terminal or extension
  route. For browser access, offer help inspecting jobs/files or a full Remote Desktop.
  Neither changing interfaces nor replacing a node requires moving the project.
- **Work that must continue with the laptop closed:** use Slurm batch jobs for calculations.
  A compute-node CLI retained in tmux can also keep an agent process running. Explain that
  option if the agent itself needs to continue. Preserve the user's preferred interface
  for attended work and explain its actual disconnect limits.

Compare existing account access, available tools, model/data policy and setup burden within
the chosen interface. Keep a working Claude or Codex setup when it fits. Phone access and
control of several computers depend on the particular client and must be verified.

| Route | Useful when | Main tradeoff or check |
|---|---|---|
| **Codex Desktop or Claude Desktop Code SSH** | A local GUI for managing local/remote projects and chats side by side | Test each product's remote runtime and any phone-control mode. Disconnect behavior and permissions differ; neither automatically uses the YCRC module. |
| **VS Code / Positron with an agent extension** | The user prefers an editor with code, Git, terminals and project inspection together; Positron adds R/Python data and plot tools | Verify the particular extension, remote host and session controls. Editor features do not imply the same multi-agent support in every extension or in both editors. |
| **Compute-node CLI with tmux** | Sustained cluster work independent of an open laptop; direct use of the YCRC Claude module | More terminal setup and session management. The allocation, agent process and authentication must all remain usable. YCRC-hosted models and commercial Claude use separate modules/accounts. |
| **OOD Open WebUI** | Browser help with cluster questions, job/file inspection and light Python analysis | Its built-in tools inspect; Code Interpreter writes to a designated output directory. It is not the repository-editing/submitting route. |
| **OOD editor, Remote Desktop or compute terminal** | The user wants a browser-accessible working environment | An Interactive App has allocated resources; portal Shell Access alone does not prove a compute allocation. Check the host before starting an agent. |
| **Laptop coordinator over SSH** | The project is mostly local with occasional cluster jobs | The local agent makes bounded remote status, file and submission calls; heavy work runs in jobs. Track which files live on each machine and when SSH/MFA expires. |

For an unsure beginner, explain the relevant account, tool, data-sharing and setup tradeoffs
before recommending a provider. Keep an existing working client when it fits. A documented
but untested option can be an explicit trial with a tested fallback; do not present it as
established workshop setup.

Open [the matching connection guide](#use-the-selected-route) once the user chooses.

## Configure the chosen route and practice using it

Before changing anything, explain the setup using the user's actual choices: where the
project files stay, where commands will run, which model/account receives prompts, and which
app controls the work. For remote work, explain that SSH carries the connection to another
computer, while a Slurm allocation reserves CPU/memory on a compute node for a limited time.
Neither moves the project or selects the model.

Use the relevant route below and its linked client guide to help carry out the approved
configuration, not just supply a list of instructions. Inspect and reuse working settings;
preview necessary changes and rollback before applying them. The user completes account
sign-in, MFA and key-passphrase prompts. Keep live changes within the agreed scope.

Verify the chosen client with [setup validation](setup-validation.md), including its actual
file/tool operations and any promised reconnect behavior. A terminal check does not validate
an extension or Desktop session. If a check cannot run or fails, explain what remains
unverified and offer a tested fallback when available; do not call the setup complete.

Offer short personalized plain-text instructions the user can reach while disconnected.
Ask where they want them, suggesting **Desktop/Connecting to Bouchet.txt**, or an existing
local note. Do not create a file automatically. Once they choose, use their actual client,
account type, login target, stable compute alias, project path, holder's login host, job name
and tmux name. Include how to check the current job ID, rather than treating an old ID as
permanent. Omit passwords, tokens, private keys and other secrets. A chat answer is enough
if they do not want a file.

Cover the actions they will need:

- **Start:** open the project and client; authenticate and obtain or reuse a suitable allocation
  when compute is needed.
- **Reopen:** select the intended saved chat or terminal session and confirm its project and
  execution host; reopening history does not prove the agent kept working.
- **Reconnect:** restore any required VPN/tunnel, reconnect the app or attach to the retained
  terminal, then check the job and host before running tools.
- **Replace an ended allocation:** obtain a suitable new allocation. Let a supported lookup
  find its verified node, or update the manual tunnel and its node-key identity. Reuse the
  saved app connection and persistent folder, then select the original conversation through
  the client's supported history or resume control.
- **Finish:** save and review the work, then choose whether to detach and retain the session
  or end it. Include a prompt such as “Check my Bouchet reservation and release only its
  exact job ID if no chat, process or other work still needs it.” Verify the owner, state
  and dependencies before releasing it. Closing an app or tunnel does not release compute.

## Establish access and the actual execution host

[Confirm access and data suitability](#before-opening-project-content) before project reads.
Reuse working SSH. Connect to Yale VPN first when off campus. Check the selected account,
cluster, canonical project path and current allocation. In the actual app panel or shell
that will execute tools, inspect `hostname -f`, `id -un`, `pwd -P` and the corresponding
running Slurm job. A holding
shell can be on a login host while a separate alias reaches compute. **Never start a coding
agent or its remote server on a login node.**
Read the [partition reference](partitions.md) for current limits and the selected workload's
policy; YCRC's CLI `agent` route and VS Code's development-partition rule are distinct.

[Open OnDemand](https://docs.ycrc.yale.edu/clusters-at-yale/access/ood/) uses NetID/CAS and Duo,
with Yale VPN off campus. Its Interactive Apps request scheduled resources. A browser Remote
Desktop supplies a compute-node desktop; its terminal still needs the chosen CLI/module setup.
Ordinary SSH, app authentication and model-provider login are separate checks.

For browser access, follow [browser assistance or Remote Desktop](browser-workspace.md).
Skip laptop SSH keys, tunnels and helper installation. If an OOD editor or compute-shell
link fails, the Remote Desktop terminal is the demonstrated fallback. Its reconnect remedy
and limits belong in that guide, with dated outcomes in [validation](setup-validation.md).

### Mac first connection

Reuse the existing terminal, Desktop app or editor connection. If SSH is missing, follow
[Yale's SSH access instructions](https://docs.ycrc.yale.edu/clusters-at-yale/access/ssh/).
The user registers/unlocks their own key and answers Duo. For a local agent making repeated
short calls, follow the reuse steps below. For remote Desktop/editor work, then choose the
[regular helper setup or manual route](#basic-and-persistent-use), verify compute, and use
the [client guide](#use-the-selected-route). A working terminal does not prove the app uses
that SSH executable, configuration or authenticated connection.

### Reuse a Duo-authenticated connection

On macOS/Linux, [Yale documents connection reuse](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#example-ssh-config).
It lets short calls share an authenticated login connection while it remains usable.
This needs no compute holder for a local coordinator.

1. Inspect the selected login target's existing settings. If reuse is missing and wanted,
   preview only that target's change and rollback. For a new Bouchet login entry, the
   relevant settings are below. Replace `NETID`, keep any existing identity choice and
   put the exact entry before broader defaults. Use a private `~/.ssh` directory. If
   a client guard protects this file, the user applies the reviewed edit themselves.

   ```sshconfig
   Host bouchet.ycrc.yale.edu
       User NETID
       ControlMaster auto
       ControlPath ~/.ssh/cm-%C
       ControlPersist 30m
   ```

2. The user opens `ssh NETID@bouchet.ycrc.yale.edu` in their own terminal, verifies
   any first-use server fingerprint through a trusted Yale source, and answers Duo.
   Leave this terminal open while establishing reuse. Use their existing login target
   instead if it is already configured.
3. From the agent's actual execution environment, with the same SSH executable,
   account, target, configuration and control socket, run
   `ssh -O check NETID@bouchet.ycrc.yale.edu`. Then try the harmless command
   `ssh -o BatchMode=yes NETID@bouchet.ycrc.yale.edu hostname -f` and inspect its raw
   output. The control check should report a running master, and the call should reach
   the expected login host without a fresh prompt. This checks SSH, not project access
   or a remote app. If the agent cannot reach that socket, reuse is unverified there.
4. A stale/missing connection or changed client can require new Duo. Stop failed calls
   and have the user reopen the attended login. Do not send repeated pushes, remove MFA
   or promise a fixed number of approvals. `ControlPersist` is a limited idle allowance,
   not a lease on authentication. A key agent remembers a key passphrase, not Duo.

The [OpenSSH control options](https://man.openbsd.org/ssh_config#ControlMaster) describe
this mechanism. Preserve an intentional working configuration and check the selected
client rather than imposing this block on every application.

### Windows first connection

**Native desktop and editor SSH is provisional.** A student reported success with
[Codex Desktop through a PowerShell tunnel](codex-desktop-ssh.md#earlier-user-reported-native-windows-route-to-bouchet).
Our Windows 10 test reached SSH authentication without a usable key. The local coding
exercise passed. Remote app editing and Slurm submission still need an end-to-end check.

1. Ask whether the student can already reach Bouchet from this PC. Keep a working setup.
   To start without Windows SSH, offer [Remote Desktop in a browser](#browser-remote-desktop).
2. For a native app, first verify an interactive login in PowerShell with the student's
   own key and Duo. If this fails, [identify the failing step](setup-validation.md)
   before changing settings. Use [Yale's first-login instructions](https://docs.ycrc.yale.edu/clusters-at-yale/access/ssh/)
   when a key still needs to be registered. The [earlier Windows troubleshooting](codex-desktop-ssh.md#troubleshooting-from-the-earlier-windows-report)
   records the specific encrypted-transport failure without making its remedy a default.
3. Reserve or reuse a suitable allocation. In PowerShell, connect to its compute
   node through the selected [manual tunnel](#connect-an-app-through-an-authenticated-tunnel)
   or supported helper route. Inspect raw `hostname -f` output. Then ask the **app itself**
   to run the host and project-path checks. If the app cannot show Duo, try the tunnel below.
   If it cannot unlock a key, check which SSH client and key agent it uses. Keep
   passphrase entry with the student. Test the chosen route with disposable files
   before calling that particular app ready. For regular use, combine a retained
   reservation with verified node lookup where this client supports it.

For native Windows OpenSSH, group approved inspection, submission and status work into
fewer attended connections. The user signs in and runs the reviewed command block when
the agent cannot display the challenge. Do not assume a second native Windows call shares
the first login. Its key-agent cache does not satisfy Duo.

**WSL is optional.** It can provide Linux connection reuse for work actually using its
SSH client and socket. A Windows app launched from WSL may still use Windows SSH. Verify
the chosen client before claiming reuse. Keep native Windows and browser checks provisional
where [validation](setup-validation.md) has no passing result.

### Connect an app through an authenticated tunnel

Use this for first trials, occasional use or fallback, including when a client cannot handle
login-hop MFA. For regular use, see [the retained reservation and lookup route](#basic-and-persistent-use).
[YCRC's tunnel guide](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#ssh-tunneling-for-local-applications)
documents the approach on macOS; native Windows and each GUI still need their own trial.

1. On the cluster, check for a suitable running or pending reservation before requesting
   another. Resolve a failed or ambiguous queue lookup first. Keep the selected holder open
   and record its login host, job ID and allocated compute hostname. Check it is RUNNING.
   Through an already trusted cluster login and the [terminal guide's allocated-compute steps](compute-terminal.md),
   verify the actual node against that job. On that node run
   `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` and retain its public fingerprint
   for comparison. Use the matching public key type if SSH presents another type.
   Do this before trusting a new tunnel endpoint. If no trusted route or Yale-provided
   fingerprint is available, stop. `ssh-keyscan` alone does not authenticate a server.
2. On the laptop, choose an unused local port and authenticate the login-hop tunnel. This
   example uses 2222; replace `COMPUTE_NODE` and `NETID` with the checked values:

   ```sh
   ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:2222:COMPUTE_NODE:22 NETID@bouchet.ycrc.yale.edu
   ```

   Answer Duo yourself and leave that terminal open. Failure to establish the forward is a
   failed connection, not a usable background tunnel.
3. Reuse the project's working alias. For a new connection, choose one stable, friendly
   name from the start, such as `bouchet-work`, and preview its SSH configuration.
   Preserve other entries. The following form uses the compute node's host-key identity:

   ```sshconfig
   Host bouchet-work
       HostName 127.0.0.1
       Port 2222
       User NETID
       IdentityFile PATH_TO_YOUR_EXISTING_KEY
       IdentitiesOnly yes
       HostKeyAlias COMPUTE_NODE
   ```

   Use the real node name for `HostKeyAlias`, so its key is checked as that compute node.
   Verify the expected fingerprint before accepting a new key; never disable verification
   to clear a warning. First run `ssh bouchet-work` in a terminal and confirm the
   host/account/path. Then save or select that connection in the application. A
   noninteractive client also needs its key passphrase handled by a compatible local ssh-agent.
4. After an allocation change, update only the reviewed tunnel destination and node-key
   identity, recheck the job, then reopen the saved app connection and same persistent
   project. Do not add each physical node as a new app connection or account. Use a
   disposable alias/project for continuity tests and preserve active aliases and chats.

The Windows Codex guide also describes a dedicated known-hosts file for `[localhost]:2222`.
That is a separate host-key arrangement from `HostKeyAlias COMPUTE_NODE` above. Preserve a
working arrangement and follow its own verification/replacement steps. Do not apply the
localhost key-replacement recipe to a node-named key, or delete keys merely to silence a warning.

On native Windows, start with PowerShell/OpenSSH and `%USERPROFILE%\.ssh\config`.
[YCRC's Windows ssh-agent steps](https://docs.ycrc.yale.edu/clusters-at-yale/access/advanced-config/#ssh-agent-on-windows)
cache a key passphrase; they do not satisfy Duo. Some clients can display MFA directly.
For macOS/Linux login reuse follow [the steps above](#reuse-a-duo-authenticated-connection).
Use WSL only by preference, and verify whether the chosen application actually uses it.

### Git authentication when the project needs it

Skip this when the user does not need remote Git access. Cluster SSH and Git-host
authentication are separate. For an existing repository, inspect its remote and reuse the
project's approved credential method without displaying credentials. If it fails, explain
the failing hop and agree a scoped remedy. Do not enable SSH agent forwarding as a setup
default. An approved forwarding choice must match the exact trusted target and the chosen
client. If a protected configuration needs changing, have the user apply the reviewed edit.

When the user needs a new method, first consider keeping Git operations on the laptop.
If remote Git is necessary, discuss an approved, narrowly scoped Git credential or
a separate cluster key registered with the Git host. That key stays on the cluster
and needs protection and a revocation plan. Never copy a laptop private key there.
[Agent forwarding](https://man.openbsd.org/ssh_config#ForwardAgent) can instead let the
remote host request signatures from a local agent while connected. A process with access
to the forwarded socket could use that authority too. It depends on the connection and
client and is unsuitable for a job that must authenticate after disconnect. Explain the
choice and obtain approval before adding access. The user completes registration and login.

### Basic and persistent use

Offer two ways to connect, preserving an intentional existing setup:

- **Regular use:** recommend a retained reservation in tmux plus automatic verified node
  lookup where the OS/client supports it. The existing [helper setup](connection-helpers.md)
  uses all three files for a fresh setup: `hold-allocation.sh` reserves compute,
  `connect-compute-node.sh` finds it, and `allocation-session.sh` returns to the holder on
  its recorded login host. Review their installation and callers together, including a
  laptop-only origin when needed. Keep one friendly alias, such as `bouchet-work`, from
  the start. Preserve existing names and compatible helper arrangements during migration.
- **Manual use:** the [authenticated tunnel](#connect-an-app-through-an-authenticated-tunnel)
  needs no installed helpers. Keep the holder and tunnel terminals open, record the
  reservation and node, and update the verified destination after expiry. Use this for
  first trials, occasional work or a preferred fallback.

Preserve an existing approved arrangement for the specific workload.
For ordinary Desktop/editor work without one, request the normal full eligible `devel` session duration
within current site caps, with CPU and memory sized for the actual simultaneous workload.
Do not make a tiny setup timeout force expiry during installation and sign-in. Check
[partition policy](partitions.md) for this user and route. A special personal arrangement
does not authorize another user's workload. Batch calculations use their own requests.

Before requesting compute, check for matching running and pending jobs. Reuse a suitable
running reservation, wait for a pending one and stop on failed, missing or ambiguous node
lookup. Only a successful check showing no matching active job supports requesting another.
Verify the job's owner, state, single assigned node and host key before opening the app.

If a manual reservation is held only by its SSH session, a disconnect can release it.
Browser and short local-coordinator jobs do not need this helper setup.

tmux keeps a terminal session running on its host after the screen disconnects. Detach means
leave it running; exiting the agent or allocation shell means end that part of the workflow.
SSH connection reuse means later connections share an already authenticated transport; it
reduces repeated login prompts, not the need for authentication. Neither is an indefinite lease.

A **batch job** is a script handed to Slurm with `sbatch`. After successful submission,
Slurm starts and manages it independently of the submitting terminal, so it can keep running
after SSH disconnects or the laptop closes. It still ends on completion, cancellation,
failure or its time limit. A batch allocation holder reserves the node; an agent launched
elsewhere needs its own surviving process. For an interactive CLI, keep both the allocation
holder and the agent shell in the retained tmux session as described in
[the terminal guide](compute-terminal.md).

Holding the allocation does not keep the laptop tunnel alive, extend Slurm walltime, renew
application credentials or prove that an agent process/kernel continues. Check the job and
node after reconnect. Distinguish reopening saved files/history, resuming a task, and an
agent continuing to execute while disconnected. Promise only the behavior actually tested.

Keep these names separate:

| Name | What it identifies |
|---|---|
| SSH alias, such as `bouchet-work` | A saved connection recipe used by a terminal or app; it can keep its name while the node changes. |
| Slurm job name and job ID | A label and the unique scheduler allocation; lookup helpers must agree on the label. |
| Allocated node | The actual computer Slurm assigned for a limited time. |
| Project path and application history | Persistent files and the app's own saved chats/tasks; neither a node name nor a Slurm label guarantees history continuity. |

Reuse the saved app connection or environment, stable alias and canonical project path,
then select the original chat and check its last exchange. These choices support a repeatable
return path. They do not promise automatic deduplication or determine the app's chat identity.
Several projects or intentionally distinct connections may be useful. Separate clusters
normally need separate authenticated connections.

## Use the selected route

### Browser assistance

Use [Open WebUI](browser-workspace.md#browser-assistance) to inspect jobs and files
and produce small outputs within the app's limits.

### Browser Remote Desktop

For [a desktop, editor or allocated terminal](browser-workspace.md#browser-remote-desktop),
open the matching Interactive App. Verify the host before launching tools.

### Compute-node CLI

Follow the [terminal guide](compute-terminal.md) for a basic or reconnectable reservation,
the `agent` partition, YCRC-hosted models and the commercial Claude module. A user with
a suitable allocation can [start at module selection](compute-terminal.md#launch-on-allocated-compute).

### Editors: terminal and extension are different

Offer these as normal alternatives when the user likes working in an editor. VS Code provides
code navigation, debugging, Git and extension tools; [Positron](https://positron.posit.co/)
adds integrated R/Python consoles, variables, tables and plots. A remote window keeps those
tools close to the cluster project while the GUI stays on the laptop.

Do not describe editors as universally limited to one agent or one project. Current
[VS Code Agents window documentation](https://code.visualstudio.com/docs/agents/run/agents-window)
describes multi-session work and an Agents window spanning projects. Support depends on the
integration: the [Codex extension is editor-only](https://code.visualstudio.com/docs/agents/run/agent-harnesses), while its separate Agent Host integration
is experimental. Choosing a model inside an integration does not switch to that provider's
native agent. Do not assume these newest VS Code features exist in the installed version,
in Positron, or in every extension. Compare the controls the user actually needs.

Use the [Positron/VS Code guide](editor-ssh-setup.md) for the selected transport and OS.
Verify the editor's server, terminal and kernels are on allocated compute. A module-launched
terminal agent follows that CLI route; it does not configure a graphical panel.

When returning to a Claude extension project, open the persistent folder and use **Session
history** to select the earlier exchange, checking its last message. A blank new chat is
not evidence that the old conversation is gone. See [validation](setup-validation.md#reconnection-and-continuity)
for the changed-node result and its scope limits.

An extension can bundle its own runtime. Loading a module in the editor's terminal does
not configure that graphical panel. Follow the [editor guide](editor-ssh-setup.md) for the
runtime and recovery details. Do not introduce an untested wrapper or replace a binary
to bypass controls. A terminal pass does not establish a graphical extension pass, and
one extension's success does not establish another's behavior.

For the Claude extension, `claudeCode.claudeProcessWrapper` is an executable path and
receives the bundled binary path as an argument. Pointing it directly at the YCRC
`claude` launcher passes that path as a spurious argument. No module-backed extension
pass is established here. Keep the verified terminal alternative available.

### Desktop remote runtimes

Desktop here means Codex Desktop or Claude Desktop's Code SSH interface. Each has its own
remote runtime and saved connection controls. Follow [Codex Desktop](codex-desktop-ssh.md)
for remote executable, account and app-server checks, or [Claude Desktop Code](claude-desktop-ssh.md)
for its SSH environment, helper and permission checks. Test the actual app, host, folder
and original chat. A tunnel or CLI pass alone does not establish an app-server pass.
Neither interface inherits the YCRC module's protection from a terminal module load.
See [validation](setup-validation.md) for the observed reconnect scope. Neither Desktop
app has the editor extension's changed-node proof. Preserve active sessions and avoid
competing Codex servers using the same shared runtime. Do not promise overnight work.

### Laptop coordinator

Use the [local project recipe](local-ssh.md) to help perform agreed staging, submission,
completion checks and approved retrieval. Keep the project and agent local. After Slurm
accepts a job, the calculation can continue with the laptop closed. The local agent cannot
keep working there while it is closed. A remote agent, interactive holder and tmux are
unnecessary for an ordinary batch submission.

## Size for the work that runs concurrently

Size resources independently of OS, interface and module choice. One chat is not one node
or one Slurm job. Bouchet's `agent` cap of 1 CPU/8G is **per job, not per chat**. Check
[partition limits and policy](partitions.md) for the selected workload before requesting it.
Multiple CLI processes can work in separate projects within an allocation, each launched
through its selected module. The module is not inherently a one-agent-per-node interface.
This does not establish capacity for ten busy agents.
Several waiting conversations may share a suitable allocation; simultaneous test runners,
language servers and R/Python kernels add real load.
Four light editing sessions ran concurrently in one Bouchet allocation in a November
2026 trial. This only establishes that light sessions can share an allocation.
That was light Claude CLI work on `day`, not a Desktop, editor or `agent`-partition capacity
test. It establishes no maximum concurrency. For four to six tasks that also start tests,
kernels or language servers, check combined CPU and peak memory during representative work
before choosing the next allocation.
Check aggregate CPU, memory and job limits as well as each job's cap. For ordinary
interactive `devel` work use the normal full eligible session duration. Size batch-job
time from that job's workload measurements. A student's Windows recipe using `agent`
is one allocation choice, not a Windows or Desktop requirement.

Use current partition caps and [resource feedback](../SKILL.md#resource-efficiency) to set the
next request. Missing measurements are unknown. Keep heavy analysis in separately sized jobs;
do not promise that a one-CPU/8G controller fits every multi-project workload.

## Keep the boundaries and evidence clear

Explain the selected client's file access. Use `security-setup` for requested protection
checks if it is available. Otherwise follow official client guidance within the agreed
scope. Ask before changing protections or making harmless read/write probes. Project
instructions can guide the agent, but they cannot reproduce Apptainer's
filesystem enforcement. Native client sandboxes/permissions may still protect a desktop or
extension route, but their effective read/write scope must be checked rather than inferred
from the selected project. Do not label those clients unprotected merely because they do not
use the module.

Model hosting, application permissions, container mounts, SSH authentication and Slurm execution
are separate. [YCRC's commercial-agent data policy](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/#data-classification),
checked December 14, 2026, permits low-risk data for personal/commercial agents. Planned
managed Enterprise permission for medium-risk data does not extend to personal accounts.
YCRC-hosted inference keeps model prompts local, but agent network/tool actions still need
appropriate scope. Confirm the selected cluster's approval separately.

The October 15, 2026 Claude module trial blocked direct access to an outside dummy file, but a
small `srun` step could read that same file: the container file boundary did not carry into the
Slurm step. Model-driven SSH was denied by the approval layer; a separate command probe stopped
at host-key verification. Neither established successful SSH authentication. The local-model
trial reported alias `ycrc-local`, not independently attested backend identity. These bounded
observations are dated evidence, not a current security audit or scientific-model qualification.

Use a disposable copy of the four files in `assets/setup-check/` and the
[validation record](setup-validation.md) for a tiny known-result task, intended file edit/check,
optional small Slurm action where supported and capacity permits, reconnect and promised
continuity. A holder already consumes resources and submitted-job allowance. Check aggregate
capacity before a separate practice submission; defer it when necessary and distinguish
pending, rejected and completed jobs. Never change partitions merely to evade a limit.
Test browser permissions as they are. Distinguish tested, failed, documented-only and unavailable routes, with a usable
fallback for any unresolved recommended combination.
