# Security Setup

This Research Core skill explains which folders this chat can read or change and who
can approve extra access. It starts with the tools you use. A folder check
doesn't inspect your network or accounts.

**Auto** means the app can approve some requests without asking you.
Claude Code calls it **Auto**. In Codex, **Approve for me** uses it,
and a custom folder profile can too.
Folder rules are separate. Actions already allowed can run without review.

You can use Security Setup any time, even in a new chat or if you set up your
permissions another way. It starts with the settings you have now.

- **“What can this chat read or change?”** Get a short explanation and stop there.
- **“Walk me through my options.”** See your current choices and what each alternative would change.
- **“Make this folder read-only.”** Review just that change and keep your other protections.

Your **user settings** are the starting point for all projects in this app.
**Project settings** apply only to this project. They can limit access further.
In Codex, a trusted project can also reopen access. In Claude Code, an explicit
block at either level normally wins. The skill explains [which rules apply](client-controls.md#user-defaults-project-choices-and-the-active-session)
or what it couldn't confirm.

These settings apply to the computer where your work runs. If you also work
on a cluster or another computer, we can review its protections separately.

For a general review with a project open, the skill explains what the check
would reveal and asks **“What may I check?”** You can approve **user settings
only**, **this project only** or **both**. Choosing one keeps the other out
of the review. If you've already named the settings, it asks permission for
just that check.

Choose **“No, just explain my options”** to skip inspection. You can still
get instructions for a change. The skill won't apply it without checking
the rules it would affect and getting your approval.

The first question covers folder rules and saved command approvals.
An approval can let a program run without asking again. The folder rule
can still block it. The skill checks whether a saved approval affects
the folders you chose. You can ask to check folder rules alone.

The skill filters the settings where you work. Folder names and locations
may appear in the chat. Command text stays private. The skill doesn't run
the saved commands or open your documents. Testing access and changing
settings each need separate permission.

If the skill can't check one rule safely, it tells you what's unknown and
continues with what it can check. For example, a private login value can stay
hidden while you make a folder read-only. A file it can't read safely stays unchanged.

For the open project, it compares saved rules with what this chat can read and
change. It explains who can approve extra access and flags anything it can't
confirm. If you ask for options, you'll see what each would change. The skill
then suggests what fits your work, including when to leave things as they are.
An explanation creates no files. The skill keeps no separate setup record.

**Saved** means the rule is in your settings. **Active** means this chat
reports the rule for the folder and tool you're using. **Tested** means
someone tried a specific action and checked the result. You don't have to
create test files to review your settings.

Here's an example of a review of both levels for commands run in this chat.
**Access in this chat** shows what the app reports before any extra approval.

| Folder | User settings | Project settings | Access in this chat | Exceptions |
|---|---|---|---|---|
| Private records | No access | No project rule | No access | Blocked |
| Original measurements | Read-write | Read-only | Read-only | Auto can approve writes |
| Results | Read-write | No project rule | Read-write | None needed |
| Field notes | No user rule | No access | Unknown | Unknown |

Here's how the skill might explain the table if you want to analyze the
originals without changing them.

> **What's covered.** Commands can't read or change Private records. They can
> read Original measurements and save new work in Results.
>
> **What's still possible.** Auto could approve a change to the originals
> without asking you. I couldn't confirm whether this chat blocks access
> to Field notes.
>
> **What I'd suggest.** I'd check whether we can block exceptions for changes
> to the originals in this project and keep Auto for other work. I'll tell
> you if that would interrupt other tasks too.

The read-only rule for the originals applies only in this project. To check a
missing detail, the skill might ask which option is selected below the message
box. You won't need to share the rest of your settings.

In [Codex Desktop on a Mac](client-controls.md#mac-desktop-folder-checks),
**New Chat** can pick up your saved folder rules (your profile) automatically.
A chat an assistant starts for you can open with different permissions,
even in the same project. Auto can be on in both. The skill checks whether
that chat can edit your project, which folders are blocked and who reviews
requests. If all three match your choices, there's nothing to switch.

If your Mac doesn't show all the rules for commands, the skill can ask your
permission to check one folder without looking inside or creating a file.
This tells you what the Mac reports for commands here. Claude's built-in
file tools and folders inside that folder may have different rules.

**What if I opened Documents?** You can choose one project, treat all of
Documents as one project or review just your user settings. The skill asks
only if it's unclear which folder you mean. It won't browse your folders to
find projects. With no project open, you can still review your user settings
or choose a project.

Choosing a different project for review leaves this chat's access unchanged.
The skill explains what to expect there. Once you open that project, it can
check which rules are active.

**What if my school or employer also sets rules?** The skill explains them
when they affect your work. An instruction to leave original files alone
tells the agent what to do. The folder might still be writable. A read-only
restriction blocks changes through the tools it covers.

For example, a cluster might give this chat read-only access to a shared
folder, even if neither of your settings files mentions it. The skill shows
“Read-only (set by the cluster)” beside that folder. A separate job may have
different access. The skill asks before checking another source.

**What does No access mean?** A tool covered by the rule can't list, read
or change files in that folder. You'll see one answer for files the app
opens directly and another for programs it runs if their access differs.
The skill explains whether Auto can grant more access and what it
couldn't confirm.

**What should stay private by default across projects in this app?**

| User settings | What this means across projects | What to consider |
|---|---|---|
| **Keep my current settings** | Leave your existing defaults alone. | No additional folders will be protected. |
| **Restrict selected folders** | For covered tools, **No access** blocks reading and changes to private records. **Read-only** allows reading reference data. | You'll see which file tools and programs follow each limit. Other folders keep their existing access. |
| **Allow only selected folders** | Limit each session to the project you're working in and any extra folders you select. | Some apps can't switch limits by project. Programs may stop working without access to packages or temporary folders elsewhere. |

You don't need to describe the contents. If you already know which folders
hold sensitive records, the skill may suggest blocking just those folders
so you can work as before elsewhere. It flags when a project or chat has
more access than your user settings suggest. Removing a saved approval
or restricting commands across projects is a separate decision. The skill
explains what that would protect and what other work it would affect.

**What if my files sync online?** Syncing a folder to your computer doesn't
connect the AI app to your online account. If you later connect the
app to a cloud drive, check which online files you share with it. That
access is separate from the folder rules on your computer.

**What will I be asked to save?** For example, “Block reading and changes
in these folders across projects in both apps and keep Auto on?” You can
**Save these changes** or **Leave everything unchanged**. You'll see the
exact changes, the tools they cover and how to undo them before you decide.

**Could someone else see my settings?** Anyone who can see a rule can
see the folder name even when the app can't read what's inside. This
can matter for user settings too. If it's unclear who can see a file,
the skill keeps personal details out of it and looks for a private option
at the same level.

For example, suppose you keep Claude's settings in your own private Git
repository. Saving a rule puts the folder name in that file. A later
commit could keep the name in its history. You could **Save in both apps**,
**Save in Codex only** to leave Claude's rules as they are, or **Leave
both unchanged**. Saving doesn't itself commit or push anything to Git.

**How should this project work?** The same choices apply here. Keep your
folders and naming conventions. You can leave this project's rules alone
even if you change your defaults. The skill explains how the two interact.

| Project settings | What this means in this project | What to consider |
|---|---|---|
| **Keep my current settings** | Leave this project's folder rules alone. | The app may already be able to read unrelated files or change originals without asking, even with Auto on. |
| **Restrict selected folders** | Choose **Read-only** for original measurements or **No access** for confidential notes. | You'll see whether the limits cover both file tools and programs. A program that saves beside read-only inputs will need another output folder. |
| **Allow only selected folders** | For example, choose **Read-only** for inputs and **Read-write** for results. Keep other data out of reach. | A new input folder may need a new rule. Some tools need extra setup or cannot enforce this limit. |

With **Allow only selected folders**, you can start with the whole current project
or just parts of it. You can add a shared dataset as read-only. The skill explains
any extra access needed to run software and asks before adding it. Where the app
can't reliably keep other folders private, you'll see the gap and what you can
protect instead. The skill won't install extra software by default.

**What happens to safeguards I already have?** The skill keeps them in place.
Some use a small program called a hook that checks an action before it runs.
A hook that checks direct edits might miss a change made by an R script.
The skill explains any gaps it finds and what the app's settings can do.
Writing and installing a new hook is a separate task that needs its own
testing and maintenance.

**Can I stay in Claude Desktop on a Mac?** For **Restrict selected folders**,
the [Code tab](client-controls.md#mac-desktop-folder-checks) blocked the
specific reads and writes we tried to prevent. The skill explains which
limits it can confirm for your file tools and for commands inside the sandbox.

The [Terminal panel](client-controls.md#connected-tools-and-remote-hosts-need-their-own-controls)
can run a command directly outside that sandbox. That's different from
starting Claude Code in a terminal. A prompt lets you decline. We couldn't
confirm that the folder rules would protect you if you approved the command
or used Control your Mac. If unsure, decline and ask what it could read or change.

For **Allow only selected folders**, Desktop may still reach a folder you
left out. [Anthropic's Sandbox Runtime](client-controls.md#claude-desktop-on-mac-and-the-separate-cli-option)
is an optional beta tool. If it's missing, you or an administrator would
need to install it. You start Claude Code through it in a terminal.
Opening the project in Desktop doesn't turn it on.

**What if my project is on a cluster?** The skill skips cluster questions
for local work. If you mention a cluster or the chat shows a remote session,
the skill asks where to check only if that's unclear. Your computer, your
session on the cluster and any jobs you submit can each have different access.

If your data is outside the project, the skill can check whether your cluster
supports read-only access to that folder for this agent. If it does, the skill
can help you set it up with your approval. A job you submit may still be able
to change the same data.

If you've already set a preference for submitting jobs, the skill explains
what it says and where it applies. You can keep it or choose another option.

- **Keep my current submission process.** Whoever submits jobs now continues
  to do so. No new review step is added.
- **Show me before submitting.** The agent shows you what will run, the
  resources requested, the inputs and where it will save or overwrite files.
  It waits for your approval of that job. Automatic approval doesn't count.
- **Prepare the job for me to submit.** The agent prepares the script and
  stops. You decide whether and when to submit it yourself.

The skill shows you the wording and where it would save a new preference.
With your approval, it adds or updates your **user instructions** for all
projects in this app or your **project instructions** for this project only.
You can change it later. If you decline to save it, the new choice applies
only in this chat.

An instruction guides future chats that load it. If you need the app to block
submission until you approve, the skill explains whether it can enforce that
pause. Existing approval requirements still apply. Saving your preference
doesn't approve a job or change which files it can access.

You can use Security Setup on its own at any institution. If you need help
connecting or running jobs, use your site's guide or an available HPC skill.
Reviewing permissions doesn't connect to a cluster or submit a job.

If you save new work beside the originals, making the folder read-only would
also block new files. You could keep it writable and give the agent an instruction
like “Leave originals unchanged and save cleaned copies under new names.”

Before you save an instruction in the project's `AGENTS.md` (Codex) or
`CLAUDE.md` (Claude Code), you'll see the wording, the file and who might
see it. For example, “I can't tell who has access to this file, so
collaborators may see the instruction and their agents may follow it too.”
You can save it, use it only in this chat or skip it.

Instructions guide the agent but cannot block a write. You don't need an
instruction file to use this skill. If you need to prevent changes, the skill
explains which tools can enforce that with your current layout.

**Should the app be able to make an exception?** You'll only be asked when
there's a choice for the action you want to restrict. Approving a command
doesn't always give it access to a blocked folder.

- **Prevent exceptions.** The app blocks requests for more access. This
  can interrupt other work if the same setting covers every folder.
- **Allow reviewed exceptions.** You or Auto can approve extra access. This
  can keep work moving, but Auto may approve a request without asking you.

**Who should review requests?** You can use automatic review, decide yourself
or keep your current setting. Actions already allowed can run either way.
If you're changing just one folder, you'll see whether an exception is
possible and who could approve it. You can keep your review setting
without going through the full menu. If a firm block would also interrupt
other tasks, you'll hear about that before you decide.

The skill checks whether each exception is blocked, needs your approval,
can be approved automatically or is still unverified. For routine work in a
trusted project, it may suggest Auto where it can confirm your protections
stay in place. If Auto could let the agent read or change files you want
protected, or the skill can't tell, it explains the risk and your options.

**Which option do I choose in Codex?** If the right rules are already
active, leave them in place. Otherwise, look for the name the skill gives
you in the [permissions menu](https://learn.chatgpt.com/docs/permission-modes)
below the message box. That name and **Custom (config.toml)** can be
separate choices. In our Mac test, a chat an assistant opened showed
**Custom** and reported read-only access without the expected folder
blocks. When the user chose the named profile, project editing worked
and the chat reported the blocks.

Auto can stay on with the named option. Switching back to **Approve for me**
can change which folders the app can access. A new chat may start with a
different selection. The skill checks what this chat can read and change
and who reviews requests. If the name is missing, it explains which rules
it can confirm without asking you to open private files.

In [Claude Code](https://code.claude.com/docs/en/permission-modes), **Auto**
can work alongside folder restrictions. The skill checks both settings separately.

**Do I need to test anything?** No. The skill checks the settings and, where
possible, what this chat is using. Those can differ. If you need to know whether
a particular tool actually blocks a write, you can ask for an optional check.
The skill explains the plan, waits for your permission and handles the temporary
files and cleanup. The app may still show a project or chat after the
files are gone. The skill tells you what remains. A result covers only
the tools and actions checked. If a command never ran, it can't show
whether a folder rule would have blocked it.

**What if I use Windows?** The skill helps you work out where commands run.
You can say “I'm not sure.” If they run in Linux inside Windows (WSL), they
may also reach files on your Windows drives. The skill explains what each
of the three choices means for the folders you select.

We haven't fully tested this workflow on Windows or in WSL. The skill uses
official guidance for [Claude Code](https://code.claude.com/docs/en/setup#set-up-on-windows)
or [Codex](https://learn.chatgpt.com/docs/windows/windows-sandbox) and tells
you what it can confirm here. If you want, it can help you check with
temporary dummy files and clean them up afterward.

**What if a save is interrupted?** Before changing settings, the skill checks
how to restore them. If the app can't reliably do that, you may need a
temporary private backup, especially for settings that affect all projects.
The copy can contain private information. You'll see why it's needed, where
it will go and when it will be removed before you approve the change.
The skill removes its copy after verifying the change or restoring and
checking the previous settings. It tells you if a copy remains.

If a settings file looks damaged, the skill starts by telling you which
saved protections it can't confirm. It explains what this chat can still
verify. It offers to restore a known good version with your approval and
won't guess what was there or overwrite later changes.

**What if I change my mind?** Before making a change, the skill shows exactly
what would change, what it would preserve and how to reverse it. You approve the
specific change. It checks the result and tells you if you need to reopen the chat.

If you might want to undo the change later, keep the before-and-after
summary somewhere private, outside shared folders. A new chat may need it.
The skill checks for later edits and reverses only the change you approve.
An older rule might still keep that folder read-only. If the old setting
is unknown, the skill explains what applies now and asks which access you want.

If a program later reports “Permission denied,” check where it tried to
save. You may be able to choose a writable output folder and keep the
originals read-only.
