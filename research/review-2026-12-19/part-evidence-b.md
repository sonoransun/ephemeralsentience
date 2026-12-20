# Critical review: Evidence part, group B

Pages reviewed: `docs/evidence/index.md`, `docs/evidence/imaging.md`, `docs/evidence/isotopes-and-spins.md`, `docs/evidence/experiments.md`.

**Method.** Each page was read in full, top to bottom. For context I also read the openings and outlines of the other four Evidence pages, the glossary, the status page, the pages that define the four families and the six requirements, the stylesheet and the reading-aid script, and the review record's open items for these pages (`research/open-items/`, `research/plan/CROSS_PAGE.md`). I recomputed the pages' arithmetic independently and all of it holds: the polarizations (9.9 × 10⁻⁶ at 3 T, 2.3 × 10⁻⁵ at 7 T, 1.6 × 10⁻¹⁰ at 50 µT), the singlet deficits (2.4 × 10⁻¹¹ and 1.3 × 10⁻¹⁰), the four separability bounds, the five para fractions and the 79.99 K crossing, the xenon ratios (1.38 to 1.53), the 0.76% and 0.4% mass figures, the lithium ratio 1.166 and the 5 × 10¹¹ decays. Nothing was built or run. Statements about layout come from the stylesheet, not from a browser; the one figure on these pages was inspected from a rendered copy.

**The finding that runs through all four pages.** The pages are graduated by length, not by difficulty. Lede, In brief, body and claims table get longer in turn, but they are written in one register: each In brief list compresses the specialist text and does not translate it. A general reader therefore has no layer of their own. The plain ideas these pages do contain arrive late: the point of `imaging.md` begins 83% of the way through its body, the summary table of `experiments.md` begins at 83%, and the site's own view in one sentence sits at 95%.

**Components the recommendations refer to.** Defined once, so each recommendation can be short. All are additions; none rewrites a verified sentence. The stylesheet already has the mixins they need (`es-callout`, `es-eyebrow`) and three callout classes that are barely used (`.note`, `.try`, `.ask`).

- **Plain box.** A callout between the lede and the thread note, labeled "In plain words": 60 to 90 words, no symbols, no site codes, no citations, hedges kept. Markup: a blockquote with a new class, for example `{: .plain }`. Item 1 under each page below is written to serve as its draft, to be checked against the page.
- **Depth chips.** A small "Core" or "Detail" label on each H2 and H3, set by a class on the heading (`{: .es-core }`, `{: .es-detail }`; headings already carry `{: .no_toc }`, so the syntax is in use). One line in the script's `rail()` function can copy the class to the "On this page" rail, so the rail itself shows which sections are detail.
- **Gist line.** One sentence directly under each Detail heading, labeled "The gist", ending with a link to the next Core section. Item 4 under each page supplies the sentences.
- **Short route.** One line directly after the In brief card (not under Contents, which the stylesheet hides when the rail shows), naming the Core sections in order with their combined length.
- **Checking notes.** A folded block directly above "Claims and their status", for the auditor: the date the page was last checked, which sources were read only as abstracts, what each "no replication" statement rests on, and the open items for the page that now live only in `research/open-items/`.

I do not recommend folding Detail sections away with `<details>`: closed sections break in-page search and the rail's anchors, and they hide the verified text from the reader who most wants to see it.

---

## docs/evidence/index.md

What the page is for: the door to Part V. It has to say what the part asks, show a route through seven pages, state what the part establishes, and warn that two pages are provisional. It does the first and the last, and half does the other two.

**1. Plain takeaway.** Argument can only narrow the question, so this part looks at what has actually been measured. When anesthesia removes consciousness, what changes is how richly brain areas work together and feed back on one another, and no study has shown the quantum link called entanglement, or anything else specifically quantum, at work in brain tissue, though that is partly because the most telling experiments have not been run. A few puzzling results, none repeated by an independent group, are where the site says to look.

**2. Reading level now.**

- Opening (part question, lede, thread note): general. Evidence: "Arguments from physics and philosophy narrow the question. Experiments have to do the rest."
- "Three distinctions" paragraph and the cards: informed. Evidence: card 4 promises that "none measures a coherence time or entanglement", with neither term explained or linked.
- "What this part establishes": informed in vocabulary, specialist in syntax. Evidence: its fourth sentence runs to 63 words with a parenthesis inside a list.

**3. First wall.** "Coherence, a superposition within one system, is not entanglement, which holds between systems." It defines one unexplained term by another, and this page has no glossary link at all (zero, against five to nine on the content pages). A reader who arrives from the home page's part card meets it cold.

Terms used without a plain gloss at first use: coherence; superposition; entanglement (unlinked here); coherence time (card 4); nuclear spins (card 5); kinetic isotope effect (card 6); collapse dynamics (closing paragraph); "family of answer" (cards 3 and 7).

**4. Section map.**

- Part question, lede and thread note: CORE.
- The "Three distinctions" paragraph (no heading): CORE. It is the reading key for the whole part and is set as an ordinary paragraph of 64 words.
- "Pages in this part": APPARATUS.
- "What this part establishes": CORE, written at the density of a Detail section.

No DETAIL sections, so no gists are needed.

**5. Narrative, and whether the page does its job for each audience.**

The opening says one thing three times in ninety words: "What has been measured, and how well has it held up?", then "This part reviews what has been measured, how well it has held up, and what could be measured next", then "This part asks what has in fact been measured." The same line opens `experiments.md` a fourth time. Meanwhile nothing concrete appears. This part holds the most tellable material on the site (a drug that switches consciousness off at a measured dose, a scan that fills a head with entangled particle pairs, a gas whose isotopes act differently) and the opening names none of it.

The seven cards are a flat list. Nothing shows that the part moves in four steps: quantum effects in living things generally (page 1), what switching consciousness off shows (2 and 3), the three places where quantum effects have been claimed in brains (4, 5, 6), and what would settle it (7). Two cards spend a sentence each on process ("This page is still incomplete; see Status and future evaluation"), and the cards vary nearly threefold in length (card 5 has 38 words, card 7 has 14). Whether the grid resolves to two columns or three (the stylesheet's 15.5rem minimum card allows either, depending on the theme's padding), seven cards leave the seventh, the capstone, alone on the last row.

The closing paragraph is where the page should land and is its hardest reading. The last full sentence carries three findings, two qualifications and a parenthesis: findings "are not explained by the standard account and have not been independently replicated (and the xenon study did not separate spin from mass)". Then: "They are the place to look." After 63 words, "They" could be the two findings, the drug effects, or all three. It is a good last line attached to the wrong sentence.

