---
title: Methodology
parent: Appendix
nav_order: 1
description: "How this site was made and checked with AI agents, what went wrong, what the process guarantees and what it does not, and how to report an error."
---

# Methodology
{: .no_toc }

> **In plain words**
>
> How far can a reader trust this site, produced by AI agents at the direction of its owner? Each claim the site attributes to a source was checked against at least the source's own summary by one agent and re-checked by another, with exceptions. The process cannot guarantee that the sources themselves are right, that nothing relevant was missed, or that the site's own reasoning is sound. Nobody outside the process has reviewed the site. This site labels its own reasoning, which no published author stands behind, so that readers can check it before relying on it.
{: .plain }

This site was first produced by AI agents in a single working session on 30 November 2026, at the direction of the repository's owner, and has been added to four times since. This page says how it was made and checked, what went wrong, and what the process does and does not guarantee, so that a skeptical reader can decide how far to trust it. A second, shorter session on 4 December 2026 revised the site's presentation and added the Explore part; it is described under [The presentation pass](#the-presentation-pass). A third, brief session on 6 December 2026 added one newly published experiment and the earlier work that frames it; it is described under [The addition of 6 December 2026](#the-addition-of-6-december-2026). Later that day five pages were added at the owner's request, as described under [Five pages added on 6 December 2026](#five-pages-added-on-6-december-2026). A later session, on 19 December 2026, had the site reviewed by independent agents and then gave it three depths of reading; it is described under [The review and reading depths of 19 December 2026](#the-review-and-reading-depths-of-19-december-2026).

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## Who made the site

The work was done with an AI coding agent, Claude Code, made by Anthropic. One orchestrating model, Claude Fable 5.2, read the question, wrote the shared plan, the checking tools, the first figures and the landing pages, and coordinated everything else. Research, model building, drafting and review were done by separate agents working in parallel, each with a written brief and, beyond the shared plan, only the materials that brief named.

Part-way through, at the owner's request, all of these agents were switched from Claude Fable 5.2 to Claude Opus 5.5. The research for 23 of the 29 literature clusters (the topics into which the sources were sorted) and the first nine toy models were produced under the first model. Everything after that, up to the wrap-up, was produced under the second: six research clusters, three toy models, all model reviews, all audits, all page drafting and all page reviews. At the owner's request the model was switched once more for the wrap-up, to Claude Sonnet 5.5, and the wrap-up agents ran on it. The wrap-up covered the review of what earlier stages had left open, the page [Status and future evaluation](status.md), the claims-register tool, and the edits that followed from them.

## How the question was read

The owner supplied the seed question:

> EphemeralSentience considers whether kinetic and linear only aspects can engender consciousness, in a way that quantum entanglement, and entangled ensembles alone may support.

The owner also supplied two "see also" sources (a Quanta Magazine column and the journal article by the biologist Michael Levin that it discusses; see [Patterns from beyond the physical](../beyond/platonic-ingression.md)) and three requests to widen the scope: non-physicalist views, including a force of consciousness and self-organization; entanglement from the early universe; and imaging, microtubule and anesthesia evidence.

The seed sentence was taken apart word by word, and each ambiguous word was given several precise readings: three for "kinetic", four for "linear" and two for "alone". The readings are set out on [Reading the seed question](../question/readings.md), arranged as a ladder on [A ladder of dynamical regimes](../question/regimes.md), and turned into competing positions on [Four families of answer](../question/answers.md).

## The shared plan

A written plan then fixed what every agent would share. It set the vocabulary, a ladder of seven dynamical regimes, a table of 22 physics results the argument relies on, five status labels, a taxonomy of six kinds of "beyond mechanism" view, and a statement of the hypothesis the site is named for, with six requirements any concrete version must meet (see [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md)). It also gave a page map with a brief for every page, and rules for writing and formatting.

The plan was a starting point, not an authority: where verification contradicted it, the plan was corrected (next section).

## How sources were verified and audited

**Candidates from memory.** About 730 candidate references in 28 topic clusters (a 29th, on recent work, began without a list) were first written from the orchestrating model's memory, each with the specific claim the site wanted to attribute to it. They were labeled as unverified and likely to contain errors.

**Verification.** One research agent per cluster then checked every bibliographic field against an authoritative record: Crossref, arXiv, Europe PMC, PubMed, OpenAlex, publisher pages, library catalogs and the Stanford Encyclopedia of Philosophy. It checked each claim against the abstract or the full text, searched for critiques, replications and failed replications, and added sources the list lacked, including work published from 2023 to November 2026. Each agent wrote a dossier, a record for its cluster stating, for every source, how it was verified and exactly what it supports.

**What verification found.** The bibliographic details of the candidates were mostly right. The claims attached to them were often wrong or too strong. Three examples:

- The plan cited [Kim et al. 2002](references.md#kim2002) for the theorem that a beam splitter cannot entangle classical light. That paper proves it only for pure and for Gaussian inputs and conjectures the general case; the general proof is [Wang 2002](references.md#wang2002). The corrected statement is used on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md).
- A 2022 paper on the Gran Sasso radiation search had been listed as a response by the authors of Orch OR. Its authors are Derakhshani, Diósi, Laubenstein, Piscicchia and Curceanu, and it is a critique that calls Orch OR, on the simplest gravity-related collapse model, "highly implausible in all the cases analyzed" ([Derakhshani et al. 2022](references.md#derakhshani2022)). The replies to it, including Hameroff's, are on [Quantum theories of mind](../consciousness/quantum-mind.md).
- The plan stated that chemically prepared singlet states of nuclear spins can be entangled and can live for minutes to hours in warm liquids, citing the papers that measured hour-long lifetimes. Those lifetimes are for singlet order prepared from thermal polarization, which is not entangled, and the papers claim no entanglement. An entangled pair of nuclear spins in a room-temperature liquid has been made from parahydrogen, hydrogen enriched in its singlet form by cooling. See [Decoherence and ephemerality](../physics/ephemerality.md) and [MRI, PET and nuclear spins](../evidence/imaging.md).

Other corrections included a number that belonged to a preprint and not to the published paper, and a result described as measured that had been calculated. The plan was corrected in about 76 numbered items before any page was drafted.

**Independent audit.** Each dossier was then given to a second agent that had not written it, for audit. The auditor rebuilt the bibliographic records by a second route, located the supporting passage for each claim again, downgraded claims where the source said less, and added missing critiques. 28 of the 29 dossiers were audited, and the audits changed entries in every dossier they covered. The audits ran at the same time as the first drafting of the pages and finished shortly after it, so the audit changes reached the pages through the page review described below. Audits begun under the first model were stopped before any returned a result, and all 28 were run under the second.

**The size of the record.** The dossiers hold 1,929 distinct sources: 1,842 verified, 44 corrected, 42 that could not be fully verified and are not cited, and 1 not found. Only verified or corrected sources may be cited. The pages cite 887 of the keys (the short names by which the record identifies its sources), which print as 883 entries in the [References](references.md) because four works carry two keys. Of the 887 keys, 29 come only from the one original dossier that was not audited (see below), and 72 come only from six later files, added on 6 December 2026 and checked once (see [the addition](#the-addition-of-6-december-2026) and [the five pages](#five-pages-added-on-6-december-2026) below). These figures include those additions; before them the record held 1,853 sources, of which the pages cited 802 keys. The dossiers, the plan and the list of corrections are kept in the repository's `research/` directory, and `tools/build_references.py` rebuilds the reference list from them.

## The toy models and how they were reviewed

Twelve short Python programs, described on [Toy models](toy-models.md), make the physics claims concrete. Each was written by one agent to a specification that included expected values derived by hand. Each was then reviewed by another agent, which re-derived the physics, ran mutation tests (deliberately breaking the code to confirm that the self-checks can fail), and cross-checked the headline numbers by an independent route.

The models run 240 self-checks between them. Reviewers found and fixed checks that were too weak to catch an error, and found errors in the specifications themselves, for example a truncation limit that could not meet its own tolerance.

## How pages were drafted and reviewed

**Drafting.** Each content page was drafted by a separate agent from the plan, the corrections and the dossiers. The instructions were to cite only verified sources, to say no more than the record supports, to state each view as its proponents would, and to label the site's own reasoning.

**Independent review.** Each drafted page, with two exceptions noted below, was then reviewed by another agent against the audited dossiers. The reviewer looked up every citation again, traced numbers and quotations to their sources, re-derived the physics and the logic, and checked fairness, scope and readability. Reviewers edited the pages directly. They changed between a fifth and two thirds of the citations on the pages they reviewed, and corrected errors of substance.

**Reconciliation and global review.** Reviewers' notes on inconsistencies between pages were collected and applied page by page. The synthesis pages were then written from the reviewed pages and reviewed in turn. A final read-only review looked across the whole site by subject: physics, philosophy and consciousness science, the beyond-mechanism pages, the evidence pages, the synthesis and landing pages, and a cold read by a newcomer. Its findings were weighed page by page against the record: most were applied, in whole or in part, and the rest were declined with reasons. Where a fix on one page had to be matched on the pages that summarize it, the orchestrating model made ten matching edits last. In the wrap-up one further reader checked them against the pages and the record: seven were right, one overstated phrase was corrected, and two were accurate but needed rewording elsewhere, which was then done. What the wrap-up and its own edits left open is on [Status and future evaluation](status.md).

## The status labels and what "Project inference" means

Every principal claim on a content page carries one of five labels, in bold, and each content page ends with a table of its main claims and their labels.

- **Established**: a textbook result or replicated finding with no serious dispute.
- **Supported**: good evidence or argument, with open issues that do not threaten the main point.
- **Contested**: credible experts disagree, or the evidence is mixed or unreplicated.
- **Speculative**: a proposal without direct evidence.
- **Project inference**: this project's own reasoning from the above, not found in the literature in this form.

The last label matters most for a skeptical reader. It marks where the site goes beyond its sources, with an argument, a comparison or arithmetic of its own. No published author stands behind such reasoning, so check it before relying on it. Two rows from the claims table of [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md) show the difference:

| Claim | Status | Basis |
|:--|:--|:--|
| Idealized elastic collisions of hard balls suffice for universal computation, with errors roughly doubling at each collision | **Established** | [Fredkin and Toffoli 1982](references.md#fredkin1982), [Bennett 1982](references.md#bennett1982), [Zurek 1984](references.md#zurek1984) |
| The billiard-ball computer's logic comes from a nonlinear event, the collision of two balls, which is also where its errors grow | **Project inference** | Gate table in [Fredkin and Toffoli 1982](references.md#fredkin1982) read with [Bennett 1982](references.md#bennett1982) |

The first row reports what the sources say; the second is the site's reading of them. In running text the label appears in bold beside the sentence or paragraph it covers.

## The mechanical checks and how to rerun them

Three commands, run from the root of the repository, repeat the mechanical checks. Each needs only Python 3 and its standard library.

```
python3 tools/check_docs.py
python3 models/run_all.py
python3 tools/make_figures.py
```

A fourth, `python3 tools/bell_matrices.py`, recomputes the figures that one section quotes from an article's published matrices (see [The addition of 6 December 2026](#the-addition-of-6-december-2026)).

The first checks the pages: front matter (the settings at the head of each page file), every internal link and anchor, every citation key against the reference list, the required sections of each content page, and syntax that breaks the site build, such as a stray vertical bar outside a table or math written with single dollar signs. Adding `--strict` treats its warnings as errors.

The second runs all twelve toy models, each with its own self-checks, and reports pass or fail for each. The third redraws the 31 figures: fourteen charts from the output the models print with `--json`; five charts from values typed into the script from the pages and the research record (timescales, perturbational complexity, the Werner-state thresholds, the microtubule time gap and the power flows at Earth's surface); and twelve diagrams, whose wording is typed in beside a note of the page each one follows. The script's opening comment lists which figure is of which kind.

The site was also test-built with the versions of Jekyll (3.10.0) and kramdown (2.4.0) that GitHub Pages uses, and with the version of the Just the Docs theme (0.12.0) that the site's configuration pins. None of these checks can tell whether a sentence on a page is true; they catch broken structure, not wrong claims.

## The presentation pass

**What it was.** On 4 December 2026 the owner asked for the site's narrative, graphics, examples and appearance to be improved and for more ways to explore its subjects. A further session with the same coding agent did that work. One orchestrating model, Claude Fable 5.2, made the visual design and the figures and revised the home page, the part index pages, the Question, Physics and Synthesis pages and the appendix, and wrote the Explore part. Three helper agents running the same model, working in parallel from a written brief and one finished page as the pattern, revised the Consciousness, Beyond mechanism and Evidence pages.

**What it added.**

- A design of the site's own: typography, a color scheme matched to the figures, boxed worked examples, colored labels for the five status words, a rail showing the sections of the page, and previews of citations, glossary terms and toy models when the pointer rests on a link.
- Nineteen figures, making 26: charts drawn from the toy models, three charts of numbers already given on the pages, and eight diagrams that restate a page's argument as a picture.
- On each content page but the two provisional ones, a short note placing the page in the argument and a closing section, "Explore further", with things to run, questions, sources to start with and pages to go to next; and on all of those pages but four, one or two worked examples. The four are [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md); [Verdict](../synthesis/verdict.md); [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md); and [Implications for machines, transient observers and ethics](../synthesis/implications.md).
- A new part, [Explore](../explore/index.md), of four pages: reading paths, experiments with the toy models, trails through the sources, and questions for discussion. A summary table was added at the head of [Open questions](../synthesis/open-questions.md).

**What it did not change.** No source was added or removed: after the pass the pages cited the same 802 keys as before it, and the reference list was unchanged byte for byte. On the content pages every existing sentence, number, status label, citation and table was left as it was; comparing each page with the copy published before the pass shows lines added and none removed or altered. Three kinds of page are exceptions. The home page was rearranged: each of its seven findings is now given first in the shorter wording that the repository's README already used, with the original, fuller statement folded beneath it. The part index pages had their lists of pages reformatted. One sentence on the toy models page, about how figures are drawn, was rewritten. The two provisional pages received only a marker that styles their notices; nothing was added to their content.

**How the additions were checked.** A worked example uses only numbers already on its page, numbers printed by a toy model, or arithmetic shown in the example, and where it is the site's own reasoning it carries the Project inference label. Every suggested change to a model was run before it was written down, and the outcome described is the one observed. Each list of "Sources to start with" names only sources the page already cites and describes them in terms the page already uses. The orchestrating model read every addition made by the helper agents against the unrevised pages and recomputed their arithmetic. The mechanical checks pass, and the site was test-built with the same versions as before.

**What that leaves.** The additions were not independently reviewed. No second agent audited them against the research record as the original pages were audited, and nobody else read the orchestrating model's own additions. The notes that open each page, the questions, the reading paths and the trails are this site's own framing of its material. A diagram compresses a page into a few words for each box, so where a diagram and a page differ, the page governs. [Status and future evaluation](status.md) lists this pass among the things a reviewer should check.

## The addition of 6 December 2026

**What it was.** On 6 December 2026 the owner asked for a newly published experiment to be reviewed and its relevant findings worked into the site: [Gao et al. 2026](references.md#gao2026), in Nature Materials, published two days earlier, which reports Bell states of one electron spin and one nuclear spin at a defect in a layered crystal at room temperature. The orchestrating model of the presentation pass, Claude Fable 5.2, did the work alone, in one session.

**What was read.** The article's main text is behind a paywall and was not read. What was read is the publisher's page (abstract, figure titles, reference list and dates), the published supplementary information in the parts that bear on the entanglement, the published source data for all four figures, and the preprint in full ([Gao et al. 2025](references.md#gao2025)). A local file offered as a copy of the article proved to be a different paper, on single-photon emitters in another layered material; it reports no entanglement and is recorded but not cited. Five further sources were brought in to frame the new one; with the article's preprint they make the six that [Status and future evaluation](status.md) and the repository's README count. Two earlier experiments in diamond and a published comment on one of them were each checked against a bibliographic record and an abstract. Two experiments on ensembles of spin pairs were already in the audited record and had not been cited before.

**What it added.** On [Entanglement and entangled ensembles](../physics/entanglement.md), a section, "Two spins in a warm crystal", with one worked example, and a bullet under "In brief", the last sentence of "Where this leaves the question" and four entries under "Explore further"; on [Decoherence and ephemerality](../physics/ephemerality.md), a bullet under "In brief", two paragraphs, two table rows, two marks on the timescales chart, a sentence beneath the table and three entries under "Explore further", with the same rows and one sentence on [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md); a row in the table of entangling processes on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md), and two sentences on that row that close the paragraph beneath the table; one objection and its reply on [Objections and replies](objections.md); two [glossary](glossary.md) entries; one pair of sources on a trail and one suggested project on the page of model experiments; and three rows in the claims tables. One script was added, `tools/bell_matrices.py`, which recomputes from the article's published matrices the overlaps and thresholds that the new section quotes, and checks itself on states whose answers are known.

**What it changed.** Unlike the presentation pass, this addition altered a few existing sentences, each because a new row made the old wording inexact: the caption of the timescales chart on two pages; "the diamond experiment", now "the experiment with two diamonds"; "Three of the rows need a qualifier", now "Four"; the sentence at the head of the [References](references.md) that says which sources were checked once; and the counts on this page, on [Status and future evaluation](status.md) and in the repository's README.

**How it was checked.** Each statement attributed to the article is tied in the research record to the abstract, the supplementary information, the source data or the preprint, and what only the preprint says is cited to the preprint. The arithmetic in the worked example is shown in full, and the figures computed from the published matrices can be reproduced by running the script. The mechanical checks pass.

**What that leaves.** One model read the sources once and wrote the text; no second agent audited the five new records or read the additions. The article was two days old, so no replication or published critique of it could exist, and none was looked for. Above all, its main text was not read. The new section's reading, that what the public material certifies is the entanglement of the polarized part of the two-spin state, is this site's inference and is labeled as one; how the article itself relates its measured spin populations to the entanglement of the whole state is the first thing a reader with access should check. [Status and future evaluation](status.md#the-addition-of-6-december-2026) lists this among the work still to do.

## Five pages added on 6 December 2026

**What they are.** Later on 6 December 2026 the owner put five further requests to the site, and each became a page.

- [A lasting constellation of knowledge?](../synthesis/constellation.md) examines a hypothesis the owner proposed: that entanglement anchors or fuels experience in a long-preserved, integrated body of knowledge held in a structure of the universe not yet identified.
- [A thread held against chaos?](../synthesis/thread.md) examines a second: that entanglement in general yields the smooth classical world, while a particular set of entanglements, maintained against chaos, links nurtured experience to consciousness.
- [What the Sun supplies](../beyond/sun.md) answers a request to quantify the Sun's role as an entangled basis of complexity and self-organization.
- [Strange loops: Gödel, Escher, Bach](../consciousness/strange-loops.md) and [The dancing Wu Li masters](../beyond/wu-li.md) answer requests to bring the concepts of those two books of 1979 into the site.

**Who wrote them.** The orchestrating model, Claude Fable 5.2, wrote the constellation page. Four helper agents running the same model, each a copy of the session with everything it had learned, wrote the other four in parallel from a written brief. Each was confined to one page, one research file and one figure, and was barred from every shared file. The orchestrating model then read each page in full against its research file, recomputed the arithmetic of the page on the Sun, spot-checked numbers and quotations on the others, and did all the joining: figures, glossary, navigation, links from other pages, and the counts.

**How the sources were handled.** Each page drew first on the audited record. Where that was not enough, new sources were checked once against a bibliographic record and an abstract or open text, and entered in five new research files, `C31.md` to `C35.md`: 67 of them are cited. Two of the files also add claims, checked once, under four keys whose original entries were audited ([Hofstadter 2007](references.md#hofstadter2007), [Raatikainen 2013](references.md#raatikainen2013), [Chalmers 1995](references.md#chalmers1995) and [Zurek 2003](references.md#zurek2003)); those keys still count as audited in the figures above, though the added claims were not.

**The two books.** Neither *Gödel, Escher, Bach* nor *The Dancing Wu Li Masters* could be read through, and nor could the history from which the second page takes the book's origins. All three are quoted from short fragments returned by a public full-text search of library scans, with the publishers' descriptions and published reviews beside them. A fragment can lose its context, and each page says how its book was read. After review, the orchestrating model replaced a number of the quotations on both pages with paraphrase, to keep the amount quoted from each book small; the paraphrases follow the fragments recorded in the research files.

**What else changed.** Five figures were added, making 31: a chart of power flows at Earth's surface, drawn from published values, and four diagrams. Eight [glossary](glossary.md) entries were added. To fit the new pages in, the navigation order or the Previous and Next lines of eight existing pages changed; the notes that open [Quantum theories of mind](../consciousness/quantum-mind.md), [Entanglement from the beginning](../beyond/cosmic-entanglement.md) and [Implications for machines, transient observers and ethics](../synthesis/implications.md) were rewritten to follow from the page now before each; the closing sentence of [Self-organization to realization](../beyond/self-organization.md) was rewritten to point to the page now after it; and a sentence or a line pointing to a new page was added on about a dozen others, on the part index pages, on the home page and on the Explore pages.

**How they were checked.** The mechanical checks pass, every figure regenerates byte for byte from the script, and the site was test-built and its internal links crawled. On the two hypothesis pages, the reading of the owner's sentence into separate claims, and the verdict on each claim, are this site's own reasoning and carry the Project inference label where they go beyond a cited source.

**What that leaves.** No second agent audited the 67 new records, and no independent reader has reviewed the five pages; the model that directed the work is the only one that has read them all. Most of the new sources were read at abstract level. The two hypotheses are the owner's, and a page that finds one of them unsupported is not a refutation: on each, the status page lists what would change the assessment. [Status and future evaluation](status.md#five-pages-added-on-6-december-2026) lists these pages among the work still to do.

## The review and reading depths of 19 December 2026

**What it was.** On 19 December 2026 the owner asked for the site to be reviewed with a critical eye and for its appearance, its narrative and its graduated technical specificity per audience to be improved. A session with the same coding agent did the work. Claude Fable 5.2 directed the session at first, and the agents of the review described below, the agents that checked its findings and the first writers of the new text ran on it; when the owner's usage limit for that model was reached, the directing session and every helper agent started after that point ran on Claude Opus 5.5.

**The review.** Before anything was changed, twenty-two helper agents read the site independently. Eleven read every page but the reference list in full, part by part. Four followed the site's own routes as particular readers: a general reader, a physicist in quantum optics, a philosopher of mind and an anesthesiologist who studies consciousness. One reviewed the narrative as a whole, one collected the plain wordings the site already uses, two judged the rendered pages and the figures from screenshots, and three proposed designs for showing depth. Their reports are kept in the repository (`research/review-2026-12-19/`). They agreed on the main fault: every page was written at one level, that of an informed reader from another field, with specialist passages mixed in and unmarked, and nothing let a general reader in. Nineteen further agents then checked every defect the reports claimed against the files: 879 claims, which merge into 653 distinct items, of which 577 were upheld in whole or in part. The register is in the repository (`research/open-items/review-2026-12-19.md`).

**What it added.**

- **Three depths, marked the same way wherever they appear.** A box "In plain words" under the title of 43 pages; the page itself, unmarked; and 44 sections marked as technical detail, each under a one-line gist that says what the section shows, so that a reader can skip it and keep its result. Nothing is hidden or folded. Depth has no color of its own, so that it cannot be mistaken for the five status labels.
- **A page that tells the whole argument** in plain words, [In plain words](../in-plain-words.md), of about 1,950 words.
- **New framing.** A rebuilt home page that answers the question on its first screen; the six part pages, which now each open in plain words and close with what the whole part establishes; a close to the argument on [Open questions](../synthesis/open-questions.md); and a main line of thirteen pages, marked in the navigation, at the foot of every page up to its last stop and on the [Explore](../explore/index.md) page.
- **The glossary.** A plain first line on 17 entries whose opening a general reader could not follow, 22 new entries for words the pages use that the glossary did not define (among them classical, superposition, qubit, Hamiltonian and the seed question itself), a list of where to start, and a closing section, [Codes and conventions](glossary.md#codes-and-conventions), that decodes the short codes the pages use (the senses of "kinetic" and "linear", the rungs of the ladder, the families of answer, the six requirements and the twelve toy models) and states the conventions behind the models' numbers. In running text the script links each code to it.
- **Design.** A larger reading type on a shorter line on wide screens; no shrinking of type on phones; calmer page openings, with "In brief" and the note on the thread of the argument held by rules instead of boxes; citations, glossary terms and toy-model links set in the color of the text, so that a colored link means somewhere to go; tables set as text, with headings no longer forced into capitals (which had turned symbols such as r into R); the light color scheme served to readers whose device asks for light and to every printed page, with a switch in the page header; a count of each page's claims by status label on the "In brief" line, made from its own table; the Project inference label set in the color of the text with a dashed edge, so that the site's amber accent no longer doubles as a status; previews of citations and terms on a touch screen; and each figure's description offered as text.
- **Figures.** Each figure is now one file holding both color schemes. The figure that opens the home page was redrawn to name one cycle of entanglement made, lost and made again. It, the argument map, the six requirements and the unity argument each have a second, stacked drawing for phones, where the wide one would have to scroll, and the argument map now carries the same qualifications as the text beside it.

**What it did not change.** No source was added or removed: the pages cite the same 887 keys as before. On the content pages no reviewed sentence, number, status label or citation was changed: a script compares every page with its copy from before the session, sorts each changed line by the block it belonged to, and finds none in reviewed text. The framing around the reviewed text was revised where the review found it wrong or unclear: the home page, the six part pages and the Explore index were rewritten, and on other pages lines of framing were corrected, most of them in the notes that open each page, worked examples, figure captions and descriptions, and "Explore further" lists. The same script counts those lines by kind. The defects that the review upheld in reviewed text, in whole or in part (345 of them, eight judged serious), were recorded for the owner and not edited. [Status and future evaluation](status.md#the-review-of-19-december-2026) gives the count of changed lines and lists the serious defects.

**How the additions were checked.** Every new sentence of the plain-words layer was written to a brief that fixes what it may say, how the conditions and hedges of its source must carry over, how firmness is worded from the claims table, and which words it may use (`research/plan/DEPTH_BRIEF.md`). Each was traced to the exact words of the page it restates (`research/plain-layer/trace.json`), and a second agent tried to fault every sentence against the page and repaired what it found. The new framing pages and glossary entries were checked the same way against the pages they summarize, the page In plain words by three readers who each took a third of it, and the home page twice. A last agent then read the whole result as a critic. In answer, the boxes on 19 pages were reworked so that the thirteen on the main line read in sequence rather than as one template, short answers were put before the links under the Explore page's questions, the six requirements were set out on the Evidence part page, and the worked examples were listed on the Explore page; a second agent again checked each new or changed sentence. `python3 tools/check_docs.py` enforces the layer's rules (no links, no status label in bold, no codes, no number that is not elsewhere on its page), and `python3 tools/depth_register.py --check-trace` confirms that the trace still matches the pages; the site was built with the versions GitHub Pages uses and its pages looked at on a wide screen and a phone, in both color schemes and in print.

**What that leaves.** All of this was checked by agents of the same process, and nobody outside it has read it. The plain-words layer is the least reviewed text on each page and the first that most readers meet; where a box and its page differ, the page governs. `python3 tools/depth_register.py --text` prints the whole layer for a reader who wants to check it.

## What went wrong and what was limited

- **Web search ran out.** The session's allowance for web search was used up part-way through the research. After that, finding critiques and recent work relied on citation databases and publisher records. Searches for replies and failed replications are therefore incomplete, and each dossier says where.
- **Many sources were read at abstract level only**, because their full texts were paywalled or blocked to automated access. Each dossier records which. Page numbers for some books and older papers could not be checked against a physical copy.
- **A safety filter stopped three tasks.** After the switch of model, the second model's safeguards for biology-related content stopped the completeness pass and the audit of the dossier on the molecular mechanisms of anesthetics, so that dossier is the one not audited. They stopped the drafting of the page on those mechanisms part-way through, so [What anesthesia shows](../evidence/anesthesia.md) is incomplete and says so. They stopped the session that drafted [Isotopes, spins and radical pairs](../evidence/isotopes-and-spins.md) just after the page was written, so that page was not independently reviewed. The work was not redone by other means. The brain-wide evidence from anesthesia was written as its own page, [The brain under anesthesia](../evidence/anesthesia-brain.md), from a different dossier that was audited.
- **Two digests of the owner's "see also" sources were made by an automated page reader**, which limited the length of direct quotations. Quotations from Levin's paper on this site come from that digest and from the dossier that re-checked it.
- **The status labels are judgments.** Drafting agents assigned them under written definitions, and reviewers checked them, but another careful reader could place some claims one step higher or lower.
- **No new experiments, and no peer review.** The site reports and organizes published work and its own reasoning. Nobody outside this process has reviewed it.
- **The system that produced the site is an AI system running on classical hardware**, one of the kinds of system the question is about. Nothing on the site is testimony about that system's experience. What the theories say about such systems is on [Implications for machines, transient observers and ethics](../synthesis/implications.md).

## What the process can and cannot guarantee

It can guarantee that every cited source exists as described in an authoritative record, and that each claim attributed to a source was checked against at least the abstract by one agent and re-checked by another. There are three kinds of exception: the 101 cited sources that were checked once, 29 of them only in the unaudited dossier on the molecular mechanisms of anesthetics and 72 added on 6 December 2026; the audited sources whose audit notes record a quotation or passage that was not re-verified (44 of 786); and the 111 cited sources with at least one claim that the dossiers tag unchecked because too little of the source could be read (121 claims in all). `python3 tools/build_references.py audit` prints the last two counts. Two of the original pages were also not independently reviewed, the incomplete page on anesthesia and the page on isotopes, spins and radical pairs, and nothing added since the first session has been: the presentation pass, the addition of 6 December 2026 and the five pages that followed it. [Status and future evaluation](status.md) lists each.

It cannot guarantee that the sources themselves are right, that nothing relevant was missed, or that the site's own inferences are sound. The inferences are labeled **Project inference** so that readers can check them, and the [Objections and replies](objections.md) page sets out the strongest challenges to the site's conclusions, including challenges to its method.

## How to report an error

To report a mistake, such as a source that does not say what a page attributes to it, a wrong number or a view stated unfairly, open an issue on the repository that hosts this site (on the published site, the footer of every page links to it). Name the page, quote the sentence, and if you can, say which source or argument shows it to be wrong.

---

Previous: [Appendix](index.md) · Next: [Toy models](toy-models.md)
