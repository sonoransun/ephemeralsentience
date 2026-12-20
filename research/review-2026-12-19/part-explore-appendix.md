# Review: the Explore part and the Appendix

Reviewer's report on ten pages: `docs/explore/index.md`, `docs/explore/lab.md`, `docs/explore/trails.md`, `docs/explore/questions.md`, `docs/appendix/index.md`, `docs/appendix/methodology.md`, `docs/appendix/toy-models.md`, `docs/appendix/objections.md`, `docs/appendix/status.md`, `docs/appendix/glossary.md`.

**What was read.** All ten pages in full, top to bottom (about 33,300 words of text). For cross-checks: the README; the home page; the Physics and Synthesis part pages; the "Explore further" sections of two content pages; the site stylesheet (`docs/_sass/custom/custom.scss`) and reading-aid script (`docs/assets/js/ephemeral.js`); the site configuration; the header and parameter block of each of the twelve model files; `models/README.md`; and the research record's entries for the 84 sources named on the trails page.

**What was seen rendered.** Captures already in the scratchpad: the Explore index at 1440 px (three captures), the top of the glossary, and one content page for comparison. The other eight pages were not rendered for this review. Remarks on their look are inferred from the Markdown, the stylesheet, the script, and the built HTML and search index of the scratchpad copy of the site.

