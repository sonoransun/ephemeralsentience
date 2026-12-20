# Review: Home page and Part I, "The question"

Reviewer's report on five pages: `docs/index.md`, `docs/question/index.md`, `docs/question/readings.md`, `docs/question/regimes.md`, `docs/question/answers.md`.

**What was read.** All five pages in full, top to bottom (about 11,100 words of text, 45 to 50 minutes of reading). For cross-checks: the README; the four figures these pages use; the site stylesheet (`docs/_sass/custom/custom.scss`) and reading-aid script (`docs/assets/js/ephemeral.js`); the glossary, toy-model, Verdict, theories, objections, methodology and Explore pages; and `research/plan/SPINE.md` for each page's planned purpose and length.

**What was seen rendered.** Captures already in the scratchpad: the home page at 1440 px and 390 px (`/private/tmp/claude-501/s/359152056765/scratchpad/shots/base/home-desktop-01.png` to `-06.png`, `home-phone-01.png` to `-05.png`), a sibling content page and a part index, and the figures. The three Question content pages were not rendered for this review; remarks on their look are inferred from the stylesheet, the figure files and the rendered sibling page.

**Counts.** Word counts are approximate (Markdown with link targets and image descriptions removed). Nothing in the project was modified.

**Judgment in one paragraph.** The work is handsome, candid about its own status, and written one level too high. The home page asks its question in plain words and then answers it in prose for specialists. Part I opens on a wall of jargon, buries the two readings that every later page depends on, never says where the question came from, and repeats the same quotations on three consecutive pages. None of this needs a verified sentence changed. It needs a plain layer above each "In brief", depth markers and one-line gists, two rewritten framing pages, one consistent vocabulary, and diagrams that can be read on a phone.

---

## docs/index.md

### 1. Plain takeaway, and what the page is for

The page has four jobs: state the question, give the answer, send each kind of reader to the right place, and say what the site is and how far to trust it.

