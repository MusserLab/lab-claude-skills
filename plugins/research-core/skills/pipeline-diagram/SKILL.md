---
name: pipeline-diagram
description: >
  Draw an analysis workflow showing its steps, inputs, outputs and important decisions,
  with an optional detailed view of each step. Use for pipeline diagrams, multi-script
  workflow maps or methods schematics. The agent writes a YAML specification from the
  scripts; the diagram is not extracted automatically from code. Do not use for analysis
  result plots, generic flowcharts or script scaffolding.
---

# Pipeline diagram

Draw an analysis workflow showing its steps, inputs, outputs and important decisions.
The built-in theme is a neutral public default. Use a project or optional private style
resource only when the researcher or project explicitly selects it.

For questions about what this skill does or how to use it, consult
[references/help.md](references/help.md) and answer the relevant question. Explaining the skill does
not start its workflow. For a request to perform the task, follow the procedure below.

## When to use

- The user wants to **see / communicate how a pipeline works** — its steps, the key
  decisions made at each step, and which files go in and out.
- After building a multi-script analysis, to produce an overview figure (and per-step
  detail) for a talk, methods section, lab onboarding, or your own understanding.

Do **not** use for the result figures (networks/heatmaps/trees), or for plain
flowcharts with no data-pipeline structure.

## Workflow

1. **Find the installed files.** Set `PIPELINE_SKILL_DIR` to the absolute directory
   containing the loaded `pipeline-diagram/SKILL.md`. Run from the project root.
   Adapt the example paths to the project's layout. For a new spec, use
   ```bash
   PIPELINE_SKILL_DIR="<absolute directory containing this SKILL.md>"
   test -f "$PIPELINE_SKILL_DIR/templates/render_pipeline.py" &&
     test -f "$PIPELINE_SKILL_DIR/templates/pipeline_spec.example.yaml" &&
     mkdir -p scripts/methods &&
     cp -n "$PIPELINE_SKILL_DIR/templates/pipeline_spec.example.yaml" scripts/methods/pipeline.yaml
   ```
   Stop if either resource is missing. The copy leaves an existing spec intact.
   Check that it is the intended file before editing it.
2. **Fill in the steps** (top → bottom = execution order). Per step, set `title` and the
   key decision (`decision`); add `inputs`/`outputs` for the overview and
   `script`/`files_in`/`files_out`/`params` for the detail cards. Build the spec by
   reading the project's numbered scripts: their input block (top of file), their
   `outs/XX_*/` outputs, and the genuine decisions they encode (thresholds, joins,
   filters, what's assumed). **Surface the real decisions** — that's the point of the
   blue annotations, not a restating of the title.
3. **Render** with Matplotlib and PyYAML in the project environment. Use the same
   skill directory as above. The renderer overwrites files with the same prefix.
   This example creates a fresh output folder and stops if it already exists.
   For a rerun, choose a new folder or preserve retained figures first.
   ```bash
   mkdir -p outs/methods && mkdir outs/methods/diagram &&
     python "$PIPELINE_SKILL_DIR/templates/render_pipeline.py" \
       scripts/methods/pipeline.yaml outs/methods/diagram/pipeline --detail
   ```
   Writes `<prefix>.png/.pdf/.svg` (overview) and, with `--detail`,
   `<prefix>_detail.png/.pdf/.svg`. The overview canvas is 14 inches wide and at least 7 inches
   high, growing with step count. Detail is 13 inches wide with 2.2 inches per card plus
   one inch. PNG is 300 DPI. PDF and SVG retain vector geometry.
4. **Look at the PNG and iterate.** Layout is auto-computed (steps evenly spaced;
   inputs/outputs greedily spread to avoid label collisions; connectors fan by
   distance). If two labels still touch, nudge a step's input order or split a long step.

## Spec schema (per step)

| field | used by | meaning |
|---|---|---|
| `title` | both | step name (bold) — required |
| `decision` | overview | the KEY decision/assumption (blue italic). Use `\n` to wrap. |
| `inputs` | overview | list of `{label, kind: required\|optional}` (left nodes) |
| `outputs` | overview | list of `{label, file, terminal}` (right nodes; `file` shown in monospace; `terminal: true` = purple end node) |
| `script` | detail | script filename (card header) |
| `files_in` / `files_out` | detail | exact file paths/names (basenames read best) |
| `params` | detail | key params / decisions as short bullets |

Top-level: `title`, `subtitle`, optional `theme:` (override any palette colour, e.g.
`theme: {line: '#888', blue: '#2a6'}`).

## Tips / gotchas

- **Spec-driven, not inferred.** Writing the spec forces you to state the real I/O and
  decisions; auto-parsing scripts is brittle. Draft from the scripts, then refine.
- **Keep `decision` text to the genuine choice** (threshold, what's excluded, what's
  assumed) — e.g. "trust an edge only if recovered in human", not "score the edges".
- **Long file paths** in `files_in` read best as basenames; the detail card puts files
  and decisions on separate rows, but very long names still crowd — shorten them.
- **Node types** in the legend appear only if present (required/optional inputs, terminal).
- A generic worked example is `templates/pipeline_spec.example.yaml`; replace every illustrative value with the project's actual inputs, decisions, and outputs.

## Files

- `templates/render_pipeline.py` — generic renderer (`overview` + optional `detail`).
- `templates/pipeline_spec.example.yaml` — annotated example spec + schema.
