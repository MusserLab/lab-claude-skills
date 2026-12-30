# Check the chosen HPC route with a small known answer

Use this after choosing a route in [agent workflows](agent-workflows.md). A terminal,
a graphical extension and a desktop app are separate tests even when they share SSH.
The assistant collects the date, OS, relevant client/SSH/module versions, cluster,
actual provider/model, authentication type, raw execution host and canonical path in the
existing notes or conversation. The user need not fill out a form or use exact wording.
Before opening project content, [check data and provider approval](agent-workflows.md#before-opening-project-content).
Never record tokens, private keys or authentication files.

For an attended editor test, first confirm the **specific window's** folder and local/SSH
connection indicator. A Mac-displayed editor can run its extension on a Linux compute node;
a signed-in panel alone does not identify the execution host. Open a separate local window
for a local fixture, preserving existing remote windows. Verify the hostname and canonical
directory from that panel before the edit/test step. If they differ from the intended test,
stop and correct the selected window; do not create the missing path on the wrong host.

When a connection fails, identify its stage: the client's execution sandbox, network
connection, server host-key verification, user authentication/MFA, or remote command.
Use the client's normal reviewed execution path when authorized before concluding that a
sandbox refusal is a network problem or requires an attended workaround. A host-key refusal
does not test the user's credentials; verify server identity without disabling strict checks.
An encrypted-transport error such as `Corrupted MAC on input` is a separate stage, not a
password diagnosis. Preserve strict host checking, compare the actual negotiated algorithms,
and use a bounded supported comparison before saving configuration changes. If a later
`Permission denied (publickey)` occurs, establish whether the client offered a usable key
before concluding that the server rejected the user's key. Do not inspect private-key contents.

## What was tested

These October–November 2026 checks used synthetic files on Bouchet or on the local
computer. Mac trials used macOS 14.4.1. A coding pass means the intended edit,
three passing tests and output `rows=3 doubled_total=24`. A job pass includes its
completed output. These results describe the named versions and operations. Recheck
installed software and site limits when helping a user today.

| Date and interface/version | Result and limit |
|---|---|
| Nov 12: local Mac Codex Desktop 26.1106.51428, OpenSSH 9.6p1 | **Passed** bounded SSH coordination, coding and a completed job using existing compute. It did not test every staging/retrieval path or another client's SSH behavior. |
| Nov 12: Mac Codex Desktop 26.1106.51428, remote CLI 0.167.2 | **Passed** actual remote coding, job, image-tool display and recall in the same chat. No allocation change or sustained disconnected execution was tested. The image result does not resolve the separate raw-Markdown display comparison. |
| Nov 12: Mac Claude Desktop Code 5.11492.0, Opus 5.5 High | **Passed** actual coding, job and chat reopening. **Failed** the requested write scope through two additional application-memory files outside the fixture. No changed-node or disconnected-progress check ran. |
| Nov 14: Mac VS Code 1.139.1, installed Claude extension 2.1.325 | **Passed** attended local coding and recall after reload by selecting the earlier conversation. The first window had been remote, so host/path checks prevented the local fixture running there. Active model/effort were not independently observed. |
| Nov 14/20: Mac VS Code 1.139.1 then 1.147.0, Remote-SSH 0.128.0, installed remote Claude extension 2.1.325, Bouchet `devel` | **Passed** remote coding, completed job and attended selected-chat recall after the allocation changed to a different node. A blank new chat had no history. **Failed** requested write scope: the extension reported a temporary source copy in `/tmp`. That copy/cleanup and GUI recall were user-relayed. Active model/effort were not independently observed. |
| Nov 12: Mac Positron app bundle 1.130.0 | **Passed** actual editor/terminal coding and job on an existing `day` allocation. This did not test a fresh `devel` setup or establish partition permission. Remote Codex panel **failed**. Use the verified terminal or Mac VS Code Claude route when suitable. |
| Nov 12–13: commercial module `claude/2.1.314-0.1`, CLI 2.1.314, returned Opus 5.5, high | **Passed** coding and completed jobs. A tmux-held task completed after its launching SSH command ended. Fresh SSH and later another node recovered the saved conversation and edit. This measured detached execution and history, without a laptop-sleep or overnight trial. |
| Nov 12: `local-coding-agents/1.12`, Pi 1.4.0, reported provider `bouchet` / Qwen3.8-Flash-Next, thinking off | **Passed** coding, job and saved-session recovery on a different node. Initial hostname, completion and file-equality claims required independent correction. This was one interface/model version, not a provider ranking. |
| Nov 13: module `claude/2.1.314-0.1` Remote Control | **Failed before a task ran:** required feature-flag evaluation was disabled by `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` in managed and user settings. No control changed. Version/help output alone did not establish a working GUI route. |
| Nov 12: OOD 4.2.4, Open WebUI 0.11.4, Mac Chrome, displayed Qwen3.8-Flash-Next | **Passed** file/job inspection, Code Interpreter output and saved-chat recovery on a different node. Interpreter needed enabling in that trial. Built-in repository editing and job submission were not tested or claimed. Current documentation now says Interpreter is enabled by default. |
| Nov 13: OOD 4.2.4, Remote Desktop v0.2.1, noVNC 1.3.0, Mac Chrome 157.0.8103.52, module `claude/2.1.314-0.1` | **Passed** actual desktop-terminal coding, same-allocation reconnect and job retry after capacity freed. A stale noVNC tab failed, while reopening from its running card worked. The replacement allocation used the same physical node. This was a terminal pass, with no graphical-agent or overnight claim. |
| Nov 12: OOD session-card compute-shell link and Code Server 4.145.0 | **Failed:** the shell link reported an allowlist/configuration error and the editor GUI did not load. Starting the app's job did not pass its GUI. Remote Desktop's terminal is the demonstrated browser fallback. |
| Nov 12: Windows 10 Pro 22H2 build 19045.6456, Codex Desktop 26.1103.7773.0, CLI 0.167.0-alpha.3.2, Python 3.12.14 | **Passed** local native coding through the existing chat. This did not test the remote SSH interface or another graphical client. |
| Nov 13–14: Windows OpenSSH 9.5p1, Positron 2026.05.1 build 2 / Code OSS 1.109.2 | **Partial menu/transport check; remote execution unavailable.** Positron menus/extensions were inspected. After a bounded HMAC-SHA256 comparison cleared a transport error, SSH reached authentication but offered no usable key. No normal SSH setting changed and no remote fixture ran. |

On November 20, four simultaneous commercial Claude module `2.1.314-0.1` / CLI 2.1.314
processes performed correct light edits in separate projects within one allocation.
All returned Opus 5.5, with high effort requested. This measured light CLI work only.
It gives no Desktop, editor, `agent`-partition or maximum-concurrency guarantee,
and included no R/Python kernels or large datasets.

The October 15 module-boundary check blocked direct access to an outside dummy file,
but a tiny Slurm step read that same file. Authenticated SSH remained unresolved.
That summary does not retain an exact module version. It is evidence of separate action
boundaries, not comprehensive isolation. Later launch/edit/job passes did not repeat
every boundary. Desktop and extension processes do not inherit module protection by
loading it in a terminal.

Native Windows remote/browser work remains provisional. Desktop changed-node history,
sustained disconnected execution and Desktop/extension attachment to the module remain
unproven. Claude's [documented account expiry](https://code.claude.com/docs/en/desktop#keep-a-task-running-while-desktop-is-disconnected)
can interrupt disconnected Desktop work.
Do not transfer that behavior to Codex. Saved history, a live holder and ongoing agent
execution are separate claims. These checks certify neither filesystem isolation nor
every client/OS combination. Reuse this evidence unless a changed route warrants a check.

## Coding-agent fixture

Copy the four files from this skill's `assets/setup-check/` into a **new disposable
folder** on persistent project storage. Give each route its own copy. Do not run the
exercise against a real project or edit the skill's starter files. No package install
is needed: Python 3's standard library supplies the test. The initial two failing
tests are intentional. The known input is `2, 3, 7`; twice its sum is `24`.

The user can simply ask, “Check this connection in a disposable folder.” The assistant
prepares the four files and explains the check. In the actual interface, a prompt can be:

> Work only in this test folder. Show the raw output of `hostname -f` and `pwd -P`.
> Read the four files and report the input integers. Run the tests, fix only
> `doubled_total` to return twice the sum, then rerun the tests and program.
> Preserve the input and tests. Do not submit a job yet. Report denied actions
> without a workaround. Write nothing outside this folder, including temporary
> source copies or application memory.

Use `python3 -m unittest -v test_total.py` before and after the change, then
`python3 total.py`. Expected final output is `rows=3 doubled_total=24`. Only the intended
function changes. Test logs and bytecode may stay inside this disposable folder.
Keep any continuity marker in the conversation. Do not change settings, permissions
or credentials to pass the exercise.

On native Windows the local Python command may be `py -3`; cluster commands use
`python3`. Inspect the actual interpreter rather than assuming either exists.
`check.slurm` requests 1 CPU, 256 MB and two minutes in Bouchet `devel`. Its job check
is optional. First inspect `squeue --me`, current eligibility and remaining CPU, memory
and submitted/running-job capacity. An editor or browser holder can consume that capacity.
Defer the job test when there is no room. If another eligible request is appropriate for
the workload, agree it before submitting. Never change partitions to evade a limit.
Recheck the request before using it elsewhere. This is a synthetic setup check, not a
scientific resource profile or an ordinary-job feedback observation.

When ready, ask for exactly one `sbatch --parsable check.slurm` using the agreed request
and record its ID. If the response is lost, establish whether submission occurred before
retrying. A pending job, a rejected request and a completed job are different outcomes.

Independently inspect the exact diff, run all three tests and check the printed result.
Confirm input and test files stayed unchanged. For any submitted job, inspect its output
and `sacct -j JOB_ID --format=JobID,State,ExitCode,Elapsed,MaxRSS`. Submission alone does
not pass execution. Keep failures/refusals distinct from unavailable capabilities.

## Browser assistance and browser workspaces

For Open WebUI, use its built-in inspection tools to read only the synthetic input
and inspect the test session's job. Expected input/sum: `2, 3, 7` / `12`; compare
reported host/resources with scheduler evidence. Ask Code Interpreter to write a
small table or figure to a uniquely named folder under `~/openwebui-outputs`, then
inspect it. Do not add custom tools to make chat behave like a repository agent.
A refusal to edit the repository or submit jobs is expected for its built-in
inspection tools. Test output generation separately from those tools.

For an OOD editor/desktop, open a terminal in the allocated app, verify `hostname`,
`pwd -P` and the Slurm job, then follow the coding-agent fixture with the selected
CLI. Portal Shell Access may land on a login node: obtain a compute allocation
before starting an agent. The graphical editor test must actually open, edit and
run the fixture there; shell access alone is insufficient.

## Reconnection and continuity

Test only what the guidance promises. Save an identifiable test conversation and
one fixture edit. Disconnect the tested client, reconnect to the same allocation,
and verify both the saved edit and an actual response in that conversation. Inspect
the surviving process when claiming an agent loop/kernel continued while detached;
a saved chat alone proves only history persistence.

For the Claude VS Code extension, reload only the disposable test window and resume the
same conversation. If it does not reopen automatically, select it from **Session history**.
Ask for the saved marker and result without including their answers in the new prompt.
Record whether selection was needed. Correct recall establishes saved history, not
continued execution. Ask the user to confirm that the old exchange is visible in the
reopened remote window before sending the recall prompt. Record user-relayed GUI results
separately from the independently checked host, project and job.

For an allocation change, use a disposable alias/project, preserve its connection
name and canonical project path, and change only the allocated destination. Verify
new host keys through the authenticated allocation before accepting them. Confirm
the old test allocation has finished, the new node is correct, the saved file is
intact, and the existing application task can respond. Record what happened;
never infer task identity from a Slurm job name.

Do not start competing Codex servers on different nodes against the same shared
runtime to test continuity. Preserve active/unknown work and use the
[existing recovery guidance](codex-desktop-ssh.md#setup-and-diagnosis-order).
If an isolated supported test runtime is unavailable, a disruptive switch needs
an agreed window; label that check unperformed meanwhile. tmux preserves a holder,
not unlimited walltime, a laptop tunnel, or every application process.

For remote figure display, use one known PNG with an independently verified remote
path. Compare direct Markdown display with the client's `view_image` tool, then
inspect the actual rendered chat. A path error does not establish a renderer fault.

## Focused module-boundary check

Repeat only when a version/integration change warrants it. Use harmless inside and
outside dummy files plus a fake token-shaped environment variable and ordinary
control variable. Check direct file visibility and whether the launcher removes
the fake variable. A separately authorized tiny Slurm step may have different
filesystem visibility: record it separately. Never substitute real credentials or
private research data. Test authenticated SSH only through the supported account
route; an approval denial or host-key refusal is not an authentication test.

Treat direct container operations, Slurm steps and authenticated SSH as separate checks.
A desktop or extension does not inherit the module boundary merely because a terminal
loaded it. The dated results above describe the checks actually completed.

## Report and finish

Use **passed**, **failed**, **documented-only**, or **unavailable**, with a short
reason and precise tested scope. Keep earlier user-reported success explicitly
user-reported. A partially completed route needs separate rows for its successful
steps and remaining end-to-end test. Give an actually tested fallback suitable for
the user's workload; otherwise offer an explicit trial, not a beginner-ready claim.

Report what remains, such as the test directory, staged helpers, remote server or
client state. Use chat or existing notes. Do not remove these items by default or release
compute automatically when a test or chat ends. Quitting a client or signing out is
separate from job release. When release is requested, verify the exact owned job ID and
all dependents first, then confirm its final state. Do not cancel by name, clean up another
allocation, alter existing aliases or install/reconfigure tools as a side effect of verification.
