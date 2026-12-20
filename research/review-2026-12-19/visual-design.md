# Visual design review: EphemeralSentience

A critical review of the site as rendered in its default dark scheme at 1440 px and 390 px, with proposals for its aesthetics, its narrative and the way it shows depth to different readers. Written 19 December 2026.

## What I looked at, and what I could not see

I looked at all 39 captures in `shots/base/` and read the six style and script files named in the brief. Read-only, I also used `docs/index.md`, `docs/physics/linear-equivalence.md`, `docs/physics/index.md`, the top of `tools/make_figures.py`, the compiled stylesheet and pages of the review build (for the theme's own rules and the emitted markup), and the five light-scheme test captures in `shots/light/` (for the section on light and dark only). Sizes and positions below were measured from the PNG pixels. Contrast ratios use the WCAG 2 formula, with every tint composited over the ground it sits on.

Three limits matter for how far to trust what follows.

- Each capture set is one very tall frame cut into tiles, so nothing scrolls. I could not see the rail's current-section marker, the progress line, the citation previews, the figure lightbox, an opened "In full", or the phone menu. Those are judged from the code and marked "from code".
- No capture shows a table at phone width, and the content-page set stops at "The discrete parallel", so "Claims and their status" and "Explore further" are judged from the Verdict's table and from the code.
- The empty tiles at the end of the home sets (`home-desktop-07`, `-08`, `home-phone-05`, `-06`) are spare frame height. They are not a page fault.

The captures show macOS faces: Charter for text, Iowan Old Style for headings, the system sans for furniture. Windows and Android show other faces, which I could not see.

## First impression

In a sentence: it looks like the documentation for a software library, re-set in a book face and dimmed to a warm black. The work is careful and consistent. Its visual genre, though, is "docs", and what it holds is one argument across 52 pages, meant to be read by four kinds of reader.

**What feels designed**

- The palette. Warm near-blacks, off-white text at 12.8:1 that does not glare, and one amber accent.
- The mark (a whole ring overlapping a broken one) and the hero chart, which the home page describes as "the site's name as a graph" (`docs/index.md`, hero note). Both are ideas, not decoration.
- The reading face and its leading, and the balanced headings ("When entanglement / has a classical model").
- The numbered findings on the home page, the five status labels with a claims table on every page, and the "thread so far" note. Few publications show their own confidence this plainly.
- Figure cards drawn in the page's own surface colours, each with a long text alternative.

**What feels like a documentation theme with a skin**

- The frame: a tree of navigation with chevrons, a search field over the column, a breadcrumb, "Back to top".
- One container for everything. In brief, tables, figures, callouts, cards, the pager, buttons and previews all use a 1 px `#2c2c2a` edge, a 10 px radius and a `#1a1a19` fill. On a content page the reader meets box after box (thread, In brief, figure, table, worked example) and can tell summary from evidence from aside only by an 11 px label.
- Blue. Of the site's 5,608 links, 59% are citations, glossary terms and toy-model references (2,892, 267 and 127), all in the same blue as navigation. In practice the palette is blue on black, which is how every dark documentation site looks. The amber is outnumbered.
- The phone layout, which is the desktop layout at 87.5% size.
- The home page, which is the repository README laid out vertically: under the hero, six sections of equal width with headings of equal size.

**Against the best long-form reading on the web**

- Size and measure. Medium's article page uses the same Charter at about 20 px on a column of about 680 px. This site sets it at 17.5 px on 688 px, which gives about 86 characters to the line.
- The opening. The best long-form pages open with a headline and a standfirst of 25 to 40 words. A content page here opens with three summaries in a row (lede, thread note, In brief) with a median of 264 words before the contents list, and none of the three is written or marked for the general reader.
- Apparatus. Works in Progress, Gwern and Distill keep citations quiet (sidenotes, small marks, previews). Here a page such as `physics/linear-equivalence.md` has 63 blue underlined citations in about 3,700 words, one every 59 words.
- Pacing. Pages have a median of 11 sections and about 4,500 words, and nothing varies between the sections except boxes. There are no sidenotes, section gists or part identities.
- Figures. The best explanatory sites redraw or reflow figures for a phone. Here 81% of the text inside the figures renders at 5.5 px or less on a phone.
- Scheme. Nearly all of them offer light, and most default to it.

Where the site already competes with the best: the status labels and claims tables, the provenance of every number, and the text alternatives.

## Typography

Measured from the captures:

| Element | 1440 px | 390 px |
|:--|:--|:--|
| Body (Charter) | 17.5 px on 29.4 px; measure 688 px, about 86 characters | 14.9 px on 25 px; 362 px, about 54 characters |
| Lede (`h1 + p`) | 20.5 px on 32 px; 8 to 11 lines | 17.4 px on 27 px; 13 lines on the sample page |
| H1 (Iowan, weight 500) | 46 px; home 56 px | 31.5 px; home 33 px |
| H2 (Iowan, weight 600) | 27 px | 21 px |
| H3 | 20 px | 16.6 px |
| In brief, callout text | 17.0 px, 16.8 px | 14.4 px, 14.3 px |
| Reading paths, buttons, pager (sans) | 15 px | 13.1 px |
| Card descriptions, legend, contents (sans) | 14 px | 12.25 px |
| Tables, captions (sans) | 13.5 px | 11.8 px |
| Status label inside a table | 12 px | 10.5 px |
| Label style (capitals, +0.09em) | 11 px | 9.6 px |
| Text inside figures | 10.2 to 12.1 px; hero 8.5 and 9.9 px | 5.0 to 6.0 px; hero 4.2 and 4.9 px |

What is off, and by how much:

1. **The measure is about 15% too long.** `$es-measure: 43rem` at 17.5 px gives 86 characters ("Linear dynamics does create entanglement; the question is whether that entanglement" is 83 characters in 660 px). Comfortable reading sits between 60 and 75. The 1.68 leading compensates, but over 4,500 words it tires. Set the body to `1.1875rem` (19 px) from 50rem up, the measure to `40rem` (640 px) and the leading to 1.6. That gives about 74 characters on 30.4 px lines.

2. **On a phone everything is 12.5% smaller than specified.** The theme sets `html { font-size: 0.875rem !important }` below 31.25rem, so every `rem` in `custom.scss` is 14 px there. Body text is 14.9 px where the platform norm is 17 px. Labels are 9.6 px. Tables and captions are 11.8 px. One rule fixes it (change 1 below).

3. **The lede style fits a standfirst and the ledes are abstracts.** `h1 + p` is 1.17em in the brightest ink, a style for 25 to 40 words. The ledes have a median of 70 words; 17 of 51 exceed 80 and 9 exceed 100. The Verdict's is 129 words and runs 11 lines at 1440 px (`verdict-desktop-01`). At that length large type stops signalling "start here" and becomes a slab, and two more summaries follow it. "Showing depth" below proposes what should take the lede's place.

4. **There are more than twenty sizes, and several differ by less than the eye can use.** Body 17.5, In brief 17.0, callouts 16.8 and "In full" text 16.6 px read as inconsistency, not hierarchy. So do 15, 14, 13.5 and 13 px in the sans. There are six line-heights between 1.56 and 1.68. A working scale needs eight steps: 12, 13, 14, 15, 19 (17 on a phone), 22, 29 and 48 px, with In brief and callout text at body size, and four line-heights: 1.6 for text, 1.45 for large text, 1.5 for small sans, 1.15 for display.

5. **The line between serif prose and sans furniture is drawn in the wrong place.** The principle is right. But the sans at 13.5 to 15 px in the secondary colour carries real reading: 122 tables (including "The verdict by reading", which is the site's answer, at 13.5 px in columns of about 28 characters), every reading path, every card description and every caption. Set table text at `0.9375rem` (15 px) in `--es-text`, captions at `0.875rem`, and the sentences in cards and reading paths in the serif at `1rem`.

6. **One label style does twelve jobs at the smallest size on the page.** The 11 px capitals mark the kicker, breadcrumb, In brief, callout labels, table heads, pager, card numbers, rail title, Contents, H4, the Explore-further subheads and preview kinds. Raise it to `0.75rem` (12 px) with `letter-spacing: 0.07em`, and stop applying capitals to table heads, where they change symbols (see Defects).

7. **The heading scale is weak at the bottom and heavy in one place.** 46, 27 and 20 px over a 17.5 px body are ratios of 1.70, 1.35 and 1.14: H3 is only 2.5 px above the text. With a 19 px body use H3 `1.375rem`, H2 `1.8125rem`, H1 `3rem`. The seven finding headlines on the home page are 21 px at weight 600 and run to three lines; the fourth is 32 words, beginning "Entanglement alone is not enough, on this site's reasoning" (`docs/index.md`, "The short answer"). Bold serif at that size suits a dozen words. Set these at weight 500.

8. **Numerals are not what the stylesheet asks for.** `.main-content` requests `oldstyle-nums`. Charter on macOS has none, so the captures show lining figures (the digits of "0.2782" measure 12 px, the capital height). Other faces in the stack have them (Cambria and Georgia do), so numerals will differ by platform. For prose full of "1.52 × 10¹³" lining figures are the better choice. Ask for `lining-nums proportional-nums` in text and `tabular-nums` in worked examples, so every platform agrees.

9. **Each platform gets a different pair of faces, and the Windows pair is the weakest.** On Windows `$es-display` resolves to Palatino Linotype (it precedes "Sitka Heading") while `$es-serif` resolves to Sitka Text: a calligraphic display over a sturdy text face. Put "Sitka Heading" before "Palatino Linotype" so Windows gets one family at two optical sizes. This needs a look on a Windows machine before it ships.

10. **Figure text is the smallest text on the site and sits in its most prominent pictures.** Of 1,151 text elements in the 31 figures, 81% are set under 12 units in a 760-unit drawing. The hero is drawn 1000 units wide and shown at 736 px, so its labels render at 9.9 and 8.5 px on a desktop and under 5 px on a phone.

Worth keeping as it is: `text-wrap: balance` on headings, the 1 px underlines at 0.18em, tabular lining figures in tables, and the italic of the seed-question quotation.

## Color and contrast

### Text and background pairs

| Pair | Dark | Light |
|:--|:--|:--|
| Body text on page / card / sidebar | 12.78 / 11.98 / 13.19 | 13.27 / 13.98 / 12.58 |
| Heading ink on page / card | 16.17 / 15.15 | 18.20 / 19.17 |
| Secondary text (`--es-text-2`) on page / card / sidebar | 8.95 / 8.39 / 9.24 | 7.34 / 7.73 / 6.96 |
| Muted text (`--es-text-3`) on page / sidebar / card / table head | 5.60 / 5.77 / 5.24 / 4.80 | 4.78 / 4.53 / 5.03 / 4.53 |
| Link on page / card / thread callout | 8.25 / 7.73 / 7.26 | 6.13 / 6.46 / 5.69 |
| Accent text (`--es-accent-ink`) on page / card | 10.64 / 9.97 | 5.69 / 6.00 |
| Primary button label on the accent | 8.96 | 4.97 |
| Accent as a mark on page / card / sidebar | 8.84 / 8.28 / 9.11 | 3.51 / 3.69 / 3.32 |

### The five status labels (label text on its own tinted pill)

| Label | Dark: on page / in a table / inside a worked example | Light: same three grounds |
|:--|:--|:--|
| Established | 7.42 / 6.87 / 6.71 | 5.39 / 5.67 / 5.01 |
| Supported | 6.95 / 6.44 / 6.23 | 5.30 / 5.56 / 4.93 |
| Contested | 6.90 / 6.45 / 6.35 | 5.12 / 5.36 / 4.75 |
| Speculative | 7.52 / 6.95 / 6.81 | 6.67 / 6.99 / 6.21 |
| Project inference | 8.00 / 7.40 / 7.22 | 5.83 / 6.10 / 5.42 |

### Callout labels, body text and links on each tinted ground

| Callout | Dark: label / text / link | Light: label / text / link |
|:--|:--|:--|
| Worked example | 7.55 / 11.70 / 7.55 | 5.67 / 12.27 / 5.67 |
| The thread so far | 9.37 / 11.26 / 7.26 | 5.28 / 12.32 / 5.69 |
| Provisional page | 7.50 / 11.83 / 7.63 | 5.43 / 12.41 / 5.73 |
| Note | 8.12 / 11.60 / n/a | 6.78 / 12.25 / n/a |
| Try it (defined, never used) | 8.18 / 11.76 / 7.58 | 5.66 / 12.44 / 5.74 |
| Questions to take further (defined, never used) | 8.28 / 11.61 / 7.49 | 7.19 / 12.16 / 5.61 |

### Every pair under the thresholds

Text under 4.5:1:

- The search placeholder. It is unstyled, so the browser's `#757575` shows: 4.03:1 on the dark page and 4.26:1 on the light one (both sampled from captures).
- Muted text on raised cards inside the dark figures: `#898781` on `#232321` is 4.38:1, at about 10.6 px. The line "A classical ensemble with a limit on knowledge reproduces:" in the gaussian-boundary figure is one case (sampled).
- Nothing else. No text pair that either scheme defines falls under 4.5:1, and no large text falls under 3:1. The closest are muted text on table heads in the dark scheme (4.80) and muted text on the sidebar and on table heads in the light scheme (4.53).

Interface marks and graphics under 3:1:

- Link underlines, drawn at 38% of the link colour: 2.21:1 dark, 1.82:1 light. The underline is the cue that separates a link from the text around it (link against body text is only 1.55:1 dark and 2.17:1 light), so it should reach 3:1. That takes 52% opacity in the dark scheme and 66% in the light.
- Edges and fills of cards, tables and figures: border on page 1.33 (dark) and 1.22 (light); strong border 1.63 and 1.55; card fill against page 1.07 and 1.05; table head against card 1.09 and 1.11. These are decoration and need not pass, with one exception: the two secondary buttons in the hero are told apart from text only by a 1.63:1 edge.
- Status pill edges: 1.85 to 2.11 dark, 1.35 to 1.85 light. The word carries the meaning, so this is acceptable.
- The breadcrumb slash: 1.63 dark, 1.55 light.
- Light scheme only: the left rules of "Try it" (2.44) and "Provisional page" (2.77). Use the ink step of each hue for the rule (5.66 and 5.43).
- Light figures only: series green `#1baf7a` is 2.74:1 and series amber `#eda100` is 2.11:1 on `#fcfcfb`. The script's note says "Both themes were checked with the data-viz palette validator against their own surface" (`tools/make_figures.py`), which evidently covered separation between hues, not contrast with the surface. About `#0f8a62` (4.23) and `#b87400` (3.69) would pass; they need the same separation check.
- The first step of the single-hue ramp, the one meant to recede into the surface: 2.15 dark, 2.06 light.

So the ratios are sound. The contrast problem on this site is size: 4.8:1 text set at 11 px, or at 9.6 px on a phone.

### The amber accent and the blue links together

The two hues are well chosen as a pair: warm against cool, close in lightness (10.6:1 and 8.3:1 on the page), neither garish. The trouble is what each is made to mean.

1. **One palette carries three codes.** The scheme file says "Accent hues are the figures' series colors" (`ephemeral.scss`). So green, blue, orange and amber mean a status (Established, Supported, Contested, Project inference), a kind of callout (Try it, Worked example, Provisional, The thread so far) and, in the diagrams, a family of answer: "the four series colours stand, in order, for the four families of answer" (`tools/make_figures.py`). On the home page the argument map puts an orange bar on "Classical nonlinear organization" and a green bar on "Quantum entanglement". Four sections later the legend teaches that green is Established and orange is Contested. Read with the legend in mind, the map's colours say the opposite of the site's verdict.
2. **Blue means three things.** `$es-blue-ink` and `$link-color` are the same value (`#7db0ee`; `#1c5cab` in light). A "Supported" label, a "Worked example" label and a link are the same colour.
3. **Amber means two things.** The accent is described as "the one warm accent: rules, markers, the current item" (`ephemeral.scss`), and it does that job well on the home page. But "Project inference", the label the legend glosses with "Check it before relying on it", wears nearly the same amber, and it is the most frequent label on the site (236 of 532 uses). The reader's "you are here" colour and the reader's "be careful" colour are one colour.
4. **Blue outnumbers amber by a wide margin**, because citations are blue.

What I would do:

- Give each hue one job. Amber: the reader's place and the plain path (see "Showing depth"). Blue: a link that goes somewhere.
- Take citations and glossary terms out of blue: body colour with a dotted underline (change 7). That removes more than half of the blue from the site and lets the remaining links mean "go here".
- Let status be read from a shape and a word, with hue as a hint: a fill-level mark inside each pill (full, three-quarter, half, empty, and a diamond for Project inference), in the way GRADE marks certainty of evidence in medical reviews. Move Supported off the link blue to a teal (dark: hue `#2aa3b3`, text `#6ccbd6`, 8.05:1; light: hue `#1f8e9c`, text `#0d5e69`, 6.03:1). Take Project inference out of the hue scale, since it says who is speaking and not how firm the ground is: ink on `--es-surface-2` with a dashed 1 px edge in `--es-text-3` (13.9:1).
- In the twelve diagrams, mark the four families with letters or numbers as well as colour the next time the figures are regenerated, so a green bar cannot be read as "Established".

## Layout

### At 1440 px

**The three columns.** The trio is 264 px of navigation, 800 px of reading column (736 px of content after padding) and a 208 px rail, centred with 68 px outside each end. The proportions are good and the rail is the best thing the site adds to the theme's frame. Two problems:

- The rail appears only from 90rem (1440 px), although the trio needs 81.5rem (1304 px). A 1366 px laptop gets no rail and a two-column contents list instead (from code). Set `$es-rail-at: 81.5rem`.
- The three columns start on three different baselines: breadcrumb at y = 92, "Home" in the navigation at 108, "On this page" at 111. Moving the rail to `top: 5.05rem` puts its title on the breadcrumb's baseline.

**Dead space on pages without a rail.** The home page, the index pages (the six parts, Explore, the Appendix) and the Glossary keep the rail's column empty. Content runs from x = 364 to 1100, and 340 px to the right (24% of the window) is blank for the whole page, against 66 px on the left. The navigation and content together are centred on x = 583 in a 1440 px window, so these pages lean left. The space should be used, not removed, because keeping the navigation still between pages matters more than symmetry. Let marked blocks on rail-less pages extend into the rail's column (the `.es-wide` rule under change 11), and compose the home page on the resulting 976 px canvas (see "The home page as a composition").

**The header rule.** It runs from x = 67 to 1131: it starts at the navigation's left edge, passes 31 px beyond the text column and stops 33 px short of the rail. The rail hangs outside the frame the rule draws. Extending `.main` to the trio's full width (change 11) carries the rule to x = 1372, the rail's right edge, and all three columns sit under one line.

**Right edges.** Paragraphs end at 1052 or before; boxed blocks end at 1100. The 48 px difference is too small to read as a deliberate outdent and too large to read as alignment. At the top of the home page it is worse: the first eight blocks end at eight different places (x = 644, 851, 1015, 968, 888, 1099, 1035 and 1048), partly because `.es-hero` sets three maximum widths (46rem, 41rem, 39rem) inside a 46rem column.

**Left edges.** Prose starts at 364. Table text starts at 380, card text at 384, In brief's label and the titles inside figures at 387, callout text at 389, In brief's bullets at 409. The first five of those fall within 9 px of each other without agreeing. Pick one inset for everything boxed (1.5rem), and set tables with no left padding in the first column so their text aligns with the prose.

**Card grids.** `minmax(15.5rem, 1fr)` yields two columns of 361 px in a 736 px column. Five cards (Physics) and three (Explore) leave an orphan in the last row, and rows stretch short cards to the height of long ones. Descriptions run to 53 words of 14 px sans (the Consciousness part). For a part's pages the form is also wrong in kind. The home page says the parts are "written to be read in order" (`docs/index.md`, "Ways in"), each page's "Next" link continues that order, and a two-column grid hides it. See Components.

**Tables.** Every table is stretched to 736 px. The three-column numeric table on the sample page (`content-desktop-06`) puts its numbers 280 px apart with 100 px of empty cell to the left of the first column. Narrow tables should take their natural width.

### At 390 px

**Margins.** 14 px each side (1rem at the phone's 14 px root). Card edges sit 14 px from the glass and card text 31 px in. In brief's bullets start at x = 54 and have 301 px to run in. After change 1, use 20 px margins and drop In brief's side padding on phones.

**The breadcrumb.** Broken: "PHYSICS" and the page title share a line and the slash between them drops to a line of its own at x = 21 (`content-phone-01`). The crumb also repeats, in 9.6 px capitals, the title set in 31 px directly beneath it.

**Tables** (from code; not captured). The theme gives every cell `min-width: 7.5rem`, 105 px on a phone, so a four-column table is at least 420 px wide in a 362 px column and scrolls sideways with no sign that it does. The Verdict's four-column tables hold sentences in 11.8 px type; by my estimate their longest cells would run to 15 lines or more.

**Callouts.** They hold up. The thread note and the worked example keep their left rule and label, and the text inside has 320 px. Their text is 14.3 px, which change 1 raises to 17 px.

**The contents list.** At 390 px it is one column, not two: `columns: 2` begins at 31.25rem (500 px) and applies up to the rail's threshold. On the sample page that is 13 links in 325 px. With a 13-line lede, the thread note and a 22-line In brief above it, the first section heading ("The literal question") arrives at about y = 1,800, more than two screens down. On phones the list could become one swipeable row of 44 px chips (`display: flex; overflow-x: auto; white-space: nowrap`, nested lists hidden). The two-column form at tablet widths fills down the first column and then the second, which is the right order.

**Tap targets.**

| Target | Size now | Aim |
|:--|:--|:--|
| Hero buttons | 34 px high | 44 px |
| "In full" | about 51 by 21 px | 44 px high, full width of the item |
| Contents links | 25 px high | 44 px (as chips) |
| Links in reading paths | 13 px text on a 20 px pitch, several per line | set steps as a list, 44 px rows |
| Breadcrumb link | about 13 px high | replaced by the kicker (change 12) |
| Menu button, pager cards, part cards | 52 px and more | fine |

**Figures.** They scale to 362 px, so the text inside is 5 to 6 px and cannot be read (`content-phone-04`, `home-phone-01`). The lightbox enlarges them, but a phone shows no sign that a figure can be tapped (`cursor: zoom-in` does nothing on touch), and without the script there is no lightbox. See change 9.

**Equations.** The displayed equation is cut at the right edge of the column, mid-expression (`content-phone-03`). The stylesheet intends this: "Displayed equations scroll sideways on a phone rather than overflow the page" (`custom.scss`). But nothing shows the reader that it scrolls. Add a fading right edge.

## Components

**The hero: rethink.** The idea of leading with model output is the site's best visual idea and should stay. As built, the hero gives its largest type to a coined name the header already shows, sets the question at 23 px, and shows a chart whose labels are 8.5 and 9.9 px and which needs a 13 px grey note to be understood. "The home page as a composition" proposes a replacement.

**Buttons: adjust.** Three pills in a row is a product-landing idiom. Keep one primary button, `min-height: 2.75rem`, full width on a phone. Turn the other two into text links with an arrow, since their only boundary is a 1.63:1 edge.

**The findings list: keep, adjust.** The amber numerals and serif headlines are the most editorial thing on the site. On the wider home canvas set each finding in two columns (numeral and headline in five of twelve columns, text and "In full" in seven), which roughly halves the list's height and lets the headlines be scanned down one edge. On a phone run the numeral in with the headline: its 48 px gutter costs 13% of the width. Headlines at weight 500.

**The "In full" disclosures: rethink as the site's depth control.** This is the only device on the site that offers a second level of detail, and it is drawn as a 14 px blue link with the browser's triangle and a target 21 px high. Give it the specialist-detail treatment described under "Showing depth": the depth meter, a label in `--es-text-2`, a 44 px row, and the opened text set off by a dashed rule. Because the home page is framing text, the opened statement could also stop repeating the brief one. At present each "In full" restates its sentences and adds to them, and nothing shows which part is new.

**Cards: adjust on the home page, rethink on part pages.** On the home page, three columns by two rows on the wider canvas, each card gaining the part's opening question in italic and a line such as "5 pages, about 70 minutes". On part pages, replace the grid with a numbered contents list: a row per page with its number, title (serif, weight 600, 21 px), description in the serif, reading time and depth meter. A part is a sequence, and a list shows a sequence where a grid shows a set.

**Reading paths: rethink.** Each path is a sentence with three to six links in it, set in grey sans at 15 px. The eye cannot find the steps. Because Explore and the home page are framing text, write each path as an ordered list and let the stylesheet draw the connectors (`li + li::before { content: "\2192"; }`), with the time and the depth meter at the head of each path. Link text in ink at weight 600, no underline until hover.

**The status legend: fix, then adjust.** In the legend the pills are stretched to the full 9.5rem column whatever the word's length (`home-desktop-06`, `home-phone-04`), because the label is a grid item. Add `.main-content ul.es-legend > li > .es-status { justify-self: start; }`. Then add the fill-level mark and the two hue changes described under Color.

**Status labels in text and tables: keep, adjust.** Keep the pill and the always-present word. In running text the 13.7 px sans pill sits well on the serif line. Inside tables raise it from 12 px to 13 px.

**The In brief card: keep the device, adjust the form.** Its content is the right thing in the right place. As a box it is one more box, and its lines run to 661 px (about 86 characters). Draw it as the page's plain-summary block: no fill and no side edges, a 2 px amber rule above, a 34rem measure, and the new plain opening as its first paragraph (see "Showing depth"). The arrows that serve as bullets suggest that each point follows from the last; the points are parallel, so use a short dash.

**The thread note: keep, adjust.** It is the site's narrative spine (36 of them, median 41 words). But an amber fill, an amber rule and an amber label make it louder than the conclusions that follow it. Remove the fill and the box, keep the 2 px amber rule and the label, and set the text at 0.92em.

**Other callouts: keep.** The worked example is a good component (42 of them). Give it `font-variant-numeric: lining-nums tabular-nums` so its arithmetic lines up, and a neutral label so that blue is left to links. The provisional notice is the best-justified use of colour on the site. `.try`, `.ask` and `.es-stats` are defined and never used: remove them or put them to work (the home page could use `.es-stats`).

**Tables: adjust.** Typography and Layout above give the reasons; in short, sentence-case heads at 13 px, cells at 15 px, natural width, and rules in place of a boxed grid (change 10). A rule worth adopting across the site: a box means something you can click (cards, pager, buttons); rules and space hold content (tables, In brief, callouts). That one change would move the look from application to publication.

**Figures and captions: adjust the figures, keep the captions.** The caption style (sans, left rule, 43rem) is good. The figures need four things: text that renders at 12 px or more on a desktop; a phone treatment (change 9); their titles moved out of the drawing into the page, so that the home page does not print "The argument in one picture" twice within 180 px; and `width` and `height` attributes on the images (kramdown accepts `{: width="760" height="432" }`), so that a link to a section lands where it points while figures above it are still loading.

**The pager: keep.** On a phone stack the two cards with "Next" first. It could also carry the next page's one-line description, which each page already has in its front matter.

**The rail: keep, adjust.** Show it from 81.5rem, put its title on the breadcrumb's baseline, and let it carry the depth meter beside specialist sections (see "Showing depth") and the page's reading time above its title.

**The progress line: adjust (from code).** It spans the whole window, including the navigation, and on wide screens it repeats what the rail's marker says. Show it only below the rail's threshold.

**Previews: keep on a desktop, rethink for touch (from code).** On devices without hover there are none, so a tap on a citation or a glossary term leaves the page. For the general reader on a phone the glossary is the main source of plain definitions. Let the first tap open the preview and a link inside it follow.

## The home page as a composition

**As it stands.**

1. The first screen gives 56 px to the name and 23 px to the question. The answer is not on it: "The short answer" starts 2,020 px down.
2. The lead picture is a chart used as an image. Its labels are too small to read as a chart, and it needs explaining too much to work as an image. The explanation, which begins "The picture is model output, not decoration" (`docs/index.md`, hero note), is in the dimmest type on the page.
3. The question is asked twice, 600 px apart, in two wordings (the plain one at the top, the seed sentence in an italic quotation under the chart), and nothing shows that one translates the other.
4. Two diagrams arrive within a screen and a half, in the same card.
5. Six sections follow one rhythm: heading, two lines of introduction, component. The page is 6,700 px tall at 1440 px and 7,650 px on a phone (about ten screens), and nothing changes scale after the hero.
6. The doors for different readers ("Ways in") are the fourth section under the hero, 4,840 px down. The auditor's door, "If you doubt the site", is its last row, at about 5,490 px.
7. The right-hand 340 px are empty from top to bottom.

**A stronger composition at 1440 px.** The canvas is 976 px (x = 364 to 1340): twelve columns of 59 px with 24 px gutters. Nearly all the wording below is already on the page; the few new labels are framing text.

- **Band A, question and answer, about 520 px tall, above the fold.**
  Columns 1 to 7: the kicker ("EphemeralSentience: an open inquiry into physics and mind", 12 px amber capitals). The first sentence of the question as the H1, in Iowan at `2.5rem` on a 1.15 line (about four lines). Its second sentence as the standfirst at `1.375rem`. The seed sentence beneath, labelled "The seed sentence" and set in 16 px italic, so that the plain wording visibly translates the original. One primary button and two text links.
  Columns 8 to 12: a panel headed "The short answer" with the three outcomes that the argument map already states, as text: read strictly; read broadly; whether entanglement is required. Each has its one-line verdict in 19 px serif and the status label the Verdict page gives it. A link, "Seven findings", closes the panel. A reader with thirty seconds now gets the question, the answer and the site's way of grading claims without scrolling.
- **Band B, the picture, full canvas, about 230 px.** The three rows of pulses redrawn 976 units wide with 14 px labels, no card edge and no tick marks, and one sentence of caption at 14 px. It becomes the page's signature image and divides the hook from the substance.
- **Band C, four doors, four cards of 226 px.** "Ten minutes" (plain summary), "An hour" (main argument), "From your own field" (physics, philosophy of mind, neuroscience and medicine, machines) and "Check the work" (methodology, status, objections, toy models). Each carries the depth meter described under "Showing depth". This brings the reader's choice of level up from 4,840 px to about 800 px.
- **Band D, the seven findings,** in two columns as described under Components.
- **Band E, the six parts,** three cards by two, each with its part number, its opening question and its length; Explore and the Appendix in a line beneath.
- **Band F, how to read it and what this is,** side by side. Left: the five status labels and the three depth marks. Right: the statement about how the site was made, with a row of figures from the README (52 pages, 883 sources, 12 models with 240 checks, 31 figures) in the unused `.es-stats` component.

**At 390 px**, in this order:

1. Kicker; the first sentence of the question as H1 at `1.75rem` (about five lines); the second at `1.125rem`; the seed sentence at 15 px italic; the primary button full width and 48 px high; two text links.
2. The short answer: three rows separated by hairlines, each with its status label.
3. The picture in a narrow drawing: 358 units wide, three rows, eight lifetimes in place of twenty-four, labels at 12 px.
4. The four doors as a two-by-two grid of tiles.
5. The findings, numerals run in, each "In full" a 44 px row.
6. The six parts as a numbered list of one line each, about 84 px a row where the cards now take about 145 px.
7. The legends and the statement of what the site is.

## Showing depth

The site already writes at several depths: In brief, the body, worked examples, equations, claims tables. What it lacks is any sign of which is which. The proposal is one small vocabulary, used in the same way on every page.

### The vocabulary

| Level | For | Mark | Voice | Where it sits |
|:--|:--|:--|:--|:--|
| Plain summary | the general reader | a 2 px amber rule above or beside the block; meter with one bar filled | serif at 1.17em (the present lede size), ink colour, 34rem measure | first on the page; first under a section heading |
| Main argument | the informed reader | none | body text | the default |
| Specialist detail | the specialist | meter with three bars filled and the words "Specialist detail"; a dashed grey rule at the left | body text at 0.94em | after the argument it supports; always skippable |
| Check | the auditor | the status label, with a tally at the head of the page | sans | on any claim; collected in the claims table |

Four rules hold it together.

1. **Depth has no hue.** Hue already means status and kind of callout. Depth is shown by a meter (three bars), a word, type size and one rule style.
2. **The meter never appears without its word.** This follows the site's own practice with status labels.
3. **Unmarked means main argument.** Only plain and specialist material is marked, so a page gains two marks, not three.
4. **Amber marks the plain path.** The thread note, the plain summary, the one-line gist under a heading and "Where this leaves the question" all carry the amber rule. A general reader who follows the amber has read the page at its plainest, in a few hundred words where the whole page has about 4,500. This makes the accent mean one thing.

### The components, in words

- **The plain summary block.** One block at the top of each content page: the label "In brief" with the one-bar meter under a 2 px amber rule; then the new plain opening (25 to 45 words) in large serif; then the existing bullets. The existing lede steps down to body size and becomes the first paragraph of the argument, followed by the thread note. This replaces three stacked summaries with one block that has two depths inside it. There are precedents: eLife's digest and the PNAS significance statement each pair a plain statement with the technical abstract. If moving the In brief block above the lede is unwelcome, the plain opening can go directly under the title with the class alone: it then takes the lede's style, because `h1 + p` will match it and no longer the lede.
- **The section gist.** One italic line under a section heading, led by a short amber dash. New text, one sentence a section.
- **The depth mark on a heading.** A small line above the H2: the three-bar meter and "Specialist detail". In Markdown, `{: .es-d3 }` under the heading. No sentence changes.
- **The detail block.** For a derivation or a qualification inside a main-argument section: a blockquote with `{: .detail }`, or `<details class="es-detail" open markdown="1">` where it should fold. Dashed rule, label, slightly smaller text. Open by default, because closed `<details>` print closed and hide text from a reader searching the page.
- **The levels strip.** Under the plain summary block, a four-cell strip of links into the page: Plain summary (to In brief), Main argument (to the first section), Specialist detail (to the first marked section), Check the claims (to the claims table). Each cell can carry a count or a time.
- **The rail.** The script copies each heading's depth class onto its rail link, and the stylesheet draws a small meter after specialist sections. A general reader sees at a glance which sections to skip. Three lines of script; without the script the page still carries the marks on its headings.
- **The tally.** At the head of "Claims and their status", a line the script counts from the page's own table, for example "8 claims: 5 Established, 2 Contested, 1 Project inference", in pills. It cannot disagree with the table because it is made from it.
- **Lists of pages.** Part pages, the home page's doors and the reading paths show each page's meter and its reading time. `number_of_words` is available to Liquid, so the time needs no script.
- **The legend.** "How to read it" on the home page gains the three depth marks beside the five status labels.

How each audience uses it: the general reader follows amber; the informed reader reads everything unmarked; the specialist looks for three bars, the worked examples and the tables; the auditor goes to the tally and the pills.

If a control is ever added to fold specialist sections, it should fold them to their heading line and never remove them, default to everything open, not exist when scripts are off, and say plainly on the page that sections are folded.

### The components, in CSS

Written for Ruby Sass 3.7. The meter is drawn the way the stylesheet already draws the site's mark, as a data URI in the scheme's own colours, so it needs no font and follows each scheme. I compiled this block, and the rules quoted under "Twelve changes", on their own with Sass 3.7.4, the version in the review build, with stand-ins for the site's variables. They compile. They have not been built into the site or rendered, so treat sizes and positions as first settings to adjust by eye.

```scss
// Depth meter: three bars, $level of them filled.
@function es-meter($level) {
  $on: es-uri-color($es-text-2);
  $off: es-uri-color($es-text-3);
  $bars: "";
  @for $i from 1 through 3 {
    $x: ($i - 1) * 7 + 0.75;
    @if $i <= $level {
      $bars: $bars + "%3Crect x='#{$x}' y='0.75' width='4.5' height='10.5' rx='1' fill='#{$on}'/%3E";
    } @else {
      $bars: $bars + "%3Crect x='#{$x}' y='0.75' width='4.5' height='10.5' rx='1' fill='none' stroke='#{$off}'/%3E";
    }
  }
  @return "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 12'%3E#{$bars}%3C/svg%3E";
}

// A depth label: meter plus word, in the label style.
@mixin es-depth($level, $word) {
  @include es-eyebrow;

  display: block;
  width: -moz-fit-content;
  width: fit-content;
  padding-left: 1.75rem;
  margin: 0 0 0.5rem;
  color: var(--es-text-2);
  content: $word;
  background-image: url("#{es-meter($level)}");
  background-repeat: no-repeat;
  background-position: 0 50%;
  background-size: 1.25rem 0.75rem;
}

// On a section heading.   ## Phase space and the Wigner function
//                         {: .es-d3 }
.main-content h2.es-d1::before { @include es-depth(1, "Plain summary"); }
.main-content h2.es-d3::before { @include es-depth(3, "Specialist detail"); }

// The plain opening.   One or two plain sentences.
//                      {: .es-gist }
.main-content p.es-gist {
  max-width: 34rem;
  margin: 0 0 1.1rem;
  font-size: 1.17em;          // 22px on a 19px body, 20px on a phone
  line-height: 1.45;
  color: var(--es-ink);
}

// The plain summary block: "In brief" without its box, under an amber rule.
.main-content h2#in-brief {
  padding: 0.9rem 0 0 1.75rem;
  margin: 2rem 0 0.9rem;
  background-color: transparent;
  background-image: url("#{es-meter(1)}");
  background-repeat: no-repeat;
  background-position: 0 0.95rem;
  background-size: 1.25rem 0.75rem;
  border: 0;
  border-top: 2px solid var(--es-accent);
  border-radius: 0;
}
// The existing rules for "h2#in-brief + ul" (the arrow markers among them) need the second selector too.
.main-content h2#in-brief + ul,
.main-content h2#in-brief + p.es-gist + ul {
  max-width: 34rem;
  padding: 0 0 0 1.35rem;
  font-size: 1em;
  background: none;
  border: 0;
  border-radius: 0;
}

// A one-line gist under a section heading.   {: .es-line }
.main-content h2 + p.es-line {
  max-width: 36rem;
  margin: 0 0 1rem;
  font-style: italic;
  color: var(--es-ink);

  &::before {
    display: inline-block;
    width: 1.1rem;
    height: 2px;
    margin-right: 0.55rem;
    vertical-align: 0.3em;
    content: "";
    background: var(--es-accent);
  }
}

// Specialist detail inside a main-argument section.
.main-content blockquote.detail,
.main-content details.es-detail {
  max-width: $es-measure;
  padding: 0.1rem 0 0.1rem 1.15rem;
  margin: 1.6em 0;
  font-size: 0.94em;
  font-style: normal;
  line-height: 1.6;
  color: var(--es-text);
  background: none;
  border: 0;
  border-left: 1px dashed var(--es-text-3);
  border-radius: 0;
}
.main-content blockquote.detail::before { @include es-depth(3, "Specialist detail"); }
.main-content details.es-detail > summary {
  @include es-eyebrow;

  min-height: 2.75rem;
  padding: 0.85rem 0 0.85rem 1.75rem;
  color: var(--es-text-2);
  background: url("#{es-meter(3)}") no-repeat;
  background-position: 0 50%;
  background-size: 1.25rem 0.75rem;
}

// The levels strip: a list of four links into the page.   {: .es-levels }
.main-content ul.es-levels {
  @include es-sans;

  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(9.5rem, 1fr));
  max-width: none;
  padding: 0;
  margin: 1.5rem 0 2rem;
  font-size: 0.8125rem;
  line-height: 1.4;
  color: var(--es-text-2);
  border-top: 1px solid var(--es-border-strong);
  border-bottom: 1px solid var(--es-border);

  > li {
    padding: 0.8rem 1rem 0.85rem 0;
    margin: 0;

    &::before { content: none; }
  }

  > li > a:first-child {
    display: block;
    padding-left: 1.75rem;
    margin-bottom: 0.2rem;
    font-size: 0.9375rem;
    font-weight: 600;
    color: var(--es-ink);
    text-decoration: none;
    background-repeat: no-repeat;
    background-position: 0 50%;
    background-size: 1.25rem 0.75rem;
  }

  > li:nth-child(1) > a:first-child { background-image: url("#{es-meter(1)}"); }
  > li:nth-child(2) > a:first-child { background-image: url("#{es-meter(2)}"); }
  > li:nth-child(3) > a:first-child { background-image: url("#{es-meter(3)}"); }
  > li:nth-child(4) > a:first-child { padding-left: 0; }   // the check has the tally, not a meter
}

// The rail: a small meter after a specialist section's link (class copied from the heading by the script).
.es-rail a.es-d3::after {
  display: inline-block;
  width: 1.1rem;
  height: 0.66rem;
  margin-left: 0.45rem;
  vertical-align: -0.05em;
  content: "";
  background: url("#{es-meter(3)}") no-repeat;
  background-size: contain;
}
```

One thing to check when this is built: the theme hangs each heading's link icon beside the heading, and a label above the heading text may pull that icon upward.

## Light and dark

**Should the site offer a light scheme? Yes, by system preference, with a switch as a second step.**

- The site is long: 52 pages and roughly 190,000 words, many hours of reading. Light text on dark blurs at the edges for many readers with astigmatism, and it washes out in daylight, where phones are often read.
- The light scheme exists and is good. In the test captures (`shots/light/`) it looks finished: warm paper `#f7f6f2`, cards `#fcfcfb`, text at 13.3:1, every text pair it defines above 4.5:1. The serif's thin strokes hold better dark on light, and the same page reads as a journal where the dark one reads as a terminal. All that work currently reaches no reader.
- Print needs it. Neither print block resets colours (from code), so a printed or saved page keeps pale text colours (`#d8d6cf` is 1.45:1 on white) wherever the browser drops backgrounds, and the figures print as dark slabs.
- System preference is the right first step because it works with scripts off and stores nothing. A switch needs a script and one stored value.

**What it takes.**

1. **A second stylesheet.** The theme compiles one stylesheet per scheme. Add `docs/assets/css/just-the-docs-ephemeral-light.scss` containing empty front matter and `{% include css/just-the-docs.scss.liquid color_scheme="ephemeral-light" %}`, as the theme's own `just-the-docs-light.scss` does. Link it in `head_custom.html`, which already follows the default stylesheet, with `media="(prefers-color-scheme: light), print"`. The whole stylesheet is compiled twice because the theme bakes Sass colours into its own rules, and `custom.scss` computes tints with `rgba($hue, $es-tint)`, so custom properties alone cannot switch them. The cost to a reader who prefers light is one more file of about 22 KB compressed.
2. **The head.** `<meta name="color-scheme" content="dark light">` in place of `dark`, and two `theme-color` tags with `media` attributes (`#131312` and `#f7f6f2`). Apply `-webkit-font-smoothing: antialiased` only in the dark scheme; on paper it thins Charter.
3. **The figures.** They are 31 files, embedded with `<img>`, with colours written into their attributes, so a page stylesheet cannot reach them. Three routes, best first:
   - *One adaptive file per figure.* Give the script a third theme whose colour constants are custom properties (`var(--ink)` and so on, about twenty of them, plus the two values `on_fill()` returns), and have the two places that write an `<svg>` header (`figure()` and the hero) add a `<style>` element that defines them for dark and redefines them inside `@media (prefers-color-scheme: light)`. An SVG shown through `<img>` evaluates that query itself, so the figures follow the reader's preference with no change to any page and no script. The script reads a colour's digits in one place (`luminance()`), which has to learn the new form.
   - *Two files per figure.* Run the script twice (`--theme light --out docs/assets/figures/light`) and choose with `<picture>` and a `media` attribute. This is the most predictable, but every figure's Markdown becomes HTML or an include, on every page.
   - *A filter.* `filter: invert(1) hue-rotate(180deg)` on figure images in light. It costs one line and looks wrong (grey cards, shifted hues). Not recommended, even as a stopgap.
   
   Whichever route is taken, the light palette needs two corrections first: series green and series amber are under 3:1 on the light surface (see Color).
4. **The switch (second step).** A three-state control, Auto, Light and Dark, written into the foot of the sidebar by the script so that it is absent when scripts are off. It sets the `media` attribute on the two stylesheet links and `color-scheme` on the root element, and stores one value. Two things follow. The script's header says "No dependencies, no tracking, nothing stored" (`ephemeral.js`), which would no longer be true and should be reworded. And adaptive figures follow the page's `color-scheme` in some browsers and only the system's in others, so a reader who overrides the system could see dark figures on a light page until that is tested. Giving the adaptive files a forced-theme hook (a `:target` rule reached by `figure.svg#light`) is one way through.
5. **Checks.** Both schemes on the same sample of pages at both widths; the two light callout rules under 3:1; print preview from a dark system.

## Twelve changes

Most valuable first. Values are given so that each can be tried as written.

1. **Stop the phone shrink.** `html { font-size: 100% !important; }` in `custom.scss` section 2 (the theme's rule is `0.875rem !important` below 31.25rem). With it, below 31.25rem: `.main-content h1 { font-size: 2rem; }`, `.es-hero h1 { font-size: 2.125rem; }`, `.main-content-wrap { padding: 1.25rem; }`. In `@mixin es-eyebrow`: `font-size: 0.75rem; letter-spacing: 0.07em`. On `.es-actions a` and `.main-content details > summary`: `min-height: 2.75rem`. At 390 px this takes body text from 14.9 to 17 px, labels from 9.6 to 12 px, tables from 11.8 to 13.5 px and buttons from 34 to 44 px.

2. **One summary block at the top of every content page.** Add `p.es-gist` (1.17em, line-height 1.45, 34rem) as the first paragraph of In brief. Draw In brief without its box under `border-top: 2px solid var(--es-accent)`. Let the lede fall to body size. Quieten `blockquote.thread`: `background: none; border: 0; border-left: 2px solid var(--es-accent); border-radius: 0; padding: 0.1rem 0 0.1rem 1.1rem; font-size: 0.92em`. This turns a median of 264 words in three styles into one block with a 25 to 45 word plain opening.

3. **The depth marks.** `es-meter()`, `h2.es-d1` and `h2.es-d3`, `blockquote.detail`, `ul.es-levels`, `p.es-line`, the rail class and the claims tally, as sketched under "Showing depth". Marks on headings are attributes only, so no verified sentence changes.

4. **Light by system preference, and for print.** `just-the-docs-ephemeral-light.scss` linked with `media="(prefers-color-scheme: light), print"`; `color-scheme` meta `dark light`; adaptive figures from the script; light series green to about `#0f8a62` and amber to about `#b87400`.

5. **Recompose the home page.** The first sentence of the question as H1 at `2.5rem` (`1.75rem` on a phone); the name as the 12 px kicker; a short-answer panel in columns 8 to 12 above the fold; the picture as a full-width band with 14 px labels; four doors at about 800 px down, where "Ways in" is now at 4,840 px.

6. **Body at 19 px on a 40rem measure.** `.main-content { @include mq(md) { font-size: 1.1875rem; } }`, `$es-measure: 40rem`, `$content-line-height: 1.6`; H2 `1.8125rem`, H3 `1.375rem`; In brief and callout text `1em`; `font-variant-numeric: lining-nums proportional-nums`. Lines fall from about 86 characters to about 74.

7. **Take citations and glossary terms out of blue.** `.main-content a[href*="/appendix/references.html#"], .main-content a[href*="/appendix/glossary.html#"] { color: inherit; text-decoration-style: dotted; text-decoration-color: var(--es-text-3); }`, with `cursor: help` on glossary terms and the link colour on hover and focus. Raise the remaining links' underline from 38% to 52% of the link colour in dark (3.09:1) and to 66% in light (3.06:1). This recolours 3,159 of the site's 5,608 links.

8. **Status labels: fix, mark, separate.** `.main-content ul.es-legend > li > .es-status { justify-self: start; }`. A fill-level mark: `.es-status::before { display: inline-block; width: 0.62em; height: 0.62em; margin-right: 0.4em; content: ""; border: 1.5px solid currentColor; border-radius: 50%; }`, filled with `currentColor` for Established, `conic-gradient(currentColor 0 75%, transparent 0)` for Supported, `0 50%` for Contested, nothing for Speculative, and a square turned 45 degrees for Project inference. Supported to teal (`#2aa3b3` with `#6ccbd6` text in dark, `#1f8e9c` with `#0d5e69` in light). Project inference to `color: var(--es-ink); background: var(--es-surface-2); border: 1px dashed var(--es-text-3); box-shadow: none`.

9. **Figures legible at every width.** In the script, raise text sizes by 1 unit (10.5 to 12.5 becomes 11.5 to 13.5) and draw the hero 760 units wide, so that its 13.5-unit labels render at 13 px where they now render at 9.9. Below 50rem: `p.es-figure { overflow-x: auto; }`, `p.es-figure > img { width: 44rem; max-width: none; }` (figure text at about 10.5 to 12.5 px, where it is now 5 to 6), `p.es-figure > em { position: sticky; left: 0; }`, and a visible line of 12 px sans, "Scroll sideways", to which the script adds "or tap to enlarge". The class `.es-figure` is added by the script; `p:has(> img[src*="/assets/figures/"])` reaches the same paragraphs without it. Later, narrow drawings of the twelve diagrams, served with `<picture>`.

10. **Tables as text.** `.main-content thead th { font-size: 0.8125rem !important; font-weight: 600; letter-spacing: 0.01em; text-transform: none; color: var(--es-text-2); background: none; }`; `th, td { min-width: 5.5rem; padding: 0.6rem 1.25rem 0.6rem 0; font-size: 0.9375rem !important; background: none; }`; `.table-wrapper { width: fit-content; max-width: 100%; border: 0; border-top: 1px solid var(--es-text-3); border-bottom: 1px solid var(--es-border-strong); border-radius: 0; }`; `table { min-width: 0; }`. On phones, a sticky first column and scroll shadows drawn with `background-attachment: local`.

11. **One frame from 1304 px.** `$es-rail-at: 81.5rem`. Inside that media query: `.main { max-width: $content-width + $es-rail-width; }` (the header rule then runs to the rail's right edge), `.main-content-wrap { max-width: $content-width; }` (the reading column is unchanged), `.main-content .es-wide { width: calc(100% + #{$es-rail-width}); max-width: none; }` (for the home page's bands and other blocks on pages with no rail), `.es-rail { top: 5.05rem; }`. Show `.es-progress` only below the threshold.

12. **Say where the reader is.** Replace the breadcrumb (override `_includes/components/breadcrumbs.html`) with a kicker such as "Part II · Physics · 4 of 5 · 15 min", built from front matter and `number_of_words`. Until then: `.breadcrumb-nav-list-item:last-child { display: none; }` and `.breadcrumb-nav-list-item:nth-last-child(2)::after { content: none; }`, which also cures the phone's orphaned slash. Number the six parts in the sidebar with a CSS counter in `upper-roman` on items 2 to 7 of the top list, and put a rule above Explore (item 8), so that the navigation shows an argument in six parts with two companions. Turn the part pages' card grids into numbered contents lists.

## Defects, reported separately

These are faults, not matters of design judgement. The first three are visible in the captures.

1. **Legend pills stretched.** Home page, "How to read it": every status pill is 152 px wide (133 px on a phone) whatever its word. Cause and one-line fix under change 8.
2. **Breadcrumb breaks on a phone.** The slash wraps to a line of its own (`content-phone-01`). The crumb also repeats the page title.
3. **Table heads change symbols.** `thead th` is set in capitals, so "r" becomes "R" (`physics/linear-equivalence.md`, `appendix/toy-models.md`), "Range λ" becomes "RANGE Λ" and "Largest allowed α" becomes a capital alpha that looks like a Latin A (`beyond/consciousness-as-force.md`), and "Doubling n" becomes "DOUBLING N" (`physics/kinetic-and-linear.md`). In physics these are different symbols.
4. **Equations need a script from another site.** Displayed equations reach the page as raw TeX (`\[\frac{\partial W}{\partial t} = ...\]`) and are drawn by MathJax from a content delivery network. With scripts off, or that network blocked, about 20 equations on 15 pages show as source. The head include says of the site's own script that "Every page reads correctly without it" (`head_custom.html`); for equations that does not hold. MathJax is also loaded on all 52 pages, including those with no equation. MathML written into the page would need no script and would follow either colour scheme.
5. **Three notations for exponents.** Body text uses Unicode superscripts (328 runs, such as "10¹²"), the caret (81 uses on five pages: 38 in `beyond/consciousness-as-force.md`, 30 in `consciousness/quantum-mind.md`) and MathJax. On the sample page a quotation reads "which for 10^12 atoms would not survive even for a femtosecond" ("The paradigm entangled ensembles") a few lines from "10¹²", and the worked example has "each spread is e^(−2r)". This is verified text, so it is for the owner to decide; a change of notation alters no number.
6. **Print keeps dark-scheme colours** (from code; I could not capture print). See Light and dark.
7. **A stylesheet is built as a web page** (from the review build). `assets/css/just-the-docs-head-nav.css` begins with `<!DOCTYPE html>`. The likely cause is the rule in `_config.yml` that gives every file the default layout, which wraps the theme's navigation stylesheet in the page template. The theme's script switches that sheet off, so the fault shows only with scripts off, where the browser must recover what rules it can. Exclude `assets/` from the default-layout rule and confirm the built file begins with CSS.
8. **Two contrast misses as rendered.** The search placeholder (4.03:1 dark, 4.26:1 light) and muted text on raised cards inside the dark figures (4.38:1).
9. **A heading printed twice.** Home page: the H2 "The argument in one picture" and, 180 px below it, the same words as the figure's own title.
10. **A link that lands short.** Home page, "Ways in": "Reading paths" links to the top of Explore, 630 px above the heading it names. It should target `#reading-paths`.
11. **Figures reserve no space.** The figure images carry no `width` or `height`, so the page reflows as each figure loads, and a link to a section can land above its target.
12. **Unused styles.** `.try`, `.ask` and `.es-stats` are defined and appear on no page.

## Strengths worth protecting

- **The status labels and the claims table on every page.** This is the site's most original design idea, and it is what makes the auditor's reading possible.
- **The thread note with the pager.** Together they give 52 pages one line of argument. Quieten the note; do not remove it.
- **The colour tokens and their ratios.** Every colour passes through a named token, every text pair the two schemes define clears 4.5:1, and the light scheme is close to ready.
- **Figures made from model output, each with a full text alternative, and a script that only decorates.** The discipline that every page works without `ephemeral.js` is rare and worth extending to the equations.
