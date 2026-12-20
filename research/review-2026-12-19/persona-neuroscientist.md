# Persona review: the clinician-scientist

Paths are relative to `/Users/user/cdev/ephemeralsentience`. Quotations from the site are in curly quotation marks, are exact, and are at most 25 words each.

**The reader.** An anesthesiologist who also does EEG research on consciousness. Knows anesthetic pharmacology, the perturbational complexity index (PCI), the main neuroscientific theories of consciousness and the outline of the Orch OR debate. Has undergraduate physics and no more. Colleagues keep asking whether the brain is quantum. Wants three things: what the evidence shows, how strong it is, and what experiment would settle it.

**What was read.** The ten assigned pages, in the assigned order, in full. Three more pages were opened because a reader on this route would open them: `docs/explore/index.md` (it holds the fuller version of the route), the notice and xenon section of `docs/evidence/isotopes-and-spins.md` (the second provisional page), and `docs/appendix/status.md` (both notices point to it).

**Limits of this review.** Sources were not checked. The clinical content was judged against a specialist's working knowledge, and anything recalled from memory is marked as such. The site was not built; appearance was judged from the rendered screenshots already in the scratchpad.

## Summary

**Could this reader answer the colleagues afterwards? Yes.** That is the site's real achievement for this audience. This is the answer the ten pages support, with the page each sentence came from:

1. In the trivial sense, yes: all chemistry is quantum. The claim worth testing is that coherence, entanglement or collapse does work that classical chemistry could not (`docs/evidence/index.md`).
2. No mainstream theory of consciousness asks for it (`docs/consciousness/theories.md`).
3. Nobody has shown entanglement, long-lived coherence or collapse in neural tissue. The best-known theory, Orch OR, is about collapse, not entanglement, and what has been measured in purified tubulin is nanoseconds and nanometers against a required 25 ms across some 20,000 neurons (`docs/consciousness/quantum-mind.md`, `docs/evidence/microtubules.md`).
4. There are four hints. A xenon isotope effect in 80 mice is unreplicated, and spin was confounded with mass. Energy migration in purified microtubules was shortened by anesthetics and also by a convulsant. Microtubule drugs shift anesthetic sensitivity in opposite directions in different laboratories. MRI bursts read as entanglement are disputed by the method's originator, were linked to sleep without EEG, and are unreplicated (`docs/evidence/experiments.md`, `docs/evidence/microtubules.md`, `docs/evidence/imaging.md`).
5. The absence is weak evidence, because EEG, PET and functional MRI cannot see entanglement and the discriminating experiments have not been run (`docs/evidence/anesthesia-brain.md`, `docs/synthesis/verdict.md`).
6. Three experiments would settle parts of it: a blinded xenon replication with spin-free isotopes of neighboring mass, a measured decoherence time in microtubules, and an entanglement witness in living brain that follows experience, not responsiveness (`docs/evidence/experiments.md`, `docs/evidence/anesthesia-brain.md`).

**What it cost.** About 35,400 words on ten pages, roughly three hours of close reading. The six sentences had to be assembled from eight pages. The two best summaries on the route are in a part index the route does not mention and in a table on the status page in the Appendix.

**Is the clinical and neuroscientific material at specialist grade? Yes, with gaps.** `docs/evidence/anesthesia-brain.md` is something this reader would give to residents. The reading of the proponents' studies on `docs/evidence/microtubules.md` is what a good referee would write. The gaps are basic pharmacological facts (which anesthetics, what units, what doses) and the page in this reader's own specialty that the site could not finish.

**Is the quantum physics explained at the level this reader needs? The conclusions are; the reasoning is uneven.** The same paragraph will explain PET to an anesthesiologist and leave a W state, LOCC or a "superradiant fraction" unexplained. The page that defines the three quantum ingredients comes fifth of six on the route, after two pages that depend on it. Detail is graded by section in the wrong direction for this reader: the microtubule page gives a physicist's criterion for detecting entanglement in a laser-driven ensemble and does not name the anesthetics in the experiment it is discussing.

**What experiment would settle it?** The site answers at the level of a review article's closing paragraph, not at the level of a design. The sharpest design idea on the route, that a candidate quantum quantity must persist under ketamine and vanish under xenon or propofol, is on the anesthesia page and absent from the experiments page.

**The two provisional pages.** Candidly marked, poorly handled for this reader. They sit on this reader's own specialty, the route steps around them without naming them, and the strongest hint in favor of a quantum mechanism is treated at specialist depth only on the page the site says to trust less. Details are in the section "The two provisional pages" below.

## The route as this reader met it

The route exists in two versions that do not match.

- `docs/index.md`, "Ways in": “Start with What each theory requires and The brain under anesthesia, then Coherence in neuronal microtubules and Experiments that could decide.” Four pages, about 17,500 words.
- `docs/explore/index.md`, "By where you are coming from": the same four with `imaging.md` and `quantum-mind.md` inserted before the last. Six pages, about 26,700 words. It adds a good phrase, “Then the claims you may have been asked about”, and ends “Two pages in this area are provisional and say so at the top.”

The home page says the Explore version “gives each route in full”, so the difference is intended, but the short version drops the MRI claim, which is the claim colleagues cite most since the 2022 press release.

Four problems, in order of cost to this reader:

1. **The order is wrong for a reader with little physics.** `quantum-mind.md` is where superposition, coherence, entanglement and collapse are defined, where Orch OR and Fisher's proposal are set out, and where the six requirements E1 to E6 are drawn. It is step 5. Steps 3 and 4 (`microtubules.md`, `imaging.md`) depend on it: both use the E labels, the first is about Orch OR, and the second cites Fisher's estimate.
2. **The route does not travel with the reader.** Of the five handoffs in the six-page route, only two coincide with the "Next" link at the foot of the page. After `theories.md` the foot says "Next: The unity argument for entanglement"; after `imaging.md` it says "Next: Isotopes, spins and radical pairs", the unreviewed page; after `quantum-mind.md` it says "Next: Beyond mechanism". "Where this continues" rescues two of the three, as one bullet among four. The reader goes back to the route list each time.
3. **The route omits what this reader most needs at each end.** It never sends the reader to `docs/evidence/index.md`, which has the distinction every colleague's question turns on. It omits `docs/evidence/quantum-biology.md`, which opens “All chemistry is quantum mechanical, so the useful question is narrower” and covers photosynthesis and the bird compass, the first things a colleague raises. It does not end at the Verdict, where the confidence statement and the list of findings that would change it live. It does not mention the source trail "Anesthesia as an instrument" in `docs/explore/trails.md`, which is a ready-made journal-club list.
4. **Neither version says how long the route is, why the steps come in that order, or which two pages are provisional.**

