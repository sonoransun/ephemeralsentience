# Figures: a critical review

Reviewer's role: information designer (charts and explanatory diagrams for science publications).

**What was examined.** All 31 renders in `/private/tmp/claude-501/s/359152056765/scratchpad/shots/figures/` at 1000 px; the five phone shots named in the brief and three desktop shots for scale; each figure's SVG source under `/Users/user/cdev/ephemeralsentience/docs/assets/figures/` (measured for type size, contrast and collisions); all 53 placements of the figures on 27 pages (alt text, caption, the paragraph before); and `/Users/user/cdev/ephemeralsentience/tools/make_figures.py` (opening comment, the `Panel` class, and nearly every figure function). Page paths below are relative to `/Users/user/cdev/ephemeralsentience/docs/`.

**What was run.** Nothing of the site's tools and no build. To check a few details (how finely a curve is sampled, the photon numbers behind one caption) I ran three toy models with `--json` (m01, m02, m05), which print to the terminal and write no file; the repository is unchanged. Sizes on tablets and on a phone held sideways are worked out from the stylesheet, not seen in a screenshot, and are marked as such where they appear.

**The judgment in six lines.**

1. The 19 charts are honest, consistent and mostly well titled. Their fault is size, not design.
2. Eight of the 12 diagrams are tables or card grids set as pictures: 213 words each on average, at 10 to 11 px on a desktop and 5 px on a phone. They should be HTML.
3. The hero is the weakest figure in the set and the one that matters most.
4. No text inside any figure can be read on a phone, and the present remedy does not cure that.
5. The set has no notion of audience. Every figure is pitched at one level; captions run the plain point, the reading instructions, the caveats and the provenance together; nothing tells a general reader which charts are for specialists.
6. Four hues carry three unrelated codes, and "how this claim stands" is drawn six different ways.

Figures and captions are, by the site's own account (`appendix/status.md`, "What is new and unreviewed"), outside the reviewed text. That makes them the right place to do most of the layering the owner asks for.

---

## The set as a system

### The house style, as drawn

- **Frame.** One raised card, `#1a1a19` on a `#131312` page, 1 px border, 8 px radius. Canvas 760 units wide for 30 figures; heights 356 to 800.
- **Title block.** Title 15 units, weight 600, at top left; subtitle 12 units beneath it.
- **Charts.** 2 px lines; 4 px dots ringed in the surface colour; horizontal hairline grid; panel heading (12.5, bold) stands in for the y-axis title; tick labels 11, muted, tabular; legends as line-and-dot keys above the plot; reference lines labelled in words on the line; a few direct value labels.
- **Diagrams.** Raised cards (`#232321`) holding wrapped text; a 4 px coloured tab or a numbered disc for identity; grey arrows; evidence shown as filled, half-filled or empty discs.
- **Colour.** Four categorical hues (blue `#3987e5`, orange `#d95926`, green `#199e70`, amber `#c98500`), a four-step blue ramp, three inks. Text is always ink, never the series colour.
- **Type.** System sans throughout, against the page's serif body.
- **Honesty devices.** Disclaimers inside figures ("bookkeeping, not a mechanism"), basis sub-labels ("calculated by proponents"), a legend entry for a level that never occurs ("shown in neural tissue: none so far").

This is a real system, and the set looks like one hand drew it. The collision check I ran over the SVG geometry (every text box against every other, and against dots and lines) found no text overlapping text in any of the 31 files and only three near-touches. The problems are elsewhere.

### Where the system breaks

**1. The type is two steps too small everywhere.** The reading column gives a figure 736 px. At that width:

| | In the SVG | Desktop (736 px) | Lightbox on a phone (704 px) | Inline on a phone (360 px) |
|:--|--:|--:|--:|--:|
| Figure title | 15 | 14.5 px | 13.9 px | 7.1 px |
| Most labels | 11 to 11.5 | 10.7 to 11.1 px | 10.2 to 10.7 px | 5.2 to 5.4 px |
| Smallest text (7 figures) | 10.5 | 10.2 px | 9.7 px | 5.0 px |
| Hero labels | 11.5 on a 1000 canvas | 8.5 px | 8.1 px | 4.1 px |

The page sets body text at 17.5 px and captions at 13.5 px. So a figure's labels are 60% of body size and three pixels below the site's own smallest running text. The 1000 px renders flatter them by a third.

**2. Nine type sizes inside a 4.5-unit range.** The script uses 10.5, 11, 11.5, 12, 12.5, 13, 13.5, 14 and 15 (196 explicit `size=` values). Half-unit steps are not a hierarchy a reader can see. Four sizes would do: title, heading, label, note.

**3. The smallest, dimmest type carries the plain-language keys.** On the three log-scale charts the exponents (10⁻⁹) are set at 11 units and the words a general reader needs (ns, ms, "1,000 TW", "17 min") at 10.5 units in muted grey beneath them. In `microtubule-gap` the kind of evidence ("modeled", "critics' summary", "calculated by proponents") is the smallest text in the figure. Muted ink `#898781` is 4.85:1 on the surface and 4.38:1 on a raised card, where `four-families` and `six-ways` set their eyebrow labels ("Adds to matter in motion", "Constrained by"). The emphasis is upside down for the reader the owner most wants to reach.

**4. Four hues carry three codes.** The script's comment says "In the diagrams the four series colours stand, in order, for the four families of answer." In practice:

| Hue | As a family (ladder, four-families, argument-map, gaussian-boundary) | As a status (unity-argument, and the site's chips) | As a thing or a series |
|:--|:--|:--|:--|
| Blue | kinetic, linear regime | Supported | entanglement links; "calculated" (timescales); "measured, modeled or calculated" (microtubule-gap); series 1 |
| Orange | classical organization | Contested | "kinetic only" (kinetic-vs-coupled); "measured" (timescales); "what the theory needs" (microtubule-gap); ordinary records; the loop |
| Green | quantum | Established | "proposed by quantum theories of mind" (timescales); evidence marks (six-requirements) |
| Amber | beyond mechanism | Project inference | brain timescales; evidence marks (wu-li-claims); the hero; the site accent |

Two consequences. First, the family hues say the opposite of the verdict: on the home page's argument map "Quantum entanglement" wears the green of **Established** and "Classical nonlinear organization" the orange of **Contested**, while the text in the two boxes says classical organization "Has the evidence" and of entanglement "Nothing yet shows it in neural tissue." Second, sibling charts disagree: the Orch OR event is orange in `microtubule-gap` and green in `timescales`; "kinetic only" is orange in `kinetic-vs-coupled` though the kinetic family is blue in every diagram.

**5. "How this claim stands" is drawn six ways.** The pages use chips with five fixed words. The figures use none of them as chips. Instead: hue dots with three of those words (`unity-argument`); a "Status" text row with its own wording (`thread`: "Engineered systems only"); green level discs (`six-requirements`); amber discs with a different three-word scale (`wu-li-claims`: "confirmed by experiment", "open, or not for physics to decide", "closed by theorem"); an unlabelled sentence under a rule (`constellation`); a bold line at the foot of a card (`argument-map`). An auditor has to learn each.

**6. A numbered coloured disc means three things.** Rung number in `ladder` and in `argument-map` (the "0" and "1"); family number in `four-families`; premise number in `unity-argument`. A disc marked 4 is green on the ladder and amber on the families figure. Elsewhere ordinals are typed into headings ("1 Fuel", "H1 Smoothness from entanglement", "E1 Creation"). The site prefixes requirements (E), hypothesis parts (H), senses of "linear" (L) and models (m); rungs and families are the only bare numerals, and they are the two that collide.

**7. Charts state findings; diagrams state topics.** Seventeen of 19 charts have a title that says what was found ("Motion without interaction never entangles"). Ten of 12 diagrams have a title that names the subject ("A ladder of dynamical regimes", "The unity argument, premise by premise", "Five claims of 1979, and where each stands"). Several repeat the section heading above them: `index.md` sets "## The argument in one picture" and, one short paragraph lower, the figure title "The argument in one picture"; `beyond/index.md` does the same with "Six ways consciousness could be fundamental". In `four-families` and `six-ways` the finding is in the subtitle, so title and subtitle are the wrong way round.

**8. The subtitle has five jobs.** Set-up ("8 qubits, random two-qubit gates in a brick-wall pattern"), reading instruction ("A dot is a single value; a line spans a range."), provenance ("Toy model m07."), finding (`six-ways`), disclaimer ("A diagram of the page, not data."). A reader cannot learn where to look for any of them.

**9. Provenance is marked unevenly.** The script's first paragraph says the three kinds of figure differ in a way that "matters for trusting them". On the page the reader cannot tell them apart. Seven of the 13 titled model charts name their model in the subtitle; six do not (`kinetic-vs-coupled`, `free-fermion-growth`, `sudden-death`, `dilution`, `squeezing-bell`, `parahydrogen`). Of the five charts from typed-in values, one cites its source in the figure (`pci`), one points to its table (`microtubule-gap`) and three say nothing. Of the 12 diagrams, one says it is not data (`strange-loop`).

**10. Diagrams are documents.** Words inside the image: `ladder` 272, `unity-argument` 272, `wu-li-claims` 244, `argument-map` 203, `six-requirements` 197, `four-families` 193, `six-ways` 188. The layout engine estimates text width at 0.52 em a character where the font runs nearer 0.45, so lines break about 15% early: premise cards in `unity-argument` are a quarter empty on the right, and `six-ways` sets "through" alone on a line. Because the text is inside an `<img>`, it cannot be selected, searched, translated by the browser, enlarged by the reader's font setting, or linked.

**11. Units and measures are named in some charts and not others.** Six charts are in nats. Three anchor the unit with a line at ln 2 ("one fully shared bit"), one with its own maximum, and two (`kinetic-vs-coupled`, `squeezing-bell`) leave 0.278 and 5.61 nats with nothing to compare them to. Two charts label an axis "time" with no unit. `regeneration` plots concurrence without naming it; `sudden-death` names it. The three single-panel line charts (`free-fermion-growth`, `sudden-death`, `parahydrogen`) name the plotted quantity only in the subtitle, although `Panel.y_axis()` accepts a title and no call passes one.

**12. Legends where direct labels would do, and identity by hue alone.** Two-series charts key their lines in a legend above the plot, repeated in both panels (`bell-correlations`, `linear-limits`). No chart uses a dash or a marker shape. Blue and orange differ in hue but not in lightness (1.07:1), so on a greyscale print the two lines are one.

**13. Spacing is regular inside the plots and loose around them.** Margins and gutters are consistent (24-unit side margins, one row pitch within each chart, 88 units between paired panels). The lapses are at the edges. The band between subtitle and first content runs from 32 units (`parahydrogen`) to 66 (`beam-splitter`). In the three dot plots the label column takes about 44% of the width, so in `timescales` 27 decades of time share 390 units. `kinetic-vs-coupled`'s left heading floats clear of its plot. `four-families` and `unity-argument` carry large empty areas inside their cards while their text stays at 11 to 12 units: the space and the type were never traded against each other.

**14. The hero stands outside the system** in every respect: 1000-unit canvas, no title, the accent colour, the only filled area, its own two type sizes, and the smallest rendered text on the site. See its own section.

**15. Three losses from embedding as `<img>`.** The script writes a `<title>` read-out on every mark ("Singlet at 45 degrees: -2.828"), and the comment explains that "Every chart has a data table beside it on the site, because a static image cannot offer hover read-outs." Those titles cannot fire inside an `<img>`. Alt text is pasted by hand at each of 53 placements and has begun to drift (the `dilution` alt reads "the entanglement of one qubit with the rest" on one page and "the mean entanglement of one qubit with the other seven" on another). And one chart breaks the table rule: `pci` has its numbers in the paragraph above, not in a table.

**16. Coverage is lopsided.** Fifteen placements in Physics, 13 in the toy-models appendix, 3 in the eight pages of Evidence. Twenty-five of 52 pages have no figure, among them five of the six part index pages, `question/readings.md` and `evidence/experiments.md`, which are the pages where an orienting picture would do most for a general reader.

### What is cheap and what is dear to change in `tools/make_figures.py`

- **One-line changes:** the palette (`THEMES`), the font stack (`FONT`), and the title block, which every figure but the hero gets from `figure()`.
- **One-place changes:** type sizes in the eleven line charts. Their ticks, axis titles, headings, legends and labels are set inside `Panel`, so raising them is a central edit followed by a look at each chart. The eight bar, dot and band charts set theirs call by call.
- **Scattered:** diagram type sizes, which are literal at each call (the script holds 196 `size=` values), and every x position; all 30 functions hard-code `width = 760`. A narrow layout therefore needs a layout parameter per function. For the seven two-panel charts and the four-panel `linear-limits` this is mechanical, because each panel is an explicit rectangle.
- **Already data:** the wording of the diagrams sits in module-level lists (`LADDER`, `FAMILIES`, `REQUIREMENTS`, `SIX_WAYS`, `UNITY_PREMISES`, `WU_LI_CLAIMS`, `CONSTELLATION_READINGS`, `THREAD_PARTS`). They can be written out as `_data/*.yml` and rendered by a Jekyll include with no retyping.

### Strengths worth protecting

- Every chart is drawn from the model's own JSON or from typed values with a source comment beside each, by one standard-library script. Keep this exactly.
- Finding-first titles on the charts, exact values labelled at the points that matter, and reference lines explained in words.
- Ink-coloured text, a palette checked for colour-vision deficiency, and evidence marks that differ by shape.
- Log axes labelled twice, in powers of ten and in unit words.
- The four pictorial diagrams (`create-carry-dilute`, `constellation`, `thread`, `strange-loop`) and `unfolding`: these explain by drawing, not by boxing sentences.
- Thorough alt text.

---

## Figure by figure

Legibility is the smallest text as rendered at 1000 px, then at the 360 px a phone page gives it. "Five seconds" asks whether a reader who has not read the caption gets the point.

| Figure | Kind | Five seconds | Smallest text, px | Verdict |
|:--|:--|:--|:--|:--|
| argument-map | diagram | partly | 15.1 / 5.4 | redraw as HTML |
| beam-splitter | model chart | yes | 14.5 / 5.2 | fine |
| bell-correlations | model chart | partly | 14.5 / 5.2 | adjust |
| constellation | diagram | yes | 14.5 / 5.2 | adjust (small) |
| correlation-ladder | typed chart | specialists only | 14.5 / 5.2 | adjust |
| create-carry-dilute | diagram | yes | 14.5 / 5.2 | fine |
| dilution | model chart | yes | 14.5 / 5.2 | adjust (small) |
| four-families | diagram | partly | 13.8 / 5.0 | redraw as HTML |
| free-fermion-growth | model chart | partly, with a risk | 14.5 / 5.2 | adjust |
| gaussian-boundary | diagram | partly | 14.5 / 5.2 | redraw as HTML |
| hero | model chart | no | 11.5 / 4.1 | redraw |
| kinetic-vs-coupled | model chart | partly | 14.5 / 5.2 | adjust |
| ladder | diagram | no | 14.5 / 5.2 | redraw as HTML |
| linear-limits | model chart | yes | 14.5 / 5.2 | adjust (title) |
| microtubule-gap | typed chart | partly | 13.8 / 5.0 | adjust |
| monogamy-random | model chart | yes | 14.5 / 5.2 | fine |
| parahydrogen | model chart | yes | 14.5 / 5.2 | adjust |
| pci | typed chart | yes | 14.5 / 5.2 | fine |
| period-doubling | model chart | partly | 14.5 / 5.2 | adjust |
| regeneration | model chart | yes | 14.5 / 5.2 | adjust (small) |
| six-requirements | diagram | partly | 14.5 / 5.2 | redraw as HTML |
| six-ways | diagram | partly | 13.8 / 5.0 | redraw as HTML |
| solar-budget | typed chart | yes | 13.8 / 5.0 | fine |
| squeezing-bell | model chart | specialists: yes | 14.5 / 5.2 | fine |
| strange-loop | diagram | yes | 13.8 / 5.0 | fine |
| sudden-death | model chart | partly | 14.5 / 5.2 | adjust |
| thread | diagram | yes | 13.8 / 5.0 | adjust (small) |
| timescales | typed chart | partly | 13.8 / 5.0 | adjust (high value) |
| unfolding | model chart | yes | 14.5 / 5.2 | fine |
| unity-argument | diagram | no | 14.5 / 5.2 | redraw as HTML |
| wu-li-claims | diagram | yes, by its marks | 14.5 / 5.2 | redraw as HTML |

Tally: 8 fine, 14 adjust, 9 redraw (eight as HTML, plus the hero).

### argument-map
`index.md`, "The argument in one picture"; `synthesis/verdict.md`, after Contents.

- **For.** The whole argument as a flow: the seed question, two readings, three kinds of "more", the hypothesis.
- **Five seconds.** Partly. The shape reads (one box, two, three, one). The content does not: 203 words in 35 runs of text.
- **Legibility.** 15.1 px; 5.4 px on a phone, where the figure is 288 px tall and nothing but its title can be made out (`home-phone-01.png`).
- **Oddities.**
  - The blue discs "0" and "1" are rung numbers from a ladder the home-page reader has not met. They read as a list that starts at zero.
  - "Not on threshold theories; open on two" is shorthand the caption has to decode ("the two 'open on two' theories are integrated information theory and recurrent processing theory").
  - The last arrow is meant to leave the Quantum entanglement card (the alt text says "From entanglement an arrow leads to the ephemeral sentience hypothesis"). Because that card is the middle one, the arrow reads as leaving the whole row.
  - The tabs put **Contested** orange on the option that "Has the evidence" and **Established** green on entanglement.
  - Home-page vocabulary includes "exclusive-or", "Gaussian states", "exact classical model", "sameness of computation".
  - "tracks integrated," sits alone on a line.
  - The caption says each box "is argued, with sources and status labels, on the pages below", and no box is a link.
- **Verdict: redraw as an HTML map.** Seven linked cards that stack on a phone; each links to the page that argues it. Reword the two answers in the home page's own plain terms. Drop the 0 and 1 or label them "rung 0", "rung 1". Start the last arrow visibly inside the entanglement card. This is the figure that should become the site's clickable table of contents.

### beam-splitter
`physics/create-carry-dilute.md`, "Passive linear coupling converts, it does not create"; `appendix/toy-models.md`, m02.

- **For.** A passive linear device returns entanglement only for nonclassical input.
- **Five seconds.** Yes. Two zeros, four bars, a title that says it.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The unit is "Rényi-2 entropy, nats"; the line "ln 2: one fully shared bit" is the best unit anchor in the set and makes the unit harmless. A 66-unit empty band sits between subtitle and chart. The caption's point about brightness is not drawn: the rows carry no brightness (see Defects for what the model says).
- **Verdict: fine.** Close the gap; add mean photon number to each row label so that "brightness does not help" is visible.

### bell-correlations
`physics/entanglement.md`, "Bell's theorem and the experiments"; toy-models, m07.

- **For.** A local hidden-variable model against the entangled pair: one correlation (left), the CHSH combination (right).
- **Five seconds.** Partly. On the right the blue curve crossing "local bound: 2" reads at once. The left panel, placed first, shows the difference at its smallest, as the caption admits ("looks small in one correlation").
- **Legibility.** 14.5 px; 5.2 px. Twenty-six of 38 text runs are at the minimum size.
- **Oddities.** The title is hard to parse: "No local model follows the entangled pair between the angles where they agree" (who are "they"?). The lower bound at −2 is unlabelled. The "−2.828" label rests on the axis line. Two identical legends. The two series are told apart by hue only.
- **Verdict: adjust.** Retitle with the caption's wording ("A local model can match the entangled pair at a few angles and nowhere between"). Tint the two bands beyond ±2 in the right panel and label them once ("no local model reaches here"), so the broken bound is an area and not a line crossing. Label the curves at their ends; drop both legends.

### constellation
`synthesis/constellation.md`, "What the tie could do: three readings".

- **For.** Three readings of a tie between a brain and a lasting store, and how each stands.
- **Five seconds.** Yes. The crossed arrow with "no signal passes" is immediate.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The verdict row is a sentence under a rule with nothing to say it is a verdict. "S" is the store here and an unlabelled central body in `thread`, the sibling page. Orange means "ordinary records" (the code comment calls it "the color of classical organization"; the reader is not told). The title names the topic.
- **Verdict: adjust (small).** Label the bottom row "How it stands" and give each a mark from the shared set (see change 6). Take the title from the caption: one reading excluded, one permitted and untested, one true only of ordinary records.

### correlation-ladder
`physics/entanglement.md`, "A ladder of correlations".

- **For.** The thresholds at which a noisy singlet stops being Bell-violating, Bell-nonlocal, steerable, entangled.
- **Five seconds.** For a physicist, yes. For anyone else, no: five coloured bands with unfamiliar names.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.**
  - The title promises "Entangled, steerable and Bell-nonlocal" and no band in the main bar is labelled Bell-nonlocal: that band is the unlabelled sliver, and the large one says "Violates CHSH".
  - Bands are named for the strongest property and so look exclusive, though each includes those to its left.
  - Plain glosses are typed into `WERNER_STEPS` ("but it cannot steer", "the standard Bell test", "A mixture of unentangled states") and never drawn.
  - White on the "Steerable" blue is 4.4:1.
  - A stretch 0.08 wide is drawn at two-thirds the length of the whole bar. That serves the specialist; the general reader's point (entanglement outlasts Bell violation by a wide margin of noise) is in the top bar alone.
- **Verdict: adjust, and mark as technical.** Draw the glosses under the bands. Label the sliver. Put a one-line cumulative bracket under the bar ("everything right of 1/3 is entangled"). Lead the caption with its existing plain sentence: adding noise "takes away its abilities one at a time".

### create-carry-dilute
`physics/create-carry-dilute.md`, straight after Contents.

- **For.** The Physics part's central idea in three panels.
- **Five seconds.** Yes. The best explanatory diagram in the set: 93 words, three drawings, one verb each.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** Blue (entanglement) and grey dots (surroundings) have no key, though `constellation` has one. The title says "kinetics carries" and the panel "Free motion carries".
- **Verdict: fine.** Add the two-item key. This figure should be reused as a locator beside the four charts that follow it on the same page (see change 10).

### dilution
`physics/create-carry-dilute.md`, "Environments dilute"; `beyond/cosmic-entanglement.md`; toy-models, m11.

- **For.** In a random circuit, pairwise entanglement appears and vanishes while each qubit's entanglement with the rest saturates.
- **Five seconds.** Yes, from the left panel and the title.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** "none after layer 6" is set at layers 9 to 12, far from where the line meets zero (layer 7), and the alt text gives the same fact as "from layer 7 on". The left line starts without a dot; the right starts with one. "brick-wall pattern" and "product state" in the subtitle. No model named, though its twin `monogamy-random` names m11. Its right panel nearly repeats that twin's; where the two are placed together (`beyond/cosmic-entanglement.md`) four panels make one point.
- **Verdict: adjust (small).** Move the label to the point and say "none from layer 7". On `cosmic-entanglement.md` show the pair as one three-panel figure.

### four-families
`question/answers.md`, "Four families, five theses".

- **For.** The four families of answer and what each adds.
- **Five seconds.** Partly. Four rising steps and four names; the remaining 150 words do not register.
- **Legibility.** 13.8 px; 5.0 px. The eyebrow "Adds to matter in motion" is 10.5 units, muted, on a raised card: 4.4:1.
- **Oddities.**
  - A rising staircase reads as ascent. The top step is "Beyond mechanism"; the site's verdict favours step 2. The subtitle's point is the reverse: each step up owes more.
  - Two kinds of arrow: small ones between steps (the idle-wheel test, the caption says) and a long one beneath ("more is added to matter in motion").
  - Cards grow taller as they rise, so card 4 is a third empty.
  - Text columns are 141 units wide: three or four words a line.
  - Numbered discs are family numbers here and rung numbers on the ladder.
  - "Read loosely" here; "Read broadly" in `argument-map` and `ladder`, for a different reading (see Defects).
- **Verdict: redraw as HTML.** Four cards in a row that stack on a phone, each linked to its "Family n" section, with the step idea kept as a stepped top edge and one label on the rise, in the figure's own words: "the added ingredient must predict something new or explain experience itself". Swap title and subtitle.

### free-fermion-growth
`physics/create-carry-dilute.md`, "Free motion carries"; toy-models, m04.

- **For.** Entanglement between regions grows under free hopping, as if carried by pairs flying apart.
- **Five seconds.** Partly, and with a risk. A curve climbs from zero and levels off. Earlier on the same page a figure is titled "Motion without interaction never entangles".
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The title's verb is "carries", the curve starts at zero, and the page itself says "Free dynamics does change entanglement here, with two qualifications." The appendix heading uses "spreads". The two lines are meant to coincide, yet the end labels "9.90" and "9.75" do not say which is which and the blue dot hides the orange one. "quench" and "1/J" on the axis. The quantity plotted is named only in the subtitle.
- **Verdict: adjust, and mark as technical.** Retitle "Free hopping spreads entanglement between regions, not between particles". Label the ends "pairs prediction 9.90" and "exact 9.75". Give it a how-to-read line taken from the page's two qualifications.

### gaussian-boundary
`physics/linear-equivalence.md`, "A classical reconstruction".

- **For.** What a classical model reproduces and what it cannot: the picture behind home-page finding 3.
- **Five seconds.** Partly. Two lists and "Three ways across".
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** It is two bulleted lists and three captioned boxes: 132 words, no drawing. The arrow between the cards has no label. Every term is a specialist's ("contextuality", "dense coding", "A non-Gaussian measurement"). The site's most surprising claim, that entanglement is not where the line falls, has no picture a general reader can use.
- **Verdict: redraw as HTML,** and add a plain twin above it: two bins headed in the home page's words ("ordinary (Gaussian) states", "reproduced exactly by a classical model"), with one example in each taken from the page (laser light on one side, counted single photons on the other).

### hero
`index.md`, top of the page. Judged at length in its own section.

- **For.** The site's emblem and its name as a graph.
- **Five seconds.** No.
- **Legibility.** 11.5 px; 8.5 px on a desktop; 4.1 px on a phone, where it is 126 px tall.
- **Verdict: redraw.**

### kinetic-vs-coupled
`physics/create-carry-dilute.md`, "Motion alone never entangles"; toy-models, m01.

- **For.** Free flight never entangles two particles; a linear coupling does, periodically.
- **Five seconds.** Partly. The eye lands on the left panel, a rising line about spreading. The finding is the right panel's orange line, which lies exactly on the x-axis and shows only as a change in the axis's colour.
- **Legibility.** 14.5 px; 5.2 px. Twenty of 27 runs at the minimum.
- **Oddities.** The legend does the work the line cannot ("kinetic only (free flight, separate traps): exactly 0"). "time" has no unit. The left heading floats 40 units above its plot, raised to match the right panel's legend. 0.278 nats is unanchored (it is 40% of one fully shared bit). A stub of blue pokes above the end dot at t = 20, where the curve starts its next rise.
- **Verdict: adjust.** Lead with the entanglement panel and make it the wider one. Draw the zero series 3 px wide, lifted clear of the axis line by a pixel, and label it on the line. Add a faint line at 0.693 or a note giving the peak as a share of one bit. Label the axis "time (model units)".

### ladder
`question/regimes.md`, "The ladder at a glance"; `consciousness/theories.md`, "The requirements side by side".

- **For.** The seven regimes, what each adds, an example, and the theories that need it.
- **Five seconds.** No. It is a reference table of 272 words. Coloured numbers and a box at the foot are all that register.
- **Legibility.** 14.5 px; 5.2 px, at 349 px tall.
- **Oddities.** The two dividing lines, the main idea, are grey rules one pixel heavier than the row rules and are named only inside the sentences beneath them. Top-down order puts the boxed rungs, the seed question's own, last. The family key uses dots like status dots. The right-hand column is the site's reading (the caption says so; the figure does not). The page repeats the content as a table directly below.
- **Verdict: redraw as an HTML table.** Label each dividing line on the rule ("the classical line: nonlinearity", "the quantum line: a non-Gaussian ingredient"). Link rows to their sections. Mark the theories column "this site's reading". Derive from it a seven-disc strip to use as a locator across the site (see change 10).

### linear-limits
`physics/kinetic-and-linear.md`, "What linear systems cannot do"; `beyond/self-organization.md`; toy-models, m06.

- **For.** Two things a linear system cannot do, each shown beside the same system with one nonlinear term.
- **Five seconds.** Yes, because the panel headings carry the contrast ("one end state" against "two end states"; "amplitude set by the start" against "a rhythm of its own").
- **Legibility.** 14.5 px; 5.2 px; 45 of 60 runs at the minimum; 315 px tall on a phone.
- **Oddities.** The title ends "or keep time", and the lower-left panel shows a linear oscillator keeping perfect time. The page's wording is that it cannot "sustain a rhythm of its own". "time" has no unit. "Van der Pol oscillator" is unexplained in the figure (the page calls it "a nonlinear circuit model").
- **Verdict: adjust the title;** otherwise one of the strongest general-reader charts. Suggested: "A linear system cannot hold one of two states, or keep a rhythm of its own".

### microtubule-gap
`evidence/microtubules.md`, "The gap between the measurements and a conscious moment".

- **For.** Every measured or calculated time falls short of the 25 ms the theory needs.
- **Five seconds.** Partly. Blue marks to the left, one orange dot to the right.
- **Legibility.** 13.8 px; 5.0 px. The evidence-kind labels are the smallest text.
- **Oddities.**
  - "250 times" butts against the blue dot at 10⁻⁴ s with no gap, so it reads as that dot's value.
  - Only the most favourable gap is bracketed. The section heading is about "the measurements", and the page gives their gaps too: fluorescence "shorter by about 2.5 × 10⁷", electronic decoherence by 8 × 10⁸ to 2.5 × 10¹².
  - The target is one dot on the last row; no line carries it up through the others.
  - Colours disagree with `timescales` for the same quantities.
- **Verdict: adjust.** Draw a vertical line at 25 ms through all rows, labelled "what the theory needs". Bracket two gaps: "250 times short, on proponents' own calculation" and "25 million times short, nearest measurement". Give the evidence kind the weight of a label. Use the `timescales` colours.

### monogamy-random
`physics/entanglement.md`, "Monogamy"; `beyond/cosmic-entanglement.md`; toy-models, m11.

- **For.** As more parts share one state, each pair shares less.
- **Five seconds.** Yes. Its title is the best plain sentence on any model chart: "The more parts share entanglement, the less any two of them share".
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** "number of qubits in a random pure state"; nats in the right heading (anchored by the ln 2 line). No data at 7 and 9, joined across.
- **Verdict: fine.**

### parahydrogen
`evidence/imaging.md`, "Long-lived singlets and parahydrogen"; toy-models, m12.

- **For.** The singlet fraction of hydrogen against temperature, and the threshold above which the two spins are entangled.
- **Five seconds.** Yes. A curve falling through a labelled line.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The title, "Cold hydrogen is entangled; warm equilibrium hydrogen is not", and the note inside the figure state as fact what the page labels **Project inference** (see Defects). The y-axis starts at 0.2 and that baseline is drawn as an axis, so 0.25 looks like nearly nothing; the floor of 1/4 is unmarked. A 50-word note inside the figure repeats the caption. "rigid-rotor levels".
- **Verdict: adjust, and mark as technical.** Qualify the title; mark 1/4; move the note to the caption.

### pci
`evidence/anesthesia-brain.md`, "Perturbational complexity".

- **For.** The complexity index fell under two anesthetics and not under the one after which dreams were reported.
- **Five seconds.** Yes. A plain, accurate title, three rows, the outcome in words at the right.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** Awake and drugged are two steps of one blue, alike in the legend. The cutoff's label sits below the tick labels, 38 units under the foot of its line. The index is not glossed. The caption's strongest caveat ("the cutoff was set on data that include these volunteers") is in its last clause. This is the one chart with no table beside it.
- **Verdict: fine.** Label the cutoff at the top of its line. It is the model for an Evidence-part chart, and that part needs more of them.

### period-doubling
`physics/kinetic-and-linear.md`, "A pattern only nonlinear systems show"; `beyond/platonic-ingression.md`; toy-models, m08.

- **For.** Two different nonlinear maps share one number.
- **Five seconds.** Partly. The left panel is a famous picture; "one number" needs the right panel and some reading.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** Bare "4" and "8" above the plot after "every 2". The right panel is 176 units wide, with a two-row legend stacked above it. "Ratio of successive gaps" and "δ" are unexplained; Feigenbaum is named only in the alt text.
- **Verdict: adjust.** "every 4", "every 8"; label the line "Feigenbaum's constant, δ = 4.6692"; label the two curves at their left ends. The left panel is for every reader, the right for specialists: say so in the caption.

### regeneration
`physics/ephemerality.md`, "Entanglement can end before coherence does"; `synthesis/ephemeral-sentience.md`, "Regeneration"; toy-models, m05.

- **For.** The arithmetic of renewal: entangled for one lifetime, nothing until remade.
- **Five seconds.** Yes. The saw-tooth, the on-off bar beneath it and "half the time" work together.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The measure (concurrence) is not named on the figure. "lifetime" here is "death time" in the page's tables; a caption has to translate ("'lifetime' is the death time of the table"). The first segment of each pulse is a straight chord: the model emits 21 points per lifetime and the value falls from 0.667 to 0.499 in the first step, so each peak has a visible corner. The right-hand x-axis is logarithmic and does not say so. The on-off bar is separated from the plot by the tick labels and the axis title.
- **Verdict: adjust (small).** Its left panel, with "re-prepared", "none" and the bar, is a better hero than the hero.

### six-requirements
`synthesis/ephemeral-sentience.md`, "Six requirements"; `consciousness/quantum-mind.md`, "Shared challenges".

- **For.** What a version of the hypothesis must show, and how far the evidence goes.
- **Five seconds.** Partly. A column of mostly empty circles says "mostly unmet".
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The "in tension" bracket runs from E2 to E4 and so encloses E3, which is not part of the tension; only the footnote says "E2 and E4 pull against each other". The marks are in **Established** green. It is a table. The title names the topic.
- **Verdict: redraw as an HTML table,** rows linked to "E1, creation" and the rest, the tension shown as a connector with a head at each end. Title: "Of six requirements, none has been shown in neural tissue".

### six-ways
`beyond/index.md`, "Six ways consciousness could be fundamental".

- **For.** Six views ordered by how much each adds to physics.
- **Five seconds.** Partly. A wedge and six cards.
- **Legibility.** 13.8 px; 5.0 px. Body text is 11 units in cards 112 units wide.
- **Oddities.** The wedge draws a continuous quantity for a fact that has three levels (the brackets beneath it). Two or three words a line; "through" alone on one. The finding is in the subtitle. The page's caption says "The table gives the same content with fuller wording", and that table follows directly.
- **Verdict: redraw as HTML.** Three by two on a desktop, stacked on a phone, cards linked to the Beyond pages, a three-step bar in place of the wedge. Swap title and subtitle.

### solar-budget
`beyond/sun.md`, "The budget".

- **For.** Sunlight against every other flow of power at Earth's surface.
- **Five seconds.** Yes. Finding in the title, values on the marks, units in words.
- **Legibility.** 13.8 px; 5.0 px. The unit words are the smallest text.
- **Oddities.** Two dots at 47 TW (human activity and interior heat) look like a slip, though both are sourced. The caption says "The middle group is one author's estimates", and the human-activity row in the third group is the same author's. The basis words (computed, estimated, measured) exist only in tooltips that cannot open.
- **Verdict: fine.** The model for a general-reader chart. Enlarge the unit words; add basis sub-labels as `microtubule-gap` has.

### squeezing-bell
`physics/linear-equivalence.md`, "Bell's observation and the measurements that escape it"; toy-models, m10.

- **For.** A linear Hamiltonian makes unbounded entanglement that never violates a Bell inequality under position and momentum measurements.
- **Five seconds.** For a specialist, yes, and the title is a model of the form: "entanglement without limit, Bell violation never".
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** Four points joined by straight lines; the caption says so and the figure does not. "sign-binned quadrature measurements". Nats unanchored. No model named.
- **Verdict: fine; mark as technical.** Tint the band between 2 and 2.83 and label it in the page's terms (reached only by a measurement that is not Gaussian, such as parity), so the empty space carries the point.

### strange-loop
`consciousness/strange-loops.md`, "What a strange loop is".

- **For.** A loop through levels, and the same steps laid out as a chain.
- **Five seconds.** Yes.
- **Legibility.** 13.8 px; 5.0 px; 17 runs at 10.5 units.
- **Oddities.** Two paragraphs inside the figure repeat the caption. It is the only diagram to say "A diagram of the page, not data."
- **Verdict: fine.** Move the paragraphs out and use the space for larger labels.

### sudden-death
`physics/ephemerality.md`, "Entanglement can end before coherence does"; toy-models, m05.

- **For.** For some starting states entanglement ends at a finite time.
- **Five seconds.** Partly. Two curves stop at dots, two do not.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** "a" is never defined in the figure (the page: "a number a that sets the weight of both atoms being excited"). The a = 0 curve and its legend key use the darkest ramp step, 2.15:1 against the surface, below the 3:1 expected of a data mark. The a = 1 curve has the same sampling corner as `regeneration`. The quantity is named only in the subtitle. A 23-word note repeats the caption.
- **Verdict: adjust, and mark as technical.** Two colours, not four: "dies" and "never dies". Label the four curves at the line. Define a in the subtitle.

### thread
`synthesis/thread.md`, "The hypothesis stated".

- **For.** The hypothesis as three claims, each with its standing.
- **Five seconds.** Yes.
- **Legibility.** 13.8 px; 5.0 px.
- **Oddities.** The "Status" row departs from the labels in the table directly above it (see Defects). The orange dashed shield has no key. "S" is unlabelled.
- **Verdict: adjust (small).** Use the site's status words and the shared marks.

### timescales
`physics/ephemerality.md`, "Lifetimes beside the timescales of experience"; `synthesis/ephemeral-sentience.md`, "Why ephemerality is structural".

- **For.** How long quantum order lasts in warm matter, beside the timescales of experience. The most important evidence chart on the site.
- **Five seconds.** Partly. Four coloured groups and a wide spread. The comparison that matters, each lifetime against the window of experience, has to be made by carrying the bottom group up the page by eye.
- **Legibility.** 13.8 px; 5.0 px; 255 words; 324 px tall on a phone.
- **Oddities.**
  - Value labels sit right of the mark on some rows and left on others, so there is no column of values to scan.
  - The caption's central caveat, "none of these is a lifetime of entanglement", appears in the picture only as words in some row names.
  - A critic's upper bound ("Posner entanglement: calculated upper bound") sits under the green heading "Proposed by quantum theories of mind".
  - The unit words are the smallest text.
- **Verdict: adjust (high value).** Tint a vertical band over the span of the fourth group (0.1 ms to 3 s) through every row, labelled "the timescales of experience". Draw quantities that are not entanglement lifetimes as hollow marks and add that to the key. Set values in one right-aligned column. Enlarge the unit words.

### unfolding
`consciousness/function-or-substrate.md`, "The unfolding argument"; toy-models, m09.

- **For.** A network with a loop and the loop-free network that gives the same outputs.
- **Five seconds.** Yes. Drawn from the model's own edge lists.
- **Legibility.** 14.5 px; 5.2 px.
- **Oddities.** The unfolded network has no arrowheads, so "no loop" rests on reading left to right.
- **Verdict: fine.** Add a small "time" arrow under the steps.

### unity-argument
`consciousness/unity-argument.md`, "Testing the premises".

- **For.** The argument premise by premise, with each premise's status and the section that tests it.
- **Five seconds.** No: 272 words, 800 units tall. A chain with coloured dots is the gist.
- **Legibility.** 14.5 px; 5.2 px, at 379 px tall.
- **Oddities.** Premise cards are a quarter empty on the right because lines break early. The right-hand column, "Tested on the page under", names sections of this very page and cannot be clicked. The status dots use the hues that mean families two pages away. The four chips at the foot have uneven padding.
- **Verdict: redraw as HTML:** an ordered list with the site's status chips and real links to the sections. Title: "With one tacit step the unity argument is valid; three of its four premises are contested".

### wu-li-claims
`beyond/wu-li.md`, "What the book claims".

- **For.** Five claims of a 1979 book and where each stands.
- **Five seconds.** Yes, from the marks: one filled, one struck through, three half.
- **Legibility.** 14.5 px; 5.2 px; 244 words.
- **Oddities.** A third vocabulary of standing. The page has no text twin for this table (its Claims table has other rows), so on a phone this content exists only at 5 px.
- **Verdict: redraw as an HTML table.** The most urgent of the eight for phone readers. Title from the alt text: one claim confirmed, one closed, three open or not for physics to decide.

---

## For which reader

### As they stand

**Work for a general reader now, on a desktop (8):** `create-carry-dilute`, `strange-loop`, `unfolding`, `thread`, `constellation`, `solar-budget`, `wu-li-claims`, `pci`. Each has a plain title or a drawing that carries the point, and at most one unexplained term.

**Would work with a plainer headline and one "how to read this" line (15):** `hero`, `argument-map`, `four-families`, `ladder`, `six-ways`, `six-requirements`, `unity-argument`, `timescales`, `microtubule-gap`, `regeneration`, `linear-limits`, `kinetic-vs-coupled`, `beam-splitter`, `monogamy-random`, and the left panel of `period-doubling`.

**Specialist figures, to be marked as such (8):** `correlation-ladder`, `squeezing-bell`, `free-fermion-growth`, `gaussian-boundary`, `bell-correlations`, `sudden-death`, `dilution`, `parahydrogen`, and the right panel of `period-doubling`. A general reader should be told in one sentence what each shows and that the chart itself can be skipped.

On a phone the first list is empty, because no label can be read.

### What the captions do now

Captions are the natural place for layering, and they already half do it. Many end with a technical parenthesis: "(toy model m04; Rényi-2 entropy in nats, time in units of 1/J)". Three habits work against the general reader:

- **Captions that say where the figure came from and not what to see.** "The model's two sweeps." "The six inputs of the table, drawn." "The table above as a picture." "Part (c) of the model: the bookkeeping of renewal for the a = 1 pair."
- **Caveats at full weight.** The `timescales` caption opens with a plain sentence and then gives about a hundred words of qualification in the same voice. A general reader stops; an auditor wants exactly that text, findable.
- **No instructions.** Only `beyond/sun.md` tells the reader how to read a log scale: "on a scale where each step is a factor of ten". That clause is the pattern.

### A caption pattern for two levels at once

Four parts, always in this order, each with one job:

1. **Tag line** (small caps, muted): kind and level. Kind is one of three: "Computed · toy model m05", "Published values · table below", "Diagram of this page · no data". Level is one of three words, the same words the site uses for sections if it adopts depth markers: Overview, Explainer, Technical.
2. **Headline** (bold, body size, above the picture): the finding in one plain sentence. No symbols, no model numbers, at most 20 words. For most charts this is the present figure title.
3. **How to read it** (one sentence, under the picture): what the axes and marks are and which direction means more.
4. **Detail and checking** (folded, a `<details>` element like "In full" on the home page): set-up, measure and units, the caveats, the model and its JSON keys or the source, what the figure does not show.

A general reader takes parts 2 and 3 and moves on. An informed reader opens part 4. A specialist is told by the tag that a figure is for them. An auditor finds the same things in the same place on every figure.

Three worked examples, using only wording already on the pages (to be checked against them before use):

**`kinetic-vs-coupled`**
- *Computed · toy model m01 · Explainer*
- **Two particles that only move stay unentangled; join them with a spring and entanglement comes and goes.**
- How to read it: on the right, the flat line on the axis is free flight and the humps are the coupled pair; on the left, the same free particle spreads twentyfold while that line stays flat.
- Detail and checking: Gaussian states; entanglement entropy in nats (one bit is 0.693); coupling k x₁x₂; because the coupling is linear a classical ensemble follows the same covariances; values and keys in the table below.

**`timescales`**
- *Published values · table below · Explainer*
- **How long quantum order lasts depends on what carries it: published lifetimes near body temperature differ by more than twenty powers of ten.**
- How to read it: each row is one published time; further right is longer, and each labelled step is a thousand times the last; the shaded band is the range of the timescales of experience.
- Detail and checking: the present caption from "Spin relaxation times and nuclear singlet order measure spin order" onward.

**`correlation-ladder`**
- *Published thresholds · Technical*
- **Add noise to an entangled pair and its abilities go one at a time; being entangled is the last to go.**
- How to read it: the bar runs from all noise at the left to a pure entangled pair at the right; each band is named for the strongest thing the pair can still do.
- Detail and checking: Werner state; thresholds and sources as in the table above.

Two further devices for graduation:

- **A plain twin for each technical figure that carries a headline finding.** `gaussian-boundary` (finding 3) is the clear case; `correlation-ladder` could have one line of everyday gloss under each band.
- **A locator.** Beside each chart on `physics/create-carry-dilute.md`, a thumbnail of the three-panel diagram with one panel lit tells the reader which step the chart is evidence for. Site-wide, a seven-disc strip of the ladder with the rungs in play filled does the same. The overview picture then leads to the technical chart, which is graduated specificity made visible.

---

## Phones

### What a phone reader gets now

At 360 px a figure's title is 7.1 px and its labels 5.0 to 5.9 px; the hero's labels are 4.1 px. In `home-phone-01.png` the hero is a 126 px strip of orange teeth and the argument map a 288 px block of grey bars. In `content-phone-04.png` two figures in one screen convey their shapes and no words. The captions beneath them are readable at 13.5 px, and for a phone reader the captions are the figures.

Two neighbouring cases, worked out from the theme's breakpoints and not from a screenshot, so to be confirmed on a device. From 800 px of viewport the sidebar takes 248 px, so a tablet held upright (820 px) gives a figure about 508 px and labels about 7.4 px. A phone turned sideways gives 530 to 640 px and labels of 8 to 9 px. Turning the phone helps; it does not cure.

### The present remedy

`assets/js/ephemeral.js` makes each figure a button that opens a `<dialog>`. `_sass/custom/custom.scss` gives the image inside `min-width: 44rem`, with the comment "keeps a figure's text legible on a phone: scroll sideways instead of shrinking". Judged on a 390 px phone:

- **It cannot be found.** The cue is a hover tooltip ("Open this figure larger") and a zoom cursor. A touch screen shows neither.
- **It is not large.** 704 px is smaller than the desktop's 736. Labels come out at 9.7 to 10.7 px and the hero's at 8.1 px.
- **It splits the figure.** The window is 334 px of 704: 47%. In `timescales`, `solar-budget`, `microtubule-gap`, `beam-splitter` and `pci` the row labels are on the left and the marks on the right, so the reader sees names or values and never both. In `timescales` the labels end at 44% of the width and the plot begins there.
- **It pans in two directions** for `unity-argument` and `ladder`, which are taller than the dialog.
- **It drops the caption,** so the opened figure has lost its "how to read".
- **It needs the script.** Without it the image is inert.

It is a reasonable desktop zoom. As a phone remedy it turns unreadable into awkward.

### Better remedies that fit a static site

In order of value for effort:

**A. Put the message in HTML.** The headline above and the reading line below (the caption pattern) are readable at any width. The picture then has to show a shape, and most of these charts have a clear shape: a saw-tooth, a curve through a line, two zeros and four bars. This fixes the worst of the problem for all 31 figures at once.

**B. Make the eight text diagrams HTML.** `argument-map`, `four-families`, `gaussian-boundary`, `ladder`, `six-requirements`, `six-ways`, `unity-argument`, `wu-li-claims`. As cards and tables they reflow to one column, are read at body size, respect the reader's font setting, can be searched and translated, and can link to the sections they name. The wording is already data in the script.

**C. Give each remaining SVG a small-size layer.** A media query inside an SVG shown through `<img>` is evaluated against the image's own rendered width. The script can tag text as key or secondary and add one style block: below about 480 px, hide ticks, legends and secondary notes and show three to five key labels at 24 to 28 units (11 to 13 px at 360). No page markup changes and no second file. This is documented behaviour of SVG images, but I have not tested it on this site: try it on one figure in Safari, Chrome and Firefox before relying on it.

**D. Narrow variants for the charts that need every label read.** For `timescales`, `solar-budget`, `microtubule-gap` (row label above its track), the seven two-panel charts (panels stacked), `linear-limits` (four stacked) and the hero (8 lifetimes shown, not 24), have the script write `name.narrow.svg` on a 380-unit canvas with 13 to 14 unit type. Serve it with `<picture><source media="(max-width: 40rem)">` through a figure include, or let the existing script swap `src` with the wide file as fallback.

**E. Repair the zoom.** A visible "Enlarge" control under every figure. The caption inside the dialog. Open at fit-width and link to the SVG itself, where the browser's own pinch-zoom gives sharp text in both directions, in place of a fixed 704 px image in a 334 px window.

**F. Raise the base type** (change 5). It does not rescue the inline phone view; it does make the opened figure and the desktop comfortable.

---

## The hero figure

### As an emblem

It has real virtues. It is computed, calm, on palette, and it draws the word in the site's name: something that keeps ending. The amber on near-black ties to the mark in the header, a whole ring beside a broken one.

It fails as an emblem on four counts.

- **Its words cannot be read at any default size:** 8.5 px on a desktop, 4.1 px on a phone. An emblem that needs its labels and cannot show them is a texture.
- **It looks like a recording.** Forty-one spikes in three rows on a dark screen read as a heartbeat or a brain trace. On a site about consciousness that is the wrong first guess, and nothing corrects it: there is no title and no word on the vertical axis.
- **Its top row contradicts its name.** The densest, brightest row, where the eye starts, is labelled "entangled 100% of the time". The reader meets permanence before ephemerality.
- **It is a parameter sweep with no stated point.** Three renewal rates, no sentence saying which matters.

### As an explanation for a first-time visitor

A newcomer needs five things. The picture supplies none of them; the note beneath supplies most, in the smallest type on the page.

| Needed | Given |
|:--|:--|
| What is pulsing | Not in the picture. The note beneath says "entanglement between two qubits". |
| What height means | Nothing, in picture or note. |
| One cycle, named: made, fades, gone, made again | Forty-one unnamed pulses, each 39 units wide. The note has it in a clause: "dying under noise and being prepared again". |
| The point in plain words | In the note, last sentence, in the smallest and dimmest type on the page (13 px, `--es-text-3`): "brief episodes, remade again and again". |
| How much weight to put on it | The note says "The picture is model output, not decoration". The same data elsewhere is labelled "bookkeeping, not a mechanism" (`regeneration`), and the appendix says this part of the model "does bookkeeping, not physics". The hero claims a little more than its source. |

Two further points for the auditor. "Lifetime" is undefined, and it exists at all only because the model's starting state is one whose entanglement ends at a finite time; `sudden-death` shows two states for which it never does. And "entangled 100% of the time" is the most generous of the two measures the model reports: the mean concurrence for that row is 0.18 of a possible 1, for the middle row 0.09 (the values are in the table under "Regeneration" on `synthesis/ephemeral-sentience.md`).

### Proposed redraw

The better hero is already drawn: the left panel of `regeneration`, which shows three large cycles, the words "re-prepared" and "none", and a bar beneath that is filled while any entanglement remains.

1. **One main row showing six lifetimes (three cycles), renewed every two lifetimes.** Each pulse is then about 110 units across and its shape can be seen. Name the first cycle in plain words at 15 px or more as displayed: "made", "fades as its surroundings disturb it", "gone", "made again". One word on the vertical: "entangled", with "not" at the baseline.
2. **Under it, three on-off bars,** one per renewal rate, 24 lifetimes long: filled while entangled, empty while not. Labels in plain words: "remade at once: never without it", "remade after an equal wait: half the time", "remade after four such waits: a fifth of the time". Bars of dashes survive any size, read at 126 px on a phone, and echo the dashed ring of the site's mark. They are the emblem.
3. **Promote the sentence.** "If a mind needed entanglement, warm matter would let it have only this: brief episodes, remade again and again" becomes the hero's headline in the page's display serif, above the picture.
4. **Say what it is, in the words the site uses elsewhere:** "Arithmetic from toy model m05. Renewal is assumed perfect; this is not a measurement of any brain."
5. **Detail layer for the specialist:** mean concurrence for each rate beside the share of time, and "lifetime: the time at which this pair's entanglement reaches exactly zero".
6. **Draw it on the house canvas** (760 units, or a wide and a narrow file), with a minimum of 14 units for any text. Ask the model for denser samples near the start of each pulse so the peaks are curves.
7. **Optional:** a draw-on animation of one cycle in the SVG's own CSS, off under `prefers-reduced-motion`. Time is the natural way to show something ending.

Also worth doing: export a 1200 × 630 PNG of the new hero as the site's share image. `jekyll-seo-tag` is loaded and no image is set, so a shared link shows no picture.

---

## Ten changes

Most valuable first.

**1. Give every figure a two-level frame, and take the title out of the picture.**
A `figure.html` include fed by one data file (`_data/figures.yml`: kind, model or source, level, headline, how-to-read, detail, alt). It renders the tag line and headline above the image, the reading line below, and "Detail and checking" folded. In `make_figures.py`, `figure()` stops drawing title and subtitle and shifts the body up by the height of the title block (about 50 units), one edit that reaches 30 figures. Page-specific captions stay as an optional extra sentence. Gains: both reading levels on all 31 figures, the technical ones marked, the point readable on a phone, provenance uniform for the auditor, and alt text held in one place instead of 53.

**2. Redraw the hero** as specified above: one named cycle, three on-off bars, the plain sentence as headline, the "arithmetic, not measurement" line, 14-unit minimum type, a narrow variant.

**3. Rebuild the eight text diagrams as HTML components with links.**
Write `LADDER`, `FAMILIES`, `REQUIREMENTS`, `SIX_WAYS`, `UNITY_PREMISES`, `WU_LI_CLAIMS`, and the lists inside `fig_argument_map` and `fig_gaussian_boundary`, out to `_data/`. Render tables (`ladder`, `six-requirements`, `wu-li-claims`) and card grids (the rest) that stack below 40 rem. Every row or card links to the section or page it summarises; `unity-argument`'s right column becomes anchors. Start with `argument-map` (home page) and `wu-li-claims` (no text twin).

**4. Make the other 23 figures work at 360 px.**
A small-size layer in every SVG (remedy C); narrow variants for the dozen that need them (remedy D); a visible Enlarge control, the caption in the dialog, native zoom on the SVG, and no forced 704 px sideways scroll (remedy E).

**5. Raise the type floor and the contrast; cut nine sizes to four.**
In `Panel`, and to match in the charts built by hand: ticks and axis titles 11 to 12.5, labels and legends 11.5 to 13, headings 12.5 to 14; any remaining in-figure title 15 to 17. Nothing under 12 units. Use `INK_SECONDARY` for anything a reader must read, including unit words and evidence kinds; keep `INK_MUTED` for axis titles on the plain surface only. Never draw a data line in `RAMP[0]` (2.15:1). Add the overlap check I ran (text boxes against text, dots and lines) to the script, so a size change cannot introduce a collision unseen.

**6. One grammar of marks, so that hue never has to be decoded.**
- A coloured tab means a family, and families lose their numbered discs.
- A numbered disc means a rung, nothing else.
- A pill with a word means one of the site's five status labels, used wherever a figure states standing (`unity-argument`, `thread`).
- A level disc (filled, half, empty, struck) means evidence level, with one wording across `six-requirements`, `wu-li-claims` and `constellation`.
- In charts, the series in question is blue and its comparison is light ink, unless the groups are named in headings as in `timescales`. Sibling charts use the same colour for the same quantity (`microtubule-gap` follows `timescales`).

**7. Put the comparison on the chart.**
`timescales`: the band for the timescales of experience through every row, and hollow marks for quantities that are not entanglement lifetimes. `microtubule-gap`: the 25 ms line and both gaps. `bell-correlations` and `squeezing-bell`: tint the region no local model reaches. The two unanchored nats charts (`kinetic-vs-coupled`, `squeezing-bell`): the "one fully shared bit" reference, or the value as a share of it. `parahydrogen`: the 1/4 floor.

**8. Make every title a finding, and give the subtitle one job.**
Retitle the ten topic-titled diagrams and five charts, each from a sentence already on its page or in its figure. If a subtitle survives change 1, it says what is plotted and in what units, and nothing else. Proposals, to be checked against the pages before use:

| Figure | Title now | Proposed | Wording taken from |
|:--|:--|:--|:--|
| argument-map | The argument in one picture | Read strictly, the answer is no; read broadly, the choice is among three kinds of "more" | home page, findings 1 and 2 |
| ladder | A ladder of dynamical regimes | Seven regimes and two dividing lines; "kinetic and linear only" is the bottom two rungs | the figure's own footnote |
| four-families | Four families of answer, by what each adds | Each family adds an ingredient, and has to earn it against the one below | its subtitle |
| gaussian-boundary | Where entanglement has a classical model, and where it does not | Linear dynamics makes entanglement a classical model reproduces; what is distinctive lies outside | its subtitle and caption |
| six-requirements | Six requirements, and how far any candidate gets | Of six requirements, none has been shown in neural tissue | its legend and caption |
| six-ways | Six ways consciousness could be fundamental, by what each adds to physics | The more a view adds to the dynamics of matter, the more measurement can say about it | its subtitle |
| unity-argument | The unity argument, premise by premise | With one tacit step the unity argument is valid; three of its four premises are contested | its tacit-step note; home page, finding 4 |
| wu-li-claims | Five claims of 1979, and where each stands | Of five claims of 1979, one is confirmed, one is closed, and three are open or not for physics to decide | its alt text |
| thread | A thread held against chaos, in three claims | Three claims: one supported, one shown only in engineered systems, one speculative | the table above it |
| constellation | What a tie to a lasting store could do | A tie to a lasting store: one reading excluded, one untested, one true only of ordinary records | its caption |
| microtubule-gap | From the fastest motions to a conscious moment: the gap Orch OR has to close | Every measured, modeled or calculated time falls short of the 25 ms the theory needs | its caption |
| linear-limits | What a linear system cannot do: keep a bit, or keep time | A linear system cannot hold one of two states, or keep a rhythm of its own | `physics/kinetic-and-linear.md` |
| free-fermion-growth | Hopping alone carries entanglement between regions | Free hopping spreads entanglement between regions, not between particles | toy-models heading for m04; the page's two qualifications |
| parahydrogen | Cold hydrogen is entangled; warm equilibrium hydrogen is not | At equilibrium, hydrogen passes the entanglement threshold only below about 80 K (this site's reading) | `evidence/imaging.md` and its caption |
| bell-correlations | No local model follows the entangled pair between the angles where they agree | A local model can match the entangled pair at a few angles and nowhere between | its caption |

**9. Label at the line; name what is measured.**
Replace legends with labels at the ends of lines in the two-series charts; add a dash or a marker shape as a second cue. Name the measure where it is missing (`regeneration`: concurrence). Write "time (model units)". Say "logarithmic" on `regeneration`'s right-hand axis. Make the unit words (fs, ms, "1,000 TW") the larger line and the exponents the smaller. Use the y-axis title that `Panel.y_axis()` already supports on single-panel charts.

**10. Add a locator and a gallery.**
A seven-disc ladder strip and a three-panel thumbnail of `create-carry-dilute`, shown beside the figures they locate. An Explore page, "The argument in pictures": twelve figures in narrative order with their headlines only, as a general reader's fastest route through the site, followed by a provenance table for the auditor (figure, kind, model and keys or source, pages that use it). Give each figure an anchor so it can be cited. While there, give the five figureless part index pages one orienting picture each, reusing these.

---

## Defects noted in passing

Kept apart from the review, as asked. Figure text and captions are unreviewed additions, so most of these can be fixed in the coming pass; where a page's reviewed text is the source, that is said.

1. **A figure states a Project inference as fact.** `parahydrogen` is titled "Cold hydrogen is entangled; warm equilibrium hydrogen is not", and its inset says the spins "are entangled when the para (singlet) fraction is above 1/2". `evidence/imaging.md`, "Long-lived singlets and parahydrogen", says "the same threshold of one half applies to the para fraction (**Project inference**)". The page caption hedges; the picture does not.

2. **A caption contradicts its model.** `physics/create-carry-dilute.md`, caption of `beam-splitter`: "the two laser inputs are the brightest here and yield nothing". By `models/m02_beam_splitter.py` the six inputs carry 2.25, 1.49, 1.38, 1, 2 and 2 photons on average (laser and nothing; two laser beams; squeezed; one photon; one in each port; two in one port). The second laser input is dimmer than both two-photon inputs.

3. **A title contradicted by its own panel.** `linear-limits`: "What a linear system cannot do: keep a bit, or keep time". Its lower-left panel shows a linear oscillator keeping time. The reviewed wording on `physics/kinetic-and-linear.md` is "sustain a rhythm of its own". The phrase recurs at `explore/questions.md` line 44.

4. **Two figure titles on one page that read as a contradiction.** `physics/create-carry-dilute.md` shows "Motion without interaction never entangles" and, later, "Hopping alone carries entanglement between regions" over a curve that rises from zero. The page resolves it in prose ("Free dynamics does change entanglement here, with two qualifications."); the second figure should carry the qualification.

5. **"Broadly" and "loosely" name different readings.** `argument-map` and `ladder` have "Read broadly" for linear coupling (from `question/regimes.md` line 19: "read broadly it adds rung 1, linear coupling, where effects add"). `four-families` has "Read loosely" for motion with collisions (from `question/answers.md` line 19: "read loosely, it merges into the second, because collisions are already nonlinear"). Two near-synonyms, two outcomes, in the first three diagrams a reader meets. This comes from reviewed text and is reported, not fixed; the figures could name the rung beside each word.

6. **Status wording in a figure departs from the table above it.** `thread` gives H2 the status "Engineered systems only" and H1 "Supported, as physics". The table on `synthesis/thread.md` gives "**Established** in engineered systems; not shown in tissue" and "**Supported**, with disputes about scope".

7. **An ambiguous bracket.** `six-requirements`: "in tension" spans E2 to E4 and so includes E3.

8. **A label collides with a mark, and a bracket measures the wrong thing for its heading.** `microtubule-gap`: "250 times" touches the 10⁻⁴ s dot; the only gap drawn is from a calculation, under a heading about "the measurements".

9. **A critic's bound filed as a proposal.** `timescales` puts "Posner entanglement: calculated upper bound" under "Proposed by quantum theories of mind". The page table does the same (group "Proposed", basis "calculated", source Player and Hore).

10. **A term used in figures and not in the tables beside them.** `hero` and `regeneration` say "lifetime"; the tables say "death time". One caption translates; the others do not.

11. **Sampling corners.** In `regeneration`, `sudden-death` and `hero` the first segment of each decay is a chord between t = 0 and t = 0.05 (0.667 to 0.499 for the saw-tooth), so curves begin with a visible corner. Denser model output near t = 0 removes it without the figure inventing points.

12. **Smaller points.** `correlation-ladder`: the title's "Bell-nonlocal" labels no band in the main bar. `dilution`: the label says "none after layer 6", the alt text "from layer 7 on". `sudden-death`: "a" is undefined in the figure. `argument-map`: the last arrow's origin is ambiguous. `beyond/sun.md`: the caption's "The middle group is one author's estimates" omits that the human-activity row is the same author's. The script's comment "Every chart has a data table beside it" is not true of `pci`.

13. **Outside the figures, seen in a shot I was asked to open.** `content-phone-02.png`: the display equation under "Phase space and the Wigner function" on `physics/linear-equivalence.md` runs past the right edge of the 390 px page.