By audience:

- (a) General reader: not served. Nothing says which pages to read if you read only two, the conclusion is the densest text on the page, and the reading key uses undefined terms.
- (b) Informed reader: served by the cards, which are accurate; not shown the arc.
- (c) Specialist: no view of what has been measured, on how many subjects, and whether anyone repeated it. No route by discipline, though the status page already has one (its "Outside review" table).
- (d) Auditor: the two provisional flags are present, which is right. Missing: the part's claim counts, an "as of" date, and a pointer to the watch list.

**6. What a specialist would want that is missing.** A scoreboard: each reported finding with its sample, its replication status and the reason it is unsettled. The material exists, split between the "at a glance" table on `experiments.md` and the "What each line of evidence bears on" table on `isotopes-and-spins.md`. The closing paragraph also leaves the MRI claim out of its "small number of findings", while the thread note of `experiments.md` lists it beside the other two ("an isotope effect seen once, a disputed MRI signal, optics in purified protein").

**7. Recommendations.**

1. [add] A scoreboard headed "What has been reported, and how it stands", placed after the three distinctions. Columns: what was reported; measured in; repeated independently; why it is not settled; status label; page. Fill cells only with wording already on the pages named. Rows for the three pages in this group: MRI bursts read as entanglement (40 volunteers, key tests in 4 or 5; none reported; disputed in print; Contested; page 5). Thermal nuclear spins in tissue are not entangled (Established; page 5). PET photon pairs are entangled in polarization (several groups; unrelated to brain function; Supported; page 5). Xenon isotopes with spin less potent (80 mice, one study; none reported; the two with spin were also the two lightest; Contested; pages 6 and 7). Lithium-6 more potent in behavior (several rodent studies; none independent; more lithium-6 reaches tissue at equal dose; Contested; page 6). Calcium isotopes act alike (mice, one study; a negative for one derived prediction; page 6). Add rows for pages 1, 3 and 4 from their claims tables.
2. [framing] Put a one-sentence answer under the part question and cut the repeated framing. Draft (new text, not a quotation): *So far: measurements of what changes when consciousness is lost, all of them classical; no demonstration of entanglement at work in brain tissue; and a few unrepeated results that show where to look.* Keep the thread note; replace the lede's restatement with one concrete sentence naming the anesthetic switch, the PET pairs and the xenon isotopes.
3. [framing] Group the cards under four short labels in the existing eyebrow style: "Quantum effects in living things" (1), "What switching consciousness off shows" (2, 3), "Where quantum effects have been claimed in brains" (4, 5, 6), "What would settle it" (7). Replace the two process sentences with a "Provisional" pill in the style of the status labels, linked to the status page. Let the seventh card span the row. Trim card 5 to about 25 words.
4. [layer] Set the three distinctions as a numbered list headed "Three tests to put to every claim in this part", each with a short handle (for example "Quantum is not the claim", "Coherence is not entanglement", "Presence is not relevance"), the existing sentences unchanged beneath, and glossary links on coherence and entanglement.
5. [framing] Recast "What this part establishes" as three short labeled statements: what holds, what has not been shown, where to look. Split the 63-word sentence at its "and"s, name the MRI signal among the hints so the page matches `experiments.md`, and make the last line say what "They" are.
6. [signpost] Add a route line and an audit line (drafts, new text). Route: *Ten-minute route: this page, then the "In plain words" box and the In brief card on each page.* Audit: *The six claims tables in this part hold 47 rows: by first label 10 Established, 17 Supported, 12 Contested, 8 Project inference, and two further rows carry Project inference as a second label. Two pages are provisional. See the watch list.* Counts are from the pages as they stand.

**Defects, reported separately.**

- "What this part establishes": "They are the place to look" has no clear antecedent (see item 5).
- The closing's list of unexplained findings omits the MRI claim that card 5 and `experiments.md` treat as one of the three hints. This is an inconsistency of emphasis, not of fact.

---

## docs/evidence/imaging.md

**1. Plain takeaway.** Brain scanners rely on quantum properties of atoms, but that is not the same as catching the brain using the quantum link called entanglement. One 2022 study says an MRI signal may have shown it; the originator of the imaging method disputes that in print, and no independent group has reported repeating it. The pairs of light particles that every PET scan creates are, on good laboratory evidence, entangled, and during a head scan many are created inside the brain; nobody supposes they affect experience, which is why, on the site's own reasoning, finding entanglement in a head would not by itself say anything about consciousness.

**2. Reading level now.**

- Lede: informed. Evidence: "what nuclear spins in warm tissue can hold" and "may have witnessed entanglement" assume the reader knows what a spin and a witness are.
- In brief: specialist in bullets 2 and 3, informed in 1, 4 and 5. Evidence: "their relaxation times in living brain measure spin order, not entanglement".
- Body: specialist, with informed islands (the two worked examples, the PET argument, the list of what a witness would need). Evidence: "at their 5 ms the classical maximum is 0.4%, 0.13% with relaxation and below 0.01% under saturation".

**3. First wall.** In brief, bullet 2: "Nuclear spins in a 3 tesla scanner at body temperature are polarized by about ten parts per million and are not entangled". Four technical terms arrive in the summary before any has been explained; "polarized" is defined about 1,200 words later and "relaxation times" about 1,800 words later. In the body the first wall is in "What was measured": "The burst followed the angular dependence of the magnetic coupling between spins and vanished at the 'magic angle' where that coupling averages out."

Terms used without a plain gloss at first use: polarized (In brief); relaxation times (In brief); spin order and singlet order; multiple-quantum signal, with "double-quantum pathway", "iZQC" and "ZQC" inside quotations; echo time; hyperpolarized; entanglement of formation; "K2 sense".

**4. Section map.**

- In brief, Contents: APPARATUS.
- Three things to keep apart: CORE. Note that the section does not list the three things; it defines spin, PET, entanglement and a witness (see Defects).
- The MRI claim (H2, no text of its own)
  - What was measured: CORE.
  - The argument from a mediator: DETAIL. Gist: The authors borrow a rule from proposed tests of quantum gravity, that two quantum systems cannot become entangled through a go-between unless the go-between is itself quantum, and apply it to the brain's water protons; whether that chain of reasoning holds is contested.
  - The objections: DETAIL. Gist: Critics say that this kind of signal is classical, that spins near thermal equilibrium at body temperature cannot be entangled, and that the borrowed rule is itself disputed, while the authors reply that the bursts far exceed their own estimate of the classical ceiling; neither side has published a classical simulation.
  - Replication status: CORE.
