# Batch Processing with Snakemake

Optional advanced reference for repeated sample processing. Skip this for account setup,
client connections and the disposable test. Keep the existing workflow where it fits.

## When to use Snakemake vs simple scripts

| Workflow pattern | Tool |
|-----------------|------|
| **Fan-out/fan-in** (many samples through same steps) | Snakemake |
| **Complex dependency graph** (multiple tools, conditional steps) | Snakemake |
| **Linear pipeline** (A → B → C, single sample) | Bash script or standalone Python |
| **Interactive/exploratory analysis** | Project's existing notebook or script |

Don't introduce Snakemake if it adds more complexity than it removes. A simple bash
script with checkpointing is fine for linear workflows.

## Resumption principle

Reuse a stage only when its expected outputs are complete for the intended inputs, producing
source and configuration. File existence alone is insufficient. Use the workflow's existing
metadata and completion evidence; do not add a cache or sentinel framework without a concrete need.

- In Snakemake, declare the actual inputs, outputs and relevant configuration, retain its metadata,
  and inspect a dry run. Output tracking alone does not validate scientific completeness or input
  identity. Check the workflow's expected outputs and successful completion evidence before reuse.
- In bash/Python, use the project's existing completion record and expected output checks together
  with producing source/input/configuration identity; a bare `test -f` or `Path.exists()` is insufficient.
- Before rerunning, preserve any retained, reviewed, shared or downstream-used outputs in an agreed
  alternate destination, or configure a fresh producer-owned output directory. Inspect
  `snakemake -n --forcerun <rule>` (or the selected target) before an authorized rerun; `--rerun-incomplete`
  handles incomplete jobs after their outputs are reviewed. Never delete retained outputs merely to
  make the workflow run. See the [official CLI](https://snakemake.readthedocs.io/en/stable/executing/cli.html).

## Setup

Reuse the working project installation. Only if missing and approved, use the
project's Conda procedure on compute. The following is an example for a new environment.

```bash
module load miniconda
source "$(conda info --base)/etc/profile.d/conda.sh"
conda create -n snakemake -c conda-forge -c bioconda \
    snakemake snakemake-executor-plugin-slurm
conda activate snakemake
```

## Running

```bash
# Always dry-run first
snakemake -n --executor slurm

# Example after checking the plan and resource budget
snakemake --executor slurm --jobs 2
```

Choose concurrency from total resources, submission limits and I/O. The examples
use two jobs for illustration. Review array size or many submissions before launching.
Keep the controller on a suitable allocation unless lightweight orchestration is
explicitly permitted elsewhere. Run the coding agent on compute in either case.
Use the installed executor's supported resource names and the project's environment
deployment method. Confirm the resources actually passed to Slurm.

## Per-rule resources in Snakefile

```python
rule align:
    input: "data/raw/{sample}.fasta"
    output: "results/alignments/{sample}.aln"
    log: "logs/align/{sample}.log"
    conda: "envs/phylo.yml"
    resources:
        slurm_partition="day",
        runtime=240,          # minutes
        mem_mb=20000,
        cpus_per_task=4
    shell:
        "mafft --auto --thread {resources.cpus_per_task} {input} > {output} 2> {log}"
```

Use existing notification preferences. Add mail options only if requested.
For GPU rules, add: `slurm_partition="gpu", slurm_extra="'--gpus=1'"`

## Optional Snakemake profile

Use the project's profile if present. For an approved project-specific example,
put `config.yaml` in a new profile directory. Avoid changing user-wide defaults.

```yaml
executor: slurm
jobs: 2
default-resources:
  slurm_partition: day
  runtime: 60
  mem_mb: 5000
  cpus_per_task: 1
latency-wait: 120
```

Use `snakemake --profile path/to/profile --dry-run` before launching.

## Use tmux for long-running orchestration

Follow the [retained terminal instructions](compute-terminal.md) to keep the controller
on verified compute. Start it in the project environment there. After reconnecting,
check the allocation, controller and already submitted jobs before restarting.
The controller cannot outlive its allocation just because it runs inside tmux.
If it must submit later stages after the coding session ends, put the controller in its
own suitable allocation or batch job from the start. Already submitted independent jobs
have their own lifetimes. Check for an active controller before releasing shared compute.

## Logging

Use Snakemake's `log:` directive to capture tool stdout/stderr. Follow the convention
`logs/{rule}/{sample}.log`. Retain useful logs according to project custody; Git tracking is project-specific.
