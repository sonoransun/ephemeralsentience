# Review of Part II, Physics (first group)

Pages reviewed: `docs/physics/index.md`, `docs/physics/kinetic-and-linear.md`, `docs/physics/entanglement.md`, `docs/physics/create-carry-dilute.md`.

## How this review was done, and what it rests on

I read the four assigned pages in full. For context I also read the pages of Part I, the two later Physics pages, the home page, the glossary, the toy-model sections for the models these pages use (m01 to m04 and m06 to m11), `appendix/status.md`, the README, section 9 of `research/plan/SPINE.md`, the open-item lists in `research/open-items/`, the stylesheet (`_sass/custom/custom.scss`, the `ephemeral` color scheme) and the reading-aid script (`assets/js/ephemeral.js`).

I did not build the site or run its tools. Rendering was checked against screenshots already in the scratchpad (the Physics index at desktop width, a sibling content page at desktop and phone widths, and all ten figures used on these pages). Word counts are of visible text in the Markdown sources, with link targets, image alt text and markup removed.

Three conventions:

- Quotations are at most 25 words and name the file and section.
- "Known" means the item is already on the site's own open list in `research/open-items/`. Everything else is new here.
- Defects in existing text are collected in their own section near the end, so they do not crowd out the review.

One fact that changes how the provenance rule applies. According to `appendix/status.md`, the following text on these pages was added after the page reviews and has not been independently reviewed: every "thread so far" note, every worked example, every figure and caption, every "Explore further" section, the opening of the part index, and the whole section "Two spins in a warm crystal" on `entanglement.md` together with its claims rows and the hyperfine row on `create-carry-dilute.md`. (The In brief bullet on that experiment must have come with it, though the status page does not list it.) That section is the longest on its page (about 1,200 words), and nothing on the page says that its standing differs from the rest. The rule "do not rewrite verified body text" therefore protects less of `entanglement.md` than it appears to.

## Summary

1. **Three summaries, one register.** Each content page states its conclusion three times (lede, In brief, "Where this leaves the question"), each time in informed or specialist vocabulary. None is plain. On all three pages the first wall for a general reader is in the lede or the In brief list, before the body starts. Plain openings are drafted below (item 1 of each page).
2. **No gradation inside the body.** Detail sections look exactly like core ones. About two fifths of each page's body is material a general reader could skip with a one-line gist. Section maps with gists are in item 4 of each page.
3. **`entanglement.md` is arranged as a reference entry, not an argument.** Its thesis arrives in section 11 of 13, about 3,800 words in. Its best hook sits there too. Its ending trails off on crystal defects.
4. **Heavy repetition, often word for word.** Seven quotations appear on both `entanglement.md` and `create-carry-dilute.md`. At least five quotations on `kinetic-and-linear.md` repeat Part I. One hot-vapor experiment is described on four Physics pages.
5. **The part index overstates and under-guides.** Under "What this part establishes" it lists two of the site's own Project inferences and one Supported claim with no label. It has no map of how five pages make one argument, and no cue of length or level.
6. **A handful of real defects.** "Singlet" is used five times and never defined. "CHSH" is used before it is explained. The list of theories that leave the linear case open differs between this part and the home page. Forty status labels site-wide are not styled, because the script strips a trailing colon from a label but not a trailing period.
7. **Aesthetics: the design is good, and four things undercut it.** Four kinds of link share one style. The accent color is also the color of the "Project inference" label. Long stretches have no figure. The first screen of every content page is all summary.
8. **Worth protecting:** the opening apparatus of `create-carry-dilute.md`, the worked examples, the figures' claim-style titles, and the habit of saying which words are the site's own.

## docs/physics/index.md

This page is not a content page. It is the entry to Part II: it should say what question the part answers, how it follows from Part I, what its five pages are, and what a reader who goes no further should take away. The seven items are adapted to that job.

### 1. Plain takeaway

This part sets out what physics can say about the site's question before any theory of mind is consulted. Parts that only move past one another create nothing new between them; parts whose effects merely add up can become entangled, but in the standard cases examined that entanglement does nothing an ordinary classical picture cannot match. The part also argues, as the site's own reasoning and not as textbook fact, that anything special about entanglement needs an ingredient beyond such adding-up, and that the contacts which create entanglement also drain it away, so entanglement kept inside a warm brain would mostly be short-lived.

### 2. Reading level now

- **Part question and opening paragraph: informed.** The question compresses the home page's wording into "its parts only move, or only add", which is not plain. "Seed question" is used without a statement of the question.
- **Thread note: informed.** It assumes "two rungs" and "three kinds of 'more'" from Part I.
- **Page cards and "What this part establishes": specialist.** "Gaussian states", "a non-Gaussian state, measurement or interaction", "degrees of freedom" and "spin order" appear with no gloss and no glossary link.

### 3. First wall

The first stumble is the part question itself: "What can matter do when its parts only move, or only add, and what does entanglement change?" Parts do not add; their effects do. The home page says it properly ("whose effects only add up").

The first real wall is the first card: "Linear systems with finitely many variables cannot compute beyond weighted sums, store a bit in two stable states or organize themselves." A general reader has no way into "finitely many variables" or "weighted sums".

Terms used without a plain meaning at first use: seed question; rungs; weighted sums; Gaussian and non-Gaussian; classical ensemble of moving points; degrees of freedom; spin order; private entanglement.

### 4. Section map (page elements and the job each does)

| Element | Job | Does it do the job? |
|:--|:--|:--|
| Part question (italic, accent color) | Frame the part in one line | Partly. Good device, garbled wording. |
| Opening paragraph | Say what kind of part this is | Yes for an informed reader. It promises "established results", which the last section does not keep to. |
| Thread note | Connect to Part I and set the limit of the part | Yes. Its last sentence is the best on the page. |
| "Pages in this part" (five cards) | List and describe the pages | Lists them. Does not show the argument, the length or the level of each. |
| "What this part establishes" | Take-away for a reader who stops here | No for a general reader (the densest paragraph on the page). Unsafe for an auditor (no status labels). |
| Previous / Next | Reading order | Yes. |

### 5. Narrative

The opening does not make a newcomer want to go on. The part has two real surprises and uses neither: a computer can be built on paper from bouncing balls, and the entanglement that linear coupling makes from ordinary starting states, measured in the ordinary way, is matched exactly by a cloud of classical points. The cards state both in specialist terms and give them no emphasis.

Why the part matters is clear from the thread note, which also does something rare and valuable: it says what physics cannot do. "It cannot say which of those abilities a mind needs; that is the next part's business."

The five cards do not show how the pages follow from one another. The site's own text describes page 1 as "the classical half", and both page 3 and page 4 as a "quantum half" of something. That is, the classical treatment of both rungs is on one page while the quantum treatment is split in two, with the definition of entanglement between them and lifetimes at the end. Nothing on the index explains this shape.

