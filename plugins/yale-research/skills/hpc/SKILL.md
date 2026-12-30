---
name: hpc
description: >
  Use for Yale YCRC HPC work on Bouchet, McCleary or Misha: first-time setup
  or adding a cluster; coding agents on compute nodes; Positron/VS Code access;
  Slurm jobs, allocations, partitions and resource sizing; storage, quotas,
  cleanup, archival and purge policy; modules, conda, renv and Snakemake;
  scoped SSH or Globus transfers; and finding YCGA access and archive guidance.
  Includes persistent allocation guidance. Do not use for unrelated local computing.
---

# Yale HPC guide

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. For a request to perform the task, follow the procedure below.

Yale Center for Research Computing (YCRC) guidance for the selected project and group.
Full YCRC documentation: <https://docs.ycrc.yale.edu/>

Check [data and provider suitability](references/agent-workflows.md#before-opening-project-content)
before opening project content or sending it to an assistant. Use synthetic examples while unsure.

Keep the complete `hpc/` folder together if sharing it on its own. Its references, scripts
and exercise are part of the guide. Use companion skills only when available. The Research
Plugins README at the collection root covers package installation and updates.
When sharing a copy, keep the accompanying credits and license notices with it.

For setup, [choose a route by the work](references/agent-workflows.md#choose-by-the-work)
and [walk through setup](references/student-setup.md). Preserve working connections.
For a [returning user](references/project-setup.md#coming-back), check the current job,
connection or saved session first. Preserve other projects' settings. Check the selected
cluster and account. Ask only for details that affect this task.
Resolve the target from the user/project record, then check `scontrol show config | grep '^ClusterName'` when connected.
If they disagree, stop before cluster-specific actions. A working SSH alias, available modules or
a compute-node hostname alone does not identify the cluster or establish scheduler limits.

---

## 1. Getting Started

### First setup or an additional cluster

Use [questions with choices](references/project-setup.md) to ask about this project.
Ask only for missing information about workload, OS, preferred client and account,
existing connections, tasks running together and whether work should continue offline.
Explain where the project lives, where commands run, which provider receives prompts
and which app controls the work. Offer one or two options and help configure the choice.

- For mostly local work, keep the project local and use SSH for bounded remote jobs.
- For regular cluster work or cluster data, keep the project on persistent project
  storage. Run tools on allocated compute. Offer a desktop app to manage projects and
  chats together or VS Code or Positron for editor workflows. Preserve client and
  provider preferences. For unattended work use Slurm or a cluster-held CLI in tmux.
- **Windows remote setup is provisional.** Offer [Open OnDemand Remote Desktop](references/agent-workflows.md#browser-remote-desktop)
  without laptop SSH. For native apps, check [PowerShell login and the actual app](references/agent-workflows.md#windows-first-connection).

See [help and the connection guides](references/help.md) for a specific route.
A login node can handle sign-in, scheduling and a reservation holder. Never start a
coding agent, editor server or desktop helper there. Verify allocated compute first.

Use the [small setup exercise](references/setup-validation.md) in the chosen interface.
Show the user how to start, reconnect, resume the right chat and finish safely.

For an additional cluster, inspect and change
only its entries and necessary shared prerequisites. Preserve working SSH aliases, key choices,
allocation names and client instructions; adding a cluster does not authorize resetting others.
Preview the exact configuration changes and rollback before installation. Account applications,
authentication, MFA and private-key passphrases remain the user's actions.

Follow the selected client's guide below and verify the actual compute host, client and loaded
instructions there. A local app or working CLI does not establish another interface's remote
behavior. Reuse setup completed earlier and report the next missing step when access is pending.
For plugin setup, use the selected release's installation guide and preserve existing personal
guidance. Installation does not itself adopt instructions or configure a remote execution host.
Confirm the actual working paths before staging data. Resolve retention when relevant.

**Switching the Codex account on a cluster:** For requests such as “log into my new
account on Bouchet,” use the [guided remote login procedure](references/codex-remote-account-login.md).
Run the routine checks and commands; the user completes browser sign-in and any Desktop
step unavailable to the agent. Resolve an ambiguous ChatGPT-versus-cluster account first.
This is a user-requested workflow, not an automatic account-switch hook.

### Account setup

Request an account at <https://research.computing.yale.edu/account-request>. You need a
Yale NetID and approval from the responsible PI.

### SSH access

Skip this for a browser-only route. For an occasional job, stop after verifying normal login
and follow [local SSH](references/local-ssh.md). For a remote app, use the login host only
to reach an allocation. An app must target the assigned compute node.

```bash
ssh <netid>@mccleary.ycrc.yale.edu
ssh <netid>@bouchet.ycrc.yale.edu
ssh <netid>@misha.ycrc.yale.edu
```

For SSH, follow [Yale's key setup](https://docs.ycrc.yale.edu/clusters-at-yale/access/ssh/).
Register only the public key. Add only missing aliases to `~/.ssh/config` after review:

```
Host mccleary
    HostName mccleary.ycrc.yale.edu
    User <netid>

Host bouchet
    HostName bouchet.ycrc.yale.edu
    User <netid>

Host misha
    HostName misha.ycrc.yale.edu
    User <netid>
```

Be ready for Duo on YCRC login even when using a key. For apps that cannot display that prompt,
choose an [authenticated tunnel](references/agent-workflows.md#connect-an-app-through-an-authenticated-tunnel)
or [SSH connection reuse](references/agent-workflows.md#reuse-a-duo-authenticated-connection) where supported.
A cluster-held tmux session can keep an allocation open during a disconnect. You
still need to reconnect the laptop and check the remaining allocation time.

**Coding-agent execution:** For a remote agent, verify the selected client, actual
compute host, RUNNING allocation and loaded instructions before launching it. A working
local app or CLI does not establish another interface's remote behavior.
For regular connections, offer [the three optional helpers](references/connection-helpers.md).
Reuse the saved SSH name and pass the same job name to the launcher and lookup.
The package includes no personal maintenance companions.

### First job

Offer a practice submission once if useful for this route. Skip it for browser chat,
a working setup or a completed [setup exercise](references/setup-validation.md).
Use an empty disposable directory. Check the eligible batch partition, remaining CPUs,
memory and submitted-job slots, including the current reservation. A full allocation
can leave a job waiting. A submission cap can reject it. Defer the exercise if needed.
This example assumes `day` is appropriate for this small batch job.

```bash
sbatch <<'EOF'
#!/bin/bash
#SBATCH --job-name=test
#SBATCH --partition=day
#SBATCH --time=0:05:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=1G
echo "Hello from $(hostname) at $(date)"
EOF
```

Record the ID. Check `squeue --me`, then the job state and exit code with `sacct -j JOBID`
and the greeting in `slurm-<jobid>.out`. Resolve a lost submission response before retrying.

---

## 2. Cluster Overview

| Cluster | Primary use | Status |
|---------|------------|--------|
| **McCleary** | Life sciences, YCGA data analysis | Capacity reduced. Check current access and available partitions before planning new work. |
| **Bouchet** | General HPC, GPU workloads | Active — primary cluster going forward |
| **Misha** | Wu Tsai Institute | Active |

Check current availability in the
[McCleary transition](https://docs.ycrc.yale.edu/clusters/grace-mccleary-decommission/).
Recheck the notice before choosing a cluster for new work.
YCGA compute access does not establish permanent retention of Palmer storage.

### Which cluster to use

- **YCGA sequencing data analysis** → McCleary (while available); confirm current `ycga` workload eligibility, access and limits
- **GPU jobs** (training, PROST structure search) → Bouchet (H200, RTX Pro 6000 Blackwell, RTX 5000 Ada)
- **General compute** (phylogenetics, alignment, mapping) → an eligible McCleary, Bouchet or Misha partition; inspect current capacity and installed inputs
- **Wu Tsai affiliated work** → Misha

Split CPU preprocessing from GPU inference when the tool supports reusable intermediate
inputs. Keep source/reference identities and validated handoffs explicit. An idle-node
snapshot is not a reservation: review aggregate CPUs/GPUs, concurrency, storage and I/O
before a whole-proteome or similarly large launch.

### Open OnDemand (web portal)

Each cluster has a web portal for Jupyter, RStudio, VSCode, and Remote Desktop:
- McCleary: `https://ood-mccleary.ycrc.yale.edu`
- Bouchet: `https://ood-bouchet.ycrc.yale.edu`
- Misha: `https://ood-misha.ycrc.yale.edu`

Max 4 interactive app instances per user simultaneously. Yale VPN required off-campus.

### Login node policy

Keep agents and their remote servers on verified compute. A local agent can use short SSH scheduling calls.

**Never run heavy computation on login nodes.** Acceptable login-node activities:

- Lightweight scheduling where permitted. Run workflow managers on compute if required.
- Git operations for projects that use Git
- Activating an existing environment and inspecting its configuration
- File inspection, editing scripts
- Small interactive commands (`wc`, `head`, `ls`, etc.)

Conda/mamba environment creation, package installation and updates belong on a compute
node, including the setup examples in §7. See [YCRC's Conda guidance](https://docs.ycrc.yale.edu/clusters-at-yale/guides/conda/).
Submit heavy work to Slurm. Use a suitable allocation for interactive tools.

### Transfer nodes

For `scp` or `rsync` from a laptop, use the cluster's
[YCRC transfer hostname](https://docs.ycrc.yale.edu/data/transfer/#data-transfer-nodes)
(for example, `transfer-bouchet.ycrc.yale.edu`). Use transfer nodes only to move files.
Run agents, software builds, `prefetch`, `fasterq-dump` and analyses on allocated compute.

---

## 3. Storage

### Find this project's storage

Confirm [where files belong](references/project-setup.md#decide-where-files-belong)
with the group. On the selected cluster, compare `mydirectories` and `getquota` with
the project instructions. Check access and both bytes and file counts for each location.
A group may have several allocations on one cluster. For example, Palmer and Gibbs
on McCleary can have different access, quotas and retention. YCGA workspace is separate.

| Role | Confirm before use |
|---|---|
| Working project | Persistent folder for scripts, instructions, code and retained outputs. Reuse the agreed local folder for occasional cluster jobs. |
| Shared inputs | Group-approved sequencing delivery, database version and read permissions. A personal home link may point elsewhere. |
| Scratch | Temporary files that can be replaced. Confirm the purge policy. |
| Long-term retention | Owner, approved destination, retention period, backup and recovery. A NAS is just one option. |

Use the group's existing paths. Ask for missing locations rather than guessing a PI
name, database root or archive. When a script expects `SHARED_DATA` or `SHARED_DBS`,
supply the verified paths for this project. Leave existing values intact unless reviewed.
For deliveries shared across clusters, confirm the source and destination independently.
Preserve the original data and the group's existing records of custody.

**Reopening a project.** An August 2026 Codex Desktop observation on Bouchet showed
that a home symlink and the physical directory could lead to different chat listings.
Check `pwd -P` against the saved path and reopen the original registration. For a new
remote project use the verified canonical path. Do not move files to fix chat history.

### Storage policies

| Storage | Retention / protection | Use for |
|---------|------------------------|---------|
| **Home** | No scratch purge; quota and protection vary by site | Scripts, configs, small files |
| **PI/project/work** | Persistent, but backups are allocation-specific | Repositories, environments, reference originals, retained results |
| **Bouchet scratch** | No backup; **30-day purge** | Temporary working inputs, intermediates and active outputs |
| **McCleary / Misha scratch** | No backup; **60-day purge** | Temporary working inputs, intermediates and active outputs |

Dated policy guidance checked 2026-09-30; it is not a live readback of the researcher's
allocation. Recheck the site's current policy before relying on a purge deadline. Snapshots
are not an independent backup: the source review reported no backup for Palmer PI and Misha
project storage. Check the actual allocation instead of extending one cluster's backup flag
to every site. See [YCRC backups](https://docs.ycrc.yale.edu/data/backups/).

**Important:**
- **Never store conda environments or the only repository copy on scratch**
- **Keep original data in approved persistent storage.** Scratch must never be the sole copy.
- Copy validated batches of active outputs to the approved persistent destination promptly;
  do not use the purge window as a backup schedule or depend on a warning email
- Do not artificially modify file timestamps to circumvent the purge policy
- Check quotas: `getquota`; list accessible allocation paths with `mydirectories` on YCRC

For scratch-first CPU/GPU workflows, retain the reusable CPU-enriched inputs as well
as final structures/results, confidence/QC files, logs and producing-state evidence
when the project calls for them. Agree a separate verified backup for important results.
Use `globus-transfer` when available or the [standalone instructions](#globus-in-brief).
This storage pattern does not itself approve a directory, transfer, overwrite or deletion.

### Reclaim space when a job fails or the user asks

Start with the failed write path or quota warning. Check whether home, project or scratch
hit a **space or file-count limit**, and whether that limit is shared. Freeing space in
the wrong area will not fix the job. Check the reporting time and the actual filesystem.
Use existing reports first. Limit any further inspection to approved project folders.
Run expensive scans on compute. Refer a group-wide problem to the owner without inspecting
lab mates' files.

Show the few folders that matter, approximate space or file counts, and what relies on them.
Separate failed-run temporary files, costly intermediates, shared inputs and retained results.
Check running and queued jobs, open sessions, downstream uses and the owner's retention rules.
Age, a scratch path or a filename cannot prove a file is expendable. Preserve uncertain files.

Offer the smallest useful action. For genuinely disposable files, show the exact host,
paths and expected benefit. For data that must be retained, check the retained copy first.
**Never remove anything as part of diagnosis.** Get separate, explicit approval for
exact host-local removals, recheck paths, ownership, contents and use immediately before
acting, and stop on any change. No Globus deletion or purge. Check the affected quota
again before retrying and report any remaining limit or delayed accounting.

### Archiving to free cluster space

Only propose archiving to reclaim space when needed or requested. Keep related work together.
Ask the group which archive is approved. If it uses another service, follow that service's
approved procedure with equally complete checks. If no archive is known, preserve the working copy.

Check for an existing complete, protected copy first. Preserve paths relative to the project
or dataset root and record deliberate changes in the existing archive record. For a new copy,
confirm the intended files, source, destination, access, protection, restore method and
overwrite policy. An approved transfer and approval to delete are separate decisions.

Use `globus-transfer` when available for the approved transfer and complete verification.
For a standalone copy, follow [Globus in brief](#globus-in-brief) and the checks here.
Compare **every intended path, size and content integrity**, including files already present
or skipped. Resolve links, exclusions, faults and unexpected files. File counts, total bytes
or a successful task alone cannot establish completeness. Preserve the selection, mapping,
task ID and comparison where the project keeps its archive evidence. Confirm the source
has not changed. If evidence, ownership or the required procedure is unavailable, keep the
working copy. Follow the exact local approval and recheck steps above before removal.

If a specialized intake or archive procedure is required, including for YCGA data,
wait for the responsible group to complete it before considering removal.

### Project organization on the cluster

Use the project's existing layout. Identify the working folder, approved inputs, script,
environment and a writable output location. If these are unclear, offer a simple arrangement
for this job and let the researcher choose. Keep related files together on persistent storage
when practical. Use scratch selectively for replaceable work. Leave unrelated files alone.

For a local project, agree which files to stage and where results should return.
For [ongoing cluster work](references/project-setup.md), reuse the same persistent path.
Do not reorganize the project, create instruction files or assume future chats remember
its conventions. Offer a short reminder for the user's existing notes if helpful.

**Git is optional.** If the project already uses Git, respect its branch and collaboration
rules. An existing commit can help identify the code when relevant files match it. Check
local changes and the actual remote copy. Never initialize, push, pull, switch branches
or set up GitHub just to run a job. Without Git, verify the selected scripts and inputs
in place or compare the staged copies. A path alone does not guarantee that code is unchanged.
If the project or adopted instructions require a checkpoint for retained scientific runs,
follow it. For example, adopted Research Core instructions can require a Git commit.
If that is missing, offer a clearly provisional isolated check or pause for the project’s
decision. A checksum alone cannot satisfy a required Git checkpoint. Ordinary setup needs none.

---

## 4. SLURM Job Scheduling

Full docs: <https://docs.ycrc.yale.edu/clusters-at-yale/job-scheduling/>

### Compute service charges

[YCRC's Priority Tier policy](https://docs.ycrc.yale.edu/clusters-at-yale/job-scheduling/priority-tier/),
checked 2026-10-24, states that standard-tier computation (for example `day`, `week`, `mpi` and
`gpu`) has had no compute service charge since 2024-12-01. Private-node and scavenge computation
also has no compute service charge. Charges apply to the opt-in Priority Tier. Confirm the
selected partition/account's current eligibility and billing status before submission; use the
current official policy for rates and terms.

### Choosing the CPU layout

Classify how the application actually runs before choosing `--ntasks`, `--cpus-per-task`
and `--nodes`. Reserving CPUs does not make serial code parallel or launch workers.
A task or rank is a separate running process; threads work within one process and share its
memory. MPI (Message Passing Interface) lets separate processes exchange data, potentially
across nodes. The layout must match how the application actually divides its work.

| Application model | Slurm layout | Application configuration |
|-------------------|--------------|---------------------------|
| Serial | 1 task, 1 CPU, 1 node | No extra workers or threads |
| Shared-memory threads | 1 task, N CPUs, 1 node | Set the tool's thread flag to the allocated CPUs |
| Independent local workers | 1 task, W × T CPUs, 1 node | W workers with at most T threads each |
| MPI | R tasks, usually 1 CPU/task; nodes as needed | Use the supported MPI launcher and R ranks |
| Hybrid MPI + threads | R tasks, T CPUs/task; nodes as needed | R ranks with T threads each and appropriate binding |
| Independent array elements | Choose the layout for each element | Bound simultaneous elements separately (§4 Job arrays) |

Match the actual tool flags and relevant OpenMP/BLAS controls (`OMP_NUM_THREADS`,
`OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`) to that layout. For outer worker parallelism,
one library thread per worker often avoids nested oversubscription; use the application's
supported settings rather than exporting every control indiscriminately. Extra CPUs help
only where the program can use them. When scaling is uncertain and would materially affect
the request, compare a small number of CPU counts on representative inputs before scaling up.

Preserve required RAM when reducing CPUs: 8 CPUs × `--mem-per-cpu=5G` requests 40G on
a single node; reducing to 4 CPUs requires `--mem=40G` or `--mem-per-cpu=10G` to keep
that budget. Reconsider walltime separately: fewer CPUs may take longer. Low CPU efficiency
alone does not justify reducing both CPUs and time.

### Batch script template

Follow an existing working script when available. This small single-CPU example assumes
a verified working folder containing `analysis.py` and a compatible Python already selected.
Replace the command, environment and resource requests for the actual work. Check account,
partition and limits first. Run from the intended folder so the job and log land there.

```bash
#!/bin/bash
#SBATCH --job-name=analysis
#SBATCH --partition=day
#SBATCH --time=00:15:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --output=analysis-%j.log

set -euo pipefail
cd -- "$SLURM_SUBMIT_DIR"
# Insert the project's required module loads or environment activation here.
hostname
pwd -P
python3 --version
python3 analysis.py
```

Use `sbatch analysis.sh` once for an agreed submission if that is the saved name.
Keep `#SBATCH` directives together before the commands. Create any chosen log directory
before submitting. Check for output collisions as well as unique logs. No email setting,
fixed directory tree or remote repository is required. See [submit and check](#12-job-script-generation).

### Common directives

| Directive | Short | Choice or example | Purpose |
|-----------|-------|------------|---------|
| `--job-name` | `-J` | `<tool>_<desc>` | Job identification (shows in `squeue`) |
| `--time` | `-t` | varies by tool | Walltime (`D-HH:MM:SS`) |
| `--partition` | `-p` | eligible partition | Target partition; verify access and limits |
| `--cpus-per-task` | `-c` | varies by tool | Cores per task (for threading) |
| `--mem-per-cpu` | — | workload-dependent | Host RAM per allocated CPU; changes with CPU count |
| `--mem` | — | workload-dependent | Host RAM per node, not the whole distributed job; use instead of `--mem-per-cpu` |
| `--gpus` | `-G` | `1` | Example for a job that needs one GPU |
| `--output` | `-o` | `logs/slurm-%j.out` | Combined stdout+stderr |
| `--error` | `-e` | (not set) | Separate stderr file (use when debugging with split output) |
| `--mail-type` | — | `BEGIN,END,FAIL` | Notifications (see below) |
| `--mail-user` | — | `<your-email>` | Confirm the researcher's notification email |
| `--nodes` | `-N` | application-dependent | Compute nodes; multiple nodes require supported distributed execution |
| `--ntasks` | `-n` | application-dependent | Process/rank count; use 1 for ordinary serial/threaded jobs |

### Notification options

| `--mail-type` value | When to use |
|---------------------|-------------|
| `BEGIN,END,FAIL` | Example for single jobs |
| `BEGIN,END,FAIL,ARRAY_TASKS` | Example for array jobs — sends per-task emails so individual failures are visible |
| `FAIL` | Very high-volume array jobs (hundreds of tasks) to reduce email flood |

Use email only when requested, with a confirmed address. Choose per-task mail only
when useful. Check the state and outputs of individual tasks even if no mail arrives.

### GPU jobs

GPUs must be explicitly requested with `--gpus`. Start with the smallest practical count.
Host RAM (`--mem`, the node's main memory) and GPU VRAM (memory on the graphics device)
are separate budgets; VRAM is normally a **per-device**
limit. Two 32-GB GPUs do not automatically fit a model needing 64 GB on one device.
Multiple GPUs require actual application support for the chosen data/model parallelism or
sharding. Check device capability, supported precision and compatible drivers/CUDA/software;
measure scaling on representative work when a larger request needs justification. Do not
silently change scientific settings or numerical precision to fit a device.

**Check GPU use early.** YCRC can [cancel jobs with idle GPUs](https://docs.ycrc.yale.edu/clusters-at-yale/job-scheduling/job_defense/).
During the GPU stage, use [`jobstats JOB_ID`](https://docs.ycrc.yale.edu/ai/gpu-jobstats/)
and the application log to check that each requested device is doing useful work.
If usage stays low, check for CPU fallback, slow input or unused devices before retrying.
Correct the setup or request fewer GPUs when appropriate. Never generate artificial
activity to keep a reservation. Confirm consequential analysis changes with the researcher.

Split substantial CPU-only preparation from the GPU allocation when the existing workflow
supports reusable intermediates; consequential method changes still need discussion. Before
queue choice, verify current hardware, account/QoS access, allowed workload, resource/time
limits, charges and preemption policy. A hardware listing does not establish
eligibility or availability. Use the [dated partition and GPU profile](references/partitions.md)
and verify device type and memory before submission. Discover types with
`sinfo -o '%P %G'`. For example, request `--gpus=rtx_5000_ada:1` only where listed
and appropriate. Check the [queue comparison guide](references/gpu-partition-tactics.md).

Use a private/priority partition only with the required authorization.

Load a pinned compatible CUDA module before conda activation when the
selected software requires one; do not override a container or environment's supported CUDA
setup blindly.

For live candidate discovery, queue comparison and eligible pending-job partition changes,
see [GPU partition tactics](references/gpu-partition-tactics.md). Queue counts and start-time
estimates do not guarantee which eligible partition will start first.

### Interactive jobs

**Interactive work normally belongs in `devel`.** YCRC makes `devel` the **default partition for
`salloc`**, and interactive jobs are normally permitted on `devel` (or `gpu_devel` for a GPU).
Use another partition only when that interactive workload is explicitly authorized there.
Do not reach for `day` just because an interactive job wants more time or more cores; absent
such authorization, that is a signal to write a batch script.

YCRC's [VS Code guidance](https://docs.ycrc.yale.edu/clusters-at-yale/access/ood-vscode/)
specifies development partitions and warns that other sessions may be terminated.
Use the same precaution for Positron unless the site confirms another arrangement
for that workload. This is an inference for Positron.

Do not infer another coding client's partition policy from the Positron/VS Code rule.
Bouchet's `agent` partition has dated scheduler/QoS evidence for small, longer-lived allocations
in [the partition reference](references/partitions.md#bouchet). Use a partition authorized for
the actual workload and account; another researcher's special permission is not transferable.
Confirm CPU, memory and walltime requests rather than inferring them from partition limits.
In the helper-based route, choose or retain the allocation's job name and pass that same name
to both helpers; the SSH alias may differ.

[Size for concurrent work](references/agent-workflows.md#size-for-the-work-that-runs-concurrently).
Check the existing running and pending allocations, aggregate user and group limits, and
time left before requesting another. Count active tools, in-memory data, kernels and agents.
For an ordinary interactive work session, offer the permitted maximum for that partition
(typically six hours on YCRC `devel`). Use a short request for a trial. Size CPU and memory
for active work. Send heavy calculations to their own suitable batch partition. Request X11
only when needed. At setup’s end ask whether to keep working or release the exact reservation.
Check for other users of that allocation, running processes and workflow controllers first.

For a short, attended check an appropriately sized reservation might look like this.

```bash
salloc -p devel -c 1 --mem=2G -t 00:15:00
```

Verify the assigned compute host before starting tools. A holder shell can still be on login.
For ongoing work follow the [terminal](references/compute-terminal.md), [editor](references/editor-ssh-setup.md)
or [Desktop](references/agent-workflows.md#use-the-selected-route) steps. A reservation kept
in tmux retains its original end time. Confirm the remote process and the right chat separately.
For repeated installs or a blank panel, use the editor guide's troubleshooting before changing versions.

### Job monitoring

Check the recorded job before retrying. Match the cluster, job ID and paths. Compare exit
status and step logs with the actual expected results. Only cancel an identified job within scope.

| Command | Purpose |
|---------|---------|
| `squeue --me` | List your running/pending jobs |
| `sacct -j <id>` | Job status and resource usage |
| `jobstats <id>` | Efficiency metrics (CPU/memory utilization) |
| `scancel <id>` | Cancel a job |
| `sbatch --test-only script.sh` | Estimate queue start time without submitting |

### Failure triage before retrying

For a pending job, read its reason and requested resources before changing the request
(`squeue -j JOBID`, `scontrol show job JOBID`). A priority, dependency, reservation or
account/QoS limit is not evidence that the application needs more resources.

For a started job, inspect state, exit code, application/Slurm logs and accounting together:

```bash
sacct -j "$JOB_ID" --format=JobID,State,ExitCode,Elapsed,AllocCPUS,ReqMem,MaxRSS,TotalCPU
```

Keep relevant job **and step** rows (`.batch`, `.extern`, application steps and array
elements). Do not use `sacct -X` for utilization: it excludes the steps carrying those
statistics. `MaxRSS` is a maximum for an individual task in a step, not automatically the
sum of memory across MPI ranks or concurrent workers; it also does not measure GPU VRAM.
See [Slurm's accounting definitions](https://slurm.schedmd.com/sacct.html).

- **Host OOM:** check Slurm's OOM state/messages and host-RAM accounting; correct the RAM
  request or an understood application issue.
- **GPU OOM:** inspect the device-memory error, per-device VRAM and actual distribution
  support; adding host RAM alone does not solve it.
- **Timeout:** establish whether useful work progressed and size time for comparable work;
  a time limit is not a completed runtime measurement.
- **Storage quota/full filesystem:** [identify the affected quota](#reclaim-space-when-a-job-fails-or-the-user-asks). More RAM/time will
  not restore write capacity. Protect retained data before cleanup.
- **Application/input error:** diagnose the reported failure before changing resources.
- **Preemption/node failure:** confirm the cause and safe restart/resumption behavior;
  Slurm requeue does not supply application checkpointing.

Retry the affected work with a change supported by the diagnosis, preserving retained outputs
and dependencies. Avoid blind resource doubling or endless resubmission. Failed or missing
accounting remains unknown and cannot establish an adequate budget.

### Resource efficiency

Start with comparable successful jobs or earlier measurements this project already has.
Check tool version, inputs, workload, parameters, hardware and actual resource use. If these
are missing, use applicable tool guidance, then explain the estimate. Try a small representative
run first if uncertainty materially affects cost. Discuss large aggregate requests before launch.

At result review, [compare requested and measured resources](references/resource-learning.md).
Report a **specific next request with its reason** if the evidence warrants one.
Use existing notes when available. Otherwise give the researcher a short summary in chat.
Do not create per-run resource files, a notebook or a monitoring service.

### Job arrays

Use the project’s log directory and create it before submission. The example uses `logs/`.
Check that the sample list has exactly one valid entry for each task before submission.

For many similar jobs (e.g., processing multiple samples), use job arrays or Dead Simple
Queue (dsq) rather than submitting hundreds of individual jobs. Rate limit: **200 job
submissions per hour**.

Choose an explicit `%N` array cap, or dSQ's supported concurrency limit, from the agreed
aggregate CPU, host RAM, GPU, I/O and shared-database load. Multiply **per-element** resources
by the maximum simultaneous elements, including other active work. The example below uses
`%5` only illustratively: five elements × 4 CPUs and 16G request up to 20 CPUs and 80G
across the array, before other jobs. A GPU array similarly multiplies GPUs per element.

Give elements unique logs and outputs, and separate caches/temp paths where shared writes
would collide. Rerun only failed/incomplete elements after diagnosis and completion checks.
Bundle very short commands when scheduler startup overhead dominates; use observed task and
overhead costs rather than a universal minimum task duration.

```bash
#!/bin/bash
#SBATCH --array=1-50%5
#SBATCH --partition=day
#SBATCH --time=2:00:00
#SBATCH --cpus-per-task=4
#SBATCH --mem-per-cpu=4G
#SBATCH --output=logs/slurm-%A_%a.out

set -euo pipefail
: "${SLURM_ARRAY_TASK_ID:?Run as an array task}"
SAMPLE=$(sed -n "${SLURM_ARRAY_TASK_ID}p" samples.txt)
[[ "$SAMPLE" =~ [^[:space:]] ]] || { echo "Missing sample for this task" >&2; exit 1; }
# Process "$SAMPLE"
```

---

## 5. Partition Quick-Reference

See [the partition profile](references/partitions.md) for McCleary, Bouchet and Misha with
dated time limits, aggregate per-user resource limits, GPU types and current-verification commands.

**Quick summary for partition selection:**
- **General compute** → `day` (1-day limit, generous CPU/memory)
- **Long jobs** → `week` (7-day) or `long` (28-day, McCleary only)
- **GPU** → choose the documented hardware/VRAM requirement in `references/partitions.md`; Bouchet has mixed `gpu`, `gpu_h100`, `gpu_h200`, `gpu_rtx6000` and `gpu_b200`
- **Interactive/testing** → `devel` (6-hour limit, strict per-user caps)
- **YCGA data** → `ycga` on McCleary for eligible YCGA-related work; verify current access and limits
- **Big memory** → `bigmem` (up to 4 TiB/node on Bouchet)
- **Preemptable** → `scavenge` (free idle resources, may be killed)

---

## 6. Tool Resource Profiles

See [tool resource profiles](references/tool_profiles.md) for uncalibrated estimates,
applicability limits and pointers to dedicated tool guidance when separately installed. Version, database, parameters and
input scale/complexity determine applicability. Prefer comparable completed project evidence;
check available accounting after initial runs before adjusting (§4 Resource efficiency).

---

## 7. Environment Management

Start with the project's working setup. A module, existing Conda environment, R library,
container or another documented environment may already provide everything needed. On compute,
check the actual executable and version in the shell that will run the job. Repeat required
setup in the batch script. A working laptop or interactive session cannot establish batch access.

If something is missing, offer to help set it up. For Python or command-line tools, consult
`conda-env` when Conda fits. For an R project that uses or wants renv, consult `r-renv`.
These skills are available in Research Core. If absent, follow the project's instructions
or the site's [software guidance](https://docs.ycrc.yale.edu/clusters-at-yale/guides/conda/)
and explain any remaining gap. Agree changes before creating or modifying an environment.
Keep environments on persistent storage. Do installs and restores on compute. Validate a small
import or version check before submission. Skip environment setup during an unrelated connection test.

### Cluster-specific checks

For a new module-based wrapper, check the site's default environment with
[`module reset`](https://docs.ycrc.yale.edu/applications/modules/#unload) before loading
the project's required modules. Pin compatible versions for repeat runs. Avoid loading
two providers of the same tool. Verify the executable in the final environment.
If a container-backed module ignores arguments, inspect its documented invocation
and wrapper before retrying. Do not bypass its security controls.

---

## 8. Batch Processing with Snakemake

**Optional advanced workflow.** Skip this during setup. See [Snakemake](references/snakemake.md) for Slurm executor configuration,
per-rule resource specification, profile setup, and tmux usage.

**When to use Snakemake:** Fan-out/fan-in workflows (many samples through same steps) or
complex dependency graphs. For linear pipelines (A → B → C), a simple bash script with
checkpointing is fine.

**Resume principle:** Reuse a stage only when its expected outputs are complete for the intended
inputs, code and configuration. File existence alone does not establish completion. Use the workflow's
existing completion evidence; do not add a cache or checkpoint framework without a concrete need.

---

## 9. Data Transfer

First check whether the right files are already available at the destination. For a few files
use the site's [transfer options](https://docs.ycrc.yale.edu/data/transfer/) such as Open OnDemand
or an agreed SSH copy through the documented transfer host. For larger or repeated transfers,
offer Globus. Confirm the exact source, destination, selection and overwrite behavior before
each write. Keep existing files by default. Verify the intended copy before using it.

### Globus in brief

- **Browser.** Open [File Manager](https://app.globus.org/file-manager), choose Yale and
  complete sign-in. A collection is a storage location. For Bouchet, select `Yale CRC Bouchet HA`.
  Confirm the folder on each side and the files to copy. The researcher operates the web app.
- **Cluster terminal.** YCRC provides `module load Globus-CLI`. Check the available version
  and existing sign-in first. If needed, help start `globus login` and leave sign-in,
  consent and any codes with the researcher. See [Yale's guide](https://docs.ycrc.yale.edu/data/globus/).
- **Personal computer.** To use a local folder as a collection, offer
  [Globus Connect Personal for Mac, Windows or Linux](https://www.globus.org/globus-connect-personal).
  Limit access to the intended folders. Transfers between existing collections need no laptop installation.

For agent-operated transfers, follow the installed `globus-transfer` procedure when available.
Without it, help the researcher select the collections and exact paths in File Manager.
Review scope, conflicts and overwrite choices before they start the approved transfer.
Keep the task ID and [verify the entire selection](#archiving-to-free-cluster-space).
If verification is incomplete, report what remains and keep the source.
If unavailable, explain the browser steps and let the user operate them. Never treat a transfer
as permission to delete. For retention, follow [archive checks](#archiving-to-free-cluster-space).

---

## 10. YCGA Sequencing Data

For Yale Center for Genome Analysis deliveries, start with the notification and the
[current YCGA access and archive instructions](https://docs.ycrc.yale.edu/data/ycga-data/).
Confirm the delivery, authorized group and actual location on McCleary. Distinguish the
sequencing service's copy, group workspace and the project's retained copy. Protect
delivery links. Check the complete expected file list and integrity after retrieval.

The site gives overlapping timelines, including a six-month retention notice effective
March 31, 2026. Confirm this delivery's availability, archive coverage, costs and restore
time with YCGA before relying on it. Keep an approved independent copy of required data.
Check eligibility and limits before choosing McCleary's `ycga` partition for related
work. See [compute service charges](#compute-service-charges).

---

## 11. Interactive Command Conventions

Show the execution host and working directory. Use a foreground command for short checks so
the user sees output and errors. Run substantive work on allocated compute. For interactive
work that needs to survive a disconnect, use the [retained terminal](references/compute-terminal.md)
within the allocation. For unattended calculations use a batch job with a log and job ID.

Backgrounding a command with `&` frees the prompt. It provides neither an allocation nor
reliable disconnect protection. If background work is appropriate, capture output, track
the process and check its exit status before using results. Keep combined worker and thread
counts within the [CPU allocation](#choosing-the-cpu-layout) and budget memory and I/O.
Protect original inputs and existing outputs when compressing or transforming files.

---

## 12. Job Script Generation

For “help me run this analysis,” first check whether it already ran or is queued.
For a request to explain or draft, stop before submission.

1. Confirm the cluster, account, working directory, inputs, command, environment and
   expected results. Protect existing outputs. Use [previous measurements](#resource-efficiency)
   and the current [partition limits](references/partitions.md). Discuss substantial
   resource commitments or changes to the analysis before launching.
2. Adapt the project's wrapper or the [small example](#batch-script-template). Include
   the resources, environment setup, command and a job-specific log. Keep the scientific
   choices in the analysis. Show what will run and where results will go.
3. From a laptop, [stage the agreed files and verify the remote copy](references/local-ssh.md).
   From cluster compute, use the project in place. Submit the authorized job once from the
   verified directory. If the response is lost, check scheduler history, timestamps, paths
   and logs before retrying. Resolve ambiguity instead of risking a duplicate.
4. Give the researcher the cluster, job ID, working directory, log and expected outputs.
   Use the project's existing record if helpful. A concise message is enough otherwise.
   On return, use that information or ask only for a missing identifier.
5. [Check the job and its steps](#job-monitoring), exit status, logs and actual outputs.
   Confirm the expected files and a meaningful result check before dependent work.
   A scheduler success alone is insufficient. For failures, [diagnose before retrying](#failure-triage-before-retrying).
   For finished work, report what succeeded, any uncertainty and the next useful sizing
   adjustment. Retrieve files only within the approved transfer scope.

---

## 13. Policies

YCRC policy hard-values live at their topical homes; this index points to them so the
numbers have a single source of truth (update them there, not here):

- **Site-specific scratch purge, backups and quotas** (+ no environments / sole retained
  copies on scratch, no timestamp-gaming) — see §3 Storage policies; verify current allocation policy.
- **Job rate limit — 200 submissions/hour** — see §4 Job arrays.
- **Max 4 concurrent OOD interactive apps per user** — see §2 Open OnDemand.
- **McCleary staged transition / YCGA exception** — see §2 and current [YCRC migration guidance](https://docs.ycrc.yale.edu/clusters/grace-mccleary-decommission/).
- **Compute service charges** — see §4 [service-tier policy](#compute-service-charges); YCGA workload eligibility is in §10.
- **Module system** (`module load` / `module avail` / `module reset` for new wrappers) — see §7.
