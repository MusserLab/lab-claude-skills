# BUSCO

The BUSCO skill in Genome Annotation checks how many expected conserved genes are recovered from a genome assembly,
transcriptome or predicted protein set. It helps assess completeness and investigate possible
missing genes. Genome Annotation also requires Research Core.

Provide the sequence file, organism and input type. Before running, agree on a suitable reference
lineage—the group of organisms used to choose the expected genes—and where to run the work. The
skill provides setup, cluster or local run templates, and summaries or comparison plots. Running
requires BUSCO and the chosen lineage dataset; aggregation also needs the documented Quarto/Python
environment.

A high score does not prove the whole assembly is complete or free of contamination. Transcriptome
scores also depend on what was expressed and sampled. Different input types and reference lineages
should be interpreted separately.

Try: "Explain what I need before assessing this transcriptome with BUSCO." Or: "Help me set up a
BUSCO assessment for these predicted proteins."