- Nuclear spins in living tissue (H2, no text of its own): DETAIL as a block.
  - Polarization of a few parts per million: DETAIL. Gist: In a 3 tesla scanner at body temperature only about ten more protons in a million point along the field than against it, and in Earth's field the excess is 60,000 times smaller.
  - Why thermal spin ensembles are not entangled: DETAIL. Gist: Nuclear spins that have settled at body temperature are so nearly random that they are not entangled, which the page rates as established.
  - Measured relaxation times: DETAIL. Gist: In the living brain the order among nuclear spins lasts from about a tenth of a second to several seconds, and these figures time order in huge collections of spins, not entanglement.
  - Long-lived singlets and parahydrogen: DETAIL. Gist: Order between pairs of nuclear spins can last over an hour in a liquid without being entanglement, whereas hydrogen prepared cold has, on the site's reading, entangled proton spins that one experiment passed to a molecule in a room-temperature liquid, with no lifetime for that entanglement given in the report's abstract and nothing measured in a brain.
  - Hyperpolarized xenon in the human brain: DETAIL. Gist: Xenon whose spins were strongly aligned outside the body can be inhaled and imaged in the human brain, where the alignment lasts seconds and is not entanglement.
- PET and its entangled photons (H2, no text of its own): DETAIL as a block.
  - Where the entanglement is: DETAIL. Gist: The two gamma-ray photons from each annihilation are entangled in their polarization, as several groups' measurements support, and a clinical scanner, which records only where and when each pair arrives, neither measures nor uses this.
  - What tissue does to the pairs: DETAIL. Gist: The correlation survives small-angle scattering in matter, and one group suggests, as a hypothesis needing dedicated experiments, that pairs from one annihilation route are not entangled.
  - How many pairs in a scan: DETAIL. Gist: A typical scan involves around a trillion annihilations, so on that hypothesis hundreds of billions of entangled pairs are made in the body, though no study has measured the correlation in a living subject.
  - Positronium imaging of a living brain: DETAIL. Gist: One patient's brain has been imaged by how long positrons survive in tissue, which senses tissue structure and oxygen and involves no claim about entanglement or cognition.
- What entanglement in a brain does and does not show: CORE. This is the page's point.
- What a real in-vivo witness would need: CORE.
- What PET and MRI have contributed: DETAIL. Gist: What imaging has taught about consciousness has come from classical measurements of energy use, blood flow and the links between brain areas, and none of the studies cited presents its findings as suggesting a quantum mechanism.
- Where this leaves the question: CORE.
- Claims and their status, Explore further: APPARATUS.

The Core sections total about 1,050 words of the roughly 3,950 that precede the claims table.

**5. Narrative.**

*Does the opening make a newcomer want to go on?* Half. The first sentence is a good pair of facts, and the lede gives its verdict at once: "None shows entanglement doing anything for experience." But it frames the page as a sorting job ("keeps apart three things often run together") and holds back the best hook the page has: a PET scan fills a head with entangled pairs, and nobody thinks they matter.

*Is it clear why the page matters to the site's question?* Only at the very end. The tie to the seed question is a parenthesis in the closing: "free flight (exactly the kinetic, linear dynamics of the seed question) carries it without creating any". That sentence is why the page belongs on this site: PET photons are a real instance of purely kinetic, linear motion carrying entanglement it cannot make (the page marks this as its own inference). It comes in the last section of the page. The thread note reaches back to a Physics page and offers no bridge from the page the reader has just left, on microtubules.

*Do the sections follow from one another?* Within each block, yes; between blocks, no. Three H2 headings have no text of their own. The reader steps from "Nuclear spins in living tissue" straight into "Polarization of a few parts per million" and an equation, with no word on why polarization is now the subject. The contested claim is told before the established physics needed to judge it, so the second objection has to say "(see below)". "What PET and MRI have contributed" arrives after the page has drawn its conclusions and retells `anesthesia-brain.md` in one 169-word paragraph.

*Does the ending land?* The first closing paragraph does. The second is written in codes (E1, E2, E4, E5).

*Where does it sag or repeat?* "Long-lived singlets and parahydrogen" is the longest subsection (540 words) and serves the synthesis pages more than this page's question. The caveat that an abstract gives no lifetime is stated five times: In brief, twice in the singlets section, in the closing and in the claims table. It reads as a note from the verification process, not as part of the story.

*On the page.* The visual weight is inverted. Both equations, both tables, both worked examples and the only figure sit in the nuclear-spin block, which a general reader should skip. The two blocks that carry the story, the MRI claim (about 1,000 words) and the PET section (about 440), are unbroken prose.

**6. What a specialist would want that is missing, buried or imprecise.**

- MR physics. The page gives the repetition time but mentions the 5 ms echo time only inside the reply, and gives no flip angle, slice geometry or saturation scheme. It does not say what is rotated relative to what in the angle test, in how many of the 40 volunteers the bursts appeared, or against what baseline "up to 15%" is measured, although the dispute is over ceilings quoted as fractions of bulk magnetization. No candidate classical mechanism is named beyond "motion and blood-flow confounds".
- Buried. The sharpest sentence on the claim is on the next page but one, not here: the study "reported no witness value against a derived bound" (`experiments.md`).
- Quantum information. "any state of N spins within a distance ε of complete disorder is separable" suggests a distance; the theorem concerns a mixture with weight ε on a pure state. The glossary's entry for a pseudo-pure state has the exact form and is not linked. "an entanglement of formation of 0.822" is given with no scale. The page does not say why the chemical reaction is needed: while the two protons of a hydrogen molecule are equivalent, their singlet is invisible to magnetic resonance, and the entanglement becomes measurable only once they sit at inequivalent sites.
- PET physics. The review record holds an unresolved discrepancy that the page does not disclose: the separable limit of 1.63 is as two sources give it, while a third gives R = 1 for one separable mixture, and the 1957 original is unread (`research/open-items/triage-consciousness-evidence.md`, line 41). Also, "an earlier measurement in aluminum gave 2.435 ± 0.018" is cited to a 2025 paper: earlier than what, and by whom?
- Statistics. The memory correlations are given as ρ between −0.25 and −0.34 with no sample size or significance.

**7. Recommendations.**