## How the pages look to this reader

Judged from the existing screenshots of the home page, the Verdict, the incomplete page and one Physics page, and from the Markdown for the rest.

- **The design does not get in a specialist's way.** Dark ground, serif text, an amber box for the note under the lede, a blue box for worked examples, colored pills for the status labels. The kinds of box are easy to tell apart.
- **Ledes in display type run long.** The Verdict's lede is one paragraph of 129 words, eleven lines of large type on a desktop screen, before the summary box.
- **Tables with long cells get narrow columns.** In the screenshot of the Verdict's first table, the "Why" cells hold 19 to 47 words in a column a few words wide, so each row is a tall block. The record table on `microtubules.md` has five columns and one cell of 41 words.
- **Provisional status has no visual mark outside the page itself.** In the screenshot of the incomplete page, the sidebar lists it like any other; in the Evidence cards the flag is a sentence.
- **Worked examples are marked but not graded.** The blue box does not tell this reader which examples are percentage arithmetic and which carry a point about a study.
- **Figures are well made and unevenly placed.** `experiments.md` has none, and the only figure on `imaging.md` is on its least-asked topic.
- **One typographic slip is visible**: powers of ten with carets on `quantum-mind.md`.

## docs/index.md

**Came for.** Whether this site addresses the question colleagues ask, how far to trust it, and where to start.

**Got.** A handsome opening, a named route for neuroscience and medicine, a five-label legend that is easy to learn, and a candid account of what the site is (drafted with an AI system, not peer reviewed, two pages provisional). Finding 7 is the answer this reader came for: “No study has demonstrated entanglement, long-lived coherence or collapse dynamics in neural tissue.” Finding 2 speaks this reader's language: “which is how neuroscience models the brain”.

**Lost, bored or talked down to.** Lost in finding 3: “Entanglement made by linear dynamics from ordinary (Gaussian) states, and measured in position and momentum, is reproduced exactly by a classical model.” Gaussian is not explained and the home page links no glossary entry for it. Its folded text adds “The founding laboratory "entangled ensembles" are Gaussian” without saying what those are. Finding 1 in full: “cannot compute exclusive-or (an "either but not both" decision) as a weighted sum”. The hero caption has “entanglement between two qubits dying under noise” with no word on what a qubit is. Not bored and not talked down to. The opening question, “Can matter that only moves, and whose effects only add up, give rise to consciousness?”, is the site's question; this reader's question only appears in the sentence after it.

**Wanted at that point.** Three things.

- The evidence stated first or flagged. Of seven findings, only the seventh and half of the second concern evidence from brains. Finding 7 sits at 64% of the page, runs to three sentences, and names no study: “The hints offered are unreplicated, disputed or of mixed sign.” Which hints? None of the seven findings links into the Evidence part; they link to Physics, The question, Consciousness, Beyond mechanism and Synthesis.
- A route line that says how long it is, why this order, and what is left out.
- The provisional pages named. “Two pages are provisional, and what is unfinished or unchecked is listed on” the status page. Both are in the Evidence part, on this reader's ground, and the home page does not say so.

**Technical detail.** Too much physics too early for this reader (findings 1 and 3, even with the folds); too little on the evidence (finding 7). The findings carry phrases such as "on this site's reading" but none of the five status labels the page goes on to explain.

**Verdict: partly served.** The page sells the site's question well and this reader's question only in passing.

## docs/evidence/index.md

**Came for.** A map of the evidence and a statement of what is established.

**Got.** The best 500 words on the route for this reader. The paragraph of three distinctions is the whole answer to "is the brain quantum" in miniature: “the interesting claim is never that a biological process "involves quantum effects" but that coherence or entanglement does work that classical chemistry could not”. Then: “Coherence, a superposition within one system, is not entanglement, which holds between systems.” Then: “finding entanglement somewhere in a brain would not by itself connect it to experience”. The closing section is honest that the negative judgment is “partly about absence”, since “whole-brain measurements cannot see entanglement, and the most discriminating experiments have not been run”, and it ends by pointing at the anomalies: “They are the place to look.”

**Lost, bored or talked down to.** None of the three. The problem is weight, not wording. The three distinctions are one undifferentiated paragraph above a grid of cards; a reader skimming a part index for links will pass over the most useful sentences on the site. The two provisional flags are trailing sentences inside cards (“This page is still incomplete; see”, “This page has not been independently reviewed; see”), not marks a reader sees at a glance.

**Wanted at that point.** The three distinctions set apart as a key and repeated at the head of each evidence page. The closing paragraph, which is a single block of about 145 words, laid out as: what is established, what is absent and why absence is weak, and the hints, each linked to its page. The MRI claim placed among the hints or explicitly not; the closing paragraph names xenon, energy migration and microtubule drugs and is silent on MRI, the claim this reader is asked about most. A date. A link to the watch list on the status page.

**Technical detail.** About right.

**Verdict: served.** And neither version of the route sends this reader here.

## docs/consciousness/theories.md

**Came for.** Whether any mainstream theory needs quantum effects, and where the theories stand against the evidence (the adversarial collaboration, PCI, the dispute over integrated information theory).

**Got.** A clear answer in the first sentence and the first bullet: “No theory on this page requires entanglement, and the one that has asked, integrated information theory, says it is not required.” Specialist-grade accounts of ten theories with their proponents' own words, the right numbers for PCI, the right caution about it, and a point a specialist would insist on: “Nonlinearity alone is not enough.” The section on evidence opens with a sentence that spares this reader a false hope: “none of it bears directly on linearity or entanglement”.