The ending does not land. "What this part establishes" is a single 112-word paragraph whose third sentence runs to 33 words and carries two technical conditions. It gives away the part's conclusions in the form least likely to be read.

Repetition: "outright" twice in consecutive paragraphs. The thread note is repeated almost verbatim as the thread note of the next page ("left two rungs ... set against three kinds of 'more'" here, "ended with two rungs set against three kinds of 'more'" there).

Rendering: the cards resolve to two columns in the reading column, so the fifth card sits alone on a third row beside an empty cell. The page has no figure, though the part's five pages have fifteen.

### 6. What a specialist or auditor would want that is missing, buried or imprecise

- A map from page to key result, source, toy model and status. A specialist wants to jump to the Gaussian-equivalence result; the index gives no hint that this is page 4 and model m10.
- The scope of the part's claims in one line: closed-system dynamics; the "classical model" result is for continuous variables, and for qubits it is only an analogy (stated on `question/regimes.md`, not here).
- For the auditor: the part's count of claims by label. `appendix/status.md` gives 44 rows, of which 8 are Project inference; the index does not mention it, nor the command `python3 tools/claims_register.py --page physics/<page>.md`.
- For the auditor: a pointer to the one section in this part that was added later and not independently reviewed.

### 7. Recommendations

1. **[framing] Label the statuses in "What this part establishes".** Set the paragraph as five lines, one per claim, each with the label its own page gives it and a link to that page's claims table: free motion creates nothing between the parts it moves (Established); Gaussian entanglement from linear coupling is matched by a classical description (Established); anything distinctive about entanglement needs a non-Gaussian ingredient (Project inference, last row of `linear-equivalence.md`); the interactions that create entanglement also disperse it (Project inference, last rows of `create-carry-dilute.md` and `ephemerality.md`); thermally prepared spin order is not entanglement (Supported, `ephemerality.md`). `question/index.md` already hedges in the same position ("by this site's inference"); this page should match it.
2. **[add] Put a plain paragraph under the part question.** Use the text of item 1 above. Keep the present opening paragraph after it.
3. **[framing] Add a map of the argument above the cards.** Reuse the existing figure `assets/figures/ladder.svg`, which already boxes rungs 0 and 1 and draws both dividing lines, with a caption that assigns pages to it. Then a five-row table: rung 0 and rung 1 in classical physics (page 1); what entanglement is (page 2); rung 0 in quantum physics, and where entanglement comes from and goes (page 3); rung 1 in quantum physics (page 4); how long it lasts (page 5).
4. **[framing] Give each card a line of practical cues.** Reading time and level, the one figure to look at, the toy model. From the sources: page 1 about 15 minutes to its claims table, page 2 about 21, page 3 about 13, page 4 about 12, page 5 about 20 (at 220 words a minute; the whole part is about 22,300 words). Also set the cards in one column as numbered steps; five cards in two columns leave an orphan and hide the sequence.
5. **[signpost] Add three routes through the part.** General reader: the plain opening and first figure of each page, then each "Where this leaves the question". Specialist: start at page 4 and model m10, then page 5. Auditor: the eight Project inference rows, the register command, and the unreviewed section on page 2.
6. **[defect] Fix three slips in wording.** The part question ("only add"); card 1's "Idealized colliding billiard balls can compute anything." (the page says "anything a computer can"); "outright" twice. Also show "Part II of VI" on the page; at present "Part II" exists only in the page's description metadata.

## docs/physics/kinetic-and-linear.md

### 1. Plain takeaway

Things that only move, without acting on one another, create nothing new between them, and things whose effects simply add up can pass influences around but cannot make a decision that depends on two inputs jointly, hold a memory in one of two settled conditions, or keep a beat of their own (so long as they are described by a finite list of quantities). Motion is not what is missing: in an idealized model, colliding balls can compute anything a computer can, and the site reads the collision, like a nerve cell's firing threshold, as an out-of-proportion response. The site adds, as its own inference, that such responses are needed for these abilities but do not make a system conscious.

### 2. Reading level now

- **Lede: informed.** "a system that is linear in its own, finitely many variables cannot compute beyond weighted sums" needs prior acquaintance with dynamical systems.
- **In brief: informed, with specialist spots.** "gains nothing from depth" and "Boltzmann's collision term is quadratic" are unexplained.
- **Body: informed in its first four sections, specialist after.** The worked example on exclusive-or can be followed by a patient general reader. The later sections quote Koopman, Prigogine, Jaynes and Landauer and give Feigenbaum's constant to six decimals.

### 3. First wall

Fourth sentence of the lede: "a system that is linear in its own, finitely many variables cannot compute beyond weighted sums". The reader has been told what "linear" allows (effects that "add in proportion to causes") but not what a system's "own variables" are, why their number matters, or what a weighted sum is. The body's first wall is the opening of "Two words, made precise": "Kinetic in the Hamiltonian sense (K3): the energy is a sum of one-particle terms".

Terms used without a plain meaning at first use:

