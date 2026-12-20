# Critical review by part: Beyond mechanism, group b

Pages reviewed: `docs/beyond/index.md`, `docs/beyond/sun.md`, `docs/beyond/wu-li.md`, `docs/beyond/cosmic-entanglement.md`, `docs/beyond/selves.md`.

How this was done. I read the five pages in full, top to bottom. For context I also read the README, the home page, the glossary, the stylesheet (`docs/_sass/custom/custom.scss`), the reading-aid script (`docs/assets/js/ephemeral.js`), the five SVG figures these pages use, the neighbouring page `self-organization.md` in full, and the relevant sections of `consciousness-as-fundamental.md`, `consciousness-as-force.md`, `question/regimes.md`, `appendix/toy-models.md` and `appendix/status.md`. I did not build or render the site and did not run its tools. Every remark on appearance is therefore inferred from the Markdown, the CSS, the script and the SVG sources, and should be confirmed in a browser. Counts of words, citations and numeric tokens come from my own read-only scripts over the Markdown.

Conventions. Double quotation marks enclose the site's own words only, exact and at most 25 words each. Wording that I propose (gists, draft openings, labels) is set in italics. Where a point rests on my own knowledge of the literature and not on the site's research record, I say so, and it should be verified under the site's procedure before anything is changed.

Two things to hold in mind. First, `sun.md` and `wu-li.md` were added on 6 December and were not independently reviewed (the status page says so; the pages do not). Second, three of the four content pages follow one house style and `selves.md` follows another (citations, status labels); the details are under that page and in the Part-level section.

## docs/beyond/index.md

**1. What the page is for, and its plain takeaway.**
The page opens Part IV. It has three jobs: state the part's question, sort the "beyond mechanism" views into six types by what each adds to physics, and list the eight pages with a summary of what the part establishes.

Plain takeaway: Some answers to the site's question say that matter alone, however it is arranged, cannot make a mind. This part asks one thing of every such answer: what would it change about how matter behaves? The more a view changes, the more experiments can say about it; a view that changes nothing cannot be tested by physics and, for the same reason, predicts little. (The closing claim about what a self needs is marked on the page as the site's own inference.)

**2. Reading level now.**
- Part question, lede and thread note: general. Evidence: "And if no physical mechanism is enough?" and a lede with no symbol and only one unexplained term, "the seed question".
- Taxonomy (figure and table): specialist. Evidence: the cell "Experiments on collapse models and the quantum Zeno problem".
- "What this part establishes": specialist. Evidence: "if the universal state is typical almost no two things in it are entangled with each other".

**3. First wall.**
First stumble, in the first sentence: "Some answers to the seed question say that no physical mechanism, classical or quantum, is enough." The seed question is neither restated nor linked, so a reader who lands here from a search does not know what is being answered.

First real wall, table row 2: "It would generically allow signaling through entanglement, and experiments have found no reliable effect". Nothing on the page says what signaling is, why a bias on outcomes would permit it, or what "generically" leaves out.

Terms used without a plain meaning at first use: the seed question; "A new term in the dynamics"; superposition and collapse; "signaling through entanglement"; "the quantum Zeno problem"; "Russellian forms"; "typical" (of the universal state); "closed-loop organization" and "chain-like causation". The page carries no glossary link at all, although the glossary has entries for entanglement, no-signaling, objective reduction, Russellian monism, causal closure, panpsychism, cosmopsychism and Platonic space.

**4. Section map.**
- "Six ways consciousness could be fundamental": CORE in idea, specialist in wording. The figure and the table give the same content twice, one directly after the other.
- "Pages in this part": APPARATUS, and the element most visitors come for. It sits second, below the taxonomy.
- "What this part establishes": CORE. One paragraph of about 170 words.

There is no DETAIL section. A gist that would let a general reader pass over the table safely: *Three of the six views would change physics and can be tested; two add nothing that local physics could detect; one does not say what it adds.*

**5. Narrative, and whether the page does its job for each audience.**
- The part question is a good hook. Then the lede and the thread note say the same thing twice. The lede ends "asks of each one what it adds to the workings of matter"; the thread note ends "asks of each what it would change about the workings of matter"; both contain the phrase "Some answers to the seed question". A thread note should say what the previous part left open, not restate the lede.
- The taxonomy explains only half the part. The six types map onto pages 1 to 4. Pages 5 to 8 (Sun, Wu Li, cosmic entanglement, selves) are not types: they are a worked case, a popular source, a test of one picture and a capstone. The page never says so. The heading promises "Six ways" and the reader is then given eight numbered cards in a row with no grouping.
- The same six items appear in three different orders on one page: the figure puts non-physical form fourth, the table puts it last, the page list puts it first. The caption explains the figure's order ("the order here follows the grouping used on" another page) and does not explain why the table beneath differs. There is no map from type to page.
- "What this part establishes" leaves four of the eight pages out. It has no sentence on non-physical patterns, on self-organization, on the Sun or on the 1979 book. The front-matter description has the same gap: "Non-physical patterns, a force of consciousness, self-organization toward mind, and entanglement from the Big Bang." The home page's card for this part was updated to mention the Sun and "the new physics of 1979"; this page was not.
- General reader: a clear lede, then two walls (the table, the final paragraph), no suggested starting point, and no sign of length or difficulty. The eight pages run to about 37,600 words, close to three hours of reading.
- Informed reader: served by the table.
- Specialist: cannot tell which page holds the cosmology, the precision-physics bounds or the philosophy of selves without opening each one.
- Auditor: one status label on the page. Nothing here says that two of the eight pages were added later without independent review, or that 16 of the part's 61 claims rows are Project inference. Both facts are on `appendix/status.md`.

