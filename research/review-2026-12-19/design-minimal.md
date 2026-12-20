# Graduated depth, minimal design: one box, one mark, nothing hidden

Design proposal 3 of 3, written from the "Minimal" angle: the least mechanism that delivers most of the value, and the integrity risks. Read-only. Nothing in the repository was changed, the site's tools were not run and the site was not built.

**Read.** In full: `docs/index.md`, `docs/explore/index.md`, `docs/physics/linear-equivalence.md`, `docs/consciousness/unity-argument.md`, `docs/evidence/microtubules.md`, `docs/_sass/custom/custom.scss`, `docs/assets/js/ephemeral.js`, `tools/check_docs.py`, `tools/reading_order.py`, `tools/claims_register.py`, `README.md`, the base screenshots. In part: the glossary (first 60 lines and all 69 headwords), `docs/appendix/status.md` (the presentation pass), `docs/physics/index.md`, the Verdict's claims table. I also read the layout prototype the workflow left at `/private/tmp/claude-501/s/359152056765/scratchpad/proto`, because it is a built version of a fuller scheme (plain opening, section gists, a fold switch), and three sibling reviews in the same folder as this file (general-reader persona, plain-language harvest, narrative) for what they say about this problem.

**Checked, not assumed.** Every Markdown pattern below was rendered with the site's own kramdown (2.4.0, GFM input), and the HTML shown is that output. The CSS was applied to a copy of the built `linear-equivalence` page and looked at on a 1440 px and a 390 px screen, with the site script and without it. Every quotation was matched by script against its source. The working files were temporary and have been removed; this report is the only file left.

**Three decisions for the owner**, flagged where they arise: the wording of the two labels; whether unreviewed plain text may sit above a verified opening paragraph (a fallback is given); and whether the plain text may be published before an independent reader has compared it with the pages.

---

## Concept

**Add, never fold.** A content page gains two things and loses nothing. Under its title it gains one box, headed *In plain words*: at most 100 words that restate the page's own conclusions, every sentence traceable to a sentence the page already has, closing with three fixed rows of links. On the sections written for specialists it gains a one-line mark that puts the words *Specialist detail* above the heading. Every verified sentence stays where it is, in its order, visible to every reader on every device. There is no mode, no switch, no folded block, no stored preference, and no new sentence anywhere in the body of a page. A script gathers all the boxes into one page, *The site in plain words*, which is the general reader's way through the whole site and a reviewer's way to read the entire new layer in one sitting.

The words a reader sees:

| Depth | Words on the page | Where | What is new |
|:--|:--|:--|:--|
| 1 | **In plain words** | The box under each page title; the page *The site in plain words* | New text, at most 100 words a page |
| 2 | **Main text** | Named only in the box's rows and in "How to read it". The text itself carries no mark: unmarked is the default | Nothing |
| 3 | **Specialist detail** | A gray eyebrow above the heading of a section | A label on existing text |
| not a depth | **Exact claims** | The box's third row, which points to "Claims and their status" | A link |

Three depths, not four. The specialist and the auditor read at the same depth and want different things from it: the specialist wants the formal statement, the auditor wants the label and the source. Both are already on the page, in the marked sections and the claims table. What is missing is a way to find them from the top, and that is a link, not a level.

On the wording, which is the first decision for the owner. The README and the layout prototype say "In plain terms". I prefer "In plain words": "terms" is itself the word for jargon, and the glossary already promises its definitions "in plain words". The prototype's "In detail" names the depth; "Specialist detail" also says who it is for, which is what a general reader needs to see above a heading. Either pair works. Choose once, because the first label is typed on every page.

Four rules that the rest follows from:

1. **Fail toward more.** If a script, a stylesheet, a writer or a checker fails, the reader sees more verified text, never less.
2. **One home for each thing.** Plain wording lives in the box and nowhere else. Firmness lives in the claims table and nowhere else. The box takes its hedges from the table, in words, and carries no label of its own.
3. **Depth has no color.** The five status labels and the callouts own the hues, and the accent is already the hue of one of the labels (see Defects, 7). Depth marks are gray or ink.
4. **Insert only.** Every change to a content page is a whole new line. No existing line is edited, moved or wrapped. That makes "nothing verified changed" a property a script can prove.

Levels are named for the text, not for the reader. The same person is a specialist on the physics pages and a general reader on the philosophy pages, so "what kind of reader are you?" has no stable answer, which is one reason a site-wide reader setting is the wrong tool.

What this design does not do, said plainly: it does not make the body of a page easier. A general reader gets the point of every page and a route through the site at their level. Below the box, `linear-equivalence.md` is exactly as hard as it is now.

---

## What each audience does

### (a) Curious general reader

**Home, first minute.** Reads the hero question, which already works. Directly under it, a box of five plain sentences gives the answer (draft under Site-level). One new button, "Read it in plain words", leads to *The site in plain words*: about a quarter of an hour, one short paragraph per page, each linked to its page. This reader need never meet the argument map or the seven findings.

