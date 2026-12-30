# HMMER

HMMER, included in Genome Annotation, helps find candidate protein-family or domain matches using
profile models that describe conserved sequence patterns. Genome Annotation also requires Research Core.

Provide the FASTA inputs, organism and input type, chosen profiles/database, agreed thresholds and,
for nucleotide inputs, the translation code. The project also needs the documented tools, cache
location and execution environment. The skill supplies setup, local and cluster templates; its
bundled run wrappers use `hmmscan`, with optional six-frame translation. Other HMMER search routes
need their appropriate commands. Outputs include hit tables and parsed TSVs. Summaries require
project-specific aggregation; no generic aggregator is bundled. The wrappers require a fresh
output directory and preserve existing analysis outputs. Database and threshold choices must stay
explicit; a failed command or missing model cutoff must not be read as a successful negative
result. Hits still need biological interpretation.

Try: "Set up the agreed hmmscan search for these protein FASTA files."