1. [add] Make the heading "Three things to keep apart" true with a small table directly under it. Columns: the MRI claim; nuclear spins in tissue; PET photon pairs. Rows: "Is entanglement there?" (claimed by the authors, disputed, unreplicated; no, for spins in thermal equilibrium; yes, on several groups' witness measurements). "Status" (Contested; Established; Supported). "Tied to conscious state?" (seven participants, sleep self-reported, no EEG; not applicable; no study links it to the brain). "Section" (links). Every cell is already in the claims table or the body.
2. [layer] Add the plain box (draft: item 1), depth chips, the twelve gist lines from item 4, and the short route: Three things to keep apart, What was measured, Replication status, What entanglement in a brain does and does not show, Where this leaves the question (about 880 words; about 1,050 with the witness list).
3. [signpost] Give each of the three bare H2 headings one or two bridging sentences. Under "Nuclear spins in living tissue", for example (new text): *The second objection above says warm spins cannot be entangled. This section gives the physics behind it, and what it leaves open.* Revise the thread note (framing text) to bridge from the previous page; draft, new text, with the two existing sentences kept after it: *The microtubule page found no measured coherence time or entanglement in the place the best-known quantum theory points to. If entanglement in a living brain could be caught anywhere it would be in a scanner, and one group says theirs caught it.*
4. [add] A figure for the page's own point, in the closing section: the three-panel "create, carry, dilute" design that already exists (`assets/figures/create-carry-dilute.svg`) redrawn for one PET pair: annihilation creates, free flight carries, scattering in tissue wears down, and the scanner records only place and time. The wording is in the closing paragraph. This puts the tie to the seed question in front of the reader and gives the PET block its first visual.
5. [add] Checking notes for the auditor: page checked as of 30 November 2026; the 2004 parahydrogen report read as abstract only (hence the repeated phrase), with the record listing further abstract-level sources; "no independent replication" rests on statements in two 2026 reviews with no search run past them; "neither side has published a classical simulation" rests on a search the record calls not exhaustive; open items: the 1.63 limit, the assignment of the two T2 values to gray or white matter, the formula behind the 41% and 0.4% ceilings. All of this is in `research/open-items/` and `research/plan/AUDIT_CHANGES.md` and none of it is on the page.
6. [defect] Fix the items below; the figure's unhedged title is the one to do first.

**Defects, reported separately.**

- "Three things to keep apart" never lists the three things. They are named only in the lede.
- Figure `parahydrogen.svg`: its title, "Cold hydrogen is entangled; warm equilibrium hydrogen is not", and its side note, "hydrogen made cold stays entangled after warming", state as fact what the text labels Project inference and the caption hedges with "on this site's reading". The figure opens alone in the lightbox.
- "Where this leaves the question" opens: "The only entanglement that imaging has established in a working human head does no work for the brain." The PET section says: "None of these studies measured the correlation in a living subject". The first sentence claims more than the second allows.
- "What PET and MRI have contributed": "a kinetic description in this site's K2 sense" uses a site code with no gloss and no link to the glossary entry "Kinetic". Likewise E4, E5 and E6 are used before the six requirements have been named on this page.
- In brief, bullet 5, states flatly that entanglement in a head "says nothing by itself about experience"; the claims table labels that claim Project inference. The flag is missing in the summary layer.
- Three H2 headings have no introductory text (see item 5).

---

## docs/evidence/isotopes-and-spins.md

This page is marked unreviewed. I have judged it as a reader meets it, and noted where its provisional state shows.

**1. Plain takeaway.** Atoms of one element come in versions that differ in weight and, for some, in a magnetic property of the nucleus called spin; swapping versions is a way to test whether that magnetic property, and so something beyond ordinary chemistry, affects the brain. One mouse experiment with the anesthetic gas xenon found such a difference, but it has not been repeated and could not fully separate weight from spin, and the lithium results may be explained by weight, a point still contested. Even a confirmed effect would show spin mattering to a drug's action, not entanglement or consciousness (the site's own inference), and this page has not yet been independently checked.

**2. Reading level now.**

- Lede: informed. Evidence: "mass, which ordinary chemical kinetics feels, and nuclear spin, which only spin dynamics feels".
- In brief: informed in bullets 1, 2 and 5; specialist in 3 and 4. Evidence: models "need spin relaxation far slower than expected and do not say how a change in chemical yield would alter neuronal firing".
- Body: specialist, in pharmacology and spin chemistry at once. Evidence: "no difference at GSK-3β or in cell viability", then "calcium efflux through the mitochondrial exchanger NCLX".

**3. First wall.** The first sentence of the lede. Isotopes "differ in two ways: mass, which ordinary chemical kinetics feels, and nuclear spin, which only spin dynamics feels". The page never says what an isotope is (the word "neutron" does not occur on it) or what nuclear spin is. The plain definitions exist, on the neighboring pages: "Isotopes of an element differ in their number of neutrons" is on `experiments.md`, the next page, and nuclei that "behave like tiny magnets" is on `imaging.md`, the previous one. A general reader also meets 84 words about review status before any content.

Terms used without a plain gloss at first use: isotope; nuclear spin; spin dynamics; semiclassical; tunneling; polarizability; singlet (a glossary entry exists and is not linked); spin relaxation. "Posner molecule" is explained in the table but its glossary entry is not linked in sixteen uses.

**4. Section map.**

- Status notice: APPARATUS (for the auditor).
- In brief, Contents: APPARATUS.
- Two kinds of isotope effect: CORE, with two Detail paragraphs inside it (the bond formula and tunneling; the magnesium record). Gist for those: A change of weight alters how fast bonds vibrate and break, a change of spin alters a magnetic influence on certain reactions, and earlier reports of spin effects in enzymes have a poor record of being reproduced.
- Xenon isotopes and anesthetic potency: CORE. Its bold run-in labels already divide it into the argument, the alternatives, the design and the replication status.
- Lithium isotopes: DETAIL. Gist: Lithium's two stable forms differ in both weight and spin, so lithium cannot separate the two; the lighter form acts more strongly in several rodent studies, but more of it reaches the brain at equal dose, so an explanation by weight is on record and the matter is contested.
- Fisher's Posner-molecule proposal, step by step: DETAIL. Gist: The most detailed proposal for how nuclear spins might carry quantum information in the brain is a six-link chain that its author calls an intricate story and that makes no claim about consciousness; no link has been observed in neural tissue, and the one animal test of a prediction others drew from it found no difference.
- Radical-pair models of the xenon and lithium effects: DETAIL. Gist: Models in which a nucleus's magnetism alters the chemistry of a short-lived pair of molecules can be fitted to the xenon and lithium numbers, but only after the fact, with spin behavior slower than expected and no account of how nerve firing would change, and the page rates them speculative.
- Hypomagnetic fields: DETAIL. Gist: Mice kept in a near-zero magnetic field showed changes in brain-cell growth and learning in one study that proposed no quantum mechanism, the model built to explain it is disputed among spin chemists, and weak-field effects on behavior have a poor record of replication.
- What each line of evidence bears on: CORE as a summary, though written in the codes E1 to E6.
- What a decisive replication would look like: CORE.
- Where this leaves the question: CORE.
- Claims and their status: APPARATUS.
- Missing against the skeleton: the thread note and the whole "Explore further" section. The page also has no figure and no worked example; it is the only content page of the three without either.

