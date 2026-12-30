# Protein Phylogeny

Protein Phylogeny, included in Genome Annotation, prepares a Python Quarto analysis script for
protein-sequence alignment and tree inference. Genome Annotation also requires Research Core.

Start with a protein FASTA, the scientific question, project environment and any agreed methods.
The skill checks the inputs and resolves unsettled choices about exclusions, alignment, trimming,
models and branch support, reusing applicable project decisions. The saved script records those
choices and a seed. Rendering runs the chosen alignment and inference steps in a fresh output
directory, producing alignments, tree files, support/model summaries, logs and a report. The
PhyloBayes option needs separate long-running chains and convergence checks. Existing runs are
preserved; an output file's presence is not automatic permission to resume. Outlier sequences are
not removed automatically. Tree visualization belongs to `tree-formatting`; nucleotide-only trees
and concatenated species-tree analyses are outside this skill's scope.

Try: "Build a protein tree for these sequences using our agreed alignment and model choices."
