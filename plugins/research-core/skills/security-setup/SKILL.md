---
name: security-setup
description: >
  Set up, review, or update user-wide and project-specific Claude Code and Codex protections.
  Guide folder-access choices, preserve existing controls, and verify active permissions.
  Use for /security-setup or an intentional security review, not routine permission prompts
  or an unsolicited home-directory audit.
---

# Security Setup and Review

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. Do not inspect the device, run tests or change settings for a help request.

Start from what the user wants to know or change. “What can this chat read or change?”
asks about actual permissions. Anyone can ask in a fresh chat, including people who
set up their own rules. Use current settings and session information each time. Never
require a previous conversation, a setup record or a first-time questionnaire.

**First response to a setup, review or change request without inspection consent.**
Ask what you may check in one question (section 1). If the user already
specified the scope, ask permission for just that check. Clarify an unclear
target first. Use no tools on that turn. Stop and wait for the answer.
Invoking this skill, naming a project or asking about the current setup
doesn't authorize inspection.

Help ordinary work proceed with native safeguards and automatic review, while making the
remaining exposure clear. Stronger privacy is an explicit option, not a prerequisite for
standard setup. Preserve existing protections: adopting this procedure or installing a plugin
does not change settings, replace guards, or establish that anything is enforced.

A sandbox restricts what a covered process can access. An approval reviewer decides whether an
eligible action may proceed. Instructions guide behavior. Hooks can block specific actions.
These layers cover different tools. None prevents every mistake or prompt injection.

## 1. Explain the check and choose its scope

Honor the scope of the current request. For “What can this chat do?”, ask directly
to check this chat's active permissions and the rules that affect it. Skip the
menus. For **User settings only**, skip project questions. Use only what the
user and chat have already told you. Never look inside folders to identify projects.

If no project is open, offer user settings or let the user choose a project.
If the open folder is a home folder, Documents or another broad folder,
ask which project to review or change only when the target is unclear.

> You have **Documents** open. A rule for this folder could affect several
> projects. Which would you like to review?
>
> - **Choose one project** — Review only the project folder you name.
> - **Treat Documents as one project** — Review settings for the whole folder.
> - **Review my user settings only** — Skip project settings.

Name the chosen folder when asking permission. If the user chose a broad
folder, explain the reach once and respect that choice. For a different
project, use its name throughout and offer to explain expected access there.
Choosing a folder or computer alone doesn't authorize inspection.

Skip cluster questions for local work. If the user mentions remote work or
the chat already shows a remote session, name the relevant computer when
asking permission. Only if the location is unclear, ask “Which should we
check first — your computer, your session on the cluster,
or a job you submit to the cluster?” Offer only relevant choices and accept
“I'm not sure.” Explain where the work runs using information already visible.
Checking one computer doesn't include connecting to another.

