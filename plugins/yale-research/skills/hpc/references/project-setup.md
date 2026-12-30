# Choose a setup for this project

Ask one short question at a time, with examples the researcher can choose from.
Reuse what the user already told you and what this project's instructions establish.
Skip settled questions. Offer “something else” and “help me decide” at every step.
A working login can serve several projects. Each project can use a different client,
provider, storage location and way of running jobs.

Before opening project content, [confirm access, data class and cluster/provider suitability](agent-workflows.md#before-opening-project-content).
This applies to first visits, returning users and direct links to a client guide.

## First visit

1. **What are you working on, and where are the files?** Mostly on this computer with
   an occasional big calculation, mostly on the cluster, or a mix? For a mixed project,
   agree which copy is authoritative and which inputs a job actually needs. A laptop
   figure project can stay local while a sequencing project stays beside its data on
   the cluster. Never move files simply to fit a recommendation.
2. **What access already works?** Mac, Windows or Linux? Which cluster? Browser only,
   working SSH, an existing remote project, or still waiting for an account? Preserve
   existing connections. Help the researcher complete only missing steps. They enter
   credentials, key passphrases and MFA themselves.
3. **How would you like to work?** Infer the preference from the conversation and
   working setup. If unclear, offer a Desktop app for local and remote chats, VS Code
   or Positron for code and data inspection, a browser, or a terminal with cluster
   modules. Explain one or two useful routes within that preference, with their
   advantages and limits. Someone already using Claude or Codex need not switch
   clients to get started. Keep Mac and Windows paths equally short.
4. **Which account and data rules apply here?** Compare an existing Claude or Codex
   account with a Yale-hosted model such as Qwen where available. Explain which
   provider gets prompts and file context, account requirements, tool access and any
   restrictions on these data. An app name alone cannot tell you which model runs.
   Reuse the access and data-suitability decision above. Resolve uncertainty before
   reading or sending project content.
5. **What needs to keep going when you close your laptop?** Nothing, a submitted
   calculation, or an interactive agent as well? Recommend a batch job for the
   calculation. If the agent itself must continue, explain a compute terminal
   retained in tmux and the chosen app's disconnect limits. For regular Desktop or
   editor SSH use, offer the regular three-helper setup for a retained reservation
   plus verified node lookup where supported, or the manual connection. Keep one stable
   connection name and the same persistent path. Ask how many tasks might run together
   and what they do. Four open chats, four test suites
   and four R sessions have different resource needs. [Size from measurements](agent-workflows.md#size-for-the-work-that-runs-concurrently),
   separately from the OS, interface and module.

## Decide where files belong

Read existing project and group guidance first. Ask only what affects this work.

- **Working files.** Local folder, persistent cluster project space, or another approved
  location? Confirm the actual path and access. Keep scratch for temporary work.
- **Shared inputs.** Group data directory, institutional database, project-specific
  files, or none? Confirm the approved input, version and permitted use. A readable
  neighboring directory is not permission to use it.
- **Retention.** What protects important results? An institutional archive, group
  file server or NAS, approved cloud storage, another arrangement, or unsure?
  Confirm backup, retention and recovery separately from the working copy. If unknown,
  flag what to check with the group. A disposable connection check can still proceed.
  Hold transfers, archival and cleanup until their own requirements are satisfied.

## Explain the choice and help carry it out

Give a short explanation in the researcher's terms. For example, “Your files stay in the
group's project folder. VS Code on your laptop opens that folder over SSH. The tools run
on a computer reserved by Slurm. The Claude extension uses the account we just chose.”
A login node can arrange the reservation and carry the connection. **Never start a
coding agent or its remote server on the login node.** Check the assigned compute host
before connecting the application. Local agents can send short scheduling commands.

Use the [chosen connection guide](agent-workflows.md#use-the-selected-route).
Preview changes and undo steps, carry out approved setup with the user, then
[test the actual interface](setup-validation.md). Explain how to start, disconnect,
reconnect and finish. Offer the [personalized plain-text instructions](agent-workflows.md#configure-the-chosen-route-and-practice-using-it)
for start, return, expiry and release. Ask where they want them, suggesting Desktop's
`Connecting to Bouchet.txt`, or use an existing local note. Create nothing automatically
and include no secrets. Keep project choices out of global defaults.

## Coming back

If the project is unclear, offer the known projects or a new one. Otherwise go straight
to the relevant check. Do not make the user repeat onboarding.

- **“My account was approved.”** Resume at the first incomplete check. Reuse the
  working key, alias or browser route.
- **“Did my analysis finish?”** Check the recorded job ID, accounting, exit status
  and expected outputs before proposing a retry. Losing SSH does not imply job failure.
- **“My window disconnected.”** Verify the allocation and time left. Reconnect to
  the same session if usable. If it ended, obtain a suitable new allocation, verify the
  new host identity and reuse the saved app connection and same persistent folder.
  Preserve other sessions. A failed or ambiguous lookup needs investigation before
  another reservation is requested.
- **“Where is my chat?”** Select the original conversation in that app's history.
  Check files, process and job separately. Retrieving a chat does not prove progress.
- **“This project has changed.”** Offer to keep its choices or revisit the affected
  ones. Confirm any access, account or transfer change before acting. Leave other
  projects alone.
