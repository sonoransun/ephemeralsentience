# The depth brief: a plain-words layer and technical-detail marks

Shared brief for the presentation pass of 19 December 2026. It does for this pass what `SPINE.md` did for the pages: it fixes the rules so that many writers working in parallel produce one voice, and so that a reviewer or a script can check the result. Read all of it before touching a page.

## 1. What the pass is for

A critical review of the site (22 independent readers; their reports are in `research/review-2026-12-19/`) found the same thing from every side. Every page is written at one level, roughly that of an informed reader from another field, with specialist passages mixed in and unmarked. A general reader is lost within the opening paragraph of most pages. A specialist cannot see which sections carry the technical case. Each page opens with three summaries of itself, none of them plain.

The owner asked for graduated technical specificity per audience. This pass gives every page three depths, marked the same way everywhere:

| Depth | For | What it is | New text? |
|:--|:--|:--|:--|
| In plain words | any reader | A short box under the page title | Yes: this brief governs it |
| The argument | the informed reader | The page as it stands: opening paragraph, "In brief", the sections | No |
| Technical detail | the specialist | Sections that carry derivations, formal results, method or literature detail, each headed by a one-line gist | Only the gist line |

A fourth reader, the auditor, is served by what the site already has (status labels, claims tables, toy models) and by furniture a script generates from them.

**The risk this brief exists to control.** The plain box will be the first thing most readers see on a page and is the least reviewed text there. Compression drops conditions and hedges: a fluent hundred words can turn "entanglement made by linear dynamics from Gaussian starting states, and measured in positions and momenta" into "entanglement", or state the site's own inference as fact. One dropped condition overstates a verified claim for exactly the readers least able to notice. *A box may say less than its page. It may never say more, and never the same thing with a condition missing.*

## 2. What may change and what may not

1. **Existing lines stay exactly as they are, in their present order.** You add lines. You never edit, reflow, retype, reorder or delete an existing line, not even its trailing spaces. Use the Edit tool to insert text beside an anchor line; never rewrite a file.
2. **Only two kinds of addition are allowed on a content page:** one plain box under the title, and a gist line under the heading of a section marked as technical detail. Nothing else: no new sections, notes, links, figures or examples.
3. **Nothing is hidden, folded or moved.** The marks are labels. A reader at any depth can see every verified sentence.
4. **No new claims.** Every sentence you write restates something the same page already says. Nothing from another page, nothing from general knowledge, no scene-setting sentence without a source on the page.
5. **Do not mention this brief, the review, agents or the drafting process in a page.**

## 3. The plain box

### Where and how

Directly under the title, after the title's `{: .no_toc }` line if it has one, and before the page's opening paragraph. A blank line before and after.

```
# Title of the page
{: .no_toc }

> **In plain words**
>
> Three to five sentences in one paragraph.
{: .plain }

The page's existing opening paragraph ...
```

The label line is typed exactly as shown. The class line sits directly under the block.

### Shape: four moves, in order

1. **The question** the page takes up, in the reader's terms. About the world or the reader's question, never about the page.
2. **What it finds**, with the conditions the page attaches.
3. **The limit**: what the finding does not show, where it is disputed, or what remains open. This move is mandatory. It is how the plain level is kept from overclaiming.
4. **What follows** for the site's question (can matter that only moves, and whose effects only add up, give rise to consciousness, or does consciousness need what entanglement alone seems to offer?).

Moves may share a sentence. Where the page's own opening paragraph is already plain, the box may be two or three sentences and should spend them on moves 3 and 4.

### Size

Three to five sentences, 50 to 100 words, no sentence over 30 words, one paragraph.

### Source

Every sentence restates something this page says in its opening paragraph, its "In brief" list, its "Where this leaves the question" section or its claims table. Use a body section only when those four lack a plain handle. Start from the page's sentence, keep its verb and its conditions, and change only the words a general reader could not follow.

### Conditions travel

A condition attached to the source sentence goes with it: "from Gaussian starting states", "measured in position and momentum", "kept within a system", "in warm matter", "mostly", "on one measure", "in mice", "calculated, not measured", "not replicated", "with finitely many variables". It may be said more simply. It may not be dropped. If the conditions do not fit, restate fewer claims, each one whole.

### Strength travels