**What was checked by counting.** Word counts are approximate (Markdown with link targets removed). Three things were recounted from the sources: the claims-table rows of all 32 pages that have one (260 rows: 89 Established, 72 Supported, 31 Contested, 6 Speculative, 65 Project inference, three rows carrying two labels); the 800 internal links and anchors on these ten pages (all resolve, by an approximation of the site's rule for heading anchors); and the names and starting values of the fifteen constants that the experiments page tells readers to change (all are in the model files as written). Counts of how many pages use a term are whole-word searches of the 51 pages other than the reference list. No site tool and no model was run, and nothing in the project was modified.

**How the provenance rule was applied.** The four Explore pages and the Appendix index are treated as framing text that may be revised. The bodies of Methodology, Toy models, Objections, Status and the Glossary are treated as text that will not be rewritten: recommendations for them add layers, signposts and tables, or change the order and presentation of what is there.

**Judgment in one paragraph.** These ten pages are the site's toolkit and its conscience, and they are honest to an unusual degree: the checking is described without flattery, the limits are stated, and the objections concede before they answer. But they are written for the people who made the site. The general reader's one indispensable tool, the glossary, is the 51st page of 52, is plain for somewhat under half its entries and hardest for the very words of the seed question, and is not mentioned on any Explore page. The promise to the auditor, that the work can be rerun and errors reported, cannot be acted on from the published site, which nowhere gives the address of its repository. The two trust pages that every page's footer links to open at auditor level and bury what a reader wants under a session-by-session log that is told twice. The reading paths offer nothing between a thousand words and nineteen thousand. And the site's design stops at the Synthesis part: eight of these ten pages use none of its set pieces (cards, callouts, thread notes, worked examples). Nearly all of this can be mended by adding and re-presenting, without touching a verified sentence.

---

## docs/explore/index.md

### 1. Plain takeaway, and what the page is for

The page has two jobs. It is the site's switchboard: twenty reading paths, sorted by time, by field and by question. And it is the skeptic's starting point: four ways to check the site.

Takeaway for a general reader: You do not have to read the site from start to finish. This page offers shorter routes chosen by how much time you have, what field you come from or what question you arrived with, and none of them is the whole argument. It also tells a doubting reader four ways to check the site, from reading the labels on its claims to running its programs.

### 2. Reading level now, and who is served

- Lede: **general**. Evidence: "The six parts of this site make one argument and are written to be read in order. This part is for everything else".
- "In brief": none. The three cards do that job, at general level.
- Body, path labels: **general**. Evidence: "Is everything entangled with everything since the Big Bang?"
- Body, path contents: **informed to specialist**. Evidence: "with the monogamy section of" one page "underneath it"; "especially its sections on dependence on the division into parts".
- "Check it yourself": **specialist (auditor)**. Evidence: "From the root of the repository, `python3 tools/claims_register.py --status "Project inference"` prints every claim".

By audience:

- (a) General reader: served by the eleven questions in "By the question you brought", which are the best thing on the page, and by nothing else. There is no path for a reader with no background. The six entries under "By where you are coming from" each assume a discipline. The glossary is not mentioned.
- (b) Informed reader from another field: well served. This is the page's real audience.
- (c) Specialist: gets a sensible first page, but no pointer to what the site most wants a specialist to check. That list exists, by discipline, in the "Outside review" table at the foot of `status.md`, and this page does not link to it.
- (d) Auditor: "Check it yourself" is the right idea in the right order of effort. Two of its four routes, and half of a third, need files that the published site gives no way to obtain (see item 6).

### 3. First wall

For a general reader the wall is the second path: "Reading the seed question for the vocabulary." followed by two physics pages "for the two halves of the physics". "Seed question" is a coinage from the home page that this page never explains, and "the two halves" names nothing a newcomer can picture. The practical wall comes later and is absolute for a non-programmer: "From the root of the repository".

Terms used without a plain explanation at first use:

- seed question
- monogamy ("the monogamy section")
- "the division into parts"
- free energy ("for where the free energy comes from")
- "the yardstick" (meaning the six requirements, which are not named)
- provisional ("Two pages in this area are provisional")
- m06, m09 (model codes, before any model has been introduced)
- "the root of the repository", "claims register"

### 4. Section map

- Opening paragraph and three cards. **CORE**.
- "Reading paths" (H2), with its one-paragraph introduction. **CORE**.
  - "By the time you have" (H3). **CORE**, with wrong sizes (item 5).
  - "By where you are coming from" (H3). **CORE** for informed and specialist readers; nothing here for a general reader.
  - "By the question you brought" (H3). **CORE**; the best door for a general reader.
- "Check it yourself" (H2). **DETAIL** for a general reader, core for an auditor. Gist: The site labels how firm each of its claims is, its own numbers can be recomputed with freely available programs, and its sources are listed so that anyone can look them up; this section says how to do each.

### 5. Narrative

- **Opening.** Clear and honest, but it defines the part by what is left over: "This part is for everything else". It never asks the reader who they are, which is the one question a switchboard should open with.
- **Order.** The three cards for the sub-pages come first, yet a newcomer needs the paths first and the experiments, trails and discussion questions only after some reading. The page's own two sections, the paths and the checks, have no card and no entry in the sidebar: a reader who wants "reading paths" must know they live under "Explore".
- **The time labels are wrong, and there is a hole in the middle.** By my count the ten-minute path is about 1,000 words, which is fair. The hour path is six whole pages: about 23,600 words, or 19,300 without contents lists, claims tables and "Explore further". At 230 words a minute, an ordinary speed for easy prose, that is 85 to 105 minutes, and this is not easy prose. The afternoon path is about 40,000 words of body text, which is a fair afternoon. So the page offers 1,000 words, then twenty times as much, and nothing between.
- **Each path is a sequence written as a paragraph.** The page says "Each path is a sequence of pages with a reason for the order." Rendered, each is a block of running text in which every other phrase is a link (four to six links in three or four lines). The order, which is the point, is carried only by "then" and "and on to".
- **The ten-minute path leads a newcomer into code.** Its second stop is the Verdict's "In brief", where the third bullet reads "Chain-like (L2) and collision-based (K1) readings lead instead to the open question". The path's own closing sentence, "You will know what the site concludes and what it could not settle, but not why.", is exactly right and worth protecting.
- **Three routing systems, no cross-links.** The home page's "Ways in" (seven routes), this page (twenty) and the trails page (eleven "On this site" lists) all route readers through the same pages. By my matching, seven of the eleven questions here have a trail on the same theme under a different name ("Could a computer be conscious?" and "Machines and moral uncertainty"; "Could experience be held in something that lasts?" and "Keeping and paying"), and two more are partly covered by one. Neither page points to the other.
- **Ending.** "Check it yourself" builds well, by effort, and its opening line is good: "The site is built so that a skeptical reader has somewhere to start." Then the last sentence hands the reader on to Methodology for how to report a mistake, and Methodology has no address to give (EA1 below). The chain ends in a dead end.
- **Look.** Three cards in a two-column grid leave the third alone on a second row beside an empty space. The three definition lists (twenty entries in one style) are tidy but undifferentiated: nothing marks length, level or a recommended start. The page has no contents list, so it gets no "On this page" rail.

### 6. What a specialist would want that is missing, buried or imprecise

- **Where the site's own inferences in my field are.** Each discipline path should end at the matching row of `status.md`, "Outside review", which names pages and a claim to "Check first". At present a physicist is told to "Run the toy models", which will teach a physicist nothing, and is not told which of the site's inferences a physicist should test.
- **What the path leaves out.** Only the neuroscience path says so ("Two pages in this area are provisional and say so at the top."). The others do not say what a specialist will not find.
- **An overstatement in the auditor's section.** "Every number that does not come from a cited source comes from one of twelve programs that need only Python." Other pages say otherwise (EA2).
- **No way to get the files, and no picture of success.** The four commands are given without the repository's address and without a line of expected output.
- **Size of the programs.** "Twelve short programs": the files run from 645 to 1,165 lines (EA4).

### 7. Recommendations

1. **[framing] Add the two paths that do not exist: "New to all of this" and "Checking the work".** Put them first. Draft for the first: the seven findings on the home page in their short forms; then the six part pages (five of which end with "What this part establishes"; about 3,400 words in all); then the opening and "In brief" of the Verdict; then the table at the head of Open questions; with the glossary's starter words open beside it (see the glossary section). Draft for the second, which follows the first row of the "Outside review" table: Status, "At a glance"; Methodology, "What the process can and cannot guarantee" and the labels section; the Verdict's claims table, starting with its three Project inference rows; one citation followed to its record; one model run and one experiment; Objections, "About the method".
2. **[framing] Rebuild "By the time you have" on depth, with honest sizes.** Ten minutes (about 1,000 words, as now). Half an hour: the top layer only (opening, "In brief", "Where this leaves the question") of the six pages of today's hour path, about 2,800 words by my count, re-pointed at each page's plain-language opening once that exists. Two hours: those six pages in full (about 19,000 words). An afternoon (about 40,000). Print the page count and word count beside each label.
3. **[defect] Make "Check it yourself" something a reader can do.** Give the repository's address at the head of the section and how to download it without git; say what a successful run prints; replace "Every number that does not come from a cited source comes from one of twelve programs" with the fuller statement on `objections.md` ("or from arithmetic shown on the page") plus a mention of `tools/bell_matrices.py`; say what size the programs are.
4. **[signpost] Set each path as numbered steps with its reason beside each step**, and mark every step with the layer to read (top of page, whole page) and the level. End each discipline path with a link to its "Outside review" row; end each question path with a link to its matching trail.
5. **[framing] Give the page's own two sections a door.** Either make "Reading paths" a page of its own, first in the Explore menu, or add cards for "Reading paths" and "Check it yourself" (in-page links) so that the grid has an even number of cards and the sidebar's "Explore" stops hiding the paths. Add a part question and a thread note, as the argument parts have, and one sentence that separates the three words the site uses for a route: a "way in" (home page), a "path" (through this site), a "trail" (on into the sources). Say also that the part "Explore" is a different thing from the "Explore further" section that ends each content page, and that its experiments, trails and questions collect and extend those sections.
6. **[add] One line under the lede for the stuck reader**: where the glossary is, that resting the pointer on a linked term shows its entry, and that "Project inference" marks the site's own reasoning. The page has no link to the glossary at all.

---

## docs/explore/lab.md

### 1. Plain takeaway, and what the page is for

The page is a lab notebook: one experiment for each of the twelve programs, in the form predict, change one number, compare; then seven larger projects.

Takeaway for a general reader: The site's physics claims come with twelve programs that anyone with the free Python language can run. For each one this page asks you to guess a result, change one number and compare; every change listed was tried before it was written down, and a self-test that fails after your change is usually telling you which assumption you broke. The larger projects at the end have not been tried and promise no result.

### 2. Reading level now, and who is served

- Lede: **general**. Evidence: "Reading their output checks the site; changing them teaches more."
- "In brief": none.
- "Before you start": **informed** (it assumes a terminal). Evidence: "From the root of the repository:".
- The twelve experiments: **informed to specialist**. Evidence: "Squeezed light with squeezing r = 1 gives 0.4338 nats. What does r = 0.5 give? The rule is ln cosh r."
- "Larger projects": **specialist**. Evidence: "Add the non-Gaussian measurement described on" another page, "displaced photon-number parity".

By audience: (a) a general reader can in fact use this page without installing anything, as a quiz, because each outcome is folded away under "What happens"; the page never says so, and the questions are put in units the reader has not met. (b) An informed reader who can run Python is the true audience and is well served. (c) A specialist will find the changes trivial and the "Larger projects" the interesting part; those are at the bottom, unranked. (d) An auditor gets what is most valuable here, deliberate breakage with the failure explained, but not the names of the checks that fail.

### 3. First wall

Practical wall, before any experiment: "From the root of the repository:". The site does not link to its repository (EA1). Conceptual wall, in the second experiment: "Squeezed light with squeezing r = 1 gives 0.4338 nats. What does r = 0.5 give? The rule is ln cosh r." Three unexplained things in twenty-two words: squeezed light, nats, and a formula given as "the rule".

Terms used without a plain explanation at first use (several are explained on `toy-models.md`, which is five pages later in reading order and is not linked from the experiments):

- nats
- entanglement entropy
- squeezed light, and the parameter r
- qubit
- concurrence ("mean concurrence 0.0368")
- CHSH test
- fermions
- period-doubling cascade, Feigenbaum's constant

The page has no glossary links.

### 4. Section map

- "Contents". **APPARATUS**.
- "Before you start". **CORE**.
- "m01: does motion alone ever entangle?" **CORE** (home page finding 1).
- "m02: is brighter light more entangling?" **DETAIL**. Gist: A device that only mixes two light beams cannot make them entangled out of ordinary laser light, however bright; it only passes on a special quality that the light already had.
- "m03: can scrambling each side change what they share?" **DETAIL**. Gist: Acting on each of two entangled partners separately can change their state beyond recognition, but in this model it never changes how entangled they are.
- "m04: how much entanglement can a region hold?" **DETAIL**. Gist: Entanglement between a region and its surroundings can grow through motion alone, up to a ceiling set by the region's size, and a smaller region fills sooner.
- "m05: what does renewal buy?" **CORE** (the site's name).
- "m06: where is the edge between two memories?" **CORE** (finding 3).
- "m07: can more tries beat a bound?" **CORE** (what marks entanglement off from ordinary correlation).
- "m08: why not compute the constant to more digits?" **DETAIL**. Gist: The limit on how precisely the program can compute a famous constant comes from the computer's arithmetic, and the program reports only the digits it can vouch for.
- "m09: how big does a loop-free copy have to be?" **CORE** (function against substrate).
- "m10: does more squeezing ever break the bound?" **CORE** in substance (finding 3), written at **DETAIL** level. Gist: A simple "adding" process can make as much entanglement as you like, yet with the simplest kind of measurement the pair never beats the score that an ordinary classical system can reach.
- "m11: at what size does pairwise entanglement disappear?" **CORE** (finding 6, and "everything is entangled").
- "m12: can cooling entangle nuclear spins?" **DETAIL**. Gist: Cooling lines up nuclear spins without entangling them; in this model only a specially prepared state, like that of hydrogen made cold, crosses the line.
- "Larger projects". **DETAIL**. Gist: Seven bigger changes to the programs are suggested for readers who can code; none has been tried here and no outcome is promised.

### 5. Narrative

- **Opening.** The best opening in this group. "Reading their output checks the site; changing them teaches more." tells the reader in ten words why the page exists.
- **The teaching design is the strength.** Predict, change, reveal; outcomes that were actually run; and the instruction "Read a failed check as a result." Three experiments (m04, m06, m12) break a self-check on purpose and explain what the failure means. This is worth protecting exactly as it is.
- **Order.** m01 to m12 is the order in which the programs were built. It is not the order of the argument and not the order of difficulty. Nothing says which three to do if you will only do three, or which need no physics (m07, m06 and m09 need none).
- **Why it matters is left to a link.** Each experiment ends with "See" and a page. Several never say in a sentence what the result has to do with the site's question (m03, m04, m08). The experiment on m08 turns out to be about computer arithmetic and has the weakest tie of the twelve; its last line, "The constant is exact; the computer is not.", is a pleasure, but it answers a question no reader of this site arrived with.
- **Ending.** The page stops on a note about coding conventions. Nothing gathers up what twelve experiments have shown, and nothing repeats the hedge that the model pages are careful about: these programs show pieces of physics and say nothing about brains.
- **Sequence across pages.** In reading order this page is 43rd and `toy-models.md`, which describes the apparatus and defines the units, is 48th. The experiments link to the content pages and never to their own model's entry (`toy-models.md#m05` and so on), and the model entries do not link back to their experiment.
- **Repetition.** The same three-line run block appears here and on `toy-models.md`, and overlapping blocks of commands on the Explore index, Methodology, Status and in the README. The twelve changes also appear, without their outcomes, under "Try it" on the content pages (for example four of them on `physics/create-carry-dilute.md`). The page does not say that it is the collected and answered version of those.
- **Look.** Twelve identical blocks of plain paragraphs with bold "Predict." and "Change". The stylesheet defines a green "Try it" callout (`blockquote.try`) for exactly this and no page uses it. The page has no pictures, though thirteen charts of these models' output exist and each would serve as the "before" picture of its experiment. Each change is set as inline code inside a serif sentence, where it wraps badly and cannot be copied with the copy button that code blocks have.

### 6. What a specialist would want that is missing, buried or imprecise

- **Which check fails.** "One self-check now fails, the one comparing the early growth rate with theory." and "Three self-checks fail, all of them tests of numbers the model expects at 310 K" describe the checks without naming them, so the reader cannot confirm that the same ones failed.
- **Where to look in the output.** `toy-models.md` gives the key under which each number is printed; this page gives none.
- **Where the numbers to change are.** "Each model keeps its adjustable numbers in capital letters near the top of the file". In the files the parameter block starts between line 90 and line 160, after a long header comment, and several constants (for instance `TRAP_W2`) carry no comment. "Search the file for the name" would be truer and quicker.
- **Three loose statements** in text that no second reader has checked (EA5, EA6, EA7): "about ten protons in a million are aligned with the field"; "a one-bit memory, which no linear system has"; and "lifetimes" for what the model page's table calls "death times".
- **Run times and the version tested.** Not given (the README says Python 3.15).
- **"Larger projects" have no entry points.** None names the function or section of the file where the change would go.

### 7. Recommendations

1. **[defect] Say where the files are and what they are.** First line of "Before you start": the repository's address, how to download it as an archive, and how to open a terminal in the folder. Say that each model is one file of several hundred lines and that the number to change can be found by searching for its name. Add a five-line sample of what a model prints.
2. **[add] Say that the page works three ways, and add two plain lines to each experiment.** "Three ways to use this page": as a quiz with nothing installed (guess, then open "What happens"); by running and changing; by building one of the larger projects. Then, on each experiment, one line before "Predict" that states the question in plain words, and one line after the outcome that says what it means for the site's question. Both can be drawn from the first paragraph of the same model on `toy-models.md` and from the home page's findings, so they make no new claim.
3. **[layer] Put a menu table at the top and group the twelve by the argument.** Columns: the question in plain words; the finding or page it bears on; level (no physics needed, some, specialist); whether a check fails on purpose. Mark three to start with. Then set the twelve under four headings that use the site's own vocabulary: where entanglement comes from (m01, m02, m03, m04); what entanglement does and does not show (m07, m10); why it does not last (m05, m11, m12); why "linear" is the line (m06, m08, m09). Keep every existing anchor.
4. **[add] A box of "Words and units on this page"** under "Before you start": nat, concurrence, the squeezing parameter r, the CHSH score, qubit, one line each, linked to the glossary or to `toy-models.md`. Add to each experiment a link to its model's entry, and to each model's entry a link back. Name the checks that fail.
5. **[layer] Use the site's own components.** Set each experiment in the "Try it" callout; show the model's existing chart as the picture to predict a change in; put each before-and-after change in a code block.
6. **[defect] Three wording repairs** (this is framing text): "an excess of about ten protons in a million" for m12; "a one-bit memory held in two stable states" for m06; and one sentence that reconciles "four nodes for every step it covers, plus one" with the model page's "three more units for each further step".

---

## docs/explore/trails.md

### 1. Plain takeaway, and what the page is for

The page is a set of eleven curated reading lists. Each gives the site's pages on one theme, in order, and five to eight sources with a line on each.

Takeaway for a general reader: No one should start from the site's list of nearly nine hundred sources. This page picks eleven themes and for each says which pages to read in order and which few sources to read first, putting a claim beside its critic where there is a dispute. Each source has been matched to a record of its publication; what the site says each one shows is on the pages named, not here.

### 2. Reading level now, and who is served

- Lede: **general**. Evidence: "The site cites nearly nine hundred sources, and no one should start with the reference list."
- "In brief": none. The one-line statement under each trail's heading does that job, at **general to informed** level. Evidence: "What entanglement is, why it is hard to keep, and whether any has been found in living tissue."
- Body, the source notes: **informed to specialist**. Evidence: "Gaussian processes can be simulated efficiently, entangling ones included."

By audience: (a) a general reader can choose a trail from its one-line statement but cannot tell which source on it is a book for the public and which is a research paper. (b) An informed reader is the audience and is served well. (c) A specialist gets a sound first list and would add a few sources the site already cites (item 6). (d) An auditor is told that every source was "checked against the publication's record" and is not told, at the point of recommendation, which ones the site did not read in full.

### 3. First wall

The first source list: "the form of Bell's theorem that experiments can test", then "one of the three loophole-free tests of 2015, with electron spins 1.3 km apart". The trail is called "From Bell to the brain", and the page never says who Bell was, what his theorem says or what a loophole is. A reader who skipped the "On this site" pages (and the page cannot make anyone read them first) has no footing.

Terms used without a plain explanation at first use:

- Bell's theorem; loophole-free
- decohere
- "a witness of entanglement"
- Gaussian (process, state, measurement)
- Orch OR
- the combination problem; the factorization problem
- the idle-wheel test
- squeezed states

### 4. Section map

A trail is apparatus by nature. The classification below says which trails carry the site's main line and which are side trails or specialist trails.

- "Contents". **APPARATUS**.
- "How to use a trail". **CORE**.
- "From Bell to the brain". **CORE** (the main line of the physics and the evidence).
- "The classical line". **CORE** (why "linear" matters).
- "When quantum is classical". **DETAIL**. Gist: The entanglement that the simplest "adding" dynamics can make is matched exactly by an ordinary classical model as long as only the simplest measurements are made; these papers show that, and one shows a measurement that escapes it.
- "Unity and its rivals". **CORE** (the best case for entanglement).
- "Collapse and consciousness". **DETAIL**. Gist: Some proposals say a conscious moment is the collapse of a quantum state; an underground experiment excluded one simple collapse model, and what that means for the best-known such theory is read in two ways.
- "Anesthesia as an instrument". **CORE** (the evidence).
- "What is added?" **CORE** (views beyond mechanism).
- "Machines and moral uncertainty". **CORE**, and the most approachable trail.
- "Brief subjects". **CORE** (the idea behind the site's name).
- "Two books of 1979". **DETAIL** (a side trail). Gist: Two popular books of 1979, one finding the self in self-reference and one finding a single connected pattern in the new physics, and how their claims stand now.
- "Keeping and paying". **DETAIL**. Gist: Whether anything quantum can be kept for long, what keeping it costs, and where on Earth the means to pay comes from.

### 5. Narrative

- **Opening.** Good. It names a real problem (nine hundred sources) and a remedy. "How to use a trail" is short and practical.
- **The one-line statements are the page's strength.** Each trail opens with a sentence a newcomer can use to decide. They do not appear in the contents list, where the reader actually chooses, and several titles tell a newcomer nothing by themselves ("Keeping and paying", "The classical line", "What is added?").
- **No order is stated.** The trails roughly follow the six parts. The page does not say so, does not say which trail to take first, and does not rank them by difficulty.
- **Eleven look-alike blocks.** A numbered list of pages, a bulleted list of sources, eleven times, with no picture, table or change of rhythm in 2,300 words. The two halves of each trail are not joined: the lede says of each source that "what the site says about it is on the pages named", but no source note says which of the four or five pages that is.
- **No trail arrives anywhere.** A trail suggests a destination. None ends with a sentence on where the question stands at the end of the reading, though each theme has claims with status labels on the pages listed.
- **Ending.** The page stops after the last source of the last trail.
- **Repetition.** Each "In the sources" list overlaps the "Sources to start with" lists at the foot of the pages it names; each "On this site" list overlaps a path on the Explore index. Both overlaps are reasonable and neither is signposted.

### 6. What a specialist would want that is missing, buried or imprecise

- **What kind of thing each source is.** By my count from the research record, the 84 sources named here are 52 journal articles, 11 reviews, 10 books, 4 book chapters, 2 encyclopedia entries, 2 preprints, 1 magazine column and 2 others. The record holds this in a `type` field for every one; the page shows none of it. Only one preprint is marked as such ("the second is a preprint").
- **How much of each the site read.** The lede says every source was "checked against the publication's record". Four of the sources recommended here were, on the site's own account elsewhere, read without their main text or only in fragments: the 2026 crystal experiment, the two books of 1979 and the history of the second. In the record, 14 of the 84 carry at least one claim tagged unchecked and 23 at least one tagged as only partly supported; on a rough reading of the record's notes, at least a dozen were checked against an abstract alone. "How to use a trail" points to the status page in general terms; nothing marks the individual sources.
- **Two different works under one label.** In "Unity and its rivals" two consecutive lines both begin "Albantakis et al. 2023" (EA16).
- **Sources the site cites elsewhere that belong on these trails.** "The classical line", the trail about why "linear" matters, omits the source for the main caveat on linearity that the site itself gives (Koopman 1931, cited on `physics/kinetic-and-linear.md`). "Unity and its rivals" omits what `objections.md` calls "the standard analysis" (Bayne and Chalmers 2003). "Two books of 1979" names "the unfolding argument that the loop has to face" and does not list its source (Doerig et al. 2019). "Keeping and paying" omits the experiment that `objections.md` cites for entanglement kept up by engineered dissipation (Krauter et al. 2011).
- **Full references.** A trail shows only author and year. The full reference appears when the pointer rests on the link, which does nothing on a touch screen.

### 7. Recommendations

1. **[layer] Mark every source by kind and by how hard it is**, from the record's `type` field: book for general readers, encyclopedia entry, magazine column, review, research paper, preprint. Mark one "start here" on each trail, choosing the most approachable source the trail already has (the column and paper the inquiry began from, the two books, the encyclopedia entries, the open-access book on sentience). Mark what is free to read.
2. **[signpost] Put a chooser at the top**: a table of the eleven trails with each trail's existing one-line statement, the question from the Explore index that it matches, the number of pages and sources, and the level. Give the three opaque titles a plain subtitle.
3. **[add] Mark reading depth where a source is recommended**: "main text not read", "read in fragments", "abstract only", taken from the record and the status page. This is the auditor's layer and costs one short tag per source.
4. **[signpost] Join the two halves and the neighboring pages.** After each source note, name the page on the trail that discusses it. Link each trail to its matching question path on the Explore index and back.
5. **[add] End each trail, and the page.** One closing line per trail that points to where the theme's claims and their status labels are tabulated (a link to the relevant claims table or home-page finding, with no new wording of the claim). One closing paragraph for the page: how to make a trail of one's own from the reference list and the claims tables.
6. **[defect] Repair the double "Albantakis et al. 2023"** (a or b, or a word in the note that tells them apart at once), and add the four omitted sources named in item 6, each described in the words of the page that already cites it.

---

## docs/explore/questions.md

### 1. Plain takeaway, and what the page is for

The page gives discussion questions for each part of the site and for the way the site was made, with a plan for running a session.

Takeaway for a general reader: These are questions to argue over after reading a part of the site, alone or in a group. None is answered on the site: where the site takes a position the question asks whether it holds, and where it takes none the question asks you to take one and defend it. The page also suggests a way to run a session, which includes checking whether the site has graded its own reasoning too kindly or too harshly.

### 2. Reading level now, and who is served

- Lede: **general**. Evidence: "These questions are for a seminar, a reading group or an argument with yourself."
- "In brief": none.
- "Running a session": **general to informed**.
- The questions: **informed to specialist**, and uneven within each list. Evidence of the hard end: "A finite linear system cannot compute exclusive-or, keep a bit or keep time. Rewritten in infinitely many variables, any dynamics is linear." Evidence of the plain end: "The Earth and the Moon receive the same sunlight per square meter; one fills with self-organized structure and the other does not."

By audience: (a) a general reader who has read only the home page has no set of questions; every set presupposes a whole part. (b) An informed reader, a teacher or a reading group is the audience and is served very well. (c) A specialist will find several questions that are the right ones in their field, without a pointer to where the literature stands on them. (d) An auditor is given the best single instruction on these ten pages: to "decide as a group whether the label is right, one step too strong or one step too weak".

### 3. First wall

By design each set follows a part, so the wall depends on the part. For a reader who comes to the page cold, it is the second question: "Seven rungs: are there too many, too few, or is a ladder the wrong shape?" Rungs of what? For a reader who has done the reading, the first hard stop is the first Physics question, quoted above.

Terms used without a plain explanation at first use:

- seed sentence
- rungs, the ladder
- the four families
- Project inference (used in "Running a session" before any explanation)
- exclusive-or
- "a classical ensemble"
- the unity argument and its premises
- the six requirements

### 4. Section map

- "Contents". **APPARATUS**.
- "Running a session". **CORE**.
- "The question". **CORE**.
- "Physics". **DETAIL** (it needs the Physics part read closely). Gist: These five questions ask whether the site drew its physical dividing lines in the right places: between systems whose effects only add and those whose effects do not, between entanglement that a classical model can copy and entanglement it cannot, and between acting on the world and staying sheltered from it.
- "Consciousness". **CORE**.
- "Beyond mechanism". **CORE**, and the most approachable set.
- "Evidence". **CORE**.
- "Synthesis". **CORE**.
- "The work itself". **CORE**, and the set an auditor should start with.

### 5. Narrative

- **Opening.** Does its job in three sentences and states the rule of the page: "None has an answer on this site".
- **The questions are good, and several turn on the site itself.** "does the method manufacture its own conclusion that the strict reading is empty?" is a question most authors would not print about their own first move. This candor is worth protecting.
- **The session plan has one distinctive idea.** Grading the site's labels as a group exercise turns the status labels from decoration into something readers use.
- **Ending.** "What would you change first: the question, the method, or the conclusion?" is the best closing line on these ten pages. It lands.
- **Where it sags.** Each set is one flat list of five to eight questions with no step from easy to hard. The page proposes its own sorting ("an experiment, a proof, a definition, or a decision") and then does not sort the questions by it. Questions quote the pages ("The interactions that let a system act are the interactions that dilute its entanglement.") without linking to the page or section quoted.
- **Overlap not signposted.** The content pages each end with "Questions to take further", and `synthesis/open-questions.md` lists twelve open questions with what would settle each. This page says nothing about how its questions relate to either.
- **Look.** Plain bullets throughout. The stylesheet has a violet "Questions to take further" callout (`blockquote.ask`) that no page uses.

### 6. What a specialist would want that is missing, buried or imprecise

- **The site's own position beside each question that tests one.** Where a question challenges a labeled claim, the label and a link to the claim's row would let a specialist see at once what is being disputed and on what basis. One example: the fourth Physics question quotes "The interactions that let a system act are the interactions that dilute its entanglement." On `physics/create-carry-dilute.md` that sentence carries the Project inference label; here it stands as a bare quotation.
- **One flattened statement.** "Two hypotheses in this part were put to the site, and both are judged Speculative." The two pages judge their hypotheses part by part, and the status page is careful that one reading "does contradict an established theorem" while other parts are close to standard physics (EA17).
- **Otherwise nothing.** The questions are accurately framed against the pages they follow.

### 7. Recommendations

1. **[layer] Grade each set and add a starter set.** Order each list from a warm-up question to the hardest and mark three levels (needs only the part's opening page; needs the part read; for specialists). Add "After the home page": five questions that need only the seven findings, drawn from questions already here (for instance the Earth and Moon question, the question on whether a default is a conclusion, and the question on the AI author).
2. **[signpost] Link every question to the page and section it quotes**, and show the site's status label where the question challenges a labeled claim.
3. **[layer] Tag each question with the page's own four kinds**: experiment, proof, definition, decision.
4. **[signpost] Say how this page relates to its neighbors**: the "Questions to take further" on each content page (narrower, about one page) and the twelve Open questions (what the site could not settle, with what would settle each).
5. **[add] Strengthen "Running a session"**: one line on what the five labels mean, with a link; timings for a one-hour session; a version for one reader working alone. Set the plan in a callout so that it stands apart from the lists.
6. **[defect] Reword the "both are judged Speculative" question** so that it matches the part-by-part verdicts ("each is examined part by part, and the part that ties entanglement to experience is judged Speculative", or the pages' own words).

---

## docs/appendix/index.md

### 1. Plain takeaway, and what the page is for

The page is the front door of the appendix: a one-sentence opening and six cards.

Takeaway for a general reader: The appendix is where the site shows its working. It holds how the site was made and checked, the programs behind its numbers, the strongest objections with replies, a list of what is unfinished, a glossary and the full list of sources.

### 2. Reading level now, and who is served

- Lede: **general**, and empty. The whole of it: "Supporting material for the rest of the site."
- "In brief": none.
- Body, the six cards: **general to informed**. Evidence: "What is provisional, what review left open, what the record cannot establish, and what is left for future evaluation."

By audience: no audience is addressed. The page files six pages in an order and says nothing about who needs which. A general reader is not told that the glossary is the page for them (its card is the shortest of the six: "Plain-language definitions of the technical terms."). An auditor is not told that Methodology and Status are a pair and should be read together. A specialist is not told that Status ends with a table of what to check first in each field.

### 3. First wall

There is none; the page is too thin to have one. Its fault is the opposite: nothing to take hold of. The only terms a newcomer might stumble on are "provisional" and "what review left open", and both are explained on the pages behind the cards.

### 4. Section map

- "Pages in this part". **APPARATUS**. That is the whole page.

### 5. Narrative

- **Opening.** The flattest sentence on the site. "Supporting material" undersells the part where the site's most distinctive quality lives: its account of what went wrong and what remains unchecked.
- **Compared with its siblings.** Each of the six argument parts opens its index page with a question and a paragraph; five add a note on the thread so far, and five close with "What this part establishes". This page has none of these.
- **Order.** Methodology, Toy models, Objections, Status, Glossary, References is a filing order. It separates the two trust pages by two others, and it puts the page a newcomer needs first second from last.
- **Why it matters to the site's question.** Not said. One sentence would do: the question is contested, the site was written by machines, and so the working has to be on show.

### 6. What a specialist would want that is missing, buried or imprecise

An auditor arriving here wants the headline numbers on one screen and has to open two long pages to assemble them: 52 pages; 883 sources cited; 786 of the 887 cited keys checked a second time and 101 once; two provisional pages; 65 of 260 tabulated claims the site's own reasoning; 240 self-checks; nobody outside the process. The stylesheet already defines a row of headline figures (`.es-stats`) that no page uses.

### 7. Recommendations

1. **[framing] Replace the one-line lede** with a part question in the style of the other parts (for example "How was this made, and how far can it be trusted?"), two sentences on why a contested question answered by an AI system needs its working shown, and a thread note that picks up from the end of the argument.
2. **[framing] Route by need before filing by page.** Four doors above the cards: stuck on a word (Glossary); doubt a claim (Status, then Methodology, then Objections); want to check a number (Toy models, then the experiments); want the source (References).
3. **[add] A row of headline figures** using the existing `.es-stats` style, with the numbers listed in item 6, each linked to the section that explains it.
4. **[framing] Reorder the part**: Glossary first; Methodology and Status next to each other; then Objections, Toy models and References. (The Previous and Next lines are rewritten by `tools/reading_order.py`; the change of order should be recorded on Methodology as the last one was.)
5. **[signpost] Lengthen the Glossary and References cards** to say what a reader can do with them: that resting the pointer on a linked term anywhere on the site shows its entry, and that each reference links to the publication's record.
6. **[add] The repository's address**, here if nowhere else, with the four checking routes that now sit at the foot of the Explore index.

---

## docs/appendix/methodology.md

### 1. Plain takeaway, and what the page is for

The page says who made the site, how sources and pages were checked, what the status labels mean, what went wrong, and what the process can and cannot vouch for.

Takeaway for a general reader: AI systems wrote and checked this site in a few working sessions, directed by the site's owner. Every cited source was matched to a record of its publication and most claims about sources were checked twice, but many sources were read only in summary, the later additions were checked once, and nobody outside the process has reviewed any of it. The process can vouch, with listed exceptions, that the sources exist and that what the site attributes to them was checked; it cannot vouch that the sources are right, that nothing was missed or that the site's own reasoning is sound.

### 2. Reading level now, and who is served

- Lede: **informed**. Its first two sentences are plain; the next three are a log of later sessions (73 of the lede's 132 words).
- "In brief": none.
- Body, the account of the first session: **informed**. Evidence: "The bibliographic details of the candidates were mostly right. The claims attached to them were often wrong or too strong."
- Body, the counts and the three later sessions: **specialist (auditor)**. Evidence: "The pages cite 887 of the keys, which print as 883 entries".

By audience: (a) a general reader who follows the footer link "methodology" on any page wants one thing, how far to trust the site, and the section that answers it is the thirteenth of fourteen, about 4,500 words down. (b) An informed reader can follow the first-session account and will stall in the logs. (c) and (d) Specialists and auditors are the audience; they get a careful narrative and have to build their own table from it.

### 3. First wall

In the second paragraph of the first section: "The research for 23 of the 29 literature clusters and the first nine toy models were produced under the first model." The reader has not yet been told what a cluster or a toy model is, or why it matters which model did what. The page never says in plain words what an "agent" is.

Terms used without a plain explanation at first use ("dossier" and "mutation tests" are explained where they first appear, which is the pattern to copy):

- agent; orchestrating model
- literature clusters
- keys ("887 of the keys")
- audit, as distinct from verification and from review
- front matter; anchor
- test-built
- preprint
- safety filter, safeguards

### 4. Section map

- "Contents". **APPARATUS**.
- "Who made the site". **CORE**.
- "How the question was read". **CORE**.
- "The shared plan". **DETAIL**. Gist: Before any page was written, one plan fixed the shared vocabulary, the labels and the list of pages; where checking contradicted the plan, the plan was corrected.
- "How sources were verified and audited". **CORE** for its first four paragraphs. Its last paragraph, "The size of the record", is **DETAIL**. Gist: The research record holds 1,929 sources; the pages cite 883 of them; and 101 of the cited ones were checked once instead of twice.
- "The toy models and how they were reviewed". **DETAIL**. Gist: Each of the twelve programs was written by one agent and then re-derived, deliberately broken and cross-checked by another.
- "How pages were drafted and reviewed". **CORE**.
- "The status labels and what 'Project inference' means". **CORE** for every reader, and seventh in the page.
- "The mechanical checks and how to rerun them". **DETAIL**. Gist: Three commands recheck the links, the citations, the programs and the figures; they catch broken structure, not wrong claims.
- "The presentation pass". **DETAIL**. Gist: A later session added the design, figures, worked examples and the Explore part without changing existing sentences on the content pages; those additions were checked only by the model that made them.
- "The addition of 6 December 2026". **DETAIL**. Gist: One newly published experiment was worked in by a single model in one pass; the article's main text was behind a paywall and was not read.
- "Five pages added on 6 December 2026". **DETAIL**. Gist: Five pages were added at the owner's request, two of them examining the owner's own hypotheses; their sources were checked once, two books were read only in fragments, and no independent reader has reviewed them.
- "What went wrong and what was limited". **CORE**.
- "What the process can and cannot guarantee". **CORE**.
- "How to report an error". **APPARATUS**, and not usable as written (EA1).

### 5. Narrative

- **Opening.** The first two sentences are strong: a plain statement of authorship, and a purpose, "so that a skeptical reader can decide how far to trust it". Then the lede turns into release notes.
- **The page is told in the order things happened. The reader's question runs the other way.** A reader wants: can I trust it, what do the labels mean, what went wrong, and only then how it was done. The page gives how it was done, the labels, three logs, what went wrong, and last what it can vouch for.
- **The logs are two fifths of the page.** The three later sessions take 1,969 of 4,870 words. They account for nine new pages, one new section and the presentation layer. The account of how the first session worked, which produced 42 pages and the research record, takes about 1,500. Each log is told in the same five steps, ending "What that leaves", which is clear and candid and worth protecting, and each is told again on `status.md` under an identical heading (item 5 of that page).
- **The persuasive passage is in the middle.** "What verification found", with its three worked examples of a claim caught and corrected, does more to earn trust than any count. A general reader should meet it early.
- **The candor is the voice of the site.** "The plan was a starting point, not an authority". "Nobody outside this process has reviewed it." The bullets under "What went wrong" are specific and unsparing. Protect all of it.
- **Ending.** It ends on an instruction that cannot be followed: "open an issue on the repository that hosts this site", with no address.
- **Look.** 4,870 words, one two-row table, one code block, no figure. The site has twelve diagrams that restate arguments and none of its own method, which is a chain of stages and would draw naturally. Several paragraphs run to 150 words or more ("Reconciliation and global review", "What it did not change", "The size of the record").

### 6. What a specialist would want that is missing, buried or imprecise

- **One table of the stages.** For each stage: who did it (which model), who checked it, whether the checker was a different agent, a different model or the same one, and how much it covered. All of this is in the prose, spread over nine sections.
- **What "independent" means here.** The page's test is "a second agent that had not written it". It does not discuss the obvious worry, that agents of one model family may share blind spots. It also leaves unremarked a point in its own favor: "Audits begun under the first model were stopped before any returned a result, and all 28 were run under the second.", so the research of 23 of the 29 clusters was audited by a different model from the one that did it.
- **The owner's part.** "at the direction of the repository's owner" is all that is said. An auditor will want to know what, if anything, the human read or checked, and whether the owner counts as inside "this process".
- **A guarantee with wide exceptions.** "What the process can and cannot guarantee" lists three kinds of exception: 101 sources checked once, 44 with a passage not re-verified, and 111 with at least one claim left unchecked, out of 887 cited keys. The overlaps are not given, so a reader cannot tell what share of the cited sources is free of every exception. This needs one small table or bar, not more prose.
- **A striking figure left vague.** "They changed between a fifth and two thirds of the citations on the pages they reviewed". Changed how: replaced, re-attributed, corrected, removed?
- **The first sentence is out of date by itself.** "This site was produced by AI agents in a single working session on 30 November 2026"; three later sessions follow in the same paragraph (EA12).

### 7. Recommendations

1. **[add] An "In brief" box and a row of headline figures under the lede.** Five bullets, each built from sentences already on the page: who made it and when; how sources were checked and how many once or twice (786 and 101 of 887); what checking found ("often wrong or too strong", about 76 corrections before drafting); what has had no independent review (the two provisional pages and everything added since the first session); what the process cannot vouch for, and that nobody outside it has reviewed the site.
2. **[add] A figure of the pipeline and a table of the stages.** Plan, candidates from memory, verification, correction of the plan, audit, models and their review, drafting, page review, reconciliation, wrap-up, then the three later sessions shown as unreviewed additions. The table as described in item 6. Both restate the page and assert nothing new.
3. **[layer] Put the reader's sections first and fold the logs.** Order: what the process can and cannot guarantee; the status labels; what went wrong; then how it was done; then the three later sessions under one heading, "Later sessions", each opened by its one-line gist from item 4 and folded or set smaller. Keep every anchor, since `status.md` and the README link to them.
4. **[add] A short section, "What independent means here"**, stating what the page already implies: separate agents with separate briefs; one model family; which checks crossed from one model to another; what the owner did. If the facts are not on record, say that they are not.
5. **[defect] Give the address for reporting an error**, and let the lede's first sentence say "in a working session on 30 November 2026 and three shorter ones", or add the plain opening above it so that the stale sentence no longer leads.
6. **[layer] Show the coverage as one bar or table** in "What the process can and cannot guarantee": of 887 cited keys, how many were checked twice with nothing outstanding, how many carry each kind of exception, and how many carry more than one.

---

## docs/appendix/toy-models.md

### 1. Plain takeaway, and what the page is for

The page describes the twelve programs: what each computes, how it is set up, its headline numbers, a chart, and what it does not show.

Takeaway for a general reader: Twelve programs each work out one piece of established physics that the site's argument leans on, in the simplest setting that shows it, and test their own answers. They illustrate known results and are not new science. Each one ends by saying what it does not show.

### 2. Reading level now, and who is served

- Lede: **informed**. Evidence: "checks its own answer against an independent expectation: an exact formula, a conservation law or a second method".
- "In brief": none. The first paragraph of each model does that job, at **general to informed** level. Evidence, m01: "Two particles that fly freely, or sit in separate traps, never become entangled, however far their wave packets spread."
- Body ("Illustrates", "Setup", tables): **specialist**. Evidence, m01: "the logarithmic negativity is a second measure, zero for any unentangled state".

By audience: the page is already three layers deep inside every model, which is the most important thing to see about it. The first paragraph is nearly plain; "Illustrates", "Setup" and the tables are for specialists and checkers; "What it does not show" is for everyone and carries the hedges. The layers are not marked, the plain one is not labeled, and the one with the hedges comes last, after the tables.

### 3. First wall

Before any model, in "How to run them": "Each table names, in a column or a note beneath it, the key under which a model's `--json` output reports the number". A general reader has no idea what this sentence is for. It is followed by a sentence about setting the reduced Planck constant to 1. Both belong to the checker's layer and stand at the head of the page.

Terms used without a plain explanation at first use (the page is better than most at explaining its measures in brackets):

- wave packets (m01, first paragraph)
- Liouville equation (m01)
- modes; "pair-creating terms"; passive (m01, m02)
- memoryless noise (m05)
- van der Pol oscillator (m06)
- Popescu-Rohrlich box (m07: "a table of outcome probabilities" does not explain it)
- Newton's method; the renormalization-group argument (m08)
- rigid-rotor levels (m12)

### 4. Section map

- "How to run them". **APPARATUS**. Its second paragraph (keys, units, rounding) is **DETAIL**. Gist: Each number on the page can be found under a named label in a model's output; most models use their own simple units, and a result of about one part in a hundred million million where theory says zero is zero.
- "Contents". **APPARATUS**.

Each model below is one H2. Within each, the first paragraph, the chart and "What it does not show" are the general layer; "Illustrates", "Setup" and the tables are DETAIL. The gist given is for the model as a whole.

- "m01: Free motion never entangles; a spring does". **CORE** (finding 1). Gist: Motion by itself never entangles two particles and a spring-like link does; because the link is of the simple "adding" kind, a cloud of ordinary classical points copies the quantum spreads and correlations.
- "m02: A beam splitter converts, it does not create". **DETAIL**. Gist: A half-silvered mirror cannot make entanglement out of ordinary laser light, however bright; it turns a special quality that some light already has into entanglement.
- "m03: Local evolution keeps entanglement; interaction makes it". **DETAIL**. Gist: Acting on two particles one at a time never changes how entangled they are; an interaction between them creates entanglement; a shared coin toss gives correlation without entanglement.
- "m04: Free hopping spreads entanglement between regions". **DETAIL**. Gist: Particles that hop around a ring without interacting still spread entanglement between regions of the ring at a steady rate; this is entanglement between regions, not between distinguishable particles.
- "m05: Entanglement dies under local noise". **CORE** (the site's name). Gist: Under noise the entanglement of some pairs does not just fade but ends at a definite moment; if such a pair were made afresh at intervals longer than that, the share of time it is entangled would shrink as the interval grows. The model assumes ideal re-making and shows no mechanism for it.
- "m06: What strictly linear dynamics cannot do". **CORE** (finding 3). Gist: Systems whose effects only add gain nothing from depth, cannot compute an "either but not both" decision, hold no memory in two stable states and keep no rhythm of their own; one ingredient that breaks the adding rule allows each. These are illustrations of theorems, not proofs.
- "m07: No local model beats the CHSH bound". **CORE**. Gist: No scheme in which each side follows its own instructions scores above 2 on a standard test, and an entangled pair scores about 2.83.
- "m08: Feigenbaum's constant needs nonlinearity". **DETAIL**. Gist: The same constant turns up in two quite different rules that break the adding rule, and the simple adding rule that was tested shows no such pattern; two examples illustrate this and do not prove it.
- "m09: Unfolding a loop leaves behavior unchanged". **CORE** (function against substrate). Gist: A small network with a loop and a larger copy without one give identical outputs for every input of the chosen length; whether consciousness depends on the difference stays open.
- "m10: Squeezed pairs have a classical model". **CORE** in substance (finding 3), specialist in wording. Gist: A simple pair-making process produces as much entanglement as you like, yet measured in position and momentum it never beats the classical bound, because an ordinary classical ensemble reproduces those statistics; other measurements, not computed here, do show a violation.
- "m11: Monogamy dilutes pairwise entanglement". **CORE** (finding 6). Gist: When many quantum bits have interacted at random, each is strongly entangled with all the rest taken together while almost no two are entangled with each other; random states only stand in for real systems.
- "m12: Thermal nuclear spins are not entangled". **DETAIL**. Gist: At body temperature the nuclear spins that a scanner detects are not entangled; hydrogen prepared cold crosses the threshold and, on the site's reading, stays entangled when warmed for as long as that preparation lasts.

### 5. Narrative

- **Opening.** The lede defines its subject and disclaims in the same breath: "They illustrate established results and are not new science, and each one states what it does not show." Right tone. It then goes straight into commands and conventions, which is the checker's material, before the reader has been told what the twelve models are.
- **No overview.** `models/README.md` has a twelve-row table, "Model" and "What it shows". This page, which is the one readers see, has none. Nothing maps the twelve models to the seven findings or says which three carry the argument.
- **Order.** m01 to m12 is build order. m06, m08 and m09 (why "linear" is the line) are separated from each other; m05, m11 and m12 (why entanglement does not last) are separated too.
- **Each section is well made.** Summary, "Illustrates", "Setup", numbers, chart, "What it does not show": the same six parts twelve times. The discipline is a strength, and the last part is the best habit on the site. m09's "whether consciousness depends on causal structure, which stays open" is the kind of sentence that stops a reader over-reading a chart.
- **Where it sags.** The numbers are given up to three times: a table, a chart, a second table of the chart's points (m01, m04, m05, m11). Tables carry a column of long program labels in code type, which is noise to everyone but a checker; by the stylesheet's rule that right-aligned cells do not wrap, a row such as m11's "0.6918, against Page's 0.6917 and the maximum ln 2 = 0.6931" is likely to squeeze the first column to a few words a line on a 736-pixel column and to scroll sideways on a phone (inferred from the stylesheet; the page was not rendered for this review).
- **Ending.** The page stops at m12's "What it does not show". Nothing says what the twelve show together or what none of them shows.
- **Small inconsistencies.** The same span of time is a "death time" in m05's table and a "lifetime" in its chart description and closing sentence (EA7). The second table of m01 is headed "Model key" where every other table says "Key". m03 alone has no chart.

### 6. What a specialist would want that is missing, buried or imprecise

- **The file names.** Only m05's appears on the page, in the run block. The other eleven are named on the experiments page and not here.
- **The family of states in m05.** "The starting states are the family that Yu and Eberly studied, labeled by a number a". The family is never written down, so the table's a = 0, 1/3, 0.5 and 1 cannot be interpreted from the page (EA8).
- **Counts behind the percentages in m11.** "100%, 77.5%, 18.0%" are fractions of a fixed sample of 20 states (my arithmetic: 93 of 120 pairs and 36 of 200). Only the six-qubit row gives its count ("2 entangled pairs among 300"). The convention "Numbers are given to three or four significant figures" overstates what a sample of 20 can carry.
- **Checks per model, run time, tolerances and cut-offs.** The page gives 240 checks in all; the per-model counts appear only on the experiments page, and only for nine of the twelve. No truncation or tolerance is stated for m02 or m10, though Methodology mentions "a truncation limit that could not meet its own tolerance" among the errors reviewers found.
- **Size.** "a short program": 645 to 1,165 lines each (EA4).

### 7. Recommendations

1. **[add] An overview table at the top**, before "How to run them": model; what it shows, in the plain words of its own first paragraph; the finding and pages it supports; a link to its experiment. Add under it a two-line map from the seven findings to the models.
2. **[layer] Mark the three layers that are already there.** Label each model's first paragraph "In plain words". Bring "What it does not show" up to stand directly after the chart, or echo its first clause there. Gather "Illustrates", "Setup", the tables and the keys under a visible label such as "Detail: setup, numbers and keys". Do not hide the numbers by default: other pages link to them and auditors need them in view.
3. **[layer] Take the program labels out of the main tables** and list them in a folded line beneath each ("For checkers: where each number is printed"). The tables then become two columns of readable text and number.
4. **[add] Per model: the file name with a link, the number of self-checks, a link to its experiment, and for m05 the definition of the family of states** (from the model file and the cited paper, through the site's checking procedure).
5. **[add] A closing section, "What the twelve show together, and what none shows"**, assembled from the twelve existing "What it does not show" paragraphs and the lede's disclaimer.
6. **[signpost] Group the twelve by the argument** with the same four headings proposed for the experiments page, keeping the m-numbers and anchors; add one line under m05 that fixes the three time words (the one-qubit decay time is the unit; the death time, also called the lifetime, is when the pair's entanglement reaches zero); add the clause that reconciles m09's "three more units" with the experiment page's "four nodes".

---

## docs/appendix/objections.md

### 1. Plain takeaway, and what the page is for

The page states eighteen objections to the site's conclusions and method, from four directions, and answers each after conceding what it gets right.

Takeaway for a general reader: The site argues against itself from four sides: people who think entanglement matters for the mind, mainstream scientists who think the site gives that idea too much room, people who think mind lies beyond physics, and critics of how the site was made. Each reply begins with what the objection gets right. Several objections win a point, several disputes are left marked as contested, and many replies rest partly on the site's own reasoning, which is labeled as such.

### 2. Reading level now, and who is served

- Lede: **general**. Evidence: "Where an objection wins a point, the reply says so."
- "In brief": none.
- Headings (the objections themselves): **mixed**. Plain: "An AI system drafted this, so why trust it". Specialist: "That a classical model reproduces Gaussian entanglement is beside the point, because what matters is what is really there".
- Body: **specialist**. Evidence: "By the criterion of quantum discord the two-mode squeezed state is 'not a classical state at all'".

By audience: (a) a general reader can read the last three objections, "About the method", and little else; they are at the bottom. (b) An informed reader can follow about half. (c) Specialists are the audience and are served well, each in one of the four groups. (d) An auditor will notice that ten of the eighteen replies carry a Project inference label and that the page has no claims table (item 6).

### 3. First wall

The second sentence of the first reply: "The Schrödinger equation is linear in the quantum state, every closed system obeys it, and entanglement arises within that evolution." The page opens with its most technical objection, and the next paragraph begins "In the sense that does work, L1".

Terms used without a plain explanation at first use (the page links nine terms to the glossary; these are not among them, though the glossary has entries for the first four):

- Orch OR
- decoherence
- objective collapse
- computational functionalism
- Hilbert-space linearity; L1
- quantum discord; two-mode squeezed state
- "DP" (inside a quotation: "equally not that 'DP was ruled out'")
- kT ("50 kT")

### 4. Section map

- "Contents". **APPARATUS**.
- "From defenders of entanglement-based views" (H2, seven objections). **CORE** as a group.
  - "Quantum mechanics is linear, so entanglement is itself a linear phenomenon and the question is confused". **CORE**.
  - "Photosynthesis and bird navigation show that warm, wet biology sustains quantum coherence...". **CORE** (the objection most readers will have heard).
  - "Spins in solids are now entangled at room temperature...". **DETAIL**. Gist: A few sheltered spins have been entangled in warm crystals, but only with laser pumping and precise control; the site reasons that this shows warm entanglement can be engineered, not that a cell does anything of the kind.
  - "That a classical model reproduces Gaussian entanglement is beside the point...". **DETAIL**. Gist: The site concedes that a classical look-alike does not show that the entanglement is unreal; what the look-alike removes, on the site's reasoning, is evidence that the entanglement does anything a classical system could not.
  - "Classical systems are heaps of parts and no amount of organization turns many things into one". **CORE**.
  - "Anesthetics act through weak quantum interactions, and the isotope results show that nuclear spin matters". **DETAIL**. Gist: One study in mice found forms of xenon with nuclear spin less potent as anesthetics; no replication has been reported, the evidence is marked contested, and the objection is credited with pointing to the right experiment.
  - "Short lifetimes do not matter if entanglement is continually regenerated". **CORE** (this is the hypothesis the site is named for).
- "From mainstream physicalists and functionalists" (H2, four objections). **CORE** as a group.
  - "This gives quantum-mind proposals more room than a refuted idea deserves". **CORE**.
  - "If a classical computer reproduces the behavior, nothing is left to explain". **CORE**.
  - "The unity of consciousness is a feature of how the brain represents things...". **DETAIL**. Gist: Mainstream work on the unity of experience gives entanglement no role, and the site itself rates the opposing premise as contested; the reply is only that this account has not yet closed the question.
  - "Views that cannot be tested have no place in a scientific discussion". **CORE**.
- "From non-physicalists" (H2, four objections). **CORE** as a group.
  - "Physics describes only structure and behavior, so it cannot rule on consciousness at all". **CORE**.
  - "Conservation of energy does not forbid a mind from acting on matter". **DETAIL**. Gist: The site agrees that energy conservation alone does not rule out a mind acting on matter; on its own reasoning the tighter limit is how strongly any such influence could act on ordinary matter without already having been detected.
  - "Explaining a behavior physically in hindsight does not show that the Platonic account is idle". **DETAIL**. Gist: Explaining a behavior after the fact does not show that the proposed non-physical patterns do no work; the site says what would show that they do, a prediction made in advance that a physical model missed, and that none has been reported.
  - "Everything has been entangled since the Big Bang, so it is separateness that is the illusion". **CORE**.
- "About the method" (H2, three objections). **CORE**, and the general reader's way in.

### 5. Narrative

- **Opening.** Three plain sentences that state a rule and a promise. The promise is kept: "The objection wins this much: it points to the right experiment"; "As written, it is not."; "The premise is **Contested**, not refuted". Concession first is the most persuasive rhetorical habit on the site and should not be touched.
- **Order.** Grouping by who objects is right. Within that, the page starts with its hardest material and keeps the question every newcomer asks, "An AI system drafted this, so why trust it", for the sixteenth of eighteen.
- **The two-part form is invisible.** Every reply is exactly two paragraphs: what the objection gets right, then the answer. Nothing on the page shows this but the reading of it. Thirty-six paragraphs of about a hundred words each, dense with quotations and citations, look alike.
- **No tally.** A page whose rule is "Where an objection wins a point, the reply says so" owes the reader a count of the points won. By my reading the replies concede outright or in large part in at least ten cases. Nothing gathers them.
- **Ending.** The last reply happens to end on the site's central result, a contest "among three kinds of 'more'", so the page closes better than it was planned to. There is still no closing section.
- **Reach.** Only two of the 34 pages in the six argument parts link here (the Verdict and Open questions). The pages whose arguments are being objected to do not point to the objection that targets them.
- **Look.** The eighteen objections are headings of five to twenty-one words (fourteen on average). In the contents list and the narrow "On this page" rail each will wrap to four or five lines, which makes the longest rail on the site. No table, no figure. The colored status labels are the only relief.

### 6. What a specialist would want that is missing, buried or imprecise

- **The most direct objection to the site's central inference is not here.** Finding 3 says that nonlinearity, not entanglement, is where the line falls. The obvious reply is that linearity depends on the choice of variables. The site knows this: the glossary says "Linearity is relative to the variables chosen", the questions page asks about it, and `physics/kinetic-and-linear.md` treats it with Koopman 1931. The first objection here deals with the linearity of quantum theory and never with this.
- **Ten replies rest partly on Project inference and none is in the register.** The page carries eleven inline Project inference labels in ten replies and has no claims table, so `tools/claims_register.py`, which the site tells doubters to run, lists none of them (EA11).
- **The page predates most of what was added.** It gained one objection on 6 December (spins in solids). Nothing addresses the two hypotheses about lasting entanglement, the strange-loop page or the page on the Sun.
- **One family of critic is absent from the site altogether.** The word "illusionism" appears on no page. The view that there is no further fact about experience to explain is the mainstream position from which the whole inquiry looks ill-posed; the nearest the page comes is the Cohen and Dennett quotation under the second functionalist objection. This cannot be mended by layering and belongs on the status page's agenda.
- **Objections without an objector.** Some are pinned to a named author in their strongest form (Jedlicka, Wolchover, James, Schaffer). Others are generic ("Classical systems are heaps of parts"). A specialist wants the best published statement named in the first line of each.

### 7. Recommendations

1. **[add] A scorecard at the top.** One row per objection: a short name; who raises it; what the reply concedes; the outcome in the page's own words ("wins against the loose wording", "Partly right", "**Contested**, not refuted", "wins this much"); the status label where one is given. This is the general reader's version of the page and the tally the lede promises.
2. **[layer] Make the two-part form visible and add a one-line gist.** Run-in labels "What it gets right" and "Reply" on the two existing paragraphs of each objection, and under each heading one sentence "In short" (the six gists in item 4 can serve for the hardest six).
3. **[signpost] Tell the newcomer where to start, and tame the contents list.** One line under the lede: readers new to the subject should begin with "About the method". Keep the full objections as headings but leave them out of the contents list and rail (`{: .no_toc }`), since the scorecard will do that job with short names.
4. **[add] A "Claims and their status" table for this page**, holding its own Project inference statements with their basis, so that they enter the register and can be listed with the other 65.
5. **[signpost] Link in both directions.** On each content page whose argument is objected to, one line under "Where this continues": "The strongest objection to this page, and the reply". On this page, a closing list, "Objections answered on other pages", that points to the choice-of-variables caveat on `physics/kinetic-and-linear.md` and to "What would count as evidence" on the two hypothesis pages.
6. **[defect] Gloss or link the undefined terms**: a glossary link at first use for Orch OR, decoherence, objective reduction and computational functionalism; a note for "DP" and for kT.

---

## docs/appendix/status.md

### 1. Plain takeaway, and what the page is for

The page records what is provisional, what review left open, what the record cannot establish, what was added later without independent review, and what should be done next.

Takeaway for a general reader: This page says what is unfinished or unchecked. Two pages are provisional, about one cited source in nine was checked once instead of twice, review left about 120 items open, and nothing added after the first session has been read by an independent reviewer. A quarter of the claims in the site's tables are its own reasoning, and the page tells outside reviewers where to look first and which ten findings to watch.

### 2. Reading level now, and who is served

- Lede: **informed**. Evidence: "Every cited source was matched to an authoritative record of the publication, every page but two was independently reviewed".
- "In brief": none. "At a glance" is meant to do that job and is written at **specialist (auditor)** level. Evidence: "Before the additions of 6 December 2026 the figures were 1,853, 802, 798, 773 and 29."
- Body: **specialist (auditor and maintainer)**. Evidence: "In round two, 12 notes of checker output or counts were set aside and 12 length notes merged into 6".

By audience: the lede names two audiences, "readers judging how far to trust a page, and maintainers or reviewers choosing what to do next". The page is written for the second. This matters more than on any other page, because the sidebar of every page ends with a link, "What is provisional", that lands here. (a) A general reader who follows it meets a table whose cells are paragraphs. (b) An informed reader can follow the opening of each section and the watch list, and will skip the arithmetic between. (c) A specialist's entry point, the "Outside review" table, is about 4,800 words down. (d) The auditor is well served, and would be better served by a table of status page by page.

### 3. First wall

The first sentence after the first heading: "Figures are as of 30 November 2026, except in the rows for the research record, which is as of 6 December 2026". It is a caveat about the caveats, before any fact. The first row of the table follows: "42, not counting this page: 40 independently reviewed, then read once across the whole site (91 findings, most applied, the rest declined); two provisional."

Terms used without a plain explanation at first use ("dossier" and the "wrap-up" are explained, which is the pattern to copy):

- keys
- provisional (used as a category before it is described)
- held-back notes; triaged
- the claims register
- front matter; the checker
- preprint
- "manifold" (in the watch list: "a measured polarization for each manifold")

### 4. Section map

- "Contents". **APPARATUS**.
- "At a glance". **CORE**, written at auditor level.
- "What is provisional". **CORE** in its opening paragraph. Its four H3s ("What anesthesia shows", "Isotopes, spins and radical pairs", "Held-back reviewer notes", "Sources checked once") are **DETAIL**. Gist: Two Evidence pages are unfinished or unreviewed because a safety filter stopped the work; read them as drafts and prefer the reviewed neighboring pages where they overlap.
- "What review left open". **DETAIL**. Gist: Review left 121 items open, mostly sources that still need to be read in full or compared with the printed text, pages longer than planned, and a few places where pages disagree with one another.
- "The presentation pass". **DETAIL**. Gist: The design, figures, worked examples and Explore pages were added later and checked only by the model that made them; where a diagram and a page differ, the page governs.
- "The addition of 6 December 2026". **DETAIL**. Gist: One experiment published two days earlier was added without its main text being read; the site's reading of it is its own inference and should be compared with the article.
- "Five pages added on 6 December 2026". **DETAIL**. Gist: Five later pages, two of them examining the owner's own hypotheses, have had no independent review; where they call a claim Speculative they mean that no evidence was found, not that it was refuted.
- "Limits of the record". **CORE**.
- "Where the site's own reasoning is concentrated". **CORE** (a quarter of the tabulated claims).
- "Agenda for future evaluation" (H2), with four H3s:
  - "Finish and verify". **DETAIL**. Gist: A list of work for maintainers: finish the two pages, review what was added later, and re-check the sources that were read thinly.
  - "Outside review". **CORE** for a specialist: who should check what first, by field.
  - "Watch list". **CORE** for every reader: ten findings that could change, and the news that would change them.
  - "Keeping the record current". **DETAIL**. Gist: Notes for maintainers on which sources, dates and hand-typed numbers are likeliest to go out of date.

### 5. Narrative

- **Opening.** The lede is well built: what was done, three kinds of thing left unsettled, three later additions, two audiences. The first sentence leads with reassurance, which is fair.
- **"At a glance" cannot be read at a glance.** Seven rows; the cells run to about 110 words; the "Research record" cell holds about ten numbers and then five more for an earlier date. No row gives the site as it stands today. By the page's own figures, 40 of the 52 pages were independently reviewed in the first session (41 with this page, which the README says was reviewed) and 11 were not (two provisional, four Explore pages, five added pages), and the layers added later to every page are unreviewed; the reader has to add this up across four rows.
- **Two pages in one.** The reader's material (what is provisional, the limits of the record, where the site's reasoning is concentrated, the watch list) is interleaved with the maintainer's (the arithmetic of two rounds of notes, a list of numbers typed by hand).
- **The best content is last.** The watch list is the most interesting table on these ten pages for any reader: ten findings, each with "News that would change it". It is the third subsection of the last section, about 5,000 words down.
- **Told twice.** Three H2 headings here are word for word the same as three on Methodology. The split is principled (Methodology says what was done, this page what to make of it), and still the lists of what was added are given in full on both. Together the two pages spend about 3,500 words on three sessions that produced nine pages, one section and the presentation layer.
- **Ending.** The page ends on "Numbers typed by hand", a note to maintainers.
- **Candor.** As on Methodology, the voice is the asset: "They test structure, not truth."; "it is a heuristic, not a measurement"; the list of things "Noticed and left alone". Protect it.
- **Look.** Seven tables and no figure in 5,700 words. The ten-row table under "What review left open" has five columns, four of them running text, in a 736-pixel column, which leaves each a little over twenty characters wide; on a phone every table is likely to scroll sideways (inferred from the stylesheet and the theme; not rendered for this review).

### 6. What a specialist would want that is missing, buried or imprecise

- **Status page by page.** One row per page: reviewed or not; date; which later layers were added and not reviewed; number of claims and of Project inference rows. The data exists (the claims register prints the last two) and the site shows none of it except the two provisional notices.
- **The item-level lists.** "they are not published on the site", and the site gives no address for the repository that holds them (EA1).
- **A stale count** in the watch list: "lists all 28 Contested rows", against 31 stated higher on the same page and found by recount (EA9).
- **A count that differs from Methodology's**: "six sources that frame it" here, "Five further sources" there (EA10).
- **An address for corrections.** Theme 9 of the review table records that "no address is given", and it is still not given.

### 7. Recommendations

1. **[add] A plain "In brief" above "At a glance", and a row of headline figures.** Six bullets from facts already on the page: two pages are provisional; 101 of 887 cited sources were checked once; 121 items were left open, mostly source checks; nothing added after 30 November has been independently reviewed; 65 of 260 tabulated claims are the site's own reasoning; ten findings are on a watch list. Use the `.es-stats` style for the figures.
2. **[layer] Separate the two audiences.** Part one, "For readers": at a glance; what is provisional; the limits of the record; where the site's reasoning is concentrated; the watch list. Part two, "For reviewers and maintainers": outside review; what review left open; the three later additions; finish and verify; keeping the record current. Keep every anchor. This is a change of order only.
3. **[layer] Make "At a glance" earn its name.** One short line per row, with the long cell moved to the section it summarizes. Add a first row for the site as it stands today (pages, how many independently reviewed, how many not). Move the superseded figures ("Before the additions of 6 December 2026 the figures were...") down to "Limits of the record".
4. **[add] A table of status page by page**, generated from the claims register and the page front matter, and from it a one-line status note that could stand at the head of each page.
5. **[defect] Correct "28 Contested rows" to 31, and settle "six" against "five"** framing sources in one wording used on both pages and in the README.
6. **[signpost] Tell the three sessions once.** Keep the narrative on Methodology and keep here only "what a reader or reviewer should make of it" and "what would close it"; or fold the repeated lists. Link the watch list from Open questions and the Verdict, and the "Outside review" table from the discipline paths on the Explore index.

---

## docs/appendix/glossary.md

### 1. Plain takeaway, and what the page is for

The page defines 69 terms in the sense the site uses them and sends the reader to the page that treats each in full. Through the script, the first paragraph of each entry is also what appears when the pointer rests on a linked term anywhere on the site.

Takeaway for a general reader: This page gives the sense in which the site uses each of about seventy technical terms and points to the page that treats each one in full. Where the site uses a word in a special way, such as its three senses of "kinetic" and four of "linear", the entry says so.

### 2. Reading level now, and who is served

- Lede: **general**, one sentence: "Each entry gives the sense in which this site uses a term, in plain words, and points to the page that treats it in full."
- "In brief": none.
- Body: **general for the philosophy and biology entries, specialist for the physics entries**. Evidence of the first: "Two sealed envelopes that both hold 'heads' or both 'tails' according to one coin toss are classically correlated." Evidence of the second: "reproduces Gaussian quantum mechanics prediction for prediction".

Does each entry really use plain words? My sorting of the 69, judging each as a reader with no physics or philosophy would meet it:

- **Plain throughout (31).** Anesthesia, Autopoiesis, Binding problem, Boltzmann brain, Classical correlation, Combination problem, Computational functionalism, Cosmopsychism, Decombination problem, Feedforward, Hard problem, Kinetic isotope effect, Magnetic isotope effect, Mechanism, Microtubule, Monogamy of entanglement, Panpsychism, Perturbational complexity index, Phenomenal consciousness, Posner molecule, Priority monism, Product state, Quantum error correction, Recurrence, Russellian monism, Self-model, Sentience, Specious present, Strange loop, Substrate, Unfolding argument.
- **Plain first sentence, then specialist (25).** Bell nonlocality, Causal closure, Decoherence, Dissipative structure, Dynamical decoupling, Entanglement sudden death, Epistemic restriction, Free energy, Incompleteness theorems, Interaction, LOCC, Markov blanket, Mode entanglement, No-cloning theorem, No-signaling, Nonlinearity, Objective reduction, Orch OR, Platonic space, Pointer state, Radical pair, Scrambling, Superradiance, Tensor product structure, Thermal light.
- **Specialist from the first clause (13).** Coherence, Entangled ensemble, Entanglement, Entanglement entropy, Gaussian state, Integrated information, Kinetic, Linear, Pseudo-pure state, Separable state, Singlet state, Squeezed state, Wigner function.

So the promise "in plain words" holds for somewhat under half the entries, holds for a sentence in another third, and fails for the entries on which the seed question and the headline findings stand.

**The ten entries a general reader would find hardest**, with the words that stop them:

1. **Linear.** Opens with a sentence that defines nothing, then: "Linearity is relative to the variables chosen: followed through the probability distribution over its states, any classical system evolves linearly".
2. **Kinetic.** The same empty opening, then "description by one-particle distributions" and "with correlations between particles discarded by assumption".
3. **Gaussian state.** Defined through another of the hardest entries: "A quantum state whose Wigner function is a smooth bell-shaped hump, like the normal distribution of statistics."
4. **Wigner function.** "like a classical probability distribution except that it can dip below zero", then energy "at most quadratic in positions and momenta".
5. **Entanglement entropy.** A first sentence with no main verb in reach: "When a whole system is in a pure state (one known as completely as quantum mechanics allows), the entropy of either part on its own".
6. **Squeezed state.** "the noise in one variable is pushed below the level of the vacuum at the cost of extra noise in the complementary variable".
7. **Tensor product structure.** "formally the way its space of states is written as a product of the parts' spaces", inside a sentence of 53 words.
8. **Epistemic restriction.** A plain first sentence, and then the point of the entry in terms no newcomer has: "reproduces Gaussian quantum mechanics prediction for prediction".
9. **Pseudo-pure state.** "a weight ε of the pure state mixed with a weight 1 − ε of complete randomness".
10. **Entangled ensemble.** "entangled in collective, Gaussian, spin-squeezed or single-excitation states, usually only conditionally on a measurement record or a detected photon".

Four of the ten are the seed question's own words or a word of headline finding 3: kinetic, linear, entangled ensembles, Gaussian. Close behind: Integrated information, Superradiance, the second sentence of No-signaling, Coherence, Separable state, LOCC. The entry for Entanglement itself, linked from 20 places, opens with a double negative of 43 words ("neither a list of separate states, one for each, nor a statistical mixture of such lists"); its second and third sentences are plain and good, and the home page has a plainer first line than the glossary does: "a state of the whole that is not built from states of the parts".

By audience: (a) the general reader is half served by the entries and poorly served by the page around them (item 5). (b) The informed reader is served well; this is the level the entries are written at. (c) A specialist will find the entries careful and correct in what they stress, with no symbols and no sources. (d) An auditor will note that the page has no citations and no status labels, that two entries contain the site's own reasoning marked only in words ("is this site's reading", "This site argues"), and that ten entries were added in later sessions without independent review and are not marked.

### 3. First wall

Alphabetical order puts it in the third entry, Bell nonlocality: "It is shown by violating a Bell inequality: on the standard CHSH test any local model scores at most 2, while quantum mechanics reaches 2√2". The eighth entry, Coherence, defines its term by an undefined one in its first word: "Superposition within one system".

Terms the glossary uses inside entries without defining them anywhere on the page:

- superposition (explained only inside the entry for Coherence, as "a combination of alternatives")
- spin (glossed once, in passing, under Magnetic isotope effect)
- collapse (glossed only in passing, under Objective reduction)
- pure state (glossed once in brackets), mixture
- vacuum
- phase; interference
- entropy
- concurrence ("the squared concurrence")

### 4. Section map

The page has no H2. Its 69 entries are H3 headings directly under the title, in one alphabetical run, with no contents list, no letter headings and no grouping. In place of a section map, three observations about structure:

- **Every entry is one undivided paragraph** (71 words on average; Linear is 209) that runs, unmarked, from definition to qualification to the site's use to "See". The entry for Classical correlation shows the pattern that works: a plain statement, an everyday picture, then "Formally this is" for the specialist. The entry for the Perturbational complexity index shows it too ("compressed like a computer file").
- **The first paragraph is the hover preview.** The script takes the first paragraph after the heading and cuts it at a sentence end within about 420 characters. For 32 of the 69 entries the preview is therefore the first sentence or two; for Kinetic and Linear it is a sentence that defines nothing (EA13).
- **Classification by use**: the 13 entries in the third group of item 2 (specialist from the first clause) are **DETAIL** as written and need a plain first line; the rest are **CORE** reference. Plain first lines for the hardest are drafted under recommendation 1.

### 5. Narrative

A glossary is not read through, so the questions are whether a reader can find it, find the entry, and understand it.

- **Finding the page.** It is the 51st page of 52 in reading order and fifth of six in the appendix. No page in the six argument parts, the home page or the Explore part links to the glossary as a page; the home page mentions "a glossary" without a link. The reader meets it only by resting the pointer on a linked term.
- **Finding an entry from a page.** A content page of about 4,500 words links between one and fifteen terms, typically five to ten, each once. The home page, every part page, all four Explore pages and Methodology link none. On a touch screen the preview is switched off and the link leaves the page.
- **Finding an entry on the page.** 69 entries, about 5,000 words, no contents list, so no "On this page" rail either. The site's search cannot help: with the search index split at H2, the built index holds the whole glossary as one section of 32,000 characters, so a search for a term lands at the top of the page (EA14).
- **Understanding it.** See item 2. The entries are accurate and economical. They are written by and for people who already have the neighboring concepts.
- **What is not there.** Three kinds of term are missing. (i) The site's own coinages: seed question, strict and broad reading, rung and ladder, the four families, the three kinds of "more", the idle-wheel test, the ephemeral sentience hypothesis and its six requirements, toy model, and the five status labels. "Project inference" appears on about 40 pages and "the ephemeral sentience hypothesis" on about 33; neither has an entry. (ii) The first words a newcomer needs: qubit (about 20 pages), spin (about 39), superposition (29), collapse (38), photon (31), equilibrium (21), nat (13 pages, 94 uses), concurrence (12 pages, about 50 uses), CHSH (9), isotope (22). (iii) The theories of consciousness other than two: global workspace, recurrent processing and higher-order theories have no entry; nor do physicalism and dualism.
- **One trap.** The entry for Markov blanket says "The free-energy framework uses it to mark the boundary of a living system or a self". The only entry called Free energy defines the thermodynamic quantity, which is a different thing (EA15).
- **Look.** Handsome in the capture: generous spacing, a good measure, clear headings. Each entry is a solid block with the "See" sentence run in at the end.

### 6. What a specialist would want that is missing, buried or imprecise

- **The formal statement where one exists.** The entries avoid symbols entirely. A specialist skimming to check the site's usage would be quicker with one formal line after the plain one (as Classical correlation has).
- **Sources.** The page has no citation, though some entries state figures: "from 148 ns with a single such pulse to 38 µs with 1,024"; "from about 300 milliseconds to several seconds". The "See" link leads to a page that has the source, which is adequate if said once in the lede.
- **The site's own readings marked as such.** Two entries carry them in words only (Integrated information, Self-model). The label used everywhere else would be consistent.
- **Which entries are unreviewed.** Ten were added on 6 December 2026 (two, then eight) and the status page records them as not independently reviewed. The page does not mark them.
- **Pointers that disagree with the reading paths.** Tensor product structure sends the reader to "Entanglement from the beginning"; the Explore index sends philosophers to `physics/entanglement.md` for the same idea.

### 7. Recommendations

1. **[add] One plain first line at the head of every entry, set apart, before the existing text.** At most 25 words; an everyday picture where there is one; the entry's own hedges kept. It becomes the hover preview everywhere. Drafts for the hardest, each built from wording already on the site, to be checked by the site's procedure before use:
   - Linear: "Effects only add up: the response to two causes together is the sum of the responses to each. This site separates four senses."
   - Kinetic: "To do with motion: the seed question's word for matter that only moves. This site separates three senses."
   - Entanglement: "A joint state of two or more things that is a state of the whole and is not built from a state for each part."
   - Gaussian state: "The ordinary kind of quantum state: empty space, laser light, the light of a hot body, and squeezed versions of these."
   - Entanglement entropy: "A number for how entangled two parts are, when the whole is fully known: zero for none, one bit for a fully entangled simple pair."
   - Squeezed state: "A state made quieter than empty space in one respect at the price of being noisier in another."
   - Tensor product structure: "The choice of how to divide a system into parts. Whether a state counts as entangled depends on that choice."
   - Pseudo-pure state: "A mostly random state with an ordered excess, which some instruments can treat as if it were the whole."
   - Entangled ensemble: "Many particles entangled together, either group with group, such as two clouds of atoms, or member by member."
   - For Wigner function and Epistemic restriction the existing first sentence can serve if it is set apart and the rest marked "More precisely".
2. **[add] The missing entries**, in three batches and through the site's checking procedure: the site's own terms (the definitions already exist on the home page, the question pages and Methodology, and can be quoted); the first-needed physics words; the remaining theories. Give the page a short opening group, "Start with these twelve", drawn from the first two batches.
3. **[signpost] Make entries findable.** A row of letters at the top; a contents list so that the rail appears; an index by field (physics, mind, life, method, this site's own terms). Set `search.heading_level: 3` in the site configuration, or promote entries to H2 with a quieter style, so that search opens an entry. Link the glossary as a page from the home page's "How to read it", from every part page and from the Explore index.
4. **[layer] Mark the layers inside each entry** without changing a word: the new plain line; the existing definition; a run-in "More precisely" where the entry turns formal; "On this site" where it states the site's usage or reading (with the Project inference label where that applies); and the "See" sentence on its own line in the smaller style.
5. **[defect] Three repairs.** Give Kinetic and Linear a first paragraph that defines the word (recommendation 1 does this). Under Markov blanket, tell the two meanings of "free energy" apart, or add an entry for the framework. Mark the ten entries added on 6 December as not independently reviewed, as the status page does.
6. **[signpost] Bring the glossary to where the wall is.** Link a term at its first appearance in a page's lede or "In brief", not only in the body; and let a tap on a touch screen open the same preview that the pointer opens (a small change to `previews()` in the script, which now returns early when the device cannot hover).

---

## Defects, reported separately

Numbered EA1 to EA17 so that they can be cited without clashing with other reports. All are in or between the ten pages reviewed. EA1 to EA4 affect several pages. Each was checked against the source files; none depends on a rendering.

**Across pages**

- **EA1. No address for the repository anywhere on the published site.** `explore/index.md`, `explore/lab.md`, `appendix/toy-models.md`, `appendix/methodology.md` and `appendix/status.md` all say "From the root of the repository" or the like; Methodology's "How to report an error" says "open an issue on the repository that hosts this site". The site configuration has no header link, and the only GitHub link on any page is to the theme. Status records the gap for error reports only ("no address is given"). Its effect is wider: the models, the tools, the research record and the item-level lists of open items ("they are not published on the site") cannot be reached from the site at all.
- **EA2. `explore/index.md`, "Check it yourself", step 2:** "Every number that does not come from a cited source comes from one of twelve programs that need only Python." `objections.md` says "or from arithmetic shown on the page"; Methodology describes five charts drawn from values typed in by hand and a further script, `tools/bell_matrices.py`, that is not one of the twelve.
- **EA3. `explore/index.md`, "By the time you have":** "An hour" lists six pages of about 23,600 words (19,300 of body text): 85 to 105 minutes at 230 words a minute. The next shorter path is about 1,000 words.
- **EA4. "Short programs."** The home page, the Explore index, the experiments page, the Appendix index, Methodology and Toy models (twice) call the models short. The twelve files run from 645 to 1,165 lines, 10,845 in all. They are single files with no dependencies, which is the real virtue and the better word.

**Experiments and toy models**

- **EA5. `explore/lab.md`, m12:** "about ten protons in a million are aligned with the field". About half are; the excess is ten in a million. `physics/ephemerality.md` has "net aligned" and `evidence/imaging.md` has "about 500,005 point one way and 499,995 the other".
- **EA6. `explore/lab.md`, m06:** "a one-bit memory, which no linear system has". `toy-models.md` is more careful: "A linear system can keep a value in a neutral mode", which "is not an attractor".
- **EA7. One span of time under three names.** `toy-models.md`, m05: "Re-prepared every 2 death times" in the table; "lifetime" in the chart description and the closing sentence. `explore/lab.md`: "every five lifetimes". The neighboring chart's unit, "the one-qubit decay time", is a third and different quantity (the pair's death time is 0.5348 of it). Likewise m09: "three more units for each further step" (`toy-models.md`) against "four nodes for every step it covers, plus one" (`lab.md`); both are right, counting units and nodes, and nothing says so.
- **EA8. `appendix/toy-models.md`, m05:** the family of starting states is "labeled by a number a" and is never defined on the page.

**Status and methodology**

- **EA9. `appendix/status.md`, "Watch list":** "lists all 28 Contested rows". The same page, under "Where the site's own reasoning is concentrated", says "31 Contested", and a recount of the claims tables gives 31 (28 on the pages that predate the five added on 6 December, 3 on those five).
- **EA10. `appendix/status.md`** (twice, and the README): "six sources that frame it". **`appendix/methodology.md`:** "Five further sources were brought in to frame the new one." The difference is whether the preprint is counted.
- **EA11. `appendix/objections.md`** carries eleven inline Project inference labels in ten replies and has no claims table. None is in the claims register, the tool the site gives for listing what Status calls "the label to check first".
- **EA12. `appendix/methodology.md`, first sentence:** "produced by AI agents in a single working session on 30 November 2026". The same paragraph describes three later sessions.

**Glossary**

- **EA13. `appendix/glossary.md`, Kinetic and Linear:** the first paragraph of each is "This site distinguishes three senses and says which it means." (or "four"). The hover preview takes the first paragraph after the heading (`readHeading` in `assets/js/ephemeral.js`), so the preview of the two key words of the seed question, linked from 5 and 8 places, shows no definition.
- **EA14. Search cannot open a glossary entry or an objection.** The entries and the objections are H3 headings; the configuration sets `search.heading_level: 2`; the built index in the scratchpad copy holds the glossary as one section and the eighteen objections as four.
- **EA15. `appendix/glossary.md`, Markov blanket:** "The free-energy framework". The only entry named Free energy defines the thermodynamic quantity.

**Trails and questions**

- **EA16. `explore/trails.md`, "Unity and its rivals":** two consecutive source lines begin "Albantakis et al. 2023" and are different works. (The general problem is theme 7 on the status page; this is where it shows.)
- **EA17. `explore/questions.md`, "Synthesis":** "Two hypotheses in this part were put to the site, and both are judged Speculative." Each is judged part by part on its page.

**Terms never defined on the page that uses them**

- `appendix/objections.md`: "DP" (in a quotation), kT, and Orch OR, decoherence and computational functionalism without the glossary links that exist for them.
- `explore/lab.md`: nats, concurrence, qubit, CHSH (all explained on `toy-models.md`, five pages later and not linked from the experiments).
- `appendix/status.md`: "manifold" in the last row of the watch list.

---

## Part-level

### The story these pages tell

When the argument ends, these ten pages hand the reader the means to use it and to doubt it. The Explore part offers shorter routes through the site, twelve experiments to try, eleven reading lists and questions to argue over. The Appendix then shows the working: how AI systems made and checked the site and what went wrong, what the programs compute and what they do not show, the strongest objections and what each gets right, a list of what is unfinished or unchecked, and what the technical words mean. Read together they say: do not take this on trust; here is how to check it, and here is where it is weakest. They do not claim that the site is right. They claim that its sources exist, that its own numbers can be rerun, and that its own reasoning is labeled so that it can be found and tested.

### Does the order serve the story?

Partly. Explore before Appendix is right: use first, working after. Inside the two parts the order works against three readers.

- **The newcomer.** The glossary is 51st of 52. It should be the first page of the Appendix and should be linked from the home page, every part page and the Explore index.
- **The doubter.** Methodology and Status are a pair, each referring the reader to the other throughout, and two unrelated pages stand between them. The checking routes are split across the Explore index ("Check it yourself"), the experiments page, Methodology ("The mechanical checks") and Status (the register commands), with overlapping blocks of commands printed in five places.
- **The experimenter.** The experiments (43rd) come five pages before the description of the apparatus and its units (48th). Moving either is unnecessary; a link from each experiment to its model and back, and a box of units on the experiments page, would do.

Objections is argument, not apparatus, and only two content pages link to it. It can stay where it is if the pages it answers point to it.

A suggested order for the Appendix: Glossary, Methodology, Status, Objections and replies, Toy models, References.

### Repetition and inconsistency across the pages

- **The three later sessions are told three times**: on Methodology and on Status under identical headings, and in the README. On the two site pages that is about 3,500 words.
- **The run commands appear in five places** (Explore index, experiments, toy models, Methodology, Status) and the README.
- **What went wrong is told three times**: Methodology, the first method objection on Objections, and "Limits of the record" on Status. The second is a fair summary; the first and third should each link to the other at the top.
- **Three routing systems** (home "Ways in", Explore paths, trail page lists) overlap without cross-links; seven of eleven question paths have a trail of another name.
- **The twelve experiments appear twice**: collected and answered on the experiments page, and without answers under "Try it" on the content pages. Neither says so.
- **The definitions of the five labels** are on the home page and Methodology and in the README, and not in the glossary.
- **Inconsistencies**: 28 against 31 Contested rows (EA9); six against five framing sources (EA10); death time against lifetime, and units against nodes (EA7); "every number" against "or from arithmetic shown on the page" (EA2); "aligned" against "net aligned" (EA5); "short" programs of 645 to 1,165 lines (EA4); "both are judged Speculative" against verdicts by part (EA17); "free-energy framework" against the entry for Free energy (EA15).
- **One design, used on two pages of ten.** The cards and path lists appear on the two index pages. The other eight pages use none of the site's set pieces. The stylesheet defines a "Try it" callout, a "Questions" callout, a "Note" callout and a row of headline figures; the first, second and fourth are used on no page of the site.
- **No page here has a top layer.** None of the ten has an "In brief", a thread note or a plain opening. Five are over 3,700 words.

### Worth protecting

- **The predict, change, reveal form of the experiments**, with outcomes that were actually run and self-checks broken on purpose: "Read a failed check as a result."
- **"What it does not show"** at the end of every model, and the concession-first replies on Objections: "Where an objection wins a point, the reply says so."
- **The candor of Methodology and Status**: the three worked examples of claims caught and corrected, "What went wrong", "What that leaves" after each later session, the watch list with "News that would change it", and "They test structure, not truth."
- **The question-led paths and the one-line statement under each trail**, and on the questions page the group exercise of grading the site's own labels and the closing line, "What would you change first: the question, the method, or the conclusion?"

### The five most valuable changes for this group of pages

1. **Close the checking loop.** Publish the repository's address: in the site header, at the head of every "run it" passage, and under "How to report an error". State the four checking routes once, on the Appendix index, and link to them from the other four places. Correct "every number" and "short". Until this is done the site's central promise to a skeptic, that the work can be rerun and errors reported, cannot be kept from the published site.
2. **Give the two trust pages a reader's top.** On Methodology: an "In brief", a row of headline figures, a figure of the pipeline, a table of stages, and the sections on guarantees, labels and what went wrong moved ahead of the narrative, with the later sessions folded. On Status: an "In brief", an "At a glance" that can be read at a glance with a row for the site as it stands today, the reader's sections separated from the maintainer's, the watch list and the "Outside review" table brought up, a table of status page by page, and the two stale counts corrected. Tell the later sessions once.
3. **Make the glossary the general reader's instrument.** A plain first line on every entry, which also becomes every hover preview; a starter group of twelve words; entries for the site's own terms and for the first-needed physics words; letters, a contents list and searchable entries; first place in the Appendix; links from the home page, the part pages and the Explore index; previews on touch screens; and the two empty previews for "kinetic" and "linear" repaired.
4. **Rebuild the reading paths on depth and audience.** A path for the reader with no background and a path for the reader checking the work, both first. Honest sizes, with a half-hour path made of the top layer of pages to fill the gap between a thousand words and nineteen thousand. Each path as numbered steps that name the layer to read. Cross-links from question paths to trails, and from discipline paths to the "Outside review" table.
5. **Carry the site's layering and design into these pages.** An overview table at the top of Toy models, the experiments, the trails and Objections (where it is the scorecard). The three layers inside each toy model labeled, with program labels moved out of the tables. "What it gets right" and "Reply" labeled inside each objection, with a claims table for the page's own inferences. The "Try it" callout and the existing charts on the experiments page. Kind, difficulty and reading depth marked on every trail source. A closing section on each page that now simply stops.
