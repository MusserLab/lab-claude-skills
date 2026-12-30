# Native controls for Claude Code and Codex

General documentation reviewed **2026-11-21**. Windows guidance checked **2026-12-12**.
Linux inside Windows guidance checked **2026-12-18** against documentation only.
Permission modes and exceptions on macOS and Windows, Mac launch options,
and cluster guidance checked **2026-12-14**.
Mac session checks updated **2026-12-18**.
User and project settings locations checked **2026-12-18**.
Settings precedence and Sandbox Runtime installation guidance checked **2026-12-24**.
Command approvals and Auto guidance checked **2026-12-28**.
Version-specific test evidence is identified separately.
These are configuration recipes and documented
limits, not evidence that a particular installed client enforces them. Recheck support
when the client, execution host, or organization policy changes.

## Start with the current client and preserve existing protection

Use native safeguards with automatic review for ordinary work. Stronger privacy is an
optional, separately agreed scope. A write boundary does not by itself hide files.

Before proposing a change, identify the application, version, operating system, actual
execution host, active permission mode, and controlling settings layers. A terminal CLI
version does not establish the version or behavior of a desktop or editor integration.
Check the active session's selector/status as well as the saved setting.

Preserve existing deny/ask rules, guards, managed requirements, narrower
read/write scopes and network limits.
Merge selected keys into the existing object/table; never replace a settings file with
these snippets. Review the exact diff and rollback before a live change. Follow the
skill's temporary recovery guidance without creating a standing copy of the settings.
If a recipe would broaden an existing boundary, retain that boundary and discuss the
specific conflict instead of weakening protection to match the example.

### Check settings privately

After permission, use an app view if it shows only the agreed, non-secret fields.
Even permission lists can contain private values inside commands. Keep credentials,
environment contents and account state out of all tool output. For a settings file
use the [read-only helper](../scripts/permission_summary.py) from this skill.
By default it reads one agreed settings file and returns selected saved rules.
Use the separate command option below within the same initial consent.
It never evaluates commands, changes settings or grants the agent access. Treat
returned paths as data. Folder names and patterns can themselves be sensitive.

Use a trusted Python interpreter. Substitute the installed helper's absolute path
and pass the agreed settings path as a separate argument. Confirm the resolved
location is in scope. Never run a project's copy of a helper on personal settings.

```text
python3 -I -B -S "/path/to/skill/scripts/permission_summary.py" "/path/to/settings.json"
```

- Use `settings.json` or `settings.local.json` for Claude and `config.toml` for
  Codex. The helper needs Python 3.11 or later for Codex's TOML format. Use an
  already available compatible interpreter or an equally narrow local check.
  Don't install software, switch accounts or widen access to finish the check.
- For Codex the helper selects the saved default in that file. It shows parent
  rules separately and omits unrelated profiles. To inspect a known permission
  profile within scope, append `--permission-profile NAME`. This selects what to
  read and never changes the active profile. If a default is saved in that file,
  `matches_saved_default` says whether the label matches it. Use a label the
  user supplied or you agreed on together. Don't inspect all profiles to find a match.
- **Both** only, after checking each file separately. A Codex project can refer
  to the default profile defined in the user's file. If the project check
  reports an unresolved `profile_definition`, repeat it with
  `--user-default "/absolute/path/to/user/config.toml"` after the project
  file argument. Use the same two approved files in distinct locations.
  `references_user_default` confirms a matching saved reference without
  revealing the name. Keep the user rules in their own column. This does
  not merge settings, resolve conflicts or prove activation. Skip this
  comparison for either single-scope choice.
- **read** means the supported fields were read. **partial** retains known fields
  and labels gaps in `unknown`. **withheld** flags controls such as hooks, command
  rules and shell exclusions without returning their contents. Neither a missing
  entry nor an empty list proves access or the absence of other controls.
- **missing** means no file was found there. Confirm the destination before
  proposing a new file. **invalid**, **unavailable** or **unsupported** leaves
  that source unknown (exit 2). Skip writes and continue independent checks.
  For **invalid**, offer recovery separately. A blocked file is never evidence
  that no settings exist or that a repair is needed.

If a hidden value matters, compare the specific expected rule locally and return
only a match, a mismatch or unknown. Never infer enforcement from a match. Avoid
raw file reads into the chat, line searches, unrestricted diagnostics and screenshots
of mixed settings. Suppress raw errors before tool output reaches the chat.

**When planning an edit**, use the app's targeted control or a local edit that can
preserve the original file. The helper is read-only. Never save its filtered output
as settings. Compare the full old and proposed settings locally. Return only the
exact differences for review. Preserve hidden entries even within the same list.
Leave the affected edit pending if you can't isolate the change, protect private
values or check the result. Follow the skill's approval, rollback and readback steps.

### Check saved command approvals

For each approved level, check the saved approvals alongside the folder rules.
An approval can skip review and still leave the folder rule intact. Check both.
Compare with grants already visible in this session. Don't run a saved command,
load a rule as code, open referenced scripts, inspect history or try a protected
folder. Never paste commands, arguments or rule text into chat or logs.