**Lost, bored or talked down to.**

- Lost on the organizing device. The lede promises each theory's requirement and “its rung on the ladder of regimes”. Rungs 1 and 2 get a parenthesis: “The live cases are rung 1 (linear coupling) and rung 2 (nonlinear but one-way).” Rung 3 gets none: “A linear system has no second stable state, so it cannot ignite; the theory needs rung 3.” That sentence is at 15% of the page. The ladder is drawn at 54%.
- Lost on codes from a page off the route: “So on IIT chain-like wiring (L2) disqualifies”.
- Puzzled by the second of the page's two questions. No one in neuroscience proposes a linear brain, and the page never tells a reader who arrives by this route why the linear case earns a column of the table and a ruling in almost every section.
- Bored by the Aaronson formula and the passage around “grows without limit in n”: about 130 words on whether a kind of linear map raises Φ.
- Talked down to only lightly: PCI “knocks on the cortex with a magnetic pulse and scores how hard the electrical echo is to compress”. It is brief and accurate, so it does no harm.

**Wanted at that point.** A note for readers arriving by a reading path: the page asks two questions the site cares about; if yours is whether any theory needs quantum effects, the answer is in the lede and in "What the evidence says". A four-line key to rungs 0 to 3 before "The theories one by one". A line under the side-by-side table restating the first bullet: the table has columns for feedforward and for linear systems and none for the question in the site's title. A PCI link that goes to the page with the PCI data: “See also anesthesia.” goes to the incomplete page, which has no PCI section.

**Technical detail.** Neuroscience: about right and at specialist grade, for example the adversarial collaboration's own sentence about electrodes and the note that nearly all PCI work comes from one research network. Dynamics and mathematics: somewhat too much for this reader's question, though the worked example is honest about its reach: “The model is a one-variable illustration, not a model of cortex.”

**Verdict: partly served.** The content serves; the frame is built for a reader who has read Parts 1 and 2.

## docs/evidence/anesthesia-brain.md

**Came for.** The whole-brain picture set against the quantum question, and how the site copes with the fact that unresponsive is not unconscious.

**Got.** The strongest page on the route as clinical science. Its spine is the distinction among consciousness, connectedness and responsiveness, and every signature is tested against it. It separates state from dose with the constant-infusion studies, gives both sides on the thalamus, and states the limits of PCI plainly: a later benchmark set a cutoff, “but it reuses these volunteers and defines "unconscious" as no report on waking”, and “All the human perturbational-complexity data under anesthesia come from one research network”. For the quantum question it supplies two things this reader will repeat to colleagues. First, why silence means little: “PET, fMRI and EEG record classical signals summed over very many cells and are not built to detect entanglement among molecules”. Second, a design target: the quantity “would have to follow experience rather than responsiveness, persisting under ketamine”, and vanish under xenon, and “No experiment has measured a quantum quantity across that contrast”.

**Lost, bored or talked down to.**

- Lost, briefly: “Under the specificity requirement (E5) of the ephemeral sentience hypothesis”. The label belongs to a page off the route, though the rest of the sentence explains it.
- Bored by the paragraph on kinetic, linear mechanism. It answers a question no anesthesiologist asks, though it contains a good sentence: “a linear description near one state does not make the brain linear”.
- Talked down to in four places. “The 55% is arithmetic on the two means: (29 − 13)/29 ≈ 0.55.” “Rewrite each rate as a number per 10,000 patients.” The gloss “an animal laid on its back no longer turns over”. And “Functional MRI tracks blood oxygen”. The two worked examples are percentage arithmetic for this reader, though each ends in a caution worth keeping.

**Wanted at that point.**

- The design target promoted. It is the most useful idea on the route for an anesthesia laboratory, and it sits at 76% of the page in the third paragraph of a late section, inside a sentence of about 80 words.
- One view of the page's content: agents down the side (propofol, volatile agents, dexmedetomidine, xenon, ketamine), measures across the top (metabolism, thalamus, feedback, EEG, PCI, later report). The ketamine row is the argument, and at present it is spread over six sections and the summary.
- The retracted study named. “A 2024 EEG study of integration under three anesthetics was retracted in 2026 and is not used here.” It is the only claim on the page a reader cannot follow up.
- Which authors wrote “Unresponsiveness rarely denoted unconsciousness”; the paragraph before it covers two studies.
- A date on the statements that no replication has been reported.

**Technical detail.** About right, at specialist grade. Examples: the constant-dose design, the isolated-forearm figure with the published objection to it, the three ways of counting awareness that differ about 900-fold.

**Verdict: served.**

## docs/evidence/anesthesia.md

**Came for.** The molecular pharmacology argued through against the quantum readings: the oil rule, xenon as an inert atom, "no single target", anesthesia in plants, binding to tubulin. These are the arguments colleagues actually bring.

**Got.** A candid status box, about 700 words of molecular pharmacology that is well sourced and, as far as this reader can tell from working knowledge, accurate, a six-row table of anomalies and replies, and then the page stops. What is there is good: the luciferase and enantiomer experiments, the knock-in mice, the structures, the 2020 dispute over a membrane route, and the "no single target" concession correctly confined to immobility: “The mainstream reading is many targets, not no target.” It has one of the best sentences on the route: “A solvent cannot tell left from right; a binding site can.”

**Lost, bored or talked down to.** Not lost and not bored; cut short and, in two places, misled.

