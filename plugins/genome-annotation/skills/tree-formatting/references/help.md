# Tree Formatting

Tree Formatting, included in Genome Annotation, turns an existing Newick tree into figures using
ggtree or iTOL; it does not infer a new tree. Genome Annotation also requires Research Core.

Provide the tree, full tip identifiers, taxonomy information, any accession-to-gene mapping and
the figure's purpose. Settle the backend, layout, rooting, labeling and clade-collapse choices
before building. The skill validates the tree and creates local ggtree figures or iTOL annotation
files and an upload/export workflow. ggtree uses the project's R environment; iTOL needs network
and service access. Full tip identities remain traceable when labels change, and unmatched taxa
stay unclassified. Branch lengths must not be capped to improve the picture. An iTOL upload needs
approval of the exact files, destination and visibility; a missing key never selects anonymous
upload. A general formatting request does not authorize sharing data online. Formatting does not
validate the tree's biological interpretation.

Try: "Format this tree as a circular figure, preserving full IDs and unknown taxonomy."
