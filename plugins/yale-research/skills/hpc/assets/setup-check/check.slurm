#!/bin/bash
# Submit from a fresh disposable copy of this directory.
#SBATCH --job-name=hpc-setup-check
#SBATCH --partition=devel
#SBATCH --time=00:02:00
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=256M
#SBATCH --output=slurm-%j.out
set -euo pipefail
hostname -f
pwd -P
python3 --version
python3 -m unittest -v test_total.py
python3 total.py
