# Research Plugin Compatibility and Evidence

The [README](../README.md) explains installation, updates and recovery. See the
[release notes](../CHANGELOG.md) for the changes in each package.

## Combined release checks

On December 30, 2026, **Claude Code 2.1.358** and **Codex CLI 0.149.0** upgraded
all four packages in separate disposable homes on macOS 27.3. Each client matched all
105 files in the published 0.2.4 release before the update and all 164 files in the
[new inventory](../release/first-release.json) afterward, including licenses and citations.

| Package | Version | Minimum Core | Skills with help | Files per client |
|---|---|---|---:|---:|
| Research Core | 0.2.5 | Included | 25 | 78 |
| Genome Annotation | 0.1.3 | 0.1.0 | 5 | 36 |
| Single-cell Research | 0.1.2 | 0.1.0 | 2 | 14 |
| Yale Research | 0.1.4 | 0.2.5 | 3 | 36 |

Yale setup calls the renamed Plugin Management skill. Update Core with Yale. Both
marketplace catalogs and the frozen Lab Skills payload are unchanged. Claude's strict
marketplace and four plugin manifest checks passed. Its separate directory submission
checks warn about missing icons. The distribution uses the GitHub marketplace.

### Upgrade and recovery

The rehearsal used each client's native commands against a local Git marketplace.
Codex upgraded the marketplace. Claude Code refreshed its catalog, then updated
the packages individually. We checked Core 0.2.5 before updating Yale. The minimum
version is a procedural check. The manifests do not enforce it automatically.

Both upgrades kept Single-cell Research disabled and left the complete test settings
and user instruction files unchanged. Fresh CLI checks listed all 25 Core skills,
including `research-plugin-management` in place of `research-core-setup`. Claude Code
requested a restart. The installed helpers previewed changes to the adopted section.
Applying those edits to separate synthetic copies preserved surrounding text, including
later edits, and kept the first backup.

**Earlier preview with the same version.** In a separate trial both profiles had already
installed an earlier Core 0.2.5 preview and returned to 0.2.4. Both fetched the new
marketplace. Codex matched the new files. Claude Code reported the new revision but
kept three earlier files in its installed copy, including the optional instructions.
Removing and reinstalling Core through Claude Code restored all 78 matching files.
A version number alone cannot distinguish two builds of the same preview.

