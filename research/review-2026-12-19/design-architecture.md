# Graduated depth as fixed places: an architecture proposal

Angle: structure and mechanism. This proposal says what the levels are called, how a page declares them, how a reader moves between them within a page and across the site, and how the site signals a reader's level.

**What was read and tested.** Read in full: the home page, the Explore index, `physics/linear-equivalence.md`, `consciousness/unity-argument.md`, `evidence/microtubules.md`, the glossary's opening and the entries this proposal touches, `custom.scss`, `ephemeral.js`, `tools/check_docs.py`, `tools/claims_register.py`, the README and the baseline screenshots. Every Markdown construct below was rendered with kramdown 2.4.0 and its GFM parser (the gems already in the scratchpad build folder), fed from standard input; the HTML shown is that output. A small read-only script measured section features on seven pages (the pilot under "The page, annotated"). The worked example for `physics/linear-equivalence.md` was assembled in memory and tested there; the results are reported with it. Nothing was built, no project tool was run, and no file was written but this one. Three files already in the review folder are cited where they are used: the general reader's report (`persona-general-reader.md`), the physicist's report (`persona-physicist.md`) and the harvest of the site's own plain wordings (`plain-language-harvest.md`).

**Relation to the prototype in the scratchpad.** A prototype there already puts an "In plain terms" box and "In short" lines on the linear-equivalence page. This proposal keeps both and differs in six places: the box has an address and a generated onward link; the depth tag is real text in the line, in italics, not a class on the heading with a bold lead-in; a second tag points general readers into verified text; a level bar and a check line give the specialist and the auditor their entrances; tags are assigned centrally and all furniture is written by a tool that can also strip it; and the "In plain terms" page is compiled from the boxes, not written.

---

## Concept

**Levels are places, not modes.** The page stays one page and the verified text stays one text. Four ways of reading it each get a fixed place on the page, a fixed label and a fixed address, the same on every page. Depth is marked only where it changes. Nothing is hidden, folded or switched, so the page reads the same with scripts off. A reader chooses a level by where they read and which link they follow; the level travels in the link (`#in-plain-terms`), so the site has nothing to remember.

The names a reader sees:

| Level | For the reader who wants | Its place on every content page | Its address |
|:--|:--|:--|:--|
| **In plain terms** | the idea, with no background | the first box under the title; the line "Technical detail, in short" under each technical section; the sections marked "Little background needed" | `#in-plain-terms` |
| **In full** | the argument with its qualifications | the page itself: the reviewed text, unlabeled because it is the default | the page |
| **Technical detail** | exact conditions, derivations, numbers | the sections so marked | the first such heading |
| **Check it** | to verify the work | the line under "Claims and their status", the table, "Try it", "Sources to start with" | `#claims-and-their-status` |

"In plain terms" is the README's own phrase ("In plain terms: can matter that only moves"). "In full" is already the home page's word for the fuller statement of each finding. "Check it" matches "Try it" and the Explore section "Check it yourself". The names are words, never numbers or audience labels: the site already runs five code systems (K1 to K3, L1 to L4, E1 to E6, rungs 0 to 6, m01 to m12) beside five status labels, and a sixth code would cost more than it gave.

Three rules make this buildable by 36 writers working in parallel:

1. **Writers write two kinds of sentence only**: the plain box and the "in short" lines.
2. **One normalizer assigns the depth tags for the whole site**, from a script's screening and a cold read. Writers never choose a tag. The pilot below shows why.
3. **A tool writes all the furniture** (level bar, tag phrases, box footers, onward links, check line) and can strip the layer again. Stripping must return every content page to the baseline byte for byte. That is the proof that nothing verified changed.

Two axes stay apart. How deep a passage goes is shown by position, neutral ink and squared outlines. How firm a claim is stays with the five colored pills. A plain sentence can restate a Contested claim and a technical section can report an Established one. No depth mark in the running text uses a status hue, a pill or a bold lead-in, and no plain text carries a status label in bold.

---

## What each audience does

### (a) The curious general reader

- **Home, first minute.** Reads the hero question, which is already plain. Presses the primary button, "Start in plain terms", or scrolls one screen to the box under the seed sentence: about 110 words that translate the sentence and give the answer. Follows "Next part in plain terms". Eight boxes (home, six parts, the Verdict) are the whole inquiry in about five minutes; the same eight are compiled on one page.
- **Content page, first minute** (arriving on `physics/linear-equivalence.md` from a shared link). Under the title: one row of small links, then the box. Reads it in about 35 seconds and has the page's idea, its limit and what it means for the question. Then takes "Next in plain terms", or scrolls and reads only the "in short" lines, which give the result of each technical section. On pages that have them, "Where to read on" names the sections that ask for the least background. The reader meets "Gaussian" first in the box, where it is glossed, and not first in the lede, where it is not.

### (b) The informed reader from another field

- **Home.** Reads the seven findings as now, opening "In full" for the qualifications. Chooses by background or by question under "Ways in".
- **Content page.** Uses the box as a 30-second advance organizer, then reads the lede and "In brief". In the body, a "Technical detail, in short" line says what a section establishes, so it can be skipped without losing the thread. Unmarked sections are read as they are. "Words and codes on this page" opens a list of the page's terms in plain words without leaving the page.

### (c) The specialist

- **Home.** Takes "Go by your field" to the existing routes for physics, philosophy of mind and neuroscience.
- **Content page.** Ignores the box (one bordered block). "Technical detail" in the level bar jumps to the first technical section; with scripts on, the rail marks every such section. "Check it" jumps to the exact claims with their sources and model keys. The "in short" lines are one muted line each and cost nothing to skip.

### (d) The skeptical auditor

- **Home.** Takes "Check the work" to "Check it yourself", which gains a web page listing every claim by label, so the 65 Project inference rows can be read without cloning the repository.
- **Content page.** "Check it" in the level bar. The line under "Claims and their status" gives the page's review state, the command that prints its claims, and the toy models behind its uncited numbers. The plain layer declares itself: each box ends "where the two differ, the page governs", the page source carries a comment naming the sentences the box draws on, and one tool command removes the layer and reproduces the reviewed file.

### Moving between levels

| From | To | By |
|:--|:--|:--|
| Plain box | the same page in full | reading on: the lede is the next paragraph |
| Plain box | accessible verified text on the page | "Where to read on" links in the box footer |
| Plain box | the next page at the same level | "Next in plain terms" in the box footer |
| Part box | the next part at the same level | "Next part in plain terms" |
| Any technical section | its plain result | the "in short" line directly under the heading |
| Top of page | the first technical section, or the claims | the level bar |
| A term in the text | its meaning | "Words and codes on this page"; a glossary preview (hover, and with the change proposed below, tap) |
| Claims table | all claims on the site | the claims register page |