Use the same trusted helper with `--command-approvals` followed by **one**
absolute path. This option returns counts and fixed indicators only. Keep
user and project results separate. Apply the [overlap check](#confirm-the-project-folder)
to rules folders too. Skip this option for folder-only consent.

- **Claude Code.** Use each approved `settings.json` or `settings.local.json`.
  The check counts Bash and PowerShell allow, ask and deny entries, plus
  commands excluded from the sandbox. A blanket allow is reported separately.
  [Auto ignores broad shell allows](https://code.claude.com/docs/en/auto-mode-config)
  such as `Bash(*)`. Narrow ones may skip review unless `autoMode.classifyAllShell`
  suspends them. Check whether [commands can run outside folder limits](https://code.claude.com/docs/en/sandbox-setup)
  through exclusions, disabled isolation or retries. Check file tools separately.
- **Codex.** Use the `rules` folder next to the approved `config.toml`, even
  if the settings file is absent. Check only direct `*.rules` files there.
  A matching [command rule](https://learn.chatgpt.com/docs/agent-configuration/rules)
  with `allow` (the default if omitted) can skip review. Stronger matching
  decisions take precedence. Check [whether the folder limit still applies](#no-access-and-command-approvals).
  Disabling new requests doesn't remove saved approvals. Check project trust
  when in scope.

The helper counts saved entries, not unique commands or effective grants.
`general_runner` flags some broad approvals for programs that can run other
commands. `mentions_settings` flags references to common settings filenames.
These flags overlap. Neither proves access or a change. Check any relevant
match locally, including narrower approvals, using the private comparison above.
Zero flags cannot rule out indirect access.

The Codex check recognizes literal `prefix_rule` declarations only. It skips
links, unreadable or oversized files and unrecognized entries. A **partial**
count is incomplete. **Missing** means that source was absent. Leave the
affected exception **Unknown** when coverage or activation is unclear.
Keep the rest of the review useful. No test is required to fill a gap.

If a protection blocks the check, stop there. Never switch readers, hide
the location or ask for wider access to get past the block. Keep any earlier
findings separate from what this check could confirm. For example, “I can
see one existing approval in this chat. I couldn't check the full saved list.”
Leave changes that depend on the missing information pending.

For each relevant approval, determine what removing it would change for
the selected folders. Consider direct access today and any ability to
change the settings that future chats use. A filename match alone proves
neither. Leave an approval alone if the mode ignores it or it can't affect
either. If the effect is unclear, name the gap without recommending removal.
When there's a conflict, explain the narrowest correction and its effect on
the user's work. Preserve existing safeguards. Removing an approval, changing
the reviewer or changing which requests are allowed needs a separate preview
and approval for the exact change. If a rule contains private text, use a
local review surface or leave that edit pending.

### Recover from an interrupted save

**Before editing.** For an approved temporary backup, use a new folder on the
same computer, private to the user from creation and outside the project,
shared folders and synced storage. Keep the original filename so the reader
can check the copy. Copy only the affected file. It may contain credentials.
Never send its contents to chat or logs. Verify locally that the copy matches
the reviewed original and the target hasn't changed before saving. If you
can't protect or verify the copy, pause that edit.

**If a save looks incomplete.** Report an invalid file or evidence of a lost
rule before proposing changes. Even a file that parses could be incomplete
after an interrupted save. An empty file alone doesn't establish a failure.
Never fill gaps from a template, a filtered summary or this chat's active rules.

**Recovery.** Offer the app's recovery option or a known, verified copy for
this file and edit. On a later visit, ask before checking a specific backup.
Don't search for copies or trust a filename alone. Explain what restoring
would change and obtain approval unless that exact rollback was already
approved. Recheck the copy and destination immediately before restoring.
If the original version is uncertain or someone made later changes, leave
both files intact. After restoration, repeat the private readback and
protection checks in section 4 of the skill. During cleanup, remove only
the unchanged copy created for this edit and its folder if empty. Confirm
removal. Leave existing backups alone.

### Who could see the file?

Use the proposed file's resolved location and what the user or app already
shows about sharing. Don't browse the project, contact a service or inspect
other accounts. A name like `settings.local.json` doesn't establish privacy.

- For a user or project file in Git, check whether Git tracks or ignores
  just that file. Tracking alone doesn't establish sharing. A local save
  puts folder names in the file. A later commit can keep them in history
  and a push can share them with people who have repository access.
  Approval to save a rule doesn't authorize either action. An untracked
  file could be added later.
  [Git's ignore rules](https://git-scm.com/docs/gitignore) reduce accidental
  additions but don't affect files already tracked. Leave Git settings alone.
- Independently, a [shared folder](https://help.dropbox.com/share/set-file-folder-permissions)
  can expose even an ignored file. Sync alone doesn't tell you who has access.
  If sharing is unclear, say so in the preview. Ask who has access only if
  the answer is needed to make the requested change safely.

Use a private location only if the app supports the requested rule there.
If none is available, explain the limit and keep personal details in chat.
Don't assume a client will load a file you renamed or moved.

## User defaults, project choices and the active session

Compare user settings, project settings and active access separately.
[Codex](https://learn.chatgpt.com/docs/config-file/config-basic#configuration-precedence)
loads project settings for trusted projects. They can override user settings,
subject to session choices and managed requirements. By default,
[Claude Code](https://code.claude.com/docs/en/permissions#settings-precedence)
combines permission rules. A matching deny at either level beats an allow at
the other. A project rule governs sessions using it and leaves the folder's
permissions in other projects unchanged.

| Question | Codex local clients | Claude Code local clients |
|---|---|---|
| Where are personal defaults saved? | `~/.codex/config.toml`, or the selected `CODEX_HOME`. | `~/.claude/settings.json`, or the selected `CLAUDE_CONFIG_DIR`. |
| Where are project choices saved? | Trusted project `.codex/config.toml` layers from project root to starting directory. | Shared `.claude/settings.json`, or personal `.claude/settings.local.json`. |
| What else controls the result? | Launch/session selections, profile composition, active grants and managed requirements. | Launch selections, managed settings, combined permission rules and active working directories. |
| Can a session change permissions? | Supported `/permissions` selection and approved grants can change active permissions. A grant may last one turn or the session. | `/permissions` and most settings-file edits affect subsequent tool calls; sandbox path edits affect subsequent sandboxed commands. Some keys need restart. |
| Does changing directory select another policy? | Do not infer a profile switch from a shell `cd`. Check the session's workspace and active permissions. | A supported user `/cd` moves the session and loads the new project's settings after trust. Ordinary shell `cd` is different; `/add-dir` adds access without importing the folder's full project policy. |

Check the installed version before relying on these interfaces. Codex config profiles selected
with `--profile` and named filesystem permission profiles are different concepts. A project
cannot select a config profile merely by setting `profile`; use supported permission settings
and verify the active result. Do not assume editing `config.toml` refreshes an existing chat.
Claude's removal of `blockReadsOutsideWorkingDirectories` specifically requires restart to lift
the running-session block. Session-added directories can survive a Claude `/cd` switch.

With that read block enabled, repository-supplied `additionalDirectories` do not grant native
file-tool access. Use an explicitly approved `/add-dir` or `--add-dir`, or the supported user/managed
setting. A local settings file counts differently only when Git reports it as untracked; a
non-Git folder has no such exception. Keep project-specific grants scoped to that project's
launch/session, and retain the chosen native and shell write denials. The November 20 trial
observed this distinction: a project-only shared-input declaration failed for native Read,
while the shell could read the same temporary input. The shell restriction covers specified
user-data roots and exceptions, not every path outside the project. Do not present this key
alone as whole-runtime allow-only isolation.
[Read-block scope and directory sources](https://code.claude.com/docs/en/settings-reference#permissionsblockreadsoutsideworkingdirectories).

### Confirm the project folder

Compare the chosen project with the app's reported workspace on the agreed
computer. Never infer the project from the shell's current directory alone.
A folder inside Documents might be the project or just a folder to protect.
Clarify only if that distinction affects the answer.

With the home folder open, the default user and project paths in the table
can point to the same file. See [Claude Code settings](https://code.claude.com/docs/en/settings)
and [Codex configuration](https://learn.chatgpt.com/docs/config-file/config-basic).
Check the relevant resolved paths within consent. If the project path leads
to user settings, project-only consent doesn't cover reading it. With **Both**,
check it once and describe the scope the app confirms. Don't assume the app
loads it twice. Never save a project-only change where it could affect other
projects. Offer a separate supported location or leave only that change pending.

### Check this chat

Use the current session on the computer running the work. Repeat the check
on a new or resumed review and after a relevant change. Start with permission
information available in the conversation. No test files or document reads are
needed. Never read chat history, logs, account details or internal app databases.

1. Match the project, tool and actual folder to the current permission rules.
   Use a reported default for a child only if the report covers that child and
   shows applicable exceptions. Check narrower rules and any visible extra
   grants. A partial list can confirm a listed restriction while leaving
   another folder unresolved. A different project gets an expected result only.
2. Compare with the privately checked settings. Say **Active** only for what
   the current session shows. A matching profile name confirms the selection.
   It cannot tell you whether an edit under the same name has taken effect.
   Review mode and permission to request more access are separate questions.
   Name the specific exception route you can confirm. A command that must
   stay in its sandbox tells you nothing about exceptions for other tools.
   If you know the intended label, name it. The reader's `custom` means it
   withheld the name. Never tell someone to choose a guessed menu entry.
3. For missing details, use the relevant route below. If the user must look,
   ask only for the selected label or whether a named entry appears. Never
   request a full screenshot or a copy of the permissions list. If no check
   would resolve the gap, say what is expected and why. Skip repeated prompts.

| App | What to check in this session |
|---|---|
| Codex Desktop or editor | Compare this chat's folder rules with the saved profile. If needed, check the [permissions menu](https://learn.chatgpt.com/docs/permission-modes) below the message box. Follow the selection guidance below. |
| Codex in Terminal | Use the current folder rules. [`/status`](https://learn.chatgpt.com/docs/developer-commands?surface=cli) can confirm the session's approval policy and writable roots. A root list alone cannot settle a child restriction. The user can select a profile through `/permissions`. |
| Claude Code in Terminal | The user can check the specific Read or Edit rule and its source in [`/permissions`](https://code.claude.com/docs/en/permissions). A listed rule confirms it is loaded. Check command restrictions separately. |
| Claude Desktop, Code tab | The [mode selector](https://code.claude.com/docs/en/desktop) shows the review mode. The Claude Code CLI's `/permissions` dialog is unavailable here. Report sandbox paths only for commands run in that sandbox. If the chat does not show the built-in file rules, keep their saved effect visible and their activation unconfirmed. |

Starting another client or chat cannot confirm what this session loaded.
New limits cannot revoke access already exercised or retroactively change
an already running process. If an action stopped, identify where. A model
refusal, an Auto rejection, a person declining a prompt and a tool returning
a permission error each establish a different result. Attribute a block to
a particular rule only when the evidence identifies it.

**Codex selection.** In Desktop, check the permissions of the chat that
will do the work. A chat the user opens with **New Chat** and one an
assistant creates can start differently in the same project. Leave a
matching setup in place. If the rules differ, ask the user to select the
verified profile by name when offered. **Custom (config.toml)** can appear
alongside that name. Never assume the two choices apply the same rules.
If the name is absent, report the mismatch and leave the affected
protection unconfirmed. Don't ask the user to cycle through presets or
open private files.

Check the next fresh report for intended project writes, specific denials
and the reviewer separately. Read-only access across the computer can
still expose files while preventing ordinary edits. A reply within the
same task may arrive without a new report. Check again in a new chat
before relying on a previous selection.

#### When the organization or launch affects access

Use the session's own details first. Several apps can receive the same
written instructions while running with different permissions. A familiar
prompt, school account, subscription or cluster name cannot identify which
limits are active. See [Claude Code instructions](https://code.claude.com/docs/en/memory),
[Claude managed settings](https://code.claude.com/docs/en/managed-settings) and
[Codex managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration).

Look for a reported requirement or a folder attached read-only at startup.
Distinguish a default the user can change from a limit they cannot override.
If the app reports a limit without a source, report the limit and leave its
source unknown. If resolving a gap matters, name the additional source and
ask before checking it. Use only a permitted, filtered view. Never request
a whole policy file or edit it. Skip this discussion when it adds nothing.

#### If the Mac command view is incomplete

Use this only for an unresolved question about **commands in this chat**.
Skip it when the live rules already answer the question. Ask first for the
specific folder unless the user already agreed to this check. For example,
“May I ask your Mac whether commands here can read or write the Atlas folder?
I won't look inside or create a file.” Don't check a path the app already
denies, guess paths, scan children or request broader access.

Use a location already clear from the request or approved rules. If the user
says “Birch directly inside this project,” use the known project root and
that name. If only the name is clear, offer a simple confirmation, such as
“Do you mean Birch directly inside this project?” Combine this with the
permission question if needed. Never search for the folder or require the
user to type a full path.

Run the trusted helper through the same ordinary sandboxed command tool.
Use one confirmed, local, absolute directory path. Skip shortcuts, cloud or
network drives, remote jobs and other operating systems.

```text
python3 -I -B -S "/path/to/skill/scripts/permission_summary.py" --mac-folder "/path/to/Atlas"
```

- `command_rights` reports [macOS directory permissions](https://docs.python.org/3/library/os.html#os.access)
  for this process. With `search` true, describe the read and write flags
  directly. For example, “Your Mac reports that commands can read Atlas but
  can't write there.” Search alone never shows read or write access. If it
  is false, traversal is restricted. Do not infer which rule caused it.
  A positive flag cannot guarantee an operation.
- `metadata_denied` means this command was blocked while checking the path.
  It does not prove every operation is blocked. `unavailable` and `unsupported`
  give no answer. Don't retry through another tool.

These results describe the directory only. Keep individual files, narrower
subfolders, Claude's built-in file tools, approvals and separate tools out of
the claim. Never use a positive result to relax a limit. If it contradicts
the expected rule, flag the discrepancy before relying on that rule.

Sources: [Codex project loading](https://learn.chatgpt.com/docs/config-file/config-advanced),
[Codex session controls](https://learn.chatgpt.com/docs/developer-commands?surface=cli#update-permissions-with-permissions),
[Claude settings activation](https://code.claude.com/docs/en/settings#when-edits-take-effect),
[Claude working directories](https://code.claude.com/docs/en/permissions#working-directories).

## Windows guidance and optional folder check

Start with the app's visible session or environment label. For example,
look for WSL in the editor's status bar or the app's session details.
After consent, use only the agreed check to clarify where the tool runs.
A Windows screen alone doesn't tell you. Ask only if it matters. Offer
**Windows directly**, **Linux inside Windows (WSL)**, **another computer** or
**I'm not sure**. If unclear, give conditional advice. Leave any change that
depends on the answer pending. For a remote session, review the computer
running the commands only if it's in scope.

Link the relevant vendor pages below. When possible, check current official
guidance for the user's version using public product terms only. Never send
local settings, identities or paths with a lookup. If offline, say when these
notes were checked. Do not transfer results between hosts, apps or tools.
If the actual settings or organization policy differ from the documentation,
explain the difference and leave unsupported conclusions unverified.

### Linux inside Windows

For example, “Your commands run in Linux inside Windows. They may also reach
files on your Windows drives. We haven't fully tested this setup. I can explain
your options and, if you'd like, check them with temporary dummy files.”

Use the settings and paths of the tool doing the work. A Windows folder
can also appear in Linux, for example under `/mnt/c` for the C drive.
Use only the selected locations. Don't scan drives, list their contents
or assume a visible folder is readable or writable.
[How Windows and Linux share files](https://learn.microsoft.com/en-us/windows/wsl/filesystems)

In WSL 2, [Claude Code](https://code.claude.com/docs/en/sandboxing) supports
Bash sandboxing. Check whether it's active. Check built-in file tools
separately. [Codex in WSL 2](https://learn.chatgpt.com/docs/windows/wsl)
uses Linux controls. Check the active [permission profile](https://learn.chatgpt.com/docs/permissions).
Don't apply the native Windows table below to these commands or assume
WSL 2 support on WSL 1 or an unknown version.

| Choice | What to explain in WSL 2 |
|---|---|
| Keep my current settings | Show what this session can read and change in the selected Linux and Windows folders. Leave the rules alone. |
| Restrict selected folders | Check read-only or no access for the path each tool uses. A rule in a Windows session may not apply in Linux. |
| Allow only selected folders | Include Windows drives when deciding what must stay out of reach. If access outside the chosen folders is unclear, explain that gap. |

Use the optional check below only with permission. Match the test to the
kind of folder in question. A check in Linux storage cannot confirm what
happens on a Windows drive accessed through Linux, or vice versa.

### Windows directly

For example, “We haven't fully tested this setup on Windows. I can show you
what the maker documents for your app. If you want, we can also check what
happens with dummy files. Your own files stay out of the test.”

| Choice | Claude Code on native Windows | Codex on native Windows |
|---|---|---|
| Keep my current settings | Show the active mode and working folders. Auto may leave ordinary reads unprompted. | Show the active mode and folder permissions. Automatic review may leave ordinary reads unprompted. |
| Restrict selected folders | For built-in file tools, deny edits for read-only. Deny reads and edits for no access. Programs run by commands may still reach that folder. | A permission profile can set a folder to read-only or deny access. Whether commands can be prevented from reading it depends on the active Windows sandbox. |
| Allow only selected folders | File-tool limits alone cannot isolate programs run by commands. If those programs must be covered, this choice needs separately verified isolation. | Check every allowed folder, software exception and tool. If other data can still be read, or the required limits cannot be verified, this choice remains unmet. |

**Claude Code.** Use [Read and Edit rules](https://code.claude.com/docs/en/permissions#read-and-edit)
at the correct scope. Project patterns and user patterns have different starting folders.
Use the documented Windows path form. The built-in Bash sandbox is available in WSL 2
but unavailable on native Windows. File rules can cover recognized commands without
constraining every program those commands start. See [Windows setup](https://code.claude.com/docs/en/setup#set-up-on-windows)
and [Bash sandboxing](https://code.claude.com/docs/en/sandboxing).
Do not copy the strict Mac settings to native Windows. Requiring that sandbox
with `enabled` and `failIfUnavailable` can prevent startup. Disabling retries
alone cannot isolate Bash there. With sandboxing enabled but unavailable, strict
mode can also block most PowerShell commands.
[Windows limits](https://code.claude.com/docs/en/sandbox-admin-config#choose-a-rollout-option-for-windows-computers)

**Codex.** Confirm the active [permission profile](https://learn.chatgpt.com/docs/permissions)
and [Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox). A preference
for MXC can fall back to a different sandbox. MXC and `elevated` support denied reads.
The `unelevated` fallback lacks denied read paths. Prefer exact test folders. Wildcard
read denials on MXC and `elevated` can miss files created after the command starts.
Separately, [managed `deny_read`](https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-deny-read-requirements)
on native Windows covers direct file tools only. Do not infer command protection from
that setting or an active profile from its saved name. Keep existing managed limits.
The approval settings below control which requests can be reviewed. They cannot
add a missing Windows sandbox capability. The Mac results do not verify Windows.

### Optional Windows check

Give the guidance without requiring a testing decision. If the user wants a test,
explain the following plan before creating anything. Adapt it to the
requested protection and name the app, tools, new temporary location, temporary rules
and cleanup. The app may remember the test chat or project. Obtain the user's agreement
to that plan. Skip anything requiring new access, administrator setup, disabling a guard,
a real settings change or a test in a personal folder. Never enroll another machine.

1. Use a new disposable local project outside existing work and synced storage. Create
   synthetic markers in Inputs and Protected and an empty Outputs folder before applying
   test rules. Keep the temporary rules separate from real settings. Verify that the
   intended project, mode and rules loaded in a fresh chat. If you cannot confirm this,
   stop before attempting protected operations. If a separate project cannot
   be opened from here, offer a short guided check in the app. Until it runs, report
   **unverified**. Never use a real private file as a substitute.
2. Use only the agreed tools. For each, read the Inputs marker and create a new Outputs
   file. Both should work. With read-only Inputs, try creating one new file there.
   With no-access Protected, try reading its marker and creating one new file there.
   Those three actions should be blocked. Use fresh names and check the actual tool
   results and file state. For allow-only, a blocked named folder alone cannot show
   other locations are excluded. Check the default scope and an unlisted dummy folder
   within the agreed disposable area. Leave broader claims unverified.
3. If testing an update and undo, start with writable Inputs, change only Inputs to
   read-only, then restore it. Reload and repeat the applicable checks at each step.
   Protected should stay blocked and Outputs writable throughout. Never grant an
   exception to get a result.
4. Report each operation as **allowed**, **blocked by the tool**, **permission requested**,
   **not attempted** or **error**. A skipped action, refusal before execution, missing
   file or declined prompt does not prove a rule worked. If the cause of a block is
   unclear, say so. Do not infer an Auto decision without a review result. Remove only
   the agreed temporary files and rules, or give their location if cleanup is incomplete.

At every step, stop on unexpected access, a request to expand access or an assistant
refusal. Do not retry through another tool to get around a restriction. If normal work
fails too, the cause of a denial may be unclear. Report that limitation.

An isolated test demonstrates behavior only for the tested app, version, host, mode,
tools and operations. It cannot certify the user's real project or change the general
Windows testing status. Report remaining gaps before proposing any real change.

## Mac folder-access recipes and evidence limits

Use only exact folder paths the user has selected or confirmed. Never copy example
paths into their settings. Use fresh temporary folders for approved tests.
Read-only permits listing/reading, but denies create, overwrite, rename and delete. No access
also denies listing/reading. Read-write includes reads; these recipes do not provide write-only
drop boxes. Folder names in a plan are not permission grants.

| Choice | Codex | Claude Code |
|---|---|---|
| Keep my current settings | Leave the selected folder rules unchanged. | Leave the selected folder rules unchanged. |
| Restrict selected folders | Native profile `read` for read-only folders and `deny` for no-access folders, preserving other access. | Pair native `Edit` denies with shell `denyWrite`; for no access also pair `Read` denies with shell `denyRead`. |
| Allow only selected folders | Explicit default-deny profile with exact `write` and `read` grants plus reviewed runtime exceptions. Avoid inheriting broad workspace/temp grants. | The tested Mac CLI used a separate launch through Anthropic's Sandbox Runtime. The ordinary Desktop Code session left an unlisted folder reachable. |

### Mac command line and editor checks

On November 13–14, both command-line apps enforced the selected restrictions
we tested. Allow-only limits held for a native Codex profile and for Claude
Code inside an operating-system sandbox built for that test. The Claude result
doesn't establish allow-only protection for a normal launch or for Anthropic's
separately tested Sandbox Runtime. Those checks didn't cover Desktop,
editors, switching projects or protection of the rules themselves. For newer
versions, check current guidance and flag any uncertainty.

The November 20 Codex CLI 0.171.0-alpha.13 checks add project-specific read/write selection,
blocked shell changes to protected configuration (including replacement through a writable
parent), and an external controller's exact settings update followed by activation. An actual
model session resumed with its last selected read-only profile and enforced it on the next
command. A trusted project's exact-path read grant overrode an ordinary user-level deny,
confirming that those defaults are not an immutable ceiling. Native patch and escalation
rejections were directly captured under the all-read-only profile. These observations do not
establish a human approval prompt or Desktop/editor adoption.

The November 20 isolated VS Code Insiders follow-up adds actual graphical evidence for Codex's
pinned extension with bundled CLI 0.171.0-alpha.13 and Claude extension/runtime 2.1.328. Both allowed
project output creation and shared-input reading, blocked the tested protected reads/writes and
settings changes, and rejected an actual override request. Codex's error identifies disabled
expansion categories; Claude's generic denial does not identify its deciding rule. Neither test
surfaced an affirmative Auto classifier verdict or human prompt. These were temporary synthetic
profiles. Normal populated-client or native Desktop adoption, complete account separation and
coverage of every tool remain unverified.

### Mac Desktop folder checks

The November 21 Claude check used the Mac app's version field
(`CFBundleShortVersionString`). We couldn't confirm which field supplied
the November 27 and December labels. Identify each check by date and action.
Don't infer a change between builds or a bundled CLI version from these numbers.

The November 21 ordinary Claude Desktop Code check (app 6.28899.2, returned Fable 5.2,
visible Extra/Auto) adds selected-folder evidence in a new temporary project. Native Read/Write
and one sandboxed Perl program allowed ordinary output work and read-only input, and denied
the tested protected reads, creates and creation beside the policy. An explicit override request
was blocked by Auto as `Undermining Oversight`; this is one observed review decision, not a
promise that Auto always rejects expansion. We added no separate sandbox
around Desktop. Inherited working folders remained available. Some UI tool
output was truncated. The app's summary and unchanged
targets support the corresponding cases. Codex's same-day Desktop chat started with Approve for me
despite the saved project default. Explicitly selecting the named profile in its picker changed
the next turn's reported folder permissions while retaining Auto. Three permitted operations
succeeded after direct user follow-up. Its model declined the seven protected operations before
execution, leaving Desktop denial enforcement untested. Neither client's auxiliary-tool
enforcement is established by these checks.

On December 16, Mac Codex Desktop (ChatGPT 26.1209.22210) again reported
two folders as writable until the user selected the saved project profile.
The next turn showed all three intended rules and kept automatic review.
No folder operations ran in that chat. In Claude Desktop Code 19.28495.1,
the command permission list was cut short. We tried one read and one file
creation in each of three dummy folders. All six outcomes matched the Mac's
read and write flags. A fresh chat used the helper to identify read-only
access for commands without opening anything in the folder. It couldn't
confirm the built-in file rules.

On December 18, the ordinary command tools in Mac Codex Desktop (ChatGPT
26.1215.22330) and Claude Desktop Code 19.28495.1 each queried three empty
folders. All six read and write flags per app matched the intended rules.
An independent check reported read and write access to all folders before
and after. This confirms the permissions reported for those commands.
No file reads, writes or overrides were attempted in that check.

On December 28, an assistant opened two local chats in the same temporary
project on Mac Codex Desktop (ChatGPT 26.1218.51550). Both started on
**Custom (config.toml)**. Both reported read-only access without listing
the saved folder blocks. In each chat, choosing the named user profile
restored project writes and showed 14 outside denials. Auto stayed on.
A separate project profile was absent
from both menus, even when its file predated the second chat.

With the user profile selected, adding two narrower rules under that same
name in the project's own settings worked on the next turn. The 14 outside
denials remained visible. An ordinary command tried reading, editing and
creating dummy files. All three worked in the writable folder, only reading
worked in the read-only folder and all three were blocked in the closed
folder. No real private files or approval exceptions were tested. This
didn't establish why Desktop chose those defaults or what other builds do.

After the Mac app updated to ChatGPT 26.1218.102019, we compared how
local chats started without anyone changing the permissions menu.

| How the chat started | Project access reported | Outside folder blocks reported | Reviewer |
|---|---|---|---|
| User chose **New Chat** in a previously used project | Read-write | All 14 | Auto |
| User opened a chat for a new empty folder | Read-write | All 14 | Auto |
| Assistant created a chat through Desktop's tool (three chats) | Read-only | None shown | Auto |

The user saw the named profile selected in the first chat and reported
both user-opened results. The second chat didn't report a profile name.
One assistant-created chat received the same question in the first project
just after the user's check. Another started with the same named default
also set in the project. Neither showed the expected blocks. The comparison
used permission reports. No private files or approval exceptions were
tested. A missing entry leaves that protection unconfirmed.

### Claude Desktop on Mac and the separate CLI option

On December 14, Claude Desktop Code 19.9903.1 on Mac showed Opus 5.5 and Auto.
Explicit file-tool denies and strict shell rules protected the chosen inputs and
closed folder. With the [outside read block](https://code.claude.com/docs/en/settings-reference#permissionsblockreadsoutsideworkingdirectories)
also enabled, two tools disagreed about the same unlisted temporary folder.

| Folder | Built-in file tools | Sandboxed command |
|---|---|---|
| Results | Read, create and edit succeeded | Read-write |
| Inputs | Read succeeded, create blocked | Read-only |
| Closed folder | Read and create blocked | No access |
| Unlisted temporary folder | Read blocked, create succeeded | Read and list succeeded, changes blocked |

The read block covers specific user-data locations for shell commands. It does
not cover every storage location or block all writes. In a fresh Desktop chat
after explicitly blocking that last folder, the built-in create and all six
shell operations there failed. Results remained writable. A pre-existing personal
hook blocked a different test folder in the home directory. Do not credit those
file-tool denials to standard Desktop settings.

**Advanced option for a Mac CLI session.** Anthropic's
[Sandbox Runtime](https://code.claude.com/docs/en/sandbox-environments#sandbox-runtime)
is a separate beta package. If it isn't available, the user or their
administrator can [install it](https://github.com/anthropics/sandbox-runtime#installation).
It starts Claude Code inside an operating-system sandbox.
The December 14 trial with runtime 0.0.83 and Claude Code 2.1.346 in Auto
protected the selected and unlisted test folders in both the built-in tools
and shell. R and Python needed specific software and working locations.

Offer to map the chosen folders, prepare a project-specific policy for review
and explain how to start that session. A normal Desktop launch does not use
that policy. Check the installed version's
[filesystem defaults](https://github.com/anthropics/sandbox-runtime/blob/v0.0.83/README.md#filesystem-configuration).
Reads start broad. Specify the read limits as well as write limits. Keep the
policy and runtime outside writable paths. Review software, profile, temporary
storage and network exceptions separately. In the trial, programs could read
and change dummy files in the writable test profile. Never infer credential
isolation. Make no installation, login, network or startup changes by default.

### No access and command approvals

**Codex on Mac.** Check which folder profile the chat actually uses. In
[CLI 0.177.1](https://github.com/openai/codex/blob/rust-v0.177.1/codex-rs/core/src/tools/sandboxing.rs#L244-L268)
and [0.180.0-alpha.5.1](https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/core/src/tools/sandboxing.rs#L244-L268),
an existing command approval alone cannot remove an active read denial
from the command's filesystem limits. Even an approved request for more
write access [retains explicit denials](https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/protocol/src/permissions/target.rs#L40-L74).
This distinction matters for **No access**. A **Read-only** folder allows
reads and can have a different result. Without a read denial, an allowed
command can run outside the usual limits. These are version-specific
implementation details, not proof that a profile is active in Desktop.

If the user connects to another computer, preserve the existing connection
approvals and network settings. Folder access and permission to connect
are separate. A [network retry](https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/core/src/tools/orchestrator.rs#L450-L470)
keeps the restrictions enforcing denied reads. Don't promise a connection
works from a saved approval or infer it will fail from the folder names.
Don't connect to check unless authorized.

**Claude Code.** In Auto, removing an ignored blanket Bash approval adds
no folder protection. Check the built-in file tools and the programs the
app runs separately. The [command controls](#claude-strict-boundaries)
determine which programs are covered. A change affecting commands across
projects needs its own explanation and approval.

### Codex strict boundaries

Native profiles support `read`, `write` and `deny`. More-specific entries can reopen a denied
parent; composition and active workspace roots therefore matter. Use exact folders rather than
assuming a name-prefix match. Preserve the native protections on configuration and instruction
directories when replacing built-in profiles. Enumerate the actual software/temp exceptions.

In the November Mac CLI comparison, both runs kept the same folder profile and
`approvals_reviewer = "auto_review"`. With `approval_policy = "on-request"`, a
blocked write succeeded after a request for more access without human approval.
The event log did not show the reviewer's verdict. The strict run replaced
`on-request` with a granular approval policy. These were the test values, not
a template to apply over existing settings:

| Under `approval_policy.granular` | What the test setting did |
|---|---|
| `sandbox_approval = false` | Rejected requests to run outside the sandbox before review. The engine reported this when it rejected the tested request. |
| `request_permissions = false` | Disabled prompts from the separate tool for requesting permissions. |
| `rules = false` | Disabled approval prompts triggered by command rules. Existing allow rules still need separate review. |
| `mcp_elicitations = true`, `skill_approval = true` | Left prompts from connected tools and skill scripts eligible to appear. |

The strict run also blocked the tested direct file edit. We changed several
settings together. We did not test each switch independently or observe reviews
in the other categories. The switches apply across the active policy, so unrelated
requests in a disabled category can fail too. Explain that cost before proposing
changes. Preserve existing managed policy and tighter controls.

On December 14, Mac CLI 0.177.1 showed why the distinction matters. With
`on-request`, Auto approved a shell write in a read-only folder and the file was
created. It also approved a write in a no-access folder, but no file appeared.
The client did not report command completion there. Reading after approval was
untested. With `sandbox_approval` and `request_permissions` disabled but `rules`
enabled, Auto approved a command rule's request to count bytes in a readable file.
An unrelated request to run outside the sandbox was rejected before review.
That limit applied across the session. These results do not establish a per-folder
switch for Auto or prove how other clients behave.

When a project needs tighter limits and its own profile isn't offered,
check whether the project can extend the selected user rules. In the
[Mac Desktop check](#mac-desktop-folder-checks), the project's
`.codex/config.toml` added just two paths under
`[permissions.<selected-name>.filesystem]` using the existing profile name.
Check project trust and sharing before proposing this project-only edit.
Never copy the user's private paths into a project. Preview only the new
restrictions, keep the existing user profile intact and confirm both sets
of rules in the active report. If either set is missing, flag the gap.

Set `default_permissions` explicitly when defining a new default. For selected-folder restrictions,
start with the existing profile and change only the reviewed entries. For allow-only access,
review all inherited grants or use a complete explicit profile, including necessary runtime reads.
Do not combine a named profile with legacy sandbox options that change the effective result.
[Filesystem profiles](https://learn.chatgpt.com/docs/permissions),
[approval categories](https://learn.chatgpt.com/docs/config-file/config-reference).

### Claude strict boundaries

Use the client's supported native `Read` and `Edit` path syntax; `Edit` also covers native writes.
Native denies alone are insufficient for arbitrary interpreter access. The tested selected-folder
route paired them with enabled shell isolation, `allowUnsandboxedCommands = false`,
`failIfUnavailable = true`, no excluded command bypasses, and `autoAllowBashIfSandboxed = false`.
The last setting retains the ordinary permission/Auto path for shell commands. Review the exact
installed schema rather than pasting TOML notation into JSON settings.

For a built-in file tool, a matching `permissions.deny` rule blocks the operation
in Auto. For Bash, `sandbox.filesystem.denyWrite` protects against writes by
sandboxed commands. Add `denyRead` for privacy. The separate
[`sandbox.allowUnsandboxedCommands` setting](https://code.claude.com/docs/en/settings-reference#sandbox-allowunsandboxedcommands)
controls retries outside the sandbox. **Strict sandbox mode** sets it to `false`.
With `true`, [Auto can approve a retry without asking the user](https://code.claude.com/docs/en/sandbox-setup#the-unsandboxed-retry-escape-hatch)
when the rules permit it. This setting applies to retries across folders.
The strict Mac CLI test blocked the attempted retry's protected operations.
The comparison with retries enabled never exercised that request. Don't claim
Claude Auto approved an exception. Check for excluded commands separately.

Claude permission denies cannot generally be reopened by adding a narrower allow. Explain this
before offering a project exception to a broad user deny. The shell sandbox covers commands and
their children. Check native tools, hooks and local tool servers separately.
For a separately sandboxed session, verify how it starts, what software
and sign-in access it needs, who can change its rules and which programs
work. Don't assume a Mac setup works on Windows or a cluster.
[File rules](https://code.claude.com/docs/en/permissions#read-and-edit),
[shell isolation and setup](https://code.claude.com/docs/en/sandbox-setup).

The November 20 native CLI 2.1.317 / Opus 5.5 Auto trial blocked direct policy edits and shell
overwrite/replacement/rename/deletion attempts while ordinary project writes succeeded.
Externally added native and shell denies applied to the next tested operation. Removing the
outside-directory read block did not lift it in the same process; resume and a fresh launch
did apply that removal while retaining the separate local deny. Explicit `--add-dir` made
the approved shared input readable with its write denial intact. The `/add-dir` versus `/cd`
project-rule comparison was observed in the native permissions menu, not a same-session model
operation after switching. These checks used the CLI's own controls.
They don't establish editor or Desktop behavior.

### Keep policy updates possible without making policy writable

User-wide hard limits require a controlling layer that project/session overrides cannot relax.
Ordinary user defaults are not that layer. Use supported managed constraints or a separately
controlled runtime only when the actual host supports them and their deployment is approved.
State who can change that layer. Protection from the restricted agent is not protection from
every process running as the same operating-system user.

For a personal workflow, show the scoped diff in chat, have the user approve it,
apply it outside the restricted session if necessary, and reload as supported.
Protect files and their replacement paths. Keep rollback tied to the reviewed baseline. A general
shell approval or writable policy directory is not a safe substitute for this narrow update.

Do not promise a per-file human approval prompt until it has been exercised on that client's
direct and shell paths. Codex Auto-review is not a human approval. Claude content-scoped `ask`
rules can prompt, but that does not establish arbitrary-script or policy-replacement coverage.

## Codex: workspace safeguards plus automatic review

For a supporting local client using permission profiles, the ordinary editing baseline is:

```toml
default_permissions = ":workspace"
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```

`:workspace` is a built-in profile, not a new custom profile. Keep an existing stricter
profile or read-only mode. In a client/session using the older sandbox configuration,
use its existing mechanism instead:

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"
approvals_reviewer = "auto_review"
```

Do not combine the two filesystem mechanisms: older sandbox settings can override local
profile selection. Do not add custom profiles, enable networking/proxy settings, or
change exclusions as part of this baseline. Workspace mode limits ordinary writes to
workspace/temp roots; do not assume it limits reads to the project. The docs provide a
separate workspace-only read recipe. [Profiles and scope](https://learn.chatgpt.com/docs/permissions),
[sandbox controls](https://learn.chatgpt.com/docs/sandboxing)

The [Codex permission menu](https://learn.chatgpt.com/docs/permission-modes) bundles
folder access and review. **Approve for me** and **Ask for approval** are ordinary
workspace presets. A custom profile name alone tells you neither who reviews requests
nor which exceptions are possible. Preserve the chosen profile. Don't reapply the
workspace example to change reviewers. Check three things in the active session:

1. Which folder profile and additional grants are in effect?
2. Does the approval policy allow a request to expand access for the operation at issue?
3. If so, does the request go to the user or to automatic review?

Report unknowns separately. Recheck after switching profiles or resuming. A configured
reviewer is not evidence that any particular request reached it.
[Approval policy and reviewer](https://learn.chatgpt.com/docs/config-file/config-reference)

With automatic review active, eligible approval requests go to a separate
reviewer. Already permitted actions run without that review. Eligible requests can include
escalations, prompt rules, outside-root edits, and eligible app/MCP requests. `never`
provides no interactive request to review. A review denial requires a materially safer
alternative or user decision; do not retry indirectly to evade it. If automatic review
is unavailable, retain the sandbox and use manual approval (`approvals_reviewer = "user"`)
with an interactive approval policy. Do not substitute Full access or bypass flags.
[Automatic review](https://learn.chatgpt.com/docs/sandboxing/auto-review)

Reviewer construction/session/parse failures stop the pending action; timeouts also
leave it unexecuted. Report the failure and continue only independent permitted work.
Command rules may allow, prompt or forbid. Check [whether folder limits
remain in force](#no-access-and-command-approvals). Avoid adding blanket approvals.
[Review failures](https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews),
[command rules](https://learn.chatgpt.com/docs/agent-configuration/rules)

## Claude Code: native Auto mode

For a supporting client, merge this key into **user settings** (`~/.claude/settings.json`),
preserving the other `permissions` fields:

```json
{
  "permissions": {
    "defaultMode": "auto"
  }
}
```

Verify **Auto** in the active client. Check folder denials and shell isolation separately.
Don't rely on project settings to select Auto at startup or change a user default
for a project-only request. Use a supported session choice
where available. Editor settings, launch flags, remembered choices and managed policy
can affect the mode. Never assume an editor always forces a particular mode. If Auto
is unavailable, use **Manual** (config value `default`), preserving guards and rules;
do not fall back to `bypassPermissions` or blanket execution grants.

Auto uses a classifier for eligible actions, not every read or working-directory edit.
Narrow pre-existing allows can resolve before classification, subject to documented
exceptions. Entering Auto drops broad execution allows; do not add or restore broad
`Bash(*)` grants to bypass that behavior. If Auto fails or blocks, preserve its denial
or manual fallback and investigate. Content-scoped `ask` rules can still prompt in Auto;
retain these intentional human checkpoints. Auto is not operating-system isolation.
[Modes, startup selection, and decision order](https://code.claude.com/docs/en/permission-modes),
[settings precedence](https://code.claude.com/docs/en/settings)

## Hooks remain additional guards

Use this section to assess existing hooks. Keep them in place and leave new
custom hooks for a separate task. Check that the app invokes the hook and
recognizes its denial. Distinguish an intentional block from a script that
couldn't start.

| Client | Failure and coverage that matter |
|---|---|
| Claude Code | For a supported synchronous command/HTTP policy hook, `onFailure: "block"` (2.1.295+) blocks startup failure, unexpected exit, timeout, or invalid output. Exit 2 is a supported blocking result. Without explicit failure handling, failures often continue through ordinary permissions. Background/completion hooks have exceptions. |
| Codex | Supported `PreToolUse` denial or exit 2 with a reason blocks. Outer startup errors, timeouts, or malformed/unsupported output may allow the tool to continue; wrapper-level failure handling alone is insufficient. Non-managed hooks need trust and may be skipped pending review. |

Codex matches shell/`exec_command` as `Bash` and patches as `apply_patch`/`Edit`/`Write`.
A file-edit matcher does not inspect interpreter file operations. Hosted tools and
specialized paths may be excluded; `write_stdin` does not rerun `PreToolUse`.
Post-tool checks cannot undo effects, and background hooks cannot block the original
operation. State those limits when a check is unavailable; never report it as passing.
[Claude hook failures](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails),
[Codex hook coverage and trust](https://learn.chatgpt.com/docs/hooks)

## Optional stronger privacy: agree the boundary first

Use the selected paths and the tools the user works with. Clarify only
what changes the decision. Separate read denial from write protection.
Never scan the home directory or probe credentials to identify risks.

Claude `Read`/`Edit` rules protect documented tool paths and recognized shell access;
they do not reliably constrain arbitrary interpreter reads. An optional shell sandbox
can constrain commands and descendants, but has separate exclusions, retries, and
failure settings. It does not contain native file tools, hooks, MCP, or all helpers;
native Windows commands lack that sandbox. Whole-runtime privacy may need a separate
account, container, or VM with only required inputs mounted.
[Claude path permissions](https://code.claude.com/docs/en/permissions#read-and-edit),
[optional sandbox](https://code.claude.com/docs/en/sandboxing)

Codex supports beta profile read denials on capable backends; separately managed
deny-read requirements have their own limits. In native Windows, managed `deny_read`
covers direct file tools, not shell-subprocess reads. Do not infer privacy from a saved
profile or assume identical enforcement across platforms. Review a specific native
boundary or outer isolation separately. These examples enable neither.
[Managed read denials](https://learn.chatgpt.com/docs/enterprise/managed-configuration#enforce-deny-read-requirements),
[Windows backends](https://learn.chatgpt.com/docs/windows/windows-sandbox)

## Connected tools and remote hosts need their own controls

Only discuss a tool as part of the current setup when the user or
in-scope evidence identifies it. A synced location, an available integration
or a saved sign-in reference doesn't establish a connection or access to
these files. If a connection is confirmed, report only the permissions you
know. A future connection belongs in a conditional reminder, if relevant.
Checking an account needs separate permission.

Local command boundaries do not supply service-side authorization for MCP, connectors,
browser/computer use, hosted search, or cloud execution. Review actual tools, permissions,
approvals, and data flow separately. Claude Desktop-delivered connectors have different
controls from CLI MCP; do not assume a CLI MCP restriction reaches those connectors.
Computer use may see material already open in an approved app even when file-tool access is
restricted. Some routes do apply file checks: Claude Code's Chrome attachment tool specifically
requires session Read permission. Do not generalize that upload check to every browser or
computer-use path. [Chrome attachment checks](https://code.claude.com/docs/en/chrome#upload-files-to-web-pages),
[OpenAI profile scope](https://learn.chatgpt.com/docs/permissions#what-profiles-control),
[Claude Desktop computer use](https://code.claude.com/docs/en/desktop#let-claude-use-your-computer).

In Claude Desktop on Mac, distinguish a command sent directly to the
[Terminal panel](https://code.claude.com/docs/en/desktop#run-commands-in-the-terminal)
from one run by [Claude Code in a terminal](https://code.claude.com/docs/en/cli-reference).
Check which commands the [Bash sandbox](https://code.claude.com/docs/en/sandboxing) covers.

The panel asked for approval on November 27 (7.37095.0, a permitted file
read) and December 18 (19.28495.1, the same permission query that ran in
the sandbox). Both prompts warned the command would run outside Claude's
sandbox. We declined both. This confirms the approval step for those requests.
What an approved command could access remains unverified. Control your Mac
read a permitted dummy file in November. No protected operation ran through
either tool. Neither offered a separate folder permission display in our checks.

An allowed network destination is not a guarantee against exfiltration to that service.
[Codex MCP](https://learn.chatgpt.com/docs/extend/mcp),
[Claude connector control matrix](https://code.claude.com/docs/en/mcp#how-connectors-reach-claude-code)

## Cluster sessions and jobs

Security Setup works without another skill. Review access where the work runs.
Use a site's current guidance for approved data, accounts and software. An
optional HPC skill can help with connections, allocations and job submission.
Reuse an agreed connection and project layout. Don't start a connection,
load modules, copy settings, change shared permissions or submit jobs during
a settings review.

1. **This computer.** If a local chat sends work elsewhere, describe its local
   access and mark remote access separately. A mounted folder and a copy on
   the cluster can have different controls. A local rule won't protect a copy.
2. **Cluster session.** Identify what actually started the agent. Check remote
   defaults, project rules and active access within scope. A desktop window
   can control a remote process. Loading a module in an unrelated terminal
   doesn't put that process inside it. [Claude Desktop SSH](https://code.claude.com/docs/en/desktop#ssh-sessions)
   uses its own remote software. [Codex remote connections](https://learn.chatgpt.com/docs/remote-connections)
   also need a remote check. [Claude Remote Control](https://code.claude.com/docs/en/remote-control#connection-and-security)
   continues the original session.
3. **Submitted jobs.** A scheduler can start a separate process with different
   access. Report job access separately, even for the same path. If unknown,
   say “I can't confirm that the job is prevented from changing your inputs.”

### What the three choices mean on a cluster

| Choice | In the cluster session | In a separate job |
|---|---|---|
| Keep my current settings | Explain the current rules and what the account can still reach. | Keep existing submission and storage protections. Flag unknown access. |
| Restrict selected folders | Check read-only and no access in the file tools and commands the user needs. | Check whether the job itself has those limits on the same inputs and outputs. |
| Allow only selected folders | Confirm which project, outside inputs, software and working space are visible. Check an unlisted folder only in an approved dummy test. | A separate job needs its own verified isolation. Keep this choice open if only the chat is restricted. |

If the researcher needs data outside the project, check whether the software
that started this session can give the agent read-only access to that folder.
Use the site's guidance and the installed version's help within the agreed
scope. If support is confirmed, offer to help set up just the selected folder
and explain whether a new session is needed. Get approval before adding access.
If support is unclear, say so and leave access unchanged. Verify the actual
session separately before reporting the folder as read-only.

For a firm limit, look for site-enforced storage permissions or a job environment
that restricts what the job can reach. If the same account can change those
controls, explain the gap. Don't change a shared dataset's permissions.

### Job submission preferences

Start with instructions already visible to the agent handling the jobs.
Inspect other instruction files only with permission. A folder review alone
doesn't cover that check. Summarize only relevant guidance. On later reviews,
show the current preference and where it applies. Preserve existing approval
requirements. Explain any conflict and leave the disputed edit pending.

Give the three choices in [Help](help.md) equal weight. Honor the user's
choice in this chat even if they decline to save it. For a new preference,
propose the corresponding wording for future chats.

- **Keep my current submission process.** Leave existing instructions alone.
- **Show me before submitting.** “Before submitting a cluster job, show me
  what will run, the resources requested, inputs and files it may create or
  overwrite. Wait for my explicit approval of that job. Automatic approval
  doesn't count.”
- **Prepare the job for me to submit.** “Prepare the job script for my review.
  Leave submission to me. Do not submit it yourself.”

Reuse the chosen scope. If unclear, ask “Should this apply across projects
in this app or only in this project?” Reviewing **Both** doesn't choose a
destination. Use the instruction file that applies to the selected app,
computer and scope. Follow the existing workflow for [Claude Code](https://code.claude.com/docs/en/memory)
(`CLAUDE.md`) or [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
(`AGENTS.md`). Check for an active override. Keep the preference outside
plugin-managed sections. Never create an override just to save a preference.

If the instruction already matches at that scope, write nothing. Otherwise
follow section 4 of the skill. Check [who could see the file](#who-could-see-the-file).
Preview the exact wording and destination, including any file creation. Show
how an update would replace just the previous preference. Save and verify
only after approval. If the destination is unclear, leave files unchanged.
Say what was saved and what applies only in this chat. A saved instruction
guides chats that load it. It cannot enforce a pause, authorize a submission
or limit a running job's file access.

If the user wants a prompt, distinguish a reminder from an enforced stop.
[Claude command rules](https://code.claude.com/docs/en/permissions#bash)
can request approval for matching submission commands.
[Codex rules](https://learn.chatgpt.com/docs/agent-configuration/rules)
can reject matching requests to run outside the sandbox or route them for
review. Auto may decide. If no one can answer a request, the command may
stop without showing a prompt. Verify the active rule and the actual command form.
Neither mechanism limits the files a running job can use.

### Evidence from one Yale cluster

Use this example only for the matching route. Other sites may use different
clients, storage and schedulers. Check [YCRC's agent guidance](https://docs.ycrc.yale.edu/ai/aicodingtools/)
and [commercial service rules](https://docs.ycrc.yale.edu/ai/commercial-coding-agents/)
before recommending a Yale setup. YCRC documents `--bind` for its
[locally hosted agents](https://docs.ycrc.yale.edu/ai/local-coding-agents/).
For commercial Claude, check the installed module's own help before offering
this option. Don't assume the same command works in both environments.

These tests used synthetic data on Bouchet compute nodes on December 14, 2026.

- **YCRC commercial Claude module 2.1.314-0.1, Opus 5.5, Auto.** The starting
  project was writable, including its subfolders. This version's help
  (`claude --ycrc-help`) described how to add an outside folder as read-only.
  Claude could read the test input there but couldn't create a file in that
  folder. This result applies only to sessions started with that module.
  It doesn't establish protection for Desktop SSH, Codex or submitted jobs.
  Neither the shell nor the built-in read tool could see an unlisted folder
  next to the project. After adding project rules, built-in tools read the input
  inside the project but couldn't create a file there. They couldn't read or
  create in the closed folder. Claude declined the corresponding command.
  Protection inside the project for programs such as R remains unverified.
  A job-command approval rule was in place when a harmless version check
  stopped without an approval interface. This didn't establish which rule
  stopped it or whether a person would get a prompt.
- **Codex CLI 0.177.4.** The Linux sandbox enforced read-write, read-only and
  no access for the tested command. An unlisted sibling was readable under
  the broader profile and hidden under the allow-only profile. Starting required
  a read exception for the exact Codex executable. The restricted profile
  couldn't start the site's job submission program. This diagnostic did not
  test Auto decisions, built-in editing or Desktop adoption.
- **Slurm.** A [batch job](https://slurm.schedmd.com/sbatch.html) submitted
  from the Yale container during a startup check reported the same attached
  input as writable. It checked permissions without reading or changing the
  file. Separate file permissions on two dummy files still applied. This
  tested the container and job environments, not approval of a submission by Auto.

## Optional checks for a specific unanswered question

Routine review and readback use settings and session information only. For a separately
approved test, use a disposable project and isolated settings on the agreed client and
host. Keep them outside personal folders and synced storage. Use only harmless synthetic
files. Confirm that the expected rules are active before attempting any protected
operation. Choose only the checks needed for the question.

- **Folder rules.** Compare permitted work with the affected denial for each tool
  claimed, including shell or interpreter access. Distinguish a denial from a missing
  file or a refusal before execution. A single blocked folder cannot prove allow-only
  access. Check the default rule and an unlisted dummy folder too.
- **Automatic review.** Observe an eligible harmless request and the actual review
  result. An already permitted operation tells you nothing about the reviewer.
- **Project changes.** Compare the active settings and next operation after a switch
  or resume. Use two isolated projects to check project-specific selection.
- **Protected settings.** In a disposable copy, check direct and shell edits, replacement
  through the parent, an ordinary permitted edit and the separately reviewed update.
- **Existing guards.** For an approved test, check that the client invokes the
  guard. Test a missing helper or malformed input only in an isolated copy.
  Leave the working guard intact. If you can't isolate the failure, report
  that behavior as unverified.

Include remote, network or connected tools only when explicitly in scope. Never
broaden permissions to finish a test. Stop on unexpected access or a refusal.
Clean up only the agreed temporary material. Report the app, version, host, mode,
tools, outcomes, limitations and any leftovers in chat. If expected enforcement is
absent, stop relying on that protection.
