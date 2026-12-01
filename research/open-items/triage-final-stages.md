# Triage of the final editing notes

Prepared 30 November 2026 from `wrapup/raw_deferred_final.md` (87 notes). Each note was checked against the page it concerns as the page stands now, after the ten late edits in `wrapup/late_edits.md`. No page was edited. `docs/evidence/anesthesia.md`, `docs/evidence/isotopes-and-spins.md`, `research/dossiers/C25.md` and the C25 digest were not opened.

How to read this file. "Note N" is the Nth bullet of `raw_deferred_final.md`, counting from the top (1 to 87). Line numbers are those of the pages today. Word counts come from `python3 tools/check_docs.py --json`, run on the same day and saved as `wrapup/out/check_docs_final.json`. A decision is one of: closed; open source-check; open editorial; open structural; held.

## Result

- 87 notes read. 12 set aside as checker output or counts (listed at the end). 12 length-against-brief notes merged into one entry per page (6 entries). 63 other substantive notes. That makes 69 items examined.
- Closed: 40. Open: 24 (7 structural, 8 source-check, 9 editorial, of which 6 are the length entries). Held: 5.
- Open items fall into 6 themes. Held items are not themes; they close only with the held work.
- All ten late edits are on the pages as described. Where a note turned on one of them, the page text was compared with the research record (Anwar et al. 2004 and Medawar 1961 entries); no further independent check of the late edits was made.

## Themes

| # | Theme | Kind | Open | Pages | What closes it |
|:--|:--|:--|--:|:--|:--|
| 1 | Length against the briefs | editorial | 6 | methodology, objections, ephemeral-sentience, implications, open-questions, verdict | An owner decision per page: cut to the brief, or restate the target. Every page is longer now than when its writer flagged it |
| 2 | Wording or numbers changed on one page and not on its neighbors | structural | 5 | index, beyond/index, verdict, ephemeral-sentience, question/answers, open-questions, create-carry-dilute, toy-models | One matching edit on each listed line (about a dozen lines), then rerun `check_docs.py` |
| 3 | Process record the pages cannot yet state | other | 3 | methodology, README, research/plan/PROCESS_FACTS | Three facts only the owner or the session log can give: the wrap-up model switch, the true order of audit and drafting, the repository address |
| 4 | Texts nobody read, or read once | source-check | 7 | implications, function-or-substrate, consciousness-as-fundamental, objections | Someone reads the named texts; each page then lifts its hedge or keeps it |
| 5 | Status labels that disagree with the page's own text | editorial | 2 | implications, open-questions | Choose the label for two sentences |
| 6 | Identical author-year labels for different works | editorial | 1 | 11 label groups, 9 pages | An owner decision: a/b suffixes in printed labels, or keep tags in the sentence |

## Open items by theme

### 1. Length against the briefs (editorial, 6)

Targets are from `research/plan/SPINE_WAVE2.md`; `research/plan/SPINE.md` line 180 says targets are for the body excluding the claims table, so the like-for-like column subtracts it. The writers and editors kept every item the briefs require and made light cuts only. All six pages are longer now than in the writers' notes; the edits in between added qualifiers.

| Page | Brief target | Words now (checker, whole page) | Body without claims table | Over target, like for like | Last figures in the notes |
|:--|--:|--:|--:|--:|:--|
| `docs/appendix/methodology.md` | about 1,800 | 2,351 | 2,351 (no claims table) | +31% | 2,255 (checker); about 2,330 |
| `docs/appendix/objections.md` | about 2,900 | 3,539 | 3,539 (no claims table) | +22% | about 3,500; about 3,530 prose |
| `docs/synthesis/ephemeral-sentience.md` | about 2,400 | 4,425 | about 4,185 | +74% | 4,141 with tables, about 3,070 prose; about 3,160 prose, about 4,500 with tables |
| `docs/synthesis/implications.md` | about 2,500 | 3,876 | about 3,578 | +43% | about 3,400; about 3,530 |
| `docs/synthesis/open-questions.md` | about 1,400 | 1,836 | 1,836 (no claims table) | +31% | about 1,450 prose, 1,627 raw; 1,809 (before the twelfth question was added) |
| `docs/synthesis/verdict.md` | about 2,600 | 3,771 | about 3,404 | +31% | 3,090, about 2,400 prose; about 3,280, about 2,700 prose |