The Core sections without the coded summary table total about 1,620 words of the roughly 4,370 that precede the claims table.

**5. Narrative.**

*Does the opening make a newcomer want to go on?* No. The reader meets the status notice, then a lede that assumes the word "isotope". The hook exists and is excellent, but it is the first line of the second section: "The strongest single piece of evidence for a spin effect in anesthesia is one experiment, and it has not been repeated."

*Is it clear why the page matters to the site's question?* Yes, twice: the lede calls isotope substitution "the sharpest available test", and the closing ties it to the seed question. But the closing's tie trades on two senses of "kinetic" (see Defects).

*Do the sections follow from one another?* Yes: two kinds of effect, the xenon test, the lithium tests, the two proposed mechanisms, weak fields, a map, a design, a close. This is the most logically ordered of the three content pages.

*Does the ending land?* Yes. The last sentence is one of the best in the part: "this is the place where the case for a quantum ingredient could most quickly be strengthened or removed".

*Where does it sag or repeat?* "Lithium isotopes" sags: 668 words and four sub-topics whose results, by the page's own account, "do not line up simply". "Hypomagnetic fields" is a side-branch, one 205-word paragraph. The xenon study is told again on the next page, in the reviewed version and with a worked example better than anything here; the Posner chain is also on `consciousness/quantum-mind.md`; the hypomagnetic mice are also on `quantum-biology.md`. No reading path or trail in the Explore part includes this page; the trail on anesthesia sends readers to `experiments.md` "for the isotope test" instead.

*On the page.* Three wide tables and no picture, on the page whose central result is four numbers that beg to be drawn. In the xenon table two rows carry the same cell, "22 ± 5% or 23 ± 7%", which looks like an error until the paragraph below explains it.

**6. What a specialist would want that is missing, buried or imprecise.**

- The primary source. For the single most important experiment in the part, the page works from an indexed abstract ("The indexed abstract of the 2018 paper lost its isotope labels") and takes the group size from a different paper. So the per-isotope values, the statistical test, the randomization and blinding, and the isotopic purity are all absent. This is the first thing for a reader with access to close. The assignment may be recoverable from Smith et al. 2021, which the page already cites and which models the relative potencies of the individual isotopes; that needs checking, not assuming.
- Magnetic moments. The page's own definition says the effect depends on "how large its magnetic moment is", but the table gives only the spin quantum number. A spin chemist needs the moments of xenon-129 and xenon-131 (and that xenon-131 also has a quadrupole moment), and of lithium-6 and lithium-7, since a magnetic isotope effect scales with the coupling, not with whether a nucleus "has spin".
- Anchors. Natural xenon is a mixture of these isotopes; its potency in the same assay would anchor the four numbers.
- Radical-pair models. The relaxation the models need is given only as "one to two orders of magnitude slower"; the couplings assumed are not given.
- Cryptic. The fly study "has lost the comparison strains it relied on" does not say what happened.
- One-sided. "a test of 108,618 fruit flies found no magnetic effects and judged earlier positives likely false" is given without the published exchange that followed, which a neighboring page's reviewer asked this page to include (`research/plan/CROSS_PAGE.md`, "Held back").
- In the Fisher table, the "Evidence for" cell of step 3 holds an estimate ("Estimated coherence of about a day"), not evidence.

**7. Recommendations.**

1. [add] A figure of the xenon result, drawn from the page's table and usable on `experiments.md` as well. Horizontal axis: atomic mass from 127.9 to 133.9 u. Vertical axis: percent xenon at which half the mice lost the righting reflex, with 0.50% isoflurane. Xenon-132 and xenon-134 as open markers at 15 ± 4 and 16 ± 5. Xenon-129 and xenon-131 as filled markers drawn as a shared band from 22 to 23 with the wider error bar, since the page does not assign the two values. Xenon-128 and xenon-130 as dashed ghost markers, each with two labeled positions: "if spin decides" beside the lower pair and "if mass decides" beside the upper, as item 2 of the decisive-replication list states. Title in the house style, a statement the page supports: "Four isotopes, two ways to sort them". One picture then shows the result, the confound and the decisive experiment.
2. [add] Complete the skeleton. A thread note; draft (new text): *The imaging page left nuclear spins as the one place where order lasts in warm tissue, with nothing yet shown to create entanglement there, couple it to firing or tie it to conscious state. Swapping isotopes asks a prior question: does nuclear spin matter to the brain at all?* A plain box (draft: item 1) that borrows the two verified definitions from the neighboring pages. An "Explore further" section: a Try it that needs no model (work out the two predictions for xenon-128 from the table), three questions, four sources (the xenon study with the 2026 review; the 1984 lithium uptake study; the 37-minute bound; the calcium test), and where this continues.
3. [layer] Depth chips, the five gist lines from item 4, and the short route: Two kinds of isotope effect, Xenon isotopes and anesthetic potency, What a decisive replication would look like, Where this leaves the question (about 1,620 words). At the top of the xenon section add one signpost sentence: the reviewed account of this experiment is the section "Spin or mass: isotope swaps" on `experiments.md`; this section adds the table, the alternatives and the design critique.
4. [framing] Shorten the status notice to one sentence and a link, and move the rest to Checking notes at the foot. Draft (new text): *Not yet independently reviewed: treat this page's statements and labels as provisional, and for the xenon result prefer the reviewed account on Experiments that could decide. Details are in the checking notes below.*
5. [signpost] Put a one-line key above the "bears on" table in the eyebrow style (E1 creation, E2 protection, E3 scale, E4 coupling, E5 specificity, E6 individuation), link "Posner molecule" and "singlet" to their glossary entries at first use, and add one line above the Fisher table taken from the In brief: no step demonstrated in neural tissue; one test in animals, negative.
6. [defect] Fix the pointers and the two sentences in the closing listed below. As the page is unreviewed, these can be settled in its review.

