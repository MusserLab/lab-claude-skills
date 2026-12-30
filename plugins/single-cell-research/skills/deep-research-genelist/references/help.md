# Deep Research Gene List

Deep Research Gene List, included in Single-cell Research, prepares dataset-derived marker lists
and research prompts for single-cell cell type annotation. Single-cell Research also requires Research Core.

Provide the dataset object, marker table or plain gene list, organism/tissue context and evidence
for the gene annotations. The skill can reuse suitable markers or calculate them through the
project's established producer and environment once scientific choices are settled. It applies
the documented marker-table filters and uses a confirmed annotation-source profile to explain
what the names mean. The saved Markdown prompt embeds interpretable annotated genes and asks the
research tool for a structured report. Bare-ID rows without interpretable annotation stay in the
local marker output, with omission counts reported. Stable IDs and annotation uncertainty remain
visible. Optional comparison/family modes need their existing upstream inputs and decisions.
You run the saved prompt in a separate research tool; literature-based annotations remain
hypotheses to check against the dataset, not validated cell identities.

Try: "Prepare a research prompt from this cluster's markers using our annotation profile."
