# Claude Desktop Code over SSH

Use this route to work on a selected cluster project from Claude Desktop's **Code**
tab. The project stays on persistent cluster storage, Claude Code runs on an allocated
compute node, and the laptop supplies the interface. Start from the project's workload
and preferred interface in [the shared workflow guide](agent-workflows.md). Preserve a
working Claude setup. Codex Desktop has its [own runtime and guide](codex-desktop-ssh.md).

Documentation checked **December 13, 2026**. A November Mac trial passed an edit, tests,
a Slurm job and chat reopening. It also wrote application memory outside the requested
test folder. Treat the selected folder as working scope and verify actual permissions.
Reopening on a different compute node and sustained disconnected execution remain untested here.
See [setup validation](setup-validation.md) for evidence categories and the small exercise.

<a id="set-up-the-selected-project"></a>

## First visit: set up the selected project

1. Confirm the cluster, account, canonical project path, Claude account and intended work.
   Reuse the existing project and compatible environment. Follow
   [YCRC's commercial-agent data rules](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/#data-classification)
   for that service and account. Keep authentication, MFA and private-key passphrases
   with the user. Before opening project content, confirm
   [the approved cluster and provider](agent-workflows.md#before-opening-project-content).
2. Check for a running or pending reservation before requesting another. Choose resources
   for the [work that will run together](agent-workflows.md#size-for-the-work-that-runs-concurrently)
   and record the exact job ID, compute node, remaining time and holder's login host.
   For regular use, pair a login-host tmux holder with
   [automatic node lookup](connection-helpers.md) where the client supports it. Choose one
   friendly alias from the start. Review the compatible wrapper, holder and connector
   together. Preserve old callers and working names. For a short first trial, occasional
   use or fallback, use [the manual authenticated tunnel](agent-workflows.md#connect-an-app-through-an-authenticated-tunnel).
   Verify the alias reaches the exact RUNNING job before Desktop connects. A holder
   shell can be on login. Never start Claude or its helper there.
3. Review first-connection effects before connecting. Desktop installs its own helper and
   Claude Code under remote `~/.claude/remote/`. Its remote runtime has separate setup
   from the YCRC Claude module. Loading that module in a terminal supplies no evidence
   that Desktop uses its container or controls. Agree any installation, new host, transfer
   or permission change separately from this guide.
4. In **Code**, start a new session (**New** on the Mac version tested). Reuse
   your saved connection if you have one. To add one, open **Runs on** or
   **Environment**, then choose **Add SSH connection**. On some versions it is
   under **Other machines**. If the selector is hidden, open the folder menu
   and look under **Environments**. Use the verified compute alias and reviewed
   port and key settings. Keep login aliases out of this environment. Select the
   canonical persistent project folder. Check the worktree location if the session
   will create one. Preserve existing settings. See
   [Anthropic's Desktop SSH guide](https://code.claude.com/docs/en/desktop-ssh).
5. In that Code session, have Claude run `hostname -f`, `id -un`, `pwd -P` and the
   exact-job scheduler check, showing the raw output before edits. Confirm the actual
   version and loaded project instructions. Compare with the intended project and
   allocation. A successful terminal connection alone does not validate this panel.
   Complete the agreed [coding exercise](setup-validation.md#coding-agent-fixture) and
   inspect the actual diff and tests. The Slurm trial job is optional. If selected,
   check eligible resources and queue headroom first. Practise reopening the original chat.

Check [this client's SSH support](https://code.claude.com/docs/en/desktop#use-your-ssh-configuration)
before adopting an existing proxy or tunnel recipe. macOS/Linux OpenSSH and Windows
OpenSSH or the built-in client have different requirements. A successful terminal connection
or ControlMaster session does not prove Desktop can use it. Test the actual Code environment.
Do not add each changing node as a new account or environment. A stable alias helps reuse the
connection but does not guarantee deduplication or saved-chat continuity.

Offer a short [personal return note](connection-helpers.md#start-return-and-finish-with-the-saved-connection)
in the conversation or existing setup notes, reachable while disconnected. Preserve the
saved environment and its persistent folder.

## Return, reconnect and finish

- **Start again:** check the exact allocation and tunnel, select the saved SSH environment,
  same persistent folder and original conversation, then repeat the host/path check. Stop
  on a failed or ambiguous job lookup. Read the project's current work record before continuing.
- **Connection dropped:** check VPN/network, tunnel, allocation state and authentication
  in that order. The user completes renewed sign-in or MFA. Preserve the project and chat
  while diagnosing the failed stage.
- **Allocation expired:** confirm the old job ended and obtain a suitable replacement.
  Let a supported lookup helper find the new node, or update the manual tunnel's reviewed
  destination and host-key identity, then reopen the same persistent project. Confirm saved
  files and test the intended conversation on the new node before claiming continuity.
  Avoid starting an additional helper against shared state as a troubleshooting shortcut.
- **Leaving work running:** keep Desktop awake, online and signed in. Anthropic documents
  that a Claude-account sign-in can expire within minutes after disconnection. Allocation
  expiry and pending permissions can also stop work. For laptop-independent work, use
  [an allocated terminal with the supported persistent session](compute-terminal.md).
  See [Desktop's disconnect limits](https://code.claude.com/docs/en/desktop#keep-a-task-running-while-desktop-is-disconnected).
- **Finish:** inspect retained changes and submitted jobs. Confirm the allocation's exact
  ID, owner, node and state, and that no other session or process needs it. Close only the
  owned app connection/tunnel after the explicit allocation-release decision, then use
  `scancel YOUR_JOB_ID` for that verified job. Confirm the exact ID is absent from a successful queue query. A failed query leaves release
  unverified. Closing Desktop alone does not release the job. For a failed native client,
  use [the browser-workspace route](browser-workspace.md) within its tested scope.
