# Keep this project local and send occasional jobs to the cluster

Example: “My figures and analysis are on my laptop. Help me run one larger calculation
on Bouchet.” Keep the project and current agent on the laptop. The agent uses short SSH
calls for agreed inspection, staging, submission and status. Slurm runs the calculation
on compute. Desktop SSH instead puts the agent in a cluster project. Before reading
project content, [confirm file access and data suitability](agent-workflows.md#before-opening-project-content).

1. Reuse the project's client, account and working login, or [establish access](agent-workflows.md#establish-access-and-the-actual-execution-host).
   Connect to Yale VPN first when off campus. The user handles credentials and MFA.
   On Mac/Linux, help review [SSH reuse](agent-workflows.md#reuse-a-duo-authenticated-connection),
   then have the user open the attended login and answer Duo. Check the shared connection
   from the agent's actual client before making repeated calls. On native Windows, group
   approved commands into fewer attended connections. Offer WSL only by preference and
   verify its actual use. Verify the cluster, account and remote working path. Login
   can accept short scheduling commands, never the calculation or an agent/server.
2. Agree which script and inputs are needed, the remote locations, expected outputs and
   suitable resources. Reuse matching remote files. Show missing files' exact source,
   destination, scope and overwrite behavior and obtain the required transfer approval.
   Use `globus-transfer` where applicable. If unavailable, use the [documented transfer options](../SKILL.md#9-data-transfer)
   within the same approval and verification boundaries. Confirm the remote copy.
   Stop on an uncertain mapping or divergent copy.
3. Help prepare and submit the authorized job once, checking current capacity and limits.
   If an environment must be created on compute, arrange that in an appropriately sized
   allocation or small batch job rather than on login. Record cluster, job ID, output path
   and expected result. If the submission response is lost, establish whether Slurm
   accepted it before retrying. A failed or empty lookup alone may not settle that question.
4. **“Did yesterday's job finish?”** Use that record without repeating onboarding. Check
   `squeue -j JOB_ID` or `sacct -j JOB_ID` with the actual number, exit status and expected
   results. Investigate failure or missing output before retrying. Report where the
   result lives and carry out retrieval only within its exact transfer approval.

For a first connection check, offer the [disposable exercise](setup-validation.md#coding-agent-fixture)
in isolated local and remote folders. Check the local edit/tests and remote copy
separately. The practice Slurm submission is optional. Check aggregate CPU, memory and
submitted-job capacity first, including any holder; defer if there is no room.
This needs no project migration, Git setup, remote agent, interactive holder
or tmux. For retained research, follow the project's code and input requirements, confirm
that the remote code and inputs match, and respect scientific and resource decisions.
[Use the project's existing workflow](../SKILL.md#project-organization-on-the-cluster), with or without Git.
Separately adopted checkpoint rules still apply to retained science. If required evidence
is missing, offer a provisional connection check or stop for the project's decision.
Do not initialize Git or substitute a different checkpoint automatically.

After Slurm accepts the job it can continue with the laptop closed. The local agent
cannot keep working there while it is closed. Authentication expiry stops further SSH
calls and returns MFA to the user. Losing SSH does not establish job failure. A local
sandbox does not constrain remote commands. Remote permissions and scheduler rules still
apply. This recipe creates no ongoing monitor or service. Offer [personalized instructions](agent-workflows.md#configure-the-chosen-route-and-practice-using-it)
for returning to this project and checking its recorded jobs, without creating a file automatically.
