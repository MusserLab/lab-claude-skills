---
name: research-plugin-management
description: >
  Manage Research Core, Single-cell Research, Genome Annotation, and Yale Research from
  MusserLab/lab-claude-skills. Use for questions like "How do I use these research plugins?",
  help moving from Lab Skills, installation, updates, removal, checking versions or duplicate
  skills, and reviewing or adding Core's guidance to a user-level CLAUDE.md or AGENTS.md.
  Use the relevant research skill for research tasks.
  This skill does not manage unrelated plugins.
---

# Plugin Management

## Choose the requested operation

- **Explain how the plugins work:** Answer from the relevant section of
  [references/help.md](references/help.md). An explanation alone does not require inspecting
  the user's setup.
- **Check what is installed:** Report the actual packages, versions, sources, and user or project
  installation for the current application and computer. Compare Core's instruction-file guidance
  if requested.
- **Check for updates:** Compare installed versions with published releases, accounting for
  versions the user has chosen to keep. Compare instruction-file guidance if requested. A locally
  stored package list alone cannot confirm whether updates exist.
- **Finish setup:** Core is already installed. Continue with the remaining setup steps, reusing
  the user's choices and completed work.
- **Add packages:** Follow "Add packages later" to install the chosen packages while preserving
  the existing setup.
- **Update plugins:** Follow the update procedure for installed packages from this repository,
  including the separate review of Core's guidance if previously adopted.
- **Check overlapping skills:** Follow the overlap review to compare plugin skills with relevant
  personal or project copies.
- **Add, update, or remove Core's guidance:** Follow the instruction-file procedure. Removing
  that guidance does not uninstall plugins.

Information requests leave plugins, instruction files, and locally stored package catalogs unchanged.

Use the installed plugin's resources and supported commands for the intended application, computer,
and installation. If something required is unavailable, explain what cannot be completed; do not
substitute development files, edit cached plugin files, or improvise another installation.

For package status, use the client's plugin list. If more detail is needed, check only the
relevant plugin keys locally. Never print an entire settings file. If a narrow check isn't
available, report what remains unknown. Security settings require separate permission.

Check the target release inventory (`release/first-release.json`) or release notes for each
optional package's minimum Core version before installing, adding or updating packages.
Keep pins and disabled choices. If Core can't meet a requirement, hold the affected package and
explain why. Stop a combined update if it cannot preserve these choices. The manager needs Core
enabled in the same client and scope. Never enable it without the user's agreement.

Follow the relevant procedure's preview, approval, and preservation requirements. Clarify an unclear
request before making changes.

If a new chat is needed, provide a short resume prompt containing the user's choices, completed
work, and remaining steps. Verify the actual setup when resuming.

## Finish setting up Research Plugins

