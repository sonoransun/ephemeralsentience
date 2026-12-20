---
title: Decoherence and ephemerality
parent: Physics
nav_order: 5
description: "Why entanglement in warm, wet matter is short-lived, why the estimates for brains are disputed, and which degrees of freedom are protected."
---

# Decoherence and ephemerality
{: .no_toc }

> **In plain words**
>
> Estimates of how long entanglement could last in a warm brain are calculated, not measured, and those for protein tubes in neurons are disputed. If experience needed entanglement in warm matter, this site argues, that entanglement would be brief and need continual remaking by ordinary driven processes whose effects do more than add up.
{: .plain }

In warm matter, entanglement private to a system does not stay private: interactions with the surroundings share it out, usually very fast. This page says how fast, reports the disputed estimates for brains, describes the exceptions, and sets these lifetimes beside the timescales of neurons and experience.

> [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md) found that entanglement needs an interaction to make it and that the surroundings dilute it. [When entanglement has a classical model](linear-equivalence.md) found that entanglement made by linear dynamics from ordinary (Gaussian) starting states, and measured in positions and momenta, has an exact classical model. This page puts numbers on the dilution: how long does entanglement last in warm matter, and what is exempt?
{: .thread }

## In brief
{: .no_toc }

- Decoherence is the leaking of a system's quantum coherence into entanglement with its environment. It is measured in the laboratory and, for charges and massive objects in warm surroundings, extremely fast.
- Calculated decoherence times for brains run from 10⁻²⁰ s for ions in a firing neuron to 10⁻⁴ s for microtubules on the proponents' figures. Both camps agree that superposed neural firing is unlikely; no decoherence time has been measured in a microtubule.
- Entanglement can end abruptly at a finite time while each part keeps much of its own coherence.
- Nuclear spins are protected, keeping their order for seconds in tissue and over an hour in a purpose-built molecule, but thermally prepared spin order is not entanglement, however long it lasts.
- At a single defect in a room-temperature crystal, control pulses stretch an electron spin's coherence from 148 ns to 38 µs, and entangled nuclear spins have been reported to last milliseconds; a laser keeps those spins far from thermal equilibrium.
- Drive plus dissipation can hold entanglement steady, but every such demonstration uses an engineered environment, not ordinary biological dissipation.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## Decoherence is entanglement with the environment

