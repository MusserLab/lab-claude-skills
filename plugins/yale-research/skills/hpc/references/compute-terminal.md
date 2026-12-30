# Run a coding agent in a Bouchet terminal

A partition is a queue with rules for time, memory and CPU. A module selects the software
for this shell. Use both together. Decide with the user whether to keep an existing client,
use a Yale-hosted model or sign in to a commercial service. For a terminal inside a suitable
running [browser desktop](browser-workspace.md), verify the allocation and go straight to
[launch](#launch-on-allocated-compute). Do not request a second allocation for that terminal.
Choose resources from the [work that will run concurrently](agent-workflows.md#size-for-the-work-that-runs-concurrently),
independently of the operating system, interface or module.

Before starting an agent in the project, [confirm the data's risk class and approval for
the cluster and chosen provider](agent-workflows.md#before-opening-project-content).
Stop if unclear. The
[YCRC commercial-agent rules](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/#data-classification)
apply to content sent to those services. Check the actual provider before opening project
content. The same command name can start either a Yale-hosted or commercial model.

Bouchet's `agent` partition is intended for longer coding-agent sessions. The
[partition reference](partitions.md) records its November 12, 2026
scheduler readback: seven days, one CPU and 8G per job, with two running jobs per user.
Recheck current eligibility and limits. These are caps, not a
default seven-day reservation or a promise of one dedicated physical node. Choose requested
time/resources for the work. Authentication expiry, an approval prompt, process/node failure
or allocation end can still stop progress; substantial analysis belongs in separate jobs.

Check the selected account and workload before using another partition. Keep VS Code
in a permitted development partition and follow the same precaution for Positron.
A special allocation approval for another user does not apply to you.

## First use: choose a short or reconnectable session

1. Sign in with the working SSH connection. On the login host, record `hostname -s`
   and check `squeue --me` for running or pending reservations. Reuse suitable work
   and wait for a matching pending job. Stop and investigate an unsuccessful or
   ambiguous lookup before requesting another job.
2. For a simple attended trial, keep this connection open. For a session you can
   rejoin, check `tmux ls` on this recorded login host and reuse the right session.
   Otherwise start `tmux new -s project-check`, choosing an unused descriptive name,
   **before** requesting compute. A missing session on one login host says nothing
   about another. [Yale's tmux guide](https://docs.ycrc.yale.edu/clusters-at-yale/guides/tmux/)
   explains this retained-terminal pattern.
3. Only if a new reservation is needed, check current access and limits, then request
   a short [interactive job](https://docs.ycrc.yale.edu/clusters-at-yale/job-scheduling/).
   For example, with working access and software already available, one light trial
   might need 20 minutes. Allow time for the actual setup and sign-in work:

   ```bash
   salloc --partition=agent --job-name=project-check --cpus-per-task=1 --mem=4G --time=00:20:00 bash
   ```

4. Wait for the grant. This example explicitly runs `bash` as the holder on the login
   host. Record `echo "$SLURM_SUBMIT_HOST $SLURM_JOB_ID"`. Check `squeue --me` and
   `scontrol show job CHECKED_JOB_ID`, replacing the placeholder with that numeric ID.
   Confirm its owner, RUNNING state, assigned node, partition and time remaining.
5. From the retained holder, enter **that allocation**, without another `salloc`:

   ```bash
   srun --jobid=CHECKED_JOB_ID --nodes=1 --ntasks=1 --cpus-per-task=1 --pty bash -l
   ```

   Check the raw `hostname -s` against its assigned compute node and `pwd -P` against
   the intended project before starting an agent. Stop on a mismatch. This explicit
   compute-entry example was not separately exercised in the earlier client trials.

## Launch on allocated compute

If the executable or provider is uncertain, check startup in a disposable folder first.
Do not let an unverified client open the real project's instructions or inputs.
After verifying the compute host, enter the intended non-hidden working directory on
permitted home/project/PI/scratch storage. Discover the installed module version, load the
selected module and record `module list` plus the client/model/account shown at startup.
Use the exact available version for the recorded trial; do not load two modules whose client
commands shadow one another. Module availability alone is not a successful agent run.

- [YCRC local agents](https://docs.ycrc.yale.edu/ai/local-coding-agents/): load
  `local-coding-agents`, then choose `pi`, `claude`, `codex` or `copilot`. They are interfaces
  to the same YCRC-hosted model, currently documented as Qwen3.8-Flash-Next, with no commercial
  account/key required. Use the chosen interface's documented reasoning setting when
  needed. Use documented read-only `--bind` inputs for additional approved directories.
- [Commercial Claude module](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/): load
  `claude`, then run `claude`. It uses the user's Anthropic account/settings and commercial
  inference. The module provides launch checks, restricted container visibility and managed
  command policies; it supplies no free commercial allowance.

The extra `--bind` inputs above are documented for local agents. Do not assume that flag
works with the commercial launcher. If approved inputs are unavailable, use YCRC's supported
access route or ask for support. Do not weaken protections to expose them.

For Claude users, the module's additional protection is a reason to choose this route:
Apptainer limits what the Claude process can see and change to the working directory and
selected supporting locations. It can hide otherwise account-readable shared files, reducing
accidental use of another project's inputs. It is not literally a project-only filesystem:
tool/configuration mounts remain, and Slurm or SSH actions have separate boundaries. The
[boundary note](agent-workflows.md#keep-the-boundaries-and-evidence-clear) explains the observed limit.

Choose just one of the two module routes in a clean compute shell. For example,
`module load local-coding-agents` then `pi` uses the Yale service. Alternatively,
`module load claude` then `claude` uses the commercial route. Pause for the user
to sign in when needed. Verify which program and provider actually started. If an
existing native client is preferred, verify its availability, permissions and account
on compute separately. Never treat an identically named executable as proof of provider.

## Everyday use: return to the job and process

In the agent, verify the raw host/path output, then offer the
[disposable check](setup-validation.md). Record the reservation ID separately from any
batch job ID. Detach a retained session with **Ctrl-b**, release, then **d**.

On return, use the normal public SSH connection and answer any required Duo prompt.
Check `hostname -s`. If it differs from the recorded holder host, hop internally from
that login shell with `ssh -t login1` or `ssh -t login2`, choosing the recorded host.
Do not try to reach an individual login node directly from the laptop. On the right host,
check `squeue --me` and `tmux ls`, then use `tmux attach -t '=project-check'` with the actual
session name. An empty list on the other login host does not mean the session was lost.

Check the exact running reservation, selected compute host and agent process before
continuing. A live holder alone does not establish a live agent. Approval prompts and
authentication can stall a process even while its job is running. Use a batch job when
only a calculation needs to continue. Reuse the existing compute terminal and process.
Do not start a second step or agent merely because the holder is on login.

If the reservation expired, start a new suitable one and reopen the same project.
Recover saved history using the actual client's session picker or resume procedure.
Save work when finishing. Quitting the agent or signing out of its provider is separate
from releasing compute. Do not sign out or release a reservation automatically when a
chat ends. If release is requested, freshly verify the exact job's owner, state and node
and every dependent task, then follow the [exact-ID release procedure](editor-ssh-setup.md#release-one-verified-allocation).
Never cancel by a reused name or exit an uncertain holder as a cleanup shortcut.
In the explicit example above, leaving the compute shell returns to the holder. Ending
that original holder releases its allocation. Detach tmux to leave it running instead.
A browser desktop has its own session controls.

Keep the [short return note](project-setup.md#explain-the-choice-and-help-carry-it-out)
reachable from the laptop. Use the recorded login host and tmux name, and a successful
`squeue --me` query for current jobs. No additional launcher or automatic resubmission is needed.

## Practical limits

**Browser/phone Remote Control** is a view and control surface for a CLI session running
elsewhere; it does not move that session into the browser or attach Desktop SSH to it.
The module's Remote Control probe failed before a task ran because managed settings blocked
required feature-flag evaluation. Keep those controls. Native Desktop/extension attachment
to this module remains unproven. The terminal trial completed a task after its launching SSH
command ended and recovered saved chat on another node. It did not test physical laptop
sleep, overnight progress or migration of a running process. Versions and the detailed
limits are in [the dated results](setup-validation.md#what-was-tested).

The module blocked direct access to an outside dummy file in a separate boundary check,
but a tiny Slurm step could read it. Authenticated SSH behavior was unresolved. The module
reduces direct filesystem exposure without proving that every action has the same boundary.

For a new or changed route, run the [small setup task](setup-validation.md). Each agent command uses a
fresh shell, so a dependent module/environment activation belongs in the same command as the
tool. Noninteractive agents cannot answer approval requests; policy-gated actions may be
refused. Do not bypass those refusals to make a trial pass.

The [local service's acceptable-use rules](https://docs.ycrc.yale.edu/ai/hosted-model-api/#acceptable-use)
require coding agents to use the module, not the `.api` key. Do not expose the model outside
Bouchet, offer it as a service for others, or rename/reconfigure requests to evade controls.
Script/batch inference is an advanced separate use, not another interactive setup step.
Official module guidance checked December 13, 2026.
