# Research record

This directory is the working record behind the site in `docs/`. It is kept so that any claim on the site can be traced to how its source was checked. It is not part of the published site.

| Path | What it holds |
|:--|:--|
| `dossiers/C01.md` to `C29.md` | One file per topic cluster. Each entry gives a source's bibliographic record, how it was verified, the claims it was checked for, and what the independent audit changed |
| `dossiers/C30.md` to `C35.md` | Sources added after the audited build, on 6 December 2026: C30 for a newly published experiment on entangled spins, C31 for the constellation hypothesis, C32 for the Sun, C33 for *Gödel, Escher, Bach*, C34 for *The Dancing Wu Li Masters*, C35 for the thread hypothesis. Checked once, by the model that wrote the entries; not audited. C33 and C35 also add claims, checked once, under four keys whose original entries were audited |
| `candidates/` | The original lists of candidate references, written from an AI model's memory before any checking. They contain errors; the dossiers record what was wrong |
| `plan/SPINE.md` | The shared plan that every page was written to |
| `plan/SPINE_ADDENDUM.md`, `plan/SPINE_ADDENDUM_MODELS.md` | The corrections that the verified literature and the toy models made to the plan |
| `plan/AUDIT_CHANGES.md` | What the independent audits changed, dossier by dossier |
| `plan/CROSS_PAGE.md` | Decisions that keep the pages consistent with each other, and the notes held back for the two provisional pages named under "Status and future evaluation" in the top-level README |
| `plan/PROCESS_FACTS.md` | The factual record of how the site was made, from which the methodology page was written |
| `plan/RESEARCH_BRIEF.md`, `plan/MODELS_SPEC.md`, `plan/SPINE_WAVE2.md` | The instructions given to the research, modeling and synthesis agents |
| `open-items/` | The item-level lists behind the page "Status and future evaluation" on the site: what review left open, page by page; the future-evaluation agenda; the check of the last hand edits; and the computed figures. Working lists as of 30 November 2026 |
| `sources/` | Model-written digests of the two articles the inquiry started from |

## Reading a dossier entry

Each entry starts with `### key`, the key the pages cite. Its status is one of:

- `VERIFIED`: the bibliographic record was confirmed against an authoritative source.
- `CORRECTED`: confirmed after fixing an error in the candidate.
- `UNVERIFIED` or `NOT_FOUND`: not citable, and never cited on the site.

Each claim checked against the source carries a tag: `CONFIRMED`, `CORRECTED`, `PARTLY` (the source supports only a narrower statement, which is given), `NOT_SUPPORTED` or `UNCHECKED`.

## Before relying on it

- The plan files are working documents. Where a plan file and a page disagree, the page is later.
- `dossiers/C25.md` was not independently audited, and neither were `dossiers/C30.md` to `C35.md`.
- Many sources were read at abstract level only. Each entry says how it was verified.
- The files under `plan/` and `open-items/` mention working files (`KEYS.md`, per-dossier digests, raw note files) that were scratch files and are not kept. `python3 tools/build_references.py index` and `digest` regenerate the key index and the digests under `research/_generated/`, which git ignores.
- `python3 tools/build_references.py build` regenerates `docs/appendix/references.md` from the dossiers. `python3 tools/build_references.py index` writes a key index to `research/_generated/`, which git ignores.