Never stronger than the source: the same verb or a weaker one (shows, supports, suggests, is consistent with, has been proposed, in that order), the same quantifier or a narrower one. An absolute word (exactly, every, never, cannot, all, always, no) may be used only if the source sentence has it. "So", "because" and "therefore" assert a step: use one only where the page makes the same step.

### Firmness travels as words

Look up the row of the claims table that the sentence restates and word the sentence by that row's label. Take the firmness from the claims table, never from the opening paragraph: many opening paragraphs state the site's own inferences without a hedge.

| The row restated is labeled | The sentence | Words to use |
|:--|:--|:--|
| Established | may state it flatly, with its conditions | none needed |
| Supported | states it and signals that issues remain | "the evidence points to", "as far as the evidence goes" |
| Contested | must say there is a dispute | "is disputed", "experts disagree", "the evidence is mixed", "has not been repeated" |
| Speculative | must say it is a proposal | "has been proposed", "a proposal with no direct evidence so far" |
| Project inference | must attribute it to the site | "on this site's reading", "on this site's reasoning", "this site argues" |
| examined, not endorsed | keeps the phrase | "examines and does not endorse" |
| a conditional | stays conditional | "if ..., it would ..." |
| an absence of evidence | stays an absence | "no study has shown", never "there is none" |

The five status labels themselves never appear in bold in new text: a script turns a bold label into a colored pill, and a pill in the box would look like a labeled, verified claim.

### Words

- **No codes at all:** K1 to K3, L1 to L4, E1 to E6, rung numbers, m01 to m12, family numbers.
- **Given words** need no gloss: entanglement, quantum, consciousness, experience, mind, brain, neuron, atom, molecule, photon, energy, measurement, evidence, theory, experiment, computer, and the name of the theory, proposal or book a page is about.
- **Every other term of art is swapped or bridged.** Use the swap list below. Where the technical word must appear, give the plain phrase first and then the word once, as a bridge: "ordinary starting states (physicists call them Gaussian)". At most two bridges a box.
- **Reuse the site's own plain wordings.** `research/review-2026-12-19/plain-language-harvest.md` lists, for 62 concepts, the best plain wording the site already uses and where; its closing section lists the house phrases. Prefer these to wording of your own.

The swap list. Each stand-in is the site's own wording.

| Technical | Write | Already on the site at |
|:--|:--|:--|
| kinetic | only moves; matter in motion | Home, hero |
| linear | effects only add up | Home, hero: "whose effects only add up" |
| kinetic and linear only, read strictly | nothing interacts; parts that never affect one another | Home, finding 1 |
| nonlinear | effects that do more than add up: thresholds, feedback | Glossary, Nonlinearity |
| classical | ordinary: each part has a definite state of its own. "Classical" may appear once, beside "ordinary" | Glossary, Classical correlation |
| Gaussian states | ordinary starting states (bridge: "physicists call them Gaussian") | `question/readings.md`, "In brief": "ordinary (Gaussian) states" |
| Gaussian measurements | measured in position and momentum | Home, finding 3 |
| has an exact classical model | a cloud of ordinary particles, plus a limit on what an observer may know, reproduces every prediction | `physics/linear-equivalence.md`, opening |
| entanglement, where it needs saying | a state of the whole that is not built from states of the parts | Home, hero |
| private entanglement | entanglement kept within a system, not shared with its surroundings | Home, finding 6 |
| decoherence | leaking into the surroundings | `physics/ephemerality.md`, "In brief" |
| function, substrate | what a system does, what it is made of | `question/index.md` |
| phenomenal consciousness | experience: there being something it is like | Glossary |
| the ephemeral sentience hypothesis | brief episodes, remade again and again; examined, not endorsed | Home, finding 6 |
| Project inference | on this site's reading | Ten pages |

### Numbers, names, images, links

- **Numbers.** None unless the number is the point; then at most two, each copied from the page with its unit in words. No symbols, exponents, unit abbreviations or "nats".
- **Names.** At most one person or one named pair, and only when the page is about that person's work.
- **Analogies and examples.** None of your own. An image may be used only if this page uses it, for the same point. An image illustrates a statement and never replaces one: delete it and the box must still say everything it said. Entanglement gets no everyday analogy: matched coins, gloves and envelopes are the site's picture of what entanglement is *not*.
- **Links and citations.** None in the box. A sourced box would look like a place where claims are made.

### Voice

Present tense, active. "This site" for the project, never "we" or "I". No questions after the first sentence, no "simply", "just" or "obviously", no quotation marks, no bold or italic, no semicolons, no em dash, American spelling. Calm and exact, as the pages are.