- The table gives verdicts without argument or citation, in its own vocabulary (“Reply fair; the gap is real”, "Open", "Reply strong") instead of the site's five labels. One reply reads “enantiomers and nonimmobilizers break it”; nonimmobilizers are never introduced on the page.
- The lede and "In brief" were written for the finished page. “This page follows anesthetics from the molecules they bind to the brain-wide changes that go with losing consciousness”. It does not; the whole-brain half is on the other page. Bullets 3 and 4 summarize that other page, and more loosely than it does; bullet 5 draws a conclusion from it. Here: “Unresponsiveness is not unconsciousness.” and “Most volunteers woken from light anesthesia report dreams”. On the reviewed page: “Unresponsiveness is often not unconsciousness.” and “most interviews after drug-induced unresponsiveness include some experience”. Here low PCI is credited to "propofol, volatile agents and xenon" (“and low perturbational complexity, while neurons keep firing”); the human PCI data on the reviewed page are for propofol, xenon and ketamine.
- The lede ends with a judgment stronger than the body supports: “the molecular account of the volatile agents is incomplete enough to leave room for one”, meaning a quantum mechanism. It has no status label, because the page has no claims table. It is the sentence a proponent would quote from this site.

**Wanted at that point.** The row-by-row discussion the page itself lists as unwritten: “The row-by-row discussion of the table above, the report of electron-spin changes in anesthetized flies”. Failing that, in each row a link to the reviewed page that treats it (xenon isotopes to the "Spin or mass" section of `experiments.md`; microtubule drugs to `microtubules.md`), and one line saying what on this page can be relied on now.

**Technical detail.** About right where it exists. Too little where it matters most, which is the adjudication.

**Verdict: partly served.**

## docs/evidence/microtubules.md

**Came for.** What lies behind the statement that Orch OR is now experimentally supported: the rat study with a microtubule stabilizer, tryptophan superradiance, quantum effects in microtubules at room temperature.

**Got.** The best page on the route for this reader's purpose. The lede says it straight: “None of these measures a coherence time or entanglement”. The record is set out claim by claim, with columns for preparation, scale, whether coherence or entanglement was shown, and replication. The rat study is read as a careful referee would read it: eight animals, “drug sessions always followed control sessions”, an interval that shrinks when outliers are removed until “the 12.8 to 43.0 s interval is about the size of that tolerance allowance”, a reviewer's “There was insufficient blinding”, and the finding that “a referee also proposed the abstract's sentences tying the result to a quantum state”. A sympathetic author is allowed the last word against the strong claim: “These observations do not establish that sustained quantum coherence exists in microtubules, let alone that it causes consciousness”.

**Lost, bored or talked down to.**

