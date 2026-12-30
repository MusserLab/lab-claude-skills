# Keep source origins and credit retrievable

Use this reference when external material enters, borrowed work moves or is adapted, or material
is prepared for sharing. It applies to every project type without imposing analysis folders or a
new task tracker. Source identity, permission and scientific suitability remain separate.

## Use the existing home

| Material | Authoritative home | Pointer from its use |
|---|---|---|
| External data or collaborator delivery | Existing manifest, intake README or registered data record: provider, accession/delivery, version/file identity, processing stage, citation and terms | Input comment and run's input identity; scientific record owns suitability and transformations |
| Copied/adapted code, including snippets | Existing source/credit record; otherwise root `SOURCES.md`: origin, author, version, terms and required credit | Short comment beside the borrowed code pointing to a stable descriptive entry |
| Text and ideas | Existing bibliography, with source and page/section linked from the draft or working note | Citation stays attached to the claim or quotation |
| Images, diagrams and other assets | Existing asset/source record; otherwise root `SOURCES.md`: original item, creator, version/retrieval, terms, credit and adaptation context | Asset caption/credit and a source pointer where useful |

Reuse a suitable `ATTRIBUTION.md` or `THIRD_PARTY_NOTICES`; do not add a competing `SOURCES.md` or
an empty file. If only a dataset lacks a record, extend its data record. Register a newly created
record in the project's instruction registry or README index. Both native `CLAUDE.md` and
`AGENTS.md` entry points, when used, must lead to the same authoritative record; no unused client
file or duplicate factual record is required.

## Record borrowed work at introduction

For any known copied/adapted code, including a small snippet, record:

- **Origin and author:** source URL and exact file, function or passage; include a collaborator's
  handoff and earlier upstream source when both contributed.
- **Version:** commit/release or another immutable identity. For an unversioned page or supplied
  file, record retrieval/delivery date and the original file/snippet identity, retaining a
  permitted original when useful. Mark an unknown version honestly; today's `main` is not proof
  of what was received.
- **Terms and required credit:** applicable license/permission and evidence for that version,
  required scholarly citation and exact notices/credit. Preserve required license/copyright text
  in its header or an appropriate notice file. A project's own license does not automatically cover every item.
- **Incorporation context:** a brief account of the adaptation or broad local purpose. An optional
  initial file/function can illustrate this history; it is not a current list of consumers.

Illustrative entry; replace these fields with verified facts:

```markdown
## Read-count parser
Source: Author/project, upstream URL, src/parser.py::parse_counts; commit/release.
Received: date and original snippet identity, if no stable upstream version exists.
Terms: verified license/permission; evidence link or retained notice.
Required credit: citation and exact attribution; full notice at licenses/parser.txt.
Adaptation: changed column names for the lab's count tables; original algorithm retained.
Initially incorporated as: python/counts.py::read_counts (historical).
```

The consumer can say `# Adapted from Author/project; see SOURCES.md, "Read-count parser".` Keep
that comment with the code when it moves or becomes a helper. Preserve any notice required in the
file; the pointer does not replace it. Broad or changing reuse does not require an exhaustive
reverse inventory or routine source-register edits. Existing run/scientific records describe
changing uses, subsets and transformations. Update the source entry for a new source/version,
corrected terms/attribution or recovered facts. When copying between projects, carry the entry and
notices and record the immediate source project/revision too.
Preserve earlier version entries when current work or retained results still depend on them.

Track small source records, bibliography changes, pointers and required notices with the imported
material; check that ignore rules do not omit them. Without Git, use the established durable
document store. Mention a new record at the next substantive handoff, not at a per-import stop.
Keep confidential handoff/permission evidence in its approved private store with a stable reference;
never publish credentials, expiring signed URLs or private correspondence.

Independently written ordinary syntax needs no invented origin. Ordinary installed dependencies
use existing environment/lock records and relevant citation/distribution obligations, without a
transitive file catalogue. Copying their implementation into project code requires a source
entry. Model weights/training data need their own identity/terms where relevant; a code license
does not automatically cover them. AI-use disclosure does not replace attribution or prove originality. Record
sources actually consulted or incorporated, not guessed training origins.

## Prepare material for sharing

At preparation of a paper/preprint, public release, presentation or collaborator report/figure/code
handoff, use the known audience and distribution. For a presentation, ask once only if that is
unclear and would change credit preparation. Check the actual shared artifact or genuinely
accompanying credit record: citations, credits and required notices must reach the recipient.
Private source records alone are insufficient; a PDF can omit notes and a standalone figure can
leave its asset folder. Carry publishable information and necessary notices rather than copying
private records wholesale. A project's own citation file does not inventory its external sources.

Mark exact quotations and verify their wording/location. Cite paraphrased ideas; distinguish what
a source reports from your inference. Preserve source links/notices in ordinary internal drafts
and insert known credits while drafting. Reuse still-valid checks of unchanged content instead
of repeating a full export audit on every exploratory render. Existing explicit attribution
obligations always apply.

Record unknown facts and the evidence checked; do not invent an author, version or license.
Resolve unclear permission before incorporating new external code. For existing material with
uncertain origin/terms, investigate before affected further reuse/distribution and continue
independent work. Ask the researcher when resolution needs permission, scientific judgment or a
consequential alternative, not for a routine source lookup. At substantive handoff, name unresolved
source, permission or suitability gaps; none of these records supplies scientific acceptance or
new release authority.