**Defects, reported separately.**

- Two pointers lead to content that is not there. "it is discussed on What anesthesia shows" (the 2014 fly study): that page says "the report of electron-spin changes in anesthetized flies, and the page's conclusions and claims table have not been written". And "The fuller treatment of xenon's targets is on What anesthesia shows": that page has one sentence and one table row on the subject, less than this page.
- "Where this leaves the question" says "So far the test has been run once properly for xenon". The In brief says of the same study that "in its design mass and spin are partly confounded". The same sentence says the test was run "several times for lithium", though the lithium section says "lithium cannot separate the two the way xenon can".
- The same section maps the seed question's "kinetic, linear dynamics" onto "a mass-driven kinetic account" and concludes that "the kinetic, classical reading of the isotope data is not displaced". The glossary distinguishes three senses of kinetic and says the site "says which it means"; here it does not. Chemical kinetics is the glossary's K2, which the glossary itself calls nonlinear, so on the site's own scheme it sits with classical organization; the seed question's strict sense is K3 with linearity, whose sufficiency the site rejects by theorem. A reader can come away thinking the rejected family is ahead.
- "about two hundred times weaker than Earth's 50 µT" for a field of 0.29 µT: the ratio is 172.
- In brief, bullet 5, states a claim that the claims table labels Project inference without flagging it as the site's own.
- The radical pair is described as needing no entanglement ("It does not need entanglement to do its work"), while `experiments.md` describes the same models as "built on short-lived entangled electron spins" and the hypothesis page says such a pair is entangled at birth. All three can be true; no page says how.

---

## docs/evidence/experiments.md

**1. Plain takeaway.** Argument can only narrow the question; experiments have to settle the rest, and so far none has shown a quantum ingredient, or anything beyond physics, doing a job in a brain. The few positive hints have each been seen once or are disputed, some ideas have been tested and come up empty, and the experiments best able to tell the rival answers apart have not been run. So, on the site's own reading, the ordinary account of the brain is ahead mainly because its rivals have not been tested hard, not because they have been ruled out.

**2. Reading level now.**

- Lede: general, apart from one site term ("family of answer"). Evidence: "No experiment has yet shown a quantum or non-physical ingredient doing work in a brain".
- In brief: specialist. Evidence: "Radiation searches have excluded the parameter-free version of the Diósi-Penrose collapse model, not Penrose's criterion as such."
- Body: specialist, and telegraphic. Evidence: "collapse dynamics of the standard (Lindblad) kind", unexplained, in a section of 120 words that cites four papers.

**3. First wall.** In brief, bullet 1: "The sharpest test between a kinetic and a spin account is an isotope swap." Then: "One mouse study found xenon isotopes with nuclear spin less potent". Neither "account" has been introduced, "isotope" is undefined at that point, and "less potent" has no object: the page never says that xenon, isoflurane or sevoflurane is an anesthetic. The word first appears inside a parenthesis glossing the righting reflex. That matters more here than elsewhere, because several reading paths and trails (on the home page and in Explore) send readers to this page without one or both of the two before it.

Terms used without a plain gloss at first use: kinetic account and spin account; Posner-molecule (four uses, no link, though a glossary entry exists); "Fisher's 2015 model" (no introduction and no citation on this page); radical-pair model (no gloss, no link); parameter-free version and Penrose's criterion; quantum Zeno effect; local realism; organoid.

**4. Section map.**

- In brief, Contents: APPARATUS.
- What a decisive test has to do: CORE.
- Spin or mass: isotope swaps: CORE, with its worked example. Its second and third paragraphs are Detail that retells the previous page.
- Witnessing entanglement in a living brain: DETAIL. Gist: One MRI study says it may have witnessed entanglement in living human brains, but it reported no witness value against a derived bound, the originator of the imaging method disputes it, and no independent replication has been reported.
- Perturbing microtubules: DETAIL. Gist: A drug that stabilizes microtubules delayed anesthesia by about a minute in one laboratory's rats, an independent group's mice differed, optical effects have been seen only in purified protein, and none of these experiments measured a quantum state.
- Collapse searches: DETAIL. Gist: Underground detectors looked for the faint radiation that the simplest version of gravity-related collapse predicts and did not find it, which rules out that version but not Penrose's own criterion, which predicts no radiation.
- Testing whether consciousness collapses the wave function: DETAIL. Gist: Two philosophers have set out, without endorsing it, a precise model in which conscious states resist being in two states at once and proposed a test on a quantum computer; whether such a test is workable is disputed, and none has been run.
- Brains, organoids and quantum processors: DETAIL. Gist: One group proposes linking brain tissue to a quantum computer to see whether the tissue can pass entanglement along; nothing of the kind has been reported, and a co-author calls the proposal unlikely to be true.
- Human observers in Bell tests and single-photon vision: DETAIL. Gist: When 100,000 people supplied the choices for tests of quantum correlations the usual quantum results appeared, evidence that a person can see a single photon is marginal, and so far, on the site's reading, a human observer behaves like an ordinary detector.
- Mind acting on matter, and new forces: DETAIL. Gist: The best-designed tests of whether intention can sway random physical events found no effect, though proponents dispute some analyses, and precision measurements leave little room for a new force on ordinary matter at ranges above a few hundredths of a millimeter.
- Adversarial collaborations among classical theories: DETAIL. Gist: Rival classical theories now agree their predictions in advance; the first such test, in 256 people, challenged both theories and gave no verdict, and no collaboration yet includes a quantum theory.
- Levin's proposal by its own criteria: DETAIL. Gist: Levin says his hypothesis of non-physical patterns is unlikely to be settled by one experiment and that he would abandon it if no measurable input beyond conventional accounts turned up; on the site's reading a decisive test would be a prediction registered in advance that conventional models miss.
- Bell tests of primordial perturbations: DETAIL. Gist: Theory says the early universe left pairs of ripples in an entangled state, which has not been observed and is judged probably impossible to test on the sky; even a positive result would show a quantum origin of cosmic structure, not a force of consciousness.
- The experiments at a glance, with its worked example: CORE. It is the page.
- What would change this project's assessment: CORE.
- Where this leaves the question: CORE.
- Claims and their status, Explore further: APPARATUS.

The Core sections total about 1,340 words of the roughly 3,530 that precede the claims table; without the isotope case, about 740.

**5. Narrative.**

*Does the opening make a newcomer want to go on?* For the reader who has come through the part, yes. The thread note is the best of the three: "The pages before this one found hints, not demonstrations". For the reader who starts here, the In brief is a wall (item 3).