- Lost on why a brighter glow is not entanglement. One shared excitation “is, ideally, an entangled state of them (the W state”. Then: “collective-spin measurements detect entanglement only when the superradiant fraction is below 1/N”. This reader takes the conclusion on authority and cannot follow the reasoning. The conclusion itself is clear a few lines away (“the yield cannot tell strong collective emission from weak”), but nothing marks it as the sentence to keep.
- Lost on labels: “requirements E1 to E5 of the ephemeral sentience hypothesis” and “a rung 1 phenomenon”.
- Talked down to in the first worked example (“Divide: 2 × 10¹⁰ ÷ 20,000 = 10⁶”), though its last line is one this reader will reuse: “one quantum state shared by a million protein molecules in each of twenty thousand cells, lasting 25 ms”.

**Wanted at that point.** A specialist's first questions, which the page does not answer.

- “Anesthetics shorten it to 5.6 and 5.8 nm at 50 µM”. Which anesthetics? How does 50 µM compare with a clinically relevant concentration? The page never names the agents.
- “EC50 0.75 against 0.97, 12 mice per group”. In what unit?
- The epothilone doses. They are on `experiments.md` (“at about ten times the rat dose (8 against 0.75 mg/kg)”) and not on this page, which is the detailed one.
- The stabilizer evidence as a table. The paragraph that begins "The design limits the rat result" runs to 275 words and 17 numbers and covers five studies in four species. Laboratory, species, drug and dosing, endpoint, direction and group size would make a table of six columns and about as many rows.
- The section's best sentence first, not last: “these studies test whether microtubules matter to anesthesia, not whether a quantum state in them does”.
- The grades applied. “Evidence comes in three grades”, the page says, and then the record table says "Neither" in seven of its nine rows without saying which grade any row reaches. Only "Questions to take further" mentions that energy migration is first-grade evidence.

**Technical detail.** Pharmacology: about right in its scepticism, too little in its facts (agents, units, doses). Quantum optics: too much for this reader without a one-line gist, and probably right for a physicist. Timescales: about right; the figure does the work.

**Verdict: served.**

## docs/evidence/imaging.md

**Came for.** The claim that MRI has shown entanglement in the living brain. Secondarily, as an anesthesiologist, xenon-129 in the brain.

**Got.** For the MRI claim, a fair and concrete account. The sample behind each supporting observation is given (five subjects, four, seven). The link to wakefulness is quoted in the authors' own words, “In seven participants, from whom two had reported to have fallen asleep, we found that the signal pattern declined”, followed by the sentence a sleep researcher needs: “No EEG was recorded.” The drift from hedge to headline is documented, from “Our findings suggest that we may have witnessed entanglement mediated by consciousness-related brain functions.” to the university's “Our brains use quantum computation”. A list of what a real witness would need follows, and one item is in this reader's own field: “the signal should track conscious state measured independently, for example under anesthesia with EEG”. The PET section supplies a fine debating point: entangled photon pairs are made in every head scanned and “Nobody supposes they alter experience”.

**Lost, bored or talked down to.**

- Lost in the mediator argument at “local operations and classical communication (LOCC) cannot entangle”. The next paragraph gives the chain of inference plainly, so the loss is recoverable.
- Lost in the first objection. The paper reports that “the signal peaks of the bursts increased by up to 15%”; the classical ceilings are percentages of the bulk magnetization. This reader could not tell whether the two sides measure against the same baseline, and so could not weigh the reply's "thousand times".
- Lost on “It is now clear that we have not measured iZQC”; the abbreviation is never expanded. And on “a kinetic description in this site's K2 sense”; K2 is not explained or linked.
- **Gave up at "Long-lived singlets and parahydrogen", 47% of the way through.** It opens “A singlet state of two spins has zero total spin; a pure singlet is maximally entangled.” Nothing says why hydrogen gas at 77 K belongs on a page about brain imaging. The reason arrives about 1,660 words later, in "Where this leaves the question": it is the proof that entangled nuclear spins can be made in a warm liquid, which keeps the door open for nuclear-spin proposals. In between come a figure, a table of para fractions to four decimal places and “With measured rather than rigid-rotor energy levels the 77 K value is somewhat lower.” This reader skipped to PET. Read on for the review: the section is sound and its distinction between long-lived order and entanglement matters, but it is detail for a checker placed in the main line of the page.
- Bored by three of the four PET subsections (scattering in tissue, the count of pairs, positronium imaging) and by "What PET and MRI have contributed", which repeats the anesthesia page.
- Not talked down to. “of a million water protons, about 500,005 point one way and 499,995 the other” is the right kind of plain statement.

**Wanted at that point.**

- A signpost at the top. The page holds three topics: the MRI claim is about a fifth of it, nuclear spins about three tenths, PET about a tenth. A reader who came for the MRI claim needs "The MRI claim", "What entanglement in a brain does and does not show" and "What a real in-vivo witness would need".
- The dispute as a table: claim, objection, reply, what remains open. The first objection is a 194-word paragraph with eleven numbers.
- The inference as a diagram: bursts, then a classical ceiling exceeded, then entangled spins, then a non-classical mediator, then conscious brain function, with the disputed links marked. The page's only figure is the parahydrogen curve, the topic furthest from the question most readers bring.
- A line of purpose at the head of each nuclear-spin subsection.
- A connection the page does not make. The hyperpolarized-xenon subsection ends “Such order lasts seconds, and it is polarization of single spins, not entanglement.” It never says that xenon-129 is one of the two spin-bearing isotopes in the anesthesia study, which is what an anesthesiologist is thinking about at that point.

**Technical detail.** The MRI claim: about right, with two patches too dense. Nuclear spins: too much for this reader, for example the separability bound and its worked example, which ends on a caution about a caution: “the bound guarantees separability where it applies and is no test for entanglement where it does not”. PET: too much for the single point it makes.

**Verdict: partly served.** Served on the MRI claim; not served by the middle third.

## docs/consciousness/quantum-mind.md

**Came for.** A map of the proposals other than Orch OR, in the names colleagues use: Posner molecules, radical pairs, Penrose and Gödel, quantum cognition.

**Got.** The map, and the key to the physics that the earlier pages on the route had needed. “A proposal is only as clear as the quantum ingredient it names.” Then the definitions at exactly this reader's level: “A superposition is a state with no single definite value of some quantity, and coherence is what lets its parts interfere.” And: “Collapse replaces a superposition by one definite outcome.” The most useful correction on the route is here: “On Orch OR, then, entanglement may be necessary but is not sufficient; what consciousness needs is a new, non-unitary process.” Fisher's proposal is laid out as six numbered steps. The side-by-side table and the figure of six requirements are both excellent. The lede is quotable: “None has a confirmed experimental foothold in neural tissue.”

**Lost, bored or talked down to.**

- The note under the lede is written for the reader of the previous page in the site's order: “Strange loops showed Gödel's theorem read as a model of how a mechanism gets a self.” A reader on this route has come from an MRI page.
- "In brief" uses labels before the page introduces them: “no proposal yet meets all six requirements E1 to E6”.
- Too much in the Gran Sasso section: “a lower bound of 0.54 × 10^-10 m on the cutoff length R0 in Diósi's equation”. The quotation also shows a typographic fault: on this page powers of ten appear with carets, as in “about 10^14 tubulins”, where the neighboring pages use superscripts.
- Not bored; the sections on quantum cognition and on mind selecting outcomes are short. Not talked down to.

**Wanted at that point.** This page second on the route, not fifth. The side-by-side table near the top (it is at 67% of the page). A column this reader would add: what has been measured in neural tissue, which for every row is nothing. A link that goes where the detail is: “Details are on Coherence in neuronal microtubules and What anesthesia shows.” The second target is the incomplete page.

**Technical detail.** About right. The formula for the collapse time comes with a sentence anyone can use, and the discussion of the underground test keeps to what was and was not excluded: “The one direct test involves no brain.”

**Verdict: served.**

## docs/evidence/experiments.md

**Came for.** What experiment would settle it, at a level one could take to a laboratory meeting or a grant panel.

**Got.** A status review of eleven kinds of experiment. The three this reader cares about come first (isotope swaps, a witness in living brain, perturbing microtubules) and each ends with a sentence on a decisive version. The xenon section has the best worked example on the route, on why spin and mass cannot be told apart in the 2018 data: “Four points cannot choose between two labels that divide them in the same way.” The conclusion is exactly calibrated: the classical account's “rivals have mostly not been tested hard, which is different from their having been tested and found wanting”. The page also states the null that would matter: “Conversely, a well-powered independent null in mice would remove the strongest hint of a spin mechanism.”

**Lost, bored or talked down to.**

- Lost in two sections that assume Part 4, which the route skips. “the "delayed gratification" score is 0.24 with no obstacles, 0.37 with three”: which study, and what score? “Inflation should leave pairs of modes in an entangled but Gaussian squeezed state”: why is cosmology here?
- Lost in the isotope section on terms the page does not define or link: “refuting a central role for Posner-molecule spin entanglement”, a "radical-pair model", "Fisher's 2015 model". A reader on the home page's four-page route has not had any of them explained.
- Bored from "Human observers in Bell tests and single-photon vision" to "Bell tests of primordial perturbations", about 700 words not counting the adversarial collaborations. Nothing separates experiments about quantum mechanisms in brains from experiments about intention, new forces and the early universe.
- Talked down to once: “Three, three, one, two and two make eleven”.

**Wanted at that point.**

- Designs, not desiderata. The lede promises “what a decisive version would look like”. The page gives one or two sentences each: “A decisive replication would be blinded and independent, measure brain xenon levels, and add isotopes matched in mass but not in spin”. “To bear on consciousness, the signal would also have to fall under anesthesia and in EEG-verified sleep.” “A decisive experiment would need a quantum observable in living neurons that anesthetics change and convulsants do not.” All true. A reader who might run or referee these wants group sizes, endpoints, controls, the effect size to detect, what result would count against, and who could do it. The xenon values are given here as four means; their spread and the group size are on the unreviewed page only.
- The route's best design idea, which is missing. The ketamine contrast from the anesthesia page (experience reported under one drug and not the other, both unresponsive) is the natural specificity test for any candidate quantum quantity. The word ketamine does not occur on this page.
- The one clean prediction of the radical-pair fit, a dependence of xenon's potency on applied magnetic field. It is on the unreviewed isotopes page only.
- The map at the front. "The experiments at a glance" is at 69% of the page.
- A picture. This is the one long page on the route with no figure, and its content is a status board.

**Technical detail.** Physics: about right. Experimental design: too little for this reader. Breadth: too much without a filter.

**Verdict: partly served.**

## docs/synthesis/verdict.md

**Came for.** The bottom line, how confident the site is, and what would change its mind.

**Got.** All three, mostly in the second half. “Nothing found so far requires a quantum mechanism: moderately confident.” The reason it is only moderate is given: “systems-level measurements cannot see entanglement, and the most discriminating experiments have not been run”. The evidence paragraph is balanced in both directions, “Present evidence does not support it.” and then “Nor does it exclude it”. The list of findings that would change the assessment runs both ways. One sentence a clinician should repeat whenever PCI is cited as settling anything: “the evidence shows what consciousness tracks, not whether the right organization suffices or must also be made of the right material”.

**Lost, bored or talked down to.**

- **Would have given up at the table under "The verdict by reading", first row: “Nothing interacts: energy with no coupling terms (K3 with L1, rung 0)”.** By then the page has spent a 129-word lede that begins “This page answers the seed question.”, three of six bullets (“Chain-like (L2) and collision-based (K1) readings lead instead to the open question of whether classical computation suffices.”) and a seven-row table on senses of "kinetic" and "linear" that this route never taught. The material this reader came for begins at 28% of the page and the confidence statements at 64%. Read on for the review.
- Lost in "What entanglement would and would not add": “measuring displaced photon-number parity instead lets the same squeezed state violate a Bell inequality”.
- Bored by the table of views beyond mechanism. Not talked down to.

**Wanted at that point.** A signpost after "In brief" for readers arriving from the evidence pages, with three jump links: the necessity paragraph, "How confident, and why", and "What would change this assessment". The four confidence statements as a compact strip near the top, since they are the verdict. The necessity paragraph, 241 words citing seven sources, laid out as what counts for, what counts against, and what cannot yet be told.

**Technical detail.** Clinical: about right; the three-drug PCI experiment is described without jargon. Physics and philosophy: too much for this reader in the first 1,200 words and in the passage on the Gaussian regime.

**Verdict: partly served.** The answer is here and well judged. It is behind the apparatus of the site's own question.

## The two provisional pages

The two pages are `docs/evidence/anesthesia.md` (incomplete) and `docs/evidence/isotopes-and-spins.md` (complete, not independently reviewed). Only the first was assigned; this reader opened the second because the xenon study is the most interesting thing in the Evidence part to an anesthesiologist.

**What the site does well.** Each page says what it is at the top, in a box of its own color, and says specifically what is missing: “Its closing sections were never written, and its molecular-level discussion rests on a research file that no second reader audited.” The Evidence index flags both. The path "What does anesthesia tell us?" on the Explore page says “The page on molecular mechanisms, What anesthesia shows, is incomplete.” The status page says what would finish each page. The reviewed pages restate the xenon result for themselves and do not lean on the provisional pages for their main claims.

**Where it falls short for this reader.**

1. **Not named where the reader chooses.** The home page and the Explore route both say two pages are provisional; neither says which. For this reader "this area" is home ground.
2. **The route steps around both without saying so.** Yet the first section of `anesthesia-brain.md` sends the reader to the incomplete page for what anesthetics bind to, and the "Next" link from `imaging.md` leads to the unreviewed page. Some inbound links carry a flag; body links do not. Neither page is marked in the sidebar.
3. **The reason is two clicks away, and the page without it gives the wrong impression.** The status page explains that the pages are unfinished “because the AI model's safety filters for biology-related content stopped three tasks”. A clinician who reads only the notice will suppose that the pharmacology is where the evidence is shakiest. It is the reverse: this is the most settled science on the route, and what is unsettled is the site's process.
4. **The incomplete page still wears the lede and summary of the finished one.** See the section on that page above.
5. **Depth and trust point in opposite directions.** The xenon isotope effect is the strongest hint in favor of a quantum mechanism, and it was published in this reader's own field. The unreviewed page has what a specialist wants: a table by isotope with spreads, the group size, the extrapolated values for xenon alone, the polarizability control, the glycine-site pharmacology, and a testable prediction, “agreement with the xenon data holds from zero to about 2.5 mT, so much stronger applied fields should change xenon's potency”. Its notice then says “where it overlaps a reviewed page, prefer that page” and “for the xenon result, see Experiments that could decide”, which has four means and none of the rest.
6. **The key paper seems to have been read as an abstract.** The unreviewed page says “The indexed abstract of the 2018 paper lost its isotope labels”, and takes the group size from another paper: “Twenty mice per isotope is the figure given by” a 2024 source. That is candid, and for the single most important study on the quantum side of the ledger it is thin. From memory, not checked: the published abstract lists the values in the order xenon-132, 134, 131, 129, which would give 22 ± 5% to xenon-131 and 23 ± 7% to xenon-129. The article should settle it, not a reviewer's recollection.
7. **Cost to credibility with exactly this audience.** The two pages a clinician is best placed to check are the two the site could not finish. As far as this reader can judge, what is on them is accurate, and the notice reads as a stronger warning than the content deserves. Saying "sources checked once, not twice" on the page would be both more exact and more reassuring than "no second reader has reviewed it".

**Overall.** Honest, and not yet helpful. The candor is on the page; the guidance is in the Appendix.

## Defects noticed in passing

Items marked (known) are already on the site's own list in `docs/appendix/status.md`, "The presentation pass", and remain unfixed.

1. **Links into the incomplete page for content it does not hold.** `docs/consciousness/theories.md`, "Perturbational complexity": “See also anesthesia.” `docs/consciousness/quantum-mind.md`, "Decoherence and the evidence so far": “Details are on Coherence in neuronal microtubules and What anesthesia shows.” (known)
2. **Powers of ten typed with carets on `docs/consciousness/quantum-mind.md`** (eleven lines), and shown that way in the rendered page; the other route pages use superscripts. (known)
3. **Undefined labels and abbreviations on `docs/evidence/imaging.md`.** K2 in "What PET and MRI have contributed"; iZQC in "The objections".
4. **Two sets of PET reference values with no sentence between them**, `docs/evidence/imaging.md`: “is ideally 2.85 for entangled pairs, against at most 1.63 for separable”, then “where 2.44 was expected for maximal entanglement and 1.54 for separable photons”.
5. **Missing pharmacological facts on `docs/evidence/microtubules.md`.** The anesthetics in the energy-migration experiment are never named; the isoflurane EC50 values have no unit; the epothilone doses appear only on `docs/evidence/experiments.md`. Also the table of times is not in order of duration though its figure is. (the last is known)
6. **Figures that do not reconcile across pages.** `docs/consciousness/quantum-mind.md` pairs events of about a microsecond with “about 10^14 tubulins”; `docs/evidence/microtubules.md` has “events of 10⁻⁸ s involving some 10¹⁸ tubulins”. Under the inverse proportion the worked example relies on, a hundredfold shorter event needs a hundredfold more tubulins, 10¹⁶. Each figure may be faithful to its source; the reader is not told. (known)
7. **An uncited retraction and an ambiguous attribution on `docs/evidence/anesthesia-brain.md`.** The 2024 EEG study said to have been retracted is not named. “Unresponsiveness rarely denoted unconsciousness” is credited to "the authors" after a paragraph on two studies. (the second is known)
8. **`docs/evidence/anesthesia.md`.** The lede and "In brief" describe content the page does not contain and state three things more loosely than the reviewed page; the anomalies table has no citations and uses standing labels outside the site's five; "nonimmobilizers" is used and not introduced.
9. **`docs/evidence/experiments.md`, "Spin or mass".** Posner molecules, radical pairs and Fisher's model appear with no definition and no glossary link, though the glossary has entries for the first two.
10. **`docs/appendix/glossary.md` has no entry for an entanglement witness**, the standard of proof on four route pages, so the hover previews the home page advertises cannot help there. Nor for superposition, collapse, qubit, the ladder and its rungs, or E1 to E6.
11. **The requirement labels are used before they are defined** on `anesthesia-brain.md`, `microtubules.md` and `imaging.md`, and in the "In brief" of `quantum-mind.md`; rung 3 is used on `theories.md` at 15% of the page and drawn at 54%.
12. **Two different routes under one name** on `docs/index.md` and `docs/explore/index.md`.

## Unmet needs

What this reader never got from the site:

1. **The answer in one place, in a clinician's terms, with a date.** It exists only as an assembly job across eight pages.
2. **The trivial and non-trivial senses of "quantum" as the entry point of the route**, and the page that deals with photosynthesis, the bird compass and enzyme tunneling. `docs/evidence/quantum-biology.md` is not on the route in either version.
3. **The xenon isotope study at specialist depth on a reviewed page.** Values by isotope with their spread, group size, extrapolated values for xenon alone, the polarizability control, the field-dependence prediction.
4. **The molecular argument finished.** The row-by-row adjudication of the six anomalies, the electron-spin study in flies, and why an inert atom is not pharmacologically featureless.
5. **Designs for the decisive experiments.** Group sizes, endpoints, controls, effect size to detect, what would count against, and feasibility, for the three experiments an anesthesia or imaging laboratory could run; and the ketamine contrast carried onto the experiments page.
6. **A key to the physics at this reader's level, reachable from every evidence page.** What a witness is in practice, why a coherence time is not a measurement of entanglement, what a decoherence time means operationally. The site has this material in the Physics part; the route never points to it.
7. **Basic facts about the in-vitro anesthetic result.** Which agents, and at what multiple of a clinically relevant concentration.
8. **Dates and search limits on the evidence pages.** The status page says “every status label and every "unreplicated" statement is as of 30 November 2026” and that “web search ran out part-way through the research, so searches for replications are incomplete”. The ten pages say that something is unreplicated or has no replication reported more than thirty times and carry neither the date nor the limit.
9. **An overview by species and preparation.** Of the four hints, one is purified pig-brain protein in buffer, two are rodent behavior, and one is human MRI without EEG. No page says so in one place.
10. **Something to hand on.** The paired "Sources to start with" lists are what this reader would forward, and the trail "Anesthesia as an instrument" collects them, but the route does not mention it.

## Most valuable changes

Most valuable first. Each adds, layers or signposts; none rewrites verified body text.

1. **Add a one-screen answer to "Is the brain quantum?", assembled from sentences already verified.** Six lines as in the Summary above, each ending with its status label and a link to the page that owns it, with the date of the evidence. Put it on `docs/evidence/index.md`, which is framing text, directly under the part's question. Link it from "Ways in" on the home page and from "By the question you brought" on the Explore page, where the nearest existing entry is "Is the brain a quantum computer?". This gives the general reader and the hurried clinician the same 150 words, with the specialist pages one click below each line.

2. **Make one neuroscience and medicine route, reorder it, and make it travel.** Use the same list on the home page and the Explore page. Suggested order: the Evidence index (the three distinctions); `quantum-mind.md` (ingredients and proposals); `theories.md` (lede and "What the evidence says"); `anesthesia-brain.md`; `microtubules.md`; `imaging.md` ("The MRI claim" and "What a real in-vivo witness would need"); `experiments.md` (the first three sections and the table); `verdict.md` ("How confident, and why" and "What would change this assessment"). Name the optional branches and flag them: `quantum-biology.md` for photosynthesis and the compass, the two provisional pages, and the anesthesia trail. State the length and give a reason for each step. Then carry the route onto the pages: a one-line strip at the head or foot of each page on it, "Neuroscience and medicine path, step 3 of 8, next: ...", using the existing note callout or the pager script.

3. **Add a five-term physics key and the three grades of evidence as one reusable box.** Superposition and coherence, entanglement, decoherence, collapse, and entanglement witness, one sentence each, lifted from sentences already on `quantum-mind.md`, `imaging.md` and `experiments.md`; then the three grades from `microtubules.md` (an unexplained effect, a measured coherence time, a violated witness) with what each would look like in a result. Place it on the Evidence index and link or include it at the head of every evidence page. Add glossary entries for witness, superposition, collapse, qubit, nuclear spin and polarization, the ladder and its rungs, and E1 to E6, so that the hover previews work. Put a four-line rung key before "The theories one by one" on `theories.md`, and a small copy of the six-requirements figure wherever the E labels are used before they are defined.

4. **Mark depth by section and give each section a one-line gist.** Three marks would do, defined once in "How to read it": core (the page's argument), detail (the supporting particulars) and for checking (arithmetic, bounds and caveats a checker wants). On `imaging.md`: core for the MRI claim, what entanglement in a brain shows, and what a witness needs; detail for polarization, relaxation times and where PET's entanglement is; for checking for the separability bound, the parahydrogen table and the tissue and positronium subsections. Do the same on `microtubules.md`, `experiments.md` and `verdict.md`. Take each gist from the section's own verified sentence where one exists: under "Ultraviolet superradiance", “the yield cannot tell strong collective emission from weak”; under "Anesthetics, binding and stabilizer drugs", the sentence about what these studies test. On `verdict.md`, add a signpost after "In brief" for readers arriving from the evidence pages and lift the four confidence statements into a strip near the top.

5. **Turn "what a decisive version would look like" into experiment cards, and give the page a map and a picture.** On `experiments.md`, add one boxed card each for the xenon replication, the conscious-state dependence of the MRI signal, and microtubule pharmacology: question, design, controls, readout, what counts for and against, what has been done and by whom with group sizes. Draw them from sentences already on `experiments.md`, `microtubules.md` ("Experiments that would close the gap") and `imaging.md` ("What a real in-vivo witness would need"), and label anything further as Project inference. Add the ketamine contrast from `anesthesia-brain.md` as a rule on all three: a candidate quantum quantity must follow experience, not responsiveness. Move or repeat "The experiments at a glance" at the head of the page with jump links, grouped into experiments on quantum mechanisms in brains and experiments on views beyond physics. Add a figure: the eleven experiments as rows; run or not, result, independently replicated or not, and whether a quantum quantity was measured as columns.

6. **Make provisional status visible, named and explained at the point of choice.** Name the two pages on the home page and in the route. Badge them in the Evidence cards, in the sidebar and on inbound links from reviewed pages. Add two sentences to each notice: why the page is unfinished, in the status page's own words, and what on it can be used now. Under the notice on `anesthesia.md`, add a note that the lede and "In brief" describe the planned page and that the page at present ends at the table of anomalies; give each row of that table a link to the reviewed page that treats it. Repoint the misdirected links that the status page already lists. When the xenon table on the unreviewed page has been checked against the article, promote it to `experiments.md`, so that the reader no longer chooses between depth and trust.

7. **Show the decisive comparisons as tables and figures.** Each restates verified text and asserts nothing new. On `anesthesia-brain.md`, a matrix of agents against measures, in which the ketamine row carries the argument. On `microtubules.md`, a six-column table of the stabilizer studies, and a "grade reached" strip above the record table. On `imaging.md`, a table of claim, objection, reply and what remains open, and a diagram of the chain of inference with the disputed links marked. On all pages, set the inline verification arithmetic (for example the sums on the metabolism and awareness tables) as an aside, so that it serves the checker without stopping the clinician.

8. **Date the evidence and bring the watch list forward.** Under the lede or the claims table of each evidence page, one line: evidence as of 30 November 2026; "no replication reported" means none found, and the search for replications was incomplete. Link the watch list on the status page from the Evidence index, from `experiments.md` and from the last step of the route. For a clinician who will be asked again next year, the watch list is the page to bookmark; its row for anesthesia already names the right target: “A marker that tracks later report across drugs, ketamine included”.

## Leave alone

1. **The spine of `docs/evidence/anesthesia-brain.md`**: consciousness, connectedness and responsiveness held apart in every section; state separated from dose; the three counts of awareness; the stated limits of PCI. This is what earns a specialist's trust.
2. **The habit of setting a paper's abstract against its body, its reviewers and its press release**, on `microtubules.md` and `imaging.md`. It is the site's most distinctive method and it is fair to proponents: they are quoted on their own caveats.
3. **The experimental record table on `microtubules.md`**, with its columns for preparation, scale, "Coherence or entanglement?" and replication, and the three grades of evidence. Extend the model; do not thin it.
4. **"Three quantum ingredients" on `quantum-mind.md`** and the insistence that Orch OR is a theory of collapse. Promote them; do not reword them.
5. **The three distinctions and the closing section of `docs/evidence/index.md`.** Give them weight; keep the wording.
6. **The worked example "Four numbers, two readings" on `experiments.md`.** It is the one worked example on the route that teaches this reader something about a study in their own field.
7. **The calibrated ending**: “The classical account leads by default, not by decisive refutation of its rivals.” Also "How confident, and why" on the Verdict, and the lists of what would change the assessment in both directions, including the null that would count.
8. **The status labels in running text**, above all Project inference flagged in mid-paragraph, and the claims table at the foot of each page.
9. **The figures on this route**: PCI under three anesthetics (its title states the finding and its caption the caution), the gap in timescales for microtubules, and the six requirements.
10. **The wording of the provisional notices and of "What this is" on the home page.** Add to them; do not soften them.
11. **The paired "Sources to start with"**, each claim with its critique.
12. **The restraint.** Nowhere on the route does the site say that the brain is not quantum. It says what has and has not been shown, and by whom.
