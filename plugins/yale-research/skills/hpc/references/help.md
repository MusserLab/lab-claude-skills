# HPC

HPC (high-performance computing), included in Yale Research, helps set up and use clusters
at the Yale Center for Research Computing (YCRC) for an existing research project.
Yale Research also requires Research Core.

[First visit](project-setup.md#first-visit) · [Coming back](project-setup.md#coming-back) · [Compare routes](agent-workflows.md#choose-by-the-work)

For a question about HPC, explain the relevant choices without starting setup.
For a setup request, reuse settled choices and ask only what is missing for **this
project**. Infer the preferred interface or offer concrete options, then explain one
or two routes within that preference. Show proposed changes and help test the chosen
interface with disposable files. The user handles sign-in, MFA and account applications.
Keep a working connection. A different project can use another route. Before opening
project content, [confirm file access and data suitability](agent-workflows.md#before-opening-project-content).

| I want to… | Start here |
|---|---|
| Check whether a job finished, or understand a failure | [Job monitoring](../SKILL.md#job-monitoring) and [failure triage](../SKILL.md#failure-triage-before-retrying) |
| Check quota or scratch space | [Storage roles and checks](../SKILL.md#3-storage) |
| Transfer inputs or results | Use `globus-transfer` if available, or the fallback below |
| Submit an occasional job from this computer | [Local agent and SSH](local-ssh.md) |
| Use a browser | [Open WebUI or a working desktop](browser-workspace.md) |
| Keep an agent on compute or use a Yale module | [Compute terminal and tmux](compute-terminal.md) |
| Edit code or inspect data | [VS Code and Positron](editor-ssh-setup.md) |
| Manage several projects and chats | [Codex Desktop](codex-desktop-ssh.md) or [Claude Desktop Code](claude-desktop-ssh.md) |
| Set up or update a recurring SSH connection | [Retained reservation and node lookup](connection-helpers.md) |

For ongoing work the skill also covers storage, software environments, job scripts,
resource estimates from comparable runs, queue monitoring and optional workflows
such as [Snakemake](snakemake.md). Check site limits and current access. Keep agents,
remote app servers and intensive work off login nodes. Discuss scientific choices and
large requests. The browser, module and `agent`-partition examples are Bouchet-specific.
For another cluster, verify its available services and [partition policy](partitions.md).

A standalone HPC copy can still guide jobs and connections. Sibling transfer, environment
and security skills may be absent. Follow the project's existing instructions and official
service documentation instead. The [transfer options](../SKILL.md#9-data-transfer) keep the
same exact source/destination approval, overwrite and verification boundaries.
Do not assume a missing companion is installed or change project rules to work around
its absence.

Try “Help me choose how to work on Bouchet for this project” or “Check my existing
job and reopen the project without submitting a duplicate.”
