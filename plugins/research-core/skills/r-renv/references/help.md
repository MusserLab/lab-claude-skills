# R renv

R renv, included in Research Core, helps manage the R packages used by a project that already uses renv.

`renv.lock` records package versions, sources and R version information; `renv/settings.json`
stores renv options. `.Rprofile` loads `renv/activate.R`. The project library is usually under
`renv/library/`, but its location can be configured; package files may be linked from a shared
cache. R itself is installed and selected separately. `CLAUDE.md` or `AGENTS.md` should identify the
chosen R/renv setup and point to these files. Keep package-version records in `renv.lock` without
duplicating them in the instructions. See [project setup](https://github.com/rstudio/renv/blob/main/vignettes/renv.Rmd)
and [package storage](https://github.com/rstudio/renv/blob/main/vignettes/package-install.Rmd).

Provide the project instructions, lockfile and any warning. Check `renv::status()` and determine
the intended direction before writing: `restore()` installs the lockfile's recorded versions into
the project library; `snapshot()` records the reviewed project package state in the lockfile.
Snapshot is not an installation repair; do not use it just to silence a warning. Reuse settled
project choices. A reset still needs an explicit request after diagnosis; matching package versions
do not establish scientific validity.

Try: "Check why this renv project is out of sync before changing its lockfile."
