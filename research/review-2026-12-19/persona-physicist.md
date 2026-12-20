# Reader report: a physicist in quantum optics and quantum information

**Who is reading.** A working physicist who knows Gaussian states, Wigner functions, Bell tests, decoherence theory and open-system dynamics. Skeptical of quantum-consciousness claims, allergic to loose language. Wants exact conditions for each theorem, numbers with units, and a fast route to the sources and the code.

**Bottom line.** The physics on these pages is mostly right and unusually honest about scope. I recomputed about forty of the quoted numbers from closed forms and found none wrong (one ratio that inherits a source's rounding is noted under Defects). What fails this reader is level, not accuracy. The body is written for an informed outsider, the worked examples step down from there, and nothing steps up. The tier I need already exists, in the docstrings of `models/*.py`, and the site neither shows it nor links to it. A handful of statements are looser than their sources or than the site's own code; they are listed under Defects, separately from the main review.

| Page | Verdict | Reason in one line |
|:--|:--|:--|
| docs/index.md | Partly served | The checkable statements are folded away; one headline outruns its page; no link to the code |
| docs/explore/index.md | Partly served | The physics route is a list of links, and it skips the pages that answer my first objections |
| docs/physics/index.md | Served | Accurate map; does not say which of the part's claims are the site's own |
| docs/physics/linear-equivalence.md | Partly served | Right theorem and right sources; conditions scattered, one overstated; formulas absent |
| docs/physics/ephemerality.md | Partly served | Best table on the site; no equation; the sudden-death model's conditions are unstated |
| docs/physics/entanglement.md | Partly served | Second half strong; first third is textbook with no skip marker; one unsupported sentence |
| docs/physics/create-carry-dilute.md | Served | Each theorem comes with its condition; units and parameters are missing |
| docs/physics/kinetic-and-linear.md | Served | Anticipates the objections a physicist raises |
| docs/appendix/toy-models.md | Partly served | Accurate and auditable by key; the specification is in the code, not here |
| docs/consciousness/theories.md | Served | Says what each theory asks of physics and labels what is inferred |
| docs/explore/lab.md | Partly served | The twelve experiments are too easy; the interesting ones are listed as not done |

**How I read.** The Markdown sources, in the order assigned, following the "If you come from physics" route. I opened the model sources to check the toy-models page against them (read, not run). I ran nothing from the project and changed nothing. Remarks on rendering rest on the stylesheet, the SVG text and the baseline screenshots already in the session scratchpad.

**Numbers recomputed independently, all in agreement.** Squeezed-pair entropies 0.6595, 1.620, 3.614, 9.614 and 199.6 nats; sign-binned quadrature CHSH values 1.448, 1.910, 1.998, 2 − 1.05 × 10⁻⁸ and 1.99997 at r = 3, from (8/π) arcsin(tanh 2r / √2); Duan sums 2e^(−2r); Yu-Eberly starting concurrences, death times 1.038, 0.6194 and 0.5348, and the factors 0.5952 and 0.7654; mean concurrences 0.3086, 0.1842, 0.0921 and 0.00921; the m01 peak 0.2782 nats at t = 1.510, revival at 4.967 and ½ ln 3; ln cosh 1, −ln(3/8), 8 ln 2 / π and 16 ln 2; Page's averages; proton polarizations at 50 µT, 3 T and 7 T; the 0.16 K spin temperature; the thresholds 0.46 and 0.54; rigid-rotor para fractions; the Werner thresholds 0.6875 and 0.6960; the free-packet width 14.16. That reliability is worth protecting.

---

## docs/index.md

**Came for.** One statement of the thesis precise enough to decide whether the site deserves an hour; the route for a physicist; where the code is.

**Got.** A plain-language hero, a seed sentence the site itself calls ambiguous, an argument map, seven findings each with an "In full" fold, and a physics route of four links.

**Where I nearly left, and where I was lost or talked down to.**

- At the seed sentence: "kinetic and linear only aspects can engender consciousness". This is not a well-formed physics statement. I stayed because the next line concedes it ("almost every word in it can be read in more than one way") and because finding 3 names Gaussian states. The full concession, "As written, it is not." under "The seed question is not well formed" on appendix/objections.md, is not linked from here.
- The first statement precise enough to check is inside a closed fold (finding 1, "In full"). All seven folds are closed by default, so the version a specialist can evaluate is the hidden one.
- "ordinary (Gaussian) states", twice. "Ordinary" does no work and reads as an apology for the technical word.
- Finding 3's headline: "Entanglement is not where the line falls; on this site's reading, nonlinearity is, in classical and quantum physics alike." The page behind it says that of the three routes out, "two keep the dynamics linear". The fold has to redefine the word to rescue the headline: "nonlinear in the sense that linear dynamics cannot make it from Gaussian inputs". A physicist reads the headline as wrong and the fold as a patch.
- Finding 6: "is mostly short-lived in warm matter, for a structural reason". "Structural" promises a theorem or stated conditions. The pages supply a tendency with listed exceptions.
- The hero note: "If a mind needed entanglement, warm matter would let it have only this: brief episodes, remade again and again." The decoherence page has a section on entanglement "held steady" by drive and dissipation at room temperature. "Only this" is stronger than the site's own account.
- "Numbers come from cited sources or from the toy models, short programs you can run yourself." No link to a repository appears here or on any page I read.

**Wanted at that point.** A five-line précis for physicists, each line a claim with its hypothesis and a link: (1) H = Σ Hᵢ gives U = ⊗ Uᵢ, so entanglement across that division never changes; (2) a finite-dimensional linear system has no second isolated attractor and no limit cycle; (3) Gaussian states, at-most-quadratic Hamiltonians and quadrature measurements have a non-negative Wigner function as a local hidden-variable model; (4) leaving that regime needs a non-Gaussian state, measurement or interaction, necessary and not sufficient; (5) the lifetime table. Plus three links: the code, the list of claims marked Project inference, and the objections page.

**Technical detail.** Too little above the folds, about right inside them. The layering idea is sound; the default is wrong for this reader, and there is no "expand all".

**Verdict.** Partly served.

## docs/explore/index.md (the physics route)

**Came for.** The route in full, with reasons for the order.

**Got.** "You can skim the definitions." Then two physics pages, "Run the toy models", the theories page and the unity-argument page. The candid aside is good: the classical-model page is "the page most likely to tell you something you have not seen put this way".

**Lost.** Nothing on the pages marks which sections are definitions, so I cannot act on "skim the definitions". The route skips the two places where my first objection (the Schrödinger and Liouville equations are linear, so "linear only" excludes nothing) is answered: the section "Linear at one level, nonlinear at another" on kinetic-and-linear.md and the first objection on appendix/objections.md. "Run the toy models" points at a 7,257-word page and twelve scripts without saying that four of them (m10, m05, m01, m12) carry this route. The route ends on a philosophy page; a physicist wants it to end on what to measure.

**Also.** "Every number that does not come from a cited source comes from one of twelve programs that need only Python." That is not so (see Defects, item 9).

**Wanted.** A route that is an argument: why "linear" must mean linear in the system's own variables; the classical-model result; what laboratories have made, by kind; the lifetimes; the four models and their source; the theories table; then evidence/experiments.md and the verdict's section on what would change the assessment. One sentence of reason per step, with section anchors.

**Technical detail.** Not at issue on this page; the route's selection and its reasons are.

**Verdict.** Partly served.

## docs/physics/index.md

**Came for.** A map of the part and a statement of what it establishes.

**Got.** Five cards whose one-sentence abstracts are precise, and the tightest statement of the physics thesis on the site: "Everything distinctive about entanglement needs a non-Gaussian state, measurement or interaction, a necessary but not sufficient condition", followed by "just as" for the classical case. "Just as" is the right strength: an analogy, not an identity. The home page should borrow it.

**Lost.** "It rests on established results, many of them in the textbooks". True of 26 of the part's 44 claim rows. Seven more are Supported, three Contested, and eight are Project inference, including the two that carry the site's argument (that anything distinctive needs a non-Gaussian ingredient, and that entanglement in warm tissue would need continual regeneration). The index does not say so. The thread note uses "two rungs" and "three kinds of 'more'" from pages the physics route skips, though it glosses them.

**Wanted.** A small table of the part's claims by status, listing the eight Project inferences with links. That is the fastest audit route a skeptic could be given, and today it needs a cloned repository and `tools/claims_register.py`.

**Technical detail.** About right for an index.

**Verdict.** Served.

## docs/physics/linear-equivalence.md

**Came for.** The theorem: under exactly which conditions Gaussian entanglement has a classical model; what is established and what is the site's inference; the numbers; the code.

**Got.** The right sources in the right order (Hillery, Hudson, Duan, Bartlett-Rudolph-Spekkens, Bell 1986, Banaszek-Wódkiewicz, Bartlett 2002, Mari-Eisert, Gottesman-Knill, Lloyd-Braunstein, Knill-Laflamme-Milburn, Pusey-Barrett-Rudolph), the reconstruction's authors' own list of what their model does not reproduce, and their disclaimer. One sentence states the condition exactly: "A fully classical account also needs a non-negative starting distribution and measurements with a classical description". This is the best page on the route and the one I would send a colleague.

**Lost, bored or talked down to.**

- "a Wigner function shaped like a smooth hump". The definition (a Gaussian Wigner function, so the state is fixed by its first and second moments) never appears.
- "in units where an empty mode has spread ½". "Spread" here is a variance; most readers will take it for a standard deviation. "Empty mode" is the vacuum.
- The worked example evaluates 2e^(−2r) four times. In the rendered page the exponent appears with a literal caret, "e ^ (−2r)".
- "reproduce its covariances to within 0.0074". As described this is the identity Cov(Sξ) = S Cov(ξ) Sᵀ plus sampling noise, and agreement at the level of 1/√N is not evidence of anything. The check that is independent, m10's integration of the Schrödinger equation in Fock space, reaches the site only as "cross-checked photon by photon" on another page.
- "Largest CHSH, quadratures". Largest over what? The binning (the sign of the quadrature) and the angle grid (multiples of π/12) are in the docstring and in the figure's subtitle, not in the text or the table.
- "One case is disputed." comes directly after the statement that Gaussian measurements cannot violate. I read the paragraph twice to see that the dispute is over what counts as a Bell test and not over the theorem.
- "necessary but not sufficient". I looked for the counterexample to sufficiency. It is not on the page.

**Wanted at that point.**

- The theorem in one box with its three hypotheses (Gaussian input, at-most-quadratic dynamics, Gaussian measurement with feed-forward), its two conclusions (a local hidden-variable model; simulation by a 2n × 2n covariance matrix) and what breaks when each hypothesis is dropped.
- The formulas the code already has: the covariance matrix σ(r), the entropy cosh² r ln cosh² r − sinh² r ln sinh² r, E_N = 2r, and the Bell correlation (2/π) arcsin(tanh 2r cos(t + u)), which gives the table's column in closed form.
- The displaced-parity Bell function computed, not only cited. The page shows the near side of its boundary in its own numbers and the far side by quotation.
- One sentence saying where the non-Gaussian element sits in the Bell experiments the site cites elsewhere. The photon-pair tests and the satellite experiment use down-conversion sources (Gaussian in the usual approximation), passive optics and photon counting, so they are instances of this page's third route. The page never says so.
- The exact form of the discrete parallel. For odd-dimensional systems it is closer than an analogy: the discrete Hudson theorem, in the paper by Gross that the page already cites for another purpose, makes the stabilizer states the ones with a non-negative Wigner function. Qubits are the exception, which is why "simulable does not mean local" there.

**Technical detail.** Coverage about right. Formal statement too little. Arithmetic too much.

**Verdict.** Partly served. Closest of the long pages to served.

## docs/physics/ephemerality.md

**Came for.** Rates with units; which numbers are measured and which calculated; the master equation behind them; the Tegmark-Hagan dispute parameter by parameter; the conditions for sudden death; nuclear spins.

**Got.** The best table on the site: "Lifetimes beside the timescales of experience", with a Basis column and a flag on every row that is not an entanglement lifetime. A correct worked example from Joos and Zeh with units carried through. Repeated refusals to let spin order pass for entanglement ("they are not lifetimes of entanglement"; "Neither paper claims entanglement"). A survey of engineered dissipation with fidelities.

**Lost, bored or talked down to.**

- There is no equation on a 5,730-word page about decoherence. The one formula is in prose: "coherence across a distance d decays at a rate Λd²".
- "the spin's phase is lost in about 19 ns if it is left alone". I translate each phrase back to T₂*, T₂ under one echo, T₂ under 1,024 pulses and T₁. The symbols never appear.
- "energy gap: 6.626 × 10⁻³⁴ J s × 1.277 × 10⁸ per second = 8.46 × 10⁻²⁶ J". Three bullets to form hν/kT. P = tanh(hν/2kT) is one line.
- The renewal table tabulates min(1, lifetime ÷ interval) at five points and plots it. The caption is candid ("What renewal buys, as bookkeeping."), but a table and a two-panel figure for a division is a lot.
- "deep inside the unentangled region by the bound above". No bound has been stated on this page; the figure of one ninth is on entanglement.md.
- The Tegmark-Hagan paragraph names the three changed inputs but not how many orders of magnitude each buys, so "eight or nine orders" cannot be checked.
- The column "Reaches zero at" gives 1.038 and 0.5348 with no unit. The unit is in the figure caption only.

**Wanted at that point.**

- ρ̇ = −Λ[x,[x,ρ]] with τ = 1/(Λd²), its range of validity, and its saturation at the scattering rate.
- Tegmark's scaling formula with his inputs, and a ledger of factors for the proponents' recalculation.
- The sudden-death model stated: zero-temperature amplitude damping, the Kraus operators, the X-state concurrence. And the remark that matters for a page about warm matter: with a thermal bath the steady state is a full-rank product state in the interior of the separable set, so every starting state disentangles at a finite time. The page's "whenever a > 1/3" is a zero-temperature result; the warm case is stronger.
- The conditions under which the closing "structural point" holds (see Defects, item 9).

**Technical detail.** Numbers about right to excellent. Theory too little. The literature narrative is long for me but is the page's job.

**Verdict.** Partly served.

## docs/physics/entanglement.md

**Came for.** The site's definitions, and how carefully "entangled ensembles" are sorted by kind.

**Got.** Correct definitions with equations; a Werner-state ladder carrying 2023 and 2024 bounds (0.6875 and 0.6960), which is more current than most reviews; an ensembles table with a Kind column; partition dependence; identical particles; a forensic reading of the 2026 boron nitride experiment.

**Lost, bored or talked down to.**

- The eight sections before "Entangled ensembles in the laboratory", about 2,300 words, are textbook apart from the ladder's recent bounds. I would have skipped straight to the ensembles, and nothing on the page tells me that is where the non-textbook material begins.
- "Two sealed envelopes, both holding "heads" or both "tails"".
- "energy gap between its two orientations: 6.626 × 10⁻³⁴ J s × 2.06 × 10⁹ per second = 1.36 × 10⁻²⁴ J". The spin temperature T = hν / (2k artanh P) is one line; here it is a box.
- "18.0% for 5". Three significant figures from 200 pairs in 20 random states. The figure caption gives the sample; the sentence does not, and no standard error is given anywhere.
- The account of the boron nitride experiment runs to about 1,050 of the page's 6,186 words, takes one of six "In brief" bullets and a claims-table row to itself, and analyzes an article whose main text "is behind a paywall and was not read for this site". The candor is right. The prominence is high for an analysis made without the main text.

**Wanted at that point.** A line under Contents sending specialists to the ensembles table; "entanglement depth" and "genuinely multipartite" defined where the table uses them; the mixed-state measures named, with the scope of the partial-transpose test (necessary and sufficient for two qubits and for a qubit with a three-level system, not in general).

**Technical detail.** Second half about right. First third too elementary for this reader, and right for others: mark it, do not cut it.

**Verdict.** Partly served.

## docs/physics/create-carry-dilute.md

**Came for.** The quantum statement of "kinetic only"; the beam-splitter theorem; mode against particle entanglement.

**Got.** All three, each with its condition attached: the partition caveat, passive against active linear coupling ("it is not passive, and it entangles two uncoupled ground states"), the Slater-determinant caveat, and Calabrese and Cardy's own disclaimer. The free-fermion table sets an exact computation beside an independent prediction, row by row. That is the kind of comparison I trust.

**Lost or bored.** Product and entangled states are defined again, one page after they were defined. The brain estimates (10⁻²⁰ s, 10⁻¹³ s, 10⁻⁵ to 10⁻⁴ s) are given in two sections here and in full again on the decoherence page.

**Wanted at that point.**

- One operator line: x₁x₂ = ½(a + a†)(b + b†), whose ab† + a†b part is the beam splitter and whose ab + a†b† part is pair creation. That makes "not passive" exact.
- ""classical" covers laser light, thermal light and their mixtures": say "a non-negative P function". And say here that squeezed light is nonclassical in this sense while its Wigner function is non-negative, because the next page depends on that difference and never mentions it.
- The measure named in the table. The header "Entanglement of the outputs (nats)" drops "Rényi-2", so the 0.4338 here cannot be set beside the von Neumann 0.6595 on the next page, although the two states are the same up to local operations (single-mode squeezing r on a 50:50 splitter is a two-mode squeezed state with r/2).
- Units and parameters for m01 on this page: ħ = m = 1, trap frequency 1, k = 0.6.
- The trade-off stated at its true strength. "A coupling strong enough to let entangled degrees of freedom change a neuron's firing also lets the tissue learn their state" is the rigorous kernel: a readout is a measurement. The universal form above it is not.

**Technical detail.** About right.

**Verdict.** Served.

## docs/physics/kinetic-and-linear.md

**Came for.** The scope of the classical claim, and whether the obvious objections are met.

**Got.** They are met. ""Finitely many" matters." with the infinite-unit counterexample; Koopman; "A quantum state vector is a code of this kind, so these limits do not constrain quantum dynamics as such"; the quadratic collision term; Prigogine's theorem with Jaynes and Landauer against it. This page is off the physics route. It should be on it.

**Lost, bored or talked down to.** The four-inequality exclusive-or box; the Feigenbaum table. "effects superpose, so doubling a cause doubles its effect" is the definition offered; ẋ = Ax is in the model's docstring and not here. The van der Pol amplitude 2.009 is quoted without μ = 1.

**One imprecision.** What it means for a linear system to "compute" a Boolean function is never fixed. With an affine readout only six of the sixteen two-input functions are exact (the constants, a, b and their negations), so AND fails as well as exclusive-or. The page's count, all but two of the sixteen, grants one threshold, which is a nonlinearity. The lede's "cannot compute beyond weighted sums" is the exact statement; the exclusive-or headline needs the readout convention said aloud. The toy-models page does say it; this page does not.

**Wanted.** Each of the four limits as a one-line statement about ẋ = Ax, and the scope note that the docstring has and the page lacks: constant coefficients, nothing time-varying.

**Technical detail.** About right.

**Verdict.** Served.

## docs/appendix/toy-models.md

**Came for.** A specification of each model sufficient to judge it without reading the code; a link to the code.

**Got.** Accurate summaries; a JSON key beside every number; a "What it does not show" paragraph for every model; a units statement; fixed seeds. For an auditor the keys are excellent.

**Accuracy against the sources.** I read the docstrings and parameter blocks of m01 to m07 and m10 to m12. The page describes them accurately. Every difference I found is an omission on the page of something the docstring states:

| Model | In the docstring | On the page |
|:--|:--|:--|
| m01 | Units ħ = m = 1; three Hamiltonians; squeezed start diag(0.2, 1.25, ½, ½) in the trap case; "For w = 1, k = 0.6 the two frequencies are in the ratio 2:1"; closed form for the peak | k = 0.6; "computed exactly"; "then periodically" |
| m05 | Kraus operators; "Amplitude damping at zero temperature"; "the one-qubit reduced states of the Yu-Eberly family are diagonal at all times" | "memoryless"; "Own coherence then" |
| m10 | H = i g (a†b† − ab) = g (x_a p_b + x_b p_a); σ(r); the arcsine law; a list headed "Independent cross-checks used"; an error budget | "A pair-creating energy"; "cross-checked photon by photon" |
| m11 | Haar-random states; brick-wall circuit; seeds 1 to 20 tried; "a stray entangled pair sometimes reappears as late as layer 11" | "20 random pure states"; "falls to zero from layer 7 on" |
| m12 | Rotational temperature 87.6 K; with measured levels 0.506 at 77 K and a crossing "at about 77.8 K" | 0.5209; "Crosses one half at 79.99 K." |
| m06 | ẋ = Ax; μ = 1; a perturbation-series check of the limit cycle | no μ |
| m04 | Hamiltonian, band, correlation-matrix method, S₂ = −ln det(C² + (1 − C)²) | "hopping of strength J = 1" and the rate 8 ln 2 / π; no formula for the entropy or the method |

**Where I stopped reading it as prose.** At m02. From there I read the `.py` files, because the page had begun to repeat what I had just seen on the content pages (the squeezing figure and table, the sudden-death figure and table, and the figures for seven other models) and the specification was not coming.

**Lost or bored.** One display equation in 7,257 words. "Run them from the root of the site's repository", with no address for the repository on any page. The 240 self-checks are counted alike, though some are independent methods (the Fock-space evolution in m10, the exact small-ring state in m04, the hyperdeterminant in m11) and some are identities or bookkeeping (a sampled covariance under a linear map, convex mixtures staying below 2, the duty cycle).

**Wanted.** For each model: Hamiltonian or channel, units, parameters, closed forms, the independent checks, the error budget, and a link to the source file.

**Technical detail.** Too little where it counts (the specification) and too much of what I had already seen (the repeated figures and tables). The audit trail by key is about right.

**Verdict.** Partly served.

## docs/consciousness/theories.md

**Came for.** What each theory asks of physics, and whether any asks for something non-classical.

**Got.** The answer, in a table: "every requirement stated by these theories' main proponents is classical". The label Project inference appears 24 times, so I always know whose claim I am reading, and the page anticipates this reader: "That map is linear only in arithmetic modulo p, not in the physicist's sense of linear dynamics."

**Lost.** The rungs come from question/regimes.md, off the route; the redrawn ladder rescues it. The worked example "A response that scales, and one that does not" applies e⁻²⁰ twice. The citation of a heavy-ion collider result for "light scattering off light is "forbidden in the classical theory of electrodynamics"" is ornament: Maxwell's vacuum equations are linear, and the vacuum nonlinearity is irrelevant at the field strengths of tissue.

**Wanted.** The join that ends the physics route. A column for the timescale each theory needs, set against the lifetimes table, and a link onward to the experiments page. As it stands the two halves of the route never meet in one place.

**Technical detail.** About right. I am an outsider on this page, and it treats me as one without condescension.

**Verdict.** Served.

## docs/explore/lab.md

**Came for.** A fast way to run the models and to break them.

**Got.** Clean instructions, good habits ("Work on a copy."; "Read a failed check as a result."), twelve one-line edits with the outcome folded away.

**Bored.** The twelve are exercises in reading a formula. m05 asks for the ten-lifetime figure, which is the one-lifetime figure divided by ten. m03 changes a seed. m07 asks whether more samples beat a bound. I skipped to "Larger projects" after the third, and that is where the page becomes interesting and stops: "none of them has been done here". Its first item, displaced parity on the squeezed pair, is the calculation the classical-model page most needs.

**Wanted.** A second tier that tests the edges of the claims: a thermal bath in m05; a coupling in m01 that is not commensurate; loss on the squeezed pair in m10; a thermal input in m02; von Neumann against Rényi-2 in m04; measured hydrogen levels in m12. And the names of the functions to edit.

**Technical detail.** Too little for this reader. Right for a reader meeting the models for the first time, so add a tier; do not replace this one.

**Verdict.** Partly served.

---

## Defects

Reported separately, as asked. Each is an existing statement that is wrong, overstated, missing a condition, or inconsistent across pages. All can be repaired by an added note or by a change to framing text or a figure annotation; none needs a verified body sentence rewritten. Confidence is mine as this reader; items marked "from memory" should be checked against the sources.

1. **Duan criterion overstated.** linear-equivalence.md, "Gaussian states": "for Gaussian states falling below 2 is necessary and sufficient for entanglement". The sum with bound 2 is sufficient for any state. It is necessary for Gaussian states only after local rotations and squeezings have brought the state to the standard form of Duan and colleagues, where the bound is a² + 1/a² and equals 2 only for a = 1. Counterexample on the page's own state: rotate one mode's phase by 90°. The state is as entangled as before (E_N = 2r), and Var(x_a − x_b) + Var(p_a + p_b) = 2 cosh 2r ≥ 2. The sentence follows the paper's abstract and drops the proviso in its body. Confidence: high.

2. **"Own coherence" is not the qubits' own.** ephemerality.md, sudden-death figure, caption and table; toy-models.md, m05; glossary, "Entanglement sudden death". The caption says "while each qubit on its own still has most of its coherence", the table has a column "Own coherence then", and the figure itself is annotated "Each qubit's own coherence is then still 77%". For these states each qubit's reduced state is diagonal from the start, as the model's docstring says. The 0.7654 and 0.5952 are e^(−Gt/2) for a different qubit, prepared in a superposition and exposed to the same noise. Seventy-seven percent "of its starting value" is seventy-seven percent of zero. Confidence: high.

3. **The sudden-death model's temperature is unstated.** Same places. The channel is zero-temperature amplitude damping (docstring), on a page about warm matter. Nothing on the content page says so. Confidence: high on the omission; the thermal-bath result is from memory.

4. **The hot-vapor experiment is described inconsistently, and one sentence is unsupported.** entanglement.md, "Entangled ensembles in the laboratory": "so it is neither Gaussian nor made by linear dynamics, and that classical model does not apply to it". (a) The sentence is the page's inference and carries no label. (b) The research record (C03, kong2020) describes the state as made by an "optical quantum non-demolition measurement tracked with a Kalman filter": the same bilinear light-spin coupling and linear-Gaussian estimation as the cesium row the table calls "Gaussian, made by a measurement". "Nor made by linear dynamics" has no support there. (c) "its total spin is near zero" describes the ideal singlet; the record gives a 35% reduction in variance (ξ² = 0.650). (d) What is defensible is narrower: an unpolarized ensemble has no Holstein-Primakoff mapping to canonical variables, so the reconstruction as built does not cover it. By the site's own reasoning about the Duan test, a variance witness whose bound presupposes quantum spins does not exclude a classical model. (e) linear-equivalence.md lists the same experiment in the paragraph that opens "The founding laboratory "entangled ensembles" are Gaussian." and says nothing either way, so a reader of that page alone takes it for Gaussian. Confidence: medium to high.

5. **The home page's finding 3 says more than its page.** index.md: nonlinearity is where the line falls "in classical and quantum physics alike". linear-equivalence.md: of three ways out, "two keep the dynamics linear". The quantum line is Gaussian against non-Gaussian. This is framing text and can be revised. Confidence: high.

6. **"Routes out of the linear regime" has two faults.** linear-equivalence.md. (a) "In brief", the figure and the discussion questions give the three routes as interaction, source and measurement. The section's three bullets are an interaction, "Non-Gaussian sources and detectors", and "Boson sampling": two architectures, not the second and third routes. (b) "necessary but not sufficient" appears only in a figure caption and in the claims table. The body never gives the counterexample to sufficiency, and Calcluth et al. 2022 is cited nowhere on the page except the table's Basis cell. Confidence: high.

7. **A detector click is not non-Gaussian because it is "irreversible, amplifying".** linear-equivalence.md, same section: "an irreversible, amplifying threshold event". Homodyne detection is as irreversible and as amplified, and it is Gaussian. Counting is non-Gaussian because the observable is photon number, quadratic in the quadratures. And the 2022 advantage experiment the paragraph cites used detectors that resolve photon number, not threshold detectors (from memory). The sentence is labeled Project inference, but it reads as physics bent to rhyme with the classical threshold. Confidence: high on the physics.

8. **An undeclared special case in m01.** create-carry-dilute.md: "the entanglement entropy rises to 0.2782 nats and falls back periodically"; toy-models.md: "then periodically". Exact periodic return to a product state holds because k = 0.6 with unit trap frequency puts the two normal-mode frequencies in the ratio 2:1 (docstring). For a generic coupling the motion is quasi-periodic. A reader takes the sentence as a statement about linearly coupled oscillators in general. Confidence: high.

9. **Smaller items.**
   - explore/index.md, "Check it yourself": "Every number that does not come from a cited source comes from one of twelve programs that need only Python." Several numbers come from arithmetic shown on the page, and the thresholds 0.46 to 0.54 on entanglement.md come from `tools/bell_matrices.py`, which is not one of the twelve. objections.md states the rule correctly; this sentence and its twin on the home page do not.
   - ephemerality.md, "The estimates for brains": "about 5,000 times more". The inverse relation the sentence invokes gives 25 ms ÷ 1 µs = 25,000. The 5,000 inherits the proponents' rounding of 5 × 10¹⁴ tubulins to "about 10¹⁴" (research record C04; their other two figures are in exact inverse proportion). The exact ratio makes the page's point more strongly.
   - ephemerality.md and create-carry-dilute.md, the closing "structural point": "The interactions that let a system create entanglement and act on anything are the same interactions that leak its private entanglement into the environment." As a universal this is false: trapped ions interact strongly with each other and weakly with everything else, and the page cites them. It holds where the coupling to the functional partner and the coupling to the bath are the same operator. It is labeled Project inference; it needs its condition.
   - toy-models.md, m12: "Crosses one half at 79.99 K." Four figures for a number the docstring puts "at about 77.8 K" with measured levels. The page says the 77 K value is "slightly high" and does not quantify it.
   - lab.md, m11: "eight more layers of interaction do not bring it back". True for the default seed; the docstring reports stray pairs reappearing as late as layer 11 for others.
   - linear-equivalence.md: "One case is disputed." The physics is not disputed: the non-negative Wigner function is a local model for every quadrature statistic, and the reported 2.31 is inferred under trusted-device assumptions, as the page says. The claims-table row joins an established clause to a contested one under the single label Contested.
   - entanglement.md, "Cheap and expensive entanglement": "maximally violates Bell inequalities for suitable observables in separated regions". The cited result concerns complementary wedge regions, which touch; at finite separation the violation is not maximal (from memory).
   - Rendering: table headers are set in capitals by the stylesheet, so the squeezing parameter r is displayed as "R", the singlet weight p as "P", the doubling number n as "N", and "(nats)" as "(NATS)". Exponents written with a caret render literally, as "e ^ (−2r)" and, inside a quotation, "10 ^ 12".

---

## Unmet needs

What this reader never got from the site.

1. **A statement of each result in the form a physicist checks:** hypotheses, conclusion, what fails when a hypothesis is dropped. The content is all there, in prose, spread over paragraphs.
2. **Equations.** Eleven display equations serve about 36,000 words on the seven technical pages I read. The decoherence page has none.
3. **The model specifications, and any link to the code.** The docstrings are specialist-grade: Hamiltonians, conventions, closed forms, independent checks, error budgets. The site shows none of it and links to no source file and no repository.
4. **One place that fixes conventions and the senses of "classical".** Squeezed light is "nonclassical" on create-carry-dilute.md and has "an exact classical model" on the next page. Both are true, under different definitions (the P function and the Wigner function), and the site never says so. At least five senses are in play: P-representable light; a non-negative Wigner function under Gaussian measurements; local hidden variables; efficient simulability; classical communication. A sixth, zero discord, is quoted once.
5. **The far side of the Gaussian boundary in the site's own numbers.** Quadrature measurements approaching 2 from below are computed; the parity measurement that exceeds 2 is quoted from the literature and offered as an exercise.
6. **The theory behind the decoherence numbers:** the master equation, Tegmark's formula and inputs, and sudden death in a thermal bath.
7. **A list of which physics claims are the site's own,** on the site, without cloning a repository.
8. **Uncertainties.** Sampled quantities are quoted to three or four figures with the sample size elsewhere or nowhere.
9. **Open-access identifiers.** The reference entries I checked give a DOI to the journal page. For this readership an arXiv number beside it is the fast route to the source. (A suggestion; each would need the same verification as the entry.)

## Most valuable changes

Most valuable first. Each adds, layers or signposts; none rewrites a verified body sentence. New equations and numbers would pass through the site's verification procedure like any other content.

1. **Publish the specification each model already has, and link the code.** On appendix/toy-models.md add under each model a folded "Specification" block carrying the docstring's model, quantities, closed forms, independent cross-checks and error budget, typeset. Add a "Source" link to each file, and a repository link in the site header and in both "how to run" paragraphs. Mark each self-check as an independent method or as an identity. Fold the figure-and-table pairs that repeat the content pages. Nothing here needs new research: the text exists, and the closed forms are enforced by the models' own checks. For m10 the block would read, from the docstring: units ħ = 1 with vacuum variance ½; H = i g (a†b† − ab) = g (x_a p_b + x_b p_a), r = g t; σ(r) with c = cosh 2r and s = sinh 2r; E_N = 2r; Var(x_a − x_b) = Var(p_a + p_b) = e^(−2r); outcomes are the signs of rotated quadratures, with E = (2/π) arcsin(tanh 2r cos(t + u)) maximized on a π/12 grid; independent checks by Taylor-series flow, symplecticity, Fock-space evolution with cutoff 700, and two routes to the symplectic eigenvalues.

2. **Add a tier above the body: a "Stated precisely" callout.** The stylesheet has six callout kinds and none for this. Add a seventh and place about ten of them, one at the head of each section that states a result: the limits of ẋ = Ax (kinetic-and-linear); invariance under U_A ⊗ U_B, the beam-splitter theorem with a non-negative P function, and the free-fermion quench (create-carry-dilute); the Gaussian classical-model theorem, the Duan criterion with its proviso, and the sign-binned Bell correlation (linear-equivalence); the Joos-Zeh master equation with its range of validity, the sudden-death model, and the separability bound ε ≤ 1/(1 + 2^(2N−1)) (ephemerality). Each box: hypotheses, conclusion, what fails without each hypothesis, citation, model. The worked examples stay where they are. They step down for the general reader; this steps up for the specialist, and the page gains a visible rhythm of both.

3. **Attach the missing conditions as notes.** One pass, about ten short notes under existing tables and figures, taken from the Defects list: the Duan proviso; what "own coherence" measures and that the bath is at zero temperature; why m01 returns exactly; sign binning and the angle grid under the CHSH column; "Rényi-2" in the beam-splitter header with the r to r/2 link to the next page; the measured-level values for hydrogen; the sample sizes; and two sentences naming the counterexamples to sufficiency. Correct the annotation inside the sudden-death figure.

4. **Add one reference block: conventions, and what "classical" means here.** A table of the senses of "classical" (definition, where the site uses it, an example that separates it from its neighbors: squeezed vacuum is P-nonclassical and Wigner-positive; a stabilizer GHZ state is simulable and not local), plus a conventions line: ħ = 1, vacuum variance ½, "spread" means variance, entropies in nats, and which measure each model reports (von Neumann in m01, m03, m10 and m11; Rényi-2 in m02 and m04). Put it in the glossary and link it from the first use on each physics page.

5. **Mark depth on the page, and make the physics route an argument.** Under each page's Contents add one line for readers who know the field: which sections are background and where the non-textbook material begins (on entanglement.md, "Entangled ensembles in the laboratory"; on ephemerality.md, the lifetimes table). Tag sections by kind: background, result, survey of evidence, this site's inference. Add a status strip under "In brief" that counts the page's claims by label and links to the claims table, which is the first thing this reader wants and is now at the foot of the page. Rewrite the route on the home page and on explore/index.md as seven steps with a reason and a section anchor each, including the Koopman section, the four models that matter, the list of Project inferences, and an ending on evidence/experiments.md.

6. **Bring the framing text back inside what the pages show.** On the home page: reword finding 3's headline to name the non-Gaussian ingredient, borrowing "just as" from physics/index.md; soften "would let it have only this"; link the seed sentence to "The seed question is not well formed"; add an "expand all" control for the seven folds; correct "Numbers come from cited sources or from the toy models". On physics/index.md add the claims-by-status table (26 Established, 7 Supported, 3 Contested, 8 Project inference) with the eight inferences listed. On explore/index.md correct "Every number".

7. **Compute the far side of the boundary.** Carry out the lab page's own first "Larger project": the displaced-parity Bell value for the m10 state, checked against the published closed form, shown as a third column in the r-table and a second curve in the squeezing figure. Add a thermal-bath variant of m05. Draw the quadrature curve from its closed form instead of "four computed values, joined by straight lines". The page's central claim would then be a two-sided demonstration in the site's own numbers.

8. **Typeset for people who read symbols.** MathJax is already loaded; use it inline wherever the source now has a caret. Stop the stylesheet capitalizing table headers that hold symbols and units. Give the spin times their symbols once, in a small table beside the prose (T₂*, T₂ under one echo, T₂ under 1,024 pulses, T₁). Put units in table headers or a units row. Write the elided terms of the Wigner equation out.

## Leave alone

What works for this reader and should not be touched.

- **The status labels, with "Project inference" at the sentence and a claims table on every page.** This is what let me read a site about consciousness without leaving. The labels are, if anything, conservative.
- **"What it does not show" under every model, and the JSON key beside every number.** Keep both exactly as they are.
- **The lifetimes table on ephemerality.md,** with its Basis column and its insistence on what each number is and is not, and the figure drawn from it.
- **The scope sentences.** "They are not lifetimes of the Bell states that the same experiment prepares". "Neither paper claims entanglement". "That map is linear only in arithmetic modulo p, not in the physicist's sense of linear dynamics." These are the sentences a skeptic looks for.
- **Sources quoted against themselves.** The reconstruction's authors: "We are certainly not proposing this theory as an empirical competitor to quantum theory." The proponents' admission that their own figure would "invalidate the assumptions of the derivation". Calabrese and Cardy on their own picture.
- **The Werner-state ladder and the ensembles table with its Kind column.**
- **The Koopman section and the "finitely many" paragraph on kinetic-and-linear.md.** They answer the objection before it is made. Move readers toward them; do not change them.
- **The "thread so far" notes.** They let me enter the part at its fourth page without losing the argument.
- **The worked examples.** They are below my level and I skipped them, which is what a marked box is for. Add the tier above; do not remove the tier below.
- **The lab's habits and folded outcomes,** and the hover previews on citations.
- **The numbers.** About forty recomputed from closed forms, none wrong.
