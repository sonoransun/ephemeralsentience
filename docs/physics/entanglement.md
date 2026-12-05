---
title: Entanglement and entangled ensembles
parent: Physics
nav_order: 2
description: "What entanglement is, how it differs from ordinary correlation, how it is tested and measured, and which entangled ensembles laboratories have made."
---

# Entanglement and entangled ensembles
{: .no_toc }

Entanglement is a precise property of a joint quantum state, not a loose word for connection. This page says what it is, what it can and cannot do, and what laboratory "entangled ensembles" are. Some entanglement is common, though how common depends on how a system is divided into parts, so, this project infers, whatever might matter for a mind would be a particular, usable kind of it.

> [The last page](kinetic-and-linear.md) found the classical limit in linearity, not in motion. The seed question sets that regime against entanglement, so before the two can be compared this page says exactly what entanglement is, and what it is not.
{: .thread }

## In brief
{: .no_toc }

- Two systems are entangled when their joint state cannot be made by preparing each separately and sharing random numbers; correlation alone does not show it.
- Loophole-free Bell experiments show that some entangled correlations have no local classical explanation, yet entanglement alone cannot be used to send a signal.
- Entanglement comes in ordered strengths, has no single measure, cannot be created by local actions plus messages, and, measured by squared concurrence, is monogamous.
- The largest laboratory ensembles, up to about 10¹³ atoms and, certified by a spin-squeezing witness, up to 463 K, hold collective, spin-squeezed or single-excitation entanglement, none of them a "cat" state of the whole.
- How much entanglement a system holds depends on how it is divided into parts; this project's summary is that entanglement is cheap, while private, usable entanglement is expensive.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## Three kinds of joint state

Two systems can be related in three ways, and only the third is entanglement.