[Coherence](../appendix/glossary.md#coherence) is what lets one system be in a superposition, for instance an ion both inside and outside a cell membrane, and it shows itself as interference between the alternatives. When a water molecule or a photon interacts with the system in a way that depends on which alternative holds, the surroundings acquire a record, and system and environment become entangled. Viewed on its own, the system then behaves as if it were in one alternative or the other, and the interference is gone. That is [decoherence](../appendix/glossary.md#decoherence).

The global state of system plus environment loses nothing: the coherence becomes entanglement with so many surrounding particles that no one can gather it back. But the entanglement between two chosen parts of the system can fall to zero, even at a finite time (see below); what remains is each part's entanglement with the environment, which those parts cannot use. So entanglement private to a system, the kind a theory of mind might use, leaks into entanglement with everything else (see [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md)). Nor does decoherence explain why a measurement has a single outcome: it "by itself, cannot address the measurement problem in any substantial way" ([Schlosshauer 2019](../appendix/references.md#schlosshauer2019)).

## How fast, and what sets the rate

**Technical detail, in short:** The leaking into the surroundings (decoherence) is observed, and its calculated rate grows with the distance between the alternatives, until one collision is enough, and with the number of particles struck independently. The calculated figures are rough.
{: .es-gist }

Decoherence is observed, not only calculated. When gas was let into an interferometer carrying C70 fullerene molecules, the fringes faded as theory predicts; the authors found that "each collision leads to a complete loss of coherence" ([Hornberger et al. 2003](../appendix/references.md#hornberger2003)).

In the founding calculation, coherence across a distance d decays at a rate Λd², where the "localization rate" Λ depends on the environment and the object; the formula holds while the scattered particles' wavelength exceeds d ([Joos and Zeh 1985](../appendix/references.md#joos1985)). A worked example from their table: for a dust grain of radius 10 micrometers, the cosmic background radiation alone gives Λ ≈ 10⁶ per square centimeter per second. Across its own radius, d² = 10⁻⁶ cm², so coherence is lost in about 1/(10⁶ × 10⁻⁶) = 1 s, even in intergalactic space. These are order-of-magnitude figures ([Schlosshauer 2019](../appendix/references.md#schlosshauer2019)).

Two scaling rules matter for brains. Once the separation exceeds the wavelength of the colliding particles, one collision suffices ([Schlosshauer 2019](../appendix/references.md#schlosshauer2019)); ions and water at body temperature have thermal wavelengths of about 0.03 nm ([Tegmark 2000](../appendix/references.md#tegmark2000)), far below the separations at issue in a cell. And N constituents scattered independently decohere N times faster.

## The estimates for brains

Tegmark asked how long two proposed superpositions survive at 310 K ([Tegmark 2000](../appendix/references.md#tegmark2000)). One is a neuron superposed between firing and not firing: about a million sodium ions superposed inside and outside the membrane. The other is a [microtubule](../appendix/glossary.md#microtubule), a protein tube 24 nm across in the cell's skeleton, carrying a kink-like wave of about a thousand charges superposed across many tubulin units. He obtained 10⁻²⁰ to 10⁻¹⁹ s for the neuron and 10⁻¹³ s for the microtubule, against 10⁻⁴ to 10⁻³ s for a neuron firing, and concluded that both are classical "by a margin exceeding ten orders of magnitude".

Hagan, Hameroff and Tuszynski replied that he had modeled the wrong thing: [Orch OR](../appendix/glossary.md#orch-or), Hameroff and Penrose's theory, proposes superposed shapes of single tubulin proteins, not a traveling soliton ([Hagan et al. 2002](../appendix/references.md#hagan2002)). With a separation at the scale of atomic nuclei rather than 24 nm, a dipole in place of a thousand charges, and dielectric screening, they obtained 10⁻⁵ to 10⁻⁴ s, "eight or nine orders of magnitude longer". They also note that times this long "invalidate the assumptions of the derivation", so the figure is an argument that Tegmark's approximation does not fit their model, not a validated lifetime. They accepted his neuron result: "We agree that superpositions at the level of neural firing are unlikely". Further protections they proposed, such as metabolic pumping and ordered water, are offered as possibilities, not calculated; the figure of 10⁻² to 10⁻¹ s sometimes credited to this paper appears only in its preprint.

Neither estimate settled the matter. Rosa and Faber found that "the Hameroff-Penrose model is not compatible with decoherence" but rejected Tegmark's wider exclusion of any quantum brain ([Rosa and Faber 2004](../appendix/references.md#rosa2004)). A recalculation for potassium ions in an ion channel found picoseconds, "still not enough for cognitive processing" ([Salari et al. 2015](../appendix/references.md#salari2015)). Later critiques targeted biology: McKemmish and colleagues argued that tubulin lacks properties the original proposal requires ([McKemmish et al. 2009](../appendix/references.md#mckemmish2009)), and Reimers and colleagues that the coherent vibrational states some models need are "inaccessible in a biological environment" ([Reimers et al. 2009](../appendix/references.md#reimers2009)). Hameroff and Penrose revised the proposal; its critics judged the revision "not scientifically justified" ([Reimers et al. 2014](../appendix/references.md#reimers2014)), and the authors replied ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014b)).

This site found no later paper that re-derives either estimate, and no measured decoherence time for a microtubule. A 2026 synthesis sympathetic to microtubule coherence calls direct measurement "a necessary first step" ([Echternach 2026](../appendix/references.md#echternach2026)). Proponents argue that recent optical and pharmacological results show "functionally relevant quantum effects" in microtubules ([Wiest 2025](../appendix/references.md#wiest2025)); none of those results is a decoherence time, and they are assessed on [Coherence in neuronal microtubules](../evidence/microtubules.md).

One comparison puts the dispute in proportion (this site's arithmetic). Orch OR assigns 25 ms to a conscious event ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014)). Even the proponents' 10⁻⁴ s is 25 ms ÷ 0.1 ms = 250 times shorter, so the theory relies on the further protections, or on the suggestion that sequences of events of 10⁻⁷ to 10⁻⁶ s may suffice ([Hagan et al. 2002](../appendix/references.md#hagan2002)). Shorter events ease protection at the cost of size: by Orch OR's own relation between collapse time and the amount superposed, a 10⁻⁶ s event needs about 10¹⁴ tubulins, roughly 10⁸ neurons, against 2 × 10¹⁰ tubulins, about 20,000 neurons, for 25 ms (same source), about 5,000 times more.

## Entanglement can end before coherence does

Yu and Eberly studied two atoms that never interact, each losing energy to its own surroundings ([Yu and Eberly 2004](../appendix/references.md#yu2004)). Each atom's coherence decays smoothly and never quite reaches zero. Yet for a family of entangled starting states, labeled by a number a that sets the weight of both atoms being excited, the entanglement between them reaches exactly zero at a finite time whenever a > 1/3. This [entanglement sudden death](../appendix/glossary.md#entanglement-sudden-death) has been seen experimentally ([Almeida et al. 2007](../appendix/references.md#almeida2007)), and when the surroundings have a memory, entanglement can revive after vanishing ([Bellomo et al. 2007](../appendix/references.md#bellomo2007)).

![Line chart of entanglement (concurrence) against time for four starting states labeled by a parameter a. For a = 0 and a = 1/3 it decays smoothly and never reaches zero. For a = 0.5 it reaches exactly zero at time 1.04, and for a = 1 at time 0.53, while the coherence of a single qubit under the same noise is still decaying smoothly.](../assets/figures/sudden-death.svg)
*Two qubits that each lose energy to their own surroundings, modeled as empty and at zero temperature: for some starting states the entanglement does not just fade but ends at a finite time. By then a single qubit prepared in a superposition and exposed to the same noise would still keep 60% (a = 0.5) or 77% (a = 1) of its coherence; taken alone, each qubit of these pairs has no coherence to lose (toy model m05; a labels the starting state and sets the weight of both qubits being excited; time in units of the one-qubit decay time).*

| Starting state | Concurrence at start | Reaches zero at | Own coherence then |
|:--|--:|--:|--:|
| a = 0 | 0.6667 | never | not applicable |
| a = 1/3 | 0.3524 | never | not applicable |
| a = 0.5 | 0.3333 | 1.038 | 0.5952 |
| a = 1 | 0.6667 | 0.5348 | 0.7654 |

Concurrence measures two-qubit entanglement from 0 (none) to 1 (maximal); see [Entanglement and entangled ensembles](entanglement.md). The model also shows what renewal costs. Re-prepared every two death times, the a = 1 pair is entangled half the time with mean concurrence 0.0921; every twenty, 5% of the time with mean 0.00921 ([toy model m05](../appendix/toy-models.md#m05)). Once renewal is slower than the lifetime, average entanglement falls in inverse proportion to the renewal interval. The model assumes ideal re-preparation and says nothing about real loss rates.

![Two charts. Left: the concurrence of a pair of qubits against time. It starts at 0.667, falls to exactly zero after one lifetime, stays at zero for a second lifetime, and is then re-prepared; the saw-tooth repeats three times, so the pair is entangled half the time. Right: the share of time the pair is entangled against the interval between re-preparations: 100 percent at half a lifetime and at one lifetime, 50 percent at two, 20 percent at five and 5 percent at twenty.](../assets/figures/regeneration.svg)
*What renewal buys, as bookkeeping. A pair whose entanglement ends at a finite time is entangled for the whole of each lifetime and for none of the wait that follows, so the share of time entangled is the lifetime divided by the interval (toy model m05; ideal re-preparation assumed).*

| Re-prepared every | Share of time entangled | Mean concurrence |
|:--|--:|--:|
| half a lifetime | 100% | 0.3086 |
| one lifetime | 100% | 0.1842 |
| two lifetimes | 50% | 0.0921 |
| five lifetimes | 20% | 0.0368 |
| twenty lifetimes | 5% | 0.00921 |

Values from `series.regeneration_duty_cycle` and `series.regeneration_mean_concurrence`; "lifetime" here is the time at which the a = 1 pair's entanglement reaches zero.

## Protected degrees of freedom

Weakly interacting degrees of freedom decohere slowly: two trapped ions in vacuum have stayed entangled for more than 20 seconds ([Häffner et al. 2005](../appendix/references.md#haffner2005)). The price is that a weakly coupled system also acts weakly on anything else, the tension between protection and coupling that the [ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md) has to resolve.

### Nuclear spins

A nucleus such as a proton carries a spin, a tiny magnetic moment shielded by its electrons. In living human brain at 3 tesla, water protons keep longitudinal spin order (T1) for 1.33 s in gray matter and 0.83 s in white matter, and transverse phase coherence (T2) for about 80 to 110 ms ([Wansapura et al. 1999](../appendix/references.md#wansapura1999)). Phosphorus-31 in brain metabolites at 7 T has T1 of 1.13 to 6.79 s ([Ren et al. 2015](../appendix/references.md#ren2015)). These ensemble relaxation times show how weakly nuclear spins couple to their surroundings; they are not lifetimes of entanglement.

Thermal spins in a body are not entangled to begin with. At 3 T and 310 K only about ten protons in a million are net aligned with the field ([toy model m12](../appendix/toy-models.md#m12)), and the thermal state of spins that do not interact is a product of single-spin states, so it carries no entanglement; the weak couplings between distant water molecules do not change this ([Warren 2023](../appendix/references.md#kerskenscritiques)). For the few coupled spins in a molecule, states this close to random are provably separable: "NMR experiments performed to date have not produced genuinely entangled density matrices" ([Braunstein et al. 1999](../appendix/references.md#braunstein1999)).

> **Ten protons in a million.** A proton in a 3 tesla scanner can point along the field or against it, and the two states differ in energy by the Planck constant times the proton's precession frequency, 127.7 MHz:
>
> - energy gap: 6.626 × 10⁻³⁴ J s × 1.277 × 10⁸ per second = 8.46 × 10⁻²⁶ J;
> - thermal energy at body temperature, 310 K: 1.381 × 10⁻²³ J/K × 310 K = 4.28 × 10⁻²¹ J;
> - their ratio: 1.98 × 10⁻⁵.
>
> When the ratio is this small, the excess of spins pointing along the field is half of it: 9.9 × 10⁻⁶, about ten in a million. The other 999,990 are as likely to point one way as the other. That is the sense in which warm nuclear spins are almost perfectly random, and why magnetic resonance needs so many of them (toy model m12, keys `larmor_MHz_1H_3T`, `zeeman_ratio_1H_3T` and `polarization_1H_3T`).
{: .example }

Spin order can still last remarkably long. A [singlet state](../appendix/glossary.md#singlet-state) of two nuclei escapes their main relaxation route ([Carravetta et al. 2004](../appendix/references.md#carravetta2004)); a purpose-built pair of carbon-13 nuclei in degassed solution held singlet order for 4250 ± 130 s, about 71 minutes; dissolved oxygen cut this to 270 to 624 s ([Stevanato et al. 2015](../appendix/references.md#stevanato2015)). Neither paper claims entanglement: what survives is a thermal-size singlet-triplet imbalance, deep inside the unentangled region by the bound above (**Project inference**).

Entangled nuclear pairs in a warm liquid need a source far from equilibrium. Hydrogen's para form is the nuclear singlet: 25% para at room temperature, about 51% after equilibration at 77 K, and over 95% near 22 K ([Hövener et al. 2018](../appendix/references.md#hovener2018)). Dissolved in methanol, water, saline or water-diluted blood at 300 K, enriched hydrogen reverts in 10 to 300 minutes, extrapolated to about 25 minutes in whole blood ([Schmidt et al. 2019](../appendix/references.md#schmidt2019)). A reaction of pure parahydrogen produced a two-proton state in a room-temperature liquid with "an entanglement of formation of 0.822" ([Anwar et al. 2004](../appendix/references.md#anwar2004)). None of this was measured in a brain ([MRI, PET and nuclear spins](../evidence/imaging.md)).

Fisher's proposal for the brain uses phosphorus spins in [Posner molecules](../appendix/glossary.md#posner-molecule), with an estimated coherence time of about a day ([Fisher 2015](../appendix/references.md#fisher2015)). Spin chemists derived an upper bound of 37 minutes for entanglement between two such molecules and consider a few seconds more likely ([Player and Hore 2018](../appendix/references.md#player2018)); a simulation later found under a second, while proposing smaller calcium phosphate clusters that might hold it for hundreds of seconds ([Agarwal et al. 2023](../appendix/references.md#agarwal2023)). None is measured; see [Isotopes, spins and radical pairs](../evidence/isotopes-and-spins.md).

### Electron spins and electronic coherence

Electron spins couple more strongly. The leading hypothesis for the bird compass is a [radical pair](../appendix/glossary.md#radical-pair), two molecules or molecular fragments each with one unpaired electron, made together by light; to sense Earth's field the pair must last not much less than the 700 ns Larmor period ([Hore and Mouritsen 2016](../appendix/references.md#hore2016)). Pairs in purified robin cryptochrome, tested at millitesla fields, last about 100 ns, and the authors estimate that about 1 µs would be needed at Earth strength ([Xu et al. 2021](../appendix/references.md#xu2021)). Its leading theorist wrote in 2026 that the sensor's nature "is far from certain" ([Hore 2026](../appendix/references.md#hore2026)). A model inferred coherence "for at least tens of microseconds" from radio-frequency effects on robins ([Gauger et al. 2011](../appendix/references.md#gauger2011)), but the narrow-band effect it relied on failed a replication ([Schwarze et al. 2016](../appendix/references.md#schwarze2016)). A radical-pair compass would need coherent spin dynamics, though whether birds use one is still disputed ([Lam and Malkemper 2026](../appendix/references.md#lam2026); [Vortman et al. 2025](../appendix/references.md#vortman2025)), and Hore and Mouritsen conclude that "entanglement is not essential for a radical pair compass".

An electron spin at a defect in a crystal shows what protection costs when it is bought with control instead of isolation. At a carbon-related defect in hexagonal boron nitride at room temperature, the spin's phase is lost in about 19 ns if it is left alone, in 148 ns when one refocusing pulse cancels the slow part of the noise, and in 38 µs under a train of 1,024 such pulses, a method called [dynamical decoupling](../appendix/glossary.md#dynamical-decoupling); the spin's orientation relaxes in 52 to 220 µs, depending on the defect ([Gao et al. 2026](../appendix/references.md#gao2026), from the abstract, the supplementary information and the source data, where one caption and one table give 35 µs for the longest figure). The preprint adds that a signal parked on the neighboring carbon-13 nucleus lasted about 1 ms, against about 130 µs without that memory ([Gao et al. 2025](../appendix/references.md#gao2025)). These are times for one spin's coherence and for a stored signal. They are not lifetimes of the Bell states that the same experiment prepares, for which the preprint and the supplementary information give none ([Two spins in a warm crystal](entanglement.md#two-spins-in-a-warm-crystal)).

For entangled nuclear spins at a single defect in diamond the report is that correlations "persist on a millisecond time scale even at room temperature" ([Neumann et al. 2008](../appendix/references.md#neumann2008)), though a published comment holds that three of the six states reported "were not actually produced" ([Lovett and Benjamin 2009](../appendix/references.md#lovett2009)). All of these figures depend on a laser that keeps the spins far from thermal equilibrium and on trains of timed pulses. The laser's part has a counterpart in biology, since light also creates a radical pair in a definite spin state; the pulses have none that this site knows of (**Project inference**).

Electronic coherence is shorter still. In a photosynthetic protein it decays in about 60 fs at 296 K ([Duan et al. 2017](../appendix/references.md#duan2017)), and an 18-author reassessment found such coherences "too short lived to have any functional significance" ([Cao et al. 2020](../appendix/references.md#cao2020)). Two original proponents reply that coherence "contributes, but in a subtle way" ([Scholes and Fleming 2026](../appendix/references.md#scholes2026)). More is on [Quantum effects in living matter](../evidence/quantum-biology.md).

### Decoherence-free subspaces

Symmetry can also protect. If identical units couple to a common environment with equal strength, some collective states are invisible to it and could store information "in principle, for arbitrarily long time" ([Zanardi and Rasetti 1997](../appendix/references.md#zanardi1997)); such subspaces are stable to perturbations ([Lidar et al. 1998](../appendix/references.md#lidar1998)). The protection needs exactly that symmetry, and nothing shows that a disordered cell interior supplies it.

## Entanglement that recurs or is held steady

Dissipation can be designed so that an entangled state is where a system ends up; this site calls the result engineered dissipative entanglement. Any multipartite pure state can be made "the unique stationary state" of a designed dissipative process ([Kraus et al. 2008](../appendix/references.md#kraus2008)), reached "independent of the initial state" ([Verstraete et al. 2009](../appendix/references.md#verstraete2009)). Experiments have done it: two trapped ions held in an approximate Bell state, a maximally entangled pair, with fidelity 0.89(2) in a stepwise scheme ([Lin et al. 2013](../appendix/references.md#lin2013)); two superconducting qubits held in one "for an arbitrary time", with a steady-state fidelity of 67% against an entanglement threshold of 50% ([Shankar et al. 2013](../appendix/references.md#shankar2013)); two room-temperature cesium vapor cells of about 10¹² atoms each kept entangled for 0.04 s, losing it in 2 ms when the drive stopped, and the much-quoted hour holds only when conditioned on continuous measurement ([Krauter et al. 2011](../appendix/references.md#krauter2011)). In a rubidium vapor at 463 K, measurement put at least 1.52 × 10¹³ atoms into entangled states that the authors describe as "stabilized by entropy-generating mechanisms", namely random collisions ([Kong et al. 2020](../appendix/references.md#kong2020)).

The nearest proposal for biology is theoretical. Cai and colleagues modeled two spins on an oscillating molecular backbone in a hot, noisy bath, where entanglement "can persistently recur" although none survives at any fixed shape ([Cai et al. 2010](../appendix/references.md#cai2010)). The authors do not expect their approximations to hold well in real biological systems, and no experimental realization has been reported.

Every demonstration of a held entangled state uses a reservoir designed for the purpose, and the hot vapor needs an optical measurement to create its entanglement; none shows that the ordinary dissipation of a cell selects entangled states. The bearing on self-organization in nature is discussed on [Self-organization to realization](../beyond/self-organization.md).

## Lifetimes beside the timescales of experience

![Range chart on a logarithmic time axis from 10⁻²¹ seconds to 10⁶ seconds, in four groups: calculated decoherence times of charge superpositions in the brain (10⁻²⁰ to 10⁻⁴ s); measured lifetimes in warm matter and laboratory ensembles (60 femtoseconds to 300 minutes); lifetimes proposed by quantum theories of mind (25 milliseconds to about a day); and timescales of the brain and of experience (0.1 milliseconds to 3 seconds).](../assets/figures/timescales.svg)
*"Short-lived" depends on what carries the quantum order: published lifetimes, nearly all of them at room or body temperature, span more than twenty orders of magnitude. Spin relaxation times and nuclear singlet order measure spin order, the 7 ps diamond value a phonon's coherence, and the boron nitride value one electron spin's coherence under control pulses; none of these is a lifetime of entanglement. The value for nuclear spins in diamond is a lifetime of entanglement, as its abstract reports it. Hydrogen's para fraction passes the entanglement threshold for a singlet mixed with noise (a singlet fraction of one half, the same threshold as a singlet weight of one third on [Entanglement and entangled ensembles](entanglement.md#a-ladder-of-correlations)) only when prepared cold; reading it as entangled assumes the three triplet states are equally populated (this site's reading), and the abstract of the one report of such entanglement gives no lifetime for it. Calculated and proposed values are labeled as such.*

| Group | Item | Value | Basis | Source |
|:--|:--|:--|:--|:--|
| Brain, calculated | Neuron firing state, superposed ions (Tegmark) | 10⁻²⁰ to 10⁻¹⁹ s | calculated | [Tegmark 2000](../appendix/references.md#tegmark2000) |
| Brain, calculated | Microtubule kink of about 1,000 charges (Tegmark) | 10⁻¹³ s | calculated | [Tegmark 2000](../appendix/references.md#tegmark2000) |
| Brain, calculated | Microtubule with Orch OR inputs (Hagan et al.) | 10⁻⁵ to 10⁻⁴ s | calculated by proponents, who say it invalidates their derivation's assumptions | [Hagan et al. 2002](../appendix/references.md#hagan2002) |
| Warm matter | Photosynthetic protein (FMO), electronic coherence, 296 K | 60 fs | measured | [Duan et al. 2017](../appendix/references.md#duan2017) |
| Warm matter | Optical phonon shared by two diamonds, 300 K: phonon coherence time, not an entanglement lifetime | about 7 ps (6.9 ps) | measured | [Sprague 2014](../appendix/references.md#sprague2014), [Lee et al. 2011](../appendix/references.md#lee2011) |
| Warm matter | Cryptochrome radical pair, purified robin protein: pair lifetime (about 1 µs estimated as needed) | about 100 ns | measured in vitro | [Xu et al. 2021](../appendix/references.md#xu2021) |
| Warm matter | Electron spin at a defect in hexagonal boron nitride, room temperature: coherence time with one refocusing pulse and with 1,024, not an entanglement lifetime | 148 ns to 38 µs | measured | [Gao et al. 2026](../appendix/references.md#gao2026) |
| Warm matter | Carbon-13 nuclear spins at one defect in diamond, room temperature: entangled states, on "a millisecond time scale" (a comment disputes three of the six states) | milliseconds | measured | [Neumann et al. 2008](../appendix/references.md#neumann2008), [Lovett and Benjamin 2009](../appendix/references.md#lovett2009) |
| Warm matter | Two cesium vapor cells of about 10¹² atoms, room temperature: entanglement (0.04 s held by engineered dissipation) | 0.5 ms (2001) to 0.04 s (2011) | measured | [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001), [Krauter et al. 2011](../appendix/references.md#krauter2011) |
| Warm matter | Brain water protons at 3 T, T2 to T1: spin relaxation, not entanglement | 0.08 to 1.3 s | measured | [Wansapura et al. 1999](../appendix/references.md#wansapura1999) |
| Warm matter | Brain phosphorus-31 metabolites at 7 T, apparent T1: spin relaxation, not entanglement | 1.1 to 6.8 s | measured | [Ren et al. 2015](../appendix/references.md#ren2015) |
| Warm matter | Nuclear singlet order of a carbon-13 pair in solution: spin order, not entanglement | 71 min (4250 s) | measured | [Stevanato et al. 2015](../appendix/references.md#stevanato2015) |
| Warm matter | Parahydrogen dissolved in methanol, water, saline or diluted blood, 300 K: para-ortho conversion time | 10 to 300 min | measured | [Schmidt et al. 2019](../appendix/references.md#schmidt2019) |
| Proposed | Orch OR conscious event, collapse time (25 ms in 2014, 500 ms in 1996) | 25 to 500 ms | proposed | [Hameroff and Penrose 2014](../appendix/references.md#hameroff2014), [Hameroff and Penrose 1996](../appendix/references.md#hameroff1996b) |
| Proposed | Phosphorus spins in a Posner molecule (Fisher's estimate) | about 10⁵ s, about a day | proposed | [Fisher 2015](../appendix/references.md#fisher2015) |
| Proposed | Entanglement between Posner molecules, upper bound under ideal conditions | 37 min | calculated | [Player and Hore 2018](../appendix/references.md#player2018) |
| Brain and experience | Neuron firing | 0.1 to 1 ms | as given by Tegmark | [Tegmark 2000](../appendix/references.md#tegmark2000) |
| Brain and experience | Telling which of two stimuli came first | 20 to 50 ms | measured | [Herzog et al. 2016](../appendix/references.md#herzog2016) |
| Brain and experience | Time for a stimulus to reach experience | 60 to 500 ms | measured, as reviewed by Dainton | [Dainton 2023](../appendix/references.md#dainton2023) |
| Brain and experience | Specious present, published estimates (Strawson to Pöppel) | 0.3 to 3 s | proposed, estimates differ | [Dainton 2023](../appendix/references.md#dainton2023) |

The values span many orders of magnitude because the carriers differ: ion positions, electronic states, lattice vibrations, electron spins, nuclear spins. In the experiment with two diamonds the entanglement itself was checked only 350 fs after it was made ([Sprague 2014](../appendix/references.md#sprague2014)), and one critic argues the correlation is "not true nonlocal entanglement" ([Brezinski 2012](../appendix/references.md#brezinski2012)). Entangled nuclear spins at a defect in diamond reach milliseconds, the scale of one neuron's firing, and need a laser and tailored pulses to get there. Among measured values, only nuclear spin order and entanglement held by engineered dissipation reach the tens of milliseconds to seconds on which experience is organized, and that spin order is not itself entanglement unless, as in cold-prepared parahydrogen, it starts from a source far from equilibrium (**Project inference**). And there is no single "moment" of experience to compare against. Herzog and colleagues propose that unconscious processing "can last up to 400 ms" before a percept becomes conscious, while saying their experiment "cannot directly measure the duration of percepts" ([Herzog et al. 2016](../appendix/references.md#herzog2016)); critics argue the data fit "a continuous account of perception" ([Fekete et al. 2018](../appendix/references.md#fekete2018)). Estimates of the [specious present](../appendix/glossary.md#specious-present), the stretch experienced as now, run from about 300 ms to several seconds ([Dainton 2023](../appendix/references.md#dainton2023)).

## Four senses of "ephemeral"

1. **The lifetime of entanglement**, this page's subject.
2. **Its recurrence in driven systems**, where the renewal rate set against the lifetime is what counts.
3. **Brief moments of experience.** Whitehead called the final real things "drops of experience" ([Whitehead 1929](../appendix/references.md#whitehead1929)), and Orch OR holds that consciousness "consists of a sequence of discrete events" ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014)); see [Quantum theories of mind](../consciousness/quantum-mind.md).
4. **Short-lived subjects.** Strawson's "Pearl view" puts uninterrupted stretches of experience at "a few seconds at the most, a fraction of a second at the least" ([Strawson 1997](../appendix/references.md#strawson1997)); see [How self-aware entities arise](../beyond/selves.md).

None implies another (**Project inference**). Femtosecond entanglement would not make experience brief if a classical process integrated many such events, and brief episodes of experience would not show that entanglement is involved. The ephemeral sentience hypothesis joins the first two senses to the third; it is stated and tested on [its own page](../synthesis/ephemeral-sentience.md).

## Where this leaves the question

This page adds a structural point (**Project inference**). The interactions that let a system create entanglement and act on anything are the same interactions that leak its private entanglement into the environment. Proponents state the constraint from their side: Orch OR must "avoid premature entanglement with the random environment" ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014)). Nuclear spins keep their order for seconds but act weakly on neurons; ions act strongly on neurons and, on the published estimates, decohere far faster than any neural process. If sentience rode on entanglement in warm matter, it would have to be ephemeral and continually regenerated. Regeneration needs interaction, drive and dissipation, which the kinetic-linear regime lacks, so an entanglement-based mind in a warm brain would depend on classical, nonlinear, driven organization to renew its quantum ingredient. The metabolic pumping that Hagan and colleagues proposed is a mechanism of this kind, though Reimers and colleagues argue that the coherent, energy-pumped Fröhlich states Orch OR has invoked are "inaccessible in a biological environment".

This does not refute the entanglement family; it says what it must show. This site's assessment would change with a measured entanglement lifetime of milliseconds in neural tissue, an in-vivo entanglement witness that survives classical explanation, or evidence that ordinary biological dissipation selects entangled states.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| Decoherence turns a system's local coherence into entanglement with its environment, at rates that experiments confirm | **Established** | [Joos and Zeh 1985](../appendix/references.md#joos1985), [Hornberger et al. 2003](../appendix/references.md#hornberger2003), [Schlosshauer 2019](../appendix/references.md#schlosshauer2019) |
| Superposed neural firing would decohere far too fast to matter, a point both sides of the dispute accept | **Supported** | [Tegmark 2000](../appendix/references.md#tegmark2000), [Hagan et al. 2002](../appendix/references.md#hagan2002), [Salari et al. 2015](../appendix/references.md#salari2015) |
| Calculated microtubule decoherence times range from 10⁻¹³ s to 10⁻⁴ s depending on the model, and none has been measured | **Contested** | [Tegmark 2000](../appendix/references.md#tegmark2000), [Hagan et al. 2002](../appendix/references.md#hagan2002), [Rosa and Faber 2004](../appendix/references.md#rosa2004), [Echternach 2026](../appendix/references.md#echternach2026) |
| Entanglement between two systems can vanish at a finite time while each keeps much of its own coherence | **Established** | [Yu and Eberly 2004](../appendix/references.md#yu2004), [Almeida et al. 2007](../appendix/references.md#almeida2007), [toy model m05](../appendix/toy-models.md#m05) |
| Long-lived nuclear spin order made from thermal polarization is not entanglement | **Supported** | [Braunstein et al. 1999](../appendix/references.md#braunstein1999), [Warren 2023](../appendix/references.md#kerskenscritiques), [Stevanato et al. 2015](../appendix/references.md#stevanato2015), [toy model m12](../appendix/toy-models.md#m12) |
| Entangled nuclear pairs in warm liquids require a cold or chemically ordered source | **Project inference** | [Anwar et al. 2004](../appendix/references.md#anwar2004), [Hövener et al. 2018](../appendix/references.md#hovener2018), [toy model m12](../appendix/toy-models.md#m12) |
| Electronic coherence in a warm protein lasts tens of femtoseconds, radical pairs in purified cryptochrome last about 100 ns against an estimated microsecond needed, and no biological effect has been shown to need entanglement | **Supported** | [Duan et al. 2017](../appendix/references.md#duan2017), [Cao et al. 2020](../appendix/references.md#cao2020), [Hore and Mouritsen 2016](../appendix/references.md#hore2016), [Xu et al. 2021](../appendix/references.md#xu2021) |
| At a single defect in a room-temperature crystal, an electron spin's coherence lasts about 19 ns unaided and 38 µs under 1,024 control pulses, and entangled nuclear spins have been reported to last milliseconds | **Supported** | [Gao et al. 2026](../appendix/references.md#gao2026), [Neumann et al. 2008](../appendix/references.md#neumann2008), [Lovett and Benjamin 2009](../appendix/references.md#lovett2009) |
| Engineered drive and dissipation can hold entanglement steady, including at room temperature | **Established** | [Kraus et al. 2008](../appendix/references.md#kraus2008), [Lin et al. 2013](../appendix/references.md#lin2013), [Shankar et al. 2013](../appendix/references.md#shankar2013), [Krauter et al. 2011](../appendix/references.md#krauter2011) |
| If experience required entanglement in warm tissue, it would have to be continually regenerated by interacting, driven processes that the kinetic-linear regime lacks | **Project inference** | [toy model m05](../appendix/toy-models.md#m05), [Hameroff and Penrose 2014](../appendix/references.md#hameroff2014), [Cai et al. 2010](../appendix/references.md#cai2010) |

## Explore further

### Try it
{: .no_toc }

- Run `python3 models/m05_ephemeral_entanglement.py`. Part (b) is the sudden-death table above; part (c) is the renewal arithmetic.
- In that script, add `10.0` to `PERIODS_OVER_DEATH_TIME` and predict the share of time entangled and the mean concurrence before you run it. Both follow from the rows on either side.
- Run `python3 models/m12_spin_ensembles.py` and find the polarization of protons at 3 tesla. Then change `BODY_TEMPERATURE = 310.0` to `4.0`, the temperature of liquid helium. Three self-checks written for 310 K will fail, which is expected; look instead at the polarization, about eighty times larger, and at the entanglement test for two uncoupled spins, which still says none. Cooling orders such spins without entangling them.

### Questions to take further
{: .no_toc }

- The two published estimates for microtubules differ by eight or nine orders of magnitude and neither is a measurement. What would the first measurement have to control for to be believed by both sides?
- Nuclear spins last because they barely couple to anything. Is there any degree of freedom for which protection and coupling to neurons are not in tension, and what would make it special?
- A thousand timed pulses stretch one spin's coherence about 250-fold in a crystal. Could any rhythmic process in a cell play the part of the pulses, and what would it have to be locked to?
- The four senses of "ephemeral" are logically independent. Which pair would be the easiest to connect by experiment, and which the hardest?

### Sources to start with
{: .no_toc }

- [Schlosshauer 2019](../appendix/references.md#schlosshauer2019): a review of decoherence, including what it does not explain.
- [Tegmark 2000](../appendix/references.md#tegmark2000) with [Hagan et al. 2002](../appendix/references.md#hagan2002): the estimate that started the dispute over brains and the proponents' recalculation, best read as a pair.
- [Yu and Eberly 2004](../appendix/references.md#yu2004): entanglement ending at a finite time while each atom's coherence decays smoothly.
- [Krauter et al. 2011](../appendix/references.md#krauter2011) with [Kraus et al. 2008](../appendix/references.md#kraus2008): entanglement held steady by engineered dissipation at room temperature, and the theory showing that dissipation can be designed to do it.
- [Stevanato et al. 2015](../appendix/references.md#stevanato2015): nuclear singlet order lasting over an hour in a liquid, with no claim of entanglement.
- [Gao et al. 2026](../appendix/references.md#gao2026) with [Neumann et al. 2008](../appendix/references.md#neumann2008): what control buys at one crystal defect at room temperature, microseconds of coherence for an electron spin and, by report, milliseconds of entanglement among nuclear spins.

### Where this continues
{: .no_toc }

- The Bell states made at a crystal defect, and what their tomography certifies: [Entanglement and entangled ensembles](entanglement.md#two-spins-in-a-warm-crystal).
- What is established about quantum effects in warm biology: [Quantum effects in living matter](../evidence/quantum-biology.md).
- The measurements offered for microtubules: [Coherence in neuronal microtubules](../evidence/microtubules.md).
- Nuclear spins in tissue, and the parahydrogen case: [MRI, PET and nuclear spins](../evidence/imaging.md).
- These lifetimes turned into six requirements: [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md).
- Every known way of holding chosen entanglement, in one table, and the hypothesis that a brain holds some: [A thread held against chaos?](../synthesis/thread.md#what-holds-a-particular-pattern).

---

Previous: [When entanglement has a classical model](linear-equivalence.md) · Next: [Consciousness](../consciousness/index.md) · Main line, stop 5 of 13. Next stop: [What each theory requires](../consciousness/theories.md)
