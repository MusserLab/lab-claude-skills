# Learn resource requests from completed jobs

Improve the next comparable allocation using actual job evidence. Run this while monitoring or
finishing the user's work, and when resuming a known job that completed between sessions. This is
an agent procedure, not a background collector. Do not wait for every pending job merely to close
a session, query other people's jobs, install monitoring services or modify running allocations.

## Start with the job and its workload

Use job IDs already associated with the current project/run. Use available evidence about the command, tool and
version, input identities and relevant scale/complexity, meaningful parameters, requested CPUs,
memory, walltime, GPUs and hardware. Reuse existing run records; do not invent missing metadata.
An input file's byte size alone rarely establishes comparability. For example, transcript
complexity can change clustering memory even when two inputs have similar read counts.

Within authorized cluster access, inspect terminal status and measured usage with `jobstats JOBID`,
or the available `seff`/`sacct` summary. Keep relevant job and step rows (`.batch`, `.extern`,
application steps and array elements); do not use `sacct -X` to measure utilization because it
excludes step statistics. `MaxRSS` is the maximum for an individual task in a step, not the total
across MPI ranks or concurrent workers, and does not measure GPU VRAM. Use the command available
on that host; do not SSH elsewhere or acquire new access merely because this step is present. Cite the log or job ID if known. Record peak resident memory, elapsed time, CPU utilization
and GPU memory/utilization when actually reported. Distinguish total/per-task/per-node/per-CPU
memory and units; a field's absence is unknown, not zero. For arrays or multi-step jobs, retain the
individual task/step context and variation rather than treating one maximum or average as every
sample's requirement. Do not equate GPU memory with host RAM.

## Interpret before adjusting

- Successful, representative completed runs can support lower or higher future requests. Retain
  sufficient headroom for observed variation, input growth and measurement limits; explain it.
- OOM, timeout, cancellation, truncated output or missing accounting is not evidence that the
  requested allocation was adequate. Keep these observations with their failure status and do not
  lower a request based on a prematurely ended run. Verify analysis completion separately from a
  scheduler success code where outputs matter.
- Compare the tool/version, input complexity, parameters, thread behavior and hardware before
  reusing a profile. Prefer comparable successful project evidence, then applicable version-specific tool
  guidance, then an explicitly uncertain estimate when observations are not comparable. Do not extrapolate a tiny fixture into a production guarantee.
- Low CPU/GPU utilization may reflect I/O, serial stages, device placement or an unsuitable thread
  setting. Diagnose the relevant cause before changing requests. Scaling CPU count can change
  elapsed time; do not reduce both blindly from a single observation.
- Routine reversible resource sizing within the agreed job scale stays with the agent. Changes to
  scientific methods, inputs, precision, seeds, filtering or model parameters require the project's
  scientific decision process. Large aggregate resource increases retain their existing discussion
  boundary. Efficiency is not permission to weaken the analysis.

## Share the useful result

Explain what the job used and suggest a **specific next request with its reason** when
the evidence is comparable. For example, a small pilot can guide the next similar test
but may say little about the whole dataset. If useful, refer to the existing log, job ID
or project notes. Otherwise summarize in chat. A future chat may need the job ID again.
Use a pre-existing resource record only when the user already has one for this purpose.
Do not set one up, add per-run resource files or rewrite instructions during this workflow.

Keep installed plugin files unchanged. Do not copy measurements between projects or
send private job details to public feedback. If a job is pending or accounting is
unavailable, say what to check next. Never imply a closed session is monitoring it.
