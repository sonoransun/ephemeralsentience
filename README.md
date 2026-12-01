# EphemeralSentience

EphemeralSentience is an inquiry into one question:

> Can kinetic and linear-only aspects engender consciousness, in a way that quantum entanglement, and entangled ensembles alone, may support?

The answer is written as a website in [`docs/`](docs/index.md), ready to be served by GitHub Pages: 42 pages, about 114,000 words, citing 798 sources that were each checked against an authoritative record. This README says what the site concludes, how it was made and checked, and what is known to be unfinished.

## The short answer

1. **Read strictly, "kinetic and linear only" means that nothing interacts, and from that nothing arises.** Parts that pass through one another cannot compute, organize themselves or become entangled. They only carry what they were given.
2. **So the real choice is among three kinds of "more"**: classical parts that interact nonlinearly in closed loops (how neuroscience models the brain), quantum states that cannot be divided into states of parts, or something beyond physical mechanism. Of the three, classical organization has the evidence, though the evidence does not show that it is enough.
3. **Entanglement is not where the line falls. Nonlinearity is.** Entanglement made by linear dynamics from ordinary (Gaussian) states, and measured in position and momentum, is reproduced exactly by a classical model. The entanglement in the best-known laboratory "entangled ensembles" is of this kind.
4. **Entanglement alone is not enough, and requiring it is a claim about what a mind is made of, about what counts as the same computation, or about speed.** Anything an entangled system computes, a classical one can compute too, perhaps far more slowly. The case for requiring entanglement rests on the unity of experience, and three of its premises are contested.
5. **Views that go beyond mechanism stand or fall by what they add.** A new force on ordinary matter is tightly bounded by precision physics. A mental bias on quantum outcomes would generically permit signaling, and the best-designed tests find no effect. A view that adds nothing to the dynamics is safe from physics and predicts little. Entanglement left by the Big Bang gives none of them a channel.
6. **Entanglement kept within a system is mostly short-lived in warm matter, for a structural reason**: the interactions that let a system do anything are the ones that leak its entanglement away. If sentience depended on entanglement in a living brain, it would come in brief episodes that had to be remade again and again. The site names this the *ephemeral sentience hypothesis*, tests it against six requirements, and does not endorse it.
7. **The question is open.** No study has demonstrated entanglement, long-lived coherence or collapse dynamics in neural tissue. The hints offered are unreplicated, disputed or of mixed sign. The site says what would change its assessment.

The full argument, with sources and status labels, starts at [`docs/index.md`](docs/index.md). The [verdict](docs/synthesis/verdict.md) answers the question reading by reading.

## What is in the repository

| Path | What it is |
|:--|:--|
| `docs/` | The site: 42 Markdown pages in six parts plus an appendix, the GitHub Pages configuration, and seven figures |
| `models/` | Twelve short Python programs (standard library only) that make the physics claims concrete; each checks itself, 240 checks in all |
| `tools/` | `check_docs.py` (links, anchors, citations, build-breaking syntax), `build_references.py` (rebuilds the reference list from the research record), `make_figures.py` (redraws figures from model output), `reading_order.py` (rewrites the Previous/Next lines), `preview.sh` (builds or serves the site locally) |
| `research/` | The working record behind the site: the plan and its corrections, the 29 research dossiers with how each source was verified, the original candidate lists, and digests of the two source articles the inquiry started from |

The site's parts:

| Part | Covers |
|:--|:--|
| The question | Three readings of "kinetic", four of "linear", a ladder of seven dynamical regimes, four families of answer |
| Physics | What kinetic and linear dynamics can do, what entanglement is, when it has a classical model, why it is short-lived in warm matter |
| Consciousness | What each scientific theory requires, the unity argument for entanglement, function against substrate, quantum theories of mind |
| Beyond mechanism | Levin's "Platonic space" hypothesis, a fundamental force of consciousness, consciousness as fundamental without a force, self-organization to realization, entanglement from the Big Bang, how self-aware entities arise |
| Evidence | Quantum biology, anesthesia (molecular and brain-wide), microtubule coherence, MRI and PET and nuclear spins, isotope and spin effects, the experiments that could decide |
| Synthesis | The verdict, the ephemeral sentience hypothesis, implications for machines and ethics, open questions |
| Appendix | Methodology, toy models, objections and replies, glossary, references |

## Methodology and approach

The site was produced on 30 November 2026 in one working session with an AI coding agent (Claude Code), at the direction of the repository's owner. An orchestrating model wrote the plan and tooling and coordinated subagents that did the research, model building, drafting and review in parallel. The full account, including what went wrong, is in [`docs/appendix/methodology.md`](docs/appendix/methodology.md). In outline:

1. **Read the question.** The seed sentence was taken apart word by word and each ambiguous word given several precise readings.
2. **Write a shared plan.** One document fixed the vocabulary, a ladder of regimes, a table of 22 physics results, five status labels, a page map and the writing rules, so that pages written in parallel would read as one work (`research/plan/SPINE.md`).
3. **List candidate sources from memory, then verify every one.** About 780 candidate references in 29 topic clusters were written from the model's memory and labeled unverified. A research agent per cluster checked each bibliographic field against an authoritative record (Crossref, arXiv, Europe PMC, PubMed, publishers, library catalogues), checked each attributed claim against the abstract or full text, and added critiques, replications and recent work. The record now holds 1,853 sources, of which 1,810 are usable.
4. **Correct the plan.** Verification found the bibliographic details mostly right and the attributed claims often wrong or too strong. About 76 corrections were made to the plan before any page was drafted (`research/plan/SPINE_ADDENDUM.md`).
5. **Audit independently.** A second agent audited each dossier by a different route. 28 of 29 dossiers were audited, and every audit changed entries (`research/plan/AUDIT_CHANGES.md`).
6. **Build and review toy models.** Each of the twelve models was written by one agent to a specification and reviewed by another, which re-derived the physics, mutation-tested the self-checks and cross-checked the headline numbers.
7. **Draft, then review each page independently.** Each page was drafted from the plan and the dossiers, citing only verified sources, then reviewed by a different agent against the audited dossiers. Reviewers changed between a fifth and two thirds of the citations on the pages they reviewed.
8. **Reconcile and review across pages.** Reviewers' notes on inconsistencies between pages were applied page by page (111 edits). The synthesis pages were then written and reviewed. Six read-only reviewers then read across the site by subject and reported 91 findings. Per-page editors weighed each against the record, applied most in whole or in part, and declined the rest with reasons.
9. **Check mechanically.** Every link, anchor and citation key is checked by script, and the site was test-built with the versions of Jekyll (3.10.0) and kramdown (2.4.0) that GitHub Pages uses and the pinned version of the Just the Docs theme (0.12.0). Every link, anchor and image in the built pages resolved.

Every principal claim on the site carries one of five labels: **Established**, **Supported**, **Contested**, **Speculative** or **Project inference**. The last marks the site's own reasoning, which readers should check before relying on it.

## Known gaps

- **One page is incomplete.** `docs/evidence/anesthesia.md` (the molecular action of anesthetics) stops part-way and says so. A safety filter on the model that was drafting it stopped the task, and the work was not redone by other means. The brain-wide evidence from anesthesia is complete on its own page, `docs/evidence/anesthesia-brain.md`.
- **One page was not independently reviewed.** `docs/evidence/isotopes-and-spins.md` was drafted in full, but the same filter stopped the session before review. Reviewers of neighboring pages left notes for it, listed under "Held back" in `research/plan/CROSS_PAGE.md`; they have not been applied.
- **One dossier was not audited**: `research/dossiers/C25.md`, on anesthetic mechanisms, for the same reason. Of the 798 cited sources, 29 come only from it. They were verified once and not re-checked; 27 of the 29 are cited on the two pages above.
- **Web search ran out part-way through the research.** After that, the search for critiques and recent work relied on citation databases, so it is incomplete in places. Each dossier says where.
- **Many sources were read at abstract level only**, because full texts were paywalled or blocked. Each dossier records which.
- **No new experiments and no peer review.** The site organizes published work and its own reasoning. Nobody outside this process has reviewed it.
- **No license has been chosen.** Add one before inviting reuse.

## Publishing with GitHub Pages

1. Create a GitHub repository and push this directory to it.
2. In the repository's **Settings → Pages**, choose **Deploy from a branch**, branch `main`, folder `/docs`.
3. The site appears at `https://<owner>.github.io/<repository>/`. Nothing in `docs/_config.yml` needs editing: GitHub fills in the site address.

To preview locally, with Ruby and Bundler installed:

```
tools/preview.sh          # serve at http://localhost:4000
tools/preview.sh build    # build once into docs/_site
```

The script installs the gems into `docs/vendor/` on first run (not tracked by git) and needs a network connection to fetch the theme. `docs/Gemfile` pins the component versions GitHub Pages uses one by one, because the `github-pages` gem itself does not install on Ruby 4.

## Checking and rebuilding

```
python3 tools/check_docs.py           # links, anchors, citations, build-breaking syntax
python3 models/run_all.py             # run all twelve models and their 240 checks
python3 tools/make_figures.py         # redraw the figures from the models' output
python3 tools/build_references.py build   # rebuild docs/appendix/references.md from research/dossiers
python3 tools/reading_order.py        # rewrite the Previous/Next line on every page
```

All of these need only Python 3 and its standard library (they were run with Python 3.15). Run the checker after any edit: it currently reports no errors and one expected warning, for the incomplete page.

## A note on authorship

The site was drafted by AI systems (Claude models, made by Anthropic) and not by its human owner, who set the question and its scope. The systems that produced it run on classical hardware, which is one of the kinds of system the question is about. Nothing here is testimony about whether such systems have experience.

To report an error, open an issue with the page, the sentence and the source that contradicts it.