### How the site signals a level, and why it stores nothing

The level is signalled three ways that need no script: by position (the same place on every page), by label (the same words) and by address (the same anchor). Links carry it across pages. A stored reading mode was considered and rejected. The plain level sits at the top of every page, so there is nothing to scroll to. A mode that folded verified text could separate a caveat from its claim. And `ephemeral.js` promises "No dependencies, no tracking, nothing stored", a property worth keeping. If the owner later wants one preference, the only safe one is "hide the plain layer" for readers who do not want it: it would hide unreviewed additions only, and the level bar would have to show that it was on.

---

## Components

| # | Component | Class | Made by | Carries new claims | In the first build |
|:--|:--|:--|:--|:--|:--|
| 1 | Level bar | `ul.es-levels` | tool | no | yes |
| 2 | Plain box | `blockquote#in-plain-terms.es-plain` | writer; footer by tool | yes | yes |
| 3 | Depth mark | `p.es-mark` with `.es-detail` or `.es-open` | tag by normalizer and tool; gist by writer | `.es-detail` only | yes |
| 4 | Check line | `p.es-check` | tool | no | yes |
| 5 | Words and codes | `details.es-key` | tool, from the glossary | no (copies) | recommended |
| 6 | Claims strip | `p.es-firm` | tool, from the claims table | no (counts) | optional |
| 7 | Glossary plain line | `p.es-gloss` | written once, centrally | yes | yes |

All are blocks inserted between existing lines. None is a heading, so the contents list, the heading anchors and the checker's duplicate-heading test are untouched. All styles use scheme tokens, so they work in the dark and light schemes alike.

### 1. Level bar

**Purpose.** The page's declaration of its levels and the one-click entrances for the specialist and the auditor. The same four items in the same order on every content page.

**Markdown** (written by the tool, directly under the title; on a provisional page, directly under the notice):

```markdown
- [In plain terms](#in-plain-terms)
- [Technical detail](#phase-space-and-the-wigner-function)
- [Check it](#claims-and-their-status)
- [About these levels](../index.md#how-to-read-it)
{: .es-levels aria-label="Ways to read this page" }
```

The second item links to the first section tagged technical. On a page with none it is the fixed text `- Technical detail: none marked on this page`. On the two pages with no claims table (`evidence/anesthesia.md` and `synthesis/open-questions.md`), the third item links to the status page. In the built site the relative-links plugin rewrites the `.md` address in the fourth item, as it does for every existing link.

**HTML.**

```html
<ul class="es-levels" aria-label="Ways to read this page">
  <li><a href="#in-plain-terms">In plain terms</a></li>
  <li><a href="#phase-space-and-the-wigner-function">Technical detail</a></li>
  <li><a href="#claims-and-their-status">Check it</a></li>
  <li><a href="../index.md#how-to-read-it">About these levels</a></li>
</ul>
```

**Look.** One line of small squared outline links under the title, led by a decorative eyebrow. Squared, not pill-shaped, so they cannot be taken for status labels or for the hero buttons.

```scss
.main-content ul.es-levels {
  @include es-sans;
  display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem 0.45rem;
  max-width: none; padding: 0; margin: 0 0 0.75rem;
  font-size: 0.8125rem; line-height: 1.2; color: var(--es-text-3);

  &::before { @include es-eyebrow; margin-right: 0.3rem; content: "Read this page"; }
  > li { margin: 0; &::before { content: none; } }
  a {
    display: inline-block; padding: 0.3rem 0.65rem;
    color: var(--es-text-2); text-decoration: none;
    border: 1px solid var(--es-border-strong); border-radius: 4px;
    &:hover { color: var(--es-ink); background-color: var(--es-surface-2); }
  }
  > li:last-child a { padding: 0.3rem 0 0.3rem 0.2rem; color: var(--es-text-3); text-decoration: underline; border: 0; }
}
```

**Scripts off.** Four working links. **Scripts on.** The same. Hidden in print.

### 2. Plain box

**Purpose.** The page in about a hundred everyday words, before the lede, so the general reader is served before the first technical term. It is also the first stop of a path through the site at this level.

**Markdown.** The writer types the first paragraph. The tool writes the second.

```markdown
> **In plain terms.** Physics in which effects simply add up can still entangle two particles; a spring-like pull between them is enough. Can entanglement made that way do anything ordinary particles could not? ...
>
> A summary of the page below; where the two differ, the page governs. Next in plain terms: [Decoherence and ephemerality](ephemerality.md#in-plain-terms).
{: #in-plain-terms .es-plain }

<!-- plain-terms sources: lede; "The literal question", paragraph 1; In brief 4, 5; "Where this leaves the question", paragraph 1 -->
```

Where the normalizer has tagged sections "Little background needed", the tool adds to the footer: `Where to read on: [Collisions compute: the billiard-ball machine](#collisions-compute-the-billiard-ball-machine) and [Real neurons work through thresholds](#real-neurons-work-through-thresholds) ask for the least background.`

**HTML.**

```html
<blockquote id="in-plain-terms" class="es-plain">
  <p><strong>In plain terms.</strong> Physics in which effects simply add up can still entangle two particles; ...</p>
  <p>A summary of the page below; where the two differ, the page governs. Next in plain terms: <a href="ephemerality.md#in-plain-terms">Decoherence and ephemerality</a>.</p>
</blockquote>
<!-- plain-terms sources: lede; "The literal question", paragraph 1; In brief 4, 5; "Where this leaves the question", paragraph 1 -->
```

**Look.** A neutral card: surface fill, strong border, no accent rule and no tint, so it reads as a different kind of thing from the amber "thread so far" note and the blue worked example. The lead-in becomes a neutral eyebrow. The footer is small sans type above a hairline. The lede below keeps its large type and stays the first verified paragraph.

```scss
.main-content blockquote.es-plain {
  max-width: none; padding: 1.05rem 1.35rem 0.95rem; margin: 0 0 1.9rem;
  font-size: 1em; font-style: normal; line-height: 1.62; color: var(--es-ink);
  background-color: var(--es-surface);
  border: 1px solid var(--es-border-strong); border-radius: 10px;

  > p { max-width: $es-measure; margin: 0; }
  > p:first-child > strong:first-child {
    @include es-eyebrow; display: block; margin-bottom: 0.5rem; color: var(--es-text-2);
  }
  > p:last-child {
    @include es-sans; padding-top: 0.7rem; margin-top: 0.85rem;
    font-size: 0.8125rem; line-height: 1.5; color: var(--es-text-3);
    border-top: 1px solid var(--es-border);
  }
  &:target { border-color: var(--es-accent); }
}

// The lede keeps its style with the bar and the box between it and the title.
.main-content {
  h1 + ul.es-levels + blockquote.es-plain + p,
  h1 + blockquote.notice + ul.es-levels + blockquote.es-plain + p {
    margin-top: 0; font-size: 1.17em; line-height: 1.56; color: var(--es-ink);
  }
}
```

