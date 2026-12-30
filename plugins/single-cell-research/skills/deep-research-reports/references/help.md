# Deep Research Reports

Deep Research Reports, included in Single-cell Research, turns structured research reports into
cleaned Markdown, readable PDF/HTML and summary tables. Single-cell Research also requires
Research Core. This package supports cluster annotation, ordinary family annotation and
nonmetazoan characterization reports; specialized family routes require their owning project procedure.

Provide the report files, their generating platform, the requested batch scope and preferred
output format. Reports need a supported YAML header: the structured fields at the start of the
file that identify the report and its annotations. The skill preserves the supplied input and a
raw copy, validates those fields, removes known formatting artifacts from the body and renders
the chosen formats. It then updates the appropriate annotation summary, asking before replacing
an existing row. Quarto is needed for rendering; PDF also needs LaTeX, with HTML as the fallback.
Malformed or ambiguous metadata must be resolved rather than guessed. Existing outputs remain
protected. Cleaning, rendering and compiling a report do not verify its scientific claims or
accept a proposed cell identity.

Try: "Process these new cluster reports into HTML and update the annotation summary."