In a **[product state](../appendix/glossary.md#product-state)** each part has its own state and the whole is just the list:

$$ \lvert \psi \rangle = \lvert a \rangle \otimes \lvert b \rangle $$

A **[separable](../appendix/glossary.md#separable-state)** or [classically correlated](../appendix/glossary.md#classical-correlation) state is a statistical mixture of product states, a weighted average:

$$ \rho = \sum_i p_i \, \rho_A^{i} \otimes \rho_B^{i} $$

Two sealed envelopes, both holding "heads" or both "tails" according to one coin toss, are an example: the contents always agree, yet nothing about them is non-classical. A state that is not such a mixture is **[entangled](../appendix/glossary.md#entanglement)**. This definition is due to [Werner 1989](../appendix/references.md#werner1989). The simplest entangled state of two two-level systems (qubits) is a Bell state, in which neither qubit has a definite value but the two always agree:

$$ \lvert \Phi^{+} \rangle = \frac{1}{\sqrt{2}} \left( \lvert 00 \rangle + \lvert 11 \rangle \right) $$

Schrödinger coined the word in 1935: after two systems interact, "the two representatives (or ψ-functions) have become entangled". He called this "the characteristic trait of quantum mechanics, the one that enforces its entire departure from classical lines of thought" ([Schrödinger 1935](../appendix/references.md#schrodinger1935)).

[Toy model m03](../appendix/toy-models.md#m03) computes four diagnostics for one state of each kind:

| Diagnostic | Product | Classically correlated | Entangled (Bell state) |
|:--|--:|--:|--:|
| Mutual information (nats) | 0 | 0.6931 | 1.386 |
| Concurrence (0 to 1) | 0 | 0 | 1.000 |
| Smallest eigenvalue of the partial transpose | 0 | 0 | −0.5 |
| Largest CHSH value (local bound 2) | 2 | 2 | 2.828 |

Mutual information counts all correlation; the coin-toss state shares one bit, ln 2 = 0.6931 nats. The other rows respond only to entanglement. Concurrence is a two-qubit measure running from 0 (none) to 1 (a Bell state); the partial-transpose test detects entanglement by a negative value ([Peres 1996](../appendix/references.md#peres1996)). The lesson: **a correlation in one quantity, however strong, is not by itself evidence of entanglement**; showing entanglement takes correlations of the right kind, in more than one measurement (**Established**).

## Coherence is not entanglement

**[Coherence](../appendix/glossary.md#coherence)** is superposition within one system; entanglement is a relation between systems. A single qubit in superposition is coherent and entangled with nothing. But entanglement needs coherence of the joint state: remove it from an entangled pair and a coin-toss mixture is left, which in [toy model m07](../appendix/toy-models.md#m07) (using the singlet) reaches a CHSH value of at most 2.000, like any classical model. **[Decoherence](../appendix/glossary.md#decoherence)**, the loss of coherence by becoming entangled with the environment, is therefore also how entanglement between chosen parts is lost ([Decoherence and ephemerality](ephemerality.md)).

## Bell's theorem and the experiments

Some entangled correlations cannot be reproduced by any model in which each particle carries its own instructions and nothing passes between them. [Clauser et al. 1969](../appendix/references.md#clauser1969) turned Bell's theorem into a test for real experiments, called CHSH: each of two parties picks one of two measurements, each result is plus or minus one, and a combination S of four averaged products is formed. Local hidden-variable models keep S between −2 and 2; quantum mechanics allows up to 2√2 ≈ 2.83, a limit known as Tsirelson's bound ([Brunner et al. 2014](../appendix/references.md#brunner2014)). In [toy model m07](../appendix/toy-models.md#m07), all 16 deterministic local strategies give exactly ±2, random mixtures of them never exceed 2.000, and the singlet reaches 2.828.

> **Why 2 is the limit for any local model.** Give each particle its own instruction sheet, fixed in advance: Alice's will answer A to her first measurement and A′ to her second, Bob's will answer B or B′, and every answer is +1 or −1. For that pair the CHSH quantity is
>
> $$ S = AB + AB' + A'B - A'B' = A\,(B + B') + A'\,(B - B') $$
>
> B and B′ are either equal or opposite. If equal, the second bracket is 0 and the first is ±2; if opposite, the first is 0 and the second is ±2. Either way S is +2 or −2 for every pair, so its average over any mixture of instruction sheets lies between −2 and 2. That is the whole bound.
>
> The singlet's correlation for directions an angle θ apart is −cos θ. With settings at 0°, 90°, 45° and −45°, three of the four pairs of directions are 45° apart and the fourth is 135° apart, so S = −0.7071 − 0.7071 − 0.7071 − 0.7071 = −2.828. The bound is **Established** ([Clauser et al. 1969](../appendix/references.md#clauser1969)); the derivation is the standard one, and the numbers are those of toy model m07.
{: .example }

![Two line charts against angle from 0 to 180 degrees. Left: the correlation of two spin measurements. A local model with a shared hidden direction gives a straight line from −1 to 1; the entangled singlet gives minus the cosine. They agree at 0, 90 and 180 degrees and differ between: at 45 degrees the local model gives −0.5 and the singlet −0.707. Right: the CHSH combination of four such correlations. The local model stays between −2 and 2; the singlet reaches −2.828 at 45 degrees and 2.828 at 135 degrees.](../assets/figures/bell-correlations.svg)
*A local model can match the entangled pair at a few angles and nowhere between. The difference looks small in one correlation (left) and becomes a broken bound when four are combined (right) (toy model m07).*

| Quantity | Local model | Singlet | Model key |
|:--|--:|--:|:--|
| Correlation for directions 45° apart | −0.5 | −0.7071 | `series.E_shared_vector`, `series.E_singlet` |
| S at the settings 0°, 90°, 45°, −45° | −2.000 | −2.828 | `shared_vector_reference_S`, `singlet_reference_S` |
| Largest size of S over all settings tried | 2.000 | 2.828 | `shared_vector_grid_max_abs_S`, `singlet_grid_max_abs_S` |

Three experiments in 2015 agreed with quantum mechanics while closing the main loopholes together: electron spins 1.3 km apart gave S = 2.42 ± 0.20 from 245 trials, a probability of at most 0.039 under local realism ([Hensen et al. 2015](../appendix/references.md#hensen2015)); two photon experiments gave probabilities of 3.74 × 10⁻³¹ ([Giustina et al. 2015](../appendix/references.md#giustina2015)) and an adjusted 2.3 × 10⁻⁷ ([Shalm et al. 2015](../appendix/references.md#shalm2015)).

What these results exclude is local hidden-variable theories (**Established**). They do not show a controllable faster-than-light influence, and no experiment can exclude a correlation between hidden variables and the experimenters' choice of settings; that minority view, superdeterminism, is defended by [Hossenfelder and Palmer 2020](../appendix/references.md#hossenfelder2020).

## A ladder of correlations

Entanglement, steering and Bell nonlocality are successively stronger, and for mixed states each is a strict subset of the one before (**Established**). **Steering**, a word from the same 1935 paper ("steered or piloted"), means one party's choice of measurement shapes the other's system in ways no local description of it explains. **[Bell nonlocality](../appendix/glossary.md#bell-nonlocality)** means violating a Bell inequality. The Werner state, a singlet of weight p mixed with random noise, shows the rungs:

| Singlet weight p | What the state can do |
|:--|:--|
| 1/3 or less | Separable |
| Above 1/3, up to 1/2 | Entangled, but cannot steer with any measurement |
| Above 1/2, up to at least 0.6875 | Steers, yet a local model covers all projective (standard, sharp) measurements |
| Above a threshold between 0.6875 and 0.6960 | Bell-nonlocal under projective measurements |
| Above 1/√2 ≈ 0.707 | Violates the CHSH inequality |

Sources: [Wiseman et al. 2007](../appendix/references.md#wiseman2007), [Quintino et al. 2015](../appendix/references.md#quintino2015), [Renner 2024](../appendix/references.md#renner2024), [Designolle et al. 2023](../appendix/references.md#designolle2023). For pure states the three notions coincide. Below the ladder lies quantum discord, a non-classical correlation that even separable states can carry ([Modi et al. 2012](../appendix/references.md#modi2012)). So "non-classical", "entangled" and "nonlocal" are three different claims.

![A band from p = 0 to p = 1 divided into five parts, with the stretch from 0.66 to 0.74 enlarged beneath it. Up to one third the state is separable. From one third to one half it is entangled but cannot steer. From one half to at least 0.6875 it steers, yet a local model covers all projective measurements. The threshold for Bell nonlocality lies between 0.6875 and 0.6960. Above it the state is Bell-nonlocal, and above 1 over root 2, about 0.7071, it violates the CHSH inequality.](../assets/figures/correlation-ladder.svg)
*The table above as a picture. Adding noise to a singlet takes away its abilities one at a time: first the violation of the standard Bell test, then Bell nonlocality of any kind, then steering, and only at one third the entanglement itself.*

## Measuring entanglement

When the whole system is in a pure state, the **[entanglement entropy](../appendix/glossary.md#entanglement-entropy)**, the entropy of either part alone, is the natural and, under reasonable conditions, unique measure ([Plenio and Virmani 2007](../appendix/references.md#plenio2007)); the Bell state scores ln 2. For mixed states the entropy of a part also counts plain ignorance: two qubits in complete disorder have maximal entropy yet "can be prepared at zero cost, as an equal mixture of four product states" ([Bennett et al. 1996](../appendix/references.md#bennett1996)). Several mixed-state measures exist, and they can disagree. Any statement that a system holds some amount of entanglement must therefore name the measure and, as shown below, the division into parts. Laboratories rely on **witnesses**, measurable quantities that cross a threshold only for entangled states; each certifies something different.

## What local actions and messages cannot do

Separable states are exactly those two parties can prepare by **local operations and classical communication** ([LOCC](../appendix/glossary.md#locc)): anything done in their own laboratories, plus ordinary messages. Hence "LOCC cannot create entanglement from an unentangled state" ([Plenio and Virmani 2007](../appendix/references.md#plenio2007)), and LOCC cannot raise entanglement on average; single outcomes can gain, since "entanglement itself can increase under local operations, even though its expectation cannot" ([Bennett et al. 1996](../appendix/references.md#bennett1996)). LOCC can, however, concentrate partial entanglement the parties already share ([Bennett et al. 1996](../appendix/references.md#bennett1996b)). Systems need not have met to end up entangled: entanglement swapping entangles "two particles which have never interacted in the past" ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)) by consuming entanglement made elsewhere. An interaction must make it somewhere; [the next page](create-carry-dilute.md) follows how.

## Entanglement cannot signal

Whatever one party does to their half of an entangled pair, the statistics of the other's results do not change: "The statistics of Bob's result are not affected at all by what Alice may simultaneously do somewhere else" ([Peres and Terno 2004](../appendix/references.md#peres2004)). This **[no-signaling](../appendix/glossary.md#no-signaling)** theorem is **Established** in standard quantum mechanics; the correlations appear only when the two records are compared.

Its importance here runs the other way: it constrains changes to quantum dynamics. With the usual rules for states and probabilities, excluding signals forces linear dynamics for density matrices ([Simon et al. 2001](../appendix/references.md#simon2001)). So a modification that is to avoid signaling must keep the density matrix evolving linearly at the statistical level ([Bassi and Hejazi 2015](../appendix/references.md#bassi2015)), which stochastic collapse models are built to do. The conclusion holds generically, not always: schemes that change a premise of the argument escape it ([Kent 2005](../appendix/references.md#kent2005); [Bielińska et al. 2025](../appendix/references.md#bielinska2025)). The consequence for proposals that a mind biases quantum outcomes is taken up in [A fundamental force of consciousness?](../beyond/consciousness-as-force.md).

## Monogamy

Entanglement cannot be freely shared. For a pure state of three qubits, [Coffman et al. 2000](../appendix/references.md#coffman2000) proved that the squared concurrence ("tangle") of A with B plus that of A with C cannot exceed the tangle of A with the pair:

$$ \tau_{AB} + \tau_{AC} \le \tau_{A(BC)} $$

[Osborne and Verstraete 2006](../appendix/references.md#osborne2006) extended it to any number of qubits. This **[monogamy](../appendix/glossary.md#monogamy-of-entanglement)** depends on the measure: entanglement of formation is not monogamous ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)).

[Toy model m11](../appendix/toy-models.md#m11) gives the extremes. In the GHZ state, a superposition of 000 and 111, every pair has concurrence 0 while each qubit has tangle 1.000 with the other two. In the W state, one excitation shared three ways, each pair has concurrence 0.6667, and the pairwise tangles add to 0.4444 + 0.4444 = 0.8889, the qubit's whole tangle. In random pure states the share of qubit pairs entangled with each other falls from 100% for 3 qubits to 18.0% for 5 and 0% for 8 and 10, while each qubit's entanglement with the rest nears its maximum. [Kendon et al. 2002](../appendix/references.md#kendon2002b) found the same: "Above six qubits very few states have any pairwise entanglement". This concerns typical states; special states such as the W state, one excitation shared among the qubits, keep pairwise entanglement ([Dür et al. 2000](../appendix/references.md#dur2000)). [Entanglement from the beginning](../beyond/cosmic-entanglement.md) draws the cosmic consequences.

![Two charts against the number of qubits, 3 to 10. Left: the share of qubit pairs entangled with each other falls from 100 percent for 3 qubits to 77.5 percent for 4, 18 percent for 5, under 1 percent for 6 and none for 8 and 10. Right: the mean entanglement of one qubit with all the rest rises from 0.504 to 0.692 nats, approaching the maximum ln 2 = 0.693.](../assets/figures/monogamy-random.svg)
*Monogamy at work in random states: as more qubits share one state, each becomes more entangled with the rest taken together and less with any single partner (toy model m11; 20 random states of each size).*

| Qubits | Pairs entangled with each other | One qubit with the rest (nats) |
|--:|--:|--:|
| 3 | 100% | 0.504 |
| 4 | 77.5% | 0.598 |
| 5 | 18.0% | 0.649 |
| 6 | 0.67% | 0.666 |
| 8 | 0% | 0.687 |
| 10 | 0% | 0.692 |

The most one qubit can share is ln 2 = 0.693 nats. Values from `series.random_entangled_fraction` and `series.random_mean_entropy`.

## Entangled ensembles in the laboratory

An **[entangled ensemble](../appendix/glossary.md#entangled-ensemble)** is a many-particle system entangled in collective variables, such as the total spin of a gas, or among its members. The records below are not like-for-like: each uses a different witness, and the kind of entanglement differs.

| System | What is entangled | Conditions and duration | Kind |
|:--|:--|:--|:--|
| Two cesium vapor cells ([Julsgaard et al. 2001](../appendix/references.md#julsgaard2001)) | Collective spins, about 10¹² atoms per cell | Room temperature; 0.5 ms, gone after 0.8 ms | Gaussian, made by a measurement |
| Same platform ([Krauter et al. 2011](../appendix/references.md#krauter2011)) | About 10¹² atoms per cell, 0.5 m apart | Room temperature; 0.04 s by engineered dissipation; up to 1 h only with continuous measurement | Gaussian |
| Hot rubidium vapor ([Kong et al. 2020](../appendix/references.md#kong2020)) | At least 1.52 × 10¹³ of 5.32 × 10¹³ atoms, about 1 mm apart | 463 K; "tens of spin-thermalization times" | Macroscopic singlet (spin squeezing), made by a measurement |
| Two diamonds ([Lee et al. 2011](../appendix/references.md#lee2011); figures from [Sprague 2014](../appendix/references.md#sprague2014)) | One vibrational quantum shared by two millimeter-sized crystals | Room temperature; verified 350 fs after creation; phonon coherence time about 7 ps; no entanglement lifetime reported | Single excitation, heralded by a photon |
| Atomic ensemble ([McConnell et al. 2015](../appendix/references.md#mcconnell2015)) | 2,910 ± 190 of 3,100 atoms mutually entangled | Heralded by one photon | Single excitation, non-Gaussian |
| Solid-state memory ([Fröwis et al. 2017](../appendix/references.md#frowis2017)) | 16 million genuinely multipartite-entangled atoms | Made by absorbing one photon | Single excitation |
| Copper carboxylate crystal ([Souza et al. 2009](../appendix/references.md#souza2009)) | Spins of a solid in thermal equilibrium | Estimated up to about 630 K | Inferred from magnetic susceptibility |

Three things stand out. First, none is a "Schrödinger cat" state of a whole ensemble; Julsgaard and colleagues note that "entanglement manifests itself only in the collective properties of the two ensembles". The two largest counts are of different kinds. In the cesium cells the collective spins, treated as continuous variables, are in a two-mode squeezed state, which is **[Gaussian](../appendix/glossary.md#gaussian-state)**: the kind that quadratic, that is linear, dynamics produce, and under the matching measurements it has an exact classical statistical model ([When entanglement has a classical model](linear-equivalence.md)). The hot-vapor state is instead a "macroscopic singlet", made by measurement in a strongly interacting vapor: its total spin is near zero, with reduced noise in all components, so it is neither Gaussian nor made by linear dynamics, and that classical model does not apply to it. Second, long durations are engineered: in the hour-long case the atoms reach "a steady state which is, however, not entangled" unless the measurement record is used ([Krauter et al. 2011](../appendix/references.md#krauter2011)). Third, the most striking claims are the least direct. At 463 K, Kong and colleagues inferred entanglement from a spin-squeezing witness and describe it as "stabilized by entropy-generating mechanisms", namely frequent collisions. The 630 K figure is an estimate from bulk data, with no independent replication found. One little-cited critique argues that the diamond correlation is "not true nonlocal entanglement" ([Brezinski 2012](../appendix/references.md#brezinski2012)).

## Cheap and expensive entanglement

Reviews call entanglement both "very fragile to environment" ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)) and "ubiquitous and robust" ([Vedral 2008](../appendix/references.md#vedral2008)), and both are right about different things.

Ubiquity needs its scope stated. Ground states of coupled systems can be entangled: for a closed chain of masses joined by springs, the entanglement between its halves is independent of length ([Audenaert et al. 2002](../appendix/references.md#audenaert2002)). "A single covalent bond equates to the entanglement 2 ln(2)" ([Ding et al. 2023](../appendix/references.md#ding2023); its corrigendum, [Ding et al. 2026](../appendix/references.md#ding2026), leaves this value unchanged), but that figure is the relative entropy of entanglement, in natural-log units, for a hydrogen-like two-electron bond. It counts entanglement between two atom-centered orbitals rather than two labeled electrons, falls to ln 2 or ½ ln 2 under the superselection rules that limit what can be measured, and is zero when the same state is described in bonding and antibonding orbitals. The same group found earlier that "the total correlation between orbitals is mainly classical" ([Ding et al. 2021](../appendix/references.md#ding2021)), and an independent study suggests that in natural orbitals such correlations are "predominantly classical" ([Materia et al. 2024](../appendix/references.md#materia2024)). The vacuum of a free quantum field maximally violates Bell inequalities for suitable observables in separated regions ([Summers and Werner 1987](../appendix/references.md#summers1987b)), but only for idealized observables of a field with infinitely many degrees of freedom; for finitely many field modes, "entanglement between finite-dimensional subsystems is not common at all" ([Agullo et al. 2023](../appendix/references.md#agullo2023)).

**Project inference.** The fragility concerns a particular entanglement between chosen parts, which usually decays once either part interacts with an uncontrolled environment; the prepared ensembles above persist only while they are isolated, driven or monitored. Hence the slogan: entanglement is cheap, while private, usable entanglement is expensive.

## It depends on how the world is divided

Whether a state is entangled depends on how the system is divided into subsystems (**Established**). The division, and with it "the associated notion of quantum entanglement", are "relative and observable-induced", fixed by which interactions and measurements are available ([Zanardi et al. 2004](../appendix/references.md#zanardi2004)). For electrons on two lattice sites, hopping between the sites creates entanglement between them and none between momentum modes ([Zanardi 2002](../appendix/references.md#zanardi2002)). The mathematics is not in dispute; whether nature privileges one division is. [Cotler et al. 2019](../appendix/references.md#cotler2019) argue that a Hamiltonian's energy spectrum "almost always encodes a unique description of local degrees of freedom when such a description exists", and [Carroll and Singh 2021](../appendix/references.md#carroll2021c) propose choosing the division that gives quasi-classical dynamics. A theory in which entanglement marks one subject must say which division it uses; [The unity argument for entanglement](../consciousness/unity-argument.md) takes this up.

## Identical particles and mode entanglement

For identical particles, such as the electrons in a molecule, entanglement has "diverse, sometimes discordant definitions" ([Benatti et al. 2020](../appendix/references.md#benatti2020)). Take one photon split between two paths. Counted as **[mode entanglement](../appendix/glossary.md#mode-entanglement)**, between the paths, it is entangled ([van Enk 2005](../appendix/references.md#vanenk2005)); on an operational definition respecting particle-number conservation, its entanglement between particles is zero ([Wiseman and Vaccaro 2003](../appendix/references.md#wiseman2003)). Experimentally, such a photon can steer ([Fuwa et al. 2015](../appendix/references.md#fuwa2015)). Claims about entanglement among electrons in biomolecules inherit this ambiguity.

## Where this leaves the question

For the seed question, entanglement is a joint state that no local preparation plus shared randomness can produce, whose strongest forms defeat every local classical model, and which cannot by itself carry a message. In weak or partition-dependent forms it is common: in ground states of coupled systems, in chemical bonds on one choice of orbitals, and in the vacuum of a field taken as a whole.

**Project inference.** If entanglement by itself sufficed for experience, experience would be very widespread too. If entanglement is required, it cannot be the whole story: the entanglement that matters must be private to the system, structured, long-lived enough and coupled to function, which restates protection (E2), scale (E3), coupling (E4) and individuation (E6) of the [ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md). The laboratory record shows how hard that kind is to get: the largest ensembles hold collective states, and the cesium-cell states are Gaussian, with an exact classical model under Gaussian measurements, though the hot-vapor result shows that frequent collisions need not destroy entanglement.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| A state is entangled when it is not a mixture of product states; correlation alone does not show entanglement | **Established** | [Werner 1989](../appendix/references.md#werner1989), [Plenio and Virmani 2007](../appendix/references.md#plenio2007), [toy model m03](../appendix/toy-models.md#m03) |
| Some entangled correlations violate Bell inequalities, excluding local hidden-variable theories; loophole-free tests confirm this | **Established** | [Clauser et al. 1969](../appendix/references.md#clauser1969), [Hensen et al. 2015](../appendix/references.md#hensen2015), [Giustina et al. 2015](../appendix/references.md#giustina2015), [Shalm et al. 2015](../appendix/references.md#shalm2015), [toy model m07](../appendix/toy-models.md#m07) |
| Entangled, steerable and Bell-nonlocal states form a strict hierarchy for mixed states | **Established** | [Wiseman et al. 2007](../appendix/references.md#wiseman2007), [Quintino et al. 2015](../appendix/references.md#quintino2015) |
| Local operations and classical communication cannot create entanglement or raise it on average, and entanglement alone cannot signal | **Established** | [Plenio and Virmani 2007](../appendix/references.md#plenio2007), [Bennett et al. 1996](../appendix/references.md#bennett1996), [Peres and Terno 2004](../appendix/references.md#peres2004) |
| For qubits, squared concurrence is monogamous, and typical many-qubit states have almost no pairwise entanglement | **Established** | [Coffman et al. 2000](../appendix/references.md#coffman2000), [Osborne and Verstraete 2006](../appendix/references.md#osborne2006), [Kendon et al. 2002](../appendix/references.md#kendon2002b), [toy model m11](../appendix/toy-models.md#m11) |
| The largest laboratory entangled ensembles found hold collective, spin-squeezed or single-excitation entanglement, not a cat state of the whole | **Supported** | [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001), [Kong et al. 2020](../appendix/references.md#kong2020), [Fröwis et al. 2017](../appendix/references.md#frowis2017) |
| Whether, and how much, a state is entangled depends on the division into subsystems | **Established** | [Zanardi et al. 2004](../appendix/references.md#zanardi2004), [Ding et al. 2023](../appendix/references.md#ding2023) |
| Entanglement is cheap, while private, structured, long-lived and functional entanglement is expensive | **Project inference** | This page, from the sources above |

## Explore further

### Try it
{: .no_toc }

- Run `python3 models/m07_chsh.py`. Its first table gives the largest S found for each kind of model: 2 for all 16 instruction sheets, for 10,000 random mixtures of them and for a model with a shared hidden direction, and 2.828 for the singlet. Run it with `--json` and look at `deterministic_S`: eight sheets give +2 and eight give −2, as the worked example says they must.
- In that script, raise `MIXTURES = 10000` to `50000` and predict the largest S that any random mixture of local strategies reaches. More tries do not help: the bound is a ceiling, not an average.
- Run `python3 models/m03_local_vs_interacting.py` and find the three-state table. Then change `SEED = 3` to any other number: the random rotations differ, and the entanglement of the Bell state still does not move.
- In `models/m11_monogamy_dilution.py`, change `RANDOM_QUBIT_COUNTS = [3, 4, 5, 6, 8, 10]` to `[3, 4, 5, 6, 7, 8]` and predict the share of entangled pairs at 7 qubits before you run it.

### Questions to take further
{: .no_toc }

- Whether a state is entangled depends on how the system is divided into parts. For a brain, what would fix the division: its anatomy, its dynamics, or the theory of consciousness one starts from?
- Entanglement, steering and Bell nonlocality are different strengths of correlation. When a theory of mind appeals to "non-classical correlation", which strength does it need, and does it say?
- The largest laboratory ensembles hold collective, squeezed or single-excitation entanglement. What would "private, structured, long-lived" entanglement in a tissue have to look like for a witness to certify it?

### Sources to start with
{: .no_toc }

- [Horodecki et al. 2009](../appendix/references.md#horodecki2009): the standard review of entanglement, used throughout this page.
- [Brunner et al. 2014](../appendix/references.md#brunner2014): a review of Bell nonlocality, including the limits 2 and 2√2.
- [Hensen et al. 2015](../appendix/references.md#hensen2015): one of the three loophole-free Bell experiments of 2015, with electron spins 1.3 km apart.
- [Coffman et al. 2000](../appendix/references.md#coffman2000): the proof that entanglement among three qubits cannot be freely shared.
- [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001) with [Kong et al. 2020](../appendix/references.md#kong2020): two entangled ensembles of about a trillion atoms or more, one Gaussian at room temperature and one hot and strongly interacting.
- [Zanardi et al. 2004](../appendix/references.md#zanardi2004): why entanglement is relative to the choice of subsystems.

### Where this continues
{: .no_toc }

- Where entanglement comes from and where it goes: [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md).
- The entanglement that a classical ensemble reproduces: [When entanglement has a classical model](linear-equivalence.md).
- The argument that a unified experience needs an entangled basis: [The unity argument for entanglement](../consciousness/unity-argument.md).
- "Everything is entangled", weighed: [Entanglement from the beginning](../beyond/cosmic-entanglement.md).

---

Previous: [What kinetic, linear dynamics can and cannot do](kinetic-and-linear.md) · Next: [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md)