- `docs/appendix/methodology.md` · editorial · Notes 34, 50 · 2,351 words against about 1,800. The "went wrong or were limited" list has to be given in full, and the page carries a section ("Who made the site", line 19) that the brief does not list. Closes with: cut, or accept and restate the target.
- `docs/appendix/objections.md` · editorial · Notes 36, 58 · 3,539 against about 2,900. Seventeen objections average about 200 words each; further cuts would drop critic names or concessions. Closes with: owner decision.
- `docs/synthesis/ephemeral-sentience.md` · editorial · Notes 38, 64 · 4,425 against about 2,400. About 850 words are in tables, among them the timescales table (18 data rows; the notes call it 19-row) repeated from `physics/ephemerality.md`, which the models addendum requires under the figure. Closes with: owner decision, possibly dropping the repeated table (which would also end the two-copies problem in Note 65).
- `docs/synthesis/implications.md` · editorial · Notes 40, 71 · 3,876 against about 2,500. The machines table, five ethics frameworks with critics, the Boltzmann resolutions and the developer-policy note are all required by the brief. Closes with: owner decision on scope.
- `docs/synthesis/open-questions.md` · editorial · Notes 44, 80 · 1,836 against about 1,400. The twelfth question, which the shared list requires, added about 150 words (Note 44). Closes with: owner decision.
- `docs/synthesis/verdict.md` · editorial · Notes 47, 84 · 3,771 against about 2,600. About 560 words are in the two tables the brief requires. Closes with: owner decision.

### 2. Wording or numbers changed on one page and not on its neighbors (structural, 5)