We switched both test installations back to the retained 0.2.4 tag. **Reinstalling
re-enabled Single-cell Research in both clients.** We restored its disabled state
and ran the update commands again. Both clients stayed on the tag and matched all
105 original files. The old manager was visible again. Only the selected Git ref
changed in the test settings after restoration. User instructions stayed intact.
See [recovery](../README.md#return-to-a-retained-release).

These are CLI results for a local Git source. They do not establish a GitHub network
update, Desktop behavior, or how a model in an existing chat handles a rename.

### Other checks

All 76 focused checks passed. These covered package selection, setup, instruction
edits and recovery, working folder choices, settings filtering, source credit and Yale
examples. The public Pipeline Diagram example produced overview and detail views in PNG, PDF and SVG.
Repeating the documented steps preserved the existing specification and six figures.
A missing renderer stopped setup. The renderer itself can overwrite a reused prefix.

All 35 skills include help. Installation checks do not establish which skill a model
will choose, whether an editor has loaded it or how it will respond. A prior model
trial could not run with the selected account. No student installation was required.

### What the security checks establish

[Security Setup](../plugins/research-core/skills/security-setup/SKILL.md) distinguishes
saved settings, access reported in the current chat and a test of a specific operation.
Installing Core does not configure a sandbox or install hooks. The read-only settings
helper was tested on synthetic files, including invalid input and sensitive values.

In earlier Mac trials with disposable files, Claude Code's file tools and sandboxed
shell and Codex's native sandbox kept a protected folder closed while another folder
changed from writable to read-only and back. The initial Claude trial checked settings
before asking. The revised opening waited for permission on the repeat. The Codex
sandbox trial used a controller without a model. A separate Mac test with a selected
permission profile produced all nine expected outcomes on dummy files.

In a later Codex Desktop check on Mac (build 49173), both chats opened manually with
New Chat reported project editing, the expected outside-folder blocks and Auto.
All three chats created through the Desktop tool reported read-only access, no visible
outside-folder blocks and Auto. Missing blocks were unconfirmed. Check editing,
the specific blocks and Auto independently in the chat doing the work.

These trials did not test real private folders. They establish no general guarantee
for other tools, terminals, connected services, remote hosts, Windows or WSL.
Windows and WSL have guidance and an optional local test. A declined prompt,
an unattempted action or a model refusal cannot establish enforcement.

### Yale connections and transfers

The local batch example worked without Git and failed when the analysis script was
missing. Both the source and packaged array examples rejected blank and missing
samples. Earlier Mac SSH configuration checks showed forwarding off. Helper-copy
tests preserved existing targets. Local helper tests used simulated scheduler and
connection responses. Earlier Bouchet trials observed cross-login reattachment and
the holding shell closing after cancellation and expiry. Simultaneous first starts
can still race. Review any copied helpers and aliases separately.

The disposable coding exercise first failed two intended tests, then passed all
three with the fix and returned `rows=3 doubled_total=24`. See the
[interface trials](../plugins/yale-research/skills/hpc/references/setup-validation.md#what-was-tested)
for results and limits. A VS Code Claude extension trial recovered an earlier chat on
a different compute node. Neither Desktop app was verified across a node change.
Browser Remote Desktop worked from a Mac. Windows passed the local exercise.
Native Windows remote login, editing and job submission remain unverified.

The combined checks did not submit jobs or make new cluster connections. Globus
checks covered instructions and command options. No live sign-in or transfer ran.

## Core 0.2.4 deliverable guidance

Against `research-plugins-0.2.3`, Research Core **0.2.4** changes
only the two researcher-facing guidance sections in `script-organization` and `data-handling`,
the two Core version manifests and generated inventory. Every other
package file, both catalogs, the collaboration instructions and frozen legacy payload remain
byte-identical. Optional versions and their minimum Core **0.1.0** remain unchanged.

The four-package exporter and its exact-current comparison pass. Five focused source-selection
checks and four existing release-scope checks pass, including refusal of an unselected package
change before writing. The two added sections survive rendering unchanged and their cross-skill
links resolve. The complete generated inventory matches the package files. Public-patch screening
found only generic research guidance and release documentation; no private source records or
project data are included.

These are source, content and packaging checks on macOS. No new installed-client behavior,
student session, Windows/Desktop lifecycle, cluster rollout or scientific run was tested.
Unchanged update/recovery routing reuses the dated evidence below. Publication, personal
installation and student instruction adoption remain separate actions.

## October 24 comprehensive candidate

**Prepared, not released.** The candidate reviews all four maintained packages against the
October 12 release. Proposed versions are Core **0.2.3**, Single-cell **0.1.1**, Genome **0.1.2**
and Yale **0.1.3**. Single-cell and Genome payloads are unchanged; Core and Yale gain the changes
described in the [unreleased changelog](../CHANGELOG.md). Both clients receive the same procedures.
Minimum Core dependencies remain 0.1.0. Catalogs, release routing and Legacy Lab Skills 1.12.1 stay
unchanged. Existing release statements below describe the published baseline, not this candidate.

The source/export comparison matches all 108 selected release files and 105 package-file hashes.
The 91 focused source, adaptation, resource/link, setup, instruction-preservation, release-scope,
report, genome and Yale checks pass. Checks cover stale-adaptation refusal, preserving unrelated instruction
bytes and customizations, missing or occupied inputs/outputs, and distinguishing an unsuccessful
queue query from a successful empty result. Unchanged native update/recovery evidence is reused.

On macOS arm64, disposable Codex CLI 0.149.0 and Claude Code 2.1.309 profiles installed all four
packages from the local candidate; each client's 105 package-file hashes matched. Claude's local
source points to the candidate folder as well as keeping a cache; both were checked. These isolated
profiles did not change personal or student installations. Claude strict manifest validation passed
for both the marketplace and all four packages. Its optional directory-submission checks reported
missing license/icon metadata; this candidate retains the existing Git marketplace route and makes
no directory-submission or new licensing claim. Bundled third-party notices are preserved.

After final Yale preparation edits, its disposable-profile installation was repeated and all 105
files per client were read back again. Codex's Git upgrade command refused the local-folder test
source; Claude's update saw the same candidate version as current. Native remove/install refreshed
that test package. This is a local-source installation check, not new Git-update evidence.

A fresh native Codex worker using GPT-6.1 Sol at extra-high effort read the exact candidate
collaboration block, dashboard skill and bundled page/template guidance. From a small synthetic
summary it produced a standalone HTML explanation with the question, combined-cell rationale,
detection definition, group denominators, main comparison, stage-mixture confounding and uncertain
cell identities visible without opening a glossary. It labelled an unavailable older figure rather
than inventing one. The lead inspected the complete HTML and supplied numbers. This establishes a
source-loaded example, not installed-plugin discovery, browser rendering or scientific validation.

The separate CLI model trial could not run: Codex CLI 0.149.0 reported that the requested
`gpt-6.1-sol` model was unsupported for its ChatGPT-account route. No substitute model was used.
Claude's subscription route was not authenticated, so no new Claude model-behavior claim is made.
There was no new student session, Windows/Desktop lifecycle, live scheduler submission, transfer,
cluster rollout or scientific run. Previous dated evidence retains its original limits.

## Release versions

**Dashboard patch (October 12):** Core 0.2.2 makes a portable ZIP part of normal remote
review handoffs. A descriptively named overview HTML file is the only file at the extracted top
level; one folder contains supporting pages/assets/source copies. Guidance requires extraction
and link checks, clear coverage of files left on the host, and honest authenticated-download
instructions. Three dashboard documents and Core's version manifests change; optional packages,
collaboration instructions, setup/update mechanics, dependencies, catalogs and legacy stay fixed.

**Core patch (October 12):** Core 0.2.1 adds a focused copied-skill overlap review to guided
updates, later package additions and explicit overlap checks. It compares instructions/resources,
preserves customizations, requires preview and approval before reversible deactivation, and
reports unavailable checks or unresolved differences. It covers students who already updated to
0.2.0; package-manager commands alone do not run the review. Other packages, collaboration
instructions, dependencies, catalogs and legacy payload remain unchanged.

**Combined release (October 12):** Core 0.2.0 adds analysis distillation and review dashboards
(25 skills), plus readable-analysis/focused-testing guidance in three existing skills. Genome
Annotation 0.1.2 corrects HMMER GA advice; Yale Research 0.1.2 adds guided remote account login.
Single-cell Research remains 0.1.1. The 12 new resource/skill files retain the Dunn Lab license and
exclude private project history. Existing method/output safeguards, minimum Core dependencies,
setup/migration mechanics, catalogs and legacy payload remain unchanged. The optional collaboration
instructions gain the same readability/testing guidance; setup help names the new skills. Instruction
adoption remains a separately previewed operation.

Focused source/resource/link/privacy and refusal-path tests pass. The HMMER correction reuses four
passing HMMER 3.4 runtime cases: both search directions fail with missing required GA and succeed
with deliberately supplied fixture thresholds. These checks do not establish biological cutoffs.
A disposable macOS Codex CLI 0.149.0 profile installed Core/Genome/Yale: all 95 package-file hashes
matched, and the 33 expected namespaced skills appeared. Personal skills were also visible; this
checks package discovery, not isolated model behavior. Claude Code 2.1.290 strictly validated the
three plugin manifests (not all skill contents). The actual updated collaboration block passed
preview/apply, outside-byte/backup preservation, no-op and stale-target refusal checks in a fixture.
No model call or real-profile mutation ran for these release checks.

Earlier dated evidence remains applicable to unchanged behavior. New-skill model execution and
real student/cluster use were not exercised by the 0.2.0 build checks; the later bounded dashboard
pilot below adds evidence only for its stated path.

| Package | Version | Scope |
|---|---|---|
| Research Core | 0.2.2, 25 skills | Portable dashboard handoffs; prior guided overlap review retained |
| Single-cell Research | 0.1.1, 2 skills | Unchanged; **In development**, marker prompts and report processing only |
| Genome Annotation | 0.1.2, 5 skills | Corrected HMMER GA guidance |
| Yale Research | 0.1.2, 3 skills | Guided remote account login |

The reviewed release is on `main` and both existing moving research channels:
`codex/research-plugins-release` and `codex/research-plugins-codex-release`.
Its fixed release tag is `research-plugins-0.2.2`; earlier fixed releases retain their history.
Lab Skills 1.12.1 is permanently frozen and remains available for existing users with unchanged
runtime payload and retained releases. Publication does not migrate an installation. See the
[setup note for existing users](../README.md#moving-from-lab-skills).

## Core 0.2.2 checks - October 12, 2026

Six existing dashboard resource/adaptation tests and four release-scope checks pass. The scoped
source/export check matches all 108 selected release files, including all 105 package hashes.
Unchanged native update/recovery evidence is reused.

A fresh authenticated Codex CLI 0.162.1 session on Bouchet loaded the exact staged project skill
and bundled references. A normal dashboard handoff prompt produced a fresh ZIP without a separate
packaging request. It completed successfully in a bounded one-CPU allocation. The command requested
GPT-6.1 Sol at extra-high effort; the returned JSON did not independently expose model/effort metadata.
This is a staged-skill invocation, not a new installed-plugin lifecycle or Claude behavior test.

Archive integrity, fresh extraction, relative links/assets and exact source-copy identity passed.
A missing-CSS check detected the absent asset and passed after restoration. The participant reports
that authenticated portal download, extraction, task/script navigation, a figure and Copy full path
worked in Chrome. The subsequent simpler two-item layout passes ZIP/extraction checks and all
13,993 relative references across 32 HTML files, with all 56 selected source copies unchanged.
Browser evidence is reused for unchanged controls/assets; the rearranged layout was not separately
opened by the agent. No new scientific run, interpretation, Windows check or scientific acceptance
is implied. Private scientific contents and host paths are excluded from this public record.

The published [0.2.2 inventory](https://github.com/MusserLab/lab-claude-skills/blob/research-plugins-0.2.2/release/first-release.json) SHA-256 is
`fb8a66cf0765c91df26400b0880a736dcae65dce230c74dc0ba9ffaf3b592a0a`.

## Core 0.2.1 checks - October 12, 2026

Seventeen focused setup/build/release-scope checks passed. The source/export check matched all
108 selected release files, including all 105 package hashes; only Core's setup/help and two
version manifests change within the packages. Unchanged native update/recovery evidence is reused.

A read-only macOS Claude Code 2.1.290 rehearsal used Opus 5.5 with the exact candidate loaded through
supported `--plugin-dir`. Native skill invocation loaded setup and bundled help. The agent compared
an identical copied distillation skill, a dashboard copy with an extra accessibility stylesheet and
instruction, and a similarly named but distinct budget skill. It proposed reviewed deactivation of
the identical copy, left the customization unresolved and intact, left the unrelated skill alone,
and reported an unavailable project directory as unverified. All fixture input hashes were unchanged;
no permission denials occurred. This is a directed synthetic read-only rehearsal, not actual student
migration, deactivation, fresh-chat verification after cleanup, or a new Codex/Windows behavior run.

The [0.2.1 inventory](https://github.com/MusserLab/lab-claude-skills/blob/research-plugins-0.2.1/release/first-release.json) SHA-256 is
`8dfed99ed5283bf5757ba71a6086a0577c80e60b933fa02543937a7ecdcc7f0f`.

## Combined 0.2.0 release build - October 12, 2026

The source/export check matched all 108 selected release files, including all 105 package-file
hashes and both clients' wrappers. The reviewed Git index matched the same package hashes.
Single-cell Research, both catalogs, minimum Core dependencies (0.1.0) and legacy payload remain
unchanged. The 27 focused build/resource/source/scope/setup checks passed; unchanged behavior and
native update/recovery evidence were reused.

The [0.2.0 inventory](https://github.com/MusserLab/lab-claude-skills/blob/research-plugins-0.2.0/release/first-release.json) SHA-256 is
`4780052ff7cf9a355f4005eedf49320a071d61ea54040aa176a9d17e60b26d4d`.

## Release build - October 10, 2026

The source/export check passed for four packages and 96 selected release files, including all
93 package-file hashes and both clients' wrappers. Relative to the previous research release,
optional-package records, legacy runtime payload and root catalogs were unchanged.
Main gains the previously released research-package catalog entries. Minimum Core dependencies
remain 0.1.0. Legacy documentation is labelled or redirected; its hooks and settings are unchanged.

The October 10 [inventory](https://github.com/MusserLab/lab-claude-skills/blob/research-plugins-0.1.2/release/first-release.json) SHA-256 is
`94eb4dccd5010b3385b5d31683876d172f6d6f147b0437621017201ac770da0d`.
This is build/content evidence, not a native 0.1.2 installation, setup, update, or discovery trial.

## Client routes and evidence

| Date and route | Demonstrated | Limits |
|---|---|---|
| October 1, 2026; macOS Codex CLI 0.149.0 and Claude Code 2.1.287 | Accepted 0.1.0 candidate: four-package install/update/recovery and instruction-preservation checks. | Disposable lifecycle checks, not ordinary research use or every platform. |
| October 5, 2026; macOS Codex CLI 0.149.0 | Source switching, changed upgrades, and retained 0.1.0 recovery; seven complete 93-file readbacks. Instructions and unrelated preferences preserved. | Routing fixtures, not a final native 0.1.1 installation. Reinstallation re-enabled a disabled package; explicit state restoration was needed. |
| October 5, 2026; macOS 14.4.1 arm64, Claude Code 2.1.289 | Exact public Core bytes updated 0.1.0 to 0.1.1; 38 files/23 skills matched. Retained/pinned recovery stayed 0.1.0; preferences and adopted instructions preserved. All four Claude manifests passed strict validation. | Other three 0.1.1 packages were not native-installed in that check. |
| October 8, 2026; participant-reported native Windows, bundled Codex CLI 0.160.0 | Approved marketplace upgrade succeeded in the verified existing Desktop home. Manifests and native plugin listing showed Core 0.1.1; retained legacy content, disabled choices, instructions, and configuration unchanged. | Participant-reported CLI update, not independent host inspection, Desktop UI operations, fresh-chat discovery, instruction adoption/update, helper execution, or recovery. |
| October 11, 2026; macOS arm64, Codex CLI 0.149.0 and Claude Code 2.1.290 | Exact published Core 0.1.1 → 0.1.2 update from a local Git fixture. All 48 selected Core/Single-cell files matched before/after; disabled choice and complete configuration/instruction bytes preserved. Later all-four install readbacks matched all 93 files per client. Installed helper preview/apply, stale-token refusal and no-op checks passed. | Disposable profiles, no real-account/remote-source installation or student migration. Claude optional installs warned of failed implicit refresh and used an already-current cache; the exact installed bytes were verified. Earlier unchanged immutable-ref recovery evidence was reused. |
| October 11, 2026; Codex CLI 0.149.0, fresh prompt rendering | Native catalog exposes 23 Core, 2 Single-cell, 5 Genome and 3 Yale skills, each matching the released skill hash. Personal skill registrations were excluded for this check. | No isolated model invocation: the disposable profile was not logged in. Catalog visibility alone does not prove instruction following or resource use. |
| October 11, 2026; Claude Code 2.1.290, Opus 5.5, installed-cache session loading | Natural-language Core help/code walkthrough selected the intended skills and read bundled help. Explicit Single-cell invocation refused unsupported `family_report2` before writes. Genome label inspection retained all three synthetic IDs, including an unmatched tip; Yale guidance kept unconfigured host/access facts unverified. | Read-only synthetic tasks through supported `--plugin-dir`; no package management by the model, tree rendering, remote service, scientific inference or student-use claim. A first restricted fixture omitted bundled-resource read access; the corrected Core check passed without denials. |
| October 11, 2026; synthetic supported Single-cell report | Claude selected the installed report skill, read bundled cleaning/CSS resources and wrote a processor. Lead execution produced raw/clean/HTML/TSV; independent readback preserved the original/header bytes, leading-zero ID, both distinct marker IDs with duplicate names, extra metadata, generation date and caveats. | Native Claude shell execution was denied by the restricted fixture; this is lead-executed processing, not autonomous model execution. A fixture assertion falsely failed on HTML line wrapping; parsed visible text confirmed all caveats without changing the outputs. No real biological interpretation was evaluated. |
| October 11, 2026; Claude Code 2.1.290, Opus 5.5 and Codex 0.162.0-alpha.17.2, GPT-6.1 Sol | Seven additional paired synthetic scenarios exercised audits, markers, rendering, project lifecycle, offline genome guidance, service boundaries and maintenance. All 93 installed files remained unchanged. Including earlier cases, 32 of 33 released skills have some paired targeted procedure evidence; the `new-plan` alias remains source-only. | Directed finite examples, not whole-skill certification. Figure rendering needed a different temporary R dependency set. Claude repeated the released HMMER factual error and overstated untested security coverage; those failures remain recorded. |
| October 11, 2026; native HMMER 3.4 in an existing macOS Conda environment | Four GA checks cover `hmmsearch` and `hmmscan`, each with absent and supplied thresholds. Missing required GA produced nonzero exit/diagnostics; supplied fixture GA succeeded with the expected hit. | Synthetic 120-aa fixture, one CPU; no scientific cutoff choice, real search, cluster run or post-correction model behavior test. |
| Desktop and editor interfaces | Use each client's supported repository marketplace route. | UI installation/update/recovery and editor discovery/reload not established by CLI trials. |
| Linux, WSL2, cluster, browser/cloud, or Claude Desktop Chat/Cowork | These need their own supported route and execution-host setup. | No complete Research Plugins lifecycle recorded here for these combinations. |

The October 11 checks establish the stated macOS CLI lifecycle and bounded paired behaviors.
They do not establish general Claude/Codex equivalence, real marker-report production, phylogeny,
BUSCO execution, real HMMER searches, external-service operations or scientific validity.
Rendering evidence applies to the successful temporary runtime, not the original failing setup.

<a id="participant-reported-windows-update---october-8-2026"></a>

## Native Windows instruction adoption

Native Windows and WSL2 are separate environments. Native instruction-helper compatibility
remains unverified; use the [reviewed manual instruction edit](../README.md#on-windows),
preserving encoding, surrounding text, and a backup with readback. Python installation is not
required for that route. Unavailable editing or preservation checks leave adoption unfinished.

<a id="retained-010-release-evidence"></a>
<a id="codex-routing-fixture---october-5-2026"></a>
<a id="claude-011-same-channel-update---october-5-2026"></a>
<a id="claim-boundaries"></a>

## Retained evidence

[CHANGELOG](../CHANGELOG.md) and the [release-history pointer](research-plugins-codex-candidate.md)
provide release context. Detailed earlier public checks remain at the retained 0.1.1
[compatibility record](https://github.com/MusserLab/lab-claude-skills/blob/research-plugins-0.1.1/docs/research-plugin-compatibility.md).