**6. What a specialist would want that is missing, buried or imprecise.**
- A type-to-page map, and the rung of the site's ladder that each type sits on. The content pages place collapse at rung 5 and non-physical views at rung 6; the index never mentions the ladder.
- The "Intrinsic nature" row says "Nothing, in Russellian forms; some versions add physical commitments" and names no version. The fundamental page names two (Shani and Keppler; D'Ariano and Faggin).
- "the quantum Zeno problem" is stated and not explained. `consciousness-as-force.md` explains it under "Reading three: a collapse law".
- One plain line each on how "Outcome selection" differs from "Collapse law": changing the odds of outcomes, against changing the rule by which a superposition ends.

**7. Recommendations.**
1. [framing] Group the eight cards into three movements, each under a one-line heading, and say in one sentence that the six types cover the first four pages and the last four test one picture. Suggested headings: *Views that add something to physics, or nothing* (pages 1 to 3); *Does nature organize itself toward mind?* (page 4, then the Sun as its worked case); *Is everything one entangled whole, and where would a self come from?* (the popular picture, the test, what is still needed). Implementation note: `.es-cards` numbering restarts in each list (`counter-reset: es-card`), so three lists need a shared counter to keep 01 to 08.
2. [framing] Replace the single "What this part establishes" paragraph with eight plain lines, one per page, each keeping its hedge. Drafts, taken from each page's own "In brief":
   - *Patterns from beyond the physical: the experiments cited are real; the hypothesis gives no mechanism, and this site found no reported result of the kind its own criterion asks for.*
   - *A fundamental force: a new force on ordinary matter is tightly bounded at everyday ranges, only loosely in laboratory tests at molecular ranges, and not at all if it depends on how matter is organized; a mental bias on quantum outcomes would generically allow signaling and the best direct tests have not confirmed one; a collapse law tied to consciousness is untested.*
   - *Fundamental without a force: views that add nothing to the equations cannot be refuted by precision physics and, for the same reason, predict little.*
   - *Self-organization: order that builds itself needs a flow of energy, interacting parts and nonlinear dynamics; no modern proposal for a law of increasing complexity names mind as its destination; a drive toward mind is neither required by the evidence nor excluded (Project inference).*
   - *The Sun: it supplies the energy flow, almost all the power reaching Earth's surface, and no entanglement that anything on Earth could use (the conclusion is Project inference).*
   - *Wu Li: the picture of one connected pattern rests on an experimental fact since confirmed; the hope that the connection carries messages was closed by theorem; the larger readings are open or not for physics to decide (this site's sorting).*
   - *Entanglement from the beginning: if the universe's state is typical, each part is entangled with the whole and almost no two parts with each other; within standard quantum theory no entanglement carries a signal.*
   - *Selves: on any of these views a self needs closed-loop organization that neither chain-like causation nor entanglement provides by itself (Project inference); how separate subjects come out of a whole is unsolved.*

   Update the front-matter description to match.
3. [add] Add a column to the table headed *Treated on* (or one line under the figure): Interaction, Outcome selection and Collapse law on "A fundamental force of consciousness?"; Teleological principle on "Self-organization to realization"; Intrinsic nature on "Consciousness as fundamental, without a force"; Non-physical form on "Patterns from beyond the physical".
4. [layer] Add a plain-language opening above the taxonomy and link the table's terms to the glossary entries that already exist. Draft: *Some people answer the site's question by saying that matter alone, however arranged, cannot make a mind: something more is needed. This part asks one thing of every such answer: what would it change about how matter behaves? An answer that changes something can be tested; some versions have been tested and found little room, others have not been tested yet. An answer that changes nothing cannot be tested by physics and has to show what it explains instead.* Gloss the Zeno cell in a few words taken from the force page.
5. [signpost] Give each card a level and a length, and add one line per audience. From this review: Wu Li is the most accessible of pages 5 to 8 (about 22 minutes, no mathematics); the Sun is number-heavy (about 20 minutes); cosmic entanglement is the most technical (about 22 minutes); selves is philosophy-heavy (about 17 minutes). For the auditor, add one sentence: which pages were added on 6 December without independent review, and the share of Project-inference rows, with a link to the status page.
6. [framing] Put the figure, the table and the page list in one order, and rewrite the thread note so that it no longer repeats the lede. On narrow screens the six-column figure cannot be read without the lightbox (11-pixel text in 112-pixel columns, with single words such as "that" and "through" stranded on their own lines); since the table repeats it, consider showing only the table below a breakpoint.

## docs/beyond/sun.md

**1. Plain takeaway.**
Nearly all the power that reaches Earth's surface is sunlight, and Earth sends the same amount of energy back to space in a more spread-out, less useful form; that difference is what weather, plants and brains run on. The page finds that the Sun delivers no quantum entanglement that anything on Earth could use. Light does create entangled pairs where plants absorb it, but by the site's own estimate and reasoning they stay local, do not last and have no shown function, and the page's overall conclusion is labeled as the site's own inference.

**2. Reading level now.**
- Lede: informed. Evidence: after a general first sentence it gives "about 122,000 terawatts absorbed" and "more than twenty times the entropy", and entropy is never explained.
- In brief: specialist. Evidence: 18 numeric tokens in 211 words, among them "an export of about 6 × 10¹⁴ W/K, or some 6 × 10³⁷ bits per second".
- Body: informed, with specialist stretches. Evidence: the arithmetic is shown step by step, but "Is sunlight entangled?" displays the photon-occupation formula and quotes "a state fidelity of 0.826(24)".

**3. First wall.**
"tests a stronger reading of it: that the Sun provides an entangled basis for complexity and self-organization" (lede, second sentence). The phrase "an entangled basis" is neither explained nor attributed: the reader is not told what it would mean for light to be entangled, or who holds the claim. Two sentences later "entropy" arrives undefined.

Terms without a plain meaning at first use: entropy (the page's pivotal word, never defined here and absent from the glossary); entangled, in "an entangled basis" (glossary link only in the first body section); thermal light (lede; glossary link only in the fourth body section); modes (In brief; defined later in the body); pure state (In brief and the third reading; not in the glossary); albedo; "postselected"; kT.

**4. Section map.**
- "In brief": CORE as a summary, but written at specialist level.
- "Contents": APPARATUS.
- "Three roles and one claim": CORE. It sets up the three readings. Its gravity paragraph, with two mass parameters to eight figures, is DETAIL.
- "The budget": DETAIL. Gist: *Earth absorbs about 122,000 terawatts of sunlight, against about 47 from its own interior and 3 to 5 from the tides, so sunlight is all but a few hundredths of a percent of the power reaching the surface.*
- "Energy is returned; entropy is the product": CORE for its first two paragraphs; DETAIL from the worked example to the end. Gist for the detail: *For each packet of sunlight Earth takes in, it sends about twenty-three weaker packets of heat back out. That downgrading, not the energy, is what does the work, and it lets sunlight drive chemistry that ordinary warmth essentially never could.*
- "Is sunlight entangled?": CORE as a question, DETAIL in execution (a formula, three measured properties, one experiment). Gist: *Sunlight is the disordered glow of a hot body. No arrangement of mirrors and lenses can turn light of that kind into entangled beams, and the one experiment that entangled a photon from the Sun made the entanglement in the laboratory.*
- "Entanglement made on arrival": DETAIL. Gist: *When photosynthesis absorbs light, each step that moves an electron makes one entangled pair of electrons inside one protein, about 10³³ a second worldwide by this site's own estimate. A lamp of the same color would do the same, nothing links one pair to another, and no function has been shown to depend on them.*
- "What self-organization needs, and what the Sun gives": CORE.
- "An entangled basis", read three ways (the H2 puts the first three words in quotation marks): CORE. This is the verdict table.
- "Where this leaves the question": CORE.
- "Claims and their status", "Explore further": APPARATUS.

Note for whoever adds depth markers: on this page the H2 boundaries do not coincide with the depth boundaries. Two sections are CORE for a paragraph or two and DETAIL after that, so markers at heading level alone will not be enough.

**5. Narrative.**
- The first sentence is the best opening among these pages: "Almost everything on Earth that builds and keeps its own order, from a thunderstorm to a brain, runs on sunlight." The second sentence spends that goodwill on a claim with no owner. A later heading sets "An entangled basis" in quotation marks, and no source for the phrase is ever given. The methodology page says the page answers a request put to the site; `synthesis/thread.md` and `synthesis/constellation.md` say as much about themselves ("put to this site"); this page is silent, so the reader may suspect a straw man.
- Why the page matters to the site's question is stated only at the end: "The Sun and the Earth are the largest worked example available." That sentence belongs in the top layer.
- The three readings promised in the first section are hard to follow through. Reading 1 is "Is sunlight entangled?", reading 2 is "Entanglement made on arrival", then a section on self-organization interrupts, and reading 3 is argued only after the summary table ("The third reading needs a word."). No heading says which reading it answers.
- The page runs on triples, six of them: three roles, three readings, "Three numbers", "Three features", three requirements, "three places". The three roles of the opening become "two measurable senses" in the conclusion. A reader loses track of which triple is in play.
- The ending lands: "If entanglement matters for mind, the Sun's part is to pay for making it, again and again". The sentence after it is a bolt-on: "The next page turns to a book that drew a larger lesson from the new physics". Larger than what? This is the weakest join in the part.
- Sags: "The budget" (a nine-row table that repeats the figure above it); the paragraph that begins "Two further numbers show why sunlight can do what warmth cannot"; and the paragraph that leans on another page's experiment, "a laser keeps two spins as ordered as at a sixth of a kelvin in a warm crystal", which means nothing to a reader who has not read that section.
- Repeats: the same 18-word quotation from Peres and Terno appears here and on the next page; Popescu's "thermalisation results from entanglement between system and environment" and Chen's "objective and impure" reappear two pages on; the light-harvesting paragraph condenses `evidence/quantum-biology.md` (acknowledged by a link).
- Front matter: lede, thread note and In brief put about 365 words of summary before the first body sentence, and none of it is in plain words.

**6. What a specialist would want that is missing, buried or imprecise.**
- Photon statistics. The page says the photons arrive "unentangled with one another" and never says that thermal light does carry classical intensity correlations (bunching, the Hanbury Brown and Twiss effect). A reader may take the word "unentangled" to mean uncorrelated. (My knowledge; not in the site's record.)
- The precise sense of "classical" (a non-negative P function) is described but not named, and the page admits the gap: "which this site has not traced to a passage it could read".
- Scope. The title, the description and the conclusion speak of "the solar system"; every number is Earth's, with the Moon as a control. "Its light delivers nearly all the power that reaches a planet's surface." is not true of the giant planets, several of which radiate substantially more than they absorb, nor of tidally heated moons. (My knowledge.)
- Free energy against power. The 99.96% is derived as a share of power and is then used as a share of free energy (see Defects in the Part-level section).
- Radical-pair lifetimes. "this site found no such figure for a working reaction center". The transient-EPR literature on spin-correlated radical pairs in reaction centers is where a specialist would look. (My knowledge; no numbers offered here.)
- The same quantity appears as "some 6 × 10³⁷", as 6.4 × 10³⁷ and as "about 7 × 10³⁷" bits per second. The two accountings behind the difference are both on the page, but no line ties them together.

**7. Recommendations.**
1. [add] A plain-language opening. Draft: *Nearly all the power that reaches Earth's surface is sunlight. Earth sends the same amount of energy back to space, but in a more spread-out, less useful form, and that difference is what weather, plants and brains run on. Does sunlight also bring the quantum link called entanglement? This page finds that it brings none that could be used. Light does create such links where a leaf absorbs it, but on this site's own count and reasoning each stays inside one protein, does not last, and has no job that anyone has shown.*
2. [framing] A short note, in the style of the one on `wu-li.md`, saying where the tested claim comes from (a question put to the site, as the methodology page records) and that the page was added on 6 December and has not been independently reviewed. Move the "largest worked example" idea into the thread note, which is framing text.
3. [signpost] Carry the three readings through. Add a small label above each of the three sections that answer them (*Reading 1 of 3: the light arrives entangled*, and so on), and add a link from the In brief to the three-readings table, or repeat that table's first two columns as a strip inside the In brief card, so the verdict is visible before the arithmetic.
4. [layer] Mark "The budget" and "Entanglement made on arrival" as detail, with the gists above, and fold the nine-row budget table under a disclosure labeled *The numbers and their sources*, keeping the figure. The home page already uses `<details>` this way. Add a folded note for specialists holding the caveats in item 6 once they are sourced.
5. [defect] Correct the two slips listed under Defects (the 22.7 and the "99.96% of the free energy"), and the figure caption's "The middle group is one author's estimates": the human-activity dot in the third group is from the same author.
6. [add] Put the page's working vocabulary in reach of the top layer: link glossary terms in the lede and In brief (adding a link changes no wording), add glossary entries for entropy and pure state, and add the status label to In brief bullet 5, which states a Project-inference claim with only an "if".

## docs/beyond/wu-li.md

**1. Plain takeaway.**
A widely read book of 1979 told general readers that the new physics shows a connected world, and it was right about one remarkable experiment: two particles prepared together give matching results that no account can reproduce if each particle only carries its own instructions. Its hope that this link could carry messages faster than light has been ruled out by mathematical proof. Its larger ideas (that observers help make reality, that the world is one living pattern, that physics echoes Eastern teachings) have not been confirmed and, on the site's own sorting, remain open or are not for physics to settle. The site quotes the book from search fragments and did not read it through.

**2. Reading level now.**
- Lede: general. Evidence: "an overview of quantum mechanics and relativity with no mathematics in it", and no technical term is left unexplained.
- In brief: informed. Evidence: "loophole-free experiments" and "the linearity of quantum mechanics" are used without a gloss.
- Body: informed, general in the two history sections, briefly specialist inside quotations. Evidence: "must in some cases depend on variables that are controlled by experimenters in far-away, space-like-separated regions".

**3. First wall.**
In brief, third bullet: "Entangled pairs are correlated in a way that no local account explains, which one experiment had shown by 1979 and loophole-free experiments have confirmed since." Three ideas are unexplained at once: entangled, local account, loophole-free. The page never links the word "entangled" to the glossary and never says what it means.

Terms without a plain meaning at first use: Bell's theorem (named in the In brief and through the first section, glossed only in the third); entangled; "local" (account, causes, hidden variables); loophole-free; the Einstein-Podolsky-Rosen effect; "implicate order" (it stands in an H2 heading and is never defined); superposition; "typical" (of the universe's state).

**4. Section map.**
- "In brief": CORE as a summary.
- "Contents": APPARATUS.
- "A writer's book, and the circle it came from": DETAIL (history and provenance). Gist: *The book was written by a non-physicist who took part in a 1970s Berkeley discussion group and a 1976 workshop on physics and consciousness, and it won a National Book Award. This site quotes it from search fragments and did not read it through.*
- "Wu Li: five readings of one word": DETAIL, except its last paragraph, which is CORE. Gist: *The title reads a Chinese word for physics as patterns of organic energy. This site accepts "patterns" as a fair gloss on particle physics and says that "organic" is a reading added to the physics, not part of it.*
- "What the book claims": CORE.
- "What it got right: the correlations are real": CORE.
- "What theorems closed: the connection carries no message": CORE, with a DETAIL middle (who proposed and who refereed what). The worked example "A copier would be a telegraph" is the best teaching device on these pages.
- "What changed: the observer": CORE.
- "One pattern, and the implicate order": CORE, short, a preview of the next page.
- "The parallels with Eastern thought": DETAIL. Gist: *Critics dispute the claimed parallels. On this site's own reading a likeness becomes evidence only if the two descriptions were reached independently, are precise enough to fail, and lead to a confirmed prediction, and these parallels take the first step at most.*
- "Where this leaves the question": CORE.
- "Claims and their status", "Explore further": APPARATUS.

**5. Narrative.**
- The opening works. It is concrete, it has a person and a date, and it promises a verdict: "The conclusions drawn from that fact went further than the fact does."
- Why the page matters to the site's question is not said until the fifth body section: "For this site the moral is in the word that the two proofs share." The point that follows is the best link to the seed question in this group: "the linearity of quantum dynamics is what keeps nonlocal correlations from carrying messages". It deserves a place in the top layer.
- The thread note does not bridge from the Sun page. Its second sentence does not follow from its first: "A famous book of 1979 saw in the new physics one connected pattern."
- About 850 words of publishing history and title-reading come before the five claims. They are engaging and they are background; the site's question is absent from them.
- The five claims are presented in one order under one set of names in "What the book claims" (observer, Bell, faster than light, one pattern, West and East), and then judged in another order under two further sets of names: in the figure ("Nonlocal correlation", "Faster-than-light influence", "The participating observer" and so on) and in the section headings. A reader mapping claim to verdict has to translate twice.
- The ending lands. "Two things in the book survive translation into this site's terms" is generous and exact, and the hand-off to the next page is clean.
- Repeats: the Bell experiments (`physics/entanglement.md`); the same Peres and Terno sentence as the previous page; the two Wheeler quotations, the Stenger quotation and "Even the classical correlations must be small", all of which recur on the next page; the Bohm and Atmanspacher quotations, which are also on `consciousness-as-fundamental.md`.
- A strength to protect: the note "How the book is quoted here", with "This project did not read the book through."

**6. What a specialist would want that is missing, buried or imprecise.**
- "In 1979 the experimental case rested on one measurement." The In brief says the same ("one experiment had shown by 1979"). As a statement about the book's sources this may be right; as a statement about the field it is not. By my knowledge of the literature, at least two further atomic-cascade tests had been published by 1976 (Clauser; Fry and Thompson), and one unpublished test had disagreed with quantum theory (Holt and Pipkin). None is in the site's reference list. Verify before changing anything.
- The page's two senses of "connected" have standard names in the foundations literature: parameter independence, which holds, and outcome independence, which fails. A philosopher of physics will look for them. (My knowledge.)
- The assumption that experimenters' choices are independent of the hidden variables, and the superdeterminist minority view, are on `physics/entanglement.md` and absent here.
- The term "implicate order" is undefined, and Bohm's pilot-wave theory, the precise nonlocal theory behind his holism, is not mentioned. (My knowledge.)
- The no-signaling theorem is credited to "two papers of the late 1970s" through "a summary of Kaiser's history". The primary papers are not cited and are not in the reference list.

**7. Recommendations.**
1. [signpost] Number the five claims once and carry the numbers through. Without rewriting any sentence: add small labels (*Claim 1 of 5* to *Claim 5 of 5*) above the five verdict sections, add a line under each bold claim in "What the book claims" that points to its verdict section, and redraw the figure with the same numbers and the same names. Choose one order (the figure and the verdict sections already agree).
2. [framing] Rewrite the thread note to bridge from the Sun page and to state the stake. Draft: *The last two pages asked where the order around us comes from, and found energy flow, not entanglement. The part now turns to the picture most people have in mind: that the world is one connected whole. Its best-known statement is a book of 1979. This page asks what has held up, and finds that the property the seed question asks about, linearity, is what stops entanglement from carrying messages.*
3. [add] A four-line aside above the In brief, headed something like *Words this page needs*, in plain words: entangled (use the site's own gloss from the next page, a joint state that cannot be split into a separate state for each); local account; Bell's theorem (use the page's own later sentence about particles that carry their own instructions); loophole. Link "entangled" to the glossary. Add a status label to In brief bullet 5, which reports the site's own sorting.
4. [layer] Mark the first two sections as background, with the gists above, and add a link after the thread note that skips to the five claims. Keep the sections on the page: they are the hook for a general reader.
5. [defect] Check "rested on one measurement" against the record of Bell tests before 1979, and define "implicate order" where the heading uses it or flag that the page does not.
6. [add] A folded note for specialists that names the standard terms for the two senses of "connected", points to the superdeterminism caveat on `physics/entanglement.md`, and cites the primary no-signaling papers once they have been verified.

## docs/beyond/cosmic-entanglement.md

**1. Plain takeaway.**
Many people picture the universe as one connected whole ever since the Big Bang, with a universal mind behind it; physics supports less of this than it seems to. What was special about the early universe was how smooth and orderly it was, not how connected. If the universe is entangled as a whole, which rests on an assumption and has not been observed, then almost no two particular things in it are entangled with each other, and by standard quantum theory no such link can carry a message. Physics neither needs a cosmic mind nor rules one out, and any such view still has to explain how separate minds come out of the whole.

**2. Reading level now.**
- Lede: specialist after its first sentence. Evidence: "has an exact classical model for position and momentum measurements".
- In brief: specialist. Evidence: the second bullet opens with a 49-word sentence that includes "an enormously squeezed state that is Gaussian, made by linear dynamics, entangled on the usual split into waves k and −k".
- Body: specialist. Evidence: a displayed two-mode squeezed state and "under a Hamiltonian quadratic in the field". The page does translate when it tries: "In words: whenever wave k holds n quanta, its partner holds exactly n too".

**3. First wall.**
Lede, third sentence: "the entanglement that standard inflationary theory says inflation left behind has an exact classical model for position and momentum measurements". Four unexplained ideas arrive together: a "typical" state (earlier in the same sentence), inflationary theory, an exact classical model, and position and momentum measurements.

Terms without a plain meaning at first use: typical (lede and In brief; explained in the body as "like one picked at random"); qubit (31 uses, never defined, not in the glossary); nats (12 uses, never defined); horizon; "Hamiltonian quadratic in the field"; "two-point" statistics; unitary and "non-unitary"; squared concurrence.

The page does gloss many terms well at first body use (entangled, Gaussian, separable, Wigner function, tensor product structure, Markov blanket). The problem is the top layer, which uses them before the glosses arrive.

**4. Section map.**
- "In brief": CORE as a summary, at specialist level.
- "Contents": APPARATUS.
- "The intuitive picture": CORE. It states the four claims the page then tests.
- "What made the beginning special": CORE in its conclusion, DETAIL in its support. Gist for the detail: *The early universe was special for being extraordinarily smooth and low in entropy. That is a statement about order, and specialists still dispute how to state it exactly.*
- "The vacuum is entangled, within limits": DETAIL. Gist: *Quantum field theory says even empty space is entangled between regions, with no need for a Big Bang, but the theorems concern whole regions with infinitely many degrees of freedom; among the finitely many that a detector or a brain could use, such entanglement is uncommon.*
- "Inflation's squeezed pairs": DETAIL, the most technical section in this group. Gist: *Standard inflationary theory says the early expansion left pairs of opposite ripples in a state that is, on paper, enormously entangled. It is the kind that an ordinary classical model reproduces for the usual measurements, what it means is disputed, and no observation has shown it to be quantum.*
- "Everything entangled, almost nothing pairwise": CORE, the page's key insight. Its two data tables (18 rows) are audit detail.
- "A web made recently, not inherited": CORE, short.
- "Spacetime from entanglement": DETAIL. Gist: *Some research builds space itself out of entanglement, but the results hold for model universes unlike ours and none concerns consciousness.*
- "What follows and what does not": CORE.
- "From one state to many observers": DETAIL. Gist: *Once the world is divided into parts, physics has an account of how separate observers who agree with one another arise from one quantum state without invoking consciousness; critics say that account still rests on unsettled assumptions.*
- "Where a consciousness force could enter": CORE in outcome, DETAIL in length (about 700 words). Gist: *Taking each kind of view in turn: universal entanglement gives a force or a mental bias no channel; a collapse that shaped the early universe could not, if causes come first, have been caused by observers who arose later (this site's inference); and views that add nothing to physics are not refuted but still owe an account of how one cosmic subject yields many.*
- "Verdict": CORE.
- "Where this leaves the question": CORE.
- "Claims and their status", "Explore further": APPARATUS.

**5. Narrative.**
- The first sentence invites: it states a picture the reader probably holds. By the third sentence the lede has become an abstract for physicists. Lede, thread note and In brief put about 360 words of summary before the body, all at specialist level.
- Why the page matters is clear, and the scaffold is good: "The picture bundles four claims, taken in turn below", closed by a four-item "Verdict". The scaffold is not carried through the middle. Nine sections lie between the announcement and the verdict, none says which claim it answers, and two are side-trips (the vacuum; spacetime). The reader cannot tell where claim 2 ends and claim 3 begins.
- The key insight has a memorable form: "'Everything is entangled' is true globally and false pairwise." It sits third in the In brief, behind the hardest bullet on the page.
- "Where a consciousness force could enter" is mislabeled. It covers five kinds of view, and at least two of them are explicitly not a force: cosmopsychism ("it adds nothing to the dynamics") and teleology ("adds no local force").
- The ending is doubled: "Verdict" lands in plain words, and "Where this leaves the question" then re-lands it in rung vocabulary. "The cosmic case answers cleanly." overstates a page whose own claims table marks the quantum origin of the fluctuations Contested and whose body says typicality is assumed, not observed.
- Sags: "Inflation's squeezed pairs" (about 740 words, one formula, several named disputes in a single paragraph), and the Markov-blanket paragraph in "Where a consciousness force could enter", a list of who said what.
- Repeats: the second paragraph of "The intuitive picture" (Nadeau and Kafatos, Stenger, Schaffer) closely tracks `consciousness-as-fundamental.md`; the factorization paragraph is given again on the next page with the same five sources in the same order; the Markov-blanket critique appears on four of the part's eight pages; the Wheeler pair of quotations was on the previous page.
- Visuals: the page has two figures, both twin line charts of toy-model data, both in one section, each followed by a full data table. The 12-row table and its note are copied from the toy-models appendix. The page's central idea (each part tied to the whole, no two parts tied to each other) has no conceptual picture. Exponents are typed with carets here ("10^(10^123)", "e^100/4", "7 × 10^42") while the Sun page uses superscripts.

**6. What a specialist would want that is missing, buried or imprecise.**
- A test is asked for and not given. The page cites Green and Porto only for "current cosmological data is consistent with either possibility" and then asks in "Questions to take further" what measurement could show a quantum origin. `synthesis/open-questions.md` says those authors propose one, in the non-Gaussian statistics. It is buried on another page.
- Quantum discord, the concept behind the page's "large quantum correlations", is named on `physics/linear-equivalence.md` and not here.
- The observational basis for calling the fluctuations Gaussian (the limits on primordial non-Gaussianity) is not cited, and the phrase "made by linear dynamics" holds at leading order only. (My knowledge.)
- How a pair is judged entangled in the two figures is stated only in the SVG hover text ("negative partial transpose"); the caption and the body do not say.
- "Average for a random 8-qubit state (Page): 0.6873." The name is uncited here (see Defects).
- Typicality: "like one picked at random" should say at random among which states. The caption does say that random pure states are "standing in for a typical state".

**7. Recommendations.**
1. [add] A plain-language opening, and a four-row strip inside the In brief card that reuses the Verdict's own bold leads (the beginning was a unity; everything is still entangled; that entanglement connects us; a consciousness behind the whole gives rise to minds), each with its short answer and a link to the section. Draft opening: *Many people picture the universe as one connected whole ever since the Big Bang, with a universal mind behind it. Physics supports less of this than it seems to. What was special about the early universe was how smooth and orderly it was, not how connected. If the universe is linked as a whole, which rests on an assumption and has not been observed, then almost no two particular things in it are linked to each other, and by standard quantum theory no such link can carry a message. Physics neither needs a cosmic mind nor rules one out, and any such view still has to explain how separate minds come out of the whole.*
2. [signpost] Tag each body section with the claim it answers, as a small label above the heading: claim 1 for "What made the beginning special"; claim 2 for the vacuum, inflation, pairwise and "web" sections; claim 3 for "What follows and what does not"; claim 4 for the last two. Mark "The vacuum is entangled, within limits" and "Spacetime from entanglement" as side-trips.
3. [layer] Mark "Inflation's squeezed pairs" as detail with the gist above, and fold the two data tables under disclosures labeled *The numbers behind this figure*, or replace the second with a link to the toy-models page, which holds the same table. Keep the figures.
4. [add] Three one-line definitions in an aside before the first figure, in plain words: qubit (the simplest quantum system, with two states); nat (the unit used here for the amount of entanglement; a fully entangled pair of qubits has 0.693, a figure already on the page); typical (the page's own "like one picked at random"). Add a simple conceptual diagram of the central idea, each part tied to the whole and no two parts tied to each other, as the general reader's figure.
5. [defect] Link "(Page)" to the existing reference; set exponents as superscripts to match the neighbouring pages (a change of typography, not of any value); state the pair-entanglement criterion in the figure captions.
6. [signpost] Reduce repetition by pointer, not by cutting: at the factorization and Markov-blanket paragraphs add a line saying where the topic is treated in full, decide which page is the home of each topic, and add a folded note for specialists that brings Green and Porto's proposed test and the discord remark onto this page.

## docs/beyond/selves.md

**1. Plain takeaway.**
On this page's account, feeling something is not the same as being a self. A self also has to keep itself going, steer by some picture of itself, and remember; the page argues, as the site's own reasoning, that those jobs need feedback, where what a system does comes back to affect it, and that dependable memory needs more than effects that merely add up. Entanglement is a relation between things and not a picture of anything, so by itself it supplies neither the self-picture nor the memory. There is no agreed account, in philosophy or in physics, of how one great whole would divide into separate selves.

**2. Reading level now.**
- Lede: informed. Evidence: "need closed causal loops, that a robust memory also needs nonlinearity".
- In brief: informed, leaning specialist. Evidence: "its physical twin, the factorization problem, is also unsolved", and a second bullet of 45 words.
- Body: informed, in a philosophy-seminar register, with specialist citation density. Evidence: "Individuation from a cosmic whole" carries 18 citations in about 650 words, and the second body section "calls autonomous systems 'Markov blankets of Markov blankets'".

**3. First wall.**
Lede, second sentence: "steering by a self-model need closed causal loops, that a robust memory also needs nonlinearity, and that entanglement as such supplies neither". Three technical ideas arrive in one clause with no example. The plain version exists, but two sections later: "all require that some of a system's outputs return as its own inputs".

Terms without a plain meaning at first use: closed causal loop; "The free-energy line" (never introduced; see Defects); Orch OR and "un-orchestrated" collapse (no gloss, no glossary link); the combination problem (named, not explained on this page); fixed points; "transparent self-model"; "self-evidencing"; superposition and "collapse threshold".

**4. Section map.**
- "In brief": CORE as a summary.
- "Contents": APPARATUS.
- "Sentience is not self-awareness": CORE.
- "What theories of the self propose": CORE for the table and its lead-in; DETAIL for the two paragraphs after it. Gist: *Each of the six ingredients comes from a different theory, and the best-known way of drawing a self's boundary in statistical terms is disputed.*
- "Which ingredients need closed loops": CORE, the page's central argument. The paragraph on linear fixed points and the two worked examples are DETAIL. Gist: *A loop whose effects merely add can hold a value only if it is tuned exactly, and then it holds its errors too; a dependable memory needs something more. A looped system can be copied by a loop-free one for any length of time fixed in advance, so the claim is about how a system is organized, not about what it does.*
- "Entanglement holds no self-model": CORE.
- "Individuation from a cosmic whole": CORE as a question. Its three H3 subsections are DETAIL.
  - "The decombination problem". Gist: *If there is one cosmic mind, there is no accepted account of how it yields many separate minds, and philosophers disagree on whether this is the same puzzle as building one mind out of many small ones.*
  - "The factorization problem". Gist: *Physics has a matching gap: the quantum state of the universe does not say how to divide it into parts, and recent work points to more than one possible division.*
  - "Levin's scale-free selves". Gist: *One research program treats selves as coming in every size from groups of cells up. This site notes that the program credits competencies to cells that run with no feedback, which its own closed-loop thesis disagrees with unless a shared list counts as a loop.*
- "Momentary selves": DETAIL. Gist: *The idea that a self lasts a moment and is then succeeded is old, in James, Buddhist scholasticism, Whitehead and Strawson; by this site's reading none of them gets the length of a moment from how long entanglement lasts.*
- "What a force or cosmic mind would still have to explain": CORE.
- "Where this leaves the question": CORE.
- "Claims and their status", "Explore further": APPARATUS.

**5. Narrative.**
- This page is the part's capstone. Four earlier pages hand their open question to it (the Platonic page, the fundamental page, self-organization, and the cosmic page twice). It has the least inviting opening of the four: a thesis statement with no example, no image and, alone among these pages, no figure. A page about loops, boundaries and self-models has nothing to look at.
- The thread note is good: "what marks off one subject from the whole?"
- The page gives three different lists of what a self needs and never reconciles them. The lede has three: "a boundary it maintains, a model of itself, and a memory that ties its moments together". The table has six, and memory is not among them. The closing section has four ("Four things would still need explaining"), where memory returns as "Continuity". The argument about nonlinearity is an argument about memory, which the six-ingredient table does not contain.
- "Which ingredients need closed loops" sorts five of the six ingredients and leaves the first, the boundary, unsorted. The closing section then says all four of its items need explaining "each through closed-loop, nonlinear organization", though no argument was given for the boundary or for selectivity.
- "Levin's scale-free selves" is filed under individuation, but its point concerns loops: "so this page's closed-loop thesis disagrees with Levin here". It belongs with the loop argument.
- The individuation section is mostly repetition. Its factorization subsection repeats the previous page's paragraph (same five sources, same quotations) and adds one source and one inference. Its decombination subsection hands off in a circle: `consciousness-as-fundamental.md` sends the reader here for "what makes one self-aware entity", and this page sends the reader back there for the proposed answers. In about 650 words the section names four "problems" (combination, decombination, factorization, boundary).
- "Momentary selves" interrupts the line of argument between individuation and the wrap-up, and it carries an auditor's aside in the main text, on whether a phrase of Whitehead's dates from 1929 or 1933.
- The ending is the best closing line in the part: "experience might ride on brief entangled episodes while the self that remembers them is rebuilt by classical, nonlinear, driven loops". But this is the last page of Part IV and nothing closes the part; the next link is simply "Evidence".
- The worked examples overlap earlier pages. The first reaches the conclusion of the example on `self-organization.md` by another route. The second, "What it costs to remove the loop", repeats the example on `consciousness/function-or-substrate.md` (41 nodes, 60 connections, 4T + 1), and that page shows the figure `unfolding.svg`, which this page does not use.
- The honest concession is a strength to protect: "So the claim that a chain cannot maintain or steer itself concerns causal organization, not behavior".

**6. What a specialist would want that is missing, buried or imprecise.**
The first three points are from my knowledge of the fields, not from the site's record.
- Philosophy of mind: the phenomenological position that all experience involves a minimal, pre-reflective self-awareness, which denies the clean split in the first section. The page offers only Friston as a dissenter. Also missing: the distinction between a minimal and a narrative self; Parfit and Dennett on continuity and on momentary or narrative selves.
- Neuroscience: the page's point about linear loops is the fine-tuning problem of neural integrators, and its "several isolated ones" is attractor memory. A neuroscientist will look for that literature and find only a dynamics textbook and a toy model. Damasio's account of the bodily basis is also absent.
- Cybernetics: the theorem that a good regulator must model what it regulates is the classical support for linking a self-model to control. The page cites the 1943 paper only.
- Imprecise: self-maintenance in the autopoietic sense is a physical process of production. The unfolding concession applies to the control and self-model claims and not obviously to it; the page does not separate the two.
- Imprecise: three of the seven claims rows are Project inference, and two In brief bullets (the third and the fifth) state Project-inference claims with no marker.

**7. Recommendations.**
1. [add] One map of the argument, as a figure or a small table, since the page has none. Rows: the six ingredients plus memory. Columns: who proposes it; needs feedback?; needs nonlinearity?; supplied by entanglement?; where on this page. Fill it only from the page's own sentences, write *not argued on this page* where the page is silent (the boundary), and label it Project inference. This reconciles the lede's three needs, the table's six and the closing four without touching any sentence.
2. [add] A plain-language opening with one concrete contrast, using images the site has already verified on `question/regimes.md` (a row of dominoes; a pendulum clock, in which "the swing regulates the escapement that drives it"). Draft: *Feeling something is not the same as being a self. A self also has to keep itself going, steer by some picture of itself, and remember. A row of dominoes passes a push along and stops: nothing it does comes back to it. In a pendulum clock the swing regulates the very part that drives the swing. This page argues, and the argument is this site's own, that a self needs feedback of the second kind, and that dependable memory needs more than effects that merely add up. A quantum link between two things is a relation between them, not a picture of anything, so by itself it supplies neither the self-picture nor the memory. And there is no agreed account, in philosophy or in physics, of how one great whole would divide into separate selves.*
3. [defect] Fix the presentation defects listed under Defects: the status label written with a full stop inside the bold, which the script does not style; citations without parentheses; "The free-energy line"; the missing glossary link for Orch OR.
4. [layer] Mark the three individuation subsections and "Momentary selves" as detail, with the gists above. Add a four-row aside (*Four problems with one shape*) built from sentences already on the site: combination (many small subjects into one), decombination (one cosmic subject into many), factorization (one quantum state into parts), boundary (why experience has edges at the scale it does). Move the Whitehead dating aside into a note.
5. [signpost] Break the circular hand-off. At the head of "The decombination problem" add one line saying that the candidate answers are listed on the fundamental page and that this page adds only the physical twin and the comparison. Reuse `unfolding.svg` beside the second worked example with a pointer to `function-or-substrate.md` for the full treatment.
6. [framing] Close the part. Before the pager add a short box (*What Part IV leaves standing*) that restates the index's eight lines in three or four and hands on to Evidence with the page's own last sentence. At present the summary of the part exists only on the index, eight pages earlier.

## Part-level

**The story these pages tell.** After sorting the "beyond physics" views by what each adds, the part turns to the picture most people actually hold: that the world is one connected whole and that minds are pieces of it. The Sun page shows that the order we see on Earth is paid for by the quality of sunlight, and that the Sun sends no quantum links that anything could use. The Wu Li page traces the connected-whole picture to a famous book of 1979 and finds its central experiment sound and its hoped-for faster-than-light connection ruled out by proof. The cosmic page tests the picture against cosmology: the universe may be linked as a whole, but then almost no two things in it are linked to each other, and the link carries no messages. The last page asks what would still be needed to get a self out of any such whole, and argues, as the site's own reasoning, that the answer is feedback and memory, which quantum links do not provide. Together they point at the site's named idea: if such links matter to minds at all, they would have to be made locally and again and again, not inherited.

**Does the order serve the story?** Mostly. Wu Li, cosmic entanglement and selves form a tight run: the popular picture, the test, what is left. The Sun page belongs with self-organization, the page before it, as that page's worked case. The weak join is Sun to Wu Li, where the subject changes from energy to a book with one bolted-on sentence on each side. I would not move pages. I would make the three movements visible on the index and in the thread notes (index recommendation 1; Wu Li recommendation 2). One related slip lies outside my pages: `self-organization.md` closes by announcing the Sun page and then says "After it" comes the cosmic page, skipping Wu Li, which was inserted later. And the capstone problem stands: four pages hand their open question to `selves.md`, which is the least inviting of the four reviewed here and the most repetitive.

**Who gets what now.**

| Page | General reader | Informed reader | Specialist | Auditor |
|:--|:--|:--|:--|:--|
| index | Lede only; then two walls | Yes | Partly: no map from type to page | No: no status information |
| sun | Partly: first sentence, figure, the Moon as control; stopped by entropy and numerals | Yes | Mostly; gaps in item 6 | Yes for arithmetic; source of the claim and review status missing |
| wu-li | Mostly; the most accessible of the four | Yes | Partly; history and foundations gaps | Yes: the quotation note |
| cosmic-entanglement | No, after the first sentence | Partly | Yes | Yes: model keys and data tables |
| selves | Partly | Yes | Partly; philosophy and neuroscience gaps | Partly: labels unstyled, citations in another style |

**Repetition across the pages.**
- No-signaling: the same Peres and Terno sentence is quoted on `sun.md` and `wu-li.md` and paraphrased with the same citation on `cosmic-entanglement.md`. Three consecutive pages.
- Typicality and monogamy: previewed on `wu-li.md`, delivered on `cosmic-entanglement.md`, restated on the index.
- Wheeler's two quotations and Stenger's sentence: `wu-li.md` and `cosmic-entanglement.md`, consecutive pages.
- Factorization (Zanardi, Tegmark, Cotler, Carroll and Singh, Stoica, in that order with the same quotations): `cosmic-entanglement.md` and `selves.md`, consecutive pages.
- The Markov-blanket critique (Bruineberg; Aguilera): `self-organization.md`, `consciousness-as-fundamental.md`, `cosmic-entanglement.md` and `selves.md`. Half the part.
- Decombination (Miller, Shani, Chalmers) and the D'Ariano and Faggin sentence: `consciousness-as-fundamental.md`, `cosmic-entanglement.md`, `selves.md`.
- Popescu and Chen on entropy as entanglement: `sun.md` and `cosmic-entanglement.md`, with no cross-reference. The Sun page is in effect the worked case of "A web made recently, not inherited" and neither page says so.

Since the body text is fixed, the remedy is to name one home page for each topic and add pointer lines on the others, saying where the topic is treated in full and where a reader who has seen it can skip to.

**Inconsistency across the pages.**
- Status labels are written three ways: in parentheses mid-sentence, with a colon, and with a full stop inside the bold. The script styles the first two as coloured labels and not the third, because it strips a trailing colon and not a trailing full stop. On `selves.md` six paragraph-opening labels therefore show as plain bold while other labels on the same page show as coloured labels (inferred from the script; confirm in a browser).
- Citations: `sun.md`, `wu-li.md` and `cosmic-entanglement.md` put citations in parentheses; `selves.md` does not (45 of 45 in running text). Two other pages on the site share that second style.
- Exponents: superscripts on `sun.md` (58) and `selves.md`; carets on `cosmic-entanglement.md` (9). Worth a browser check as well: old-style numerals are set for running prose, and superscript glyphs beyond ¹²³ are missing from many text faces, so exponents such as 10¹⁷ and 10⁻⁴⁹ may render unevenly. Worked examples full of arithmetic would read better in lining figures.
- "Free energy" has two meanings two pages apart: the thermodynamic one on `sun.md` and in the glossary, and Friston's statistical one in "The free-energy line" on `selves.md`. Nothing tells the reader they differ.
- Two different assumptions carry the claims about an entangled whole: purity ("If the universe is in a pure state", Sun) and typicality ("if the universe's state is typical", Wu Li, cosmic, index). Neither word is in the glossary and neither is explained in any top layer.
- The top layer drops the hedges the body carries. Four In brief bullets state Project-inference claims without a label or a phrase such as "this site argues": `sun.md` bullet 5, `wu-li.md` bullet 5, `selves.md` bullets 3 and 5. A reader who stops at the In brief cannot tell established physics from the site's own reasoning.
- Summaries stack. On `sun.md`, `wu-li.md` and `cosmic-entanglement.md` the lede, the thread note and the In brief put 360 to 375 words of summary before the body. Each lede runs 115 to 130 words in the enlarged lede type. On two of the three pages all of it is at informed or specialist level.

**Aesthetics, as far as the source shows.**
- The lede rule (`h1 + p`) enlarges the first paragraph. Here that paragraph is a 115 to 130 word abstract, so the page opens with about ten lines of large type followed by a boxed note and a boxed list. It looks like three introductions.
- In brief bullets run to 45 and 49 words. The card and its arrow markers suit one-line findings.
- Figures: the six-column taxonomy figure is too fine for narrow screens; the Wu Li figure is clear but uses names and an order that differ from the text; the cosmic page's two figures are near-identical data charts with no conceptual picture; `selves.md` has none.
- Tables that repeat a figure (the Sun budget; both cosmic tables) lengthen the page for every reader in order to serve one.
- The stylesheet already defines six callout kinds and five status hues. A plain-words block and a depth marker should reuse existing hues and stay quiet, or the top of each page will become a stack of five boxes.

**Defects (all pages, collected).**
1. `sun.md`, "Where this leaves the question": "its light supplies 99.96% of the free energy that Earth's self-organizing processes degrade". The body derives 99.96% as a share of power ("so sunlight is 99.96% of the power arriving at the surface"), and the page itself insists that energy and free energy are different things.
2. `sun.md`, worked example "Twenty-three photons out for each one in": "The ratio is 5,772 ÷ 255 = 22.7." With the numbers shown the quotient is 22.6; 22.7 follows only from the unrounded 254.5 K. A smaller case in "Is sunlight entangled?": the exponent shown as 4.99 comes to 4.98 with the four-figure constants displayed. The conclusions are unaffected.
3. `wu-li.md`, "What it got right" and In brief: "In 1979 the experimental case rested on one measurement." Other Bell tests had been published by then (my knowledge; verify).
4. `cosmic-entanglement.md`, note under the second data table: "Average for a random 8-qubit state (Page): 0.6873." The name is unlinked and reads as the common noun; the reference `page1993` exists and the toy-models page cites it.
5. `selves.md`, "What theories of the self propose": "The free-energy line recasts the boundary as a Markov blanket". Friston's principle is not named or introduced anywhere on the page, and the phrase collides with the glossary's "Free energy".
6. `selves.md` (six places) and `sun.md` (one): the status label written with a full stop inside the bold is not recognized by `ephemeral.js`.
7. `selves.md`: citations lack the parentheses used on the sibling pages. `cosmic-entanglement.md`: caret exponents.
8. `index.md`: "What this part establishes" and the description omit four pages; "the quantum Zeno problem" is never explained on the page or in the glossary; the figure, the table and the page list run in three orders.
9. `wu-li.md`: "implicate order" stands in an H2 and is never defined.
10. `cosmic-entanglement.md`: the heading "Where a consciousness force could enter" covers views that add no force; the criterion for an entangled pair is given only in the figures' hover text.
11. `selves.md`: "Which ingredients need closed loops" never sorts the first ingredient, the boundary, yet the closing section asserts that the boundary needs "closed-loop, nonlinear organization".
12. `sun.md`, figure caption: "The middle group is one author's estimates"; one dot in the third group is from the same author.
13. Outside my pages but affecting them: `self-organization.md` says "After it" (the Sun page) comes the cosmic page.

**The five most valuable changes for this group.**
1. Make the part's structure visible. On the index: three movements, a type-to-page map, eight plain lines for what the part establishes, one order for figure, table and list, and a level and length on each card. In the thread notes: a real bridge from the Sun to Wu Li. At the end of `selves.md`: a short part-closing box.
2. Add a plain layer to every page and keep its hedges. Write a three-to-six sentence plain paragraph for each page (drafts are in the page sections above) and place it first under the title, so that it takes the lede styling and the existing lede drops to body size without a word of it changing. Link glossary terms on first use in the lede and In brief, append status labels to In brief bullets, and add glossary entries for the words these pages lean on and never define: entropy, pure state, typical state, qubit (with nat), superposition, Bell's theorem, inflation, the free-energy principle (with a note that it is not thermodynamic free energy), the measurement problem, the quantum Zeno effect.
3. Mark depth, and fold what only an auditor needs. Give DETAIL sections a visible marker and the one-line gists above; where a section is CORE for a paragraph and DETAIL after it, mark the block and not the heading. One way that keeps headings and anchors unchanged: a class on the heading that adds a small label and is copied into the "On this page" rail. Fold the data tables that duplicate figures under disclosures, as the home page already does. Under each thread note add one uniform line of reading advice: plain opening and verdict table for a short visit; sections marked core for the argument; detail for the numbers and disputes; claims table and "Try it" for checking.
4. Carry each page's claim scaffold from top to bottom. Number Wu Li's five claims, cosmic's four claims and the Sun's three readings; label the sections that answer them; put the verdict strip near the top; align figure names and order with the text. On `selves.md`, add the one map that reconciles its three lists.
5. Clean the presentation so sibling pages look like siblings, and fix the small defects. Teach the script to accept the full-stop form of the label; normalize citation wrapping on `selves.md` and exponents on `cosmic-entanglement.md`; link "(Page)"; correct the two slips on `sun.md`; say on `sun.md` where its tested claim comes from and, on both late-added pages, that they have not been independently reviewed; add pointer lines where consecutive pages repeat each other.

**Strengths worth protecting.**
- Candor about limits, in the text itself: the status labels, "this site's arithmetic", "this site found no such figure", and the note on how the book is quoted. A plain layer must not smooth these away.
- The worked examples, which show real arithmetic under memorable titles ("A copier would be a telegraph", "Twenty-three photons out for each one in", "How much entanglement is r = 50?"), and the habit of following a formula with "In words".
- The verdict devices: the Sun's three-readings table, the Wu Li five-claims figure, the cosmic four-item "Verdict". They need to be seen earlier, not changed.
- Several sentences that should become the top layer's raw material: the first sentence of `sun.md`, the Moon as a control, "true globally and false pairwise", and the closing sentence of `selves.md`.