- `docs/index.md:21`, `docs/beyond/index.md:18`, `docs/synthesis/verdict.md:84` · structural · Note 4 · All three still say a force on ordinary matter is bounded "loosely at molecular ranges". `docs/beyond/consciousness-as-force.md` (lines 17, 146, 162) now says "in laboratory tests" and adds that a model-dependent astrophysical bound is much tighter for forces on nucleons. The page's arithmetic checks: (5 x 10^-14)^2 / (4 pi x 5.9 x 10^-39) is about 3 x 10^10, about 19 orders of magnitude tighter than the 10^30 bound at 1 nm. Closes with: add "in laboratory tests" on the three lines.
- `docs/synthesis/verdict.md:11`, `docs/synthesis/ephemeral-sentience.md:32`, `docs/question/answers.md:17` and `:119`, `docs/synthesis/open-questions.md:39` · structural · Note 11 · The three-way framing (substrate, how finely computations are told apart, speed) is now on `docs/index.md`, `docs/consciousness/index.md`, `docs/consciousness/quantum-mind.md`, `docs/consciousness/function-or-substrate.md` and the In brief, Necessity and claims row of `verdict.md`. These five lines still give one or two options ("a claim about substrate", "what a mind is made of rather than what it computes", "substrate or speed", "only if a substrate view is true or speed is what matters"). Closes with: the same three-way wording on each line.
- `docs/synthesis/ephemeral-sentience.md:45` and `docs/physics/create-carry-dilute.md:112` · structural · Note 22 · The caption under the timescales figure still reads "Hydrogen's para fraction is entangled spin order only while it stays above one half"; `physics/ephemerality.md:107` now carries the qualifiers (singlet plus noise, triplets equally populated, this site's reading, no entanglement lifetime measured). `create-carry-dilute.md:112` still says "The entanglement is diluted, not destroyed", the wording finding 3 concerned and the editor left unchanged. Closes with: copy the corrected caption; decide the wording of line 112.
- `docs/synthesis/ephemeral-sentience.md:47-66` and `docs/physics/ephemerality.md` · structural · Note 65 · The timescales table (18 data rows) now matches on the two pages row for row (checked), but nothing keeps the copies in step; the caption is the one place they differ (Note 22). Closes with: the caption fix, or a single copy.
- `docs/appendix/toy-models.md:174-175` · structural · Note 66 · Lists the m05 renewal rows for 2 and 20 death times only; `synthesis/ephemeral-sentience.md:122-126` prints five rows (0.5, 1, 2, 5, 20). The values reproduce exactly from `python3 models/m05_ephemeral_entanglement.py --json` (0.3086, 0.1842, 0.0921, 0.0368, 0.00921; keys `mean_concurrence_at_T_<n>_td`), so the numbers are sound but three of them are traceable only by running the model. Closes with: add the three rows to the m05 table.

### 3. Process record the pages cannot yet state (other, 3)

- `docs/appendix/methodology.md:21-23`, `research/plan/PROCESS_FACTS.md` ("Who and when") · structural · Note 51 · The section records one model switch (Claude Fable 5.2 to Claude Opus 5.5). The owner has since switched to Sonnet 5.5 for the wrap-up (the owner's request relayed with this task), and neither document says so. Closes with: one sentence in each, once the owner says what the wrap-up covers.
- `docs/appendix/methodology.md`, `README.md` (steps 5 to 7), `research/plan/PROCESS_FACTS.md` (steps 5 and 8), `research/plan/AUDIT_CHANGES.md:3` · source-check · Note 52 · The documents disagree on whether the independent audit came before or after the pages were drafted. README and PROCESS_FACTS list the audit first. AUDIT_CHANGES says "Each dossier was audited after the pages were drafted". The methodology page implies no order. File times in the scratchpad show audit work from about 16:22 to 17:43 and page reviews from about 17:48, but record no draft times, so they do not settle it. Closes with: the orchestrator's session log or the owner's recollection, then correct whichever document is wrong.
- `docs/appendix/methodology.md:126`, `README.md` (last line) · structural · Note 55 · Both tell readers to open an issue on the repository and neither gives an address; `docs/_config.yml`, the footer and the README contain none. Closes with: the owner supplies the address, or decides the wording stays general.

### 4. Texts nobody read, or read once (source-check, 7)

Context: the README (then headed "Known gaps", now "Status and future evaluation") already says many sources were read at abstract level only, so abstract-only reading is not listed here item by item. A loose keyword scan of the audit lines found 58 of the 773 cited keys outside C25 whose audit note says (a stricter pattern, used by `python3 tools/build_references.py audit`, counts 43) a quotation, abstract or claim was "not re-verified", "not re-read" or "not re-fetched" (many are a single quotation); the items below are the ones the notes name.

- `docs/synthesis/implications.md:131` · source-check · Note 42 · Shiller 2025 ("at most a single mind"): confirmed by one agent through a fetch tool; the audit re-checked the record only ("claims not re-verified", publisher page behind a JavaScript challenge). Closes with: a second read of the abstract or text.
- `docs/synthesis/implications.md:130` · source-check · Note 43 · Goldstein and Lederman 2025, "as many as 1 billion AIs may die every day": the quotation is confirmed from the abstract; how the figure is derived is unchecked (full text blocked, HTTP 403). The page says so. Closes with: reading the full text.
- `docs/synthesis/implications.md:132` · source-check · Note 73 · Shanahan 2026 ("nothing that would qualify as a self worth preserving"): confirmed in the arXiv HTML through a fetch tool, not re-read by the auditor, and whether the published Inquiry text matches is unchecked; the page cites the Inquiry version. Closes with: checking the published text.
- `docs/synthesis/implications.md:67` · source-check · Note 74 · Left out for lack of reading: Pennartz 2026 (letter, no abstract), Carter et al. 2018 (one-page letter) and whether Butlin et al. 2026 keeps the 2023 indicator list and verdict (full text not read). The page cites only the 2023 report. Closes with: reading the three, then adding them or confirming the omission.
- `docs/consciousness/function-or-substrate.md:70` and `:114` · source-check · Note 32 · Tsuchiya et al. 2020: the page says only that a reply was published; its content is unchecked (no abstract, full text inaccessible) and it sits in the basis of a Contested row. Closes with: reading the reply.
- `docs/appendix/objections.md:45-49` · source-check · Note 60 · The proponents' London-force argument on anesthesia has no named source, because Hameroff 2006 is unchecked (no abstract, text inaccessible); the objection is stated without attribution. Closes with: an accessible statement of the argument.
- `docs/beyond/consciousness-as-fundamental.md:84` · source-check · Note 9 · Adlam et al. 2025 ("agency requires significant classical resources") was not checked for how it treats D'Ariano and Faggin's model; the page says this is "unexamined". Closes with: reading the preprint's treatment.

### 5. Status labels that disagree with the page's own text (editorial, 2)

- `docs/synthesis/implications.md:153` · editorial · Note 72 · The claims row "Digital computers and neural networks are nonlinear" is labeled Established, while line 53 labels the gate-level half Project inference (no source states it; it rests on the adder computing exclusive-or and Goodfellow et al. 2016). Closes with: a compound status cell, or a split row.
- `docs/synthesis/open-questions.md:87` · editorial · Note 45 · "The families give opposite verdicts on the same systems, among them AI systems and brain organoids" carries no label. It rests on `implications.md:138`, which is Project inference; open-questions has no claims table and its lede labels only the "what would settle it" items. Closes with: a label or a pointer to that section.

### 6. Identical author-year labels for different works (editorial, 1)

- `docs/synthesis/implications.md:87` · editorial · Note 78 · Prints "Page 2008" for two papers (`page2008`, `page2008b`). The same happens for 11 label groups among the 802 cited keys: Albantakis et al. 2023, Bennett et al. 1996, Chalmers 1995, Gassab et al. 2026, Hameroff 1998, Hameroff and Penrose 2014, Levin 2024, Levin 2025 (three works), Levin 2026, Lewis et al. 2012, Page 2008. Pages that cite both works of a pair: Albantakis on `appendix/objections.md`, `consciousness/theories.md`, `consciousness/unity-argument.md`, `synthesis/verdict.md`; Bennett 1996 on `physics/entanglement.md`; Hameroff and Penrose 2014 on `evidence/microtubules.md` and `physics/ephemerality.md`; Levin 2024 and 2025 on `beyond/platonic-ingression.md` (tagged in the sentence); Levin 2026 and Page 2008 on `synthesis/implications.md` (Levin tagged by journal, Page not). The site has no a/b convention and the reference list prints no suffix. Closes with: owner decision; suffixes would change the printed labels, `build_references.py` and the checker's label test.

## Held (5)

These can close only with the held work: finishing and independently reviewing the two pages, and auditing dossier C25. Plain statement of what happened is in `wrapup/held.md`.

- `docs/synthesis/implications.md` · Note 41 · The brief lists `evidence/anesthesia.md` as a page to read first; it was not opened. The page links to it without describing its content.
- `docs/synthesis/implications.md:113` · Note 77 · The link to `evidence/anesthesia.md`; the awareness figures come from Sanders et al. 2017, as on `anesthesia-brain.md`.
- `docs/appendix/methodology.md:112, 120` · Note 56 · Describes the two held pages only from the process record.
- `docs/appendix/objections.md:49` · Note 61 · Links both held pages; its xenon and calcium isotope facts come from reviewed pages.
- `docs/appendix/objections.md:47` · Note 59 · The van der Waals binding claim cites Nury et al. 2011, from the unaudited dossier C25 (confirmed once, never re-checked). Held with the C25 audit; this note concerns the dossier rather than either page.

## Set aside as checker output or counts (12)

Never-cited warnings: Notes 3, 29 (the reference list now holds exactly the cited works, 798 entries, so the warning no longer arises). Link errors to pages that were not yet written: Notes 30, 33, 46, 49, 79, 83 (all those pages exist; the checker's only remaining findings are one warning and one error on `evidence/anesthesia.md`, see below). Totals that changed between runs: Notes 37, 39. Clean checker runs: Notes 62, 63.

## Closed (40)

- Note 1 · `appendix/methodology.md` / `references.md` · Reference list now holds only cited works; its intro sentence was rewritten (late edit 10); the appendix index line "Every source cited" is accurate.
- Note 2 · `appendix/references.md` · Both Arias-Carrion anchors share one entry (line 55), and `build_references.py` carries the alias, so the `#arias2026` link on `create-carry-dilute.md:81` still resolves.
- Note 5 · `beyond/consciousness-as-force.md:154` · The strict (rung 0) and broad (rung 1) wording agrees with `question/regimes.md` and `verdict.md`.
- Note 6 · `beyond/consciousness-as-force.md`, `beyond/self-organization.md:95` · Teilhard is gone from the force page; the self-organization sentence now says it has not checked either text (late edit 8; the Medawar review in Mind is in the record).
- Note 7 · `beyond/consciousness-as-force.md:130` · The Zeno point is stated in the preceding paragraph.
- Note 8 · `beyond/consciousness-as-force.md:103` · The Clarke wording matches the record.
- Note 10 · `beyond/platonic-ingression.md` · Same-year Levin items are tagged in the sentence; the duplicate Atmanspacher and Gomez-Emilsson keys share one reference entry each (decision 10), and printed labels agree across pages.
- Note 12 · `consciousness/function-or-substrate.md:88`, `synthesis/open-questions.md:52` · D'Ariano and Faggin's rule is named on both (late edit 7); the anchor `#quantum-information-panpsychism` exists.
- Note 13 · `consciousness/theories.md` · "Self-production far from equilibrium" is now on `index.md`, `consciousness/index.md`, `theories.md` and `verdict.md`.
- Note 14 · `consciousness/unity-argument.md:112` · "Three of its premises are contested" (premises 2, 3 second half, 4) agrees with the home page, `consciousness/index.md`, `verdict.md`, `open-questions.md` and `objections.md`.
- Note 15 · `consciousness/unity-argument.md:102` · The non-Gaussian-measurement qualifier is supported by the Banaszek and Wodkiewicz entry and the C01 audit; Hillery stays in the claims basis.
- Note 16 · `synthesis/ephemeral-sentience.md:92, 143` · The xenon hedge is present (late edit 6) and matches `anesthesia-brain.md:118`.
- Note 17 · `evidence/anesthesia-brain.md:17, 90` · Figures match the digests: Radek 84% (90% and 74%); Kantonen 4 of 11, 5 of 11, 15 of 18.
- Note 18 · `evidence/anesthesia-brain.md:68` · "Two measures" wording is in place.
- Note 19 · `evidence/microtubules.md:94`, `experiments.md:54`, `anesthesia-brain.md:107` · The Li et al. 2025 description agrees on all three; `evidence/index.md` has no matching clause.
- Note 20 · `physics/entanglement.md`, `linear-equivalence.md:85`, `question/readings.md:107` · Only the cesium cells are called Gaussian outside `entanglement.md`; no page files Kong et al. 2020 as Gaussian.
- Note 21 · `physics/entanglement.md:19` · "Certified by a spin-squeezing witness" agrees with the table.
- Note 23 · `synthesis/implications.md:83` · K2 is the kinetic-theoretic sense (`question/readings.md:39`); the rung-3 point is labeled Project inference.
- Note 24 · `synthesis/implications.md:16, 71` · Superposition, entanglement and pure states are named for those views, and Orch OR's collapse is kept apart.
- Note 25 · `synthesis/implications.md:45` · The Levin entries are told apart by journal.
- Note 26 · `synthesis/verdict.md` · Uses `ariascarrion2026`; the reference list has one entry.
- Note 27 · `synthesis/verdict.md:16, 53, 137` · The "theorems" wording is in place; the home page's first point carries the matching qualifier and attributes the exclusions to the site's inference. The finding's own text was not in the material given to this triage, so the home page was compared with the verdict page only.
- Note 28 · `synthesis/verdict.md:55, 97` · The oracle gloss and the grid wording are as described.
- Note 31 · `appendix/references.md` · Printed years for the decision-10 keys match every citing page.
- Note 35 · `appendix/methodology.md:57` · Now gives 798 (late edit 9).
- Note 48 · `synthesis/verdict.md:67, 155` · The review is presented as its own finding beside Warren 2023, and nothing says it weighed that critique; `experiments.md:50` gives its more favorable wording.
- Note 53 · `appendix/methodology.md:53` · Counted in `research/plan/SPINE_ADDENDUM.md`: 75 numbered corrections (section B) and 10 rule changes (section A); "about 76" is within one.
- Note 54 · `appendix/methodology.md:57` · Same as Note 35; the checker's 802 keys print as 798 works.
- Note 57 · `appendix/methodology.md:87-88` · Both example rows are identical to `physics/kinetic-and-linear.md:124-125`.
- Note 67 · `synthesis/ephemeral-sentience.md:36, 159` · Simon 2019 is presented as a hypothesis.
- Note 68 · `synthesis/ephemeral-sentience.md:108` · The row says "None measured", "calculated", "modeled", "Theoretical only", which is what the abstracts support.
- Note 69 · `synthesis/ephemeral-sentience.md:88` · Phrased as the site's own search result.
- Note 70 · `synthesis/ephemeral-sentience.md:140-146` · The three predictions are labeled Project inference; the sourced one is Smith et al. 2021.
- Note 75 · `synthesis/implications.md:32, 37` · The page says whose reading each verdict is and that no higher-order theorist's own verdict was found.
- Note 76 · `synthesis/implications.md:121-123` · Discloses the developer and names Suleyman 2025.
- Note 81 · `synthesis/open-questions.md:11` · The page now has twelve questions, as `synthesis/index.md` says; the ordering is stated as the site's judgment.
- Note 82 · `synthesis/open-questions.md:34, 75` · The narrower statement and the preprint flag are in the text.
- Note 85 · `synthesis/verdict.md:103` · Phrased "This site found no demonstration".
- Notes 86, 87 · `synthesis/verdict.md:117-135` · Both lists sit under a Project inference label.

## Observations outside the notes

- `wrapup/held.md` and `wrapup/facts.md` disagree on two C25-only keys. held.md puts `dickinson2007` on `appendix/objections.md` and `nury2011` on `evidence/anesthesia-brain.md`; the citation lists and facts.md put `nury2011` on `appendix/objections.md` (line 47) and `dickinson2007` on `evidence/anesthesia-brain.md` (line 118). The status page should follow facts.md. Line 118 of `anesthesia-brain.md` is a reviewed page leaning on an unaudited source for the statement that xenon, like ketamine, inhibits NMDA receptors.
- The checker now reports 1 error and 1 warning, both on `evidence/anesthesia.md`: the page is marked `status: incomplete` and must link to `appendix/status.md`, which does not exist yet. Both clear once the status page exists and is linked.
- `appendix/methodology.md:120` says each claim was re-checked by a second agent, with exceptions "chiefly" the C25 dossier and the isotopes page. The audit lines show about 58 cited keys outside C25 where some quotation or claim was not re-read (Theme 4 gives the keyword-scan caveat). The sentence holds for most entries; it overstates for these.
