# Explaining Research Plugins

This reference is for the agent when answering a user's question about these plugins.
Read the relevant section and adapt its short explanation to the question. The user does not
need to read this file. Follow `SKILL.md` for procedures and permission boundaries.

Start with the direct answer, explain what it means for the user's setup, and give one useful
next step when needed. Use plain language and verified facts about their installation. Do not
recite every section or present an available package as installed without checking.

## What the plugins provide

These plugins give Claude Code and Codex procedures for recurring research tasks. Research Core
supplies the common toolkit; optional packages add more specialized procedures. They come from
[MusserLab/lab-claude-skills](https://github.com/MusserLab/lab-claude-skills).

| Package | Simple explanation |
|---|---|
| Research Core | Planning, careful data handling, debugging, code review, plotting and session wrap-up. Included in setup. |
| Single-cell Research — **in development** | Preparing prompts to research cell-type markers and organizing the resulting reports. A full single-cell analysis workflow is still in development. |
| Genome Annotation | Looking up genes, building protein phylogenies, and assessing sequences. |
| Yale Research | Guidance for Yale computing clusters, Globus transfers and Lux collections. Requires the user's own authorized access. |

For "How do I use these research plugins?", explain that the user can describe the task normally,
for example, "Help me plan this analysis" or "Walk me through this script." The agent can load a
relevant installed research skill. Plugin Management (`research-plugin-management`) handles
installation and maintenance of this collection. Project methods and scientific decisions remain
with the researcher.

## First installation

Start with Research Core and choose any optional packages that fit the work. The agent explains
those choices, shows proposed changes, and preserves existing instructions and customizations.
Installing Core is separate from adopting its instructions. If Plugin Management isn't available
yet, pause setup and resume in a fresh chat before making any instruction changes.
The [public README](https://github.com/MusserLab/lab-claude-skills#get-started) has the starting prompt.

Check setup in each application and computer used. Installing in Codex does not install in Claude
Code, and installing on a laptop does not install on a cluster. On clusters with a shared home
directory, first check whether an existing installation is already available. Reload or start a
new chat when needed to check that the selected skills and instructions are available.

## User-level CLAUDE.md or AGENTS.md

`CLAUDE.md` for Claude Code and `AGENTS.md` for Codex tell the agent how to work across projects
when used at the user level. Research Core includes written guidance on when to load skills,
discuss scientific choices, preserve work and explain results. The user can choose to add that
guidance to their file.

The content comes from Core's bundled instruction document. The agent shows the proposed edit,
adds it in a clearly marked section, and preserves existing personal guidance. If the file is
missing, it proposes creating one. Project-specific instructions remain in the project.

Example request: "Use Plugin Management to update my user-level CLAUDE.md or AGENTS.md with
Research Core's guidance. Show me the changes first and preserve my customizations."

## Adding packages and checking updates

For "Add Single-cell Research to my existing setup", explain that the agent adds the selected
package while keeping the existing choices and user-level instructions.

Check the minimum Core version in the release notes before adding or updating a package.
Yale Research 0.1.4 needs Research Core 0.2.5 or later. If you keep an older Core version,
keep the matching older Yale version too. If Core fails to update, leave Yale unchanged.

For "Check what is new in Research Plugins", explain that the agent compares the published
release with installed versions and summarizes the differences without changing anything.
A cached package list alone does not establish whether the installation is current.

For "Update my Research Plugins", explain the three parts of a guided update:

- Update installed packages from this repository, keeping the chosen packages, enabled/disabled
  settings and any version the user chose to keep unless they agree to change it.
- Separately review changes to Core's guidance in the user-level instruction file.
- Check for overlapping skills copied into personal or project folders, preserving customizations
  and showing any proposed replacement or deactivation before making it.

After an update or recovery, start a fresh chat even if the old one reported no changes.
Ask it to check versions and enabled states, use the installed manager to compare copied skills,
and preview changes to any instructions you already adopted. A first backup may predate
personal edits, so compare the marked section instead of restoring the entire file.

Automatic updates depend on the client and its settings. Updating plugin files does not
update the user-level instruction block or separately copied skills automatically.

## Moving from Lab Skills

Lab Skills 1.12.1 is frozen and will receive no further updates. The agent compares the packages
without opening your security settings. It checks for copied skills and preserves customizations.

Core doesn't automatically replace the old plugin's security checks. If a review of your user
or project security settings is needed, Security Setup explains why and asks first. If you
decline or the agent can't verify a replacement, it leaves the old plugin or copied skill
active and explains why. Other changes you approved can proceed independently.

## Yale cluster access

Yale Research supplies the detailed cluster setup guidance. Plugin Management helps select or
add Yale Research and routes cluster questions to its installed HPC skill. Package installation
and cluster account or connection setup are separate steps. Adding a cluster should preserve
connections that already work.

## Removal and problems

Uninstalling Core does not automatically remove its guidance from the user-level instruction
file. Removing that guidance is a separate, previewed edit that preserves personal instructions.
If the user wants both removed, remove the guidance while Plugin Management is still available.
Keep Core while an optional package needs it, and keep the marketplace while another installed
package uses it.

When something fails, state what completed, what did not, and the next useful step. Do not call
an unavailable check a success. A problem report should identify the package and client versions,
expected behavior and observed result. Draft it for review before submission and keep credentials,
private paths and unpublished work out of public reports. Recovery uses a maintainer-supported
release and separately reviews any matching instruction-file change.

## Earlier names

Older instructions call this management skill `research-core-setup` and call Core's shared
instruction text "agent collaboration instructions." The current names are **Plugin Management**
(`research-plugin-management`) and **agent instructions**.
