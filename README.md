# EphemeralSentience

**Read it online: <https://sonoransun.github.io/ephemeralsentience/>**

EphemeralSentience is an inquiry into one question:

> Can kinetic and linear-only aspects engender consciousness, in a way that quantum entanglement, and entangled ensembles alone, may support?

In plain terms: can matter that only moves, and whose effects only add up, give rise to consciousness? Or does consciousness need what quantum entanglement seems to offer and nothing else does: a state of the whole that is not built from states of the parts?

The answer is written as a website, published at <https://sonoransun.github.io/ephemeralsentience/> from the [`docs/`](docs/) folder of this repository. It has 53 pages, about 200,000 words (not counting the reference list) and 31 figures, and cites 883 sources, each matched to an authoritative record of the publication; how fully each source's claims were checked varies, as the status section below explains. Every page can be read at three depths: a box in plain words, the argument as reviewed, and sections marked as technical detail. This README says what the site concludes, how it was made and checked, and what is known to be unfinished, which the site itself records on [Status and future evaluation](https://sonoransun.github.io/ephemeralsentience/appendix/status.html).

## The short answer

1. **Read strictly, "kinetic and linear only" means that nothing interacts, and from that nothing arises.** Parts that pass through one another cannot compute, organize themselves or become entangled. They only carry what they were given.
2. **So the real choice is among three kinds of "more"**: classical parts that interact nonlinearly in closed loops (how neuroscience models the brain), quantum states that cannot be divided into states of parts, or something beyond physical mechanism. Of the three, classical organization has the evidence, though the evidence does not show that it is enough.
3. **Entanglement is not where the line falls. On this site's reading, the line is nonlinearity in classical physics and a non-Gaussian ingredient in quantum physics.** Entanglement made by linear dynamics from ordinary (Gaussian) states, and measured in position and momentum, is reproduced exactly by a classical model. The entanglement in the founding laboratory "entangled ensembles" is of this kind.
4. **Entanglement alone is not enough, on this site's reasoning, and requiring it is a claim about what a mind is made of, about what counts as the same computation, or about speed.** Within standard quantum mechanics, anything an entangled system computes, a classical one can compute too, perhaps far more slowly. The case for requiring entanglement rests on the unity of experience, and three of its premises are contested.
5. **Views that go beyond mechanism stand or fall by what they add.** A new force on ordinary matter is tightly bounded by precision physics at everyday ranges, only loosely in laboratory tests at molecular ranges, and not at all if it couples to how matter is organized. A mental bias on quantum outcomes would, on this site's reasoning, generically permit signaling, the use of entanglement to send messages, and the best-designed tests find no effect. A view that adds nothing to the dynamics is safe from physics and predicts little. Entanglement left by the Big Bang gives none of them a channel.
6. **Entanglement kept within a system, rather than shared with its surroundings, is mostly short-lived in warm matter, and this site argues that the reason is structural**: as a rule, the interactions that let a system do anything are the ones that leak its entanglement away. If sentience depended on entanglement in a living brain, it would, on this site's reasoning, come in brief episodes that had to be remade again and again. The site names this the *ephemeral sentience hypothesis*, tests it against six requirements, and does not endorse it.
7. **The question is open.** No study has demonstrated entanglement, long-lived coherence or collapse dynamics in neural tissue. The hints offered are unreplicated, disputed or of mixed sign. The site says what would change its assessment.