**A content page, first minute** (arriving from a friend's link or a search). Title, then the box. On `linear-equivalence.md` that means reading "effects only add up" and "a cloud of points moving like ordinary particles" before meeting "Gaussian", which arrives once, in passing, as the word physicists use. The first row offers the rest of the site at the same depth. The second names two sections to try. Scrolling on, the words "Specialist detail" above a heading say that the section is not written for them. They can leave after half a minute with the idea in hand, which today they cannot.

### (b) Informed reader from another field

**Home.** Hero, the box in ten seconds, then the seven findings and "Ways in", as now.

**A content page.** The box primes the vocabulary, then the opening paragraph and "In brief" read as they do today. The marks do the real work for this reader: on `linear-equivalence.md` four of ten body sections are marked, and by rule the result of each marked section is already stated in the opening paragraph, "In brief" or the closing section, so skimming them loses detail and not conclusions. With an evening to spare they read everything. With ten minutes they take the short path in the second row.

### (c) Specialist

**Home.** "Ways in", which already has a line for physics, philosophy of mind and neuroscience.

**A content page.** Passes the box, which is plainly a box and plainly labeled. Reads the opening paragraph, unchanged. Finds the formal material by its marks, in the "On this page" rail on a wide screen or by the eyebrows when scrolling. The third row jumps to "Claims and their status" for the exact wording, label and basis of each claim. Honest account: this design adds nothing for the specialist to read. It saves them the digging, and that is all it claims.

### (d) Skeptical auditor

**Home.** "If you doubt the site", answered "Good.", already sends them to the methodology and status pages. The status page gains a section that names the plain-language layer as text written after review, says how it was checked, and says where every sentence of it can be read at once.

**A content page.** The third row says "This box adds none" and links to the claims table, so the box cannot be mistaken for a place where claims are made. To audit the layer itself: *The site in plain words* shows every box; `research/plain-words/` holds a sentence-by-sentence trace of each box to the sentence it restates; one command reruns the mechanical checks; a diff against the baseline shows insertions only.

---

## Components

Six. The first three are everything a content page gains. Sizes: about 3,000 new words across 31 pages (2 percent of the 142,900 words on those pages), about 120 to 150 one-line marks, one generated page, about 110 lines of Sass, 8 lines of script, one small tool.

### 1. The box, "In plain words"

**Purpose.** The page's conclusions for a reader with no training, in a form that cannot pass for a verified claim: boxed, labeled in its own text, set in the face the site uses for apparatus, colorless, and smaller than the opening paragraph it precedes.

**What a writer types**, directly under the title's `{: .no_toc }` line, with one blank line before and after:

```markdown
> **In plain words**
>
> Three to five sentences, at most 100 words, written to the rules below.
>
> - **Plain words** Every page, in order: [The site in plain words](../explore/in-plain-words.md#PART-PAGE).
> - **Main text** The short path: [SECTION](#ANCHOR), then [SECTION](#ANCHOR), then [Where this leaves the question](#where-this-leaves-the-question).
> - **Exact claims** With labels and sources: [Claims and their status](#claims-and-their-status). This box adds none.
> {: .es-depths }
{: .plain }
```

**What kramdown produces** (the real box for `linear-equivalence.md`; rendered with the site's version):

```html
<blockquote class="plain">
  <p><strong>In plain words</strong></p>

  <p>Physics in which effects only add up can make as much entanglement as anyone likes. Suppose it is made from ordinary starting states (physicists call them <a href="../appendix/glossary.md#gaussian-state">Gaussian</a>) and is measured in position and momentum. Then a cloud of points moving like ordinary particles, plus a limit on what an observer may know, reproduces every prediction about it. That does not prove that nothing quantum is there. On this site’s reading, it means that whatever else entanglement can do needs an added ingredient, such as a detector that counts single photons, and that alone is not enough.</p>

  <ul class="es-depths">
    <li><strong>Plain words</strong> Every page, in order: <a href="../explore/in-plain-words.md#physics-linear-equivalence">The site in plain words</a>.</li>
    <li><strong>Main text</strong> The short path: <a href="#a-classical-reconstruction">A classical reconstruction</a>, then <a href="#what-a-classical-model-does-not-settle">What a classical model does not settle</a>, then <a href="#where-this-leaves-the-question">Where this leaves the question</a>.</li>
    <li><strong>Exact claims</strong> With labels and sources: <a href="#claims-and-their-status">Claims and their status</a>. This box adds none.</li>
  </ul>
</blockquote>
```

**Why each choice.**

- *A blockquote with a class* is the site's existing callout idiom (`.example`, `.thread`, `.notice`), so writers already know it and no raw HTML enters a page. In a browser's reader view a blockquote is normally kept as an indented block, where a `div` flattens into ordinary paragraphs. (Not tested here; it is on the list of checks by eye.)
- *The label is typed in the Markdown*, not supplied by the stylesheet. The existing callouts take their labels from CSS (`content: "Worked example"`), which is fine for a worked example and wrong here: this label is the thing that tells a reader the text is a summary, so it must be present with styles off, in a reader view, in a search preview and when pasted elsewhere.
- *Above the opening paragraph, not below it.* On a phone the title and opening paragraph of `linear-equivalence.md` take up most of the first screen, and "Gaussian starting states" arrives in the second sentence. A summary placed after that is a summary for readers who have already left.
- *Not a standfirst.* The layout prototype sets its plain opening at 1.2em in heading ink and adds a rule so that the page's own opening "is set as text, not as a second standfirst". That gives the unreviewed text the typographic place of authority and takes it from the verified text. Here it is the other way round: the box is 1rem sans in a bordered card, and the opening paragraph keeps its 1.17em serif.

**How it looks.** A raised card on `--es-surface`, a 1px `--es-border`, a 3px left rule in `--es-ink` (white in the dark scheme, near-black in the light one), the callouts' `4px 10px 10px 4px` radius. The label is an eyebrow in `--es-text-2`. The text is the sans face at 1rem and 1.6 line height. A hairline separates the three rows, which are 0.8125rem with eyebrow lead words in `--es-text-3` in a 7.5rem column from the `sm` breakpoint up, stacked below it. No hue anywhere. On a 1440 px screen the box takes twelve lines. On a 390 px screen the title and the box fill most of the first screen, and the opening paragraph begins at its foot.

```scss
// 12. Depth: "In plain words" and "Specialist detail".
// Depth says how technical the telling is. It is drawn without color: status labels (6) and callouts (8)
// own the hues. Nothing here hides, folds or dims anything.

// The lede keeps its setting when the box sits between it and the title.
.main-content h1 + blockquote.plain + p {
  margin-top: 0;
  font-size: 1.17em;
  line-height: 1.56;
  color: var(--es-ink);
}

.main-content blockquote.plain {
  @include es-sans;

  max-width: none;
  padding: 1rem 1.35rem 1.05rem;
  margin: 0.6rem 0 1.75rem;
  font-size: 1rem;
  font-style: normal;
  line-height: 1.6;
  color: var(--es-text);
  background-color: var(--es-surface);
  border: 1px solid var(--es-border);
  border-left: 3px solid var(--es-ink);
  border-radius: 4px 10px 10px 4px;

  > p {
    max-width: $es-measure;
    margin: 0 0 0.7em;
  }

  // The label is typed in the Markdown, so it is there with styles off.
  > p:first-child {
    margin-bottom: 0.45rem;

    > strong {
      @include es-eyebrow;

      color: var(--es-text-2);
    }
  }

  > ul.es-depths {
    max-width: $es-measure;
    padding: 0.7rem 0 0;
    margin: 0.95rem 0 0;
    font-size: 0.8125rem;
    line-height: 1.5;
    color: var(--es-text-2);
    list-style: none;
    border-top: 1px solid var(--es-border);

    > li {
      position: relative;
      padding: 0.2rem 0;
      margin: 0;

      &::before {
        content: none; // the theme's bullet
      }

      // Not a grid, unlike .es-legend: each link in a row would become its own grid item.
      > strong:first-child {
        @include es-eyebrow;

        display: block;
        color: var(--es-text-3);
      }

      @include mq(sm) {
        padding-left: 7.5rem;

        > strong:first-child {
          position: absolute;
          top: 0.42rem;
          left: 0;
        }
      }
    }
  }
}
```

Two traps, both avoided in the sketch and confirmed in the render. First, the opening paragraph is styled by `h1 + p`, so inserting the box silently strips its larger type unless the first rule above is added; no checker would notice. Second, the status legend's two-column trick (`display: grid` on the list item) cannot be reused for the rows, because a grid item is made of every link in the row.

**Scripts off:** identical. **Scripts on:** nothing new; the one glossary link in the text gets the existing hover preview. **Styles off or reader view:** an indented block whose first line reads "In plain words". **Print:** printed in place; the existing `break-inside: avoid` on blockquotes covers it.

### 2. The three rows

**Purpose.** To name the three depths where the reader is standing, with a link for each, so that no one has to have read the home page first. The third row also states the box's standing in five words.

| Row | Fixed words | What varies | Serves |
|:--|:--|:--|:--|
| 1 | `**Plain words** Every page, in order:` | The anchor, which is the page's path with the slash turned into a hyphen (`physics-linear-equivalence`) | (a) |
| 2 | `**Main text** The short path:` | One or two unmarked sections chosen by rule, then always "Where this leaves the question" | (a), (b) |
| 3 | `**Exact claims** With labels and sources: [Claims and their status](#claims-and-their-status). This box adds none.` | Nothing | (c), (d) |

Rows 1 and 3 are boilerplate and are meant to be: a script can check them character for character. Row 2 is the only judgment, and its rule is under Writing rules. Every anchor in the rows is validated by the existing `check_docs.py`, which already resolves same-page and cross-page anchors.

### 3. The mark, "Specialist detail"

**Purpose.** To tell a reader, at the heading, what kind of telling follows. A label only.

**What a writer types:** one line under the heading.

```markdown
## Phase space and the Wigner function
{: .es-detail }
```

**What kramdown produces:**

```html
<h2 class="es-detail" id="phase-space-and-the-wigner-function">Phase space and the Wigner function</h2>
```

**How it looks.** The words SPECIALIST DETAIL as an eyebrow in `--es-text-3` on the line above the heading, the same device the home page uses for "PART II" above a card title. No pill, no fill, no glyph.

```scss
.main-content h2.es-detail,
.main-content h3.es-detail {
  &::before {
    @include es-eyebrow;

    display: block;
    margin-bottom: 0.4rem;
    color: var(--es-text-3);
    content: "Specialist detail";
  }

  // The theme's hover anchor spans the whole heading box; keep it on the title line.
  > .anchor-heading {
    top: auto;
    bottom: 0;
    height: 1.2em;
  }
}
```

Here the label does come from the stylesheet, and that is deliberate. It is a navigation aid, so its absence misleads no one, and keeping the words in one place means they can be changed in one line instead of in 130 places.

**Scripts off:** the eyebrow shows; the page's own Contents list is unmarked. **Scripts on:** an optional eight lines carry the mark into the Contents list and the "On this page" rail as a small gray "DETAIL" after the entry (component 6). **Styles off:** no mark; every word of the section is still there. **Print:** printed.

**What the mark never does:** hide, fold, dim, shrink, reorder or indent the section. The body under a marked heading is set exactly like the body under any other.

### 4. The page "The site in plain words"

**Purpose.** To turn 31 separate boxes into a level a reader can follow from start to finish, and to put the whole unreviewed layer on one page for whoever reviews it.

**How it is made.** `docs/explore/in-plain-words.md` is generated, never typed: a new `tools/plain_words.py` reads the box from each page in the order `tools/reading_order.py` already holds, in the way `claims_register.py` already imports that order. Each part opens with its existing question line (the `.es-part-question` paragraph of the part's index page, copied), then one entry per page:

```markdown
## Physics
{: #physics }

What can matter do when its parts only move, or only add, and what does entanglement change?
{: .es-part-question }

### When entanglement has a classical model
{: #physics-linear-equivalence .no_toc }

Physics in which effects only add up can make as much entanglement as anyone likes. Suppose it is made from ...

The page: [When entanglement has a classical model](../physics/linear-equivalence.md)
```

The explicit ids render as `<h3 id="physics-linear-equivalence" class="no_toc">` and are found by the checker's existing rule for ids in attribute lines, so row 1 of every box is a checked link. The page needs no styles of its own: headings, the existing part-question style and paragraphs. The page opens with a fixed paragraph: what it is, that the paragraphs were written after the pages were reviewed and add nothing to them, and that where a paragraph and its page differ the page governs, which is the wording the status page already uses for diagrams. A page with a status notice is listed by title with the word "provisional" and no summary.

```
python3 tools/plain_words.py build    # rewrite docs/explore/in-plain-words.md from the boxes
python3 tools/plain_words.py check    # exit 1 if that page is stale, a trace is missing, or a quoted source is not on its page
python3 tools/plain_words.py text     # print every box, page by page, for a reviewer
```

**Scripts off and on:** a static page.

It is one more file that can go stale, and that is why `check` exists. The house already keeps two generated things in step by script, the reference list and the Previous/Next lines.

### 5. The trace

**Purpose.** To make faithfulness checkable sentence by sentence, by someone who did not write the box.

One file per page under `research/plain-words/` (the repository's working record, not published), written by the same writer in the same sitting. One row per box sentence: the sentence, the words on the page it restates quoted exactly, where they are, and the claims-table row and label they fall under. A second table gives, for each marked section, the trigger and the place where its result is stated outside it. The file for `linear-equivalence.md` is written out in the next section. `plain_words.py check` confirms that every quoted string occurs on the page; a person confirms that the plain sentence says no more.

### 6. Eight lines of script (optional)

**Purpose.** To show the marks where readers navigate. Added to `ephemeral.js` and run before `rail`, so the rail's copy of the list inherits the class:

```js
// Depth marks: carry "Specialist detail" from a heading to its entry in the contents list.
function depthMarks(main) {
  var links = main.querySelectorAll("ul#markdown-toc a[href^='#']");
  for (var i = 0; i < links.length; i++) {
    var target = document.getElementById(decodeURIComponent(links[i].getAttribute("href").slice(1)));
    if (target && target.classList.contains("es-detail")) { links[i].classList.add("es-detail"); }
  }
}
```

```scss
ul#markdown-toc a.es-detail::after,
.es-rail a.es-detail::after {
  margin-left: 0.45em;
  font-size: 0.625rem;
  font-weight: 650;
  letter-spacing: 0.08em;
  color: var(--es-text-3);
  text-transform: uppercase;
  content: "detail";
}
```

It reads the page, stores nothing, and when it fails the lists are simply unmarked. That is the test any script-built aid should pass here: derived from what the Markdown says, no state, fails to nothing. It keeps true the sentence at the head of `ephemeral.js`: "Every page reads correctly without this script; it only decorates what the Markdown already says."

### What happens when a part fails

| Failure | What the reader gets |
|:--|:--|
| Script blocked or broken | Everything. Contents list and rail without "DETAIL" tags |
| Stylesheet missing, or a reader view | The box as an indented block starting "In plain words"; headings without eyebrows; every word |
| A writer forgets a mark | A specialist section looks like main text. Costs effort, hides nothing |
| A writer marks the wrong section | A label on a main section. The text is still there |
| The digest is stale | The check fails before publishing. If published anyway, a box and its copy differ and the page governs |
| The `h1 + blockquote.plain + p` rule is dropped | The opening paragraph loses its larger type. Cosmetic; caught by one screenshot |

---

## The page, annotated

### The skeleton, top to bottom

```
---
front matter                                   unchanged
---

# Title                                        unchanged
{: .no_toc }

> **In plain words**                           NEW  the box: label, one paragraph, three rows
> ...
{: .plain }

Opening paragraph                              unchanged, keeps its larger type (one new CSS rule)

> The thread so far ...                        unchanged
{: .thread }

## In brief                                    unchanged. These bullets are the verified gists
{: .no_toc }                                   that make section summaries unnecessary

## Contents                                    unchanged
{: .no_toc .text-delta }

## A body section                              unchanged; no mark means main text

## A body section                              unchanged
{: .es-detail }                                NEW  one line; the heading gains a gray eyebrow

## Where this leaves the question              unchanged; never marked; always ends the short path
## Claims and their status                     unchanged; never marked; row 3 of the box points here
## Explore further                             unchanged; never marked

---
Previous: ... · Next: ...                      unchanged
```

A page whose front matter has a `status:` line gets neither box nor marks. A summary of a page the site itself calls provisional would give that page more reach than its notice intends.

### Applied to `docs/physics/linear-equivalence.md`

The whole change is five insertions and no deletions: one block between line 9 and line 11, and one line after each of lines 37, 74, 95 and 105.

**Insertion 1, after line 9** (`{: .no_toc }`), before the opening paragraph:

```markdown
> **In plain words**
>
> Physics in which effects only add up can make as much entanglement as anyone likes. Suppose it is made from ordinary starting states (physicists call them [Gaussian](../appendix/glossary.md#gaussian-state)) and is measured in position and momentum. Then a cloud of points moving like ordinary particles, plus a limit on what an observer may know, reproduces every prediction about it. That does not prove that nothing quantum is there. On this site's reading, it means that whatever else entanglement can do needs an added ingredient, such as a detector that counts single photons, and that alone is not enough.
>
> - **Plain words** Every page, in order: [The site in plain words](../explore/in-plain-words.md#physics-linear-equivalence).
> - **Main text** The short path: [A classical reconstruction](#a-classical-reconstruction), then [What a classical model does not settle](#what-a-classical-model-does-not-settle), then [Where this leaves the question](#where-this-leaves-the-question).
> - **Exact claims** With labels and sources: [Claims and their status](#claims-and-their-status). This box adds none.
> {: .es-depths }
{: .plain }
```

Measured: 96 words, 5 sentences of 15, 19, 23, 9 and 30 words, one bridge term, no numbers, no citations, no status label.

**Insertions 2 to 5:** the line `{: .es-detail }` under four headings.

| Section (line) | Mark | Trigger | Where its result is stated outside it |
|:--|:--|:--|:--|
| The literal question (31) | none | | Sets the sense of "linear" that every later section uses |
| Phase space and the Wigner function (37) | **Specialist detail** | A displayed equation | "In brief", first bullet: "its quantum phase-space distribution moves exactly as a classical cloud of points would". Its caveat, that "classical-looking motion does not by itself make a state classical", is carried by the opening paragraph's conditions: "from Gaussian starting states, and measured in positions and momenta" |
| Gaussian states (47) | none | | Defines the page's central term and holds its central demonstration |
| A classical reconstruction (65) | none | | Short path: the main result at main level, with the figure of the boundary |
| Bell's observation and the measurements that escape it (74) | **Specialist detail** | A formal test is its business (CHSH values, displaced parity) | Opening paragraph: "measured in positions and momenta"; "In brief", fourth bullet: "a measurement such as photon counting"; claims rows 3 and 4, the second labeled Contested |
| Efficient simulation (95) | **Specialist detail** | A simulation and complexity result is its business | "In brief", second bullet: "is efficiently simulable"; closing section: "including its witnesses and its computational power" |
| The paradigm entangled ensembles (99) | none | | "In brief", third bullet; concrete experiments |
| The discrete parallel (105) | **Specialist detail** | Formal apparatus (stabilizer circuits, Knill's theorem) | Claims row 6. The section says of itself that "it is an analogy and not a statement about nonlinearity", so a reader who passes it loses no step |
| Routes out of the linear regime (111) | none | | "In brief", fourth bullet. A close call, left unmarked by the tie-break |
| What a classical model does not settle (121) | none | | Short path: the limits of the page's own claim. Never marked |

Four of ten body sections are marked. The layout prototype, marking the same page independently, also chose four and agreed on three: it marked "Routes out of the linear regime" and not the Bell section. Two careful markers, one disagreement in ten. That is the size of the judgment the rule leaves, and it is why the check on marks is a second person marking blind.

**The trace file**, `research/plain-words/physics-linear-equivalence.md`:

| # | Box sentence | Restates, word for word | Where | Claims row and label |
|--:|:--|:--|:--|:--|
| 1 | Physics in which effects only add up can make as much entanglement as anyone likes. | "Linear dynamics can make as much entanglement as anyone likes." | Opening paragraph | Row 2, Established ("however entangled") |
| 2, 3 | Suppose it is made from ordinary starting states (physicists call them Gaussian) and is measured in position and momentum. Then a cloud of points moving like ordinary particles, plus a limit on what an observer may know, reproduces every prediction about it. | "Entanglement made that way from Gaussian starting states, and measured in positions and momenta, has an exact classical model" and "a cloud of points moving like ordinary particles, plus a limit on what an observer may know, reproduces every prediction about it" | Opening paragraph | Row 2, Established: "Gaussian quantum mechanics has a local classical model and is efficiently simulable, however entangled" |
| 4 | That does not prove that nothing quantum is there. | "A matching classical model does not prove that nothing quantum is there" | "In brief", fifth bullet; also "What a classical model does not settle", first sentence | A limit on row 2; no row of its own |
| 5 | On this site's reading, it means that whatever else entanglement can do needs an added ingredient, such as a detector that counts single photons, and that alone is not enough. | "Anything entanglement does beyond what a classical ensemble can do requires a non-Gaussian state, measurement or interaction, which is necessary but not sufficient" | Claims table, row 8; the example is "a measurement such as photon counting", "In brief", fourth bullet | Row 8, **Project inference**, so the sentence opens "On this site's reading" |

Three things in this trace are worth noticing. Both conditions on the central claim (the starting states and the measurements) survive. The qualifier "necessary but not sufficient" survives as "and that alone is not enough". And the box is more carefully hedged than the opening paragraph beneath it, which states row 8's claim with no sign that it is the site's own reasoning (see Defects, 1). The rule that produces this is simple: take firmness from the claims table, never from the summary above it.

---

## Site-level

### Home page (`docs/index.md`; framing text, so it can be revised)

1. **One box under the hero's two paragraphs**, the same component, summing up the site. A draft built by the same rules, 93 words, each sentence traced to a finding and to the Verdict's claims table:

   ```markdown
   > **In plain words**
   >
   > Parts that never affect one another create nothing between them, and on this site's reading no theory of consciousness reviewed here finds anything in that to work with. The ordinary picture of the brain, parts that switch and feed back on one another in loops, has the evidence, though the evidence does not show that it is enough. On this site's reasoning, entanglement alone would not be enough either. Entanglement kept within a system is mostly short-lived in warm matter, and no study has demonstrated it in brain tissue. The question is open.
   >
   > - **Plain words** Every page, in order: [The site in plain words](explore/in-plain-words.md).
   > - **Main text** Start with [The question](question/index.md), or pick a line under [Ways in](#ways-in).
   > - **Exact claims** Each page ends its argument with a table of them; the site's own are on the [Verdict](synthesis/verdict.md#claims-and-their-status). This box adds none.
   > {: .es-depths }
   {: .plain }
   ```

   The first sentence is split by label because its source is: the Verdict's first row reads "**Established** for the physics; **Project inference** across theories". The home page's own headline for the same finding drops that split: "from that nothing arises".

2. **One button** in the hero's action row: `[Read it in plain words](explore/in-plain-words.md)`, second in the row and not the primary one. The digest is the least-reviewed text on the site; it should not be the front door until it has been reviewed.

3. **"How to read it" gains the depths, above the labels, and says in so many words that they are different things.** Use the existing `.es-paths` list, which is colorless, and keep the colored `.es-legend` for the labels alone:

   ```markdown
   Every content page can be read at three depths. Nothing is hidden at any of them; the marks only say what kind of telling to expect.

   In plain words
   : The box under the title: the page in a few sentences. All of them, in order, are on [The site in plain words](explore/in-plain-words.md).

   Main text
   : The opening paragraph, "In brief", and every section with no mark above its heading.

   Specialist detail
   : Sections with those words above the heading: the equations, the formal results, the disputes within a field.
   {: .es-paths }

   How plainly a thing is told says nothing about how firm it is. Firmness is the business of the five labels below, and every labeled claim on a page is in its table "Claims and their status".
   ```

   The sentence now standing there, "Each content page opens with its conclusions and ends with a table of its main claims.", has to change in any case (see Defects, 4).

4. **"Ways in" gains a first line:** "If you are new to all of it", pointing to *The site in plain words* and then to the box and short path on any page that interests the reader.

5. **The seven findings** are the home page's own three depths (bold line, paragraph, "In full"), and the first two should pass the box rules. Two findings do not: the paragraph under finding 3 uses "a classical model" with no gloss, and the bold line of finding 4 leans on "what counts as the same computation". The page says of the fold, "The full statements carry the qualifications". That is the one place the site already folds qualifiers away, and the rule to apply is the one this design uses everywhere: the visible form must be true as it stands; a fold may add, never rescue.

### Part index pages

One sentence under "Pages in this part", and nothing else:

> Each page below opens with a few sentences in plain words; this part's, read in a row, are on [The site in plain words](../explore/in-plain-words.md#physics).

No box on part pages. Their question lines ("What can matter do when its parts only move, or only add, and what does entanglement change?") are already the plainest text on the site, and the digest reuses them as its section openings, so no new text is needed.

### Explore (`docs/explore/index.md`)

A first group under "Reading paths", in the existing `.es-paths` form:

```markdown
### By how much detail you want
{: .no_toc }

Plain words
: [The site in plain words](in-plain-words.md): every page in a few sentences, in reading order, about a quarter of an hour.

Main text
: The paths below. On any page: the box, the opening paragraph and "In brief", then the sections with no mark.

Specialist detail
: The sections marked so on each page, the worked examples, and the [toy models](../appendix/toy-models.md).

Exact claims
: The table "Claims and their status" on each page; every row, by page or by label, with `python3 tools/claims_register.py`.
{: .es-paths }
```

"Check it yourself" gains a fifth route: the plain-language layer was written after review; all of it is on one page; each sentence is traced in `research/plain-words/`; `python3 tools/plain_words.py check` reruns the mechanical checks. The digest becomes the first card of the Explore part.

### Glossary (`docs/appendix/glossary.md`)

The box rules push technical words out of the plain level and send the reader to the glossary for the one or two that remain, so the glossary has to hold up its end. Three changes, all additions:

1. **A "Start with these" sentence under the title**, linking the ten or so entries a newcomer needs first (linear, nonlinearity, interaction, entanglement, coherence, decoherence, Gaussian state, substrate, phenomenal consciousness, and the new entry for classical).
2. **The missing basics as new entries.** "Qubit" is used on 19 pages outside the appendix and has no headword; "nats" on 11, defined only inside the entry for entanglement entropy; "classical" has only "Classical correlation". The sibling reviews list the rest: superposition in its two senses, degrees of freedom, Hamiltonian, Bell test, pure state, spin, collapse, witness. Each new entry opens with one sentence that passes the box rules and is built from a sentence the site already has. For "classical" the material is in the glossary itself: "the parts each have definite states, and we just do not know which combination was chosen". For "nat": "a nat is the natural-log unit of information; one bit is 0.693 nats" (`physics/create-carry-dilute.md`, "Motion alone never entangles").
3. **One pointer** to "How to read it" for the site's own devices (the five labels, the three depths).

The 69 existing entries are not touched and get no depth marks. The "Start with these" sentence is the whole of the depth signal in the glossary.

### The record, and the ripple

- `docs/appendix/status.md`: a section in the form of "The presentation pass" (what was left unchanged; what is new; how to read it; what would close it), and `docs/appendix/methodology.md` a matching step. Without this the site's account of its own review would be out of date on the day the boxes go live.
- `tools/check_docs.py`: the new checks; `explore/in-plain-words.md` added to the pages exempt from the content skeleton.
- `tools/reading_order.py`: the new page in `ORDER` and `NAV`.
- `README.md`: page count, tool list, a line under Status.

---

## Writing rules

Each rule says who checks it: **S** a script, **R** the reviewer.

### The box paragraph

1. **Size.** Three to five sentences, at most 100 words, no sentence over 30 words, one paragraph. (S)
2. **Source.** Every sentence restates something this page says in its opening paragraph, "In brief", "Where this leaves the question" or its claims table. Start from the page's sentence, keep its verb and its conditions, and change only the words on the swap list. Nothing from another page, nothing from general knowledge, and no scene-setting sentence without a source. (R, with the trace)
3. **Conditions travel.** A condition attached to the source sentence goes with it: "from ...", "measured in ...", "kept within a system", "in warm matter", "mostly", "on one measure", "in mice", "calculated, not measured", "not replicated". It may be said more simply. It may not be dropped. If the conditions do not fit in 100 words, restate fewer claims, each one whole. *A box may say less than its page. It may never say more, and never the same thing with a condition missing.* (R)
4. **Firmness travels as words.** Look up the claims-table row the sentence restates and word it by that row's label. A row with two labels is worded part by part. Never use a verb stronger than the source's: shows, supports, suggests, is consistent with, has been proposed, in that order. (S for the phrase, R for the sense)

   | Label of the row restated | The box sentence |
   |:--|:--|
   | Established | May state it flatly |
   | Supported | States it, keeping any qualifier in the row; no "proves", "always" or "never" |
   | Contested | Must say there is a dispute: "is disputed", "experts disagree", "the evidence is mixed", "has not been repeated" |
   | Speculative | "has been proposed", "a proposal without direct evidence", and for the hypothesis the site is named for, "examined, not endorsed" |
   | Project inference | Must contain one of: "on this site's reading", "on this site's reasoning", "this site argues" |

5. **No labels.** The five bold status labels never appear in a box. The script turns any bold label into a colored pill, and a pill in the box would look like a labeled, verified claim. (S)
6. **It stands alone.** The paragraph will be read by itself on the digest page and in search results, so it must be true with no page under it. No "this page shows", "as we saw", "below", "the last page". (R; S for the phrases)
7. **Words.** No codes at all (K1 to K3, L1 to L4, E1 to E6, rung numbers, m01 to m12). The brief carries two lists. The *given words* need no gloss: entanglement, quantum, consciousness, experience, brain, neuron, atom, molecule, photon, energy, measurement, evidence, theory, and the name of the theory or proposal a page is about. The *bridge list* holds every other term of art: the left column of the swap list, the specialist headwords of the glossary, and words such as Hamiltonian, quadrature, CHSH, nats, qubit, unitary and stabilizer. A word on the bridge list appears only as a bridge: the plain phrase first, then "(physicists call this X)" or the equivalent, linked to the glossary. At most two bridges a box. (S)
8. **Numbers.** None unless the number is the point; then at most two, each copied with its unit from the page's "In brief" or claims table. In words only where the page itself uses words. (S: every numeral in the box must occur on the page)
9. **Analogies and examples.** None of the writer's own. An analogy may be used only if this page uses it, for the same point, and the trace quotes it. Never explain entanglement with a matched pair (gloves, coins, envelopes): the site uses that picture for what entanglement is not. (R)
10. **Links.** At most two, both to the glossary. No citations and no links to toy models: a sourced box would look like a place where claims are made. (S)
11. **Voice.** Present tense, active, no questions, no "we", no "simply" or "obviously", no semicolons, no quotation marks, no bold or italic, American spelling, no em dash. (S)

**The swap list.** Fixed, so that 36 writers produce one voice. Each stand-in is the site's own wording.

| Technical | Write | Already on the site at |
|:--|:--|:--|
| linear | effects only add up | Home, hero: "whose effects only add up" |
| kinetic and linear only, read strictly | nothing interacts; parts that never affect one another | Home, finding 1: "nothing interacts" |
| nonlinear | parts that switch; thresholds; feedback | Glossary, Nonlinearity: "Thresholds, saturation and collisions are examples." |
| classical | ordinary, not quantum: each part has a definite state of its own | Glossary, Classical correlation |
| Gaussian | ordinary (as a bridge: "physicists call them Gaussian") | `question/readings.md`, "In brief": "ordinary (Gaussian) states" |
| entanglement, where it needs saying | a state of the whole that is not built from states of the parts | Home, hero |
| decoherence | leaking into the surroundings | `physics/ephemerality.md`, "In brief": "leaking of a system's quantum coherence into entanglement with its environment" |
| function, substrate | what a system does, what it is made of | `question/index.md`: "what a system does or what it is made of" |
| Project inference | on this site's reading | Ten pages |

### Why the rules are this strict: an exhibit

The layout prototype carries a sample opening for this same page. It was written to test layout, not as final text, so this is no criticism of it. Read as a first draft by a capable writer with no trace to answer to, it shows what 100 fluent words do to a careful page:

| The sample says | The page says | What went wrong |
|:--|:--|:--|
| "Entanglement is often described as the one thing that ordinary matter in motion could never imitate." | Nothing. The page makes no claim about how entanglement is described | A new claim with no source sentence (rule 2) |
| "When it is made by the gentlest kind of dynamics, in which effects only add up, and is then measured in the ordinary way" | "from Gaussian starting states, and measured in positions and momenta" | The starting-state condition is gone (rule 3). The word "gentlest" is invented and reads linear as weak; the page's linear pair holds 199.6 nats at r = 100 (rule 2) |
| "an unusual state, an unusual measurement or a stronger interaction" | "a higher-order interaction"; "one nonlinearity of order three or more, even on a single mode" | Order has become strength, which is a different physical claim (rule 2) |
| "So whatever is special about entanglement has to come from something more" | The claims table labels this **Project inference** | The site's own reasoning stated as fact (rule 4) |

Four faults in five sentences, three of them changes to the physics. My own first draft of the home-page box had one of the same kind: "in warm matter it is mostly short-lived", with "it" standing for entanglement in general. The home page's sixth finding says "Entanglement kept within a system, rather than shared with its surroundings, is mostly short-lived in warm matter", and the site's point elsewhere is that the shared kind is common. The fault lies in the form, not in any one writer. Compression drops conditions, and a rule that names the conditions to keep, with a trace that shows them kept, is the only defense that scales to 31 pages.

### The second row (the short path)

12. One or two sections, in page order, then always "Where this leaves the question". Each must be unmarked. (S)
13. Choose first the section that gives the page's main result at main level, preferring the one with the page's main figure or worked example. Choose second the section where the page states the limits of its own main claim or the strongest case against it, if it has one ("What a classical model does not settle"; "Assessment" on the unity page; "The critics' case" on the microtubule page). A short path that skips the limits is not allowed. (R)

### The marks

14. **Where.** Only on level-2 and level-3 headings of body sections. Never on the four required sections, on "Explore further" or anything under it, on a short-path section, or on a level-3 heading under a marked level-2 heading. (S)
15. **Trigger.** At least one, judged by the section's main business and not by a passing mention: (a) a displayed equation outside a worked example; (b) a named theorem, criterion, inequality test, proof idea, simulation or complexity result; (c) a survey of positions within a specialist literature, three or more named sides; (d) how a measurement or calculation was done (preparations, statistics, parameters). (R)
16. **Safety.** Everything the section contributes to the page's conclusions, results and limits alike, must also be stated in the opening paragraph, "In brief", "Where this leaves the question" or the claims table. The writer records where, with a quotation, in the trace. If a limit on a claim is stated only inside the section, the section is not marked. This is the rule that keeps a caveat from being parted from its claim. (S for the quotation, R for the sense)
17. **Dependency.** A later unmarked section may rely on a term this section introduces only if the term has a glossary entry. (R)
18. **When in doubt, no mark.** A missing mark costs a reader effort. A wrong mark tells a reader they can pass something they needed. (R)
19. **No gists.** No sentence is added under a marked heading. The result is already in "In brief", and rule 16 guarantees it.

### Text outside content pages

The home-page box follows rules 1 to 11, with the seven findings and the Verdict's claims table as its source. A new glossary entry opens with one sentence under rules 6 to 9 and 11, traced to a defining sentence on a content page. Framing sentences that assert nothing about the world (the rows, the legend, the pointers on part pages) need no trace.

---

## Checks

### By script

| # | Check | Fails when |
|--:|:--|:--|
| 1 | **Insert only.** Compare each content page with the baseline copy | Any baseline line is missing, changed or out of order; or an inserted line is anything other than one `.plain` block directly under the title, or `{: .es-detail }` directly under a `##` or `###` heading |
| 2 | **No new sourcing.** Scan the inserted lines | A `references.md#` or `toy-models.md#` link, or a bold status label, appears |
| 3 | **Box shape** | The label line is not exactly `> **In plain words**`; more than one paragraph; outside 3 to 5 sentences; over 100 words; a sentence over 30; a semicolon, em dash, quotation mark, bold or italic; more than two links, or a link not to the glossary |
| 4 | **Vocabulary** | A code token appears; a word from the bridge list appears outside a glossary link; a banned phrase appears ("this page", "as we saw", "below") |
| 5 | **Numbers** | A numeral in the box does not occur in the page's "In brief" or claims table; more than two numerals |
| 6 | **Rows** | The three rows are not in the fixed form; row 1's anchor is not the page's path; row 2 names a marked section, is out of page order, or does not end at `#where-this-leaves-the-question` |
| 7 | **Marks** | A mark is on a heading rule 14 forbids. Warn when more than half of a page's body sections are marked |
| 8 | **Anchors** | Any link does not resolve. `check_docs.py` does this today |
| 9 | **Coverage** | A skeleton page without `status:` has no box, or a page with `status:` has one |
| 10 | **Trace** | A box sentence has no row; a quoted source string does not occur on the page with links and emphasis stripped; a marked section has no "stated outside it" quotation, or the quotation is not in an unmarked summary layer |
| 11 | **Firmness words** | The trace names Contested, Speculative or Project inference for a sentence and the sentence has none of that label's phrases |
| 12 | **Digest** | Regenerating `explore/in-plain-words.md` in memory gives something different from the file |

Checks 1 and 2 are what make the promise "nothing verified changed" provable. The workflow already has the comparison (`invariants.py` in its scratchpad reports altered baseline lines, added citations, added labels and new numbers); it should go into `tools/` so the owner can rerun it. The layout prototype's `check_docs.py` already has most of 3, 5, 7 and 9. Checks 10 to 12 belong in `tools/plain_words.py`.

Scripts cannot check whether a sentence is faithful. They check that the writer has said what it is faithful to.

### By a reader who did not write the box

For each sentence, with the trace open, three questions:

1. **More?** Does the sentence assert anything its quoted source does not?
2. **Less?** Is any condition or hedge in the source missing from it?
3. **Alone?** Read with no page under it, is it still true?

Then, for the box as a whole, the hurried-reader test: write down what someone would tell a friend after reading only this box, and find each part of that in the claims table. Anything not found is an overclaim, however faithful each sentence looked.

For the marks, the reviewer marks the page without seeing the writer's marks. Where they differ, the section is left unmarked.

Once all boxes exist, one person reads *The site in plain words* from top to bottom, looking for three things: two boxes that contradict each other, a swap word used in two senses, and any box firmer than the Verdict.

### By eye

The pilot pages at 1440 px and 390 px; with scripts off; in a browser's reader view (the first line of the box must read "In plain words"); printed; in the light scheme. The opening paragraph must still be set larger than the body.

### Order of work

1. Freeze the two labels and the swap list. The label is typed on 31 pages, so it cannot change cheaply afterwards.
2. Pilot three pages, one of each kind: `physics/linear-equivalence.md`, `consciousness/unity-argument.md`, `evidence/microtubules.md`. Review them fully. Revise the brief once.
3. Fan out. Each writer returns a page diff and a trace file, and nothing else.
4. Review every box. Then the cross-read.
5. Write the status and methodology entries from what was actually done.

The brief speaks of 36 content pages. By the site's own count, "Thirty-two pages end with a claims table" (`appendix/status.md`), and one of those, `evidence/isotopes-and-spins.md`, opens with a status notice, so 31 pages take a box under this design. The writers' brief should list the pages by path so that nobody has to infer the set.

---

## Risks and what not to build

### Risks of this design

| Risk | How it would show | Guard |
|:--|:--|:--|
| **The box is the most-read text on the page and the least reviewed.** A 100-word restatement drops a condition or a hedge | The exhibit above; the first screen of every page on a phone is now unreviewed text | Rules 2 to 4, the trace, the three questions, the cross-read. The marks add no prose and can ship without review. The boxes should not: **if the independent read cannot be done, publish the marks and hold the boxes** |
| A mark is read as "optional" and a reader misses a limit on a claim | A section holding the only statement of a caveat gets marked | Rule 16, checked by quotation; nothing is ever hidden, so the cost is bounded by what a reader chooses to skip |
| Marks drift between writers | One in ten sections marked differently by two careful markers, as on this page | Blind second marking; ties go to no mark |
| The opening paragraph silently loses its type | `h1 + p` no longer matches | The one new CSS rule; a screenshot check |
| The digest goes stale | A box is edited and the digest is not rebuilt | Check 12, run with the other checks before publishing |
| Five blocks stand before the body (box, opening, thread note, "In brief", Contents) | On a phone the body starts about two thirds of a screen lower than it does now | Accepted. It is the price of inserting and never rewriting. The reader the box is for gets it on the first screen |
| The plain level stops at the box | A general reader who goes past it meets the page as it is | Said plainly here and in the first row of every box; the digest is their through-route |
| The box is more hedged than the opening paragraph below it | "On this site's reading" in the box, the same claim stated flat beneath | Correct as it stands; the fix belongs to the opening paragraphs, in a reviewed pass (Defects, 1) |

**A fallback, if the owner will not put unreviewed prose above a verified opening:** keep everything else and replace the box on each page with one line under the title, a link reading "In plain words: this page in a few sentences" that goes to the page's entry in the digest. The plain text then lives only in the Explore part, which the status page already describes as unreviewed. It costs the general reader one tap and leaves the verified pages with no new prose at all. I think the box is worth its risk; this is the version to choose if the review cannot be staffed.

### What not to build

1. **A reading-mode switch, or any stored depth setting.** The layout prototype has one: a "Reading depth" line under "In brief" whose button hides the body of every marked section and stores `es-depth` so that the choice holds, in its own words, "here and on every page". It is carefully made: it reopens a section when a link points into it, and its print rule restores hidden text. It is still the wrong thing. Since the page must be complete with scripts off, the switch can only take text away. What it takes away is verified text, and what it leaves in its place is the unreviewed gist. The setting outlives the visit, so a reader on a later day, or the next person at a shared computer, gets a shorter site without having asked. Find-in-page does not search hidden text. Every page then has two states to test. By my reading of the prototype script (not run), there is already one such interaction: a folded level-2 section hides the level-3 headings inside it, and the rail's scroll marker treats a hidden heading as already passed, because a hidden element reports a top of zero. A switch does not fail loudly. It fails as a page that looks fine and is missing something.

2. **Folding or hiding verified text by any means**, including `<details>` around a section, a table or a claims table. A folded block separates a claim from the caveat that keeps it true, which the brief rules out; a closed block is skipped by find-in-page in some browsers and by a reader who never knew it was there. If a page is too long, that is an editorial matter for a reviewed pass.

3. **Section gists.** The prototype requires an "In short" line under every marked heading. The 31 pages have 349 body sections; at even a third marked, that is over a hundred new unreviewed sentences, each a claim with its section's conditions removed, sitting directly above the reviewed text it compresses. The pages do not need them. Nine of the ten body sections of `linear-equivalence.md` already open with their point ("The classical model is also cheap."; "Whether a classical model exists depends on the measurement as well as the state."), the tenth opens with a definition, and "In brief" is a list of verified gists. Rule 16 uses what exists.

4. **The plain text as the page's standfirst, or depth drawn in the accent.** The first gives unreviewed text the place of authority. The second gives depth marks the color of the Project inference label, the one the home page glosses "Check it before relying on it." (Defects, 7). The prototype's three-bar glyph adds a third problem: it reads as a signal-strength or rating meter, and a reader will take three bars to mean better or more certain.

5. **A second plain-language telling written by hand** beside the boxes, whether an essay page or a simplified copy of each page. Two plain texts drift apart and both drift from the pages. If an essay is wanted for the home page's first door (it would read better than a digest, which is a list), build it from reviewed box sentences and joins between them, so that one review covers both.

6. **Section wrappers and paragraph-level tags.** Wrapping a section in a `div` or `details` breaks the stylesheet's measure rules, which are written for direct children of the page (`> main > p`, `> main > ul`, `> main > details`): inside a `div`, text would run past the 43rem measure to the full column, and inside `details`, tables and figures would be squeezed to the text measure. No checker would notice either. The script makes the same assumption when it looks for the pager (`:scope > p`). More to the point, a wrapper is the first half of a fold, and per-paragraph levels multiply the judgments 36 writers must make alike.

Also not worth building: per-page "words you need" lists (they duplicate the glossary and drift from it); tap-to-open definitions (a second script-only path to something that should be in the sentence); reading-time or difficulty badges on sections (numbers that rot); audience names on the page ("for beginners", "for experts"), since the same reader changes level between pages.

---

## Defects in existing text (reported separately)

None is an error of fact that I could detect. All bear on this design.

1. **A hedge is lost between the claims table and the summaries.** `physics/linear-equivalence.md`, opening paragraph, says the result "places whatever is distinctive about entanglement outside the Gaussian regime", with no hedge. The same claim is row 8 of the claims table, labeled **Project inference**, and is labeled so again in "Where this leaves the question". A reader of the opening and "In brief" alone is not told it is the site's own reasoning. The practice is uneven: `evidence/microtubules.md`, "In brief", does carry it ("so on this site's reading a brighter glow does not witness entanglement"). A phrase count suggests the pattern is wide: on 16 of the 31 pages whose tables have Project inference rows, neither the opening paragraph nor "In brief" contains any phrase marking the site's own reasoning. That count is a search, not a reading; only this page was read for it.
2. **"nats" is not glossed where readers arrive.** `physics/linear-equivalence.md`, "The literal question": "0.2782 nats for two particles". The gloss is on the page before it in reading order, but this page is the first stop on the physics path and the third on the hour path. The glossary has no entry for the unit.
3. **A basis the page never explains.** `physics/linear-equivalence.md`, claims table, row 8 cites Calcluth et al. 2022. The source is cited nowhere in the body of the page, so an auditor cannot see what it contributes to the row.
4. **Two statements of what is labeled.** `docs/index.md`, "How to read it": "Every claim carries one of five labels". `docs/explore/index.md`, "Check it yourself": "Every principal claim is marked". The second is the accurate one. The same paragraph of the home page says a content page "ends with a table of its main claims", though "Explore further" follows the table on every page.
5. **A promise that holds only with a pointer.** `docs/index.md`, "How to read it": "Resting the pointer on a citation, a glossary term or a toy-model link shows the entry it leads to." The script turns previews off on touch screens (`hover: none`), where a glossary link leaves the page instead.
6. **Order described as strength.** `docs/index.md`, finding 3, "In full": "a stronger-than-quadratic interaction". The page it summarizes says "a higher-order interaction". The looser phrase invites exactly the reading the prototype sample then gave it, "a stronger interaction".
7. **The accent and the label that most needs noticing are one color.** In the dark scheme the accent as text is `#ecbd62` and the Project inference label is `#e6b450`: the same hue (40 degrees) and a color difference of about 6 (CIE76), where the five label colors differ from one another by 21 to 93. The light scheme is the same (`#8a5600` against `#7a5300`, about 7). "In brief", "The thread so far", the arrow bullets, the numerals of the findings and the hero kicker all wear the hue of the label that means "Check it before relying on it." `custom.scss` says of the labels that "the hue never carries the meaning alone", which is true, but here the hue carries no meaning at all.

---

## Strengths worth protecting

Only those this design leans on.

- **Firmness has one home.** A claims table with five labels and a basis column closes the argument of every content page. That is what makes a plain layer safe to add: the box can point at the table and claim nothing.
- **Sections open with their point, and "In brief" lists the conclusions.** These are verified gists. They are the reason no gist needs writing.
- **The script only decorates.** The sentence at the head of `ephemeral.js` is true today. Any depth feature that hides text would make it false.
- **Additions have been made by insertion before, and recorded.** The presentation pass changed no existing sentence and the status page says of its additions that "no independent reader has checked any of it". That candor is the model for recording this layer.
- **No positive analogy for entanglement.** The site explains it by what it is not. Rule 9 exists to keep a plain layer from undoing that.
