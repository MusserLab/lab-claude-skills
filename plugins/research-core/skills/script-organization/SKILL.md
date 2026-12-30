---
name: script-organization
description: >
  Script organization for data science analysis projects: numbered scripts, data/ vs outs/,
  section layout, dependencies, and producing-state records. Use when creating a new analysis
  script, deciding where a script or its outputs belong, numbering or splitting scripts, or
  deciding how a retained run will identify its source and inputs. Do NOT load for documentation projects
  (Quarto books), infrastructure repos, or projects without a data/outs/ structure.
---

# Script Organization and Reproducibility

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. For a request to perform the task, follow the procedure below.

Conventions for script numbering, input/output tracking, directory structure, and build
provenance. Data flow between scripts should be clear from directory structure and path references;
no additional manifest or pipeline tool is required merely to describe it.

---

## Script language and format

Let the researcher choose R or Python and `.qmd`, `.py` or `.R` according to purpose.
Follow the project's agreed formats and existing pipelines. Quarto supports narrative,
figures and interpretation alongside code; plain scripts suit direct command-line execution.
The host determines available runtimes and resources, not the format. Check the chosen
environment before execution; use `quarto-docs` for Quarto analysis documents.

These numbered-script conventions apply to analysis projects that use this layout.
Keep project-specific curation layouts and ordinary document-editing workflows intact.

---

## Readable analysis and focused tests

Apply the same reader standard to exploratory scripts and planned analysis. Begin with purpose,
necessary scientific background, inputs and their meaning, outputs and downstream use. Use
section headers in data-flow order and names that explain the objects and operations. Before a
substantive function, explain its purpose, important input shape/IDs/units, returned or written
result, and non-obvious scientific assumptions. Comment consequential choices where they occur;
do not narrate syntax or trivial helpers.

For fixed inputs, prefer explicit steps and a few meaningful helpers. Remove unused branches,
repeated routing and generic defensive checks that address no plausible failure of this analysis.
Keep a helper when it reduces the reader's work; do not split a clear calculation merely to make
every line individually testable. Preserve the diagnostics, input/output protections and
provenance that the actual workflow needs.

Choose checks by what could go scientifically wrong:

| Plausible failure | Useful check |
|---|---|
| Gene aliases collide, a join mislabels cells, or a denominator is wrong | A unit test with a tiny known-answer example and a relevant failure case |
| Selection, annotation and object construction disagree, or a file loses IDs/types on loading | A small integration fixture connecting the affected operations or files |
| The command cannot start, load dependencies or create its expected outputs | A smoke run in a fresh test destination; a covered full run can supply this evidence |
| Simplifying code changes a retained scientific result | Compare relevant identities, values, classifications and outputs against a suitable baseline |

These are choices, not four required suites. Keep tests in the project's existing test location
or one adjacent `test_<analysis>.R`/`test_<analysis>.py` file. Call the actual analysis functions
without launching the full analysis on import/source; do not copy their implementation into the
test. For a coherent top-level script or notebook, a small fixture run can be simpler than
extracting functions solely for tests. Use independently known expectations. Follow an existing
testing framework; plain R
assertions or standard Python testing tools are sufficient for a small standalone workflow.
Give the test command in its header or existing README. Test files do not run automatically merely
because the analysis runs; use the project's existing runner when one is configured.

Keep concise checks of current data assumptions beside the relevant operation in the analysis.
At a substantive exploratory or phase review, simplify the retained path, run the affected checks
and report what scientific failure they address. Reuse valid evidence for unchanged work.
Do not wait until final publication to make the code readable or freeze exploratory methods early.

---

## Directory Structure

