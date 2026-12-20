# Graduated technical specificity: the Editorial proposal

**Design name: Plain first.**

Angle: the reading experience. The design starts from what each of four readers does in the first minute and arranges the page so that each finds a level without being asked to choose one.

**How this was done.** Read in full: `docs/index.md`, `docs/explore/index.md`, `docs/physics/linear-equivalence.md`, `docs/consciousness/unity-argument.md`, `docs/evidence/microtubules.md`, the glossary's first 60 lines and its entries for the terms used below, `docs/_sass/custom/custom.scss`, `docs/assets/js/ephemeral.js`, `tools/check_docs.py`, `tools/claims_register.py`, and the baseline screenshots. Every Markdown construct proposed here was run through kramdown 2.4.0 with the GFM parser (the gems already in the scratch build's vendor folder), fed from standard input. The HTML shown is that output, before the theme adds its heading anchors. The whole proposal for `physics/linear-equivalence.md` was then assembled in memory and tested (see "Checks"). The site was not built, none of its tools was run, and no file but this one was written. Every quotation was checked by script against its source.

---

## Concept

### What fails today, in six quotations

1. **The general reader leaves at the second sentence.** `docs/physics/linear-equivalence.md`, lede: "Entanglement made that way from Gaussian starting states, and measured in positions and momenta, has an exact classical model". "Gaussian" occurs 58 times on this page. It first appears in the lede and is first linked to the glossary in the third body section, about 650 words later. The page has 63 links to references and 5 to the glossary.
2. **The summary is harder than what it summarizes.** Same page, "In brief", first bullet: "its quantum phase-space distribution moves exactly as a classical cloud of points would". On `docs/consciousness/unity-argument.md` the lede opens in plain words and the "In brief" beneath it returns to "the kind linear dynamics makes from ordinary (Gaussian) inputs has an exact classical model as long as the measurements are Gaussian too".
3. **The one depth device on the site runs the wrong way.** `docs/index.md`, "The short answer": "Seven findings, each stated briefly and then in full." A fold opens from dense into denser. Nothing anywhere opens into something plainer, and in finding 1 the plain gloss of exclusive-or sits inside the fold.
4. **Readers are told to skim what nothing marks.** `docs/explore/index.md`, "By where you are coming from", Physics: "You can skim the definitions." No page marks which sections are definitions, which are technical and which carry the argument.
5. **The plain-word promise is made once and not kept where it matters most.** `docs/appendix/glossary.md` promises each sense "in plain words". The entry "Entanglement" reaches "It is defined only relative to a chosen division into parts" and a tensor product structure by its second sentence. There is no headword for "classical".
6. **The auditor's material is at the foot, with no way to it from the top.** `docs/index.md`, "Ways in": "check the claims labeled Project inference first". On a content page those claims are in a table about 2,800 words down. Nothing at the top says it exists, and nothing in it says where each claim is argued. On `linear-equivalence.md` the text flags six passages as Project inference and the table has one such row.

Each of the four audiences is lost inside the first minute, for a different reason. The site routes readers by page. It does not yet route them by depth inside a page.

### The idea

At every heading on the site (home, part, page, section, glossary entry) the first thing beneath it is a line anyone can read. It is set in the interface sans and tagged "In plain words". The reviewed argument continues below it in the serif, word for word as it is now. Sections that work through mathematics or disputes over method carry a grey label, "Technical section". The claims table gains a strip near the top of the page that counts its labels and links to it, and a list beneath it that links each claim to the paragraph that argues it.

A reader finds a level the way one reads a newspaper: by where they stop under each heading. Stop after the first line and move to the next heading, and the thread is never lost, only detail. No one picks a mode, nothing folds, and nothing reviewed is reworded or moved.

### The words a reader will see

Four readers, four standing phrases. Two of them the site already has.

| Reader | Words on the page | What stands under them | New or existing |
|:--|:--|:--|:--|
| General reader | **In plain words** | The page's opening paragraph and the first line under each main heading; also the first line of each glossary entry | New text |
| Informed reader from another field | **In brief** | The page as it is: its own opening paragraph, "In brief", the sections | Existing, unchanged |
| Specialist | **Technical section** | A label over sections that carry equations, computed tables or disputes over method | New mark on existing text |
| Skeptical auditor | **Claims and their status** | The existing table, reachable from the top and linked back to the argument | Existing, plus pointers |

There are three depths (plain, the text, technical) and one audit view. They are named in ordinary words that need no legend. The five status labels are untouched and stay a separate axis.

### Five rules that hold it together

1. **Plain first, at every scale.** The first thing under any heading is for everyone. This is the only rule a reader has to learn, and most will learn it without being told.
2. **Two voices, two typefaces.** `_sass/custom/setup.scss` already reserves the sans for "Interface text: navigation, tables, labels, captions." and the serif for running prose. The plain-words layer joins the interface voice. Prose in the serif is the reviewed argument; prose in the sans is the guide to it. A reader, or a reviewer holding a printout, can tell them apart without reading a label.
3. **Hue belongs to status. Depth gets no color, no icon and no scale.** The site already carries five code systems (K1 to K3, L1 to L4, E1 to E6, rungs 0 to 6, m01 to m12) and five colored labels. A depth glyph would be a sixth code system, and an ordinal one beside an ordinal status scale. Depth is carried by typeface, position and two plain phrases.
4. **Plain is written; precise is pointed to.** New words go only toward the general reader. Toward the specialist and the auditor the layer adds marks and links and no prose, because any new technical statement would need the verification procedure the pages went through.
5. **Lines are added, never edited; nothing is hidden.** The presentation pass already worked this way: the methodology says a comparison "shows lines added and none removed or altered". The same test, made mechanical, guards this pass. No reviewed text is folded by default at any width.

### Where this departs from the prototype already in the scratchpad