Takeaway for a general reader: The site asks whether matter that only moves, and whose effects only add up, could give rise to consciousness, or whether consciousness needs what quantum entanglement seems to offer. Its answer is that, taken strictly, the first option fails, because such matter cannot compute, organize itself or become entangled; the real choice is among three things that might be added (ordinary organization with feedback, which has the evidence so far but is not shown to be enough; entanglement, which on the site's own reasoning is not enough by itself; or something beyond physical mechanism), and the question remains open. The site was drafted by an AI system, checked by a stated procedure, and has not been peer reviewed.

### 2. Reading level now, and who is served

- Hero (the page's lede): **general**. Evidence: "Can matter that only moves, and whose effects only add up, give rise to consciousness?"
- "The short answer", first layer (the page's "In brief"): **informed, with specialist sentences**. Evidence, finding 3: "Entanglement made by linear dynamics from ordinary (Gaussian) states, and measured in position and momentum, is reproduced exactly by a classical model."
- "In full" layer and the two figures (the page's body): **specialist**. Evidence, finding 3 "In full": "a stronger-than-quadratic interaction, a single-photon source or a photon-counting measurement".
- "How the site is organized", "Ways in", "How to read it", "What this is": **general**.

By audience:

- (a) General reader: gets the question in plain words and nothing else at that level. There is no plain answer, no sentence on why the question matters, and no route labeled for someone with no background. The seven routes in "Ways in" are by time, by discipline, by one interest (machines) and by doubt. The ten-minute route sends this reader to three texts written for informed readers.
- (b) Informed reader: the best served. The seven findings are at this level.
- (c) Specialist: the three discipline routes are well chosen. The findings carry no status labels and avoid the standard names a specialist would search for.
- (d) Auditor: "If you doubt the site" is the best line on the page. But the size of the work, the share that is the site's own inference, the dates of production and the AI authorship are either absent or come last.

### 3. First wall

The hero art note, the first text after the opening lines and buttons: "The picture is model output, not decoration: entanglement between two qubits dying under noise and being prepared again, at three rates". It assumes qubit, noise, preparation and "model output" before any of them is introduced, and it sits between the plain question and the reader's first chance to go on. The next block is harder still: the seed sentence in its original wording, "kinetic and linear only aspects can engender consciousness, in a way that quantum entanglement, and entangled ensembles alone may support", with no word on who wrote it or why it reads so oddly.

Terms used without a plain explanation at first use:

- qubit (hero note)
- seed question, seed sentence (a label on a blockquote; never explained)
- Gaussian ("ordinary (Gaussian) states"; "ordinary" is not an explanation)
- exact classical model
- entangled ensembles ("the founding laboratory 'entangled ensembles'")
- exclusive-or (in the figure; glossed only inside finding 1's folded "In full")
- signaling (finding 5: "would generically permit signaling")
- substrate (figure: "a claim about substrate")

The page has no glossary link at all (0 links to the glossary, against 8 or 9 on each content page).

### 4. Section map

- Hero: title, question, sub-line, three buttons. **CORE**.
- Hero graph and its note. **DETAIL** as written. Gist: The graph is output from one of the site's toy models: a quantum link between two particles dies away under disturbance and is made again, at three rates. It pictures the site's name: if a mind needed such links, warm matter would allow them mostly as brief episodes that have to be remade.
- "The seed question" (blockquote). **CORE**, but unexplained.
- "The argument in one picture". **CORE**. The figure's text is at informed to specialist level.
- "The short answer": seven headlines and paragraphs. **CORE**. The seven "In full" blocks: **DETAIL**. (The first-layer paragraphs already act as their gists, at informed level.)
- "How the site is organized". **APPARATUS**.
- "Ways in". **APPARATUS**.
- "How to read it". **APPARATUS** (and the auditor's core).
- "What this is". **CORE** for trust, placed last.

### 5. Narrative

- **Opening.** The first forty words work. "Can matter that only moves, and whose effects only add up, give rise to consciousness?" is the best sentence on the site and should stay untouched. Then the page stalls: a technical graph, a technical note, an awkward original sentence, a dense diagram.
- **Why it matters.** Never said. Nothing tells a newcomer what turns on the answer. The page's most arresting sentence is in its last paragraph: "The system that drafted it is itself a classical machine of the kind the question concerns." A reader has to scroll about six desktop screens (eight or nine phone screens) to reach it.
- **The turn in the story is left implicit.** The question as posed offers two options. The site's first result is that neither is the real choice, and the appendix says so outright: read strictly, the phrase "makes the contrast with entanglement lopsided" (`docs/appendix/objections.md`). On the home page this turn is one clause: "So the real choice is among three kinds of 'more'." It deserves a sentence of its own, early, in plain words.
- **Sequence.** Question, graph, original sentence, map, seven findings, two navigation sections back to back, legend, provenance. The order is defensible; the level is not graduated. The plain question is followed at once by the two hardest objects on the page.
- **Layering runs the wrong way.** "The short answer" has two layers, but the first is already for informed readers and the second goes deeper. There is no layer below. And each "In full" repeats its first layer word for word before adding to it: finding 2's "In full" restates three whole sentences, finding 5's restates all three. Opening a finding means reading the same text twice.
- **Sag and repetition.** The seven findings run to about 1,240 words with "In full" open. Three headlines are full hedged sentences set as display type (finding 4's is 32 words, six lines on a phone). The findings reappear in the README and, in substance, in the Verdict's "In brief", which is where the ten-minute route sends the reader next. "The seed sentence is short, and almost every word in it can be read in more than one way." appears word for word again as the first sentence of the page the primary button leads to.
- **Ending.** The page ends on provenance, which is honest but is the wrong place for it. See item 7.
- **Look.** The dark, serif, single-accent design is restrained and consistent, and the three diagrams of this part share one color code for the families (blue, orange, green, amber). Worth protecting. The weaknesses are specific: diagram text is about 11 px on a wide desktop against 17.5 px body text, and about 5 px on a phone (hero labels 4 to 5 px), with no visible cue that a figure can be opened larger; the blue "0" and "1" badges in the map are rung numbers that the home page never explains; the figure repeats the heading directly above it ("The argument in one picture") as its own title; and the status legend renders as five long, mostly empty bars (defect D3).

### 6. What a specialist would want that is missing, buried or imprecise

- **Status and confidence per finding.** The Verdict grades its conclusions ("The physics results: very confident"; "The two rejections: confident"; a "Supported" judgment about the absence of quantum mechanisms; "No position"). The home page's seven findings carry none of this, although "How to read it" explains the five labels a few screens lower.
- **Standard names.** Finding 3 "In full" describes the Gaussian boundary accurately but without the terms a physicist would search for (quadrature or homodyne measurement, Wigner negativity, non-Gaussianity as a resource). "Ordinary (Gaussian) states" asks "ordinary" to do unexplained work.
- **"The line".** Finding 3 opens "Entanglement is not where the line falls; on this site's reading, nonlinearity is". No line has been mentioned on the page. Which line (between what a classical, additive account can and cannot do) has to be guessed.
- **Scale and dates.** The README gives 52 pages, 883 cited sources, 260 tabulated claims of which 65 are Project inference, twelve models with 240 self-checks, about 120 open items, and production between 30 November and 6 December 2026. None of this is on the home page. The stylesheet already has an unused "row of headline figures" style (`.es-stats`).
- **The hero graph's assumptions.** The toy-model page says of this part of m05: "A last part does bookkeeping, not physics", with re-preparation assumed instant and perfect. The home page says only "model output".

### 7. Recommendations

1. **[add] A plain answer directly under the hero, before any figure.** Proposed text, every clause taken from the seven findings and the map: "The short answer, in plain words. Taken strictly, no: parts that never affect one another cannot compute, organize themselves or become entangled, and no theory of consciousness reviewed here finds anything in that to work with. So the live question is what has to be added. Ordinary organization with switching and feedback, which is how neuroscience models the brain, has the evidence so far, though the evidence does not show that it is enough. Entanglement, on this site's reasoning, is not enough by itself, and no study has demonstrated entanglement in neural tissue. Views that add something beyond physical mechanism are constrained in proportion to what they add to physics. The question is open."
2. **[framing] Rebuild "Ways in" by audience first, then by time.** Four cards: New to the subject; From another field; Specialist (the three existing discipline lines); Checking the work (the existing "If you doubt the site" line, kept word for word). For the first card, bring up three or four entries from Explore's "By the question you brought" ("Is the brain a quantum computer?", "Could a computer be conscious?"), which is the natural door for a general reader and is not on the home page at all. Correct the times: the "hour" route is about 23,600 words (95 to 120 minutes); call it an afternoon or cut it to three pages. Send the ten-minute reader from the findings to the Verdict's "How confident, and why" and "What would change this assessment", not to its "In brief", which repeats the findings.
3. **[framing] Re-layer the seven findings into three depths.** (i) A plain label line above each headline: 1 "Taken literally: no." 2 "So what has to be added?" 3 "Where the real dividing line runs." 4 "Is entanglement the missing ingredient?" 5 "What about something beyond physics?" 6 "Why the site has this name." 7 "Bottom line: open." (ii) The present headline and paragraph, unchanged. (iii) "In full" holding only what the first layer does not already say. Add the status chips to each finding by copying them from the Verdict's first table and its "How confident, and why" section; assign no new labels.
4. **[framing] Put origin, authorship and the turn near the top.** One line under the hero: who posed the sentence, that the site was drafted by AI systems between 30 November and 6 December 2026, and that it is not peer reviewed (the sidebar foot says only "An open inquiry, not peer reviewed"). Label the blockquote "The sentence the site started from, as its owner wrote it". Add one plain sentence for the turn: the question offers two options, and the site's first result is that the real choice is among three. Move or echo "The system that drafted it is itself a classical machine" beside it.
5. **[layer] Make the two figures readable at every width.** Under each, a visible "Enlarge" control (the open-larger behavior exists but is signaled only by pointer shape and a hover title) and a "Read this figure as text" disclosure fed from the existing image descriptions, which are good. Draw narrow variants for phones (boxes stacked, type of at least 15 units on a viewBox of about 380). Give the hero graph a plain first line and move "toy model m05" to a second.
6. **[defect] Fix D1 to D5** (the "read broadly" sentence, the hero note's dropped hedge, the legend bars and two inaccurate sentences, the time label and links, "the line").

---

## docs/question/index.md

### 1. Plain takeaway, and what the page is for

The page opens Part I: it should say what is being asked, why that needs a whole part, what the three pages do, and what the reader will hold at the end.

Takeaway: Before the question can be answered its words have to be pinned down, because "kinetic", "linear" and "alone" can each be read in more than one way and the answer depends on the reading. Read at its strictest, the question describes a world in which nothing acts on anything else, and no theory of consciousness the site reviews finds anything there to work with; read more broadly, some theories rule it out (by the site's own inference) and two leave it open.

### 2. Reading level now, and who is served

- Part question and first paragraph (the lede): **general**. Evidence: "What, exactly, is being asked?"
- Second paragraph: **informed to specialist**. Evidence: "a system sits near equilibrium, where flows are proportional to the forces that drive them".
- "What this part establishes" (the page's "In brief"): **informed**. Evidence: "theories built on thresholds rule that out by this site's inference".

By audience: this is the page the home page's primary button leads to, so it is the highest-leverage 376 words on the site for a general reader, and its second paragraph loses that reader. The informed reader gets an accurate map. The specialist gets no formal statement of the two readings. The auditor is not told that the part's three organizing devices (the mapping of phrases, the ladder, the four families) are the site's own constructions.

### 3. First wall

"'Kinetic' can mean matter in motion, or the bookkeeping of the kinetic theory of gases, or a system whose energy has no interaction terms." Nine meanings follow in three sentences, with no example and nothing at stake yet. The reader has not been shown the sentence these words come from: the page about the question never quotes the question.

Terms used without plain explanation: seed sentence (not shown, not explained); kinetic theory of gases; interaction terms; near equilibrium; rung and ladder (used in "What this part establishes" as if known); theories built on thresholds; integrated information theory; recurrent processing theory.

### 4. Section map

- Part question and opening paragraph. **CORE**.
- Second paragraph (nine meanings of three words). **DETAIL** placed where the core should be. Gist: Three words in the sentence each have several technical meanings, the next page sorts them out, and the answer depends on which meaning is taken.
- "Pages in this part". **APPARATUS**.
- "What this part establishes". **CORE**, at informed level.

### 5. Narrative

- **Opening.** "What, exactly, is being asked?" is a good hook, and the page then fails to show what is being asked. A reader who arrives from a search or the sidebar never sees the sentence.
- **The missing beat: where the question came from.** The site knows the story and tells it only in the appendix: "The owner supplied the seed question", together with two sources, a Quanta Magazine column and the paper by the biologist Michael Levin that it discusses (`docs/appendix/methodology.md`). Because that is never said here, Levin, Sara Walker and Natalie Wolchover walk into the first definition on the next page unintroduced.
- **The missing admission.** The appendix answers the objection that the question is ill formed with "As written, it is not." That sentence is the real opening of Part I: the question is not well formed as posed, and this part repairs it. Here it is softened to "can be read in more than one way".
- **Cards.** They say what each page does ("Takes the sentence apart word by word and fixes the definitions used everywhere else."). The Physics index cards say what each page finds. Findings make a reader want the page.
- **Ending.** "What this part establishes" summarizes the first two pages only. The third page's results (entanglement as two theses; the idle-wheel test; what would count as evidence) are missing, though later parts lean on them.
- **Repetition.** The first sentence is the home page's sentence, word for word. The second paragraph returns, in substance, as "In brief" on the next page.

### 6. What a specialist would want that is missing, buried or imprecise

- The two readings in formal terms, once: strict is a sum of one-body, at most quadratic energies; broad allows couplings that keep the energy at most quadratic (from `readings.md`, "From phrases to formal objects").
- A plain statement that the mapping, the ladder and the families are the site's own devices (only the first is labeled so where it is used).
- Otherwise nothing.

### 7. Recommendations

1. **[framing] Rewrite the opening around the sentence, its author and its flaw.** Proposed: quote the seed sentence in full, then: "The site's owner wrote this sentence and supplied it with two sources, a 2026 paper by the biologist Michael Levin and a Quanta Magazine column by Natalie Wolchover that discusses it; both appear on the next page for that reason. As written, the sentence is not well formed: its key words each have several technical meanings, and read strictly it sets parts that never interact against entanglement, a lopsided contrast. This part makes it well formed."
2. **[add] "This part in plain words", three steps, with a picture.** "First the words: read strictly, 'kinetic and linear only' describes parts that never affect one another; read broadly, parts that affect one another only in ways that add up. Then a map: every kind of physical system on a ladder of seven rungs, so that each later claim can say what kind of system it is about. Then the answers: four families, sorted by what each says must be added to matter in motion." Reuse the four-families figure here, or a three-step strip, so the general reader sees the destination before the vocabulary.
3. **[add] A vocabulary box for the part,** one plain line each, linked to where each term is defined: strict reading (nothing interacts; rung 0); broad reading (coupling whose effects add; rung 1); looser readings (senses that let in collisions or chains of switches, on which the phrase "names no single regime"); rung; family; necessity and sufficiency; idle-wheel test. This also settles the drift recorded as D21.
4. **[signpost] Tell each audience what to read on each page.** On each card add what the reader will take away, a kind and a time: "Reference page, 12 min", "Map, 12 min", "Positions, 13 min". One line for the general reader: on each page read "In plain words", the at-a-glance block and "Where this leaves the question"; the rest can wait.
5. **[framing] Complete "What this part establishes"** with one sentence from `answers.md`: entanglement is two theses (required, or enough), and every added ingredient has to pass the idle-wheel test. Move the nine-meanings paragraph below the cards or fold it away.

---

## docs/question/readings.md

### 1. Plain takeaway

The question's key words, "kinetic", "linear" and "alone", each have several meanings, and the answer changes with the meaning. Read at its strictest, "kinetic and linear only" describes parts that never affect one another, and physics can then say that nothing new arises between them; read more broadly, it lets the parts affect one another, but only in ways that add up. The site's own conclusion, which it marks as its inference, is that the real contest is among three ways of going beyond both.

### 2. Reading level now

- Lede: **general to informed**. Evidence: "Its key words each have several technical meanings, and the answer changes with the reading."
- "In brief": **specialist**. Evidence: "couplings that, acting on ordinary (Gaussian) states, make only Gaussian entanglement, which an exact classical model reproduces".
- Body: **mixed**. The definitions and their examples are general (pool balls, ripples on a pond, falling dominoes). The supporting text is specialist, with the part's only displayed equation and sentences such as "in a Gaussian (two-mode squeezed) state of the collective spins".

### 3. First wall

"In brief", first bullet: "'Kinetic' has three senses, and only one of them, energy with no interaction terms, rules out interaction by definition." It assumes the reader knows that physicists write a system's energy as a sum of terms and that an "interaction term" is what lets one part affect another. The third bullet, quoted in item 2, is where the reader stops altogether. In the body the first wall is in the second section: "K1 stops being linear when bodies collide", which uses "linear" a section before the page defines it.

Terms used without plain explanation at first use:

- interaction terms
- Gaussian (used in "In brief"; explained as "bell curves" five sections later; never linked to its glossary entry on this page)
- exact classical model
- Hamiltonian (the label of K3; never tied to "energy")
- nats ("natural-log units" is not a plain explanation, and the measure, entanglement entropy, is not named)
- Hilbert-space linearity (a coined term resting on an unexplained one)
- two-mode squeezed state, collective variables
- objective reduction (inside a quotation, unexplained)

### 4. Section map

- "In brief". **CORE**, written at specialist level.
- "Contents". **APPARATUS**.
- "The sentence and what it asks". **CORE** (66 words; see D8).
- "Three senses of 'kinetic'". First two sentences of each sense **CORE**; the rest **DETAIL**. Gist: "Kinetic" can mean things pushing on each other by contact, like pool balls; or the physicist's way of describing a gas one molecule at a time; or a system whose parts each have their own energy and never affect one another. Only the third rules out interaction, and in it the entanglement between two given parts never changes, however far they travel.
- "Four senses of 'linear'". First two sentences of each sense and the dominoes example **CORE**; the rest **DETAIL**. Gist: "Linear" can mean that effects simply add up, like ripples crossing on a pond; that causes run one way in a chain, like falling dominoes; that the lowest-level description is written in linear algebra; or that a system sits near balance, where flows are in proportion to what drives them. These come apart: a row of dominoes is a chain but does not add up, and a proportional thermostat adds up but is a loop.
- "Mechanism need not be a chain". **DETAIL**. Gist: In today's philosophy of science a mechanism can include feedback loops, so the mainstream bet that the brain's looping organization explains consciousness still counts as mechanistic; the views opposed to mechanism claim that no physical mechanism, however organized, is enough.
- "'Entanglement alone' and 'entangled ensembles'". Second paragraph (necessity and sufficiency) **CORE**; the rest **DETAIL**. Gist: "Alone" can mean that only entanglement will do or that entanglement is enough by itself, and neither implies the other. The best-known laboratory "entangled ensembles", two clouds of about a trillion atoms each, entangled for half a thousandth of a second, are of a kind whose measured behavior a classical model reproduces exactly; not every entangled ensemble is of that kind. That the best-known ones fall inside the broad reading is the site's own inference.
- "'Ephemeral'". Last paragraph **CORE**; the four uses **DETAIL**. Gist: "Ephemeral" means lasting a limited time; the site uses it for the lifetime of entanglement, for its renewal in driven systems, for the brief "moments" of experience and for short-lived subjects. Its name stands for a hypothesis, not a claim.
- "From phrases to formal objects". **DETAIL**, except two rows that are the core of the page. Gist: A reference table pairing each reading with the precise object a specialist would write down and an everyday example; the pairing is the site's own. The two rows to keep are the strict reading (parts that never interact: photons in vacuum) and the broad reading (parts joined only by additive links: masses on springs).
- "Which readings the later pages use". **APPARATUS** in effect, written in codes.
- "Where this leaves the question". **CORE**.
- "Claims and their status", "Explore further". **APPARATUS**.

### 5. Narrative

- **Opening.** Serviceable, not inviting. The lede describes procedure: "This page separates the readings, defines each, and says which ones the rest of the site uses." The thread note is better and should stay, apart from its count (D7).
- **The hook is buried.** The dominoes and thermostat example is the best thing on the page. Its closing line, "a sentence that calls either of them 'linear' has not yet said anything definite", is the whole case for the page, and it comes a third of the way down, inside the section on "linear".
- **The product is buried.** What later pages need from this page is the pair of readings, strict and broad. Running text never introduces them. They appear in an "In brief" bullet, in two rows of a table near the end ("K3 with L1: uncoupled, quadratic"), and are then used as known. What fills the page instead is the catalog of seven coded senses. The thread note says "every later page relies on it"; in fact, the glossary apart, 10 of the other 50 pages use any K or L code (36 occurrences, 11 of them on the Verdict), while "read strictly" and "read broadly" run through the home page, the part index and both following pages.
- **Does the page say what the sentence asks?** No. "The sentence and what it asks" quotes the sentence and defines three other words. The relation between its two halves (can the first do what the second is supposed to do?) is stated clearly only on the next page: "The seed question asks whether rungs 0 and 1 can do what rung 4 is hypothesized to do."
- **Order.** "Kinetic" comes before "linear" but depends on it twice ("K1 stops being linear when bodies collide"; "a coupling that is linear in sense L1 below but no longer K3"). "Mechanism need not be a chain" interrupts between "linear" and "alone" with a word that is not in the sentence and no transition. "'Ephemeral'" explains the site's name rather than the question, and would serve better as the page's coda.
- **Unintroduced people.** "A recent echo is Michael Levin's" begins a detour through Levin, Sara Walker and Natalie Wolchover in the first definition. Only a line under "Sources to start with", at the foot of the page, says why: "the paper and the column that the inquiry started from".
- **Ending.** It lands on the three-way contest and labels it Project inference, which is right. The sentence before it can be read only with the codes memorized: "K1 and K2 involve nonlinear collisions, L2 and L3 allow nonlinear dynamics".
- **Length.** About 2,770 words against a plan of about 1,600 (`research/plan/SPINE.md`). The surplus is supporting detail, which is the case for layering.
- **Repetition with the next page.** Strogatz's "sum of its parts" quotation, the toy-model figure of 0.2782 nats, Levin's billiard-ball sentence, the Prigogine sentence with its Jaynes and Landauer caveat, and the Hameroff and Penrose quotation all recur on `regimes.md`, most of them word for word.
- **Look.** The seven senses are bold run-in heads inside paragraphs, with no heading, no anchor and no visual unit, on what is meant to be a reference page. The one table that makes them scannable is at the end.

### 6. What a specialist would want that is missing, buried or imprecise

- **The logical form of the sentence.** The page parses words, not syntax. Is the sentence a comparison, and does "only" govern "linear" or the whole phrase? The site's reading is reasonable and should be stated as a reading.
- **What "quadratic" does in the strict reading.** The strict reading is "K3 with L1: uncoupled, quadratic", but the result quoted for it (no change in entanglement under a sum of one-body terms) holds whether or not those terms are quadratic. The page does not say what L1 adds at rung 0.
- **Unnamed measure and units.** "raises it to a peak of 0.2782 nats (natural-log units)" does not name the measure (entanglement entropy, per the toy-model page) or say that widths 0.7071 and 14.16 are in the model's own units.
- **Two lifetimes for one experiment.** "for 0.5 milliseconds" in one section and "measurements later than 0.8 milliseconds showed none" in the next, with no word on how they relate.
- **The definition of consciousness has no source.** "Consciousness here means phenomenal consciousness: there is something it is like to be the system." A philosopher will look for a citation for the phrase and for a word on positions that reject the notion so defined; neither is on this page, and no such position appears among the four families. Supplying them would need the research record, not a layering pass.
- **Standard names.** "nonlinear dynamics can be rewritten as linear in infinitely many variables" is the Koopman construction, unnamed; the classical model of Gaussian states is the epistemically restricted theory, named in the glossary and not here.
- **Audit trail.** The body marks four Project inferences; the claims table has rows for two, and one of its own two is unmarked in the body. The page's headline inference, "the real contest is therefore among three ways of going beyond the bottom rungs", has no row. Two sources in the "Basis" column (Vedral et al. 1997; Bartlett et al. 2002) are not cited in the body. Levin's words are quoted from a model-written digest with truncated quotations (`docs/appendix/methodology.md`), which this page does not say.

### 7. Recommendations

1. **[add] "In plain words" above "In brief".** Proposed: "Three words in the question, 'kinetic', 'linear' and 'alone', each mean several things, and the answer changes with the meaning. A row of dominoes is linear in one sense and not in another. Two readings matter most for the rest of the site. Read strictly, 'kinetic and linear only' describes parts that never affect one another, like two particles of light crossing empty space. Read broadly, it lets the parts affect one another, but only in ways that add up, like masses joined by springs. On the site's own reasoning, the real contest lies beyond both."
2. **[layer] A callout before the catalog: "The two readings to remember".** State strict and broad in running prose with the page's own examples, say that the two sections after it are the catalog behind them, and that a reader can go from here to "Where this leaves the question". This repairs D8 without touching a sentence.
3. **[layer] Split, do not rewrite.** Break each sense's paragraph after its "Example:" sentence, so that definition and example stand alone as the gist and the evidence follows as a marked "Detail" paragraph. Give each sense its own small heading with a stable anchor (`#k1` to `#l4`), so the rail lists them, the glossary and later pages can link to the exact sense, and link previews work. Move a simplified at-a-glance table (phrase, in plain words, everyday example) to the top; keep the "Formal object" column where it is for specialists.
4. **[signpost] Three one-line notes.** At the head of "Three senses of 'kinetic'": "'Linear' is defined in the next section; until then read it as 'effects add up'." (D9.) Before the Levin quotation, or in the thread note: the inquiry started from Levin's paper and Wolchover's column, which is why both recur. Under "Mechanism need not be a chain": why the word is here (Part IV is "Beyond mechanism").
5. **[add] An audit line under "In brief".** "Claims table: 8 rows (6 Established, 2 Project inference). Also marked as the site's inference in the text: that L4 and L1 are different properties; that the best-known ensembles lie in the broad regime; the three-way contest." Add the measure and units of the m01 numbers, and the note on the Levin digest.
6. **[defect] Fix D7, D10 and D11** (the count "five", the "chemistry of brains" step, and two pointers in "Explore further").

---

## docs/question/regimes.md

### 1. Plain takeaway

Physical systems can be sorted onto seven rungs by what their parts are able to do to one another, from parts that never interact up to proposals that go beyond physics. The question the site started from concerns the two bottom rungs and asks whether they can do what a much higher rung is thought to do. Which rung each theory of consciousness needs is the site's own reading of those theories, and so is its claim that the decisive step, in everyday and in quantum physics alike, is the step beyond effects that merely add.

### 2. Reading level now

- Lede: **informed**. Evidence: "Nonlinearity marks the key boundary twice, among classical systems and among quantum ones."
- "In brief": **specialist**. Evidence: "Quantum dynamics with energy at most quadratic, Gaussian states and position or momentum measurements has an exact classical model, even when it entangles."
- Body: "The ladder at a glance" is **general to informed** (the placing procedure is the most accessible passage in the part); "The seven rungs" is **informed**, turning specialist after each first paragraph; "Nonlinearity, twice over" is **specialist** ("between stabilizer circuits and the rest"); the theory table is **informed**.

### 3. First wall

"In brief", second bullet: "A linear system with finitely many variables cannot compute exclusive-or from two inputs, keep several separate memories or sustain a self-regulating rhythm." Exclusive-or is not explained until the section on rung 1, and "finitely many variables" is a qualifier whose point a general reader cannot see. The third bullet (item 2) is impenetrable.

Terms used without plain explanation at first use:

- exclusive-or (in "In brief")
- finitely many variables
- Gaussian states (in "In brief"; glossed as "bell-shaped" at rung 1)
- workspace theory, recurrent processing, integrated information theory (named in "In brief"; never given one plain sentence each on this page)
- attractors (rung 3's "what it adds")
- contextuality (rung 4's "what it adds"; never explained)
- unitary (in rung 5's name)
- ignition, complex (in the theory table)

### 4. Section map

- "In brief". **CORE**, at specialist level.
- "Contents". **APPARATUS**.
- "The ladder at a glance" (figure, table, the one-line statement of the question, the placing procedure). **CORE**.
- "The seven rungs". For every rung the first paragraph is **CORE** and already a plain topic sentence; what follows is **DETAIL**.
  - Rung 0 gist: Parts that never act on one another only carry what they already had; the entanglement between two given parts stays exactly as it was however far they move, though if the system is divided by regions of space instead, free motion can spread entanglement between regions.
  - Rung 1 gist: When parts affect each other only in ways that add up, a system described by a finite list of quantities cannot keep a rhythm of its own, hold separate memories or make an either-but-not-both decision. Such links can still create entanglement, as a spring between two particles does.
  - Rung 2 gist: Once a response can switch, a system can compute; in an idealized model even bouncing balls can do what a computer does, though small errors roughly double at every collision. Without feedback nothing is kept once the signal has passed, and whether a one-way copy of a looping network would be conscious is disputed.
  - Rung 3 gist: Feedback, switching and a steady supply of energy together allow stable rhythms, several memories and patterns that form by themselves, as in living cells and brains. The page adds that this rung is not enough by itself, pointing to patients left unresponsive by brain injury.
  - Rung 4 gist: This rung holds quantum behavior that no classical model reproduces, at least not by local means or with reasonable effort, as in certain two-particle experiments and in quantum computers. Getting there from additive dynamics takes an extra ingredient, and entanglement by itself gives no computing advantage.
  - Rung 5 gist: Proposals here change quantum theory itself so that superpositions really collapse. Penrose and Hameroff's theory belongs here because its conscious event is the collapse; an experiment has excluded one specific version of the collapse idea, which critics take to make the theory on that version "highly implausible", while three of the experiment's authors stress in a preprint that Penrose's proposal as a whole was not excluded.
  - Rung 6 gist: Views here hold that something beyond physical dynamics is essential. Some would add a new influence on matter; others add nothing to how matter behaves, and those, on the site's own inference, sit beside the ladder and not at its top.
- "Nonlinearity, twice over". **DETAIL**. Gist: The same kind of dividing line appears twice: in everyday physics between systems whose effects add and systems that can switch, and in quantum physics between entanglement that a classical picture reproduces exactly and entanglement that it cannot. The site's own inference is that anything distinctive about entanglement lies beyond the second line, at rung 4 or above; the section lists three limits on that claim.
- "Which theories need which rung". **CORE** (informed level; "this site's reading").
- "Where this leaves the question". **CORE**.
- "Claims and their status", "Explore further". **APPARATUS**.

### 5. Narrative

- **Opening.** The lede is abstract. The thread note is good ("This page gives the two readings an address"). The real hook is the placing procedure, "Ask four questions in order and stop at the first 'no'", with its pendulum clock; it deserves to come before the diagram.
- **Why it matters.** Stated well, once: "The seed question asks whether rungs 0 and 1 can do what rung 4 is hypothesized to do." Protect this sentence; it is the clearest paraphrase of the whole question anywhere in the part.
- **Four passes over the same seven rungs.** Figure, table, procedure, then seven subsections. The table repeats the figure's first two columns exactly, and in the opposite direction: the figure runs from rung 6 down, the table from rung 0 down, one directly under the other.
- **The page is at its best in the first sentence under each rung** ("Free motion carries what is already there."). These seven sentences already are a plain layer. Nothing in the layout tells a reader so.
- **Where it sags.** "Nonlinearity, twice over", and above all its paragraph "Three limits apply", is the hardest passage in the part and stands between the rungs and the payoff table. The plan asked this page to "Keep proofs and detail for the Physics part and link to it." The page runs to about 2,800 words against about 1,500 planned.
- **Two transitions break for a non-specialist.** Rung 1: a spring "entangles two particles", then "A beam splitter cannot entangle classical light", with no word on why two linear couplings differ (D16). Rung 3: "Rung 3 is not enough by itself: in patients left unresponsive by brain injury, cortex tends to fall silent after an input", with the step that makes this an argument missing (D15).
- **The ladder is drawn as one cumulative climb, and the text says otherwise.** "Each rung adds one ingredient to those below." But rung 3 adds two (closing the loop and an energy supply); rung 4 is reached "from rung 1", not from rung 3; and "views of the second kind sit beside every rung rather than above rung 5". The figure draws the quantum line between rungs 3 and 4. A careful reader will ask whether a quantum computer must first be a living cell.
- **Ending.** Lands. "the live disagreement is about which higher rung is needed" hands over cleanly to the next page.
- **Role.** The page is both the map and a compressed preview of Part II and of the theories page. Saying so ("this is the map; the proofs are in Physics") would license a general reader to skip the detail.

### 6. What a specialist would want that is missing, buried or imprecise

- **What kind of ordering this is.** The lede says systems are ranked "by what their dynamics lets the parts do", but the quantum rungs are defined by states and measurements as well: rung 1 is quadratic energies "acting on Gaussian states... measured in position and momentum", and linear optics with single photons counts as rung 4. By the placing procedure, the two photons of a Bell experiment in flight are rung 0, while Bell experiments are the example for rung 4. The ladder is the site's own device ("not a classification found in the literature" is said only of the procedure); neither the lede nor the claims table gives the ladder itself a status.
- **Rung 4 has two criteria.** "no classical model reproduces locally or efficiently" joins nonlocality and hardness of simulation, and the page itself shows they come apart for qubits: "is an analogy, not literally nonlinearity, and there simulable does not mean local". It does not say on which rung a circuit that violates a Bell inequality yet is efficiently simulable sits.
- **No home for nonlinear, closed-loop, undriven systems.** Rung 2 is named "open-loop", but the procedure sends any system without "energy flowing through" to rung 2, which would include a conservative chaotic system or a gas of colliding balls.
- **Passive and active linear coupling.** The distinction that reconciles the spring with the beam splitter is on the toy-model page ("this linear coupling is not passive: it contains pair-creating terms") and not here.
- **Standard names.** The quantum line is the boundary the literature discusses as non-Gaussianity and, for qubits, non-stabilizer resources; neither name appears.
- **The theory table is a selection.** It tabulates seven entries; the theories page treats ten, including the life-based theories that the home page counts among those that exclude linear coupling. This page does not say it is a selection.
- **"Strictly linear system"** in the table means linear with coupling (rung 1), not the "strict reading" (rung 0) (D14).

### 7. Recommendations

1. **[add] "In plain words" above "In brief".** Proposed: "Think of a ladder. On the bottom rung the parts of a system never affect one another. On the next they do, but only in ways that add up. Higher rungs add switching; then feedback with a steady supply of energy; then quantum behavior that no classical model can copy; then changes to quantum theory itself; and last, something beyond physical dynamics. The question this site started from asks whether the two bottom rungs can do what the quantum rung, rung 4, is thought to do. Which rung each theory of consciousness needs is the site's own reading of those theories."
2. **[layer] Mark the gist that already exists.** Style the first paragraph under each rung heading as that rung's gist and mark what follows as "Detail". Mark "Nonlinearity, twice over" as "Detail, for specialists" with the gist from item 4 and the line "Skip to 'Which theories need which rung' without losing the thread".
3. **[add] A short note after the figure, "How to read the ladder",** built from the page's own sentences and labeled Project inference: the ladder is the site's ordering; rungs 2 and 3 are the classical climb and rungs 4 and 5 the quantum one, both starting from rung 1 ("Reaching it from rung 1 takes a non-Gaussian ingredient"); some rung 6 views stand beside the ladder; on the quantum rungs the states and measurements count as well as the dynamics. It needs the same sign-off as any other inference.
4. **[add] One plain sentence for each theory at first mention,** taken from `docs/consciousness/theories.md`: workspace theory (a content becomes conscious when it is broadcast brain-wide, in an all-or-none "ignition"); recurrent processing (conscious seeing begins when higher visual areas feed activity back to lower ones); integrated information theory (consciousness belongs to a system whose parts constrain one another in a way that cannot be split into independent pieces). Add a footnote to the table: "strictly linear" here means linear with coupling, rung 1; and say that the table is a selection of the ten theories treated in Part III.
5. **[signpost] Tidy the opening block.** Put the placing procedure before the figure, or at least before the table; reverse the table to run from rung 6 down like the figure, or move it into a "Read this figure as text" disclosure; correct the caption's pointer (D13); add the visible "Enlarge" control and a narrow variant of the figure, which is in effect a seven-row table drawn at 11 units.
6. **[signpost] Bridge the two broken transitions without rewriting** (D15, D16): after the rung 1 paragraph, a bracketed pointer to the toy-model note on passive and active coupling; after the rung 3 sentence, a pointer to the theories page, which supplies the missing step ("Bistability, the tendency of cortical neurons to fall silent after brief activation, is nonlinear").

---

## docs/question/answers.md

### 1. Plain takeaway

Answers to the question fall into four families, according to what each says must be added to matter in motion before there can be experience: nothing; the right organization of ordinary, non-quantum parts; quantum entanglement; or something beyond physical mechanism. The page's main results are the site's own reasoning: a demand for entanglement cannot be a claim about what is computed, so it must be a claim about material, about what counts as the same computation, or about speed; and the claim that entanglement is enough would put experience almost everywhere unless it says which entanglement counts. The page also sets a test, again the site's own, that recurs throughout: an added ingredient must predict something new or explain experience itself.

### 2. Reading level now

- Lede: **general**, the most accessible in the part. Evidence: "what they say must be added to matter in motion for there to be experience".
- "In brief": **informed**. Evidence: "Entanglement necessity conflicts with computational functionalism, since a classical computer can compute whatever a quantum computer computes".
- Body: **informed, with specialist stretches** in two disciplines. Physics and computer science: "With rational or algebraic amplitudes (the standard restriction), whatever it solves efficiently an ordinary computer can also solve, given enough time". Philosophy: the paragraph on Kim's exclusion principle, causal closure, compatibilists and difference-making accounts.

### 3. First wall

"In brief", second bullet, quoted in item 2. It joins two terms of art, a thesis name ("entanglement necessity") and "computational functionalism", and then adds "substrate", none explained in the bullet. A reader who skipped the previous pages is lost a bullet earlier, at "collisions are already nonlinear".

Terms used without plain explanation at first use:

- computational functionalism (in "In brief"; glossed only in the section on family 2)
- substrate (the page's hinge word; never glossed or linked to its glossary entry here; the home page's plain version is "what a mind is made of")
- non-recursive functions (inside a quotation)
- amplitudes ("rational or algebraic amplitudes")
- oracle ("idealized 'oracle' settings")
- ibits ("7.65 ibits against 11,452 for six specialized units")
- superselection rules, natural orbitals
- entanglement witness (in the evidence table)
- idle wheel (the image itself is never drawn)

### 4. Section map

- "In brief". **CORE**, informed level.
- "Contents". **APPARATUS**.
- "Four families, five theses" (table, figure). **CORE**.
- "Family 1: kinetic, linear mechanism". First paragraph **CORE**; the rest **DETAIL**. Gist: Read strictly this family describes parts that never interact, which create nothing between them, and coupling that only adds can only form weighted sums. Read loosely, matter in motion includes collisions, which go beyond adding and belong to family 2. One major theory may not rule out simple loops of copying units; stretching that to linear systems in the physicist's sense is the site's own inference, and critics call that theory's core claims untestable.
- "Family 2: classical organization". **CORE** (92 words).
- "Family 3: entanglement required, or enough". Opening paragraph **CORE**.
  - "Entanglement necessity". The four-step worked example **CORE**; the paragraphs around it **DETAIL**. Gist: With the standard assumptions, a classical computer can compute anything a quantum computer can, though perhaps far more slowly. So, on the site's inference, anyone who says consciousness requires entanglement must say that the material matters, or that the classical run is not the same computation, or that speed matters. Penrose and Hameroff's theory takes the first road, and what it requires is collapse, with entanglement as a means.
  - "Entanglement sufficiency". **DETAIL**. Gist: If entanglement were enough for experience, experience would be nearly everywhere: by one calculation an ordinary chemical bond holds some, though another group finds such correlations mostly classical, and whether a state counts as entangled depends on how the system is divided into parts. A defender must accept experience in every bond, as a form of panpsychism, or say which entanglement counts. And the entanglement that additive dynamics makes, tested by position and momentum, is matched by a classical model, which is why the site places what is distinctive about entanglement higher up the ladder.
- "Family 4: beyond physical mechanism". First paragraph and table **CORE**; the last paragraph **DETAIL**. Gist: Views that change physics must answer to it; views that add no local dynamics are not excluded by physics and predict little, and whether they can still explain anything is disputed; Levin's non-physical patterns sit between, with no mechanism of interaction given.
- "The idle-wheel test". First and last paragraphs **CORE**; the middle **DETAIL**. Gist: The test is the site's own, built from a philosopher's argument that one event does not need two complete causes and from a journalist's reply to Levin; philosophers dispute the underlying principle. Applied to loops: a looped network can be redrawn without loops and behave identically, and whether that sinks theories built on causal structure is disputed.
- "What would count as evidence". Table **CORE** (the site's reading); the paragraph after it **DETAIL**. Gist: The one claimed sighting of entanglement in a living brain, a 2022 MRI study, is disputed in print and has no reported independent replication.
- "Where this leaves the question". **CORE**.
- "Claims and their status", "Explore further". **APPARATUS**.

### 5. Narrative

- **Opening.** Yes: this is the page a newcomer would most want to read, and it comes third. Its lede and its figure need no physics.
- **Presentation undercuts the opening.** The first thing under the first heading is a table with a "Rung" column reading "1 if any kind counts, else 4 or 5". The friendly staircase figure comes after it.
- **A promise not kept.** "This page states each family as its proponents would". Family 1 names no proponent. The sufficiency thesis is illustrated by a conjecture about superposition, as the page itself notes. Two of the five theses read as positions the question creates, not positions anyone is shown to hold. Saying so plainly would strengthen the page.
- **Balance.** "This is the mainstream bet in neuroscience", and it gets 92 words. Family 3 gets about 740. The family that the home page says "has the evidence" has no example, and the classical theories tabulated on the previous page (workspace, recurrent processing) are not named here, so a newcomer cannot connect "family 2" to anything already met.
- **The staircase misdescribes family 4.** Caption: "The four families as steps, each adding something to the one below." Closing: "each of which must pass the idle-wheel test against the one below it". But the cards in the same figure say each family "Adds to matter in motion"; the page quotes Levin's view as one that "does not require quantum effects"; and the test as the page applies it takes classical neural dynamics as the baseline for entanglement and physics as the baseline for Levin's patterns, never entanglement as the baseline for family 4. The home page's map shows the three kinds of "more" side by side, which is the truer picture.
- **Back-to-back duplication.** The worked example ends with the three ways out; the next paragraph gives the same three in prose. The formula (substrate, same computation, speed) appears six times on the page: "In brief", figure, example, following paragraph, closing section, claims table.
- **The idle wheel is never drawn.** The section says what the test demands, not what an idle wheel is. The site's crisp definition is on another page: "a posit is an idle wheel if everything it explains or predicts survives its removal" (`docs/beyond/platonic-ingression.md`, which has its own section with the same title; a third page links there, not here).
- **Ending.** The strongest in the part. "Entanglement is two theses." should be protected. The handover to Physics is clean, but there is no recap of what Part I has now fixed.
- **Third appearance** of the Hameroff and Penrose quotation in three consecutive pages.
- **Reading texture.** This page, unlike its two neighbors, sets its citations without parentheses (38 of 57), so the rendered text runs on: "explains 0% of the variance toy model m09." (D17.) With four tables, a figure and a callout, it is also the page that suffers most on a phone.

### 6. What a specialist would want that is missing, buried or imprecise

- **The logic among the five theses.** The page description promises to show "how their theses constrain one another". It shows two consequences (necessity against computational functionalism; sufficiency and ubiquity). It never sets out which pairs can both be true: classical-organization sufficiency and entanglement necessity cannot; classical sufficiency and entanglement sufficiency can. A five-by-five table would do it, as a labeled inference.
- **A crosswalk to the standard taxonomy.** The page cites Chalmers 2003 for two positions and does not map its four families onto the familiar materialist, dualist and monist types. A philosopher will try to do this unaided and will notice that positions which reject the question's premise have no family.
- **"Substrate" does three jobs:** what a system is made of, the causal structure of the hardware (the integrated-information sense), and being alive (Seth). The home page's plain version fits only the first.
- **Who takes each exit?** The first exit has Orch OR. The second (the classical run is a different computation) and the third (speed) have no named holder here.
- **A sentence broader than its source.** "no quantum speed-up over classical probabilistic computers has been proved outside idealized 'oracle' settings". The research record's entry for the cited paper limits the point to quantum Turing machines "(in the unrelativized setting)" (`research/dossiers/C02.md`). To this reviewer's knowledge, unconditional separations have since been proved for restricted models such as constant-depth circuits, so a complexity theorist will want the qualifier "for general polynomial-time computation". The Verdict's wording is more careful. This is the reviewer's recollection, not checked against the record: verify before acting (D19).
- **The unnamed test.** "classical points moved by the same rule score 0.2712 on a standard entanglement test" is the Duan test, named on the toy-model page and not here. On the previous page a Bell test from the same model has a "classical bound" of 2, and staying below it means nothing non-classical was shown; here unentangled states score "at least 2", and going below it means entangled. Two thresholds of 2 that point in opposite directions, from one model on consecutive pages, will confuse an informed reader.
- **Audit trail.** Six Project inference labels in the body, three rows in the table. The four-family sorting itself, and the six types within family 4, are the site's own and carry no label.

### 7. Recommendations

1. **[add] "In plain words" above "In brief".** Proposed: "People who answer the question fall into four camps, according to what they say must be added to matter in motion before there can be experience: nothing; the right organization of ordinary, non-quantum parts; quantum entanglement; or something beyond physical mechanism. This page asks what each camp is committed to. Its main results are the site's own reasoning. A demand for entanglement cannot be a claim about what is computed. And the claim that entanglement is enough would put experience almost everywhere unless it says which entanglement counts. The page also sets a test used throughout the site: an added ingredient must predict something new or explain experience itself."
2. **[signpost] Figure first, table second, and two caption lines.** (i) "The steps are ordered by how far each family departs from matter in motion; they are not cumulative: as the cards say, each adds to matter in motion." (ii) A crosswalk drawn from the table's own "Rung" column: family 1 is rungs 0 and 1; family 2 is rungs 2 and 3; family 3 is rung 4, or rung 5 where collapse does the work; family 4 is rung 6, or rung 5 for a collapse law tied to consciousness, or no rung for views that add no dynamics. Say in one sentence why rung 5 appears twice (D20, D23).
3. **[layer] Mark the detail and supply the gists** from item 4 for: the amplitudes paragraph and the paragraph after the worked example (labeled "the same argument in prose, with the source for the point about speed"); the Orch OR paragraph; "Entanglement sufficiency"; the Kim paragraph and the unfolding bullet; the paragraph after the evidence table. The core that remains (table, figure, first sentence of each family, the four steps, the first and last paragraphs of the idle-wheel section, the evidence table, the closing) reads in about five minutes.
4. **[add] Two bridges.** Under "Family 2": "The theories on the previous page that ask for classical organization, workspace theory and recurrent processing among them, belong to this family; Part III sets out what each requires, and the evidence is weighed on 'The brain under anesthesia'." (Check the wording against `consciousness/theories.md` before use.) Under "The idle-wheel test": the picture (an idle wheel is a wheel in a machine that turns without driving anything; wording to be approved) and the site's own definition quoted from `platonic-ingression.md`.
5. **[defect] Parenthesize the 38 bare citations** (punctuation only; D17), and say in the lede's vicinity which theses have named proponents on this page and which are positions the question creates (D18).
6. **[add] Close the part.** Before the "Next" line, a short "Part I in one paragraph" in plain words, and the audit line: "Claims table: 8 rows (3 Established, 3 Project inference, 1 Contested, 1 Supported). Also the site's own: the four-family sorting; the reading of integrated information theory as extending to linear dynamics; the evidence table."

---

## Defects, reported separately

Errors, contradictions, undefined terms and broken transitions in existing text or presentation. Those in framing text (home page, part index, thread notes, captions) can be fixed in the coming pass; those in verified body text are for the owner to decide.

**Home page**

- **D1.** `docs/index.md`, "The argument in one picture", introduction: "Read broadly, it opens a contest among three things that could be added to matter in motion." The figure directly beneath uses "Read broadly: effects only add" for linear coupling, as do the part index, `readings.md` and `regimes.md`. The three-way contest begins only after both readings are set aside.
- **D2.** `docs/index.md`, hero note: "If a mind needed entanglement, warm matter would let it have only this: brief episodes, remade again and again." Finding 6 says "mostly short-lived in warm matter" and "Nuclear spins are the exception in principle", and marks the step as the site's reasoning. The note drops all three hedges, and does not say that re-preparation in the model is idealized.
- **D3.** `docs/index.md`, "How to read it". (a) The five status labels render as bars 9.5rem wide with the word at the left, on desktop and phone; the cause is the legend's grid in `docs/_sass/custom/custom.scss` (`ul.es-legend > li`), which stretches the label to its column. (b) "Each content page opens with its conclusions and ends with a table of its main claims." Two content pages have no claims table (`evidence/anesthesia.md`, `synthesis/open-questions.md`). (c) "Resting the pointer on a citation, a glossary term or a toy-model link shows the entry it leads to." The script switches previews off on touch screens, where the sentence still shows.
- **D4.** `docs/index.md`, "Ways in" and "How the site is organized". (a) "If you have an hour" lists six pages of about 23,600 words. (b) "Each part opens with the question it answers and closes with what it establishes." The statement sits on each part's opening page, and the Synthesis part has none. (c) The "Reading paths" link lands at the top of Explore, not at its "Reading paths" section.
- **D5.** `docs/index.md`, finding 3: "Entanglement is not where the line falls". No line has been introduced on the page.

**Part index**

- **D6.** `docs/question/index.md`: the page never quotes the sentence it is about; "What this part establishes" omits the results of the part's third page.

**Reading the seed question**

- **D7.** `readings.md`, thread note: "its words have to mean one thing at a time, and five of them do not". The five are never listed. The part index and the methodology name three words; the home page says "almost every word".
- **D8.** `readings.md`, "The sentence and what it asks": the section does not say what the sentence asks. The strict and broad readings, the page's main product, are introduced only in an "In brief" bullet and two table rows, and are absent from the claims table.
- **D9.** `readings.md`, "Three senses of 'kinetic'": "K1 stops being linear when bodies collide" and "linear in sense L1 below" use a term defined in the following section.
- **D10.** `readings.md`, L3: "On this reading, 'kinetic and linear only' means the chemistry of brains and the linear algebra of machines". Nothing on the page connects "kinetic" with chemistry; the glossary's K2 entry mentions chemical kinetics, the page's K2 only gases.
- **D11.** `readings.md`, "Explore further": "Before reading on, sort five systems by the senses above" stands at the end of the page; "The terms themselves, in plain words" points to glossary entries that restate the same codes at the same level.

**A ladder of dynamical regimes**

- **D12.** `regimes.md`, "The ladder at a glance": "Each rung adds one ingredient to those below." Rung 3 adds two, and the page's own text reaches rung 4 "from rung 1".
- **D13.** `regimes.md`, figure caption: "the table at the end of this page gives the detail". The table is followed by three more sections.
- **D14.** `regimes.md`, "Which theories need which rung": the column "Strictly linear system" is undefined, and its entries (a loop of copying units, for one) show that it means linear with coupling, rung 1. Everywhere else in the part "strictly" marks rung 0.
- **D15.** `regimes.md`, "Rung 3": "Rung 3 is not enough by itself: in patients left unresponsive by brain injury, cortex tends to fall silent after an input". The step that makes this evidence (that the silence is itself a nonlinear behavior of a rung 3 system) is on `consciousness/theories.md`, not here.
- **D16.** `regimes.md`, "Rung 1": a spring-like coupling "entangles two particles", then "A beam splitter cannot entangle classical light; it needs nonclassical light at its input", with no explanation of why two linear couplings differ.

**Four families of answer**

- **D17.** `answers.md`, throughout: 38 of 57 citations are set without parentheses, unlike `readings.md` and `regimes.md`, giving run-on sentences such as "a collision yields outputs that are products of its inputs Fredkin and Toffoli 1982". Two pages elsewhere share the fault (`beyond/consciousness-as-fundamental.md`, `beyond/selves.md`).
- **D18.** `answers.md`, lede: "This page states each family as its proponents would". No proponent is named for family 1, nor for entanglement sufficiency as the table states it.
- **D19.** `answers.md`, "Entanglement necessity": "no quantum speed-up over classical probabilistic computers has been proved outside idealized 'oracle' settings" is broader than the scope recorded for its source. Possible overstatement; verify (see item 6 of that page).
- **D20.** `answers.md`, figure caption and closing section: "each adding something to the one below" and "against the one below it" present the families as cumulative; the figure's own cards, the Levin quotation and the test's application say otherwise.

**Across pages**

- **D21.** Three words for loosening the question, never distinguished: "read broadly" (linear coupling; home figure, part index, `readings.md`, `regimes.md`), "read loosely" (collisions; `answers.md` "In brief" and figure) and "looser readings" (`readings.md`, closing). The home page's introduction uses "broadly" for the whole three-way contest, which is neither (D1).
- **D22.** The second of the three kinds of "more" is stated three ways that the site's own finding 3 shows are not equivalent: "Quantum states that cannot be divided into states of parts" (home, finding 2), "entanglement that no classical model reproduces" (`readings.md`, closing; also the objections page), "quantum non-separability" (`answers.md`, closing). The first and third include the Gaussian entanglement that, on the site's account, a classical model does reproduce under position and momentum measurements.
- **D23.** Collapse theories sit on a seam. In `regimes.md` rung 5 is drawn in the quantum color and holds "Orch OR; consciousness-collapse models". In `answers.md` Orch OR is discussed under family 3, while family 4's row reads "5 for a collapse law" and its thesis is "Some ingredient outside physical dynamics is required", which a change to the dynamics is not. Neither page says that rung 5 belongs to two families or why.

---

## Part-level

### The story these pages tell

The site starts from one sentence, which asks whether matter that only moves and whose effects only add up could produce consciousness, or whether that needs what only quantum entanglement seems to offer. Looked at closely, the sentence's key words each have several meanings, and at its strictest it describes parts that never affect one another, where physics says nothing new can arise. To keep track, the site sorts every kind of physical system onto a ladder of seven rungs; the question's own territory is the bottom two. Once those are set aside, what remains, on the site's own reading, is a contest among three kinds of "more": ordinary organization with switching and feedback, quantum entanglement, and something beyond physical mechanism. The answers people give fall into four families, and the site adds a test for every added ingredient: it must predict something new or explain experience itself. The home page reports where all this ends: seven findings, the last of which is that the question is open.

### Does the order serve the story?

Mostly. Words, then a map, then positions is a sound chain, and each page's thread note hands over to the next cleanly. Two things work against it.

- The newcomer's first click from the home page leads to the part index, whose second paragraph is a wall, and then to `readings.md`, the most catalog-like and least inviting of the three pages. The page a newcomer would enjoy, `answers.md`, comes third.
- The story's real first beat is missing from all five pages: who asked, and the admission that the question is not well formed as written.

Reordering the pages is not needed and would disturb the thread notes and cross-references. Let the part index carry a plain overview of all three results, with the four-families figure, so that a general reader has the destination before the vocabulary; and let `readings.md` put its two readings first.

### Repetition and inconsistency across the pages

- **Verbatim repetition on consecutive pages.** The Hameroff and Penrose quotation ("a sequence of discrete events...") on all three content pages; Levin's billiard-ball sentence, Strogatz's "sum of its parts", the Prigogine sentence with its caveat and the 0.2782 nats figure on two; "The seed sentence is short, and almost every word in it can be read in more than one way." on the home page and the part index. Since nothing verified may be cut, the least that can be done is to stop the repetition surprising the reader: let each thread note say what returns from the previous page and what is new. The owner may also wish to decide whether deleting an exact duplicate counts as rewriting.
- **One conclusion, many packagings.** The three kinds of "more" close the home page's map, finding 2, `readings.md` and `answers.md`, with the middle term worded three inconsistent ways (D22). The three exits for entanglement necessity appear in the home figure, finding 4, and six times on `answers.md`.
- **Vocabulary drift.** Broadly, loosely, strictly (D21); "seed question" and "seed sentence" used interchangeably, the first as a label on a sentence that is not a question; "substrate" against "what a mind is made of".
- **Pictures that disagree about shape.** The home page's map shows the three kinds of "more" side by side. The ladder and the staircase each draw a single cumulative climb that their own pages' text qualifies (D12, D20), and collapse theories sit on the seam between two families (D23).
- **The plain layer and the glossary are not where the wall is.** On all three content pages the terms first appear in the lede or "In brief" and receive their glossary link only at first use in the body, 38 to 107 source lines later; "substrate" and "nonlinear" are never linked on these pages; the home page and the part index have no glossary links at all. Previews of glossary entries are switched off on touch screens.
- **Labels and tables do not line up.** Across the three content pages the body carries 13 Project inference labels and the claims tables 7 such rows. The home page tells a doubter to "check the claims labeled Project inference first"; someone who does so from the tables misses, for one, the three-way contest that `readings.md` marks as the site's inference and that organizes everything after it.
- **Length.** The three content pages run to about 2,770, 2,800 and 2,990 words against 1,600, 1,500 and 1,700 planned. The remedy available is layering.

### Worth protecting

- The hero question, and a graph that is the site's name drawn from data.
- The thread notes, and the closing sections that land ("Entanglement is two theses.").
- The three worked examples (dominoes and thermostat; placing a system on the ladder; the four steps on necessity), and the plain topic sentence that opens each rung and each family.
- The candor: "examined and not endorsed", the Project inference label, the "If you doubt the site" route, and the self-critical question the site asks of itself ("Does family 2 pass it against family 1 by the same standard it applies to families 3 and 4?").
- One color code for the families across all three diagrams.

### The five most valuable changes for this group of pages

1. **Add a plain layer and depth markers, by splitting and labeling, never rewriting.** An "In plain words" block above each "In brief" (texts supplied above); a plain answer under the home page's hero; "Detail" markers with the one-line gists supplied in each section map; the existing first sentence of each rung, family and sense set apart as its gist. Do not fold the detail away by default: auditors need it visible and other pages link into it.
2. **Rewrite the two framing pages around the true opening of the story.** Who wrote the sentence and from what sources; that as written it is not well formed; that the question offers two options and the real choice is among three. Quote the sentence on the part index. Make "Ways in" audience-first, with honest times and a door for the reader with no background. Re-layer the seven findings and give each the status the Verdict already assigns.
3. **Re-center `readings.md` on the two readings every later page uses.** State strict and broad in prose before the catalog; mark the catalog as reference; give each coded sense a heading and an anchor so that it can be linked and previewed.
4. **One vocabulary, one logic for the pictures, one audit line.** A vocabulary box on the part index (strict, broad, looser; rung; family; necessity and sufficiency; idle wheel); a single wording for the second kind of "more"; a "how to read" note on the ladder and on the staircase with the crosswalk between rungs and families; a status for the ladder and the family sorting as the site's own devices; and under each "In brief" a line that counts the page's claims by label and lists the inferences marked only in the text.
5. **Make the diagrams and small furniture work at every width.** Narrow variants of the three diagrams; a visible "Enlarge" control and a "Read this figure as text" disclosure; glossary links at first appearance, with a distinct style and a tap-to-show definition on touch screens; source citations set quieter than navigation links and, on `answers.md`, in parentheses; the status legend's stretched labels; and the "On this page" rail on laptop widths (it now appears only from 1440 px).
