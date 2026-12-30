---
name: r-renv
description: >
  R renv package management for data science projects. Use when working with renv (renv.lock,
  renv::restore, renv::snapshot) in R analysis projects. Do NOT load for projects that do not
  use R or renv.
---

# R Environment Management

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. For a request to perform the task, follow the procedure below.

## R Runtime

Use the R version declared by the project and recorded in its environment or run records.
An optional site profile may describe how that runtime is made available. Do not infer a
host path, processor architecture, editor, module, or version-manager command.

Before restoring packages, confirm the selected executable:

```bash
Rscript --version
Rscript -e 'cat(R.version.string, "\n")'
```

When the project uses a version manager or editor-specific runtime setting, configure it through
that tool's documented project workflow and keep machine-local paths out of shared project files.

---

## renv: Package Management

Most R projects use **renv** for reproducible package management.

### Key Commands

```r
renv::status()        # Check sync status
renv::restore()       # Install packages from lockfile
renv::snapshot()      # Record reviewed project package state in lockfile
renv::install("pkg")  # Install a package
renv::update()        # Update all packages
```

### How renv Works

`renv.lock` records the project's package versions and sources, plus R version information.
`renv/settings.json` stores project renv options. `.Rprofile` loads `renv/activate.R` when R starts
in the project directory.

`CLAUDE.md` or `AGENTS.md` should identify the chosen R/renv setup and point to these files.
Keep package-version records in `renv.lock` without duplicating them in the instructions.

The project library is usually under `renv/library/`, but its location can be configured. Package
files may live in a shared cache and be linked into the project library. The R interpreter is
installed and selected separately; see R Runtime above. See [renv project setup](https://github.com/rstudio/renv/blob/main/vignettes/renv.Rmd)
and [package storage](https://github.com/rstudio/renv/blob/main/vignettes/package-install.Rmd).

- **Warnings about "project out-of-sync"** are informational, not errors
- **When running R scripts via Bash**, renv still activates but may show warnings — these don't prevent execution

### Workflow

1. Run `renv::status()` to inspect differences, including any R version mismatch. Determine the
   intended direction from the project instructions, lockfile and agreed changes before writing.
   Reuse a settled choice; ask only when the intended state is unclear.
2. To use the versions recorded in the lockfile, run `renv::restore()`. It installs or restores those
   versions into the project library; it does not necessarily remove every extra installed package.
3. To keep intentional, reviewed package changes, run `renv::snapshot()` to record the project package
   state in the lockfile. Review the changed lockfile and commit it within the existing Git authority.
   Snapshot is not an installation repair; do not rewrite the lockfile merely to silence a warning.

See the [restore reference](https://github.com/rstudio/renv/blob/main/man/restore.Rd) and
[renv workflow](https://github.com/rstudio/renv/blob/main/vignettes/renv.Rmd).

### Git Tracking

**Commit**: `renv.lock`, `renv/settings.json`, `renv/activate.R`, `.Rprofile` ([renv project files](https://github.com/rstudio/renv/blob/main/vignettes/renv.Rmd)).
**Ignore**: `renv/library/`, `renv/staging/`, `renv/local/`

---

## Bioconductor

Bioconductor packages have coordinated releases tied to R versions.

### Installation

```r
install.packages("BiocManager")
BiocManager::install("DESeq2")
BiocManager::install(c("limma", "edgeR", "tximport"))
renv::snapshot()  # Only after reviewing intended package changes
```

With renv, you can also use:

```r
renv::install("bioc::DESeq2")
```

### Version Synchronization

Bioconductor releases are tied to R versions and the mapping changes over time. Inspect the active
project instead of relying on a copied version table:

```r
R.version.string
BiocManager::version()
renv::status()
```

Resolve mismatches against the project's lockfile and the current Bioconductor release guidance
for that R version. Treat a release change as an environment change and review it before snapshotting.

---

## Troubleshooting

### "Project out-of-sync"
→ Run `renv::status()` to inspect differences, including the R version. Restore when the recorded
lockfile is the intended state; snapshot only when the changed project package state is intentional
and reviewed. Follow the workflow above, not a snapshot merely to clear the warning. See the
[status reference](https://github.com/rstudio/renv/blob/main/man/status.Rd).

### Failed package installation
→ Try `renv::install("package", rebuild = TRUE)`

### Starting fresh
→ Reset only when explicitly requested after diagnosing the problem. Preserve `renv.lock`, the
project library and unrelated `.Rprofile` content before changing activation.
`renv::deactivate(clean = FALSE)` removes renv's autoloader while retaining the lockfile/library
([official documentation](https://pkgs.rstudio.com/renv/reference/activate.html)). Do not delete
`renv/` or the whole `.Rprofile` as routine troubleshooting; review reinitialization against the
existing lockfile before proceeding.