*Is it clear why the page matters to the site's question?* Yes. "What a decisive test has to do" states the standard in two short paragraphs and is a model for the site.

*Do the sections follow from one another?* No. After that opening the page becomes a catalogue of eleven sections with no stated order. The lede promises a treatment "for each family of answer", but by the table's own "Bears on" column the sections run, in family numbers, 3, 3, 3, 3, 4, 3, 4, 4, 2, 4, 4 (taking Orch OR with the third family, as `question/answers.md` does). The "Bears on" labels themselves (Quantum, Orch OR, Collapse law, Outcome selection, Interaction, Classical organization, Non-physical form, Cosmic entanglement) are eight names for three families; four of them are types from the Beyond part's table, a fifth names one of its pages, and none is explained here. Nor does any section say what role it plays. Some describe an experiment that could decide; some report one that ran and found nothing; and two, by the page's own criterion that an experiment must separate families, could not decide anything about consciousness (the adversarial collaborations test within one family; the primordial Bell test "would establish a quantum origin of structure, not a consciousness force"). The table that organizes all of this comes last.

*Does the ending land?* Yes, and best of the four pages: "The classical account leads by default, not by decisive refutation of its rivals."

*Where does it sag or repeat?* From "Collapse searches" to "Bell tests of primordial perturbations": eight digests of other pages, about 1,280 words, each compressing a page elsewhere into one paragraph of quotations. This is the third telling of the xenon study in the part and the second full telling of the MRI claim. Within this page the xenon result is stated four times (In brief, the body, the worked example, the claims table) and the need for mass-matched controls three times (the body paragraph, the worked example, "What would change").

*On the page.* Between the xenon worked example and the summary table there are ten sections and about 1,970 words with no list, table, figure or callout. Six paragraphs exceed 150 words; "Perturbing microtubules" opens with one of 232 words containing sentences of 50 and 68 words. The page has 50 direct quotations and 69 citations in 3,700 words, so in places it reads as a bibliography with verbs. The label "Project inference." closes a paragraph nine times as a fragment; whether it covers the paragraph or only its last sentence is not clear.

**6. What a specialist would want that is missing, buried or imprecise.**

- The mapping from the eleven experiments to the four families, and a legend for "Bears on".
- Isotopes. The worked example says "the four numbers fit a spin effect and a mass effect equally well". The previous page argues that "A smooth mass trend cannot fit the data easily", because nearly all the change falls across a 0.76% step in mass. A specialist will want the example to say that a mass account fits only as a step. There is also no effect size or sample size for the "well-powered independent null" the page calls for, and the magnetic-field arm that the previous page includes in its design is absent from this page's.
- Collapse. No number is given for any bound: "Later searches, most recently XENONnT, tightened the bound".
- Single photons. The result "0.516 ± 0.010 correct (P = 0.0545)" is called marginal without the chance level; the status page already records this.
- Adversarial collaboration. Which prediction of which theory failed is not stated; only one camp's defense of one failure is.
- The closing makes two claims the table could support and does not: that experiments were run "often by the hypothesis's proponents", and that several are "within reach of existing laboratories". The prose says who ran what in most cases; the table has no column for it.
- Buried. The site's view in one sentence is at 95% depth: "This site's view is that consciousness tracks integrated, differentiated, recurrent activity and that nothing yet requires entanglement or anything beyond physics."

**7. Recommendations.**

1. [layer] Put the table first. Move "The experiments at a glance" and its worked example, unchanged, to follow "What a decisive test has to do", and link each row's first cell to its section. The eleven sections then read as the detail behind the rows. Add depth chips and the ten gist lines from item 4, and the short route: What a decisive test has to do, The experiments at a glance, What would change this project's assessment, Where this leaves the question (about 740 words). If moving is judged too large a change, add one line under the In brief card that jumps to the table.
2. [signpost] Show the families. Add a "Family" column to the table carrying a numbered chip in the colors of the existing four-families figure (2 orange, 3 green, 4 amber), keep "Bears on" as the finer label, and add a one-line legend saying that Collapse law, Outcome selection, Interaction and Non-physical form are the types of the fourth family set out on the Beyond part's index, and that Cosmic entanglement is one of its pages. Under each section heading add a short kicker in the eyebrow style giving family and role, for example "Family 3 · run once, unreplicated" or "Family 4 · could not decide; included because it is often cited". Reordering the sections so that families are contiguous would be better still; it changes no sentence.
3. [add] Make the page stand alone. A plain box (draft: item 1) and, at the head of "Spin or mass", one added sentence saying that xenon, isoflurane and sevoflurane are anesthetics and that potency means the dose needed. Link at first use: Posner molecule, radical pair, entanglement, coherence, decoherence and superradiance all have glossary entries and none is linked here; "Collapse models" can link to the entry for objective reduction. Add the citation link at "Fisher's 2015 model".
4. [add] Use the xenon figure specified under `isotopes-and-spins.md`, recommendation 1, inside or beside "Four numbers, two readings". Give "The table, counted" a visual as well: a strip of five counts (3 hints, 3 nulls or bounds, 1 no winner, 2 proposed, 2 no decisive test) so the tally can be seen at the top of the page.
5. [layer] Break the six paragraphs of 150 words or more at existing sentence boundaries, with bold run-in labels in the pattern the previous page already uses for xenon: the claim, the result, the caveats, where it stands. No sentence changes.
6. [defect] Reconcile the worked example with the previous page by adding one sentence to it, for example (new text): *Equally well as labels, that is; a smooth dependence on mass fits less easily, as the previous page argues.* The example was added in the presentation pass and was not part of the reviewed text.

**Defects, reported separately.**