A prototype (`shots/proto/c1.png`, `c2.png`) adds a plain opening, a three-bar depth glyph, "In detail" sections with "In short" lines, a fold-the-detail control whose setting is remembered, and three "depth" cards on the home page. This proposal keeps the opening and the idea of a result line. It differs in five ways, each argued below: words in place of bars; one name for the plain layer in place of four near-synonyms ("In plain terms", "In brief", "In short", "In detail", beside the home page's "In full"); a plain line under every main heading, not only the hard ones, so the plain route has no holes; no folding and no stored setting; and the sans as the layer's voice.

---

## What each audience does

The first minute, today and under the design. The content page is `physics/linear-equivalence.md`.

| Reader | Home page, first minute | Content page, first minute |
|:--|:--|:--|
| **General reader** | *Today:* reads the two-sentence question, meets a chart whose note begins by reassuring an auditor, then a box diagram in small type. No answer on the first screen and no door marked for a newcomer. *Under the design:* directly under the question, a paragraph in a different typeface gives the answer in about 70 words. The first button reads "Every page in plain words". Each of the seven findings has one plain line under its headline. | *Today:* leaves at "Gaussian starting states", or at the first "In brief" bullet. *Under the design:* reads the opening (105 words). The small line under it offers "About 3 minutes in plain words" with a link, "starting here". One tap lands on the first section heading and its first line. From there: heading, line, heading, line. Stops at the boundary figure and at the cesium experiment because the lines made them curious. Never meets "nats". |
| **Informed reader from another field** | *Today:* well served by the findings and by "Ways in". *Under the design:* the same, and each stop on a route shows its length and how many of its sections are technical. | *Today:* can read the lede and "In brief" with effort; cannot tell what may be skimmed; terms are defined 650 words after first use. *Under the design:* takes the opening as orientation, then reads the page's own opening and "In brief" as now. Opens "Words this page leans on" because its summary line names three words they do not know. In the body, a grey label says which sections can be taken from their first line. |
| **Specialist** | *Today:* the checkable statement of each finding is in a closed fold; the field route is a list of page links. *Under the design:* opens "In full" as now; the field route gains section anchors and lengths. | *Today:* reads the lede, then hunts. The page's tightest statements are the rows of a table at the foot. *Under the design:* passes the sans paragraph at a glance. Under "In brief" a strip reads "8 main claims ... 5 Established, 2 Contested, 1 Project inference" with a link. In the table, the list beneath says where each row is argued; one click lands on that paragraph, highlighted. In the rail, five sections are flagged "technical". Nothing needs unfolding. |
| **Skeptical auditor** | *Today:* the disclosure that an AI drafted the site is the last paragraph; "If you doubt the site" is the last route. *Under the design:* one line under the hero says who made it, that it is not peer reviewed, and where the unfinished work is listed. A button reads "Check the work". | *Today:* scrolls to the foot for the table; cannot tell which text came from which pass. *Under the design:* sees at once which prose is reviewed (serif) and which was added (sans, tagged). The tag on the opening links to the methodology section that says so. The strip sets six flagged passages beside one tabulated inference, which is itself worth knowing. One command proves that no reviewed line changed. |

---

## Components

Eight elements on a content page. Writers type the words and the marks (A, C, the mark in D, the list of terms in F, the anchors and list in G). A tool writes the rest from the page itself (B, E, the skip links in D, the definitions in F, H), the way `tools/reading_order.py` writes the Previous/Next lines. All class names take the site's `es-` prefix. One stylesheet section and a short addition to the script are given after the list.

### A. The opening in plain words

**Purpose.** Give any reader the page's main result, its conditions and what it means for the site's question, before the page's own opening paragraph.

**Markdown.** Directly under the title (under the status notice on a provisional page):

```
**[In plain words](../appendix/methodology.md#the-plain-words-layer).** Even physics in which effects only add up can make entanglement, and without limit. ...
{: .es-plain data-from="lede claim-2 claim-8 leaves" }
```

`data-from` names what the paragraph restates: `lede`, `brief-N` (the Nth "In brief" bullet), `claim-N` (the Nth row of the claims table), `leaves` (the closing section), `section`, or `pi` (a passage the page flags as Project inference that has no row in the table).

**HTML.**

```html
<p class="es-plain" data-from="lede claim-2 claim-8 leaves"><strong><a href="../appendix/methodology.md#the-plain-words-layer">In plain words</a>.</strong> Even physics in which effects only add up ...</p>
```

**Look.** The tag on its own line, in the eyebrow style, accent ink. Beneath it one paragraph in the interface sans at 1.16em (about 20 px), ink color, line height 1.5, measure 41rem. No box, no rule, no tint. The page's own opening paragraph follows at body size in ink: it stops being a second standfirst.

**Scripts off.** Complete. The tag is ordinary text and an ordinary link. **Scripts on.** Resting on or tapping the tag shows the first paragraph of the methodology section, through the preview the site already has (one more entry in the script's `SOURCES` list).

**When not to write one.** Where the page's own opening is already plain, it stays the standfirst and no paragraph is put above it. `consciousness/unity-argument.md` is the case: "Experience comes whole: you see a red ball rolling, not a list of redness, roundness and motion." A paraphrase set above that sentence would be a loss.

### B. The two-ways line

**Purpose.** Tell the reader, once and in place, that there is a short way and a full way through this page, and how long each is.

**Markdown (generated).**

```
About 3 minutes in plain words: this opening, then the first line under each heading, [starting here](#the-literal-question). About 14 minutes in full. Five of the eleven sections are marked Technical; each opens with its result in plain words.
{: .es-route }
```

Minutes are words divided by 200, rounded up. "In plain words" counts the opening and the first lines. "In full" counts from the title to the end of "Where this leaves the question".

**HTML.** `<p class="es-route">About 3 minutes in plain words: ... <a href="#the-literal-question">starting here</a>. ...</p>`

**Look.** One small line: sans, 0.8125rem, secondary text color, closed by a hairline in the border color. The hairline is the boundary between the opening and the reviewed text.

**Scripts off.** Complete; the link is an ordinary anchor. **Scripts on.** No change.

### C. The first line under each main heading

**Purpose.** Say what the section establishes, in plain words. Read in sequence, the opening and the first lines are a complete short version of the page. For a reader who passes over a technical section, the line carries the result and its caveats.

**Markdown.** Directly under the heading (under the heading's own attribute line, if it has one):

```
## A classical reconstruction

**In plain words.** An ordinary ("classical") theory, in which every particle has a definite position and momentum and only our knowledge of them is limited, reproduces this part of quantum mechanics in full. ...
{: .es-plain data-from="section claim-2" }
```

**HTML.** `<p class="es-plain" data-from="section claim-2"><strong>In plain words.</strong> An ordinary (“classical”) theory ...</p>`

**Look.** The tag runs in, eyebrow style, accent ink. The line is sans at 0.97em, ink color, measure 41rem. It reads as a deck under the heading. Figure captions are also sans, but smaller, grey and ruled at the left, so the two do not collide.

**Where.** Every level-2 heading from the first body section to "Where this leaves the question", inclusive. A level-3 heading gets one only when it is marked Technical. "Claims and their status" and "Explore further" get none.

**Scripts off.** Complete. **Scripts on.** No change, except the optional view in H.

### D. The technical mark

**Purpose.** Tell the general reader which sections can be taken from their first line, tell the informed reader where to expect equations, and tell the specialist where the working is.

**Markdown.** One line after the heading. The tool then writes the skip link under the section's first line.

```
## Phase space and the Wigner function
{: .es-technical }

**In plain words.** ...
{: .es-plain data-from="section claim-1" }

[Skip this section](#gaussian-states)
{: .es-skip }
```

A worked example that is a calculation in symbols, sitting in a section that is not marked, takes the mark itself (a second attribute line after `{: .example }`) and a plain line directly above the box.

**HTML.** `<h2 class="es-technical" id="phase-space-and-the-wigner-function">...</h2>`, then `<p class="es-skip"><a href="#gaussian-states">Skip this section</a></p>`. Two attribute lines on one block combine: `<blockquote class="example es-technical">`. The heading's id is unchanged. An id must never be put on a heading this way: kramdown would replace the id and break every link to the section.

**Look.** A grey eyebrow above the heading: TECHNICAL SECTION · ITS FIRST LINE CARRIES THE RESULT (the second half is dropped on narrow screens). Muted text color, no hue, no glyph. The label says what the section is like and never what kind of reader it is for. The skip link is a small sans line with a down arrow.

**Scripts off.** Complete: label, line and skip link are all present. **Scripts on.** The contents list and the "On this page" rail show the word "technical" after each such section's title. Nothing folds.

### E. The claims strip

**Purpose.** Put the count of the page's claims, by label, in the first screen, with one link to the table.

**Markdown (generated from the table).** Directly after the "In brief" list:

```
**8 main claims**, with their sources in [the table below](#claims-and-their-status): 5 **Established**, 2 **Contested**, 1 **Project inference**. In the text, 6 passages are marked as this site's own reasoning.
{: .es-claims }
```

**HTML.** `<p class="es-claims"><strong>8 main claims</strong>, ... 5 <strong>Established</strong>, 2 <strong>Contested</strong>, 1 <strong>Project inference</strong>. ...</p>`

**Look.** Sans, 0.8125rem, secondary color, tucked close under the "In brief" card and closed by a hairline. It reads as the card's footer.

**Scripts off.** The label words are bold text. **Scripts on.** The existing `statusLabels` step turns them into the colored labels; no new code. This is the only new place a status label appears, and it is computed from the table, never typed.

### F. Words this page leans on

**Purpose.** Define, in one place before the body, the terms the page's opening, "In brief" and first lines use. It also covers what a reader who arrives by a reading path missed on earlier pages.

**Markdown.** After the claims strip, before "Contents". A native disclosure element, so it works without scripts. What folds here is new plain text, never reviewed text.

```
<details class="es-words" markdown="1">
<summary>Words this page leans on: entanglement, classical model, linear dynamics, Gaussian state, phase space, squeezed pair, Bell test, efficiently simulable</summary>

Gaussian state
: The ordinary kind of quantum state, whose position and momentum statistics follow bell curves. The vacuum, laser light and thermal light are examples. [Glossary](../appendix/glossary.md#gaussian-state)

</details>
```

Each definition is the plain first line of the term's glossary entry, word for word. The tool fills them in and checks that they still match. If a term has no entry, the entry is added to the glossary first.

**HTML.** `<details class="es-words"> <summary>...</summary> <dl> <dt>Gaussian state</dt> <dd>...</dd> </dl> </details>`

**Look.** Closed, one line: the summary in the sans, 0.875rem, secondary color, with the terms listed so a reader can see at a glance whether they need it. Open, a two-column list in the style of the home page's "Ways in" (`dl.es-paths`), terms in ink at the left.

**Scripts off.** Opens and closes natively. **Scripts on.** The glossary links preview as now. The preview should also open on a tap; today the script returns early on touch screens, so phone readers get none.

### G. Claim anchors and "Where each claim is argued"

**Purpose.** Let a specialist or auditor go from a row of the claims table to the paragraph that states and supports it, and give outside reviewers a stable address for each claim.

**Markdown.** One attribute line after the paragraph (or table, or list) that argues row N. It must follow the paragraph with no blank line between.

```
The first two terms are the classical Liouville equation; ...
{: #claim-1 }
```

Then, directly after the claims table:

```
Where each claim is argued, in the order of the table:
{: .es-argued-lead }

1. [Phase space and the Wigner function, the paragraph after the equation](#claim-1)
2. [A classical reconstruction, first paragraph](#claim-2), and [Efficient simulation](#claim-2b)
{: .es-argued }
```

The table itself is not touched; `tools/claims_register.py` reads it as before.

**HTML.** `<p id="claim-1">The first two terms ...</p>` and `<ol class="es-argued"> <li><a href="#claim-1">...</a></li> ... </ol>`

**Look.** At rest the anchored paragraph looks like any other. When it is the target of a link it takes a faint accent wash until the reader moves on (the CSS `:target` state; no script). The table's rows gain small grey numbers from a CSS counter so they match the list. The list is sans, 0.84375rem.

**Scripts off.** Complete. **Scripts on.** Optionally, each row's claim cell gains a small "argued" link copied from the list.

### H. The standing note

**Purpose.** Say on every page, where an auditor will look, what standing the plain lines have. The methodology already has the precedent for figures: "where a diagram and a page differ, the page governs".

**Markdown (fixed text, written by the tool).** After the "argued" list:

```
Lines headed "In plain words" restate this page for readers without a background in the field. They were added after the page was reviewed and make no claims of their own. Where one differs from the text beneath it, the text governs.
{: .es-plain-note }
```

**HTML.** `<p class="es-plain-note">Lines headed “In plain words” restate this page ...</p>`

**Look.** Sans, 0.84375rem, secondary color.

**Scripts off.** Complete. **Scripts on.** Two small buttons follow it: "Show what each plain line restates", which prints each line's `data-from` after it, and "Read without the plain lines", which hides them. Neither choice is stored.

### The stylesheet section

Written for the Sass the site uses, in its existing vocabulary of mixins and tokens.

```scss
// 12. Reading depth: the plain-words layer, technical sections, the way to the claims
//
// Depth is carried by typeface and position, never by hue: the five hues belong to the status
// labels (section 6). Prose in the serif is the reviewed argument; prose in the interface sans
// is the guide to it.

.main-content p.es-plain {
  @include es-sans;

  max-width: 41rem;
  margin: 0.2rem 0 1.2rem;
  font-size: 0.97em;
  line-height: 1.55;
  color: var(--es-ink);

  > strong:first-child {            // the tag: written in the Markdown, so it is there with styles off
    @include es-eyebrow;

    margin-right: 0.45rem;
    color: var(--es-accent-ink);
    white-space: nowrap;

    a {
      color: inherit;
      text-decoration: underline dotted;
      text-underline-offset: 0.3em;
    }
  }
}

.main-content h1 + p.es-plain,
.main-content h1 + blockquote.notice + p.es-plain {   // the opening: the page's standfirst
  margin: 0 0 0.75rem;
  font-size: 1.16em;
  line-height: 1.5;

  > strong:first-child {
    display: block;
    margin: 0 0 0.55rem;
  }
}

.main-content p.es-route {
  @include es-sans;

  max-width: 41rem;
  padding-bottom: 1.15rem;
  margin: 0 0 1.4rem;
  font-size: 0.8125rem;
  line-height: 1.5;
  color: var(--es-text-2);
  border-bottom: 1px solid var(--es-border);
}

.main-content p.es-route + p {      // the page's own opening paragraph, now set as text
  color: var(--es-ink);
}

.main-content h2.es-technical::before,
.main-content h3.es-technical::before {
  @include es-eyebrow;

  display: block;
  margin-bottom: 0.5rem;
  color: var(--es-text-3);
  content: "Technical section";

  @include mq(sm) {
    content: "Technical section \00b7 its first line carries the result";
  }
}

.main-content blockquote.example.es-technical::before {
  content: "Worked example \00b7 technical";
}

.main-content p.es-skip {
  @include es-sans;

  margin: -0.6rem 0 1.3rem;
  font-size: 0.8125rem;
  font-weight: 600;

  a::after {
    content: " \2193";
  }
}

.main-content p.es-claims {
  @include es-sans;

  max-width: none;
  padding-bottom: 0.8rem;
  margin: -1.1rem 0 1.5rem;         // close under the "In brief" card, whose bottom margin is 2rem
  font-size: 0.8125rem;
  line-height: 1.75;
  color: var(--es-text-2);
  border-bottom: 1px solid var(--es-border);
}

.main-content details.es-words {
  margin: 0 0 1.8rem;

  > summary {
    color: var(--es-text-2);
  }
  // > dl takes the look of dl.es-paths, with a first column of 11rem
}

.main-content [id^="claim-"] {
  scroll-margin-top: 5rem;

  &:target {
    background-color: rgba($es-accent, 0.1);
    border-radius: 3px;
    box-shadow: 0 0 0 0.45rem rgba($es-accent, 0.1);
  }
}

.main-content p.es-argued-lead,
.main-content ol.es-argued,
.main-content p.es-plain-note {
  @include es-sans;

  font-size: 0.84375rem;
  line-height: 1.55;
  color: var(--es-text-2);
}

.main-content h2#claims-and-their-status + .table-wrapper tbody {
  counter-reset: es-claim;

  tr {
    counter-increment: es-claim;
  }

  td:first-child::before {          // row numbers, to match the list beneath the table
    @include es-eyebrow;

    margin-right: 0.5rem;
    color: var(--es-text-3);
    content: counter(es-claim);
  }
}

ul#markdown-toc a.es-toc-technical::after,
.es-rail a.es-toc-technical::after {  // class added by the script
  @include es-eyebrow;

  margin-left: 0.5rem;
  color: var(--es-text-3);
  content: "technical";
}

@media print {
  .es-route,
  .es-skip {
    display: none !important;
  }
}
```

Two things to check in the test build. The theme's heading-anchor icon is centered on the heading's full height, so with the label above the heading it will sit a little high; pin it to the heading's last line. And the existing rule for the lede (`h1 + p`) will now match the opening; the rule above overrides it by its class.

### The script

Four small additions to `ephemeral.js`, all decoration. The script's header promises "No dependencies, no tracking, nothing stored." That promise stands.

1. Before the rail is built, add `es-toc-technical` to each contents link whose target heading has `es-technical`.
2. Add the methodology page to `SOURCES`, so the tag on the opening previews its own explanation.
3. Let previews open on a tap. First tap shows the entry with a link to it; a second tap follows the link.
4. After the standing note, the two buttons described in H.

---

## The page, annotated

### The skeleton

Top to bottom. "Existing" lines stay byte for byte where they are.

```
# Title                                             existing
{: .no_toc }

**[In plain words](...).** ...                      A   new, typed (omitted where the page's own
{: .es-plain data-from="..." }                          opening is already plain)

About N minutes in plain words: ...                 B   new, generated
{: .es-route }

The page's own opening paragraph.                   existing; now set as text

> The thread so far ...                             existing
{: .thread }

## In brief                                         existing
{: .no_toc }
- ...

**8 main claims**, ...                              E   new, generated
{: .es-claims }

<details class="es-words" markdown="1"> ...         F   new, typed; definitions filled from the glossary

## Contents                                         existing
...

## A body section                                   existing

**In plain words.** ...                             C   new, typed
{: .es-plain data-from="section ..." }

Existing paragraphs, figures, tables ...
{: #claim-2 }                                       G   new, typed (an anchor; no text)

## A technical section                              existing
{: .es-technical }                                  D   new, typed

**In plain words.** ...                             C   new, typed; carries the section's caveats
{: .es-plain data-from="section ..." }

[Skip this section](#next-heading)                  D   new, generated
{: .es-skip }

Existing paragraphs, equation, table ...

## Where this leaves the question                   existing

**In plain words.** ...                             C   new, typed: the answer in one line
{: .es-plain data-from="section ..." }

## Claims and their status                          existing

| Claim | Status | Basis |                          existing, untouched

Where each claim is argued, in the order of the table:    G   new, typed
1. [...](#claim-1)
{: .es-argued }

Lines headed "In plain words" restate this page ... H   new, fixed text
{: .es-plain-note }

## Explore further                                  existing
---
Previous: ... · Next: ...                           existing
```

On a phone the top of the page reads as three blocks, each in its own dress: the opening and its small line (for everyone), then the page's opening, thread and "In brief" (the informed reader's block), then the strip, the word list and the contents (apparatus). The "starting here" link takes the plain reader past the second and third.

### Applied to `docs/physics/linear-equivalence.md`

**Which sections take the mark.** By the test in "Writing rules": a section is marked when it can be passed over and its telling is technical.

| Section | Words | Mark | Why |
|:--|--:|:--|:--|
| The literal question | 122 | none | Sets the question |
| Phase space and the Wigner function | 261 | Technical | A display equation, worked through |
| Gaussian states | 418 | Technical | A named criterion with its numbers; a step-by-step worked example |
| A classical reconstruction | 221 | none | Holds the page's main claim; never marked |
| Bell's observation and the measurements that escape it | 357 | Technical | A table of computed values; a dispute over method |
| Efficient simulation | 110 | Technical | An excursion: its terms appear nowhere else on the page |
| The paradigm entangled ensembles | 181 | none | Narrative of experiments |
| The discrete parallel | 123 | Technical | An excursion into qubit circuits |
| Routes out of the linear regime | 244 | none | Qualifies as an excursion, but the ceiling of half is reached and it has no mathematics |
| What a classical model does not settle | 179 | none | Argument in words |
| Where this leaves the question | 232 | none | Never marked |

Five of eleven sections, 1,269 of about 2,450 body words. This is the most technical page on the site and the count says so honestly.

**The new elements, in page order.** Line numbers are those of the present file.

After line 9, the opening (A) and the two-ways line (B):

```
**[In plain words](../appendix/methodology.md#the-plain-words-layer).** Even physics in which effects only add up can make entanglement, and without limit. But one kind can be matched exactly: the kind it makes from ordinary, bell-curve ("Gaussian") starting states. A cloud of ordinary ("classical") particles, with a limit on what an observer may know about them, gives the same result for every measurement of positions and momenta. So, on this site's own reasoning, anything special about entanglement needs a further ingredient, such as counting single particles of light, and that ingredient is needed but not enough. On that reasoning, this narrows the case for entanglement in the mind; it does not refute it.
{: .es-plain data-from="lede claim-2 claim-8 leaves" }

About 3 minutes in plain words: this opening, then the first line under each heading, [starting here](#the-literal-question). About 14 minutes in full. Five of the eleven sections are marked Technical; each opens with its result in plain words.
{: .es-route }
```

After line 23, the claims strip (E) and the word list (F):

```
**8 main claims**, with their sources in [the table below](#claims-and-their-status): 5 **Established**, 2 **Contested**, 1 **Project inference**. In the text, 6 passages are marked as this site's own reasoning.
{: .es-claims }

<details class="es-words" markdown="1">
<summary>Words this page leans on: entanglement, classical model, linear dynamics, Gaussian state, phase space, squeezed pair, Bell test, efficiently simulable</summary>

Entanglement
: Two things are entangled when no account that gives each its own state, even one chosen at random, reproduces how their measurements agree. Sealed envelopes that always match are correlated, not entangled. [Glossary](../appendix/glossary.md#entanglement)

Classical model
: An account in the terms of ordinary, pre-quantum physics: every part has a definite state of its own, and anything unknown is missing information. (New headword.)

Linear dynamics
: Effects add: doubling a cause doubles its effect, and two ripples crossing on a pond simply sum. For a mechanical system that means forces no stronger than a spring's. [Glossary](../appendix/glossary.md#linear)

Gaussian state
: The ordinary kind of quantum state, whose position and momentum statistics follow bell curves. The vacuum, laser light and thermal light are examples. [Glossary](../appendix/glossary.md#gaussian-state)

Phase space
: A map with position along one axis and momentum along the other. A particle's state is a point on it. (New headword.)

Squeezed pair
: Two beams of light, or two clouds of atoms, squeezed jointly: less noise than empty space in one respect, more in another. The pair is entangled and still Gaussian. [Glossary](../appendix/glossary.md#squeezed-state)

Bell test
: A test on which any account that gives each particle its own instructions scores at most 2. Quantum mechanics allows up to about 2.83. [Glossary](../appendix/glossary.md#bell-nonlocality)

Efficiently simulable
: An ordinary computer can follow the system cheaply: here, forty thousand numbers cover a hundred oscillators however entangled they become. (New headword.)

</details>
```

These eight definitions are drafts of glossary first lines, built from wording already on the site (the glossary entries, `question/regimes.md` on "Linear", this page on phase space and on the 40,000 numbers). They need one central review before pages copy them.

The first lines (C), each directly under its heading; the mark and skip link (D) where shown:

```
## The literal question                                              (line 31)

**In plain words.** The question here: can entanglement made by add-only physics do anything ordinary particles cannot? "Add-only" describes the system's own forces, spring-like at most. It is not the linearity built into all of quantum theory.
{: .es-plain data-from="section" }

## Phase space and the Wigner function                               (line 37)
{: .es-technical }

**In plain words.** A quantum state can be drawn as a map of chances over positions and momenta, one that may dip below zero. Under spring-like forces, or none, the map moves exactly as a cloud of ordinary particles would. That is not yet an ordinary account: the starting map must stay at or above zero, and the measurements must be ordinary too.
{: .es-plain data-from="section claim-1" }

[Skip this section](#gaussian-states)
{: .es-skip }

## Gaussian states                                                   (line 47)
{: .es-technical }

**In plain words.** A Gaussian state is one whose map is a single smooth hump; spring-like forces keep it that way. The standard entangled example, the squeezed pair, passes a standard test for entanglement, and so does a cloud of ordinary particles moved the same way. On this site's own reasoning, the test rules out unentangled quantum states, not an ordinary model.
{: .es-plain data-from="section pi" }

[Skip this section](#a-classical-reconstruction)
{: .es-skip }

## A classical reconstruction                                        (line 65)

**In plain words.** An ordinary ("classical") theory, in which every particle has a definite position and momentum and only our knowledge of them is limited, reproduces this part of quantum mechanics in full. It does not give Bell-test violations or quantum speed-up, and its authors call it a foil, not a rival.
{: .es-plain data-from="section claim-2" }

## Bell's observation and the measurements that escape it            (line 74)
{: .es-technical }

**In plain words.** It depends on what is measured. However entangled the squeezed pair is, measuring positions and momenta never yields more than the score of 2 that limits ordinary local models. One disputed report of more assumes trusted detectors. Measuring whether a count of light particles is odd or even does beat 2, in the limit of infinite squeezing.
{: .es-plain data-from="section claim-3 claim-4" }

[Skip this section](#efficient-simulation)
{: .es-skip }

## Efficient simulation                                              (line 95)
{: .es-technical }

**In plain words.** An ordinary computer can follow a system of this kind however entangled it becomes: a hundred oscillators take forty thousand numbers. So such processes give no speed-up over ordinary computing. Interactions beyond the spring-like kind, and the counting of light particles, fall outside the result.
{: .es-plain data-from="section claim-2" }

[Skip this section](#the-paradigm-entangled-ensembles)
{: .es-skip }

## The paradigm entangled ensembles                                  (line 99)

**In plain words.** In 2001, two room-temperature cells of cesium vapor, about a trillion atoms each, were entangled for half a millisecond. That founding "entangled ensemble" is Gaussian. Two leading non-Gaussian examples were each prepared with a single particle of light.
{: .es-plain data-from="section claim-5" }

## The discrete parallel                                             (line 105)
{: .es-technical }

**In plain words.** Systems built from two-state units have a similar boundary: a family of circuits can be as entangled as you like and still be followed cheaply by an ordinary computer. It is an analogy only. And there, cheap to follow does not mean ordinary: such circuits can still beat the limit that ordinary local models obey.
{: .es-plain data-from="section claim-6" }

[Skip this section](#routes-out-of-the-linear-regime)
{: .es-skip }

## Routes out of the linear regime                                   (line 111)

**In plain words.** Three routes lead past the ordinary model: an interaction beyond the spring-like kind, sources and detectors of single particles of light, or light sent through an add-only network and counted. Two keep the add-only physics. Whether such counting has outrun ordinary computers is disputed.
{: .es-plain data-from="section claim-7" }

## What a classical model does not settle                            (line 121)

**In plain words.** Matching the numbers is not the same as showing what is there. So, on this site's own reasoning, a view tying experience to the mere presence of entanglement is not refuted here. What it loses here is any way to show by measurement that the entanglement is doing work.
{: .es-plain data-from="section pi" }

## Where this leaves the question                                    (line 129)

**In plain words.** Inside these limits, entanglement made by add-only physics does nothing that the ordinary model cannot match: that is the answer to the site's question read literally. On this site's own reasoning, it narrows the case for entanglement in the mind and does not refute it.
{: .es-plain data-from="section claim-2 claim-8" }
```

The claim anchors (G), each on its own line directly after the paragraph named:

| Anchor | After line | Paragraph beginning |
|:--|--:|:--|
| `{: #claim-1 }` | 43 | "The first two terms are the classical Liouville equation" |
| `{: #claim-2 }` | 67 | "Bartlett, Rudolph and Spekkens built a classical theory" |
| `{: #claim-2b }` | 97 | "The classical model is also cheap." |
| `{: #claim-3 }` | 78 | "Change the measurement and the same state violates the inequality." |
| `{: #claim-4 }` | 93 | "One case is disputed." |
| `{: #claim-5 }` | 101 | "The founding laboratory "entangled ensembles" are Gaussian." |
| `{: #claim-6 }` | 109 | "For qubits, simulable does not mean local." |
| `{: #claim-7 }` | 119 | "Large experiments claimed a quantum advantage" |
| `{: #claim-8 }` | 131 | "Read literally, the seed question has an answer." |

After line 146, the list (G) and the note (H):

```
Where each claim is argued, in the order of the table:
{: .es-argued-lead }

1. [Phase space and the Wigner function, the paragraph after the equation](#claim-1)
2. [A classical reconstruction, first paragraph](#claim-2), and [Efficient simulation](#claim-2b)
3. [Bell's observation and the measurements that escape it, second paragraph](#claim-3)
4. [The same section, "One case is disputed"](#claim-4)
5. [The paradigm entangled ensembles, first paragraph](#claim-5)
6. [The discrete parallel, second paragraph](#claim-6)
7. [Routes out of the linear regime, last paragraph](#claim-7)
8. [Where this leaves the question, first paragraph](#claim-8); the three routes are in [Routes out of the linear regime](#routes-out-of-the-linear-regime)
{: .es-argued }

Lines headed "In plain words" restate this page for readers without a background in the field. They were added after the page was reviewed and make no claims of their own. Where one differs from the text beneath it, the text governs.
{: .es-plain-note }
```

**What the checks said about these drafts.** The layer adds 116 lines to the file, 640 words of them plain text (opening 105; first lines 34 to 60). The code blocks above were taken from this report by script and inserted in memory at the lines stated. Every one of the file's present lines survives unchanged and in order. Rendered by kramdown and stripped of the layer, the page's HTML is identical to the present page's. Every new in-page link resolves, the contents list is unchanged, and every line that names a Contested or Project-inference row carries the phrase rule 3 requires. The first drafts failed two of the proposal's own limits: four lines ran over length and three began by echoing the section's first sentence. Both faults were caught by a twenty-line script and fixed. That is the case for making the limits mechanical.

**Six places where the plain wording had to be defended.** They are the kind of thing a reviewer of the layer should look for.

1. **"Matched", not "copied".** "Copied exactly" reads naturally and collides with the no-cloning theorem, which this page names. The figure caption's own word is "matched".
2. **All the conditions travel.** Made by adding; from ordinary starting states; measured in positions and momenta; with a limit on what may be known. The prototype's opening for this page says "a cloud of classical particles gives the same result in every test". It drops the starting-state condition and the limit on knowledge, and states as fact what the claims table labels Project inference.
3. **"Never" keeps its caveat in the same line.** The line on Bell tests says position and momentum measurements never beat 2 and, in the next sentence, that one disputed report does so by assuming trusted detectors. A reader who skips the section must not carry away the first without the second.
4. **"In the limit of infinite squeezing" stays.** The claims table asserts the parity violation only in that limit.
5. **"Needed but not enough" stays.** Dropping it turns a necessary condition into a recipe.
6. **"It is an analogy only."** The page says so in its first sentence on qubits; the plain line may not promote the analogy.

### The same rules on the two other pages read

- **`consciousness/unity-argument.md`.** The page's own opening is plain, so it keeps the standfirst and gets only the two-ways line. Marks: "Quantum holism in the philosophy of physics" and, of the level-3 sections, "Holism depends on the interpretation" and "Which kind of entanglement?". The worked example "One state, two ways of dividing it" takes the mark itself, with a line above it built from its own words: "Nothing physical has changed, only which two quantities are counted as the parts." Three marks in fifteen sections: a philosophy page stays mostly unmarked, as it should. Its level-3 headings are already claims ("Entanglement is everywhere"), so they serve the plain reader without new text.
- **`evidence/microtubules.md`.** The opening starts plainly ("Microtubules are protein tubes that shape neurons and carry cargo along them.") and then uses superposition, collapse and coherence time without gloss, so it gets an opening in plain words. Marks: "Ultraviolet superradiance", "Resonance, conductance and terahertz claims", "Anesthetics, binding and stabilizer drugs", "The critics' case: decoherence and feasibility". "What Orch OR asks of them" quotes one formula in passing and is not marked. The experimental-record table takes `{: #claim-2 }`: it is where the page shows that no experiment has measured a coherence time or entanglement.

---

## Site-level

### Home page

The home page is framing text and can be revised. Four changes make the levels discoverable.

1. **The answer, under the question, in the layer's own dress.** After the hero question:

   ```
   **In plain words.** Matter whose parts never affect one another makes nothing new, and no theory of consciousness reviewed here finds a mind in it. The ordinary picture of the brain, cells driving one another in loops, has the evidence so far, though not proof that it is enough. Entanglement by itself would not be enough, on this site's own reasoning; nobody has shown it at work in a living brain, and nobody has ruled it out.
   {: .es-plain }
   ```

   Each sentence restates one of findings 1, 2, 4 and 7. The reader meets the layer's look and tag on the first screen of the site, attached to the thing they most want.
2. **Four doors named by what is behind them, not by who the reader is.** "Every page in plain words" (primary), "Start with the question", "Read the verdict", "Check the work" (to `explore/index.md#check-it-yourself`). Under them, one line of provenance: drafted by an AI system, checked by a stated procedure, not peer reviewed, with links to the methodology and the status page.
3. **A plain line under each of the seven headlines.** It takes over the job of the short paragraph, which mostly repeats the fold. Each finding then has three steps in the right order: headline, plain line, "In full".
4. **"How to read it" moved up and shown with specimens.** A legend should be drawn with the things it explains:

   ```
   **In plain words.** Every page opens with a paragraph set like this one, and so does every section. Read only these and you have the page in a few minutes.
   {: .es-plain }

   The text beneath is the argument as it was reviewed. Sections headed "Technical section" work through equations, computed numbers or disputes over method; their first line carries the result.

   Every main claim carries one of five labels, which say how firm the ground is: ...
   ```

   followed by the existing legend of five labels and one sentence: in plain-words lines the same five grades are said in words (settled; well supported; disputed; proposed and untested; this site's own reasoning). Then the standing note. In "Ways in", a new first line, "If you are new to all this", and a generated length after every stop.

### Part index pages

1. A plain line under the part question, in the same construct.
2. Each card leads with the first sentence of its page's opening in plain words, followed by a generated line such as "14 min · 5 of 11 sections technical". The tool copies both, so cards and pages cannot drift. The present card text remains each page's `description`.
3. A plain line above "What this part establishes". For Physics: "Parts that only move make nothing new between them. Parts whose effects only add can become entangled, but that entanglement, from ordinary starting states and measured the ordinary way, does nothing an ordinary model cannot match. And in warm matter entanglement leaks away, for most carriers quickly."

### Explore

1. **A generated page, "Every page in plain words"** (`explore/plain.md`). It holds the opening of each content page in reading order, under the six part questions, each paragraph linked to its page, with the standing note at the head. About 3,000 words, a quarter of an hour. It is the general reader's edition of the site and the reviewers' proof sheet. Because it is assembled from the pages by the tool, it adds no text that needs a separate check.
2. **Reading paths.** Add "New to all this" as the first path. Put a generated length after every stop; the route called "An hour" lists six pages of about 24,000 words. Give the physics route section anchors.
3. **"Check it yourself".** Add a fifth route: how to confirm that the plain-words layer changed no reviewed line, and how to list every plain line beside what it restates.

### Glossary

1. **Plain first, entry by entry.** Each entry gains a first line in the same construct, with an everyday example where the site already has one. The present text stays beneath it unchanged. The preview script already shows an entry's first paragraph, so every glossary preview on the site becomes plain with no code change. These lines are the single source for every page's word list.
2. **The missing basics**, written once by one editor before the pages are touched: classical, classical model, quantum, qubit, superposition (both senses), spin, degrees of freedom, Hamiltonian, nat, mode, quadrature and homodyne, phase space, witness, collapse, Bell test, efficiently simulable.
3. **"Start with these"** at the top: a dozen linked headwords that carry most of the argument.
4. **"Codes this site uses"**: one table decoding K1 to K3, L1 to L4, rungs 0 to 6, E1 to E6, m01 to m12, the five labels and the two depth phrases.
5. Entries a newcomer can pass over (LOCC, pseudo-pure state, tensor product structure) take a grey "Technical term" label, the same device as on the pages.

### Methodology, status, toy models

- `appendix/methodology.md` gains a section, "The plain-words layer": what it is, the rules it was written to, how it was checked and by whom. The tag on every opening links here. `appendix/status.md` records its review state.
- `appendix/toy-models.md` is where a specialist tier already exists unseen: each model's docstring states its Hamiltonian, units, closed forms and cross-checks. Publishing those docstrings verbatim, as folded "Specification" blocks written by a tool, is pointing and not writing, and gives specialists what the pages cannot add in this pass.

---

## Writing rules

For the writers of the content pages. Each rule can be checked by a reviewer, and the starred ones by script.

**Source and strength**

1. **Restate; add nothing.** Every statement in a plain line restates something on the same page. Name it in `data-from`.*
2. **Never stronger than the source.** Conditions are part of the claim and travel with it: "from ordinary starting states", "for measurements of positions and momenta", "in the limit of", "with finitely many variables", "for a fixed division into parts". If a condition will not fit, the sentence is not ready.
3. **Status is said in words, from a fixed list.*** A plain line never carries a bold status label.

   | Label on the claim | Phrase in the plain line |
   |:--|:--|
   | Established | Stated flatly, or "it is settled that" |
   | Supported | "the evidence supports", "probably" |
   | Contested | "is disputed", "experts disagree whether" |
   | Speculative | "has been proposed; nothing yet tests it" |
   | Project inference | "on this site's own reasoning", "this site argues" |

   The phrase stands before the first statement it covers and governs to the end of that line. It may never be dropped to save words.
4. **A technical section's line carries its caveats.** If the section qualifies a claim made anywhere on the page, the qualification is in the line.

**Words**

5. **One plain phrase per idea, from the shared lexicon.** The lexicon is written once, before the pages, from wording the site already uses. A starter:

   | Term | Plain phrase | Where the site already says it |
   |:--|:--|:--|
   | classical | ordinary; "classical" in quotation marks at first use | home page, "ordinary (Gaussian) states" |
   | linear (sense L1) | effects only add | home page hero |
   | energy at most quadratic | spring-like forces, or none | glossary, "Linear" |
   | Gaussian | bell-curve | `question/readings.md` |
   | classical model | a cloud of ordinary particles, with a limit on what an observer may know | this page's lede |
   | photon | particle of light | |
   | local bound of 2 | the score of 2 that limits ordinary local models | glossary, "Bell nonlocality" |
   | Project inference | this site's own reasoning | the site's own variants ("this site's inference", "on this site's reading", "the site's own reasoning") occur about 40 times |

   New coinages in the drafts above ("add-only", "map of chances", "two-state units") need approval before they spread.
6. **A technical term appears in a plain line only if it is glossed in that sentence, or is in the heading above, or is in the page's word list.** No code labels (K1, L2, E3, rung 4, m10), no symbols, no citations, no "nats".*
7. **Numbers.** Only numbers the page gives, written in words with everyday units ("about a trillion", "half a millisecond"), from a fixed conversion table. No new arithmetic. At most one number in a first line and two in an opening.*
8. **Pictures.** Reuse the site's own (pool balls, ripples on a pond, dominoes, a thermostat, sealed envelopes, a cloud of points, a hump). Give no positive everyday analogy for entanglement: the matched pair in two boxes is what the site uses to show what entanglement is not. A new picture is flagged as one ("picture", "like"), says where it stops if it could mislead, is entered in the shared register, and is limited to one a page.
9. **Voice.** Present tense, declarative, about the world and not about the page. No "this section shows". No words of evaluation the page does not use. The reader may be addressed as "you". No first person.

**Form**

10. **Lengths.*** Opening: 60 to 110 words. First line: at most 50 words, most under 35; a technical section's, at most 60. No sentence over 30 words.
11. **No echo.*** A first line may not share six consecutive words with the first sentence of its section, nor an opening with the first sentence of the page. Write the line from where the section ends up, not from where it begins.
12. **The answer line.** The first line of "Where this leaves the question" says what the page's answer is, as yes, no or open where the page supports that.
13. **Do not paraphrase what is already plain.** If the page's own opening has no code label, glosses every term outside the base list and begins with the subject and not with the page, it stays as the standfirst and no opening is written.
14. **No layer on the two provisional pages** until their text is finished and reviewed. A plain line cannot be better founded than what it restates.

**Marks and pointers**

15. **The Technical test.** Mark a section only if both hold. (a) It can be passed over: a first line within the limit can give its result and its caveats. (b) Its telling is technical by one of: it works through mathematics (a display equation the prose discusses, a step-by-step calculation, a table of computed numbers); it is an excursion (four or more specialist terms used in no other section of the page); it is a dispute over method among named papers. Never mark the section that holds the anchor for the opening's first claim, or "Where this leaves the question", or a section of narrative that quotes one formula in passing. At most half of a page's body sections; if more qualify, keep the marks on those with mathematics.
16. **The word list.** Three to eight terms, in order of first use: every term in the opening, "In brief" or the first lines that is not everyday English and not glossed where it stands. Definitions come from the glossary and are not written on the page.
17. **Claim anchors.** `#claim-N` goes on the first paragraph that states row N with its conditions; a second place takes `#claim-Nb`. If no paragraph argues a row, say so to the reviewer: that is a defect in the page, and the pointer has found it.

**Mechanics**

18. Add whole lines only. Never edit, move or delete an existing line.* Leave a blank line above and below every added block, and no blank line between a block and its attribute line.* Never put an id on a heading. Do not type the generated lines (B, E, the skip links, H); run the tool.

**Order of work.** First, by one editor: the lexicon and picture register, the glossary first lines and new headwords, the methodology section, the tool, the stylesheet and script. Second, three pattern pages finished and reviewed: one physics, one philosophy, one evidence. The three read for this proposal would do. Third, the remaining pages in parallel from the brief and the patterns.

---

## Checks

### Mechanical

One script, `tools/plain_layer.py`, standard library only, with four commands: `fill` writes the generated lines and the word-list definitions; `check` runs the tests below against a baseline copy of `docs/`; `run PAGE` prints the opening and first lines in order beside the rows and bullets each names; `suggest PAGE` reports equations, numeric tables and local terms per section as advice on the Technical mark.

| # | Test | What it catches |
|--:|:--|:--|
| 1 | Every line of the baseline page appears in the new page, unchanged and in order | Any edit, move or deletion of reviewed text |
| 2 | Every added line matches the grammar of one of the eight components | Unmarked new prose; a stray attribute line |
| 3 | Each added block has a blank line before and after, and its attribute line directly follows it | The three placement errors below |
| 4 | With the layer's elements and attributes stripped from the built HTML, the page equals the baseline's built HTML | Anything tests 1 to 3 missed |
| 5 | Every body level-2 heading has exactly one first line; every Technical heading has one; the list under the table has one item per row; every `#claim-` link resolves | Holes in the plain route; dangling pointers |
| 6 | Lengths and the no-echo limit | Lines that grow into paragraphs or parrot the text |
| 7 | No code labels, symbols, citations, "nats" or bold status labels in plain lines; technical terms present in the word list or the heading | Jargon leaking into the plain layer; the two axes mixing |
| 8 | For each `claim-N` in `data-from`, the phrase required by that row's label is present; for `pi`, the Project-inference phrase | A hedge dropped in translation |
| 9 | Every numeral in a plain line occurs in the page or in the conversion table | Invented or mistranslated numbers |
| 10 | Each word-list definition equals the glossary's first line for that headword | Drift between copies |
| 11 | Re-running `fill` changes nothing | Stale counts, lengths and skip links |
| 12 | `tools/check_docs.py` reports no new error | Broken links and anchors; a required section disturbed |

Tests 1 and 4 were run by hand for the page above and pass. kramdown was also tried on the three ways a writer can misplace a line, and each fails silently in the browser:

- The attribute line forgotten and no blank line left: the new sentence is merged into the reviewed paragraph beneath it.
- A blank line left between the new sentence and its attribute line: the attribute attaches to the next block, so the *reviewed* paragraph is set in the guide's voice and the new sentence in the reviewed voice.
- A blank line left before a claim anchor: the anchor lands on the following paragraph.

Test 3 exists for these. If the pattern pages show writers making them, have writers hand their text to the tool and let it place the lines.

The existing checker needs no change for required sections, since no heading is added, renamed or moved. It does forbid Liquid tags on pages, so no component uses an include.

### By a second reader

For each page, a reader who did not write the layer runs `run PAGE` and answers four questions for every line: is each statement on the page; is it no stronger than what it names; would someone who read only this line be misled about anything the section qualifies; is any picture new. Then the reader reads the opening and the first lines aloud in order. They should make one coherent piece that ends at the page's conclusion.

### By audience, on the three pattern pages

- **General.** Someone outside physics reads only the sans lines of a page and writes down what it says. Compare with "In brief". On a phone, the opening and the two-ways line must fit within a screen and a half.
- **Informed.** Every term in the opening paragraph and "In brief" is defined within one tap.
- **Specialist.** From page load to the paragraph that argues a chosen row: three clicks or fewer, nothing to unfold.
- **Auditor.** One command shows that no reviewed line changed. One command lists every plain line with what it restates.

---

## Risks and what not to build

**Risks**

1. **Plain but stronger.** This is the main risk. Roughly 350 short texts, 15,000 to 17,000 words (8 to 9 percent of the site), written in parallel, read first and read most. One dropped condition in a line that thousands read undoes, for those readers, what the verification procedure achieved. Rules 1 to 4, tests 8 and 9, and the second reader exist for this. If review capacity is short, do the opening, the Technical sections and the answer line on every page first, and word the home page's legend to match what is true until the rest follows.
2. **Echo and fatigue.** A reader going straight through meets the opening, the page's opening, "In brief" and a first line per section. The two typefaces make the guide easy to pass over, and rule 11 keeps the lines from parroting, but the informed reader pays a small tax on every section. The second button in H is their relief.
3. **A taller top on phones.** The opening and the two-ways line push the body about a screen further down. The "starting here" link is the remedy for plain readers; for others nothing above the body is new except the strip and one closed line.
4. **Over-marking.** If half the site is "Technical", the word stops meaning anything. Hence the ceiling, the never-mark list and the `suggest` report.
5. **Uneven hands.** Thirty-odd writers will find thirty plain phrases for "classical". The lexicon, the register and three finished pattern pages are the control. The presentation pass used one finished page as its pattern, to good effect.
6. **False polish.** A confident plain line on a page that was never independently reviewed lends it standing it has not earned. Hence rule 14, and for the five pages added on 6 December the question of a notice should be settled before they get the layer.
7. **Minor.** The theme's search index will pick up "Skip this section"; reading times are estimates and say "about".

**Do not build**

1. **No folding of reviewed text by default, and no remembered depth setting.** Folding puts unreviewed lines in front of the reviewed text they summarize and hides the caveats behind a click. A stored preference would also break the script's stated promise, "nothing stored".
2. **No level switch, no modes, no parallel versions of a page.** One page, read to different depths.
3. **No depth glyphs, bars, badges or colors.** The stylesheet says of the status labels that "the hue never carries the meaning alone". Keep hue for them, and keep depth to words.
4. **No new specialist prose in this pass.** No "stated precisely" boxes, no added equations, no conditions restated more exactly. They are worth having, and they belong in the verification procedure. Point to the exact statement; do not write a second one.
5. **No plain text standing alone.** No plain-only view, no separately written plain essay per page. The one exception is the generated page of openings, every paragraph of which links to the page it comes from.
6. **No tooltips by kramdown abbreviation.** It is the one way to attach a gloss to every use of a term without touching a reviewed line, and it was tried here: it wraps every occurrence (some fifty of "Gaussian" on this page, headings and contents list included), works only on hover, and misuses the abbreviation element for screen readers. A visible word list and tap-open glossary previews do the job.
7. **No three-grade badge on every section.** Two phrases are enough. A "for everyone" badge on reviewed sections would promise a readability the body text, which cannot be changed, does not always deliver.

---

## Defects noticed in passing

Reported separately, as asked. None is an error of fact that this review could detect.

1. **Carets render literally.** `docs/physics/linear-equivalence.md`, worked example: `e^(−2r)` appears on screen as "e ^ (−2r)" (twice), beside a properly set e². In "The paradigm entangled ensembles" the quotation shows "10 ^ 12" one line after 10¹² (`shots/base/content-desktop-03.png`, `-07.png`).
2. **Two lists are both called the three ways out.** Same page. "In brief" and the figure name an interaction, a source and a measurement. The section "Routes out of the linear regime" says "There are three ways out" and lists a higher-order interaction, "Non-Gaussian sources and detectors", and "Boson sampling".
3. **A claim's last clause is argued nowhere.** Same page, claims table, last row: "which is necessary but not sufficient". The phrase occurs only there and in a figure caption; no body sentence says why the ingredient is not sufficient, and the row's one source for it is cited nowhere else on the page. Mapping rows to paragraphs for component G is what exposed this.
4. **Six flags, one row.** Same page: the text marks six passages as Project inference; the claims table has one such row. A reader who audits from the table sees a sixth of the site's own reasoning on the page.
5. **Terms never defined anywhere.** "quadrature" (three times on this page: a figure description, a table header and a body paragraph) and "homodyne" (once, in the claims table) have no gloss on the page and no glossary entry.
6. **A sentence with a missing object.** Same page, "Bell's observation": "that Gaussian measurements cannot violate follows from Bell's argument with the reconstruction".
7. **Table headers are capitalized by the stylesheet**, so the squeezing parameter r is displayed as "R" (`content-desktop-06.png`).
8. **The glossary preview is promised to all and delivered to some.** `docs/index.md`, "How to read it": "Resting the pointer on a citation, a glossary term or a toy-model link shows the entry it leads to." The script switches previews off on touch screens.
9. **A route's name and its length disagree.** `docs/index.md` and `docs/explore/index.md`, "An hour": six pages, about 24,000 words by count of the sources.
10. **Jargon on the first screen of the site.** `docs/index.md`, hero note: entanglement "between two qubits", before any page has said what a qubit is.

---

## Strengths worth protecting

- **The claims tables and the five labels.** They are what makes the audit view possible; this design only makes them reachable.
- **The topic sentences.** Most sections of `linear-equivalence.md` already open with their result ("The classical model is also cheap."). The body is result-first at the informed level, which is why a plain line can be short.
- **The opening of `unity-argument.md`** and other openings that already start from the reader's experience. Do not put a paraphrase above them.
- **The worked-example box.** It is the one existing signal that reliably marks a different register. The technical variant refines it and does not replace it.
- **The additive discipline of the presentation pass**, and the house rule that where a restatement and a page differ, the page governs.
- **The sans and serif division of labor** already declared in the stylesheet. The proposal extends it and does not invent a new one.
- **Candor in the framing text**, such as the Explore page's own admission about its ten-minute route: "You will know what the site concludes and what it could not settle, but not why."
