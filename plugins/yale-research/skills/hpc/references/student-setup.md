# Set up a student's HPC access

Help the researcher reach a working route for this project. Stop when the chosen
interface works and the researcher can return. Reuse installed tools. Do not require
a laptop SSH setup for browser work or an agent on the cluster for ordinary batch jobs.

## 1. Choose the route and inspect what already works

Before sharing project content, [check the cluster and provider](agent-workflows.md#before-opening-project-content).
Start with [this project's questions and options](project-setup.md#first-visit).
For [a returning user](project-setup.md#coming-back) resume only the missing steps.
Ask for missing details about workload, cluster, OS, preferred client, provider/account,
current access, concurrent tasks and how long work should continue unattended. Explain
project storage, execution host, model provider and interface separately. Keep a working
setup. Offer a desktop app or editor for attended projects, and a compute CLI in tmux
or a batch job for sustained work.

For occasional cluster jobs, keep the agent and project local and use
[bounded SSH operations](agent-workflows.md#laptop-coordinator). For regular cluster
work, use persistent project storage and a suitable compute allocation. The login
node handles access and scheduling. Do not run the agent there.

**Windows remote setup is provisional.** Offer [browser Remote Desktop](agent-workflows.md#browser-remote-desktop)
or start with [PowerShell login](agent-workflows.md#windows-first-connection). For a
browser-only route, complete account and network setup below, then follow the chosen
Open OnDemand app. Skip laptop SSH, key and proxy steps. For chat assistance only,
use [Open WebUI](agent-workflows.md#browser-assistance) within its tool limits.

Inspect only relevant existing aliases, SSH host entries, public-key filenames, client versions,
installed packages and instruction destinations. Do not read or print private keys, tokens or
credential files. Keep working configuration and personal choices. For an added cluster, scope
changes to that cluster and any explicitly needed shared prerequisite; do not reset other hosts.

Check current official guidance for the selected cluster and client before choosing commands:

- [YCRC access](https://docs.ycrc.yale.edu/clusters-at-yale/access/) and
  [SSH access](https://docs.ycrc.yale.edu/clusters-at-yale/access/ssh/).
- [Claude Code setup](https://code.claude.com/docs/en/setup) or
  [Codex CLI](https://learn.chatgpt.com/docs/codex/cli), for the selected runtime/interface.

Use [the editor guide](editor-ssh-setup.md) for its existing connection methods and helpers,
and [partitions](partitions.md) for site limits, checking their dates and stated evidence. Its
Bouchet route has historical use; McCleary and Windows/WSL examples are not live-tested there,
and Misha is unverified. AICR needs its own current access and execution guidance. Do not claim
these examples establish current support or apply Mac shell fragments to native Windows. Choose
the documented route for the actual OS/client; report a route awaiting verification plainly.

## 2. Establish account, network and normal login

1. If access is missing, guide the student through the current
   [account request](https://research.computing.yale.edu/account-request) and selected cluster's
   network/VPN requirements. Account application, institutional login and MFA are the student's
   actions. Pending approval holds that cluster's connection steps, not unrelated local setup.

**Browser only?** Continue directly to [Open OnDemand](browser-workspace.md), check the
chosen app and finish at [step 5](#5-verify-report-and-resume). Skip the SSH steps
below and the remote installation steps.

### When the selected route needs SSH

1. Reuse a suitable existing SSH key. Identify its exact **public** `.pub` file without exposing
   the private key. If a new key is needed, follow the current official instructions for the
   student's SSH implementation; explain the destination and passphrase choice before creation
   and never overwrite an existing key. Do not copy a private key to a cluster or another client.
2. For YCRC, direct the student to the [public-key uploader](https://sshkeys.ycrc.yale.edu/).
   Authentication and submission remain with the student. Follow the uploader's current campus/
   VPN and propagation guidance; a newly uploaded key may not be usable immediately. Verify
   access to each chosen cluster instead of assuming account membership or successful propagation.
3. Preview the exact local SSH-file change and any shell/editor change, naming the file and scope.
   Preserve existing entries and keep a rollback copy before approved edits. Reuse recognizable
   aliases such as `bouchet` and `mccleary`; when one already works, keep it. New entries target
   only the chosen login hostname/alias and use the student's own account and selected key.
   Do not add global wildcard settings or enable agent forwarding by default.
4. Have the student complete a normal interactive login, including Duo when required. Check the
   actual host and home with harmless commands such as `hostname`, `pwd` and `whoami`. Resolve a
   failed login before attempting an IDE proxy. Then check [connection reuse for this client](agent-workflows.md#reuse-a-duo-authenticated-connection).
   A successful login does not reserve compute.

**Occasional job from this computer?** After normal login, follow the
[local project recipe](local-ssh.md) to verify the remote copy and job, then go
to [step 5](#5-verify-report-and-resume). Skip remote app installation and reservation helpers.

## 3. Connect to an appropriate compute allocation

For an agent or app running on the cluster, follow [its connection guide](help.md).
Reuse a suitable reservation or check pending jobs before requesting another.
For recurring Desktop or editor use, offer a retained reservation and
[verified lookup](connection-helpers.md) when supported. A short attended connection
may suffice for a first trial. Keep any working alias, key and helper. Check the host
from the actual interface before running anything substantive. A holder can still be
on login. Never run a coding agent or remote server there.

## 4. Resolve project resources and client setup on that host

Confirm the selected cluster, account, environment and setup commands.
[Identify this project's working files, shared resources and retention arrangements](project-setup.md#decide-where-files-belong).
Ask about an institutional archive, group server, approved cloud storage, another
arrangement or an unknown policy. A NAS is optional. Verify the real paths, backup
and access with the group. Missing archive information need not block an isolated
setup check. Preserve data until custody is clear. Every transfer or local deletion
still needs its own exact approval. Keep credentials and endpoint details private.

Use [comparable job evidence](resource-learning.md) when available. Do not create a
new notebook or change the project's layout during setup.

Only when a client or plugin setup is needed on the selected host:

1. Inspect the chosen native client and dependencies actually needed by the selected
   route. Use official installation guidance for missing components and show the host, paths and
   proposed changes. The Core instruction helper and the coding exercise both use Python 3.
   On native Windows, you can edit the instructions manually after reviewing the changes
   as described in the release guide. Scientific environments
   remain the project's declared environments. Do not install an unrelated toolchain by default.
2. Confirm the intended model provider and have the student sign in through that client's native
   account flow on that host. A site-hosted model behind a Claude/Codex interface is a different
   service; do not silently substitute it for the student's chosen provider. Marketplace
   repository access is separate from model-account login. Never copy authentication state from
   the laptop, another client or another profile to make access work.
3. Follow the release guide's explicit native plugin installation route for the actual source,
   client and scope. Check its released catalog/manifest for the chosen package names. Reuse
   existing working installations; the laptop's plugins do not establish cluster installation.
4. If installed, use Plugin Management (`research-plugin-management`) there to review user-level
   `CLAUDE.md` or `AGENTS.md` changes when needed. Preserve personal instructions and never copy
   `~/.claude/` or `~/.codex/` wholesale.
   Verify whether cluster nodes share that home and installation; reuse it when they do rather
   than reinstalling on every allocated node. Another cluster/client can have separate state.

An integrated terminal provides that terminal client's route. Verify any editor extension or
desktop remote route separately, including where its agent runs and which instructions/plugins
it loads. Do not equate Claude Desktop Code, Cowork and chat, or assume CLI success covers them.

## 5. Verify, report and resume

Use the [disposable exercise and validation steps](setup-validation.md) for the
chosen interface. For a browser assistant, test inspection and output within
its capabilities. For a coding agent, verify the edit and tests. Offer the tiny job
only when useful and capacity allows. Check its actual result if submitted. Show the [reconnect and finish steps](agent-workflows.md#configure-the-chosen-route-and-practice-using-it).

Only for a new plugin installation, verify the versions, source, scope, instruction
destination and actual discovery in a fresh client session. Test a harmless help request.
For other routes report only the components that apply.
Label editor/platform/cluster combinations not actually exercised as unverified.

Return a short account of the working aliases and route, verified host/client/packages, relevant
project paths, and any pending approval/authentication/unsupported step with the next action.
Leave a short start, return and finish note in chat. Ask where to save a copy for offline use.
Offer `Connecting to Bouchet.txt` on the Desktop or their existing notes. Include recovery after
a dropped connection and how to check and release an unused reservation. Keep keys and codes out of it.
Resume by checking current state and helping with the next missing step.
Adding another cluster follows the same path without replacing working keys, blocks or installs.
