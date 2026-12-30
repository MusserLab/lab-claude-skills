# Research Plugins

Research workflows for Claude Code and Codex, developed in the Musser Lab and available to
anyone working with research code and data.

These plugins help an AI agent plan analyses with you, handle data carefully, write readable
code, preserve how results were produced, and explain its work. They also provide procedures for
specific tasks, including researching single-cell markers, building protein phylogenies, and
preparing figures.

Setup starts with **Research Core**, explains the other packages, and asks which you want to
include. You do not need to belong to the lab or use Yale's computing systems.

[Get started](#get-started) | [Choose your packages](#choose-your-packages) |
[Everyday use](#everyday-use) | [Add packages later](#add-packages-later) |
[Updates](#updates) | [Security](#security-setup) | [Recovery and removal](#recovery-and-removal)

[Credit and citation](CITATION.md) · [License](LICENSE) · [Release notes](CHANGELOG.md)

## What the plugins add

A **skill** is a set of instructions for a recurring task. It can include examples, templates,
and helper scripts. A **plugin** packages related skills so you can install and update them
together.

You usually work in ordinary language: "Help me plan this analysis," "Explain this script," or
"Review this workflow for mistakes." The agent can select a relevant installed skill, and you
can ask it to use one explicitly. You do not need to memorize commands.

Research Core also offers **agent instructions**: guidance for how the agent works
with you, including when to discuss scientific choices, how to preserve existing work, and how
to explain uncertainty and review results. Setup lets you inspect and adopt those instructions
without replacing your personal guidance.

The agent helps with the work; you remain responsible for scientific decisions and interpretation.

## Choose your packages

| Package | What it is for | Included examples |
|---|---|---|
| **Research Core** (`research-core`) | The common toolkit, included in setup. | Planning, data handling, debugging, code explanation and auditing, analysis distillation and review dashboards, plotting and figure export, security setup, and session wrap-up. |
| **Single-cell Research** (`single-cell-research`) **In development** | Exploring marker genes and cell-type functions. | Currently includes marker research prompt preparation and report processing. |
| **Genome Annotation** (`genome-annotation`) | Looking up genes, making protein phylogenies, and assessing sequences. | Gene lookup, protein phylogeny, tree formatting, BUSCO, and HMMER. |
| **Yale Research** (`yale-research`) | Guidance for researchers using Yale services. | HPC setup and workflows, Globus transfers, and Yale Lux collections. |

During setup, the agent explains these choices, recommends packages relevant to your work, and
asks which to install. You can choose both scientific packages, add Yale Research if you use Yale
services, or start with Core and add others later.

Single-cell Research currently supports marker research prompts and report processing. A broader
single-cell analysis and plotting workflow is still in development. General plotting and figure
export are in Research Core. Genome Annotation's protein phylogeny workflow can be used on your
own sequences without first running a genome annotation analysis.

Scientific software and databases need their own setup; Yale services require your own authorized
access.

For a settled analysis, ask **"Help me simplify this analysis so another researcher can understand
and run it."** Analysis distillation preserves the scientific method and evidence while improving
the retained code and reproduction instructions. To inspect existing work, ask **"Build an analysis
review dashboard for this workflow."** The dashboard connects scientific questions, actual outputs
and complete source code; it makes missing evidence visible. On a cluster, the normal handoff
includes a portable ZIP with one clearly named HTML overview and one supporting-files folder.
Download, unzip, and open that overview in your browser; the review identifies files left on the
cluster. Neither procedure accepts results or publishes a repository for you.

## Get started

Start with **Research Core**, the common research toolkit. During setup, you can also choose
**Single-cell Research**, **Genome Annotation**, and **Yale Research**.

Open Claude Code or Codex and paste this prompt:

```text
Help me install Research Plugins from
https://github.com/MusserLab/lab-claude-skills.

Read the README and help me install Research Core. Explain the optional
packages and ask which I want to add.

Once Core is installed, use its Plugin Management skill. If it isn't
available yet, stop and help me reload the client and resume in a fresh chat.

Explain what Core's instructions would change across my projects. Ask if
I want them in my user-level CLAUDE.md or AGENTS.md. If I do, show me the
exact edit, including any new file, and wait for my approval.

Show proposed changes first and preserve my existing instructions and
customizations. If I currently use or previously used the Lab Skills plugin,
help me switch safely.
```

Installing Research Core makes the **Plugin Management** skill (`research-plugin-management`)
available. It helps you add packages, check what is installed, update your plugins,
and review changes to the agent instructions. For example, you can ask: **"Update my Research
Plugins."** The same skill manages Core and whichever optional packages you installed.

<a id="moving-from-lab-skills"></a>

**Already using Lab Skills?** Lab Skills 1.12.1 is permanently frozen and will receive no further
updates. Existing installations and releases remain available. Setup compares the packages
first and asks separately before reading your settings. Keep your customizations. If you skip
a required check or a replacement cannot be verified, leave the affected component active.
Keep Lab Skills enabled while a protection still depends on it.

<a id="agent-collaboration-instructions"></a>

### Agent instructions

You can choose whether to adopt these instructions. They go in a clearly marked `RESEARCH-CORE`
section of your active user instruction file: `CLAUDE.md` for Claude Code or `AGENTS.md` for Codex.
Setup resolves your actual configured file and shows a separate diff before changing it.
The usual user-level paths are `~/.claude/CLAUDE.md` for Claude Code and `~/.codex/AGENTS.md`
for Codex; configured homes can change them. If the file is absent, setup proposes creating it.
The complete shared instruction text goes inside the marked section, rather than only a link
to another document. This is separate from a project's own instruction file.
Personal guidance outside the section is preserved. These instructions guide how the agent
works with you; your project's methods and personal preferences stay in place.

The instructions explicitly require the agent to load data-handling guidance before writing
data-manipulating code, script-organization guidance before creating an analysis script,
debugging guidance before proposing a fix when the cause is unclear, and Conda guidance when
choosing or using Conda. Essential rules also remain readable directly in the instruction block;
the reminders do not guarantee that an agent will follow every instruction.

The instructions require explanations that work when you return after a gap: what question was
asked, which inputs were used, how the result was obtained, what it tells us and what is uncertain.
Necessary terms are explained where they appear. For example, "pooled cells" should identify which
cells were combined and why. A glossary alone does not make a report understandable.

The instructions also keep source origins and credit connected to the work. Use existing data,
bibliography and source records; a small project-root `SOURCES.md` is a fallback for code or assets
without a suitable record. Keep source pointers and required notices with borrowed material, and
check that citations and credits reach the recipient when preparing work to share. Recording a
source does not establish reuse permission or scientific suitability.

### On Windows

Use the same setup prompt. The agent checks whether it runs natively on Windows or in WSL2,
which have separate installation and instruction files.

Native Windows setup uses a reviewed edit of the marked instruction section: show the exact
change, keep a backup, preserve the file's encoding and surrounding text, and verify the result.
This step does not require installing Python. An unavailable safe edit or check remains an unfinished step.

<a id="3-check-it-in-a-fresh-chat"></a>

### Check it in a fresh chat

Start a new chat and ask:

> Check that my selected Research Plugins and any agent instructions I adopted
> are active, and that old overlapping Lab Skills copies are inactive. Do not change anything.

Then try a small task, such as asking the agent to explain an existing script without editing it.

Repeat installation and setup for each client and execution host you use. Installing on your
laptop does not install anything on a cluster, and updating Codex does not update Claude Code.

## Everyday use

<a id="all-skills"></a>

| What you want to do | Something you can ask | Skills used |
|---|---|---|
| Plan an analysis | "Help me plan this analysis. Discuss the scientific choices with me before implementing it." | Core: `planning`. |
| Understand code | "Walk me through this script: its inputs, operations, assumptions, and outputs." | Core: `learn-code`. |
| Audit an analysis script | "Audit this analysis script for errors and explain your findings." | Core: `audit-script`. |
| Make and export an R figure | "Help me make this plot in R, then export it for review." | Core: `r-plotting-style`, `figure-export`. |
| Prepare a cell-type marker report | "Prepare a cell-type marker report: make a research prompt I can run in ChatGPT Pro or Claude Max." | Single-cell: `deep-research-genelist`. |
| Process completed marker reports | "Process these cell-type research reports into readable reports and summary tables." | Single-cell: `deep-research-reports`. |
| Make a protein phylogeny | "Make a protein phylogeny from these sequences." | Genome Annotation: `protein-phylogeny`; `tree-formatting` for display. |
| Set up Yale HPC | "For this project, help me choose how to work on Bouchet. Keep my working connections, walk me through setup and test it with disposable files." | Yale Research [HPC guide](plugins/yale-research/skills/hpc/references/project-setup.md#first-visit). Native Windows remote setup is provisional. |
| Return to a project | "Which connection did we use for this project? Check my last job and help me reopen the same folder and chat." | [Coming back](plugins/yale-research/skills/hpc/references/project-setup.md#coming-back). |
| Reconnect to a Bouchet session | "I got a different login node. Check whether my original job is still running before requesting another one." | [Optional reconnect helper](plugins/yale-research/skills/hpc/references/editor-ssh-setup.md#optional-bouchet-reconnect-across-login-nodes). |
| Plan a Globus transfer | "Show me where each folder would go and how we would verify every file. Wait before transferring anything." | [Globus transfer](plugins/yale-research/skills/globus-transfer/SKILL.md#match-folders-across-storage-systems). |
| Finish a session | "Wrap up this work and record what changed and what remains." | Core: `done`. |

Every selected skill includes brief help explaining its purpose, needed inputs, outputs and limits,
with an example request. Ask **"What does this skill do, and how would I use it?"** or name the skill.
An explanation request does not start its workflow; ask separately to perform the task.

For cell-type marker research, the agent prepares a prompt from your dataset or marker results.
You run that prompt in your chosen research session, then bring the report back for processing
and biological review. The plugin does not automatically send your data to another service.

Ask **"How do I use these research plugins?"** for help and more examples. For a new project,
ask it to help record your environment, run commands, and project-specific methods in the
project's own instructions.

## Add packages later

Ask:

> Show me which Research Plugins I have and explain the other available packages.
> Help me add the ones I choose.

Or name the package: **"Add Single-cell Research to my existing setup."** The agent keeps your
existing choices and instructions and adds only what you select. You do not need to start setup
again.

## Updates

See the [release notes](CHANGELOG.md) for the changes in each package. Yale Research 0.1.4
requires Research Core 0.2.5 or later for Plugin Management. When updating packages separately,
update Core first. If Core is pinned below 0.2.5 or its update fails, leave Yale at its current
version. Keep disabled packages disabled. The manager needs Core enabled in the client you use.
Genome Annotation 0.1.3 and Single-cell Research 0.1.2 require Core 0.1.0 or later.

### Check what is new

> Check what is new in Research Plugins. Compare the published release with my installed
> versions and agent instructions, and summarize changes without changing anything.

This checks the published release as well as your installed versions; a cached catalog alone
does not show whether you are current.

### Update your plugins

> Update my installed Research Plugins from MusserLab/lab-claude-skills. Show changes first.
> Preserve customizations, disabled packages and pins. Check Core's version before updating Yale
> separately. After the packages change, give me a prompt to finish in a fresh chat.

This covers every installed Research Plugins package from **this repository**. It also checks any
retained Lab Skills installation affected by the marketplace update. It preserves your
package selections and enabled/disabled choices. It does not install packages you have not chosen
or update unrelated plugins. An intentional release pin stays pinned unless you choose to move it.

A guided update checks three things:

- **Installed plugins:** their skills, examples, and helpers.
- **Overlapping copied skills:** relevant personal/project copies, including skills installed
  separately before they joined a plugin. The agent compares instructions and resources, preserves
  customizations, and shows any proposed backup and reversible deactivation for your approval.
  Unresolved differences or unavailable checks stay explicitly unfinished.
- **Adopted agent instructions:** changes are shown separately before updating the
  marked section of your user instructions.

The Plugin Management skill (`research-plugin-management`) is the shared entry point for setup, help, adding packages,
checking what is new, overlap checks, and updates. Routine updates preserve personal instructions,
do not repeat the full legacy migration, and do not adopt instructions you previously declined.

### Finish in a fresh chat

After an update or recovery, restart or reload the client if prompted. **Start a fresh chat**
even if the old chat reported no changes.
Core's manager and bundled instructions have new names in 0.2.5. An old chat may still be
comparing the previous files. This step also applies after automatic updates.

> Check my installed Research Plugins, versions, pins and enabled states. Use the manager from
> the installed version of Core to compare copied skills and preview any changes to instructions
> I previously adopted. Preserve my customizations and wait for approval before editing anything.

For package status, use the plugin list or check only the relevant plugin settings locally.
Keep full settings files out of chat. If the installed manager is unavailable, pause here.

**Used an early preview with the same version number?** Compare the installed files with
the release inventory before adopting instructions. In one Claude Code test the version
looked right but the files came from an older preview. Pause if they differ. A separately
approved reinstall of the affected package fixed the test copy. Preserve local choices,
check disabled packages again and verify the files. Leave the cache itself alone.

If a package operation or verification fails, the agent reports what changed, what stayed
unchanged, and what is unknown. It stops before instruction changes until the package state
is resolved with you; it does not silently restore or replace anything.

Automatic package updates depend on your client and settings. Even when plugin files update
automatically, adopted agent instructions still need a separate check.

## Security setup

Start with [Security Setup help](plugins/research-core/skills/security-setup/references/help.md).
You can ask for an explanation without starting a check.

> What can this chat read or change in my project? Explain my options before inspecting anything.

Choose whether to check user settings, this project, both or neither. A local helper filters
settings before reporting them. Folder paths may appear in the chat. Saved commands stay
private. Checking settings does not open your documents.

Check three things separately in the chat doing the work. Can you edit this project?
Are the particular folders you want to protect blocked? Is **Auto** on? Auto can approve
some requests without asking you. A saved rule may be missing from the current chat's
report. Treat its effect as unconfirmed. Leave a matching setup alone.

Testing with dummy files needs separate consent. Review and approve any change and how to
undo it. Installing a plugin leaves your settings in place. Test results apply only to the
tools and actions tried. Windows and WSL guidance includes an optional local check.
See the [client guidance](plugins/research-core/skills/security-setup/references/client-controls.md)
and [what was tested](docs/research-plugin-compatibility.md#combined-release-checks).

## Credit and citation

Jacob Musser and the Musser Lab, Yale University, developed Research Plugins. The
[MIT license](LICENSE) covers eligible original work in the maintained packages and
their public infrastructure. Frozen Lab Skills 1.12.1 is excluded. Preserve third-party
notices, including the [Dunn Lab notice](plugins/research-core/skills/analysis-distillation/references/DUNN_LAB_LICENSE.md).
[Citation is welcome and voluntary](CITATION.md). Each package includes its own version.

## Recovery and removal

### Return to a retained release

Ask:

> Help me recover my Research Plugins using a verified retained release.
> Show the affected packages, source, instruction changes, and way back before changing anything.

Recovery can affect several packages sharing a marketplace. Keep personal instructions,
package choices and intentional pins. **Reinstalling can re-enable disabled packages in both
Claude Code and Codex.** Record which packages were disabled before switching. Restore those
choices through the client's plugin controls or supported configuration and verify them
before using the recovered packages.
Use a verified retained tag or commit. Leave installed caches and existing tags alone.
[Finish in a fresh chat](#finish-in-a-fresh-chat) with the restored manager
(`research-core-setup` in 0.2.4). Review any instruction change separately.
The first backup may predate later personal edits. Compare the marked section and preserve
your current instructions outside it. Never restore the whole backup over your current file.

### Remove a package

Ask:

> Help me remove the Research Plugins I choose. Show the package changes and any separate
> removal of adopted agent instructions before applying them.

If you want the adopted `RESEARCH-CORE` section removed, do that while Plugin Management is
still available, preserving all surrounding personal instructions. Uninstalling the plugin
does not remove that section, and removing the section does not uninstall the plugin.
Keep the marketplace while another installed package uses it.
Keep Research Core while you use any optional package.

## Report a problem or suggest an improvement

Ask the agent to **draft a plugin feedback report for your review**, or open an issue in the
[public GitHub issue tracker](https://github.com/MusserLab/lab-claude-skills/issues).

Include the plugin and version, client, operating system, what you expected, and what happened.
Use a small non-sensitive example. Remove credentials, personal paths, private data, and
unpublished results before posting.

Release information: [CHANGELOG](CHANGELOG.md),
[GitHub releases](https://github.com/MusserLab/lab-claude-skills/releases),
[maintainer compatibility record](docs/research-plugin-compatibility.md).
Official plugin documentation:
[Claude Code](https://code.claude.com/docs/en/discover-plugins),
[Codex](https://learn.chatgpt.com/docs/plugins).

## Manual commands

These optional terminal commands are for readers who prefer to manage packages themselves.
For guided setup and updates, use the prompts above.

### Manual installation

<details>
<summary>Terminal commands for an existing CLI</summary>

These are terminal commands, not prompts to paste into an agent. They assume a new marketplace
registration in the named client. If `musser-lab` is already registered, ask the agent to check
its source, installed packages, scope, and pins before changing it.
Run them on the host where the agent executes; Claude examples below use user scope.

Both clients use the published moving channel `codex/research-plugins-release`.
Verify the published release and matching inventory before installation.
An intentional fixed-release pin should stay pinned.

For **Codex CLI**:

```bash
codex plugin marketplace add MusserLab/lab-claude-skills --ref codex/research-plugins-release
codex plugin add research-core@musser-lab
codex plugin list
```

For **Claude Code CLI**, user scope:

```bash
claude plugin marketplace add "MusserLab/lab-claude-skills#codex/research-plugins-release" --scope user
claude plugin install research-core@musser-lab --scope user
claude plugin list
```

Install a chosen optional package with another `plugin add` or `plugin install` command,
replacing `research-core` with `single-cell-research`, `genome-annotation`, or `yale-research`.
Core and each selected optional package must be installed explicitly.

Once Plugin Management is available, ask **"Set up Research Core. Explain the optional agent
instructions and ask whether I want them. Show any edits for approval first."**
A different installation scope or client version needs its matching supported route;
check native help when syntax differs. Desktop uses its supported repository marketplace
route, which the agent should establish in your actual client.

</details>

### Manual updates

<details>
<summary>Terminal commands for an existing CLI installation</summary>

Use the matching commands for your existing source and scope. Keep an intentional pin pinned.
Before running them, check whether the shared marketplace operation would also affect a
retained Lab Skills installation and preserve its state.

For **Codex CLI**, the marketplace operation updates installed packages:

```bash
codex plugin marketplace upgrade musser-lab
codex plugin list
```

Check the resulting versions. If Core and Yale are incompatible, stop setup and resolve the
mismatch before continuing. Keep existing pins and disabled choices.

For **Claude Code CLI**, user scope, refresh the catalog and update Core first.

```bash
claude plugin marketplace update musser-lab
claude plugin update research-core@musser-lab --scope user
claude plugin list
```

Verify Core reached **0.2.5 or later** before updating Yale to **0.1.4**. If Core is pinned
below that version, its update fails or you cannot verify its version, leave Yale unchanged.
Repeat Claude's `plugin update` for each installed optional package whose requirements are met.
Run `claude plugin list` again to check the results.

For either client, [finish in a fresh chat](#finish-in-a-fresh-chat). Package commands leave
your adopted instructions and separately copied skills unchanged.

</details>

### Manual removal

<details>
<summary>Manual package removal commands</summary>

For **Codex CLI**:

```bash
codex plugin remove research-core@musser-lab
```

For **Claude Code CLI**, user scope:

```bash
claude plugin uninstall research-core@musser-lab --scope user
```

Replace `research-core` with another selected package when removing it. These commands remove
packages only; they do not remove adopted agent instructions.

</details>