The full argument, with sources and status labels, starts at the [home page](https://sonoransun.github.io/ephemeralsentience/). [In plain words](https://sonoransun.github.io/ephemeralsentience/in-plain-words.html) tells all of it in about ten minutes, without equations or jargon. The [verdict](https://sonoransun.github.io/ephemeralsentience/synthesis/verdict.html) answers the question reading by reading.

## What is in the repository

| Path | What it is |
|:--|:--|
| `docs/` | The source of the site: 53 Markdown pages (a page in plain words, six parts, an Explore part and an appendix); the GitHub Pages configuration; the site's own design (`_sass/`, with a dark and a light color scheme, both served, and a small script of reading aids in `assets/js/`); and 31 figures, each one file that follows the reader's color scheme (the opening figure also in a narrow drawing for phones) |
| `models/` | Twelve single-file Python programs (standard library only) that make the physics claims concrete; each checks itself, 240 checks in all |
| `tools/` | `check_docs.py` (links, anchors, citations, build-breaking syntax, and the rules of the plain-words layer), `build_references.py` (rebuilds the reference list from the research record), `make_figures.py` (redraws the 31 figures: fourteen charts from model output, five charts from values typed in from the pages and the dossiers, and twelve diagrams that restate pages; each drawn dark and light and merged into one file), `reading_order.py` (rewrites the line at the foot of each page: Previous, Next and the main line's next stop), `claims_register.py` (lists every claim in the claims tables by status label), `depth_register.py` (lists the plain-words layer, checks it against its trace, and strips it again), `bell_matrices.py` (recomputes, from one article's published matrices, the figures the entanglement page quotes), `preview.sh` (builds or serves the site locally) |
| `research/` | The working record behind the site: the plan and its corrections, the 29 research dossiers with how each source was verified and six files of later additions, the original candidate lists, the item-level lists of what review left open (`open-items/`), digests of the two source articles the inquiry started from, and, from 19 December 2026, the 22 reports of a critical review (`review-2026-12-19/`), the rules the plain-words layer was written to (`plan/DEPTH_BRIEF.md`) and the trace of each of its sentences to the page it restates (`plain-layer/`) |

The site's parts, each linked to its page on the published site:

| Part | Covers |
|:--|:--|
| [In plain words](https://sonoransun.github.io/ephemeralsentience/in-plain-words.html) | The whole argument as one story for a general reader, each step linked to the page it rests on |
| [The question](https://sonoransun.github.io/ephemeralsentience/question/) | Three readings of "kinetic", four of "linear", a ladder of seven dynamical regimes, four families of answer |
| [Physics](https://sonoransun.github.io/ephemeralsentience/physics/) | What kinetic and linear dynamics can do, what entanglement is, when it has a classical model, why it is short-lived in warm matter |
| [Consciousness](https://sonoransun.github.io/ephemeralsentience/consciousness/) | What each scientific theory requires, the unity argument for entanglement, function against substrate, the strange loops of *Gödel, Escher, Bach*, quantum theories of mind |
| [Beyond mechanism](https://sonoransun.github.io/ephemeralsentience/beyond/) | Levin's "Platonic space" hypothesis, a fundamental force of consciousness, consciousness as fundamental without a force, self-organization to realization, what the Sun supplies, *The Dancing Wu Li Masters* and the new physics of 1979, entanglement from the Big Bang, how self-aware entities arise |
| [Evidence](https://sonoransun.github.io/ephemeralsentience/evidence/) | Quantum biology, anesthesia (molecular and brain-wide), microtubule coherence, MRI and PET and nuclear spins, isotope and spin effects, the experiments that could decide |
| [Synthesis](https://sonoransun.github.io/ephemeralsentience/synthesis/) | The verdict, the ephemeral sentience hypothesis, two further hypotheses (a thread of entanglement held against chaos; a lasting constellation of knowledge), implications for machines and ethics, open questions |
| [Explore](https://sonoransun.github.io/ephemeralsentience/explore/) | Reading paths by depth, time, background and question; the main line (thirteen pages that carry the argument); experiments to run with the toy models; trails through the sources; questions for discussion |
| [Appendix](https://sonoransun.github.io/ephemeralsentience/appendix/) | Methodology, toy models, objections and replies, status and future evaluation, glossary, references |

## Methodology and approach

The site was produced on 30 November 2026 in one working session with an AI coding agent (Claude Code), at the direction of the repository's owner; a second session on 4 December 2026 revised its presentation (step 11), a third on 6 December 2026 added one newly published experiment (step 12), later that day five pages were added at the owner's request (step 13), and on 19 December 2026 the site was reviewed and given its three reading depths (step 14). An orchestrating model (Claude Fable 5.2) wrote the plan and the checking tools and coordinated subagents that did the research, model building, drafting and review in parallel. Part-way through, at the owner's request, the subagents were switched to Claude Opus 5.5, and for the final wrap-up (step 10) the whole session was switched to Claude Sonnet 5.5. The full account, including what went wrong, is on the [Methodology page](https://sonoransun.github.io/ephemeralsentience/appendix/methodology.html). In outline:

1. **Read the question.** The seed sentence was taken apart word by word and each ambiguous word given several precise readings.
2. **Write a shared plan.** One document fixed the vocabulary, a ladder of regimes, a table of 22 physics results, five status labels, a page map and the writing rules, so that pages written in parallel would read as one work (`research/plan/SPINE.md`).
3. **List candidate sources from memory, then verify every one.** About 730 candidate references in 28 topic clusters were written from the model's memory and labeled unverified; a further cluster searched for recent work. A research agent per cluster checked each bibliographic field against an authoritative record (Crossref, arXiv, Europe PMC, PubMed, publishers, library catalogs), checked each attributed claim against the abstract or full text where one could be read, and added critiques, replications and recent work. The record now holds 1,929 sources, of which 1,886 are usable (76 were added in steps 12 and 13).
4. **Correct the plan.** Verification found the bibliographic details mostly right and the attributed claims often wrong or too strong. About 76 corrections were made to the plan before any page was drafted (`research/plan/SPINE_ADDENDUM.md`).
5. **Audit independently.** Each dossier was given to a second agent, who audited it by a different route. One audit was stopped (see Status below), so 28 of 29 dossiers were audited, and every audit changed entries (`research/plan/AUDIT_CHANGES.md`). The audits ran alongside the first drafting of the pages, and their changes reached the pages through the review in step 7.
6. **Build and review toy models.** Each of the twelve models was written by one agent to a specification and reviewed by another, which re-derived the physics, mutation-tested the self-checks and cross-checked the headline numbers.
7. **Draft, then review each content page independently.** Each content page was drafted from the plan and the dossiers, citing only verified sources, then reviewed by a different agent against the audited dossiers, with two exceptions (step 10). Reviewers changed between a fifth and two thirds of the citations on the pages they reviewed.
8. **Reconcile and review across pages.** Reviewers' notes on inconsistencies between pages were applied page by page. The synthesis pages were then written and reviewed. Six read-only reviewers then read across the site by subject and reported 91 findings. Per-page editors weighed each against the record, applied most in whole or in part, and declined the rest with reasons.
9. **Check mechanically.** Every link, anchor and citation key is checked by script, and the site was test-built with the versions of Jekyll (3.10.0) and kramdown (2.4.0) that GitHub Pages uses and the pinned version of the Just the Docs theme (0.12.0). These checks catch broken structure, not wrong claims.
10. **Wrap up.** The notes that review had left open (134 from the page reviewers and 87 from the final editing stages) were triaged, the last matching edits were checked by a further reader, and the page *Status and future evaluation* was written and independently reviewed. Two pages that earlier stages could not finish or review carry notices.

11. **Revise the presentation (4 December 2026).** A later session, directed by Claude Fable 5.2 with three helper agents on the same model, added the site's visual design, 19 figures, worked examples, an "Explore further" section on each content page and the four-page Explore part. No source was added, and on the content pages no existing sentence, number, label or citation was changed. The additions were checked by the directing model and mechanically, and were not independently reviewed.
12. **Add a new experiment (6 December 2026).** At the owner's request the same model reviewed an article published two days earlier, on entangled spins at a defect in a room-temperature layered crystal, and worked it into the physics pages with six sources that frame it. The article's main text is behind a paywall and was not read; its abstract, supplementary information, source data and preprint were. The five new records were checked once, a few existing sentences were adjusted to fit, and the new text was not independently reviewed.
13. **Add five pages (6 December 2026).** The owner then put five further requests to the site, and each became a page: two hypotheses about what entanglement might hold (a particular pattern kept against chaos; a lasting store of knowledge to which experience is tied), a quantified account of what the Sun supplies, and the concepts of two books of 1979, *Gödel, Escher, Bach* and *The Dancing Wu Li Masters*. The directing model wrote one page; four helper agents on the same model wrote the others in parallel, each confined to one page and one research file, and the directing model read every page against its record. The 67 new sources were checked once. Neither book could be read through; both are quoted from short fragments returned by a public full-text search of library scans. The pages were not independently reviewed.

14. **Review the site, then add reading depths (19 December 2026).** The owner asked for the site to be reviewed with a critical eye and for its appearance, its narrative and its graduated technical specificity per audience to be improved. Twenty-two independent readers, helper agents of the directing model (Claude Fable 5.2), reviewed it first: eleven read every page in full; four followed the site's own routes as a general reader, a physicist, a philosopher of mind and a clinician-scientist; one edited the narrative; one collected the site's own plain wordings; two judged the rendered pages and the figures; three proposed designs for graduated depth. A second reader checked every defect they reported against the files. The pass then added a plain-words layer (an "In plain words" box on 43 pages, a one-line gist on each of 44 sections marked as technical detail, and a plain first line on 17 glossary entries), a page that tells the whole argument in plain words, a rebuilt home page, rewritten part pages, a marked main line of thirteen pages, a close to the argument, and a revised design. Each new sentence was written to a brief, traced to the words of the page it restates, and tested by a second agent. On the content pages no reviewed sentence, number, label or citation was changed; the framing around them (notes that open each page, worked examples, figure captions and descriptions, "Explore further" lists) was corrected where the review found it wrong or unclear, and the status page counts those lines. When the owner's usage limit for Claude Fable 5.2 was reached part-way through, the session and every helper agent started after that ran on Claude Opus 5.5. A final critic's read led to a decoder of the site's codes and conventions at the end of the glossary (with three more entries), stacked drawings of four figures for phones, a list of the worked examples and short answers on the Explore page, the six requirements on the Evidence part page, and boxes reworked on 19 pages so that those on the main line read in sequence; each was checked by a second agent. Nobody outside the process has read the additions.

Every principal claim on a content page carries one of five labels, and each content page ends with a table of its main claims (the incomplete anesthesia page has no such table): **Established**, **Supported**, **Contested**, **Speculative** or **Project inference**. The last marks the site's own reasoning, which readers should check before relying on it.

## Status and future evaluation

[Status and future evaluation](https://sonoransun.github.io/ephemeralsentience/appendix/status.html) records what is provisional, what review left open, what the record cannot establish, and what is left for future evaluation; the item-level lists are in `research/open-items/`. In short:

- **Two pages are provisional**, and both open with a notice. [What anesthesia shows](https://sonoransun.github.io/ephemeralsentience/evidence/anesthesia.html) (the molecular action of anesthetics) stops part-way. [Isotopes, spins and radical pairs](https://sonoransun.github.io/ephemeralsentience/evidence/isotopes-and-spins.html) was drafted in full but not independently reviewed, and reviewers of neighboring pages left notes for it that have not been applied (see "Held back" in `research/plan/CROSS_PAGE.md`). The model's safety filter for biology-related content stopped the work on both, and it was not redone by other means. The brain-wide evidence from anesthesia is complete on its own page, [The brain under anesthesia](https://sonoransun.github.io/ephemeralsentience/evidence/anesthesia-brain.html).
- **One dossier was not audited**: `research/dossiers/C25.md`, on anesthetic mechanisms, for the same reason. Of the 883 cited sources, 29 come only from it and were verified once; 27 of the 29 are cited on the two provisional pages. A further 72 come only from `research/dossiers/C30.md` to `C35.md`, the sources added on 6 December 2026, which were also verified once.
- **Review left about 120 items open**, mostly source checks that need a reader with library access (quotations compared with the typeset text, abstract-level sources read in full), page lengths above plan, eleven places where pages or dossiers still disagree, and a few labels and conventions that await an owner's decision.
- **Where to look first.** 65 of the 260 rows in the claims tables are labeled Project inference, the site's own reasoning. `python3 tools/claims_register.py --status "Project inference"` lists them for an outside reviewer.
- **Web search ran out part-way through the research.** After that, the search for critiques and recent work relied on citation databases, so it is incomplete in places. Each dossier says where.
- **Many sources were read at abstract level only**, because full texts were paywalled or blocked. Each dossier records which, and 121 claims attributed to 111 cited sources were left unchecked because too little of the source could be read.
- **The presentation pass was not independently reviewed.** The worked examples, figures, "Explore further" sections and Explore pages added on 4 December 2026 were checked by the model that directed the pass and by the mechanical checks only. The status page says what to check and lists a few inconsistencies in the earlier text that the pass noticed and left alone.
- **The addition of 6 December 2026 was not independently reviewed**, and the article it reports was read without its main text. The site says that what the public material certifies is the entanglement of the polarized part of a two-spin state; that reading is the site's own and should be compared with the article by a reader who has access.
- **The five pages added on 6 December 2026 were not independently reviewed.** Two of them examine hypotheses put to the site by its owner, and their verdicts are the site's own reasoning. Two present books that were not read through. The status page says what was read and what to check.
- **The plain-words layer was checked by agents, not by a reader outside the process.** It is the least reviewed text on each page and the first that most readers meet. `python3 tools/depth_register.py --text` prints all of it; `research/plain-layer/trace.json` gives, for each sentence, the words of the page it restates. The same holds for the page In plain words, the rebuilt home page, the rewritten part pages and the new glossary entries.
- **The review of 19 December 2026 confirmed defects in the reviewed text that the pass did not edit.** They are listed, with the passage and the evidence, in `research/open-items/review-2026-12-19.md` and summarized on the status page. The review upheld 345 such defects in whole or in part; eight were judged serious, and the status page names them.
- **No new experiments and no peer review.** The site organizes published work and its own reasoning. Nobody outside this process has reviewed it.
- **Left for the owner.** The defects recorded in the reviewed text, the items the status page lists for an owner's decision, and whether to have the plain-words layer read by someone outside the process. Each page's footer links to the repository, using the address GitHub Pages supplies at build time, so that readers can report errors there.

## Publishing with GitHub Pages

The site is published at <https://sonoransun.github.io/ephemeralsentience/> from the `/docs` folder of the repository. To publish your own copy:

1. Push this repository to GitHub.
2. In the repository's **Settings → Pages**, choose **Deploy from a branch**, branch `main`, folder `/docs`.
3. In `docs/_config.yml`, change `url` and `baseurl` to your own address (`https://<owner>.github.io` and `/<repository>`).

Each page's address is its path under `docs/` with `.md` replaced by `.html`, for example `docs/synthesis/verdict.md` is `synthesis/verdict.html`; each part's index page is the folder, for example `synthesis/`.

### Color scheme

The site has a dark and a light color scheme of its own, layered on the Just the Docs theme, and serves both. The main stylesheet is compiled with the dark one (`color_scheme: ephemeral` in `docs/_config.yml`, defined in `docs/_sass/color_schemes/ephemeral.scss`). The light one (`ephemeral-light.scss`) is compiled into a second stylesheet, which `docs/_includes/head_custom.html` links so that it applies when the reader's device asks for light, and always in print; this needs no script. A switch in the page header (Auto, Light, Dark) lets a reader choose, and the choice is remembered in that browser. Each figure is one file holding both sets of colors and follows the page. To open dark on every device whatever it asks for, set `color_scheme_follows_device: false` in `docs/_config.yml`; the switch remains.

The site's own styles are in `docs/_sass/custom/custom.scss`, written for the version of Sass that GitHub Pages runs. The reading aids in `docs/assets/js/ephemeral.js` (status labels, the "On this page" rail, previews of citations and glossary terms on hover or tap, figure zoom and each figure's description as text, a way past sections marked as technical detail, a count of each page's claims by label, the color scheme switch) are optional: every page reads correctly and completely without them, and nothing is ever hidden or folded.

### Preview locally

With Ruby and Bundler installed:

```
tools/preview.sh          # serve at http://localhost:4000
tools/preview.sh build    # build once into docs/_site
```

The script installs the gems into `docs/vendor/` on first run (not tracked by git) and needs a network connection to fetch the theme. `docs/Gemfile` pins the component versions GitHub Pages uses one by one, because the `github-pages` gem itself does not install on Ruby 4. `docs/_config.local.yml` overrides `url` and `baseurl` for the preview only.

## Checking and rebuilding

```
python3 tools/check_docs.py           # links, anchors, citations, build-breaking syntax, the plain-words layer's rules
python3 models/run_all.py             # run all twelve models and their 240 checks
python3 tools/make_figures.py         # redraw the 31 figures (35 drawings: four also have a stacked one for phones), each for both color schemes (--theme dark or light for one; --out DIR to write elsewhere)
python3 tools/build_references.py audit   # report cited sources missing from the dossiers or not verified, and the second-check counts (changes nothing)
python3 tools/build_references.py build   # rebuild docs/appendix/references.md from research/dossiers
python3 tools/reading_order.py        # rewrite the line at the foot of every page: Previous, Next, the main line
python3 tools/claims_register.py      # counts of claims by page and status label (--status, --page, --json)
python3 tools/depth_register.py       # the plain-words layer by page (--text for the words, --check-trace, --strip DIR)
python3 tools/bell_matrices.py        # recompute the overlaps and thresholds quoted for the 2026 boron nitride experiment
```

All of these need only Python 3 and its standard library (they were run with Python 3.15). Run the checker after any edit: it currently reports no errors and two expected warnings, one for each provisional page.

To confirm that the plain-words layer changed nothing that was reviewed, strip it and compare with a copy of `docs/` from before 19 December 2026 (the commit before that date): `python3 tools/depth_register.py --strip /tmp/stripped`, then `diff -r` the two trees. What remains is the framing this pass rewrote or corrected (the home page, the part pages, the Explore pages, and on content pages some notes, worked examples, figure captions and "Explore further" lists) and the line at the foot of each page.

## A note on authorship

The site was drafted and reviewed by AI systems (Claude models, made by Anthropic) and not by its human owner, who set the question and its scope. The systems that produced it run on classical hardware, which is one of the kinds of system the question is about. Nothing here is testimony about whether such systems have experience.

To report an error, open an issue with the page, the sentence and the source that contradicts it.
