# Gene Lookup

Gene Lookup, included in Genome Annotation, resolves gene and protein accessions to gene names reported by source records. Genome Annotation also requires Research Core.

Provide the original identifiers, species when known, and any independent mappings or complete
source headers. The skill identifies accession types, uses supplied evidence or database lookups
to read the gene field, and saves an `accession_gene_map.tsv` in the lookup's output directory.
Database access is needed for queries; a suitable existing mapping can avoid them. Original IDs
and available source/species information stay traceable. Missing gene names remain unresolved,
with the accession preserved; a suggestive entry label is not a substitute for a gene field.
Accessions are the unique mapping keys. Different accessions may share a gene name, so names must
not merge sequences or tree tips. Lookup results report database information, not independently
verified biological identity.

Try: "Map these protein accessions to reported gene names, keeping unresolved entries."