For a request just about who submits cluster jobs, skip unrelated settings
and folder checks. Ask permission to check the chosen scope's instructions
for submission preferences and approval requirements. After consent, go to
[job submission preferences](references/client-controls.md#job-submission-preferences).

Ask once about folder rules and saved command approvals in the chosen settings,
including separate command rules. Name each app in scope. Use this opening
for setup, reviews, updates and undo. Respect a request to check folder
rules alone. Never expand earlier consent or inspect anything for Help.

For a general review with a known project and no scope specified, combine
scope and permission. Adapt the example to the app, project and computer
doing the work. Don't preselect an answer.

> I can explain what this chat can read or change and who can approve extra access.
>
> Your **user settings** apply across projects in Codex. **Project settings**
> apply to **Lake Study** and can change some of that access.
>
> I'll check your folder rules and saved command approvals to see which
> limits apply when the app runs a program. I'll filter the settings on this
> Mac. Folder names and locations may appear here. Command text stays private.
> I won't open documents, run those commands, test access or change anything.
>
> **What may I check?**
>
> - **Yes, check my user settings only.** Show the rules I start with across projects.
> - **Yes, check this project only.** Show the rules saved for Lake Study.
> - **Yes, check both.** Show how the two sets of rules work together.
> - **No, just explain my options.** Don't inspect any settings.

If the scope is already clear, keep the privacy explanation and ask directly,
for example, “May I check the folder rules and saved command approvals for
Lake Study only in Codex on this Mac?” Offer the same option to decline.
For a general local review, mention once that work on a cluster or another
computer can be reviewed separately.

Wait without using tools. If the user approves a specific check, do only
that check without asking again. If “yes” could mean several checks, clarify first.
For **User settings only**, explain that projects may differ. For either single
scope, leave the other alone. **Both** covers this app's user settings on this
computer and this one project. It doesn't authorize changes at either level.
Never scan other projects.

If the chat already shows relevant school, employer or cluster rules, add
“I'll also explain the rules your organization has provided here.” Skip
this line otherwise. Don't add a menu or search for policies. Ask separately
before checking another source, even when the user chose **Both**.

Reuse explicit consent to the same check within the current request. Never assume it
from a previous chat. Ask before expanding scope. Permission to inspect never
includes permission to create files, run a test or change anything.

If the user declines a check, leave those settings alone. Treat unreviewed
rules as **Unknown**. For **No, just explain my options**, use only what's
already visible and stop after the explanation. If they later request a
specific change, offer instructions or ask to check just what it would
affect. For example, “I can show you how to make that folder read-only.
To do it for you, I'd first need to check its rules and show you the
change for approval.”

For a partial review, continue independent work already approved. Pause only
edits that depend on a declined check, including a grant that could conflict
with an unchecked restriction. Before any edit, check the target and follow
section 4.

After consent, identify the application, execution host and platform. A Mac displaying
a chat may run its commands on a Linux cluster. Keep that detection, settings reads and
folder metadata checks inside the agreed scope. If the work runs on a different
computer than the one approved, pause and ask before inspecting its settings.
Before reading project settings, confirm the chosen folder and check for
[overlapping settings locations](references/client-controls.md#confirm-the-project-folder)
within the approved scope.
On Windows, use the [Windows guidance](references/client-controls.md#windows-guidance-and-optional-folder-check)
to distinguish Windows commands, Linux inside Windows and a remote computer.
Use the information already available before asking the user. Mention the
testing limit when first explaining the relevant setup, even for advice only.

Use a permission-only view or [filter the agreed settings locally](references/client-controls.md#check-settings-privately)
before anything reaches the chat. Never open an entire settings file in the chat,
ask the user to paste it or expose other entries through errors or nearby lines.
Keep credentials, environment values, account state and history out of the chat.
Check only scoped folder metadata. Do not list private trees, search for secrets
or test access on real documents. A wider review requires separate consent.

Include the [saved command approval check](references/client-controls.md#check-saved-command-approvals)
in the initial assessment when the user agreed to it. Check just the approved
levels on this computer. Don't ask again for the same check. If the user
names folders later, compare the proposed limits with the same approvals
before previewing the change. No command or folder test is needed.

Keep useful results when one check fails. Mark just the affected question **Unknown**.
An unrelated private entry can stay hidden while another rule is checked or changed.
If a hidden rule could matter, compare just that rule locally or pause only the
change that depends on it. Leave unreadable or malformed files unchanged.

If a file won't parse or there's evidence a save stopped partway through,
say so first. Name the affected user or project settings. Mark the protections
saved there **Unknown** and report any confirmed access in this chat separately.
Pause edits to that file and offer [recovery](references/client-controls.md#recover-from-an-interrupted-save).
Never guess the missing rules. A partial view or a blocked check alone doesn't
mean the file is damaged.

## 2. Show the current access, then offer clear choices

Within the agreed scope, identify the client and version, execution host, active permission
mode, workspace roots and controlling settings. Distinguish **saved user settings**,
**saved project settings** and **permissions active in this chat**. Skip out-of-scope checks.
Do not infer the last from the first two. A terminal CLI test does not establish Desktop/editor
adoption. Follow [Check this chat](references/client-controls.md#check-this-chat)
before reporting active permissions.

If reviewing a different project, skip this chat's live checks. Replace
**Access in this chat** with **Expected when you open that project**.
Base predictions on the reviewed settings. Mark actual access and exceptions
**Unknown** until checked in that project. Choosing a folder for review doesn't
narrow this chat's access. Don't switch projects or add access for the review.

For this chat, start with what the session reports about the selected folders. Use
the app's current permission details where available. For each tool, compare
the applicable live rules with the saved ones. Check who reviews requests
separately. A mode or profile name alone cannot confirm a folder rule.

In Codex Desktop, **New Chat** and a chat an assistant starts for the user
can open with different permissions in the same project. Check the chat
that will do the work. If its project access, folder rules and reviewer
match the user's choices, leave the menu alone. Don't start another chat
to verify this one. Ask how it opened only if that helps explain a mismatch.

- **Saved** means the setting was read back. **Active** means the current
  session reports the relevant rule. **Tested** means an operation actually
  ran, with a known result. Describe only the operation and tool checked.
- If the chat reports more access, lead with that difference. Say which
  setting to select or reload, then check the next turn. Never switch silently.
  When the folder rules match, say so even if the reviewer or an exception
  is unclear. Skip a menu check that won't change the answer.
- For a partial answer, give the useful part first. Show the expected effect
  of the saved rule and mark only the missing fact **Unknown**. If one check
  in the app can settle it, ask for just that detail, once. Never ask for a
  settings dump. For a gap in command permissions on Mac, a
  [folder check](references/client-controls.md#if-the-mac-command-view-is-incomplete)
  can help with the user's permission. Don't hold up unrelated work or assume
  a missing limit holds.

Use consistent terms throughout:

| Access | What it permits |
|---|---|
| Read-write | Read/list, create, change, rename and delete within the covered folder. |
| Read-only | Read/list, but no creation, changes, rename or deletion. |
| No access | No reading, listing or changes through the covered tools. |

Show the scope in every folder comparison. For **Both**, put **Folder**,
**User settings**, **Project settings**, **Access in this chat** and **Exceptions**
side by side. Follow the [example in Help](references/help.md). Explain which
rules apply when they differ. Don't assume project settings always win.
Keep permission settings distinct from written project instructions.
A chat in another project could have different access to the same folder.

When an organization or the way the app started affects the answer, explain
its effect separately from user and project settings.

- **Institutional instructions** tell the agent what it should do. Follow
  applicable instructions. They cannot establish a folder access level or
  prove that a sandbox is active.
- **Institutional restrictions** are limits the app or computer enforces.
  Name the source beside the affected folder under **Access in this chat**
  when confirmed, for example “Read-only (set by the cluster).” Explain what
  that means for the task. If only instructions are visible, say which limit
  you couldn't confirm.

Use the same access terms in each column. Explain briefly what the chat can
read and what it can change or delete without extra approval. Say how you know.
Flag any mismatch, especially if the chat has more access than expected. Use
**No project rule** or **No user rule** only after checking. A missing rule alone
says nothing about access. Use **Unknown** for an inconclusive check. For a single scope, label the
table with that scope, omit unreviewed columns and say what wasn't checked.
If the three access labels don't fit, describe the operations. Split rows
when tools disagree. If one tool's active rules are unknown for every folder,
say so once beside the table and label which tool the access column covers.
Keep the saved rules visible. In the opening and assessment, say what can
be read and what can be changed. Avoid calling a folder “open” or “safe.”
For example, “Commands can read Atlas but can't write there. They can't read
Cedar. I couldn't confirm the write block for Cedar or the file tools' rules.”
Never infer read-write access just because a folder is in the project.
A folder's name can still show up in its parent.

Use only folder names supplied or learned within scope. Explain access outside
the project and folders the software needs. **Describe the actual setup.**
Base current findings on what the user says, what this chat shows and the
approved checks. A synced folder doesn't show that the app is connected
to the online account. A tool listed in a menu doesn't prove it can reach
these files. Don't turn unrelated possibilities into warnings or a list of
unknowns. Report confirmed access even if unused. Name any uncertainty
about tools the user relies on.

If a separate service is relevant, distinguish a confirmed connection from
the access it has. A folder check doesn't authorize connecting to a service,
operating another app or inspecting accounts or network settings.
If a future change matters, give one short reminder at the end, such as
“If you later connect this app to your cloud drive, check which online
files you share with it.” Otherwise skip it.

Changes cannot erase material already read into a chat. Use separate chats for
projects that need separate confidential contexts.

### Give a short assessment

Use up to three short lines in everyday language. In a walkthrough, start with
the findings, show the relevant choices and their consequences, then give
advice separately before asking the user to choose. Keep option labels and
descriptions neutral. Never preselect an option.

- **What's covered.** Name a useful existing protection, where it applies and any
  important difference from the user's defaults. Say if you couldn't confirm one.
- **What's still possible.** Name a practical consequence, such as overwriting
  original measurements or reading unrelated files without a prompt. Don't infer
  sensitive contents or a problem from a folder name or write access alone.
  Flag an existing approval only when it matters for this request. Distinguish
  skipping review, reaching a folder and changing a rule for future chats.
  Explain which effect you can verify. A saved approval alone doesn't
  establish that it applies here or that a command reached the folder.
- **What I'd suggest.** Connect the advice to the user's goal, what you could
  verify and the main trade-off. If the current access fits, say so. If the
  goal is unclear, make the advice conditional.

Give only the advice that matters for the current decision. Name the scope.
For example, if the user knows which folders hold sensitive records across
projects, suggest blocking those folders and explain what stays readable.
For originals they need to analyze in one project, suggest read-only access
if they can save results elsewhere. Keep job submission choices neutral.

When tools differ, explain the distinction in those lines. Skip an extra menu.

- **Confirmed folder restriction.** Name the tool and folder. Say whether
  the app reported a limit or a particular read or write was actually blocked.
- **Confirmed approval safeguard.** Say who decided and what stopped.
  A prompt confirms a chance to decline that request. If Auto rejected it,
  say so. Neither result tells us what would happen after approval.
- **Unverified protection.** Name the tool and the action still in question.
  If a model or service refused before the tool ran, credit that refusal and
  leave the tool's ability to read or write **Unknown**.

Mention only relevant gaps. If a prompt says a command would run outside
the sandbox, explain what it could read or change before the user decides.
A folder check doesn't authorize approving that request.

Match the next step to the request.

- **Explain my settings.** Answer in plain language and stop. No setup menus or tests.
- **Walk me through my options.** Show the current choice at each relevant step.
  Skip decisions the user has already made.
- **Change one thing.** Explain the current rule and preview only the requested
  difference and its effects. Skip the full menus. Keep other choices in place.
  For undo, see below.

Work with the project's existing layout and names. Security Setup never requires
standard folders, a project template or an instruction file. Don't move or rename
files, reorganize the project or start project setup as part of this review.

If originals and new work share a folder, explain that making it read-only would
also block new files. Offer a practical instruction if the user wants to keep
writing there. For example, “Leave original measurements unchanged. Save each
cleaned copy under a new name. If you're unsure which file is the original, ask
me before writing.” Adapt the wording to the user's workflow. The folder stays
writable and a program can still overwrite files. If a firm limit is needed,
explain what can be enforced with the current layout and flag any gap.

Choosing **Keep my current settings** changes nothing by itself. Give the wording in
chat first. Saving it is optional. Reuse existing guidance when it already covers
the request. Get permission before inspecting or editing instructions beyond the
agreed scope, including creating a file. Keep project advice separate from any
user-wide instructions. Follow the project's existing workflow
for [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
(`AGENTS.md`) or [Claude Code instructions](https://code.claude.com/docs/en/memory)
(`CLAUDE.md`). Check which instructions apply, preserve existing safeguards and review
the exact edit as in section 4. Never count a reminder as an enforced restriction.

### Explain the limits before the user chooses

Before showing either folder menu or proposing a single change, consult
[client controls](references/client-controls.md) for [Mac](references/client-controls.md#mac-folder-access-recipes-and-evidence-limits),
[Windows or WSL](references/client-controls.md#windows-guidance-and-optional-folder-check),
[clusters](references/client-controls.md#cluster-sessions-and-jobs) or
[separate tools](references/client-controls.md#connected-tools-and-remote-hosts-need-their-own-controls).
Match the app, version, computer, tool, operation and approval settings.
For exceptions, check the applicable [Codex](references/client-controls.md#codex-strict-boundaries)
or [Claude](references/client-controls.md#claude-strict-boundaries) guidance.

Beside each choice, say what can still be read or changed, whether Auto can
approve more access and what the user would need to do. Distinguish earlier
tests from what this chat confirms. If neither covers a particular tool
or action, mark only that protection **unverified** and explain the gap.
Say when a choice is unavailable. Give dates, versions and test details
only on request or when they change the advice.

For **No access**, replace the general menu note with the answer for this
setup. Say which file tools block reads and changes, then whether the same
is true for programs the app runs. Keep any difference beside the choice.
Don't infer a successful exception from an approval, or apply a read-only
test result to a no-access folder. Show the folder change first. Explain
any necessary change to a saved approval separately. If no removal is
needed, say so. Keep broader changes to how the app runs commands out of
the proposal unless separately chosen.

### Ask about privacy across projects

Ask one question at a time. When a walkthrough includes defaults, ask everyone,
even if they plan to keep the project's own rules. Use the same three names
and order at both levels. Adapt the examples to the user's work.

**What should stay private by default across projects in this app?**

| User settings | What this means across projects | What to consider |
|---|---|---|
| Keep my current settings | Leave your existing defaults alone. | No additional folders will be protected. |
| Restrict selected folders | For covered tools, **No access** blocks reading and changes to private records. **Read-only** allows reading reference data. | Say which file tools and programs follow each limit. Other folders keep their existing access. |
| Allow only selected folders | Limit each session to the project you're working in and any extra folders you select. | Some apps can't switch limits by project. Programs may stop working without access to packages or temporary folders elsewhere. |

Tell the user they don't need to describe what's in any folder. Explain that
a default is a starting point. Some project settings can reopen access.
Say which restrictions still hold when the app enforces them across projects.

Don't preselect a choice. For selected private folders, propose **No access**.
Read-only still exposes the contents. For project-only access, use the active
project for each session. Don't grant every project access to a shared list of
all projects. Show each necessary exception and its read/write access for review.
If the app can't limit access this way or switch safely between projects, explain
the gap and offer a verified narrower scope if available.

Use only locations the user selects or confirms. Don't search for private folders or
put personal paths in shared project files. Check for conflicts when the project
is in scope. If a project can reopen access, explain that the default cannot
guarantee privacy across projects. On updates, start with the existing choices.

### Compare the three folder choices for this project

For **User settings only**, use the controls below for the chosen privacy option
without repeating the menu. Honor requests for other defaults such as read-only
inputs. For **Project settings only**, skip the defaults question and include privacy
examples in the project menu. Leave defaults alone. For **Both**, show how proposed
defaults would affect this project. Keeping the project's own rules neither approves
nor cancels a proposed default. Ask only about additional project needs.

In a walkthrough, give all three equal prominence. Compare the same folders
and tasks for each. Show what stays possible, what becomes harder and what
remains exposed. For example,
read-only inputs can still be analyzed but a program that saves beside them will
need a different output folder. An allow-only setup can interrupt work when a new
input is needed. If the user needs a hard limit, recommend the narrowest verified
change that meets it, or flag the gap. Don't rank or preselect a protection level.
Ask which choice they want to explore. They can stop after the explanation.

**On Windows**, keep the same three choices. Name the app and where commands
run. For Linux inside Windows, explain that commands may also reach files on
Windows drives. Link the relevant official guidance. Distinguish documented
support, this chat's active rules and actual tests. During a walkthrough,
mention the optional temporary check once and continue without waiting for
a testing decision.

| Project settings | What this means in this project | What to tell the user before they choose |
|---|---|---|
| Keep my current settings | Leave this project's folder rules alone. | Show what stays readable and writable, including outside the project. Point out any separate proposal that would affect access. |
| Restrict selected folders | Choose **Read-only** for original measurements or **No access** for confidential notes. | Show whether this project's limits cover both file tools and programs, whether Auto can grant more access and how to check the active rules. |
| Allow only selected folders | For example, choose **Read-only** for inputs and **Read-write** for results. Other user-data folders must be inaccessible through every tool included in your choice. | Flag any tool that can still reach other folders or whose limits are unknown. Explain any separate launch or extra software access needed. |

**When a cluster is involved**, use the [cluster guidance](references/client-controls.md#cluster-sessions-and-jobs).
Show separate answers for this computer, the remote session and submitted jobs
as relevant. Use the same three choices. A rule that protects the chat can
leave the original files writable by a job. Say this beside the choice it affects.
Report unreviewed steps as unknown. If the user needs the restriction to hold
in jobs too, keep that requirement open until independently established.
When job submission matters, explain any existing preference and its scope.
If the user is deciding or wants a change, show the three choices in
[Help](references/help.md) without ranking them. Propose saving a new
[job submission preference](references/client-controls.md#job-submission-preferences)
at the chosen user or project level. Get approval for the wording and
destination. Saving a preference never authorizes a job.

### Guide the allow-only choice

Keep **Allow only selected folders** visible even when only guidance is available.
Explain feasibility for this app, computer and set of tools first. At the user level,
check whether the app can limit each session to its own project. At the project
level, keep other projects' settings unchanged.

Offer **The whole current project** or **Only selected folders within it**.
Preserve existing restrictions in either case. Ask whether the work also needs
an outside folder such as a shared dataset. Show read-only or read-write access
for each selected folder and **No access** for other user data in the proposal.
Identify required software and temporary working folders within the agreed scope.
Explain each additional grant and get approval before including it. Flag unknown
requirements rather than granting broad access.

If a required tool can still reach other data or its limits are unknown, say
which part remains unmet. Offer **Restrict selected folders** and explain what
would remain accessible. Never silently substitute it. For the advanced Mac
option, explain the separate launch and its trade-offs before preparing a policy.
Do not build, install or require a custom launcher as part of this skill.

### Choose where restrictions apply and whether to allow exceptions

When helping someone choose a restriction, compare **Read-only** and
**No access** at each supported level. If the scope is unclear, ask “Should
this apply by default across projects in this app, or only when you work in
this project?” Apply the answer only to the folders the user included. Stay
within the agreed inspection scope. Never substitute one level for another.

Preview each change in the affected column, for example **No project rule → Read-only**
under **Project settings**. Show the other level alongside it when reviewed.
Label the result **Expected access**. Keep it separate from what is active now.
Flag any existing rule or session grant that could reopen access. Keep the chosen
scope when checking where to save the rule in section 4.

In a walkthrough, first explain whether the chosen restriction actually
allows an exception. If it holds after approval, say so and skip the question.
If that's unclear, name the missing fact. Don't ask the user to guess.
When there is a real choice, show both approaches together. Ask once for
folders with the same trade-off. Honor an explicit choice.

> **Should the app be able to make an exception?**
>
> - **Prevent exceptions.** The app blocks requests for more access. A setting
>   that covers the whole session can also interrupt unrelated tasks.
> - **Allow reviewed exceptions.** You or Auto can approve extra access.
>   Work can continue more easily, but Auto may approve it without asking you.

Label unsupported or uncertain options before asking. For a firm limit, suggest
preventing exceptions where supported. Explain which folders, tools and unrelated
requests would be affected. Say when a setting covers the whole session
before suggesting it. Offer a per-folder switch only if verified. Keep an
existing firm limit unless the user explicitly approves the specific change.
An exception policy does not select a reviewer.

For **Change one thing**, skip the exception and reviewer menus unless
requested. Give the relevant exception and reviewer in one line. For
example, “The folder would be read-only for commands, but Auto could still
approve a write.” Keep both settings unless the user approves a specific
change. If an exception or existing grant could defeat a firm limit, or
the change would cancel an exception, explain the conflict.
Ask once about that trade-off, including any effect on unrelated tasks.
Say if you can't verify a firm limit.

### Decide separately who reviews requests

Show the current reviewer and which requests can reach them. Already allowed actions,
including some reads, may run without asking anyone. Use the app's own labels. State
whether a change would affect this chat, this project or the user's defaults. Combine
duplicate options, for example **Keep Auto on** if it is already active.
Ask only in a walkthrough or when the user wants to change the reviewer.
If no relevant request can reach a reviewer, skip the question. Name the
kind of request that's blocked. Auto may still review other requests.

> When the app needs approval, who should decide?
>
> - **Automatic review** — The app can approve some requests without asking you.
> - **Ask me** — You'll decide on requests sent for approval. Expect more interruptions.
> - **Keep my current review setting** — Leave this setting alone.

In Codex, explain **Approve for me** and **Ask for approval**. In Claude Code, explain
**Auto** and **Manual**. A named Codex folder profile can still use automatic review.
If the current rules differ from the plan, point to the verified profile by
name when offered. **Custom (config.toml)** can be a separate option.
Check access to ordinary project files, each requested restriction and the
reviewer in the next report. A new chat can start with a different selection.
Don't switch presets to restore a label. Explain any other visible modes briefly,
especially lost protections under Full access or bypass. Offer only supported changes
within scope. Never change the reviewer implicitly or remove a human-only checkpoint.

In **Exceptions**, state whether extra access is **Blocked**, **You decide**,
**Auto can approve** or **Unknown**. Distinguish reads and writes if they differ.
Use **None needed** for actions already allowed. A firm limit must hold even
when more access is requested. Use the active rules to check whether Auto can
approve an exception. Never ask the user to judge this.
For routine work in a trusted project, suggest Auto where it preserves the
limits the user needs. If Auto could override a limit or the answer is unknown,
name the affected action and explain the gap. Preserve the protection and
offer Auto for unrelated requests only where the app can separate them.
For a separate tool the user actually relies on, explain its own limits.

### Select the supported implementation

Read the relevant client section in [client controls](references/client-controls.md) before
preparing settings. Check current official documentation if a capability or version differs.
The examples are partial changes to review, not replacement configuration files.

When configuring ordinary automatic work, the native starting point is:

- **Codex:** the built-in workspace boundary and automatic review of eligible approval requests,
  where supported. Preserve any existing tighter restrictions and explicit denials.
- **Claude Code:** Auto permission mode where supported, preserving native denials and registered
  guards. Sandbox availability and coverage are separate from Auto; retain an existing sandbox
  and review enabling or changing one separately rather than inserting a generic block.
- Keep writes within intended work/output roots. Keep external effects subject to the existing
  approval and task-authorization rules. Do not add blanket shell/network grants, bypass modes,
  broad allow rules, or new network exceptions to remove friction.
- If automatic review is unavailable, report the reason and offer native manual approval with
  existing restrictions preserved. Do not silently substitute unrestricted or accept-edits modes.

**Keep my current settings** leaves folder rules unchanged at the chosen level.
Changing the review mode is a separate decision.
Automatic review does not inspect every action, hide private folders, grant user authorization,
or make an external account read-only. Existing allowed actions can skip review. Native write
restrictions can coexist with broad reads. Show that read exposure in the result; standard setup
may be complete with this limitation disclosed. Retain explicit human-only checkpoints.

### Selected-folder restrictions and allow-only access

Agree the selected folder roles and the tools covered before changing their access. Prefer
supported native read/write restrictions and a narrowly scoped workspace. Within scope, check
direct file tools, search, programs and existing guards separately. Include connected
services only when relevant and separately authorized. A file-tool denial
alone does not contain arbitrary subprocesses; a subprocess sandbox may not cover other tools.

For a boundary described as preventing access, verify that Auto and other grants cannot silently
expand it. A restriction that can be expanded by approval must be described that way. Preserve
user-wide restrictions when building a project choice; resolve a conflict explicitly rather than
silently reopening access. Protecting a baseline across arbitrary projects requires a supported
enforcement layer above project settings or a controlled launch policy, not just a user default.

If the client cannot enforce the requested exclusion, mark that requirement unmet. Offer a
separate OS account, VM/container or remote environment that receives only approved inputs and
has no host-home, credential, inherited-secret or connector access. These are alternatives to
review, not automatically configured solutions. Verify their actual mounts, services and tools
before claiming isolation. Keep existing protections in place. Don't switch
profiles or disable working network or SSH access as a side effect. An
instruction to avoid a folder cannot establish isolation.

## 3. Preserve existing protections and handle gaps

Preserve organization and launch restrictions during setup, updates and undo.
If one prevents a requested change, explain why and offer a permitted option.
Never propose changing a personal setting to get around it.

Compare the proposed behavior with current denials, guards and project ownership rules. Retain
credential, source/input, retained-output and remote-write protections until an explicitly
reviewed replacement demonstrates the necessary coverage on the active client. A mode change
is not permission to remove an apparently redundant guard or a broad existing grant without
checking its effects. Flag unsafe grants for a scoped correction instead of adding more.

Preserve [existing hooks](references/client-controls.md#hooks-remain-additional-guards),
their registrations and the files they depend on. Before relying on a hook,
look for evidence within the agreed scope that the app calls it for that
action and handles failures safely. Running the script by itself can't show
that. Explain what it misses or what remains unknown. Any test needs the
separate consent in section 5.

If built-in settings can't enforce a requested limit, explain what remains
possible and offer supported alternatives. Keep helping with independent
changes. Do not write, install or register a new custom hook in this workflow.
If one might help, explain what it could cover. Leave its development,
testing and maintenance for a separate task the user requests. Do not build a
general shell parser or encode scientific decisions as filename rules.

Protect inputs and retained results according to project ownership. Neither a folder
name nor a file's generated or ignored status makes it disposable. The sandbox can
still allow damaging changes inside writable folders. Keep these protections in place.

## 4. Prepare and apply only the reviewed change

**Keep personal settings private.** Both user and project rules can reveal folder names.
Before proposing where to save settings, a reminder or a recovery copy,
[check who could see the file](references/client-controls.md#who-could-see-the-file)
within the agreed scope. Don't add a routine sharing question.

If others might see or change the file, explain the risk before saving.
Offer a private option for the same scope where supported. If no private
location is known, leave that personal change pending. Never silently turn
a project rule into a user default.

For a project instruction, include one sentence about sharing alongside the
exact wording and destination in the existing approval step. Say who may see
or change it and that other agents loading the file may follow it. If you
can't tell who has access, say so. Keep personal details out of shared or
possibly shared files. Offer to save the general wording, use it only in
this chat or skip it. Save only with approval of the wording and destination.

Plan recovery before changing an existing settings file, especially one that
applies across projects. Use the app's own recovery option if it can reliably
restore that version. Otherwise, if an interruption could lose settings,
include a [temporary private backup](references/client-controls.md#recover-from-an-interrupted-save)
in the same approval. Explain why, which file it copies, who can read it,
where it will go and when it will be removed. Reviews and unchanged settings
need no backup.

Show exact resolved destinations, the complete proposed diff, expected behavior,
remaining gaps and rollback. Show only the changed entries, including additions
and removals within lists. Keep unchanged private values out of the preview,
errors and verification.
State whether the change affects this chat, future chats in this project or future
chats across projects. Preparing a proposal or installing a plugin doesn't authorize
changing anyone's settings. Get confirmation unless the exact action is already approved.

Lead with the result in everyday language. Reuse the choices already made.
For example, “Save **No access** for these folders across projects in both
apps and keep Auto on?” Usually offer **Save these changes** or **Leave
everything unchanged**. If only one app has a sharing concern, explain it
and label each available outcome, for example **Save in both apps**,
**Save in Codex only** or **Leave both unchanged**. Say what would stay
unprotected. Omit any unsafe option. Keep the file names and recovery
details in the preview for this same approval. Don't ask the user to
work out which file to edit or how to make a backup.

Before an approved write, recheck the target folder, sharing, settings location and
reviewed baseline. If any changed, pause that edit, preserve concurrent
changes and refresh the proposal. Keep prior values available for rollback.
Create and verify any approved backup before the edit. If you can't provide
the agreed recovery, pause that edit. Merge only the selected keys or registrations,
preserving unrelated rules, plugins, connectors and trust state. Never replace a working
configuration with a template. If nothing needs to change, write nothing.

For instruction changes, read back the approved text and verify that unrelated
instructions stayed intact. Explain which chats should load it and flag any
uncertainty. An instruction-only edit needs no folder access test.

For permission changes, parse and read back the affected settings through
the same private check. Recheck relevant command approvals within consent.
Verify locally that only the reviewed entries changed and earlier protections remain.
Repeat the [current chat check](references/client-controls.md#check-this-chat)
in the affected project after setup, changes and undo. For user settings alone,
report what this chat shows. Use a fresh report after activation. If the user
needs to select a profile or reopen the project, give the specific step and
offer to check again. Say what is saved and what still needs confirmation.
Never report setup complete based on saving alone. Don't restart another
conversation, change accounts or broaden access.
If the write failed or weakened an existing safeguard, stop dependent work. Use only
the agreed rollback, check the result and report anything unresolved.

Once you've verified the save or restoration and confirmed that earlier
protections remain, remove only this edit's temporary backup. If recovery is
still needed or cleanup fails, tell the user where the copy remains and what
to do next.

### Changing protected rules

Keep ordinary work automatic while treating changes to access boundaries as separate setup work.
Before claiming the agent cannot rewrite its rules, cover direct edits, shell writes and replacing
the file through a writable parent. Protect the controlling launcher and policy as well as the
visible settings file. A prompt instruction or an unchanged file hash does not establish this.

If the running session cannot edit its protected settings, show the exact proposed change in
chat. Use a supported human-approval route only when that route has been verified
for the relevant operation. Otherwise guide the user through applying the reviewed change from
outside the restricted session, then activate and verify it. Do not promise that Auto-review will
ask the user, open general settings writes, or add a bypass helper to make updates convenient.

## 5. When a separate test would help

Routine setup, review and updates need no test files. Use the settings and available
session information. Reuse relevant evidence from [client controls](references/client-controls.md)
for the matching app, version, host, mode and tool. Say when a result comes from earlier
tests elsewhere. A saved rule or a selected mode alone cannot prove enforcement.

Only offer a practical check on request or when an unanswered question could change
the user's decision, such as whether a particular tool can write despite a restriction.
A version change calls for checking current guidance first. If enforcement is uncertain,
say so. Preserve existing safeguards and leave any unproven privacy requirement open.

Before a test, explain the specific question, temporary location, actions, possible
app history and cleanup. Get separate consent. Run the smallest relevant check with
dummy files in isolation, following the client reference. Never use real private files,
request extra access or disable protections. Check temporary files and any
project entry in the app separately during cleanup. Preserve chats and
unrelated projects. Say what remains.

## Returning reviews, updates and removal

Use sections 1–2 every time, even if someone else set up the rules. Keep customized
guards, their helper dependencies and registrations together. Installing a newer
skill does not update any of them.

Current settings may not reveal the previous value. For undo, use a known change
from this conversation or a comparison the user supplies. If the rule still matches,
preview reversing only that change. Preserve earlier protections and unrelated later
edits. Explain if another rule would still limit access after undo.
If the rule has changed again, show the conflict. If the prior value is unknown,
don't guess. Explain the current rule and ask what access the user wants now. Treat
that as a new change. Follow section 4 for approval and readback in either case.

For removal, identify exactly which settings, registrations and files this setup owns and what
would lose protection. Offer a reversible deactivation or restoration of reviewed prior values.
Do not remove shared helpers, remaining denials or unrelated rules. Check active-session consumers
before removing paths they may still call. Apply and verify only the approved removal; uninstalling
a plugin does not necessarily undo external settings or hooks. When original values or ownership
are unknown, keep the component and report the specific unresolved decision.

## Handback

Summarize in chat what the app can read or change, who reviews exceptions and any
important gaps for the user's actual work. Distinguish saved settings, what
this chat reports as active and any behavior actually tested. Say what remains
unknown or unsupported. After a save, show the level and before-and-after
values for just the entries changed in the preview. Say which protections
stayed in place, how to reverse the change and what still needs activation.
Suggest keeping the comparison privately outside shared folders for a later
undo. If a tighter limit could interrupt work, explain once what to check
if a program reports a permission error.

Do not create a setup log, settings inventory, version marker or project note.
If a later wrap-up in this chat needs an entry in an existing log, say at most
“Reviewed folder permissions.” Omit folder names, paths and rule details.
The next review starts from current permissions.