```
project/
  R/                          # Shared R helpers (project-level)
  python/                     # Shared Python helpers (project-level)
  scripts/
    phosphoproteomics/        # One section per coherent pipeline
      01_analysis.qmd
      02_volcano_plots.qmd
    transcriptomics/
      01_heatmaps.qmd
    exploratory/              # One-off analyses, no numbering
  data/                       # External/immutable inputs only
    gene_naming/              # Shared external data
    phosphoproteomics/        # Section-specific external data
  outs/
    phosphoproteomics/
      01_analysis/            # Outputs from that script only
        mdata.rds
        01_analysis.html
        run-info.txt              # optional when this producer needs its own run record
    transcriptomics/
      01_heatmaps/
    exploratory/
  .claude/                # or the project's established record directory
    PHOSPHOPROTEOMICS_PLAN.md
    TRANSCRIPTOMICS_PLAN.md
```

Small single-topic projects with fewer than ~10 scripts drop the section level and put numbered
scripts straight in `scripts/`, with `outs/01_analysis/` to match. Each section has its own
numbering starting at `01_`, and may have one or more planning documents in the project's declared record directory.

### Cluster Projects

Projects that submit SLURM jobs add `batch/` (SLURM `.sh` scripts) and `logs/` (`slurm-*.out`).
Batch scripts are recoverable code and normally tracked. Preserve job logs and their matching
source records with the project evidence; follow the project's deliberate Git/ignore choice rather
than forcing every scheduler log into Git. See the `hpc` skill for batch templates and resource tables.

**Analysis and scheduler setup.** Keep scientific logic in the chosen analysis file and
site-specific job setup in a thin `batch/` wrapper. Use configurable or project-relative paths;
Git-based root discovery is one option, not a launch requirement. The wrapper requests resources,
activates the environment and invokes the analysis. `batch/` is flat and shared across sections,
so it has its own numbering — make the link
obvious in the name (`batch/11a_trinity_genome_mapping.sh` calls
`scripts/annotation/05a_trinity_genome_mapping.py`).

**Preserve the committed producing state.** Before a retained run, name the producer, batch wrapper,
project-local helpers and small configuration it will use. Ensure those files are in a focused commit
and match that commit at execution and completion; unrelated dirty work does not block the run. A
new commit is needed only when a relevant file changed. Do not commit large inputs merely to satisfy
provenance: identify them through their path plus the project's checksum, manifest, upstream
BUILD_INFO or other adequate source record.

### Choosing a Subdirectory

1. Check the project's native instructions or registered active-file record for a **Script Subdirectories** table listing each section's scope
2. If the task clearly fits one, use it
3. If genuinely ambiguous, say which one you're using and why rather than guessing silently
4. If none fit, propose a new section

### A Section Is One Coherent Pipeline

A section is a single coherent analysis pipeline. Its numbering should read as *steps of that
pipeline*. **Keep a sub-project together no matter how many scripts it takes** — a 15-script
sub-project is fine. There is no count threshold that forces a split.

**A genuinely distinct analysis thread gets a NEW section** (`scripts/<section>/` +
`outs/<section>/`, numbered from `01_`) rather than being appended to an existing one. Appending
unrelated threads is what makes numbers run ahead — a deep-research pipeline landing as
`atlas/08–11,19` when it belongs in `deep_research/01–05` — and the number stops meaning "step N of
this pipeline."

**Only when a section has clearly diverged** into unrelated areas should you suggest regrouping —
and **propose it; never split or renumber automatically.** Coherence, not size, decides.

---

## `data/` vs `outs/`

| Folder | Contains | Written by |
|--------|----------|------------|
| `data/` | External/immutable inputs: raw data, collaborator files, annotations, database exports | Nothing in this project — files arrive from outside |
| `outs/<script_name>/` | Everything a script produces: data files, plots, rendered HTML, and any producer-specific run record | That script only |

**Rule:** if your code produced it, it goes in `outs/`. If it came from anywhere else, it goes in
`data/`. Scripts never write to `data/` — including decompressing an archive; decompress to
`outs/<script>/` and record the original compressed source in the inputs section.

---

## Packages a researcher will open

Before writing export code, identify the recipient, what they need to do, and the primary
deliverables. Reuse an agreed audience and purpose; ask only when a consequential choice remains.
Native run storage and a researcher-facing folder or ZIP serve different purposes. Keep the
run's established paths and evidence; prepare a separate handoff when copying the whole run would
bury the useful results.

