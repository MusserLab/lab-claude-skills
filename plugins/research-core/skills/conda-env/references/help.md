# Conda Environment

Conda Environment, included in Research Core, helps run Python scripts and Conda-dependent tools
in the environment chosen for the project.

The installed environment is a directory on each host, often under Conda's `envs/` directory,
although it can be located elsewhere. The existing `conda env list` command shows the actual path.
The project's `environment.yml` describes package requirements; it does not contain the installed
software. `CLAUDE.md` or `AGENTS.md` should name the chosen environment and point to that specification.
See [Conda's environment guide](https://github.com/conda/conda/blob/main/docs/source/user-guide/tasks/manage-environments.rst).

Provide the project instructions, specification and requested command or package change. The skill
reuses a compatible environment and keeps setup, activation and the command in one shell.
Authorized dependency changes update the environment and specification, including pip packages.
It preserves other declared runtimes, avoids `base` installations and leaves global settings alone
unless separately requested. Running successfully does not prove reproduction on another machine.

Try: "Help me run this script in the project's existing Conda environment."