- "Four numbers, two readings": "equally well" is stronger than the paragraph it says it restates, and reads as contradicting `isotopes-and-spins.md` ("points toward spin"; "suggestive, not decisive"). Across the part the same inference is worded four ways: "partly confounded", "did not separate spin from mass", "equally well", "points toward spin".
- "Posner-molecule", "Fisher's 2015 model" and "radical-pair model" are never defined, linked or, in Fisher's case, cited on this page; the page never says xenon is an anesthetic.
- In brief, bullet 1, uses "a kinetic ... account" in the chemistry sense one section before the page says the kinetic, linear family "is settled by mathematics" and is not under test. The sense is not marked.
- In brief, bullet 4: "fifth-force searches tightly limit new forces on ordinary matter" drops the qualifier the body keeps ("though shorter-range limits weaken steeply") and the home page keeps ("at everyday ranges").
- "The table, counted" quotes the phrase "leads by default" two sections before the page uses it.
- "Human observers": the chance level for the single-photon result is not given (already logged on the status page).
- The radical-pair model is "built on short-lived entangled electron spins" here and needs no entanglement on the previous page (see that page's defects).

---

## Part-level

**The story these pages tell.** Argument has narrowed the question, so the part turns to measurement. Scanners are the first place to look: one MRI study claims to have seen entanglement at work in the brain and is disputed and unrepeated, the nuclear spins that MRI reads are not entangled when left to themselves, and the entangled pairs a PET scan makes are real and do nothing for experience, so, on the site's reasoning, presence alone proves nothing. Swapping isotopes is the cleanest way to ask whether nuclear spin matters to the brain at all; it has given one positive result in mice, never repeated and not fully separated from weight, and the mechanisms proposed to explain it have no observed steps. The experiments that could settle the matter are known, several are within reach, and most have not been run. So, on the site's reading, the ordinary account of the brain leads by default.

**Does the order serve the story?** In outline, yes. `imaging.md` supplies the physics of nuclear spins, `isotopes-and-spins.md` uses it, and `experiments.md` gathers everything. Three things work against it. First, the provisional page sits between two reviewed ones, tells the reader to prefer the reviewed account of its central result, and that account comes after it. Second, `experiments.md` retells pages 4 to 6 so that it can stand alone, yet it does not stand alone, because it leaves their basic terms undefined; the linear reader reads everything twice and the reader who starts there is lost. Third, the simplest definitions come last: what an isotope is appears on page 7, not page 6. I would not reorder the pages. I would make `experiments.md` the hub that the others hang from (table first, sections as detail), have the isotopes page point forward to the reviewed xenon account at the top of its xenon section, and move the plain definitions up by quoting them where they are first needed.

**Repetition and inconsistency across the pages.**

- The opening motto appears four times: three on the index and once more as the first sentence of `experiments.md`.
- The xenon study is told in full on `isotopes-and-spins.md` and `experiments.md` (and in brief on seven other pages of the site), with its confound worded four ways of different strength.
- The MRI claim is told in full on `imaging.md` and again in 209 words on `experiments.md`; the two agree, but the later page has the sharpest sentence and the dedicated page lacks it.
- "Kinetic" carries three senses. `imaging.md` marks them ("K2 sense"; "the kinetic, linear dynamics of the seed question"); `isotopes-and-spins.md` and the In brief of `experiments.md` do not, and the closing of the isotopes page merges two of them.
- Radical pairs: entangled on one page, not needing entanglement on the next, with no sentence reconciling them.
- Site codes: `isotopes-and-spins.md` lists E1 to E6 before using them, `imaging.md` uses them without listing them, `experiments.md` avoids them and spells the requirements out. Three adjacent pages, three conventions.
- Skeleton: `isotopes-and-spins.md` has no thread note, no Explore further, no figure and no worked example.
- Absence claims: more than fifteen statements of the form "no replication has been reported" across the three content pages, and one of them is dated ("by November 2026", on the unreviewed page).
- Hedges in summaries: each of the three In brief lists states one claim more firmly than the page's own claims table or body does.
- "What would settle it" is set out in three lists here (six requirements for a witness, five for a replication, six findings that would change the assessment), again on the verdict page and again on the status page's watch list. They agree. No page shows them together.
- Inbound links to the provisional page are flagged in one place ("which is not yet independently reviewed", in `imaging.md`) and unflagged in others (the body of `experiments.md`).

**The five most valuable changes for this group.**

1. **Give every audience its own layer, on all three content pages.** A plain box for the general reader; depth chips, gist lines and a short route for the informed reader; the Detail sections as they are, marked, for the specialist; Checking notes for the auditor. The gists and plain-box drafts are in this report (27 gist sentences and four takeaways), written to add no claim and still to be checked against the pages. This is the change that answers the request for graduated specificity, and it adds text without touching a verified sentence.
2. **A scoreboard on the part index, and the table first on the experiments page.** The index gets "What has been reported, and how it stands"; `experiments.md` leads with its own table, rows linked to sections and tagged by family. Between them they replace the flat card list and the eleven-section catalogue with something a reader can take in at a glance and an auditor can check row by row.
3. **Draw the three things worth drawing.** The xenon chart (four measured isotopes, two untested ones, two predictions), shared by two pages; the "three things side by side" table on `imaging.md`; the PET pair as create, carry, dilute. At present four pages and about 14,000 words share one figure, and it illustrates a specialist sub-point.
4. **Rewrite the framing text of the index and the notes.** A one-sentence answer under the part question, cards grouped into the part's four moves with "Provisional" pills, a closing in three short labeled statements; a thread note for the isotopes page and a bridge in the imaging page's; a one-sentence status notice on the isotopes page with the detail moved to its foot.
5. **Close the seams.** One sense note for "kinetic" where the isotope pages use it, linked to the glossary; one reconciling sentence in the xenon worked example; one sentence on radical pairs and entanglement; the two dead pointers on the isotopes page; the unhedged figure title; a single date line for absence claims on each page. These are small, and each is a place where a careful reader would otherwise conclude the pages disagree.

Two presentation changes apply across the group and would help each of the five. Quiet the citation links: about 200 author-year links in the running text of the three pages are set in the link blue, and a lower-contrast style for links into the reference list (color on hover, previews unchanged) would let the prose read as prose. And show the scope of the site's own reasoning: let the script mark the paragraph that contains a Project inference label with a thin rule in the label's amber, so the reader can see how far each label reaches. The label is placed four different ways on these pages (opening a paragraph, closing it as a fragment, in parentheses, inside a sentence).

**Outside the reach of a presentation pass, but worth the owner's knowing.** The page on the part's key experiment has not been reviewed and rests on an abstract that lost its isotope labels. Reading the 2018 xenon paper in full and reviewing `isotopes-and-spins.md` would do more for the credibility of this part than any change above.

**Strengths worth protecting.**

- The handling of the MRI claim in "What was measured": the hedged headline sentence, the unhedged one after it and the press release are quoted side by side, and both sides' numbers are given. This is fair critical reporting and should not be smoothed.
- The three constructive lists (what a real witness would need, what a decisive replication would look like, what would change the assessment). They turn skepticism into a program.
- The worked examples "Four numbers, two readings" and "The table, counted", and the Try it items that ask for a prediction before the run.
- The PET argument and the two closing lines quoted above. They are the plainest and strongest ideas in the group, which is why they should come earlier.
