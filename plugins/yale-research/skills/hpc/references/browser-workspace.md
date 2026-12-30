# Use Bouchet from a browser

Open OnDemand (OOD) is Yale's web portal. Start with the project and ask: “Do you want
help understanding a job or file, or do you want an agent to work on your project?”
Open WebUI provides assistance and light analysis. Remote Desktop provides a Linux
workspace where the user can run a coding agent. Someone already working with an
assistant need not switch to WebUI. This route needs no laptop SSH, keys or proxy setup.

Before an assistant opens project content, [confirm its risk class and approval for the
cluster and chosen provider](agent-workflows.md#before-opening-project-content).
Stop if unclear. External models are subject to
[Yale's commercial-agent rules](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/#data-classification).

1. Check the chosen project and cluster account, then open [Bouchet Open OnDemand](https://ood-bouchet.ycrc.yale.edu/).
   Off campus, connect to Yale VPN first. The user handles NetID sign-in and Duo.
2. Check **My Interactive Sessions** for a usable existing session and its remaining time.
   Reopen a suitable session from its running card. Otherwise choose one of the paths
   below and request a short session sized for the work. Each app reserves Slurm resources.
   Use the shared [resource discussion](agent-workflows.md#size-for-the-work-that-runs-concurrently).

## Browser assistance

Choose [Open WebUI](https://docs.ycrc.yale.edu/ai/open-webui/) for learning Bouchet,
understanding a failed job, checking efficiency, quotas or files, and light analysis with
Yale-hosted assistance. Select **Interactive Apps → Open WebUI - LLM Chat Interface**,
request resources and choose **Connect to Open WebUI** when running. It signs in as the
user. The default YCRC model needs no commercial account or model-service payment.

Try a concrete question such as “Why did my job fail?” Built-in Bouchet tools inspect the
user's jobs, files, quotas and software. They cannot edit the repository or submit, cancel
or change jobs. **Code Interpreter** has different permissions: it can read accessible
inputs and write generated files only under `~/openwebui-outputs`. Select the needed Python
environment at launch, then check Code Interpreter in the chat's integrations menu. Yale's
current documentation says it is enabled by default. The November trial needed it enabled.

Only one WebUI session may run per user. Reuse it through **My Interactive Sessions**.
Saved chats, uploads and settings can return in later sessions. External models receive
the attachments and tool results supplied to them, so apply the service's data policy and
approvals. Custom Tools/Functions can have broader account access and are outside this
starter route. Check a file/job inspection and a generated output separately using the
[browser check](setup-validation.md#browser-assistance-and-browser-workspaces).

## Browser Remote Desktop

Choose **Interactive Apps → Remote Desktop** for a full Linux workspace in the browser.
Request a short eligible development allocation. Once it is running:

1. Choose **Launch Remote Desktop** on the session card and open a terminal inside it.
2. Compare `hostname -f` with the card's compute node and verify the exact running job.
   Never launch an agent in an unverified portal login shell.
3. Enter the persistent project and check `pwd -P`. This desktop already holds the
   allocation. Go straight to [Launch on allocated compute](compute-terminal.md#launch-on-allocated-compute).

If an old noVNC tab reports `Authentication failed`, return to **My Interactive Sessions**,
confirm that exact job is running and choose **Launch Remote Desktop** again on its card.
This opens a fresh connection to the same allocation. It does not reserve another one.

Before an optional practice job, check the queue and remaining capacity. OOD apps and other
jobs can share CPU, memory and submitted/running-job limits. If capacity is full, defer the
practice. If submission hits `QOSMaxSubmitJobPerUserLimit`, inspect the existing jobs and
wait for capacity. Release an exact owned session only when requested and after checking
its dependents. Do not change partitions or protections to
evade the limit. Remote Desktop's terminal passed the Mac fixture and same-allocation
reconnect. Its replacement allocation used the same physical node. See the
[dated results](setup-validation.md#what-was-tested) for scope and versions.

## Other portal tools

[Yale's portal guide](https://docs.ycrc.yale.edu/clusters-at-yale/access/ood/) also lists
editors, Jupyter, RStudio, a file browser and terminal links. These can fit an existing
workflow. Verify the execution host and project before launching an agent, and test an
editor's graphical panel separately from its terminal. The November Mac Code Server GUI
and session-card compute-shell link failed. Remote Desktop's terminal is the demonstrated
browser fallback. Native Windows browser operation remains untested.

## Return and finish

Re-enter through the running session card and check the time remaining and saved files.
After expiry, request a new suitable session only if needed and reopen the persistent
project. Check saved conversation history and batch results by job ID separately.

Closing a tab or signing out does not release its job. Save the work and leave the
reservation running unless release was requested. Before ending that exact owned session
through **My Interactive Sessions**, verify its job ID and check every dependent task.
Yale documents a general limit of four interactive apps, while WebUI permits only one
WebUI session. Keep the [short return note](project-setup.md#explain-the-choice-and-help-carry-it-out)
where the user can reach it after disconnecting. Official browser guidance checked
December 13, 2026. The dated trials do not establish overnight survival or a graphical-agent pass.