Put the files the recipient should open first directly at the delivered folder's top level,
alongside a short README that names the starting file and explains the contents. For tables,
follow [data-handling's column guide](../data-handling/SKILL.md#explain-tables-for-the-recipient).
Group supporting material into a few directories named for its actual purpose, such as mappings,
figures or provenance. Those are examples, not a required tree; omit groups that are not needed.

Include each file for an identifiable recipient, downstream-use or traceability need. Consolidate
compatible small outputs when useful; include multiple formats or duplicate views only when they
serve such a need. Required figure exports may stay in the retained run even when the recipient
needs only one format. Avoid generating unused exports, but do not delete retained run material
to make a smaller package. There is no file-count cap or new manifest requirement.

Preserve necessary provenance in the handoff or through a clearly identified retained record the
recipient can access. A smaller package does not waive source, input, uncertainty or retention
requirements. Do not move live inputs, upstream outputs or active consumer paths merely to improve
the delivered layout; use copies or a separately owned export destination within the agreed scope.

Before handback, inspect the actual folder and, if supplied, the ZIP's extracted contents. Can the
recipient find the main result immediately, understand a row and its columns, and locate optional
detail without the chat? Check that README paths and needed support files survive extraction.
If presentation changes the table, compare identities, row counts, values and uncertainty flags
against the intended source; investigate unexpected loss, duplication or changed meaning before
delivery. A packaging check does not replace scientific review.

---

## Script Numbering

Scripts are numbered per-section so `ls` shows them in a sensible order. **Numbers are labels, not
dependency order** — dependencies are encoded entirely by the input paths inside each script.

- Assign the next available number *within the script's own section*
- Never renumber existing scripts when one is archived or deleted
- Numbering restarts at `01_` in each section

### Letter Suffixes

Use letters when a **single topic** needs several scripts: user review is needed between steps,
output types differ (analysis `.qmd` plus a plotting `.R`), or R and Python steps can't share one
file.

1. **Same topic, same number.** A new topic gets a new number, not a new letter.
2. **Shared topic root, separate stage directories.** Keep the set together under
   `outs/XX_topic_name/`; each producer writes only to its own child directory. Later stages read
   upstream files from the appropriate sibling directory. Record execution at the narrowest level
   needed to distinguish real runs; a project-level run record can cover several small stages.
3. **The `a` script runs first.** Letters imply execution order within the set.
4. **Name the set consistently:** `15a_wgcna_threshold.qmd`, `15b_wgcna_modules.qmd`,
   `15c_wgcna_plots.R`, with outputs grouped as:

   ```text
   outs/15_wgcna_platynereis/
     15a_threshold/       # threshold results
     15b_modules/         # module results
     15c_plots/           # figures
   ```

This is the default for new lettered workflows. Do not move existing project files or rewrite
registered paths merely to adopt it. A separately scoped adoption must preserve results and update
affected producers, consumers and records together. Until then, a legacy flat shared directory
needs its existing explicit per-stage file ownership and distinct completion evidence; do not
apply the generic whole-directory guard or cleanup to that shared root.

---

## Active and superseded scripts

Do not require a lifecycle field in every script. Use the project's registered active-file or
scientific/data authority to distinguish current producers from superseded ones. When retaining an
old script, put it under the project's established `old/` location or add a clear replacement note
where a future reader will encounter it. Harmless historical `status` fields may remain; they are
not execution or acceptance gates.

---

## Exploratory Directory

`scripts/exploratory/` (or `scripts/<section>/exploratory/`) is for one-off analyses, quick tests,
and feasibility checks. No number prefixes or BUILD_INFO.txt are required merely because a file is
exploratory. The directory name does not make its contents disposable and does not prohibit a real
dependency. Before cleanup, inspect actual consumers. If retained work depends on an exploratory
producer or output, preserve and register that dependency or promote the producer into the
numbered workflow when doing so improves discovery.

---

## Input/Output Tracking

Group all input reads at the top of each script (or in the setup chunk), commented to distinguish
external data from other scripts' outputs:

```python
# --- Inputs (from other scripts) ---
modules = pd.read_csv(PROJECT_ROOT / "outs/phosphoproteomics/02_module_lists/modules.tsv", sep="\t")

# --- Inputs (external data) ---
# Source/version/citation and selection rationale: registered data record, entry for this file.
gene_names = pd.read_csv(PROJECT_ROOT / "data/gene_naming/organism_gene_names.tsv", sep="\t")
```

R is the same shape, using `here()`. Reading the top of any script then shows exactly what it
depends on and which upstream script produced each file. No separate document is required to describe these dependencies.

---

## Provenance

### Source origins and credit

A producing commit identifies local code; it does not supply its upstream authorship or an input's
citation. When introducing external data or copying/adapting external code, including a snippet,
use [Source records](references/source-records.md) to retain origin, author, version, terms and
required credit in the appropriate existing project record. Add a short pointer beside the input
or borrowed function and preserve it through renaming, helper extraction and reuse. Track small
records and applicable notices with the associated change. Source entries identify the borrowed
material; they do not require a current inventory of every consumer.

### Retained producing state

Before a retained scientific run, ensure one focused commit contains the producer, wrapper, local
helpers, small non-secret configuration and environment lock used by the run. The lead or assigned
worker handles that checkpoint outside the analysis script. Make a new commit only when relevant
files changed; unrelated dirty work does not block a scoped producing state.

Verify that those relevant files match the recorded commit at execution and completion. A current
HEAD hash alone does not bind a run to its source. For a small linear run, the workflow owner can
check the complete file set at workflow start and completion; separately launched or queued stages
need their own execution-time check.

Record the actual command, producing revision, required input identities, resolved parameters,
seed, environment, completion checks and outputs in the project's established execution record.
For a small linear workflow, one contemporaneous run note can cover several scripts. An engine log,
scheduler log or existing run manifest may already provide most of the evidence; add only what is
missing. A per-producer `BUILD_INFO.txt` remains useful for independent, expensive or distributed
stages, but it is not the universal default.

Do not make ordinary scientific scripts interrogate Git, hash their own source, verify font files,
or duplicate the input registry merely to satisfy provenance. The workflow owner or execution layer
can bind the retained run to its source. The analysis script must never add, commit or push files.
Do not commit large inputs merely to satisfy provenance: identify them through the project's
checksum, immutable release, upstream record or other adequate source identity.

Dirty or untracked code may produce only an explicitly provisional, isolated debugging or
equivalence check. Save its actual source state with that temporary check, keep its output separate,
and do not write a completion record, use it in ordinary downstream production, interpret it as a
scientific result, or share it as one. Commit and rerun before any such reliance.

Before ordinary downstream production uses an upstream output, verify that the producing script
completed on the intended inputs, created the expected outputs and completion evidence, passed
basic sanity checks, and has no unresolved anomaly that could affect the dependent step. Use the
producer's established completion evidence rather than requiring one universal marker. This is an
execution gate between dependent steps, not a user-review stop after every numbered script.

### Preserve outputs that still matter

Before rerunning a script, determine whether its existing outputs are still being interpreted,
used downstream, or shared. If so, move that producer's output directory aside under a clear date
and source/run label before recreating its output path. For lettered stages, this is the stage's
child directory, never the topic root or an upstream/sibling directory. Explicitly disposable producer-owned
destinations may be regenerated across sessions after confirming their current use. Being generated
or Git-ignored does not make an output disposable. Do not infer preservation from the commit: the same
code can produce different outputs when its inputs change.

Choose and document the rerun behavior. A public reproduction may replace explicitly disposable
derived outputs. A retained interpretation run should use a fresh destination or preserve the
current producer-owned directory first. For a lettered workflow, apply that decision to the stage's
child directory rather than its siblings. Git status does not determine whether outputs still matter.

The templates below refuse a nonempty producer directory by default. For an explicitly disposable
reproduction destination, adapt that guard to the agreed replacement behavior after confirming
ownership and current use; do not remove it merely to make a failed rerun succeed.

### Rendered HTML

Rendered `.html` goes into `outs/<script_name>/` alongside data outputs, keeping `scripts/` clean.
See the `quarto-docs` skill for QMD templates.

### Minimal `.py` analysis script shape

```python
#!/usr/bin/env python3
"""Summarize the stated scientific purpose.

Inputs:
  data/...                     external input and its meaning
  outs/previous/result.tsv     output from the named upstream analysis
Outputs:
  outs/section/XX_analysis/
"""

import random
from pathlib import Path

import pandas as pd

# Run from the project root; use an explicit CLI argument when callers need another root.
PROJECT_ROOT = Path.cwd()
OUT_DIR = PROJECT_ROOT / "outs" / "section" / "XX_analysis"
if OUT_DIR.exists() and any(OUT_DIR.iterdir()):
    raise FileExistsError(f"Preserve existing outputs or choose a fresh destination: {OUT_DIR}")
OUT_DIR.mkdir(parents=True, exist_ok=True)

RANDOM_SEED = 42
random.seed(RANDOM_SEED)

# ── Inputs and scientific assumptions ────────────────────────────────────────
data = pd.read_csv(PROJECT_ROOT / "data" / "input.tsv", sep="\t")
required = {"sample", "value"}
if missing := required.difference(data.columns):
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if data["sample"].isna().any():
    raise ValueError(f"Missing sample identifiers: {data['sample'].isna().sum():,} rows")
if data["value"].isna().any():
    raise ValueError(f"Missing values: {data['value'].isna().sum():,} rows; resolve the missing-data policy before averaging")
print(f"Loaded {len(data):,} observations from {data['sample'].nunique():,} samples")

# ── Analysis ─────────────────────────────────────────────────────────────────
# Explain why each consequential transformation, threshold or exclusion is used.

# ── Outputs ──────────────────────────────────────────────────────────────────
result = data.groupby("sample", as_index=False)["value"].mean()
result.to_csv(OUT_DIR / "result.tsv", sep="\t", index=False)
print(f"Wrote {len(result):,} rows to {OUT_DIR / 'result.tsv'}")
```

The project's run record captures source and execution identity outside this script. Redirect
stdout when a persistent execution log is useful.

---

## Helper Functions

Shared helpers live in `R/` and `python/` at the project root, loaded with
`source(here("R/gene_name_helpers.R"))` or `sys.path.insert` plus a normal import.

- **Do not version function names** (`make_gene_short`, not `make_gene_short_v2`). Fix functions in
  place; git tracks the history. If the interface genuinely changes, give it a descriptive name
  reflecting what it does, not when it was written.
- **Do not duplicate the same function in both R and Python** within a project. Each function lives
  in one language. If a script in the other language needs that logic, rewrite it once and retire
  the old one.

Helpers stay project-local. A helper in a home directory makes scripts unrunnable for a
collaborator who clones the repo, and the producing commit cannot cover it. When the
same function is genuinely needed across projects, copy it and accept the duplication, or graduate
it into an installable package.

When copying a helper between projects, carry its upstream source entry and required notices,
and record the immediate source project/revision as well. Keep the source-pointer comment with
the helper when it moves; routine reuse or renaming does not require updating a source register.
A private path alone will not serve a public recipient: include the appropriate credit and
notices with shared code as described in [Source records](references/source-records.md).

---

## Cross-Language Data Interchange

For R/Python interchange, prefer an established project format that preserves the actual schema.
**Parquet** is useful when compatible Arrow support is already available in both environments;
check round-trip types, missing values and identifiers. A TSV with explicit schema/read options
can be sufficient for a small simple table without adding dependencies. Avoid `.rds` and `.pkl`
across the language boundary; within one language, native formats are fine.

**Prefer single-language scripts.** When a topic needs both, split into lettered scripts
(`XXa_` in Python, `XXb_` in R) communicating through files in their separate stage directories
under `outs/XX_topic/`. A single mixed
`.qmd` is acceptable only when both languages work on the same data in a tight pipeline — and even
then data passes via files on disk, not `reticulate` object passing.