- seed question (the page never states it);
- weighted sum;
- state variables;
- entanglement (used in "Free motion creates no correlations"; its only glossary link is in the page's last paragraph);
- Hamiltonian;
- depth and "expressive power";
- Turing machine;
- Gaussian states (last paragraph, no link).

"Nonlinear", the page's key word, is defined only by negation; the glossary has a good entry ("Nonlinearity") that this page never links to.

### 4. Section map

| Section | Class | Gist (for DETAIL) or note |
|:--|:--|:--|
| In brief | APPARATUS | The summary layer, in informed register. |
| Contents | APPARATUS | |
| Two words, made precise | CORE | 89 words, written in codes. Needs one plain line: here "kinetic" means nothing acts on anything else, and "linear" means effects simply add. |
| Free motion creates no correlations | CORE | |
| What linear systems cannot do | CORE | The four bold limits, the worked example and the figure are core. The table of model keys is for checking. Two closing paragraphs need separate marks. "'Finitely many' matters" is DETAIL: these limits hold for systems described by a finite list of quantities; one cited result reports machines of purely linear units matching any computer when the number of units may be infinite. "Loops do not rescue linearity" is CORE and easy to miss. |
| Collisions compute: the billiard-ball machine | CORE | The turn of the page. |
| Kinetic theory is not linear either | DETAIL | The standard theory of gases is not linear either: its collision term multiplies two copies of the same quantity, and it sets aside correlations between particles by assumption, not because they are absent. |
| Near equilibrium, no dissipative structures | DETAIL | In a separate, thermodynamic sense of "linear" (close to equilibrium, where flows are proportional to what drives them), steady states are automatically stable, so self-sustaining patterns such as convection cells cannot form there; how much more the theorem shows is disputed. |
| Real neurons work through thresholds | CORE | The only section about brains. A general reader needs its first sentence and its last. |
| Linear at one level, nonlinear at another | DETAIL | Whether a system counts as linear depends on which quantities describe it: classical dynamics can be rewritten as linear at the price of infinitely many variables, so on this site "linear" means linear in the system's own finite set of variables, the ones that carry its input. |
| A pattern only nonlinear systems show | DETAIL | As a setting is turned up, some systems repeat every 2, then 4, then 8 steps, and the spacing of these doublings shrinks by the same ratio in different nonlinear systems of one class; linear ones show no such cascade. It is here because another page weighs a claim that such mathematical facts do not depend on physics. |
| Where this leaves the question | CORE | |
| Claims and their status | APPARATUS | |
| Explore further (Try it; Questions to take further; Sources to start with; Where this continues) | APPARATUS | |

The four DETAIL sections hold about 1,090 of the body's 2,900 words.

### 5. Narrative

**Opening.** It does not pull a newcomer in. The first sentence is about the site ("This page answers the classical half of the seed question."). The page's most vivid idea, a computer made of bouncing balls, is a subordinate clause in sentence five and is not reached until about 1,300 words in.

**Why it matters.** Clear to a reader who has just finished Part I, through the thread note. Not clear to anyone arriving directly: the seed question is named three times and never stated.

**Do the sections follow?** The first four do, and they make a complete argument: definitions, free motion, the limits of adding-up, and the counter-case of collisions. The section "Collisions compute" opens well: "In an idealized model, matter in motion, with only contact between particles, can compute anything a computer can." After it the page becomes a list. Five sections check the argument against further senses of the two words (gas theory, thermodynamics, neurons, choice of variables, period doubling), joined by little more than the word "either". The page is in fact a tour of the senses K3, L1, K1, K2, L4 and L3 from `question/readings.md`, but it never tells the reader that this is its plan. The one section about brains is seventh of nine, between thermodynamics and Koopman.

**Where it sags.** In the last body section. It has the second figure and a six-row table to six decimal places, and it does not say why it is there until its final paragraph (a writer discussed elsewhere uses the same constant). About 1,700 words separate the page's two figures, and five consecutive sections (about 1,270 words, 25 citations) have no figure, table or callout. The prose is stitched from quotations: about 45 quoted fragments in the body, six of them in one paragraph on Bennett and Zurek.

**Does the ending land?** The first paragraph of "Where this leaves the question" does. The rest does not. It names five theories of consciousness, four of which this page has not introduced, and it closes on a sentence that is hard to parse and shifts the thesis: "What decides is interaction, not motion, so the four families of answer contest kinds of 'more' than linear dynamics." The lede had said "Linearity is" the limit, and the page's own example of a spring shows that interaction alone does not decide.

**Repetition.** The list "cannot compute beyond weighted sums, store a bit in two stable states, sustain a rhythm of its own or organize itself" is given word for word in the lede and again in the ending, and with one item dropped on the index card. Five quotations repeat Part I, which a reader in order has just finished: Strogatz's "a linear system is precisely equal to the sum of its parts" (also on `readings.md` and `regimes.md`), Cercignani's sentence on the collision term (`readings.md`), Rosenblueth's "output proportional to input" (`readings.md`), and the Fredkin-Toffoli and Bennett quotations (`regimes.md`). The sections on gas theory and near-equilibrium thermodynamics restate `readings.md` with the same sources.

### 6. What a specialist would want that is missing, buried or imprecise

- **Whether a threshold counts as linear.** "No exclusive-or" frames the limit through threshold units, which are themselves nonlinear. The next section then says of the product pq that "no weighted sum of p and q gives it", yet a weighted sum compared with a threshold does give AND. Both statements are right, and the relation between them is never stated. The clarifying sentence exists, on `appendix/toy-models.md` (m06): "A single threshold unit is nonlinear yet still misses XOR, because its output depends on the inputs only through one weighted sum". The same place has the constructive half (two threshold units compute exclusive-or), which the page omits.
- **The criterion on which the verdict turns.** Everything depends on "its own" variables. The section "Linear at one level, nonlinear at another" shows that linearity is relative to the description, and then asserts the convention. The claims table has no row for it, and the page's own "Questions to take further" asks: "What, then, makes one set of variables a system's own?" A specialist will read this as the weakest joint and will want it labeled as the site's convention.
- **"Organize itself."** It is the one item in the lede's list with no bold limit, no model and no claims row in the dynamical sense. Its support is in the thermodynamic section, about which the page says: "This thermodynamic sense must be kept apart from dynamical linearity."
- **Two halves of one point, in different sections.** "Kinetic theory proper is defined by discarding correlations between particles, not by linear dynamics." And: "Followed through distributions or functions of the state, classical dynamics is linear, at the price of infinite dimension". Together they say that the nonlinearity of Boltzmann's equation comes from the truncation and not from the underlying dynamics. The page never joins them.
- **The gate's outputs.** "The gate's outputs are pq, (not p)q, p(not q) and pq." The repeated pq is correct (two output paths carry it) but reads as a slip, and `question/readings.md` lists three outputs.
- **Small imprecisions.** The sentence on universal approximation ("the one activation that fails ... in every setting, shallow or deep, is the affine one") can be read two ways. "Wolpert's machines" is an unexplained name inside a citation. The chain of masses and springs is described without the term "normal modes", which a specialist would look for.

### 7. Recommendations

1. **[add] Insert a plain opening as the first paragraph after the title.** The stylesheet's rule for the lede (`h1 + p`) will then set it large, and the present lede becomes an ordinary paragraph beneath it, which suits its register; give that paragraph a small label such as "More exactly". Open with the page's own surprise. Proposed wording, a paraphrase of the first sentence of "Collisions compute": *On paper, a computer can be built from nothing but bouncing balls. So whatever "matter in motion" lacks, it is not the motion.* Follow with the text of item 1.
2. **[signpost] Tell the reader the plan, twice.** After In brief, add a short list of routes (the existing `dl.es-paths` style will do): the argument is the first four sections; "Real neurons work through thresholds" ties it to the brain; the other four sections check it against further senses of the two words and can be skipped. After "Collisions compute", add one line. Proposed wording: *The argument so far: motion alone creates nothing, adding-up cannot compute, collisions can. The next sections test that against gas theory, thermodynamics, real neurons and the choice of variables.*
3. **[layer] Mark the four DETAIL sections and give each its gist.** Attach a class to the heading with a kramdown attribute line (for example `{: .es-detail }`) and put the gist from item 4 in a paragraph of its own directly under it, with a link to the next core section. Do not change heading text: five of these headings are link targets from six other pages. Begin "A pattern only nonlinear systems show" with its reason for being here.
4. **[add] Draw the billiard-ball gate.** Two balls approaching one point, four output paths labeled pq, (not p)q, p(not q), pq. The site's central image on this page has no figure, the diagram restates one existing paragraph, and it removes the apparent slip of the repeated pq. Place it where the long figure-free stretch begins.
5. **[add] Bring the threshold sentence onto the page.** Beside the worked example, quote the m06 sentence given in item 6 and add the constructive half with a link to m06. Present the paragraph that begins "A worked example shows where the nonlinearity goes." as a real worked-example callout; it is announced as one and set as running text.
6. **[defect] Reconcile the ending and the claims table.** See the defects section: the list of theories that leave the linear case open; in-text Project inferences without rows; "integration"; "What decides is interaction". Also fold the two tables of model keys under their figures into a disclosure labeled "Numbers behind this figure", and give the four bold limits their own sub-headings so that other pages can link to them.

## docs/physics/entanglement.md

### 1. Plain takeaway

Entanglement is a specific kind of link between quantum things: a shared condition that cannot be produced by preparing each one separately and letting them share the result of a coin toss. Its strongest forms rule out every explanation in which each particle carries its own pre-set answers, yet it can never be used to send a message. Loose or weak forms of it are common, and how much there is depends on how a system is divided into parts, so the site concludes, as its own inference, that what could matter for a mind is a rare kind (kept within the system, structured, lasting and tied to what the system does), which laboratories obtain only with great effort.

### 2. Reading level now

- **Lede: informed.** "a precise property of a joint quantum state" assumes the reader knows what a state is. The first sentence is nonetheless the best opening line in the group.
- **In brief: specialist.** "measured by squared concurrence, is monogamous"; "certified by a spin-squeezing witness"; "single-excitation entanglement"; "the polarized part of their state".
- **Body: specialist.** The first section gives two formulas in notation that is never explained. Later sections give thresholds for Werner states to four decimals and a threshold analysis of a pseudo-pure state.

### 3. First wall

Third bullet of In brief: "Entanglement comes in ordered strengths, has no single measure, cannot be created by local actions plus messages, and, measured by squared concurrence, is monogamous." Three unexplained ideas and two technical terms in one sentence.

In the body the wall is the second formula of the first section: "A separable or classically correlated state is a statistical mixture of product states, a weighted average", followed by a density-matrix expression. The envelope example that follows is exactly what a general reader needs, but it comes after two formulas, not before.

Terms used without a plain meaning at first use:

- joint state, and "state" itself;
- statistical mixture;
- singlet (five uses, never defined, never linked; the glossary has the entry);
- pure and mixed states;
- CHSH value (in the first table and in "Coherence is not entanglement", before the section that explains it);
- "cat" state;
- spin squeezing and "spin-squeezing witness";
- tomography.

Also undefined: heralded; fidelity; relative entropy of entanglement; entanglement of formation; the loopholes that "loophole-free" experiments closed.

### 4. Section map

| Section | Class | Gist (for DETAIL) or note |
|:--|:--|:--|
| In brief | APPARATUS | Six bullets (the plan allows five); bullets 3 to 5 are specialist. |
| Contents | APPARATUS | |
| Three kinds of joint state | CORE | The envelope example and the bold lesson are core. The formulas and the table of four diagnostics are detail. |
| Coherence is not entanglement | CORE | |
| Bell's theorem and the experiments | CORE | The first paragraph and the figure are core. The worked example is DETAIL: four lines of arithmetic show why any pre-agreed set of answers scores at most 2 on the standard test and an entangled pair about 2.83. |
| A ladder of correlations | DETAIL | Entanglement, "steering" and passing a Bell test are three strengths of correlation, each harder to reach than the last, so "non-classical", "entangled" and "nonlocal" are different claims. |
| Measuring entanglement | DETAIL | Once a system is not perfectly known there is no single ruler for entanglement, so any statement of how much must name the measure and the way the system is divided; laboratories rely on pass-or-fail tests called witnesses. |
| What local actions and messages cannot do | DETAIL | Two parties who each work only on their own part and exchange ordinary messages cannot create entanglement or raise it on average; an interaction has to make it somewhere, though not necessarily between the systems that end up sharing it. (The next page depends on this gist.) |
| Entanglement cannot signal | CORE | The first paragraph is core. The second is DETAIL: the same rule limits how quantum theory itself could be changed; with the usual rules, a change that avoids signaling has to keep the statistics evolving linearly, though some schemes escape the argument. |
| Monogamy | CORE in idea | First sentence and figure are core. The rest is DETAIL: entanglement cannot be freely shared; in typical states of many quantum bits each one is strongly entangled with the rest taken together and with no single partner, though special states keep pairwise entanglement. |
| Entangled ensembles in the laboratory | CORE | The paragraph "Three things stand out." is core. The table is DETAIL: the record-size experiments are not like-for-like and none is a "cat" state of a whole ensemble; what is entangled is a collective property, the long durations are engineered, and the most striking claims rest on the least direct evidence. |
| Two spins in a warm crystal | DETAIL | The newest "room-temperature" result entangles two spins at one crystal defect. The crystal is warm, but a laser keeps the spins far more ordered than warmth would allow, and on this site's reading the public material shows the ordered part of the state to be entangled without showing how large that part is. |
| Cheap and expensive entanglement | CORE | The page's thesis. Its middle paragraph is DETAIL: claims that entanglement is everywhere need their scope stated; the entanglement in a chemical bond, a lowest-energy state or empty space depends on how the system is described, and in some descriptions it is small or zero. |
| It depends on how the world is divided | CORE | |
| Identical particles and mode entanglement | DETAIL | For identical particles such as electrons, definitions of entanglement differ and can disagree about the same state, and claims about entangled electrons in biomolecules inherit that ambiguity. |
| Where this leaves the question | CORE | |
| Claims and their status | APPARATUS | |
| Explore further (Try it; Questions to take further; Sources to start with; Where this continues) | APPARATUS | |

The five sections classed DETAIL as wholes hold about 1,770 of the body's 4,270 words.

### 5. Narrative

**Opening.** The first sentence works: "Entanglement is a precise property of a joint quantum state, not a loose word for connection." The third sentence loses the thread in its own syntax. The thread note is clear about why the page exists.

**Order.** The page is arranged like a textbook entry: definition, coherence, Bell, hierarchy, measures, local operations, signaling, monogamy, laboratory record, a new experiment, ubiquity, dependence on division, identical particles. That order serves reference use. It does not serve an argument. The thesis ("entanglement is cheap, while private, usable entanglement is expensive") arrives in section 11 of 13, about 3,800 words in. The two sections after it are premises of it, since the cheap kind is cheap partly because of how systems are divided. The section on measures says "as shown below" about a section seven headings further on. The hand-off to the next page ("An interaction must make it somewhere; the next page follows how.") is in section 6.

**The buried hook.** The page's best opening is the first sentence of section 11, where reviews are quoted calling entanglement both "very fragile to environment" and "ubiquitous and robust", "and both are right about different things". That tension is a question a newcomer would want answered, and it would give the whole page a direction.

**Where it sags.** "Two spins in a warm crystal" is about 1,200 words, more than a quarter of the body and four times the length of the section that defines entanglement. It is a careful audit of one article published two days before it was added. It sits directly before the thesis, so a general reader meets the threshold analysis of a pseudo-pure state at the moment the page should be gathering to its point. The second half of the page, about 2,300 words, has no figure. Outside that section, two more paragraphs run over 200 words ("Three things stand out." and "Ubiquity needs its scope stated.").

**Ending.** The first paragraph of "Where this leaves the question" lands. The second begins with the page's strongest inference and then drifts back into the laboratory, so the page's last sentence is about crystal defects: "The spin pairs at crystal defects mark the opposite corner". It uses the codes E2, E3, E4 and E6, which are not introduced until Part VI. It does not hand off to the next page.

**Repetition.** Seven quotations on this page recur word for word on the next: Schrödinger's "the two representatives", Horodecki's "which have never interacted in the past", Bennett's "entanglement itself can increase under local operations", the Plenio-Virmani sentence on LOCC, Ding's "A single covalent bond equates", Kendon's "Above six qubits very few states", and Kong's "stabilized by entropy-generating mechanisms". The W state is glossed twice within one paragraph of "Monogamy".

**A second ladder.** The section "A ladder of correlations" speaks of "rungs". The site's main organizing image is a different ladder (of dynamical regimes), and the pages on either side of this one use "rung" in that sense. Nothing says the two are unrelated.

### 6. What a specialist would want that is missing, buried or imprecise

- **The witness for each record.** The page says: "The records below are not like-for-like: each uses a different witness, and the kind of entanglement differs." The table then has no column for the witness. "Mutually entangled" and "genuinely multipartite-entangled" are used in adjacent rows without saying what is being counted; `linear-equivalence.md` calls the first "an entanglement depth", a term this page never uses.
- **A map of the measures the site uses.** The page says any claim "must therefore name the measure", and the site uses at least ten measures and witnesses across its pages (concurrence, tangle, entanglement entropy, Rényi-2 entropy, logarithmic negativity, relative entropy, entanglement of formation, the partial-transpose test, a spin-squeezing witness, a variance criterion) with no table of which is used where.
- **"Private" is never defined.** The slogan's key adjective appears without a definition, and the inference is worded with two adjectives in the lede and In brief ("private, usable") and four in the claims table ("private, structured, long-lived and functional").
- **The new experiment.** A specialist will combine the page's own numbers (a net polarization of 0.30 and nuclear populations of about 64 to 65 percent) to guess the weight of the polarized part, and will want the page to say whether that combination is legitimate. The page stops short. The sentence that guards against over-reading it exists only on `appendix/status.md`: "It is not a finding that the state is unentangled".
- **The hot-vapor state.** The statement that it "is neither Gaussian nor made by linear dynamics, and that classical model does not apply to it" has no source and no label (known), and the page's ending leans on that experiment.
- **Smaller points.** The standard name for the subject of "It depends on how the world is divided" (tensor product structure, with the "factorization problem") is in the glossary and not on the page. The loopholes are not named. The partial-transpose test is given without the remark that it is decisive only for the smallest systems.

### 7. Recommendations

1. **[add] Open with the page's own paradox, in plain words, and give the page a picture.** Insert as the first paragraph after the title (it will take the lede style). Proposed wording, built on the first sentence of "Cheap and expensive entanglement": *Physicists call entanglement both fragile and everywhere. Both are right, about different things, and the difference decides whether a mind could use it.* Then the text of item 1. Add a three-panel diagram of the first section's three cases, using the page's own example of two sealed envelopes: each part with its own state; contents that agree because of one coin toss; a pair in which "neither qubit has a definite value but the two always agree". Place it under Contents, as `create-carry-dilute.md` does with its figure.
2. **[signpost] Add a route map after In brief, and mark depth.** Proposed wording: *This page has three parts. What entanglement is (the first three sections). The rules it obeys (five short sections of reference material: strengths, measures, local actions, signaling, sharing). What has been made and what is common (the last five sections, where the page's conclusion is).* Attach the DETAIL class and the gists of item 4 as on the previous page; nine of these headings are link targets from other pages, so leave their text alone. Under "A ladder of correlations" add one line saying that this ladder ranks strengths of correlation and is not the ladder of dynamical regimes.
3. **[layer] Treat "Two spins in a warm crystal" as what it is.** Put four things at its head: the gist from item 4; a link that skips to "Cheap and expensive entanglement"; a note of its standing, taken from `appendix/status.md` (added 6 December 2026, written in one pass, not independently reviewed, main text of the article not read); and that page's sentence that the reading "is not a finding that the state is unentangled". Make its three bold run-in heads into sub-headings so that they can be linked.
4. **[defect] Define what is used.** Link "singlet" to the glossary at "(using the singlet)" and say in a clause that it is another Bell state. In the first table, point forward from "Largest CHSH value" to the section that explains it. Label the in-text inference about the hot-vapor state. Match the count of m03's diagnostics with the toy-models page. Details are in the defects section.
5. **[layer] Break the long paragraphs at their own seams, and gloss the formulas.** "Three things stand out. First ... Second ... Third ..." becomes three paragraphs or a numbered list with no word changed. "Ubiquity needs its scope stated." becomes three items (ground states, the chemical bond, the vacuum). Under each of the first two formulas add a line in words, or mark them "in symbols"; the sentences before them already say what they mean. Fold the tables of model keys under the Bell and monogamy figures into disclosures.
6. **[add] Give the page a last line and the site a table of measures.** After the final paragraph add a bridge: the page has said what entanglement is; the next follows one piece of it from where it is made to where it goes. Add, here or in the appendix, a small table of the measures and witnesses the site uses and the page and model that use each. It is assembled from existing pages and makes no new claim.

## docs/physics/create-carry-dilute.md

### 1. Plain takeaway

Entanglement has a life story: it is made only where things interact, it travels unchanged with things that fly freely and touch nothing, and it is thinned out when they interact with their surroundings. Ordinary nerve signals cannot create or spread it, so the site infers that entanglement reaching across a brain would need special carriers, and the best-known candidate has not been observed to hold entanglement. The site's own conclusion is a trade-off: the contacts that would let entanglement do anything are the same contacts that drain it, though the page records one hot-gas experiment in which collisions helped keep it.

### 2. Reading level now

- **Lede: informed.** "however far it spreads a wave packet" and "distinguishable systems" are unexplained, but the last sentence carries the page.
- **In brief: informed, with two specialist bullets.** "Evolution under a sum of one-body energies"; "a passive beam splitter converts nonclassical light".
- **Body: informed, with specialist stretches.** The statement of each section's result is usually plain. The stretches are a formula with operator exponentials, Rényi-2 entropy, a Slater determinant and a 200-word paragraph of qualifiers.

### 3. First wall

First bullet of In brief: "Evolution under a sum of one-body energies never changes the entanglement between those bodies, though it can change the entanglement between regions of space." This is the page's main theorem in the vocabulary of a physics paper. The body states the same thing far more plainly two screens later ("if the energy of two systems is a sum of terms each involving only one of them, the entanglement between them never changes"), and then immediately gives a formula whose symbols are not explained.

Terms used without a plain meaning at first use:

- one-body energies;
- wave packet;
- distinguishable (systems, bodies);
- the codes K3 and L1 (L1 is never glossed on this page, and the glossary link on "kinetic" shows a preview that defines nothing; see the defects section);
- Rényi-2 entropy;
- parametric down-conversion;
- hyperfine coupling;
- the measurement problem.

To the page's credit, it defines product state, entangled, nat, concurrence, beam splitter, squeezed state, superselection rules and LOCC where it uses them.

### 4. Section map

| Section | Class | Gist (for DETAIL) or note |
|:--|:--|:--|
| In brief | APPARATUS | Both of the site's inferences are marked as such here; the other two pages do not do this. |
| Contents, with "The page in one picture" | APPARATUS; the figure is CORE | The best single aid in the group. |
| Motion alone never entangles | CORE | The opening statement, the model paragraph and the figure are core. The formula, the sentence on measures and the table of model keys are detail. |
| Creation needs an interaction somewhere | CORE | The first sentence and the table are core. The paragraph "Four of the rows need a qualifier." and the paragraph on PET are DETAIL: each example carries fine print; the entanglement counted in a chemical bond depends on how the bond is described, at the crystal defect it is the coupling between the two spins and not the pulses that entangles, and the entangled photon pairs in a PET scan are, by the cited source, not accessible to clinical scanners. |
| Passive linear coupling converts, it does not create | DETAIL | A half-silvered mirror cannot turn ordinary light, however bright, into entangled beams; it only converts light that is already non-classical. Other couplings whose effects merely add, such as a spring, can entangle; whether that entanglement has a classical model is the next page's question. |
| Free motion carries | CORE in its first paragraph | The satellite is core. The paragraph on Fisher's molecules is DETAIL: the best-known proposed carrier between neurons is a small calcium phosphate cluster; estimates of how long its spins could stay coherent or entangled run from under a second to about a day, and no direct observation of such entanglement has been reported. The free-fermion case is DETAIL: when identical particles hop freely between sites, the entanglement between one region and the rest does grow, but it is entanglement between places and not between particles, and in another description of the same motion none is created. |
| Classical signals cannot spread entanglement | CORE | |
| Environments dilute | CORE | |
| The trade-off between keeping and using | CORE | The page's conclusion. |
| Where this leaves the question | CORE | |
| Claims and their status | APPARATUS | |
| Explore further (Try it; Questions to take further; Sources to start with; Where this continues) | APPARATUS | |

About 1,060 of the body's 2,600 words are detail by this map.

### 5. Narrative

**Opening.** The best of the three content pages. The thread note supplies a story: "This one follows a single piece of it through its life: where it comes from, how it travels, and where it goes." A figure under the contents list tells that story in three panels with plain captions, about 230 words into the page. The lede itself is weaker than the thread note; it starts with the site ("This page is the quantum half of the site's claim").

**Do the sections follow the story?** Not in order. The title, the thread note and the figure all promise create, then carry, then dilute. The body runs: motion alone never entangles (a fact about carrying), creation, an aside on beam splitters, carrying again, a consequence for brains, dilution, the trade-off. The carrying strand is split by two sections on creation. Nothing tells the reader which step a section belongs to.

**Where it sags.** In three places. First, "Four of the rows need a qualifier." is a 214-word paragraph whose qualifiers come in a different order from the table's rows, with the fourth in the following paragraph. Second, "Free motion carries" moves from a satellite to a molecular proposal for neurons to a lattice of fermions with no transition, and the molecular carrier is examined one section before the page gives the reason anyone would look for a carrier. Third, the paragraph on PET interrupts the point that creation needs an interaction somewhere.

**Ending.** It lands, and names the site's theme: "The question becomes one of rates and lifetimes." The last clause then sends the reader to "the decoherence page", which is the page after next. The Next link leads to a different thread (the classical model of Gaussian entanglement).

**Repetition.** This page shares the most with its neighbors. With the previous page: the definition of LOCC and its quotation, entanglement swapping, monogamy with the same quotation and the same model numbers, the covalent bond with all of its qualifications (a third telling, after `question/answers.md`), the crystal-defect experiment, and the vapor-cell experiments. With `ephemerality.md`: the definition of decoherence, the Tegmark and Hagan estimates with the same quotations, the molecular-carrier lifetimes, and the engineered-dissipation results.

**The slogan against the page.** The title states a rule. The page itself records an interaction that does not create (the beam splitter with ordinary light) and an environment that stabilizes ("A counterexample deserves record."). The page handles both honestly, but the In brief list gives the rule without the counterexample.

One sentence should be kept whatever else changes: "The satellite photons kept theirs over 1,203 km because they touched almost nothing, and for the same reason they did nothing on the way."

### 6. What a specialist would want that is missing, buried or imprecise

- **Why the spring entangles and the beam splitter does not.** The page says: "A spring between two oscillators is just as linear in the sense L1, but it is not passive". The reason is on `appendix/toy-models.md` (m01): "it contains pair-creating terms, which is how it entangles particles that start unentangled".
- **Which regime each entangling process belongs to.** The table of five processes never says which are linear in the site's sense and which are not, although that is the site's main dividing line. Supplying this would be new content and would need the research record.
- **Two different entropies.** The chart of two particles uses the entanglement entropy; the beam-splitter and free-fermion charts use Rényi-2 entropy; all are in nats. The page does not say the numbers are not comparable across figures, or why Rényi-2 is used.
- **"Dilute" is a metaphor without a statement behind it.** "The entanglement is diluted, not destroyed" leaves unclear which entanglement is meant, and `ephemerality.md` says the entanglement between two chosen parts "can fall to zero, even at a finite time" (known). A specialist wants the exact claim: entanglement between chosen parts cannot grow under contacts that act on each part separately, and what remains is each part's entanglement with its surroundings.
- **A shared environment can also create entanglement.** The page touches this only through engineered dissipation and the hot vapor. A specialist would expect it stated as a limit on the rule. This too would be new content.
- **Unlabeled reading.** Calling the bond's entanglement "mode entanglement of the kind discussed under free motion below" is the site's reading and carries no label (known).

### 7. Recommendations

1. **[add] Promote the story to the first paragraph.** Insert before the present lede. Proposed wording, built on the thread note: *Follow one piece of entanglement through its life. It is made where two things interact, it is carried by whatever then travels without touching anything, and it thins out when those things touch their surroundings.* Then the rest of item 1, including the clause on the hot-gas counterexample, which In brief omits.
2. **[signpost] Tie each section to the figure's steps.** Under each heading add a short marker that uses the figure's numbering: "Step 2, carry" under "Motion alone never entangles" and "Free motion carries"; "Step 1, create" under "Creation needs an interaction somewhere" and "Passive linear coupling converts, it does not create"; "For brains" under "Classical signals cannot spread entanglement"; "Step 3, dilute" under "Environments dilute"; "The upshot" under the trade-off. Add them as separate lines; five of these headings are link targets from other pages.
3. **[layer] Mark the recaps as recaps.** Each of the passages listed under Repetition in item 5 can carry a marker ("Recap of the previous page") or sit in a disclosure whose summary line states the point. No word needs to change, and a reader in sequence is spared several hundred words.
4. **[layer] Set the qualifiers beside the rows they qualify.** Either a list keyed to the table's rows, in the table's order, or a fifth column, with the same words. Move the PET paragraph with its row.
5. **[signpost] Mend the hand-off.** After the final paragraph add one line: the numbers are two pages on; first, one more question about the entanglement that linear coupling makes (next page). The thread note of the next page already picks up that strand.
6. **[defect] Four small corrections.** The pointer to the cosmic-entanglement page for the W state; the label for the bond reading; the wording of "diluted, not destroyed"; the missing blank line that leaves a Project inference label in mid-paragraph. Details are in the defects section.

## Defects in existing text

These are reported separately from the review. "Unreviewed text" marks items in text that `appendix/status.md` lists as not independently reviewed, which can be corrected without touching verified sentences.

| # | Where | Problem | Known? | Smallest fix |
|--:|:--|:--|:--|:--|
| 1 | `physics/index.md`, "What this part establishes" | After "It rests on established results, many of them in the textbooks", the section states two Project inferences flat: "Everything distinctive about entanglement needs a non-Gaussian state, measurement or interaction, a necessary but not sufficient condition" and "The same interactions that create entanglement also disperse it". A third sentence is Supported on its own page. | New | Label each sentence (index recommendation 1). Framing text. |
| 2 | `physics/kinetic-and-linear.md`, "Where this leaves the question", against the home page (`docs/index.md`) and `question/index.md` | The page says: "Higher-order, attention-schema and predictive-processing accounts state no requirement of nonlinearity, so for them the question is open." It does not mention recurrent processing theory. The home page says "integrated information theory and recurrent processing theory, which ask for loops, leave it open", and its figure says "open on two". The table on `consciousness/theories.md` has three categories (excluded, not excluded, not addressed); the summaries collapse them differently. | New | One sentence added to each summary using the three categories. |
| 3 | `physics/kinetic-and-linear.md`, claims table | Of the five passages labeled Project inference in the body, one has a Project inference row. Two are partly covered by rows labeled Established. Two have no row: molecular chaos as the counterpart of a product state, and which theories exclude linear systems. The register tool reads tables only. Separately, the row on neurons says "nonlinearity alone does not ensure integration", a word the body never uses, and is Established where the prose says Project inference (that part is known). | Partly known | Add rows that quote the body's sentences with their existing labels. |
| 4 | `physics/entanglement.md`, throughout | "Singlet" is used five times, first as "(using the singlet)", and is never defined or linked. The page defines a Bell state in which the two "always agree" and then calculates everything with a different one. | New | Glossary link at first use and one clause. |
| 5 | `physics/entanglement.md`, "Three kinds of joint state" and "Coherence is not entanglement" | "Largest CHSH value (local bound 2)" and "a CHSH value of at most 2.000" appear before the section that explains CHSH. | New | A forward link at each use. |
| 6 | `physics/kinetic-and-linear.md`, lede against ending | The lede: "Motion is not the limit ... Linearity is." The ending: "What decides is interaction, not motion", though the page's own spring shows interaction can be linear. The clause that follows ("contest kinds of 'more' than linear dynamics") is hard to parse. | New | An added closing line that restates the lede's wording. |
| 7 | `assets/js/ephemeral.js`, visible on 11 pages | The script turns a bold status word into a colored label and strips a trailing colon, but not a trailing period. Forty labels site-wide written as "**Project inference.**" and the like stay plain bold. On `entanglement.md` the two affected labels are the page's two main inferences ("Cheap and expensive entanglement" and "Where this leaves the question"). | New | Accept a trailing period as well as a colon. |
| 8 | `physics/kinetic-and-linear.md` and `physics/entanglement.md`, In brief | In brief states the site's inferences without the hedge their own bodies give: "kinetic but not linear" for the billiard-ball machine, and "in the newest report what the public material certifies is the polarized part of their state". `create-carry-dilute.md` does hedge ("this site infers", "on this site's reading"). | New | Add the status label to each In brief bullet. |
| 9 | `physics/kinetic-and-linear.md`, `question/readings.md`, `question/answers.md`, glossary | Reading the collision as nonlinear is labeled the site's own here and Established on `answers.md`, and is unlabeled on `readings.md` and in the glossary. | Known | One label everywhere. |
| 10 | `physics/entanglement.md`, "Three kinds of joint state", against `appendix/toy-models.md` | "Toy model m03 computes four diagnostics for one state of each kind"; the m03 table on the toy-models page lists three. | Known | Add the fourth row to the m03 table. |
| 11 | `physics/entanglement.md`, "Entangled ensembles in the laboratory" | The hot-vapor state is said to be "neither Gaussian nor made by linear dynamics" with no source and no label; the ending relies on it ("though the hot-vapor result shows that frequent collisions need not destroy entanglement"). | Known | Label it Project inference. |
| 12 | `physics/create-carry-dilute.md`, "Environments dilute" | "special states such as the W state keep pairwise entanglement (see the cosmic-entanglement page)": that page does not mention the W state. | Known | Point to `entanglement.md#monogamy`. |
| 13 | `physics/create-carry-dilute.md`, "Environments dilute", against `physics/ephemerality.md` | "The entanglement is diluted, not destroyed" against "can fall to zero, even at a finite time". | Known | An added clause saying which entanglement is meant. |
| 14 | `physics/create-carry-dilute.md`, "Creation needs an interaction somewhere" | "so this is mode entanglement of the kind discussed under free motion below" is the site's reading and has no label. | Known | Label it. |
| 15 | `assets/js/ephemeral.js`, affecting every link to the glossary entries "Kinetic" and "Linear" | The hover preview shows the entry's first paragraph. For these two entries that paragraph is "This site distinguishes three senses and says which it means." and the senses are in the list after it. The codes K1 to K3 and L1 to L4 therefore have no working definition on hover. | New | Include the list in the preview, or give each sense its own anchor and link the codes. |
| 16 | `physics/index.md`, first card | "Idealized colliding billiard balls can compute anything." The page says "anything a computer can". | New; unreviewed text | Restore the three words. |
| 17 | `physics/kinetic-and-linear.md`, "Questions to take further" | "The page ends by noting that nonlinearity is not enough". The page notes it in the seventh of nine sections; its ending does not mention it. | New; unreviewed text | "The page notes". |
| 18 | `physics/create-carry-dilute.md`, "Classical signals cannot spread entanglement" | No blank line before "**Project inference:**", so the label falls in mid-paragraph, unlike the page's other leading labels. In "Motion alone never entangles" the gloss of "nat" is attached to the sentence before the unit first appears. | New | Cosmetic. |
| 19 | All three content pages, "Try it" | Fourteen instructions tell the reader to run or edit scripts. The site has no link to the repository (the README notes this). The scripts and the named constants do exist. | Known | A link in each "Try it" list, once the owner supplies the address. |

## Part-level

### The story these pages tell

Physics can answer part of the site's question without help. Things that only move, never acting on one another, make nothing new between them. Things whose effects only add up can pass influences around but cannot compute, remember or keep time; what computes is out-of-proportion response, as in a collision or a nerve cell's threshold. Entanglement is a precise quantum link, stronger than any correlation that shared instructions could produce and yet unable to carry a message; loose forms of it are common, while the kind a mind could use is, on the site's reading, rare and hard to keep. Entanglement is made only by interaction, travels best when nothing touches it, and thins out on contact with the surroundings. So, the site reasons, anything in a warm brain that needed entanglement would face a trade-off: the contacts that let it act are the contacts that drain it.

### Does the order of the pages serve the story?

Yes, with two frictions and one imbalance.

- The order classical, then definition, then life cycle is the right one. The seed question sets a regime against entanglement, so the regime comes first.
- Friction one: page 1 needs entanglement before page 2 defines it. It uses the word in its second body section and ends on "Gaussian states". A linked gloss at first use is enough.
- Friction two: page 3 ends by pointing to the page after next, while the Next link leads elsewhere.
- The imbalance is of difficulty. Page 3 is the most approachable and best illustrated of the three. Page 2, between the other two, is the hardest and longest: about 4,650 words before its claims table against a plan of about 2,300. A general reader who reaches the Physics part meets two demanding pages before the one that would have kept them. The index should say so and offer page 3's figure early.

### Repetition and inconsistency across the pages

- **Verbatim quotation reuse.** Seven quotations are shared by `entanglement.md` and `create-carry-dilute.md`. At least five on `kinetic-and-linear.md` repeat `question/readings.md` or `question/regimes.md`. The hot-vapor experiment (at least 1.52 × 10¹³ atoms, 463 K) is described on four Physics pages. The first vapor-cell experiment is cited on eight pages of the site. The covalent bond's 2 ln 2 is given with its full set of qualifications on three pages by the end of this group.
- **The same list, word for word.** The index card, the lede and the ending of page 1 carry the same list of what linear systems cannot do.
- **"Half" is used three ways.** Page 1 is "the classical half of the seed question". Page 3 is "the quantum half of the site's claim". Page 4 calls itself "the quantum half of the thesis that nonlinearity is the dividing line twice over". No page says how the halves fit.
- **Two ladders.** "Rung" means a dynamical regime on the index, page 1 and page 3, and a strength of correlation on page 2.
- **Status discipline varies.** Page 3 puts the label at the head of most sections and hedges its In brief. Page 2 scatters labels in three formats and states inferences flat in its In brief. The index drops labels altogether.
- **Codes before their definitions.** E2, E3, E4 and E6 appear on pages 2 and 3; they are defined in Part VI.

### Aesthetics across the pages

The design is careful and worth keeping: a warm dark ground, a serif for reading and a sans for apparatus, a readable measure, and figures whose titles state a finding. Four things work against it.

- **One style for four kinds of link.** Citations, glossary terms, toy models and other pages all render as the same underlined blue. A reader cannot tell a definition from a source, and paragraphs are speckled: the bodies of these pages carry 41, 68 and 47 citation links. Quieter citations, a dotted underline for glossary terms and a distinct mark for toy models would let the eye sort them. All three can be selected in the stylesheet by their address.
- **Colors carry two meanings each.** The accent used for "In brief", "The thread so far", list arrows and card numbers (`#ecbd62`, with `#e2a93f` for rules and arrows) is almost the color of the Project inference label (`#e6b450`). The label a reader is told to check first therefore looks like decoration. The blue of the Supported label and of "Worked example" is exactly the link color (`#7db0ee`).
- **The first screen is all summary.** At desktop and phone widths the title, a large lede, the thread note and the In brief card fill the first screen and more before any body text. A plain opening must not add a fourth block. Making it the lede, and letting the present lede drop to body size, shortens the top.
- **Figure deserts and auditor tables in the main flow.** Page 1 has about 1,700 words between its two figures. The second half of page 2 has none. Seven tables of model keys follow figures on these pages; they serve the auditor and interrupt everyone else.

Two styled components in the stylesheet are unused anywhere on the site (the "Try it" and "Questions to take further" callouts) and a third is used once ("Note"). They are available for in-flow use: a "Try it" callout beside the figure it concerns would bring the hands-on layer to where the reader is.

### Strengths worth protecting

- **The opening of `create-carry-dilute.md`.** A thread note that tells a story, a figure that gives the page in three panels within its first 250 words, and a status label at the head of most sections. It is the model for the other pages.
- **Worked examples a reader can check with a pencil.** The four-line proof that no weighted sum gives exclusive-or, the bound of 2, the "sixth of a kelvin". With them, "Try it" instructions that name real constants in real scripts (checked against `models/`).
- **Figures whose titles state the finding** ("Motion without interaction never entangles"), with direct labels, full alt text and a table of the plotted values.
- **Candor about whose idea is whose.** "the derivation is this site's"; "They never call it nonlinear; the word is the reader's."; "A counterexample deserves record." No added layer should flatten these.

### The five most valuable changes for this group

1. **A plain opening on each of the four pages, set as the lede.** The texts are drafted in item 1 of each page, with a hook for each of the three content pages taken from that page's own most surprising sentence. Keep the present lede beneath it. Add the status label to each In brief bullet, so the summary layer carries the same hedges as the body.
2. **Depth marks and gists on every DETAIL section, plus a short route list per page.** The classifications and gists are in item 4 of each page. Attach the marks as classes and separate lines; nineteen headings on these three pages are link targets from other pages and must keep their text. This one change serves all four audiences: the general reader skips safely, the informed reader sees the argument, the specialist finds the detail, and the auditor sees what is apparatus.
3. **Rebuild the part index as a map.** The ladder figure reused; a table of which page answers which half of the question; time, level, figure and model on each card; labeled statuses under "What this part establishes"; three routes.
4. **Deal with repetition and with the one oversized section by presentation.** Mark or fold the recaps on pages 1 and 3. Fold the tables of model keys. Give "Two spins in a warm crystal" a gist, a skip link and a note of its standing. Add two diagrams where the pages' central ideas have none: the billiard-ball gate on page 1 and the three kinds of joint state on page 2.
5. **Clear the short list of defects.** First the ones a reader trips on (singlet, CHSH, the mismatched list of theories, the index's unlabeled inferences), then the two script fixes (status labels with a period; previews for "Kinetic" and "Linear"), then the known open items on these pages.