The existing lede rule is `h1 + p`, which stops matching once anything sits between title and lede. The second rule above is required, not optional.

**Scripts off.** A box with working links. **Scripts on.** The same. The status-label script leaves the lead-in alone, because it converts only the five label words. The box border takes the accent when the box is the link target (`:target`, CSS only).

### 3. Depth mark

**Purpose.** To say, at the head of a section, that its depth differs from the page's default, and for a technical section to give its result in one plain sentence. Marks appear only where depth changes. Most sections carry none.

**Markdown.** Two fixed forms, each the first block under the heading line:

```markdown
## Phase space and the Wigner function

*Technical detail, in short.* For free motion and spring-like forces, the quantum description of a system moves exactly as a cloud of classical points would. That alone does not make the state classical.
{: .es-mark .es-detail }
```

```markdown
## Collisions compute: the billiard-ball machine

*Little background needed.*
{: .es-mark .es-open }
```

The italic lead-in and the class are written by the tool from the depth map. The writer supplies the sentence after "in short". The open mark has no sentence, so it adds no claim at all. The same forms go under an H3 that the depth map tags.

**HTML.**

```html
<p class="es-mark es-detail"><em>Technical detail, in short.</em> For free motion and spring-like forces, the quantum description of a system moves exactly as a cloud of classical points would. That alone does not make the state classical.</p>

<p class="es-mark es-open"><em>Little background needed.</em></p>
```

**Look.** A small sans line tucked under the heading, in secondary ink. The lead-in is a squared outline tag in eyebrow type; the open tag is filled with the second surface. No hue. The tag is real text, so it survives on github.com, in reader mode, in the search index and in a screen reader.

```scss
.main-content p.es-mark {
  @include es-sans;
  max-width: $es-measure; margin: -0.1rem 0 1.1rem;
  font-size: 0.875rem; line-height: 1.5; color: var(--es-text-2);

  > em:first-child {
    @include es-eyebrow;
    display: inline-block; padding: 0.14rem 0.45rem; margin-right: 0.45rem;
    font-style: normal; color: var(--es-text-2); white-space: nowrap;
    border: 1px solid var(--es-border-strong); border-radius: 3px;
  }
  &.es-open > em:first-child { background-color: var(--es-surface-2); }
}
```

**Scripts off.** A visible line. **Scripts on.** The rail and the contents list show the same tag beside the section's entry, and the entry's tooltip carries the sentence. About ten lines in `rail()`:

```js
links.forEach(function (link, i) {
  var mark = targets[i] && targets[i].nextElementSibling;
  if (!mark || !mark.classList.contains("es-mark")) { return; }
  link.classList.add(mark.classList.contains("es-detail") ? "es-rail-detail" : "es-rail-open");
  link.title = mark.textContent.trim();
});
```

```scss
.es-rail a.es-rail-detail::after, .es-rail a.es-rail-open::after { @include es-eyebrow; margin-left: 0.4rem; color: var(--es-text-3); }
.es-rail a.es-rail-detail::after { content: "detail"; }
.es-rail a.es-rail-open::after { content: "open"; }
```

**How a tag is assigned.** The tag describes how technical the telling is, not how important the section is. A section that states the page's main result can be tagged technical; its "in short" line then carries the result.

- *Technical detail*: the section's running text (outside worked examples and captions) has a displayed equation that the text does not restate in words, or a table of values, or five or more hits per hundred words against the site's term list.
- *Little background needed*: no equation, no table of values, no code (K, L, E, rung or model number), two or fewer term hits per hundred words, at most one number in exponent notation or with a laboratory unit, and a cold reader can restate the section's point.
- Otherwise no mark.

A script computes the features and proposes. The normalizer confirms each proposal by a cold read, may waive hits for terms the section itself explains, and records every override with a reason in one depth map for the whole site.

### 4. Check line

**Purpose.** The auditor's entrance, placed where the audit happens. It also states on every page that the label is about firmness, not depth, and it gives each page's review state, which five unreviewed pages do not show today.

**Markdown** (tool-written, directly under the heading "Claims and their status"):

```markdown
*Check it.* Each row is one claim this page makes, a label for how firm it is, and what it rests on. The label says how firm a claim is, not how technical. From the repository, `python3 tools/claims_register.py --page physics/linear-equivalence.md` prints these rows; numbers given without a citation come from toy models [m01](../appendix/toy-models.md#m01) and [m10](../appendix/toy-models.md#m10) (to run them, see [Try it](#try-it)). Review state: text independently reviewed; worked example, figures and the plain-terms layer checked once ([what that means](../appendix/status.md#the-presentation-pass)).
{: .es-check }
```

The review state is one of four fixed phrases assigned from `appendix/status.md`: independently reviewed; independently reviewed except a named passage; not independently reviewed; incomplete. The models listed are those the page already links.

**HTML.** `<p class="es-check"><em>Check it.</em> Each row is one claim ... <code>python3 tools/claims_register.py --page physics/linear-equivalence.md</code> ... </p>`

**Look.** A small sans paragraph in a dashed outline, the lead-in as an eyebrow on its own line. Dashed, because it is apparatus, not content.

```scss
.main-content p.es-check {
  @include es-sans;
  max-width: none; padding: 0.8rem 1rem 0.85rem; margin: 0.5rem 0 1rem;
  font-size: 0.8125rem; line-height: 1.55; color: var(--es-text-2);
  border: 1px dashed var(--es-border-strong); border-radius: 8px;
  > em:first-child { @include es-eyebrow; display: block; margin-bottom: 0.3rem; font-style: normal; }
}
```

**Scripts off.** Readable paragraph, working links, a command to copy. **Scripts on.** The model links show their existing previews. `check_docs.py` and `claims_register.py` both skip non-table lines under this heading, so the line does not disturb them.

### 5. Words and codes on this page