Use this procedure after Research Core is installed. The
[public README](https://github.com/MusserLab/lab-claude-skills#readme) covers first installation.

1. **Check the existing setup.** Identify the application and computer, and whether the plugins
   are installed for the user or just this project. Check the installed Research Plugins and any
   existing Lab Skills installation or overlapping copied skills. Reuse the user's known choices
   and completed work.
2. **Install any remaining chosen packages.** If optional package choices are unresolved, use the
   [package explanations](references/help.md#what-the-plugins-provide) to recommend relevant options
   and ask which the user wants. Install only the chosen packages still needed. Show the proposed
   changes and obtain approval unless those same changes are already approved. Preserve
   customizations, versions the user has chosen to keep, and enabled or disabled settings. For a
   transition from Lab Skills, follow the migration procedure below.
3. **Review security when needed.** Use `security-setup` if the user requests a security review or
   setup would remove or replace existing protections. Keep those protections until the replacement
   has been verified in the current application.
4. **Offer to add or update Core's guidance.** Explain that its bundled instructions cover when to
   load skills, discuss scientific choices, preserve work, and explain results and uncertainty.
   Ask whether the user wants this guidance unless they already chose. Installation alone
   does not authorize an edit. If they agree, follow the instruction procedure below to update their
   user-level `CLAUDE.md` for Claude Code or `AGENTS.md` for Codex. Show proposed changes first,
   create the file if needed, and preserve existing instructions and customizations.
5. **Check the finished setup.** Confirm that the chosen packages and versions are installed from
   the intended source, in the intended location, with the expected enabled or disabled settings.
   After any required reload or new chat, check that the enabled skills and any adopted instructions
   are available. For a Lab Skills migration, report which old components were disabled and
   which remain active. Report what was verified and anything still incomplete.

For Yale cluster setup or connection help, use the HPC skill included in Yale Research.
If Yale Research is not installed, offer to add it first.

## Migrate from Lab Skills

Use this procedure when moving from Lab Skills to Research Plugins. Reuse the setup choices and
checks already completed.

1. **Compare the packages first.** Use the package contents alone to explain which Lab Skills
   features and protections the chosen packages would replace and which would be missing.

   Before reading user or project security settings, use `security-setup` to explain why the
   check is needed and ask permission for that scope. Reuse explicit permission only for the
   same check in this request. If the user declines, skip the inspection. Use `security-setup`
   before removing or replacing protections.
2. **Preview a reversible change.** Include overlapping copied skills and personal customizations.
   Show the chosen replacements, which old components to disable and how to preserve the user's
   changes. Keep the old installation or a backup so it can be restored. Preserve personal
   instructions and obtain approval unless the same changes are already approved.
3. **Verify the replacements.** Install any chosen packages still missing. Check that replacement
   skills are available and required security protections work in the current application. If a
   replacement is missing or a required check is declined, fails or cannot run, keep the affected
   old component active and report what remains incomplete. Continue only with independent
   changes the user approved.
4. **Disable the old components.** Disable only the agreed components whose replacements passed
   the checks. Use a supported, reversible method. If a protection still depends on Lab Skills,
   leave the whole plugin enabled.
5. **Confirm the transition.** After any required reload or new chat, check that the replacements
   are available and only the intended old components were disabled. Explain what stayed active
   and why, which customizations were preserved, how to restore the old setup, and any gaps.

## Add packages later

Check what is already installed. If the user has not chosen packages, explain the relevant options
using the [package explanations](references/help.md#what-the-plugins-provide) and ask which to add.
Preview and install only the chosen packages. Preserve existing packages, enabled or disabled
settings, versions the user has chosen to keep, and personal instructions.

Check for overlapping personal or project copies of the added skills using the overlap review below.
Verify the addition using "Check the finished setup" above. Do not repeat migration or instruction
adoption just to add a package.

For cluster help after adding Yale Research, use its HPC skill.

## Add, update, or remove Core's instructions

Use this procedure to add Core's guidance when requested, update guidance already added, or remove
it when explicitly requested. For additions and updates, read `instructions/agent-instructions.md`
from the installed Research Core package. If it cannot be read, report the problem and leave the
user's file unchanged. Removal uses the existing marked section and does not need that source.

1. **Find the active user-level instruction file.** Use the file the current application actually
   reads, respecting any configured home directory, including `CODEX_HOME` for Codex. The default
   locations are `~/.claude/CLAUDE.md` for Claude Code and `~/.codex/AGENTS.md` for Codex. On native
   Windows, these are `$HOME\.claude\CLAUDE.md` and `$HOME\.codex\AGENTS.md`, respectively. Do not
   choose a project file based on the current working directory. If the user-level file is missing,
   preview creating it only for an addition or update.
2. **Compare the instructions and preserve personal changes.** Read the existing file, if present. Core's
   guidance belongs between `<!-- BEGIN RESEARCH-CORE -->` and `<!-- END RESEARCH-CORE -->`.
   For additions or updates, copy the full source text into that section, not just a link. Preserve
   every byte outside it. For additions or updates, compare the source with the existing Core
   section and surrounding instructions. Before replacing or removing a section, explain meaningful
   duplication, conflicts and personal changes; resolve conflicts and agree how to preserve
   customizations. Leave unresolved personal changes in place. Any edit outside the section needs
   its own reviewed diff and approval.
   If the requested result already holds, including removal when no file or Core section exists,
   report no change and stop without writing or making a backup.
3. **Preview and apply with the helper.** On macOS/Linux with compatible Python 3, read the installed
   `scripts/install_instructions.py`. For additions or updates, run it with absolute `--target`
   and `--source` paths. For removal, use `--target` and `--remove`, without `--source`.
   The default run previews the complete proposed diff and prints an approval token. Explain the
   changes and obtain approval, then apply that same preview with `--apply --approve TOKEN`, using
   the returned token. If source content or destination bytes change, preview again.
   The helper creates `TARGET.research-core.bak` on the first change to an existing file and
   preserves that first backup on later runs. Never restore the whole backup over the current
   file. It may lack later personal edits. Compare the marked section and preview any recovery
   separately. The helper does not resolve conflicting instructions.
4. **Use a manual edit when needed.** On native Windows, use the manual marked-block route unless
   helper compatibility has been verified there. Also use it when shell or Python execution is
   unavailable; do not install Python just for this step. Preview the complete diff: insert one
   marked section when absent, replace it for an update, or remove only that section for removal.
   Refuse duplicate, incomplete or nested markers. After approval of the unchanged diff, back up
   the existing file and make only the reviewed edit, preserving encoding, newline style and all
   surrounding instructions.
5. **Verify the result.** Check the requested addition, update or removal and confirm that
   surrounding instructions are unchanged. Report the result and whether a backup was created,
   retained or unnecessary, with its path when present. Report any failed or unavailable check as
   unfinished. Start a new chat if needed to load changed instructions.

## Update Research Plugins

An update covers all installed Research Plugins from this repository, including optional and
disabled packages. Preserve the user's package choices and personal instructions; do not install
unchosen packages or update unrelated plugins. Review overlapping copied skills even when package
versions are already current. Use the existing installation and instruction file for context,
without repeating initial migration or creating a separate record of the user's choices.

1. **Check what would change.** Read the current application's plugin list, marketplace source,
   installed versions, enabled or disabled settings, and user or project installation. Compare
   them with the published releases and any version the user has chosen to keep. Show the proposed
   package changes. Ask before changing an intentional version pin, source, installation location
   or automatic-update setting.
2. **Use the supported update route.** Check current client help and the actual installation before
   running commands. For the released Git-backed `musser-lab` marketplace:

   - Codex CLI: `codex plugin marketplace upgrade musser-lab`.
   - Claude Code CLI: `claude plugin marketplace update musser-lab`, then
     `claude plugin update PACKAGE@musser-lab --scope user` for each installed user-level package.

   For separate package updates, verify Core before updating Yale. Yale 0.1.4 requires Core
   0.2.5 or later. If Core is pinned below that minimum, fails to update or cannot be verified,
   leave Yale unchanged. After a combined update, stop setup if the versions are incompatible.

   Use the matching scope for project or local installations. A marketplace-wide command may affect
   other installed packages, including Lab Skills; identify those effects and stop if the route
   cannot preserve the agreed scope. A source switch or reinstall needs separate review and may
   re-enable disabled packages; record and restore their settings if that route is chosen.
   For a development catalog, follow the maintainer's reinstall instructions.
3. **Verify the package results.** Read back each targeted package's version, source, installation
   location and enabled setting. Report it as changed, unchanged or unknown. If an update or
   readback fails, preserve the current state and stop instruction-file changes until the installed
   state is resolved. Explain the remaining action; do not automatically repair or restore packages.
4. **Finish in a fresh chat after packages change.** Give the user a short prompt to resume
   at this step, then wait. Even if the earlier chat reported no changes to instructions,
   verify the active versions in the fresh chat and use the manager from the installed version
   of Core. If it is unavailable, stop and report what remains. Never assume the old path
   still applies. Continue without repeating the update. If no packages changed, stay in the
   current chat. In either case, follow the overlap review below, including copies left by
   earlier or automatic updates. Report unresolved overlaps separately from package results.
5. **Review previously adopted Core guidance.** If a `RESEARCH-CORE` section exists, compare it with
   the newly installed instruction source using the instruction-file procedure above. Show a
   separate preview and obtain approval before editing it. Leave an absent or previously declined
   section absent unless the user requests it. Package updates, including automatic ones, do not
   rewrite the user-level instruction file.
6. **Report the three outcomes.** Summarize package results, overlapping copies and instruction-file
   changes, including unchanged or declined changes and anything incomplete. Use a new chat if
   needed to load the changes.

For recovery, follow the [retained-release guidance](https://github.com/MusserLab/lab-claude-skills#return-to-a-retained-release)
using a supported retained catalog ref or a maintainer recovery release. After recovery, start a
fresh chat and verify the restored versions, enabled states and pins. Use that release's manager
(`research-core-setup` in 0.2.4) to check copies and review previously adopted guidance separately.
Preserve personal changes. Do not assume the client supports
a universal `plugin@version` selector.

## Review overlapping copied skills

Use this review during updates, package additions or an explicit overlap check, including when the
user already updated but kept separately installed skills. Limit it to the current application,
computer and relevant user or project installations.

1. **Find possible overlaps.** Compare plugin skill names and descriptions with the active catalog
   and relevant personal or project skill folders. Include differently named skills with the same
   purpose. Inspect the actual folders and whether the application loads them; names or namespaces
   alone do not establish equivalence. If the catalog or folders cannot be inspected, report the
   check as unverified.
2. **Compare the whole skill.** Read its instructions and bundled resources alongside the plugin
   version. Distinguish identical copies, older versions, customizations and different skills.
   Show meaningful differences and preserve unique instructions, templates, scripts and resources.
   A newer plugin version does not make the user's additions obsolete.
3. **Agree on a reversible change.** Show which copy would be disabled, where its backup would go
   and how customizations would remain available. Obtain approval of those changes. Do not
   overwrite a customized copy or silently merge it into an active replacement. If a customization
   or its replacement is unclear, keep the original active and report the unresolved overlap.
4. **Back up and disable the approved copy.** First verify the installed replacement and the agreed
   way to preserve customizations. Back up the complete old folder outside every location the
   application loads skills from, then disable only the approved copy through a supported,
   reversible method. Preserve its contents; never follow a shared symlink to alter its source.
5. **Check what the application loads.** After any required reload or new chat, confirm that the
   replacement is available and the old copy is inactive. Renaming a folder or using a
   plugin-qualified skill name does not establish this. Missing inspection, comparison, approval
   or a way to preserve the original means leaving it active. If verification is unavailable after
   an approved change, report the actual state, backup location and unfinished check.

## Optional review of other personal instructions

Review other personal instructions when asked, or offer a separate review when meaningful
duplication or conflict appears.
Explain suggested changes and their reasons; unfamiliar guidance is not necessarily outdated.
Preserve unrelated preferences and project-specific rules. Show a separate diff and obtain approval
before changing anything outside Core's section, including moving a personal preference out of it.
The user can keep compatible personal instructions as they are; this review is not required for setup.

## Remove packages or Core's instructions

Confirm which packages or instruction section the user wants removed, reusing any explicit choice.
Show the proposed changes before proceeding. Keep Core while an optional package still needs it,
and keep the marketplace while another installed package uses it.

If the user also wants Core's guidance removed, use the instruction-file procedure while Plugin
Management is still available. Then uninstall only the chosen packages through the application's
supported route. Uninstalling Core does not remove its instruction section; removing that section
does not uninstall Core. Preserve the rest of the instruction file, permissions and project files.

Verify what was removed and report anything still installed, active or unverified. A manual
instruction-file edit does not establish that a package was installed or removed.