It must stand alone: the box will also be read by itself in a digest and in search results. No "this page shows", "as we saw", "below", "the last page".

## 4. Technical-detail marks and gists

### How

A section is marked by one inserted paragraph directly under its heading:

```
## Heading of the section

**Technical detail, in short:** One sentence, or two when the second is the limit.
{: .es-gist }

The section's existing text ...
```

The label is typed exactly as shown. A blank line before and after. Nothing is added to the heading line.

### Where a mark is allowed

Only under level-2 and level-3 headings of body sections that carry no attribute line of their own. Never under "In brief", "Contents", "Where this leaves the question", "Claims and their status", "Explore further" or anything beneath it; never under the first body section of a page; never under a level-3 heading inside a marked level-2 section.

### Trigger: the section's main business is one of

(a) a derivation or displayed equation outside a worked example; (b) a named theorem, criterion, inequality test, proof idea, simulation or complexity result, with its conditions; (c) a survey of positions within a specialist literature, three or more named sides, or an exchange of replies between papers; (d) how a measurement or calculation was done: preparations, statistics, parameters, tables of values or of model output; (e) formal apparatus (a taxonomy with codes, a formal definition) that the page's other sections do not depend on.

Judge by the section's main business, not by a passing mention. A section a general reader needs in order to follow the page is never marked, however hard it is.

### Safety: nothing may be lost by skipping

Everything the section contributes to the page's conclusions, results and limits alike, must also be stated outside it: in the opening paragraph, "In brief", "Where this leaves the question", the claims table, or an unmarked section. If a limit on a claim is stated only inside the section, the section is not marked. Record, for each mark, where the section's result is stated outside it.

Mark sparingly. Most pages will have between one and four marked sections; a page may have none; never more than half of a page's body sections.

### The gist

- One sentence, or two when the second is the limit. 40 words at most; aim for 25.
- It says what the section establishes, not what it discusses. Not "This section", not "looks at", "explores" or "covers".
- Prefer the section's own words where they are plain. All the rules of section 3 apply: source, conditions, strength, firmness, words, numbers, no links.
- If the section holds a caveat on what the gist asserts, the gist states it.

### The glossary's plain lines

The glossary's entries are what a reader sees when resting the pointer on a linked term, or tapping it. An entry that is specialist from its first clause gains one line in plain words above its existing text, which stays as it is:

```
### Gaussian state

**In plain words:** One sentence, 25 words at most.
{: .es-gloss }

The entry's existing text ...
```

The line names the thing; it does not open "A term for". It uses no other glossary term unless that term is a given word. It reuses the entry's own image where there is one. It says nothing the entry does not say, and the entry beneath governs. A new entry, for a word the site uses constantly and never defines, is built only from how the site's pages use the word, in the form of the existing entries, and ends by pointing to the page that treats it.

## 5. The trace

For every sentence of the box and every gist, record the exact words of the page that it restates: a verbatim quotation, copied character for character from one line of the page (it may be part of a sentence), the section it is in, and the status label that governs it (from the claims table; "none" where the claims table has no matching row). For every mark, record the trigger and where the section's result is stated outside it, with a quotation.

A script checks that every quotation occurs on the page. A second reader checks that each new sentence says no more than its quotations.

## 6. Mechanics that break the build

No vertical bar anywhere outside a table. No doubled opening brace, no brace followed by a percent sign. No dollar signs. Do not insert inside an existing blockquote, list or table, or between a block and its existing class line. After editing a page, run from the repository root:

```
python3 tools/check_docs.py --quiet-warnings
python3 tools/depth_register.py --page <path under docs/>
```

The first must report no error for your page. The second prints your box and gists as a reader of the register will see them.

## 7. What a second reader checks

1. For each new sentence, find the page's supporting words. Is every part of the sentence supported? Is anything stronger, broader or more certain than the page? Is a condition missing? Is the firmness that of the claims-table row?
2. Would a curious adult with no physics, neuroscience or philosophy follow every word? Any code, symbol or unglossed term?
3. For each mark: does the trigger hold? Is everything the section contributes stated outside it? Does the gist carry the caveats on what it asserts?
4. Does the box stand alone, and does its third move state a real limit?
5. Has any existing line changed?

Default to doubt. A box that is thinner but exact is better than a box that is vivid and slightly wrong.