**Purpose.** Term help for the reader of the full text, without touching a verified sentence. Links cannot be added inside reviewed text, and on the six pages of the hour route the running text holds 283 links to references and 41 to the glossary (the general-reader report's count). This block is the scripts-off answer.

**Markdown** (tool-written after the contents list; terms are those the page links or uses, definitions are copied from the glossary's plain lines):

```markdown
<details class="es-key" markdown="1">
<summary>Words and codes on this page</summary>

Gaussian state
: An ordinary quantum state whose statistics follow bell curves. [Glossary](../appendix/glossary.md#gaussian-state)

L1
: Linear in the sense that effects add. [Glossary](../appendix/glossary.md#linear)

m10
: Toy model 10: squeezed pairs have a classical model. [Toy models](../appendix/toy-models.md#m10)

</details>
```

**HTML.** `<details class="es-key"><summary>Words and codes on this page</summary><dl><dt>Gaussian state</dt><dd>An ordinary quantum state ... <a href="../appendix/glossary.md#gaussian-state">Glossary</a></dd> ... </dl></details>`

**Look.** One closed line in the existing `details > summary` style; open, a two-column list in the manner of `dl.es-paths` at 0.84rem. Closed by default because it is reference, not content. On wide screens, where the script hides the contents list, it remains as a single line.

**Scripts off.** Native disclosure. **Scripts on.** The same; glossary links inside it preview.

### 6. Claims strip (optional)

**Purpose.** The firmness axis in one line beside the conclusions, for the specialist and the auditor. The physicist's report asks for exactly this, because the claims table "is now at the foot of the page".

**Markdown** (tool-written under the "In brief" list; counts come from the table): `How firm: of this page's 8 claims, 5 are labeled Established, 2 Contested and 1 Project inference. [Claims and their status](#claims-and-their-status)` with `{: .es-firm }`.

**Look.** Small sans line in muted ink under the "In brief" card. The label words are in roman, not bold, so the script does not turn them into pills and the count of bold labels on the page is unchanged. **Scripts off and on.** Static. One cost: the strip's counts are numerals the baseline page may not contain, so the numeral test in the comparison script flags the line. It did so in the test below ("8"). Exempt lines of class `.es-firm` from that test, or leave the strip out.

### 7. Glossary plain line

**Purpose.** One everyday sentence at the head of each glossary entry, and the single source for every gloss used in a plain box. Thirty-six writers glossing "Gaussian" thirty-six ways is the main consistency risk of the plain layer; this removes it.

**Markdown** (in `appendix/glossary.md`, under each entry heading, above the existing text):

```markdown
### Gaussian state

In plain terms: an ordinary quantum state whose statistics follow bell curves.
{: .es-gloss }

A quantum state whose Wigner function is a smooth bell-shaped hump, ...
```

**HTML.** `<p class="es-gloss">In plain terms: an ordinary quantum state whose statistics follow bell curves.</p>`

**Look.** Body serif in primary ink at 1.02em; the existing definition follows in normal text. **Scripts off.** The first line of the entry. **Scripts on.** Previews show the plain line first and then the opening of the full entry (in `readHeading`, take a second paragraph when the first has class `es-gloss`). Previews should also open on a tap: the script now returns early when the device has no hover, so on a phone a glossary link leaves the page.

### Shared

- **One-rule rollback.** `.es-levels, .es-plain, .es-mark, .es-check, .es-key, .es-firm { display: none !important; }` removes the layer from view at once if review finds a problem. `levels.py strip` removes it from the sources.
- **Print.** Hide `.es-levels`; keep the rest.
- **Script.** Three small changes (rail tags, glossary preview, tap). Nothing stored.

---

## The page, annotated

### The skeleton

```text
# Title
[notice, on the two provisional pages]
NEW  level bar                       ul.es-levels            tool
NEW  plain box                       #in-plain-terms         writer + tool
NEW  source comment                  <!-- ... -->            writer
lede                                 (unchanged; first verified paragraph)
thread so far                        (unchanged)
## In brief                          (unchanged)
NEW  claims strip (optional)         p.es-firm               tool
## Contents                          (unchanged)
NEW  words and codes                 details.es-key          tool
## Body section                      (unchanged heading)
NEW  depth mark, only if tagged      p.es-mark               tool + writer
     section text                    (unchanged)
...
## Where this leaves the question    (unchanged; never marked)
## Claims and their status           (unchanged heading)
NEW  check line                      p.es-check              tool
     claims table                    (unchanged)
## Explore further                   (unchanged)
Previous / Next                      (unchanged)
```

Every new block is inserted whole between two existing lines with a blank line on each side. No existing line is edited, moved, wrapped or given a class.

### Applied to `physics/linear-equivalence.md`

**The depth map for this page.** Features are from the pilot script; the term list was improvised for the pilot (the glossary's headwords plus about 130 technical words) and must be fixed before real use.

| Section | Words | Equation or table of values | Term hits per 100 words | Tag |
|:--|--:|:--|--:|:--|
| The literal question | 120 | none | 2.5 | none |
| Phase space and the Wigner function | 224 | equation | 5.4 | Technical detail |
| Gaussian states | 206 | none | 17.5 | Technical detail |
| A classical reconstruction | 175 | none | 5.7 | Technical detail |
| Bell's observation and the measurements that escape it | 244 | table | 8.2 | Technical detail |
| Efficient simulation | 103 | none | 7.8 | Technical detail |
| The paradigm entangled ensembles | 160 | none | 7.5 | Technical detail |
| The discrete parallel | 118 | none | 8.5 | Technical detail |
| Routes out of the linear regime | 232 | none | 6.5 | Technical detail |
| What a classical model does not settle | 175 | none | 2.3 | none |

Eight of ten sections are technical, and none qualifies as "Little background needed". That is an honest reading of this page: the Explore index calls it "the page most likely to tell you something you have not seen put this way" to physicists. A general reader gets the box and eight one-line results, and then the next page. On `consciousness/unity-argument.md` the same rule gives the opposite picture: "The unity of experience" and "Unity of content need not be unity of vehicle" come out as open, one section screens as technical, and two more sit just under the line.

**What the pilot showed about tagging.** The general-reader report names twelve whole sections on four of the pilot's pages as within that reader's reach. The screening found four of them as open (both on `kinetic-and-linear.md`, two on the unity page). It missed six, three of them by a hair: on the Verdict, "How confident, and why" and "What would change this assessment" score 2.5 and 2.1 against a limit of 2. It contradicted the reader twice. "Regeneration" on the hypothesis page has a table of values and screens as technical, though that reader followed its arithmetic. "Entanglement is everywhere" on the unity page screens as technical on its dense first sentence, though its point reached that reader. The screen also over-counts terms a section defines for itself ("microtubule", "tubulin"). A screen proposes usefully and decides badly. Hence rule 2: one normalizer, one depth map, recorded overrides.

**Insertions.** Line numbers are those of the file as it stands.

After line 10 (the blank line under the title):

```markdown
- [In plain terms](#in-plain-terms)
- [Technical detail](#phase-space-and-the-wigner-function)
- [Check it](#claims-and-their-status)
- [About these levels](../index.md#how-to-read-it)
{: .es-levels aria-label="Ways to read this page" }

> **In plain terms.** Physics in which effects simply add up can still entangle two particles; a spring-like pull between them is enough. Can entanglement made that way do anything ordinary particles could not? Not if it starts from ordinary states (the bell-curve kind physicists call Gaussian) and is measured by position and momentum. Then a cloud of points moving like ordinary particles, plus a limit on what an observer may know, gives exactly the same results. The match shows what such measurements can prove, not what is really there. Going further takes an extra ingredient, such as counting photons, which is needed but guarantees nothing. On this site's reading, that narrows the case for entanglement and does not refute it.
>
> A summary of the page below; where the two differ, the page governs. Next in plain terms: [Decoherence and ephemerality](ephemerality.md#in-plain-terms).
{: #in-plain-terms .es-plain }

<!-- plain-terms sources: lede; "The literal question", paragraph 1; In brief 4, 5; "Where this leaves the question", paragraph 1 -->

```

The box is 117 words in seven sentences, the longest 23 words. It has no numeral, no code and one glossed term. Its four moves: the question (sentences 1 and 2), the finding (3 and 4), the limit (5 and 6), the meaning (7). All three conditions of the lede survive: made by linear dynamics ("made that way"), from Gaussian states, measured in positions and momenta. "Exactly" is inherited from the lede's "exact classical model". The last sentence restates a paragraph labeled Project inference and says so with the site's own phrase.

After line 37, `## Phase space and the Wigner function`:

```markdown

*Technical detail, in short.* For free motion and spring-like forces, the quantum description of a system moves exactly as a cloud of classical points would. That alone does not make the state classical.
{: .es-mark .es-detail }
```

After line 47, `## Gaussian states`:

```markdown

*Technical detail, in short.* Linear dynamics keeps ordinary, bell-curve (Gaussian) states that way. A pair of them can be entangled without limit, yet classical points match it on a standard entanglement test, which on this site's reading cannot exclude a classical model.
{: .es-mark .es-detail }
```

After line 65, `## A classical reconstruction`:

```markdown

*Technical detail, in short.* Ordinary particles, plus a limit on what can be known about them, match Gaussian quantum mechanics prediction for prediction, teleportation included. The model stops short of Bell-test violations and exponential speed-up, and its authors call it a foil.
{: .es-mark .es-detail }
```

After line 74, `## Bell's observation and the measurements that escape it`:

```markdown

*Technical detail, in short.* Whether a classical model exists depends on what is measured too. By position and momentum, the standard entangled Gaussian pair stays within the bound every local classical model obeys (one claimed exception is disputed); by counting photons, it does not.
{: .es-mark .es-detail }
```

After line 95, `## Efficient simulation`:

```markdown

*Technical detail, in short.* The classical model is also cheap: an ordinary computer can follow such a system however entangled it becomes, so entangling it buys no speed-up.
{: .es-mark .es-detail }
```

After line 99, `## The paradigm entangled ensembles`:

```markdown

*Technical detail, in short.* The founding laboratory "entangled ensembles", clouds of about a million million atoms at room temperature, hold entanglement of this Gaussian kind. Two leading exceptions were each made with a single photon.
{: .es-mark .es-detail }
```

After line 105, `## The discrete parallel`:

```markdown

*Technical detail, in short.* An aside on quantum computers: a restricted family of circuits is likewise easy to simulate however entangled. The likeness is an analogy, and there, unlike here, easy to simulate does not mean free of Bell violations.
{: .es-mark .es-detail }
```

After line 111, `## Routes out of the linear regime`:

```markdown

*Technical detail, in short.* Three routes lead past the classical model: an interaction more complex than a spring's; single-photon sources with detectors; or photons sent through a linear network and counted. The last two keep the dynamics linear.
{: .es-mark .es-detail }
```

After line 135, `## Claims and their status`:

```markdown

*Check it.* Each row is one claim this page makes, a label for how firm it is, and what it rests on. The label says how firm a claim is, not how technical. From the repository, `python3 tools/claims_register.py --page physics/linear-equivalence.md` prints these rows; numbers given without a citation come from toy models [m01](../appendix/toy-models.md#m01) and [m10](../appendix/toy-models.md#m10) (to run them, see [Try it](#try-it)). Review state: text independently reviewed; worked example, figures and the plain-terms layer checked once ([what that means](../appendix/status.md#the-presentation-pass)).
{: .es-check }
```

The eight lines run from 24 to 40 words. Three points about them are worth carrying into the brief.

- The Gaussian-states line carries a hedge ("on this site's reading") because the sentence it restates is labeled Project inference. The Bell line carries "(one claimed exception is disputed)" because the section's own caveat qualifies what the line asserts.
- The paradigm-ensembles line writes 10¹² as "a million million": the page's number, in words.
- A first draft of the discrete-parallel line said the likeness "is only an analogy" *because* simulable does not mean local there. The page gives a different reason ("not a statement about nonlinearity"). A connective is a claim. The rule against unsourced "so" and "because" exists for this.

Optional, after line 23 (the last "In brief" bullet): `How firm: of this page's 8 claims, 5 are labeled Established, 2 Contested and 1 Project inference. [Claims and their status](#claims-and-their-status)` with `{: .es-firm }`.

Recommended, after line 29 (`{:toc}`): the "Words and codes" block. For this page the tool would list Gaussian state, Wigner function, squeezed state, epistemic restriction and Bell nonlocality (the five the page links), nat and Hamiltonian (used and not linked; both need new glossary entries), and the codes L1, rung 4, m01 and m10.

**On other kinds of page**, two lines to show the tone, both for the normalizer and a reviewer to confirm:

- `consciousness/unity-argument.md`, "Quantum holism in the philosophy of physics": *Technical detail, in short.* That an entangled state is not a list of its parts' states is common ground; whether that makes it one thing is disputed among philosophers of physics.
- `evidence/microtubules.md`, "Ultraviolet superradiance": *Technical detail, in short.* Microtubules gave an ultraviolet glow about 1.4 times that of the free molecule. Classical coupled oscillators give the same effect, so on this site's reading it is no evidence of entanglement.

**The worked example, tested.** The insertions above, with the optional strip and a two-entry "Words and codes" block, were applied to a copy of the page held in memory and put through four tests. The comparison with the file as it stands is insert-only: twelve insertions, no line removed or altered. The citation keys and the bold status labels are the same. Rendered by kramdown before and after, the two HTML documents are identical once the added elements are removed, and the contents list is identical without removing anything. The only numeral new to the page is the "8" in the optional claims strip. The additions come to 662 words on a page of about 3,570.

---

## Site-level

### Home page

1. **Four doors in the hero**, one per way of reading:

   ```markdown
   [Start in plain terms](in-plain-terms.md){: .es-primary } [Follow the argument](question/index.md) [Go by your field](#ways-in) [Check the work](explore/index.md#check-it-yourself)
   {: .es-actions }
   ```

   The general-reader report found that all three present buttons lead "somewhere that does not serve" a newcomer. Making plain terms the primary door is a judgment: the specialist will find a door without help, and the newcomer will not.

2. **A plain box under the seed sentence**, the same component as on every page, so the odd sentence and its translation sit together:

   ```markdown
   > **In plain terms.** The sentence above asks whether matter that only moves, and whose effects only add up, can give rise to consciousness, or whether consciousness needs [entanglement](appendix/glossary.md#entanglement). Parts that never affect one another cannot give rise to it on any theory reviewed here. Neuroscience pictures the brain as parts that act on one another in closed loops, with effects that do more than add up. That picture has the evidence so far, though not proof that it is enough. Entanglement by itself would not be enough either, on this site's reasoning; no study has found it at work in a living brain, and none has ruled it out. The question is open.
   >
   > A summary of the seven findings below; where the two differ, they govern. Next part in plain terms: [The question](question/index.md#in-plain-terms). All eight parts on one page: [In plain terms](in-plain-terms.md).
   {: #in-plain-terms .es-plain }
   ```

   It is about 110 words, built from findings 1, 2, 4 and 7 and the hero's plain wording of "kinetic and linear". Finding 2 says the parts "interact nonlinearly in closed loops"; the box keeps both conditions, the second as "effects that do more than add up". It links the glossary for entanglement and offers no picture of it, in keeping with the rule on analogies below.

3. **"The short answer"** keeps its seven findings and their "In full" folds. Its opening sentence should name the three depths now present: the box above, the short statement, the full one.

4. **"Ways in" gains a first group, by depth:**

   ```markdown
   In plain terms, in five minutes
   : Read the box near the top of this page, then follow "Next part in plain terms": eight boxes, ending at the [Verdict](synthesis/verdict.md#in-plain-terms). Every page has a box of its own if you want to slow down anywhere.

   In full, in order
   : Start at [The question](question/index.md) and follow "Next" at the foot of each page. A section marked "Technical detail" can be taken from the line under its heading.

   Technical detail, by field
   : Pick your field below. On each page, "Technical detail" under the title goes to the first section so marked, and "Check it" to the exact claims and their sources.

   Checking the work
   : Start at [Check it yourself](explore/index.md#check-it-yourself) and the [claims register](appendix/claims.md).
   {: .es-paths }
   ```

5. **"How to read it" becomes two legends**, depth first and firmness second, with one sentence between them:

   ```markdown
   Every content page can be read four ways. They are places on the page, the same on every page, not separate versions.

   - **In plain terms** The first box under the title, and the line under each technical section. Written last, as a summary. Where it and the page differ, the page governs.
   - **In full** The page itself: the text as drafted, checked against its sources and reviewed. Everything else on the page is an aid to it.
   - **Technical detail** Sections marked with those words give exact conditions, derivations and numbers. The line under the heading says what each establishes.
   - **Check it** The table of claims near the foot of each page, with the commands, models and sources to check it by.
   {: .es-legend .es-legend-levels }

   How deep a passage goes and how firm a claim is are different things. A plain sentence can restate a contested claim; a technical section can report a settled one. Firmness is marked by five labels:
   ```

   The legend for levels takes neutral squared tags in the first column, not pills.

6. **"What this is"** gains one sentence on the plain layer: when it was added, that it summarizes and does not add, and how far it was reviewed.

### One compiled page: "In plain terms"

The prototype has a stub for this page. It should be compiled, not written: the home box, the six part boxes and the Verdict's box, in order, each under its part's title with two links ("this part in full", "its pages in plain terms"). `levels.py compile` writes it and `levels.py check` verifies that its text equals the boxes. That gives the general reader about 800 words on one page and adds no claim that is not already in a box. It needs one line in the checker's list of non-content pages.

### Part index pages

1. A plain box under the part's question, drawn from "What this part establishes". For Physics:

   ```markdown
   > **In plain terms.** Physics can settle part of the question outright. Things that only move, and never act on one another, create nothing new between them. Let them act in the simplest way, so that effects only add up, and they can become entangled. But when that entanglement starts from ordinary states and is measured in position and momentum, ordinary particles copy it exactly. What they cannot copy needs an extra ingredient, which is necessary and not sufficient. And in warm matter the interactions that create entanglement also disperse it, so entanglement kept inside a living brain would mostly be short-lived.
   >
   > A summary of this part; where the two differ, its pages govern. Next part in plain terms: [Consciousness](../consciousness/index.md#in-plain-terms). Page by page: [What kinetic, linear dynamics can and cannot do](kinetic-and-linear.md#in-plain-terms).
   {: #in-plain-terms .es-plain }
   ```

2. Each card gains a second link, "In plain terms", to the page's box. The card styles already keep "Links other than the title" clickable above the stretched title link.

### Explore

- "Reading paths" gains the same first group, by depth, with fuller wording.
- Two generated lists: "The plain-terms path" (every box in reading order, grouped by part) and "Sections that ask for little background" (every open-tagged section, in reading order). The second is the newcomer's route through verified text that the general-reader report asks for, produced from the depth map instead of by hand.
- "Check it yourself" gains the claims register page and a fifth route: how to remove the plain layer and confirm that the reviewed text is unchanged.

### Glossary

- A plain line at the head of each of the 69 entries (component 7).
- New entries for words used throughout and defined nowhere. Both reader reports and the harvest name them: classical, quantum, qubit, superposition (both senses), spin, degrees of freedom, Hamiltonian, nat, witness, collapse; and short entries for the site's own devices (seed question, rung, E1 to E6, model numbers, status label, reading level) so that "Words and codes" has something to point to.
- A "Start with these" list at the top, of about ten words.
- The introduction says that each entry opens in plain terms and that the plain boxes take their glosses from those lines.

### Appendix, sidebar, tools

- **`appendix/claims.md`, the claims register**, generated by `claims_register.py` with a new `--markdown` option: every row of every claims table, grouped by label, each linked to its page. It copies verified rows and adds nothing.
- **Methodology and status** each gain a section, "The plain-terms layer", on the pattern of "The presentation pass": what was added, what it left unchanged, how it was checked, what that leaves.
- **Toy models page**: under each model, a folded "Specification" block compiled from the model's docstring, which a second agent already reviewed with the code. This is the specialist's missing step from a number to its definition. It is compilation, not new writing.
- **Sidebar footer** (`_includes/nav_footer_custom.html`): add "How to read this site", linking to the home legend, so the legend is one click from every page on any screen.
- **`tools/levels.py`** (new, standard library): `scan` prints section features and proposed tags; `apply` writes the furniture from the depth map and the reading order; `check` enforces every rule under "Writing rules" and "Checks" that a script can test; `strip` removes the layer; `text` prints all new sentences for review; `compile` writes the one-page view.

---

## Writing rules

### For every new sentence

1. **Source.** Say only what the page says. Each sentence must be traceable to a sentence on the same page. Nothing from outside the page, not even from another page of the site, except a gloss copied from the glossary's plain line.
2. **Strength.** Never stronger than the source: the same verb or a weaker one, the same quantifier or a narrower one. An absolute word (exactly, every, never, cannot, all, always, no) may be used only if the source sentence has it.
3. **Conditions.** Count the conditions in the source ("made by linear dynamics", "from Gaussian states", "measured in positions and momenta"). Each must survive in plain form. Simplify a condition; never drop one.
4. **Connectives.** "So", "because", "therefore" and "which is why" assert a step. Use one only where the source makes the same step.
5. **Hedges.** See the table below.
6. **Numbers.** None by default. A number may appear only if the page has it, at the same value, and at most two in a box and one in a line. Write it in words where the page's figure allows. No symbols, no exponents, no unit abbreviations, no codes.
7. **Terms.** The brief carries one term list (glossary headwords, the missing words above, the code patterns). A box may use three listed terms and a line two. In a box each is glossed in the same sentence with the glossary's plain line or a house phrase. Say "ordinary" where the page says "ordinary" or uses "classical" of particles; use "classical" at most once in a box, beside "ordinary".
8. **No apparatus.** No citation, no link to the reference list, no bold except the box's opening words, never a status label in bold. At most one person's name in a box, and only when the page is about that person's work.
9. **Voice.** Present tense. "This site" for the project, never "we" or "I". The first sentence is about the world or the reader's question, never about the page. No box opens "This page".
10. **Mechanics.** A blank line before and after every inserted block. The class line sits directly under its block. Never insert inside an existing blockquote, list or table, or between a block and its existing class line. No vertical bar, no doubled brace, no dollar sign, American spelling, and not the words "this brief" (the checker flags all of these). Do not alter an existing line, not even its trailing spaces.

### The plain box

- **Length.** 70 to 120 words in the writer's paragraph; no sentence over 30 words.
- **Shape.** Four moves in order: the question the page puts, in the reader's terms; what it finds; what the finding does not show, or where it is disputed; what follows for the site's question. The third move is mandatory. It is how the plain level is kept from overclaiming.
- **Sources.** The lede, "In brief" and "Where this leaves the question" first; a body section only when those three lack a plain handle. The comment under the box names the sources used.
- **Glosses.** Copied from the glossary's plain lines, not composed.
- **The footer** is the tool's. The writer does not type it.

### The "in short" line

- **Length.** One sentence, or two when the second is the limit. 40 words at most; aim for 25.
- **Content.** What the section establishes, not what it discusses. Not "This section", not "looks at", "explores" or "covers".
- **Wording.** Prefer the section's own words where they are plain. Change only what a general reader could not follow.
- **Caveats.** If the section holds a caveat on what the line asserts, the line states it. If the statement it restates is labeled Contested, Speculative or Project inference, the line says so in words.
- **Silence is allowed.** A line need not restate every labeled sentence in its section. It must hedge only what it asserts.

### The glossary plain line

At most 20 words. It names the thing; it does not open "A term for". It uses no other glossary term. It reuses the entry's own image where there is one ("Two sealed envelopes"). The entry beneath governs.

### How hedges and status labels carry over

| The source statement is | The plain sentence | Words to use |
|:--|:--|:--|
| Established | may state it flatly, with its conditions | none needed |
| Supported | signals that issues remain | "the evidence points to", "as far as the evidence goes" |
| Contested | says it is disputed | "disputed", "experts disagree", "the evidence is mixed" |
| Speculative | says it is a proposal | "a proposal with no direct evidence so far" |
| Project inference | attributes it to the site | "on this site's reading", "this site's reasoning" |
| examined, not endorsed | keeps the phrase | "examines and does not endorse" |
| conditional | stays conditional | "if ..., it would" |
| an absence of evidence | stays an absence | "no study has shown", never "there is none" |

The label names themselves appear in plain text only in roman and only to point ("labeled Contested in the table below"). Plain text never assigns a label.

### Analogies and images

1. **Reuse; do not invent.** Take an image from the page itself first, then from the harvest list in the review folder, reviewed text before presentation-pass text, and never from the two provisional pages.
2. **One image in a box at most; none in a line** unless the section itself uses it.
3. **An image illustrates a statement and never replaces one.** Delete the image: the box must still say everything it said.
4. **Entanglement gets no positive everyday analogy.** Matched coins, gloves and envelopes are the site's picture of what entanglement is *not*. The harvest calls this a strength, and it is. Use the house phrase "a state of the whole that is not built from states of the parts".
5. **A new image needs central approval**, with its limit stated, and joins the list before anyone uses it.

---

## Checks

### By script, in this order

1. **Round trip.** `levels.py strip`, then compare with the baseline snapshot. Every content page must match byte for byte. This is the strongest test available, and the design exists to make it possible.
2. **Line invariants.** The comparison script already in the scratchpad build folder: no baseline line removed or altered; the same citation keys; the same bold status labels; no numeral in an added line that the baseline page lacks.
3. **Claims unchanged.** `claims_register.py --json` gives identical output before and after.
4. **`check_docs.py`** reports what it reported before: no errors, the two expected warnings.
5. **Structure.** Per content page: one level bar with the four fixed items in order; one box, in its place, with its id; one mark under each section the depth map tags and none elsewhere; tag phrases exact; one check line under the claims heading; every in-page link resolves.
6. **Text.** Word and sentence limits; no bold after the lead-in; no reference link; no code token; term-list hits within the limits; every absolute word in a plain sentence also present in its source passage; a hedge phrase present in the box when the page's table has rows labeled Contested, Speculative or Project inference (a warning for the reviewer, not a failure).
7. **Paths.** "Next in plain terms" links follow the reading order, visit each page once and end at the last page. The compiled page equals the eight boxes.
8. **Idempotence.** `levels.py apply` twice changes nothing the second time.
9. **Rendered comparison.** Build the baseline and the working tree. Remove the classed elements from the working HTML. The `<main>` of each page must equal the baseline's. This catches kramdown side effects that a source comparison cannot see, such as a line absorbed into a neighboring blockquote or a list turned loose.

### By a second reader, never the writer

1. **Sentence trace.** For each sentence of each box and line: its source, its conditions counted, its strength compared, its hedge checked. The comment under the box makes this a bounded task; a line's source is the section beneath it.
2. **Back-translation.** A reader given only the box lists what the page concludes. Compare with "In brief". Anything listed that "In brief" does not support is a fault in the box.
3. **Cold read.** The general-reader persona answers three questions from the box alone: what does the page ask, what does it find, what does it not show.
4. **One long read.** One reader reads all the boxes in path order as a single text of about 4,000 words: the same term always glossed the same way, no page contradicting another, no claim growing from page to page.
5. **Field read.** A physicist, a philosopher and a neuroscientist persona each read the "in short" lines in their field. A line can be faithful to a sentence and still mislead by what it leaves out.
6. **Depth map.** The normalizer signs it; a second reader samples a tenth of the tags.
7. **Record.** The methodology and status pages say what of the layer was reviewed and what was not, before it is published.

Order of work: glossary plain lines first, then the depth map, then three pilot pages (one physics, one philosophy, one evidence) through every check, then the remaining pages in parallel, then the tool, then the checks.

Volume to review: 41 boxes (the home page, six part pages and the 34 pages of the six parts; about 4,000 words); "in short" lines for about a quarter of the sections, going by the pilot's seven pages, so some 60 to 100 lines (about 3,000 words); and about 95 glossary lines (1,500 words). Roughly 8,500 words, between 4 and 5 percent of the site.

---

## Risks and what not to build

### Risks

1. **Primacy.** The box is the first thing most readers will read and the least reviewed text on the page. An error there travels furthest. Hence the narrow source rule, the mandatory limit, the comment, the second reader, the footer sentence, and the one-rule rollback. This is the largest risk in the design.
2. **A taller top of page.** Lede, thread, "In brief" and contents already stack; the general-reader report counts "more than two full screens" on a phone before the body. This design adds one box and one line of links. Give the thread note a lighter form in the same pass, so that the page has two cards above the contents, not three.
3. **Monotony on technical pages.** Eight sections in a row marked "Technical detail" on the linear-equivalence page is honest and repetitive. The lines earn their place there; the tag is the cost.
4. **Tag drift.** Left to 36 writers the tags would not agree, and the pilot shows a script alone gets them wrong. Central assignment is not optional.
5. **Gloss drift.** Without the glossary's plain lines as the one source, each term acquires several meanings.
6. **Faithful to a flaw.** A plain line must follow its section. Where the verified text is inconsistent (see defect 3), the plain layer will show it, and where the text overstates, the line must not repeat it. The physicist's report lists such places; reviewers of lines should have that list beside them.
7. **Upkeep.** If a heading changes, the level bar and the footers must be regenerated. That is one command, and the checker should fail until it is run.

### What not to build

1. **A level switch, tabs, or folded sections for verified text.** A hidden caveat is a separated caveat, the page would differ with scripts off, and the gain is small because the plain level is already at the top.
2. **A stored reading level, or automatic scrolling to one.**
3. **Separate plain versions of pages, or a hand-written plain essay.** Two texts drift. Compile the one-page view from the boxes.
4. **Depth marks on paragraphs.** Too many decisions, too much noise, and too easy to mark a caveat as skippable.
5. **A line under every heading.** It was considered. It triples the unreviewed sentences and repeats the good topic sentences the pages already have ("The classical model is also cheap."). Mark only where depth changes.
6. **Numbered levels or audience names.** "Level 2" is a sixth code. "Beginner" and "Expert" judge the reader; "In plain terms" and "Technical detail" describe the text.
7. **Depth in status clothing.** No hue, no pill, no bold run-in for depth; no status pills in plain text.
8. **A "stated precisely" tier in this pass.** The physicist's report asks for boxes giving each theorem's hypotheses and conclusion. The need is real, but that is new technical content and must go through the site's verification like body text. The slot is reserved: a block of class `.es-precise` after the mark of a technical section. Until then the specialist's exact statements are the claims table and the compiled model specifications.
9. **Plain text injected by script or by Liquid.** The first fails with scripts off; the checker forbids the second in pages.
10. **Links or glosses added inside verified sentences**, and any rewording of the lede or "In brief" to make them plainer.

---

## Defects found in existing text

Reported separately, as asked. Each was verified against the sources or the screenshots. None was introduced by this proposal, and several touch it.

1. **A unit never explained where it is used.** `physics/linear-equivalence.md`, "The literal question": "A spring-like coupling creates it (0.2782 nats for two particles". The page never says what a nat is, the Explore route for physicists starts on this page, and the glossary has no entry for it; the word is explained only inside "Entanglement entropy".
2. **Exponents shown with a caret.** Same page, the worked example "Reading the entanglement test": "each spread is e^(−2r)" renders as written, caret included (`content-desktop-03.png`), while "e²" two sentences later is typeset. In "The paradigm entangled ensembles" a quotation has "10^12 atoms" beside "about 10¹² atoms each" in the same paragraph.
3. **Two different lists of "three ways out".** Same page. "In brief" and the figure give "a higher-order interaction, a non-Gaussian source, or a measurement such as photon counting". The section "Routes out of the linear regime" gives "A higher-order interaction", "Non-Gaussian sources and detectors" and "Boson sampling". The plain box follows the first and the line under the section follows the second, so the difference will become visible.
4. **Five unreviewed pages look reviewed.** `synthesis/thread.md`, `synthesis/constellation.md`, `beyond/sun.md`, `beyond/wu-li.md` and `consciousness/strange-loops.md` carry no notice, though `appendix/status.md` says of them "no independent reader has seen any of it". Only the two pages with a front-matter status show their state. The check line's review state closes this gap.
5. **The site's accent is the color of one status label.** `_sass/color_schemes/ephemeral.scss`: accent ink `#ecbd62`, Project inference ink `#e6b450`. "The thread so far", "In brief" and the Project inference pill read as one color (`content-desktop-01.png`, `content-desktop-03.png`). Furniture borrows the look of the label that means "check this first". This is why the depth layer above uses neutral ink only.
6. **An instruction that fails on touch screens.** `index.md`, "How to read it": "Resting the pointer on a citation, a glossary term or a toy-model link shows the entry it leads to." `ephemeral.js` returns early when the device has no hover, so on a phone a glossary link leaves the page.
7. **Status pills stretch in the home legend.** `index.md`, "How to read it" (`home-desktop-06.png`): each pill fills the whole first column, because the inline-block label becomes a grid item in `ul.es-legend > li`.
8. **Table headers capitalize symbols and units.** `content-desktop-06.png`: the squeezing parameter r is shown as "R" and "(nats)" as "(NATS)", because `thead th` takes the eyebrow style.
9. **A sentence about the skeleton that the pages do not meet.** `index.md`, "How to read it": "Each content page opens with its conclusions and ends with a table of its main claims." Every content page ends with "Explore further" after the table, and `synthesis/open-questions.md`, the last stop of the ten-minute route, has neither an "In brief" nor a claims table.
