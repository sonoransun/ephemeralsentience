---
title: Interactions create, kinetics carries, environments dilute
parent: Physics
nav_order: 3
description: "Why motion alone never entangles separate systems, how interactions make entanglement, free motion carries it, and the environment dilutes it."
---

# Interactions create, kinetics carries, environments dilute
{: .no_toc }

> **In plain words**
>
> Where does entanglement come from, how does it travel, and where does it go? It must be made by an interaction somewhere. Motion alone can carry it and redistribute it among regions of space, but cannot create it between distinguishable bodies that do not act on one another. On this site's reasoning, entanglement spanning a brain would need carriers other than nerve impulses, though no study has directly observed the required entanglement in the best-known proposed carrier. The surroundings dilute entanglement, and on this site's reading the interactions that let a system act are the ones that dilute its entanglement.
{: .plain }

This page is the quantum half of the site's claim about "kinetic and linear only" dynamics. Motion alone, however far it spreads a wave packet, never entangles distinguishable systems that do not interact. Entanglement is made by interactions, carried best by free motion, and diluted by the surroundings through the same kind of coupling that lets a system act.

> [The last page](entanglement.md) said what entanglement is. This one follows a single piece of it through its life: where it comes from, how it travels, and where it goes. The answers decide what "kinetic only" can and cannot contribute.
{: .thread }

## In brief
{: .no_toc }

- Evolution under a sum of one-body energies never changes the entanglement between those bodies, though it can change the entanglement between regions of space.
- Entanglement is made by an interaction somewhere; systems that never met can share it only by using up entanglement made elsewhere.
- Free motion carries entanglement well, and a passive beam splitter converts nonclassical light into entanglement without creating any from classical light.
- Nerve impulses are classical signals, which cannot create entanglement, so this site infers that entanglement spanning a brain would need quantum carriers.
- The environment dilutes entanglement by decoherence and by monogamy, and, on this site's reading, the couplings a system needs in order to act are the couplings that dilute it.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

![Three panels. First, two systems A and B joined by a coupling, with a link of entanglement between them: an interaction creates entanglement. Second, A and B far apart and moving away from each other, the link unchanged: free motion carries it. Third, A and B each surrounded by many small bodies, with links from each to its surroundings and only a faint link left between them: the surroundings dilute it.](../assets/figures/create-carry-dilute.svg)
*The page in one picture. Only the first step makes entanglement between A and B; the second moves it without changing it; the third spreads it among so many partners that the pair keeps almost none.*

## Motion alone never entangles

**Established:** if the energy of two systems is a sum of terms each involving only one of them, the entanglement between them never changes. Two systems are in a [product state](../appendix/glossary.md#product-state) when each has a state of its own and the pair is just the list; they are [entangled](../appendix/glossary.md#entanglement) when the joint state is neither a list nor a mixture of lists. A sum of one-body energies is the strict [kinetic](../appendix/glossary.md#kinetic) regime (K3), and it makes the evolution a product of one-body evolutions:

$$ H = H_A + H_B \quad \Longrightarrow \quad e^{-iHt/\hbar} = e^{-iH_A t/\hbar} \otimes e^{-iH_B t/\hbar} $$

Every accepted entanglement measure is unchanged by evolutions that act on one side only: "Local unitary operations leave E(σ) invariant" ([Vedral et al. 1997](../appendix/references.md#vedral1997); derived in [Horodecki et al. 2009](../appendix/references.md#horodecki2009) from the rule that no measure may grow under local operations).

In [toy model m01](../appendix/toy-models.md#m01), two particles fly freely and the position spread of one grows twentyfold, yet their entanglement stays at zero to rounding (a nat is the natural-log unit of information; one bit is 0.693 nats). A spring-like coupling k x₁x₂ is different: the [entanglement entropy](../appendix/glossary.md#entanglement-entropy) rises to 0.2782 nats and falls back periodically. In [toy model m03](../appendix/toy-models.md#m03), random one-qubit operations push a maximally entangled pair's overlap with its starting state down to 3.4 × 10⁻⁷, while its concurrence (an entanglement measure from 0 to 1) stays at 1.

![Two line charts. Left: the position width of a free particle grows from 0.7 to 14.2. Right: the entanglement between two particles stays at zero under free flight and separate traps, and oscillates between 0 and 0.278 nats under a linear coupling.](../assets/figures/kinetic-vs-coupled.svg)
*Motion alone, however much the wave packets spread, leaves two particles unentangled; a coupling between them entangles them, and because the coupling is linear a classical ensemble follows the same covariances exactly (toy model m01).*

| Quantity | Value | Model key |
|:--|--:|:--|
| Width of particle 1 at t = 0 | 0.7071 | `width_free_initial` |
| Width of particle 1 at t = 20 | 14.16 | `width_free_final` |
| Largest entanglement, free flight (nats) | 0 (3.2 × 10⁻¹⁴, rounding) | `max_entropy_free` |
| Largest entanglement, separate traps (nats) | 0 (8.2 × 10⁻¹⁵, rounding) | `max_entropy_traps` |
| Largest entanglement, linear coupling (nats) | 0.2782, first at t = 1.510 | `max_entropy_coupled` |
| Coupled pair is a product state again at | t = 4.967, then periodically | `closed_form_revival_time_coupled` |

One condition travels with the theorem: it holds for the division into parts in which the energy is a sum. "States that are entangled with respect to a given partition in subsystems can be separable with respect to another" ([Zanardi 2001](../appendix/references.md#zanardi2001)). A term that is one-body for particles can still couple regions of space, as the free-fermion example below shows.

## Creation needs an interaction somewhere

**Established:** entanglement is created only by an [interaction](../appendix/glossary.md#interaction), a term in the dynamics that couples subsystems, though not necessarily between the systems that end up sharing it. As Schrödinger put it when he named the phenomenon: "By the interaction the two representatives (or ψ-functions) have become entangled" ([Schrödinger 1935](../appendix/references.md#schrodinger1935)).

| Process | What couples | What ends up entangled | Source |
|:--|:--|:--|:--|
| Parametric down-conversion | Laser light and a crystal | Polarizations of two photons | [Kwiat et al. 1995](../appendix/references.md#kwiat1995) |
| Collisions | A molecule and gas particles | The molecule's position and the gas | [Hornberger et al. 2003](../appendix/references.md#hornberger2003) |
| Bond formation | An electron pair shared by two atoms | Two atom-centered orbitals | [Ding et al. 2023](../appendix/references.md#ding2023) |
| Positron annihilation | A positron and an electron | Polarizations of two 511 keV photons | [Watts et al. 2021](../appendix/references.md#watts2021) |
| Hyperfine coupling at a crystal defect | An electron spin and a neighboring carbon-13 nucleus | The two spins, once a laser has polarized them and tuned pulses have steered them | [Gao et al. 2026](../appendix/references.md#gao2026) |

Four of the rows need a qualifier. In fullerene beams passing through gas, "each collision leads to a complete loss of coherence" ([Hornberger et al. 2003](../appendix/references.md#hornberger2003)): the coherence became entanglement with the gas. "A single covalent bond equates to the entanglement 2 ln(2)" ([Ding et al. 2023](../appendix/references.md#ding2023), whose corrigendum, [Ding et al. 2026](../appendix/references.md#ding2026), leaves this value unchanged) holds for a hydrogen-like two-electron bond, in natural-log units, between two orbitals centered on the two atoms. Superselection rules, which forbid some superpositions of particle number, cut it to ln 2 or ½ ln 2. Described by bonding and antibonding orbitals, the same state has none, so this is mode entanglement of the kind discussed under free motion below. The same group found orbital correlations in molecules "mainly classical" ([Ding et al. 2021](../appendix/references.md#ding2021)), and an independent group finds them "predominantly classical" in natural orbitals ([Materia et al. 2024](../appendix/references.md#materia2024)). At the crystal defect the pulses alone would entangle nothing: a pulse that turns one spin whatever the other is doing is a local operation. The coupling between the spins is what lets a pulse be tuned to act on one only if the other points a given way, and what the article's tomography certifies is the polarized part of the pair's state ([Two spins in a warm crystal](entanglement.md#two-spins-in-a-warm-crystal)).

A typical PET scan involves about 10¹² annihilations. Compton-scattering measurements on the photon pairs give a correlation ratio of 1.85 ± 0.04, above the upper limit of 1.63 the authors give for unentangled, orthogonally polarized photons ([Watts et al. 2021](../appendix/references.md#watts2021)). This entanglement is "not accessible in state-of-the-art clinical Positron Emission Tomography" ([Moskal et al. 2026](../appendix/references.md#moskal2026)), and the [imaging page](../evidence/imaging.md) explains why it says nothing about the brain.

"Somewhere" is deliberate. Particles "which have never interacted in the past" can be entangled by entanglement swapping, but only by consuming pairs that an earlier interaction entangled ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)). And local operations can gain entanglement in a lucky run, though not on average: "entanglement itself can increase under local operations, even though its expectation cannot" ([Bennett et al. 1996](../appendix/references.md#bennett1996)).

## Passive linear coupling converts, it does not create

**Technical detail, in short:** A half-silvered mirror cannot entangle ordinary (classical) light, such as laser light, and converts into entanglement only light that is already not ordinary.
{: .es-gist }

A beam splitter, such as a half-silvered mirror, couples two light beams passively: it conserves photon number and only mixes the beams. **Established:** "If the input state is a classical state, the output state of a beam splitter must be a separable state" ([Wang 2002](../appendix/references.md#wang2002)), where "classical" covers laser light, thermal light and their mixtures.

[Toy model m02](../appendix/toy-models.md#m02) shows what gets through, in Rényi-2 entanglement entropy. Laser-like inputs give zero to rounding. One photon in one port gives ln 2 = 0.6931 nats. A [squeezed state](../appendix/glossary.md#squeezed-state), light whose noise is pushed below the vacuum level in one variable, gives 0.4338 nats at squeezing r = 1, while laser light of the same brightness gives zero. The device turns nonclassicality already present in one beam into entanglement between two.

![Horizontal bar chart of the entanglement between the two output beams of a beam splitter for six inputs. Classical inputs give zero: laser light with nothing in the other port, and two laser beams. Nonclassical inputs give more: squeezed light and nothing, 0.434 nats; one photon and nothing, 0.693 nats; one photon in each port, 0.693 nats; two photons in one port, 0.981 nats.](../assets/figures/beam-splitter.svg)
*A passive linear device gives back, as entanglement, only the nonclassicality it was fed. Brightness does not help: the brightest input here is laser light in one port, and it yields nothing (toy model m02).*

| Input to the beam splitter | Entanglement of the outputs (nats) | Model key |
|:--|--:|:--|
| Laser light in one port, nothing in the other | 0 | `renyi2_i_coherent_vacuum` |
| Laser light in both ports | 0 | `renyi2_vi_coherent_coherent` |
| Squeezed light (r = 1) in one port | 0.4338 | `renyi2_v_squeezed_vacuum` |
| One photon in one port | 0.6931 | `renyi2_ii_fock_1_0` |
| One photon in each port | 0.6931 | `renyi2_iii_fock_1_1` |
| Two photons in one port | 0.9808 | `renyi2_iv_fock_2_0` |

This does not mean linear coupling never entangles. A spring between two oscillators is just as linear in the sense L1, but it is not passive, and it entangles two uncoupled ground states, as m01 shows; in a chain of oscillators the entanglement appears when the coupling is switched on and then propagates ([Plenio et al. 2004](../appendix/references.md#plenio2004)). In quantum mechanics, then, interaction decides whether entanglement can be made. Whether it has an exact classical model is a separate question: entanglement made by linear couplings from Gaussian states, and probed only by Gaussian measurements such as position and momentum, has one, and escaping that model takes a non-Gaussian ingredient somewhere (a nonlinearity, a single photon, a photon-counting measurement), as the [classical-model page](linear-equivalence.md) explains.

## Free motion carries

Entanglement is carried best by free motion, rung 0 of the [ladder of regimes](../question/regimes.md). A satellite sent entangled photon pairs "to two locations separated by 1203 kilometers on Earth", and the stations recorded a Bell parameter of 2.37 ± 0.09, above the bound of 2 that no model with pre-set local instructions can exceed ([Yin et al. 2017](../appendix/references.md#yin2017)).

The best-known proposal for carrying entanglement between neurons uses molecules: [Fisher 2015](../appendix/references.md#fisher2015) argued that an enzyme releases phosphate pairs whose phosphorus nuclear spins are entangled, and estimated that calcium phosphate clusters (Posner molecules) could keep the spins coherent for about a day. The paper concerns "quantum cognition" and makes no claim about consciousness. Critics put an upper bound of 37 minutes on entanglement between two Posner molecules under idealized conditions and expect a few seconds ([Player and Hore 2018](../appendix/references.md#player2018)); a simulation finds subsecond decay, with smaller calcium phosphate dimers lasting hundreds of seconds ([Agarwal et al. 2023](../appendix/references.md#agarwal2023)). A 2026 review reports "no direct experimental observation of entanglement between nuclear spins in identified Posner molecules, either in vitro or in vivo" ([Ma and Wang 2026](../appendix/references.md#ma2026)), and another finds that no study has demonstrated entanglement in neural tissue by the standards used for controlled quantum systems ([Arias-Carrión et al. 2026](../appendix/references.md#arias2026)); the [isotopes page](../evidence/isotopes-and-spins.md) examines each step.

The subtle case is free identical particles. In [toy model m04](../appendix/toy-models.md#m04), fermions hop between neighboring sites of a 96-site ring without interacting, starting with every second site filled. The entanglement between a 16-site block and the rest grows at 1.763 nats per unit time, against 1.765 predicted by pairs of particles flying apart; without hopping it stays exactly zero.

![Line chart. The entanglement entropy of a 16-site block of free fermions rises from 0 almost linearly, then bends over and reaches 9.75 nats at time 12. A prediction from freely moving entangled pairs tracks it closely and reaches 9.90. The maximum possible is 11.09.](../assets/figures/free-fermion-growth.svg)
*With hopping alone and no interaction between particles, entanglement between a region of sites and the rest grows at a steady rate and then levels off, as if carried by pairs of particles flying apart. What grows is entanglement between regions, not between particles (toy model m04; Rényi-2 entropy in nats, time in units of 1/J).*

| Time (1/J) | Exact (nats) | Pair prediction (nats) |
|--:|--:|--:|
| 0 | 0 | 0 |
| 1 | 1.626 | 1.765 |
| 2 | 3.392 | 3.530 |
| 4 | 6.878 | 7.060 |
| 6 | 8.456 | 8.635 |
| 8 | 9.107 | 9.285 |
| 10 | 9.492 | 9.659 |
| 12 | 9.746 | 9.902 |

Largest possible for 16 sites: 11.09 nats (16 ln 2). Values from `series.renyi2` and `series.renyi2_quasiparticle`.

Free dynamics does change entanglement here, with two qualifications. What grows is [mode entanglement](../appendix/glossary.md#mode-entanglement) between regions, not entanglement between particles: the state stays a single Slater determinant, the simplest state identical fermions can have. And hopping, though one-body, couples neighboring sites, so in the division into sites it is an interaction; in momentum modes the same evolution creates none ([Zanardi 2002](../appendix/references.md#zanardi2002)). After such a sudden change a block's entropy "increases linearly with time t up to t=l/2v, after which it saturates" ([Calabrese and Cardy 2005](../appendix/references.md#calabrese2005)), with l the block length and v the top speed. The authors call the flying-pairs picture "not an ab initio calculation but rather a simplified model", and m04 shows slow growth continuing after the linear phase.

## Classical signals cannot spread entanglement

**Established:** local operations and classical communication ([LOCC](../appendix/glossary.md#locc)), meaning whatever each party does locally plus any exchange of ordinary messages, cannot entangle systems that start unentangled: "LOCC cannot create entanglement from an unentangled state" ([Plenio and Virmani 2007](../appendix/references.md#plenio2007)).

Nerve impulses are classical signals. Tegmark calculated that a neuron's firing state, as a superposition of about a million ions, would decohere in about 10⁻²⁰ s, against 10⁻⁴ to 10⁻³ s for firing ([Tegmark 2000](../appendix/references.md#tegmark2000)). Leading quantum-brain proponents accept this: "We agree that superpositions at the level of neural firing are unlikely" ([Hagan et al. 2002](../appendix/references.md#hagan2002)).
**Project inference:** entanglement spanning a brain would need quantum carriers, such as photons or Fisher's molecules, that cross the distance without decohering; the [quantum-mind page](../consciousness/quantum-mind.md) compares the proposals. A broader claim, that anything mediating entanglement must itself be quantum, underlies proposed tests of quantum gravity ([Bose et al. 2017](../appendix/references.md#bose2017); [Marletto and Vedral 2017](../appendix/references.md#marletto2017)) and an MRI study discussed on the [imaging page](../evidence/imaging.md), but its general form is disputed ([Hall and Reginatto 2018](../appendix/references.md#hall2018); [Fragkos et al. 2022](../appendix/references.md#fragkos2022)).

## Environments dilute

**Established:** [decoherence](../appendix/glossary.md#decoherence) is what happens when a system interacts with its surroundings: its superpositions become entanglement with the environment, spread over so many particles that in practice it cannot be recovered. The entanglement is diluted, not destroyed, and decoherence "by itself, cannot address the measurement problem in any substantial way" ([Schlosshauer 2019](../appendix/references.md#schlosshauer2019)).

Brain tissue gives a case: "Polarization-entangled photons traveling through brain tissue lose their entanglement via a decohering scattering interaction" ([Galvez et al. 2022](../appendix/references.md#galvez2022)), while photons that cross without scattering keep it ([Shi et al. 2016](../appendix/references.md#shi2016)). How fast decoherence acts inside neurons is disputed and has never been measured. Tegmark estimated 10⁻¹³ s for a kink-like excitation of about a thousand charges moving along a microtubule ([Tegmark 2000](../appendix/references.md#tegmark2000)). Proponents of [Orch OR](../appendix/glossary.md#orch-or), modeling superposed tubulin states instead, obtained 10⁻⁵ to 10⁻⁴ s, while noting that times this long "invalidate the assumptions of the derivation" ([Hagan et al. 2002](../appendix/references.md#hagan2002)). The [decoherence page](ephemerality.md) sets out the dispute.

The second dilution is [monogamy](../appendix/glossary.md#monogamy-of-entanglement): entanglement shared with many is thin for each. For qubits it holds exactly when measured by squared concurrence ([Coffman et al. 2000](../appendix/references.md#coffman2000); [Osborne and Verstraete 2006](../appendix/references.md#osborne2006)), as the [entanglement page](entanglement.md) explains. For random states, "Above six qubits very few states have any pairwise entanglement" ([Kendon et al. 2002](../appendix/references.md#kendon2002b)). In [toy model m11](../appendix/toy-models.md#m11) the share of entangled qubit pairs in random states falls from 100% for 3 qubits to 0% for 8 and 10, while each qubit's entanglement with the rest nears its maximum. A typical system whose parts have interacted widely ends up with each part entangled with the rest and with no other single part, though special states such as the W state keep pairwise entanglement (see the [cosmic-entanglement page](../beyond/cosmic-entanglement.md)).

![Two line charts against circuit layer, 1 to 12, for 8 qubits. Left: the number of qubit pairs entangled with each other rises to 7 of 28 after layer 2, then falls to zero from layer 7 on. Right: the mean entanglement of one qubit with the other seven rises from 0.488 to 0.681 nats, close to the maximum ln 2 = 0.693.](../assets/figures/dilution.svg)
*Dilution as it happens: eight qubits start unentangled and interact in pairs. Pairwise entanglement appears, peaks and is gone within a few rounds, while each qubit's entanglement with all the others climbs toward its maximum (toy model m11; the numbers are tabulated on the [toy models page](../appendix/toy-models.md#m11)).*

## The trade-off between keeping and using

**Project inference:** the interactions that let a system act are the interactions that dilute its entanglement. The satellite photons kept theirs over 1,203 km because they touched almost nothing, and for the same reason they did nothing on the way. A coupling strong enough to let entangled degrees of freedom change a neuron's firing also lets the tissue learn their state. This is the tension between protecting entanglement and coupling it to neuronal firing, two of the six requirements (E2 and E4) of the [ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md).

The laboratory shows two ways out. Isolation: two room-temperature vapor cells of about 10¹² cesium atoms each stayed entangled in their collective spins for 0.5 ms, and the authors note that a full "cat" state of so many atoms "would not survive even for a femtosecond" ([Julsgaard et al. 2001](../appendix/references.md#julsgaard2001)). Regeneration: engineered dissipation kept two such ensembles entangled for 0.04 s, but "If the entangling mechanism is turned off, the entangled state decays in 2ms" ([Krauter et al. 2011](../appendix/references.md#krauter2011)). The protections proposed for microtubules, such as metabolic pumping, are offered as possibilities rather than calculated ([Hagan et al. 2002](../appendix/references.md#hagan2002)).

A counterexample deserves record. In a rubidium vapor at 463 K, at least 1.52 × 10¹³ atoms entered entangled states after an optical measurement, an entanglement the authors call "stabilized by entropy-generating mechanisms", namely random collisions ([Kong et al. 2020](../appendix/references.md#kong2020)). It is collective, measurement-induced and in a vapor, not in tissue.

## Where this leaves the question

Kinetic-only dynamics (K3) can carry entanglement and redistribute it among regions, but it cannot create entanglement between distinguishable bodies whose energies are separate, so on its own it cannot be the source of entanglement between the parts of a system. Linear coupling (L1) can create entanglement, but from Gaussian states only of the Gaussian kind, which has an exact classical model for position-and-momentum measurements ([next page](linear-equivalence.md)). Entanglement that consciousness relied on would need a specific interaction to make it, carriers other than nerve impulses if it spanned distant parts of a brain, and protection or regeneration against the environment.

The question becomes one of rates and lifetimes. If the answer is "briefly, over and over", sentience built on entanglement would be ephemeral by construction; the [decoherence page](ephemerality.md) takes up the numbers.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| Evolution under a sum of one-body energies leaves the entanglement between those bodies unchanged, relative to that division into parts | **Established** | [Vedral et al. 1997](../appendix/references.md#vedral1997), [Horodecki et al. 2009](../appendix/references.md#horodecki2009), [Zanardi 2001](../appendix/references.md#zanardi2001), [toy model m01](../appendix/toy-models.md#m01), [toy model m03](../appendix/toy-models.md#m03) |
| Entanglement must be made by an interaction somewhere, and local operations with classical communication cannot raise it on average | **Established** | [Plenio and Virmani 2007](../appendix/references.md#plenio2007), [Bennett et al. 1996](../appendix/references.md#bennett1996), [Horodecki et al. 2009](../appendix/references.md#horodecki2009) |
| A passive linear device cannot entangle classical light; it converts nonclassicality into entanglement | **Established** | [Wang 2002](../appendix/references.md#wang2002), [toy model m02](../appendix/toy-models.md#m02) |
| Free hopping creates entanglement between regions of sites but none between momentum modes, and spreads it at first at a steady rate | **Established** | [Calabrese and Cardy 2005](../appendix/references.md#calabrese2005), [Zanardi 2002](../appendix/references.md#zanardi2002), [toy model m04](../appendix/toy-models.md#m04) |
| Nerve impulses are classical signals, so entanglement spanning a brain would need quantum carriers | **Project inference** | [Tegmark 2000](../appendix/references.md#tegmark2000), [Hagan et al. 2002](../appendix/references.md#hagan2002), [Plenio and Virmani 2007](../appendix/references.md#plenio2007) |
| Fisher's proposed molecular carrier between neurons, the Posner molecule, has no direct observation of the required entanglement, and its calculated lifetime is disputed | **Supported** | [Fisher 2015](../appendix/references.md#fisher2015), [Player and Hore 2018](../appendix/references.md#player2018), [Agarwal et al. 2023](../appendix/references.md#agarwal2023), [Ma and Wang 2026](../appendix/references.md#ma2026) |
| Monogamy dilutes entanglement among many parts, so typical states of many widely interacting parts have little pairwise entanglement | **Established** | [Coffman et al. 2000](../appendix/references.md#coffman2000), [Osborne and Verstraete 2006](../appendix/references.md#osborne2006), [Kendon et al. 2002](../appendix/references.md#kendon2002b), [toy model m11](../appendix/toy-models.md#m11) |
| The couplings that let entangled degrees of freedom act are the couplings that dilute them | **Project inference** | [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001), [Krauter et al. 2011](../appendix/references.md#krauter2011), [Kong et al. 2020](../appendix/references.md#kong2020) |

## Explore further

### Try it
{: .no_toc }

- Create: `python3 models/m03_local_vs_interacting.py` switches on an interaction between two qubits and watches the concurrence climb from 0 to 1, while a local field of the same strength leaves it at zero.
- Carry: in `models/m01_free_particles.py`, change `TRAP_W2 = 1.7` to `3.0`. The two particles now sit in very different traps; predict the entanglement between them before you run it.
- Convert: in `models/m02_beam_splitter.py`, change `SQUEEZE_R = 1.0` to `0.5` and predict the entanglement of the outputs. The rule is ln cosh r.
- Spread: in `models/m04_free_fermion_quench.py`, change `BLOCK_SITES = 16` to `8`. The ceiling halves, and the growth levels off sooner; one self-check, written for the 16-site block, will tell you it no longer applies.
- Dilute: in `models/m11_monogamy_dilution.py`, change `CIRCUIT_LAYERS = 12` to `20`. Does pairwise entanglement ever come back?

### Questions to take further
{: .no_toc }

- Free hopping creates entanglement between regions of sites and none between momentum modes. If a claim says "entanglement was created", what must it also say for the claim to be definite?
- The hot rubidium vapor keeps its entanglement because of collisions, not in spite of them. Does that weaken the "warm, wet and noisy" objection to quantum effects in tissue, or only show that the objection is about something other than temperature?
- This page infers that entanglement spanning a brain would need quantum carriers. What would count as observing such a carrier at work, as opposed to observing that it could exist?

### Sources to start with
{: .no_toc }

- [Horodecki et al. 2009](../appendix/references.md#horodecki2009): the standard review, used here for what local operations can and cannot do to entanglement.
- [Wang 2002](../appendix/references.md#wang2002): the theorem that a beam splitter cannot entangle classical light.
- [Yin et al. 2017](../appendix/references.md#yin2017): entangled photons sent from a satellite to stations 1,203 km apart, the cleanest case of carrying.
- [Calabrese and Cardy 2005](../appendix/references.md#calabrese2005): how entanglement between regions grows after a sudden change, and the picture of pairs flying apart.
- [Tegmark 2000](../appendix/references.md#tegmark2000) with [Hagan et al. 2002](../appendix/references.md#hagan2002): the calculation that nerve impulses and microtubule states decohere quickly, and the reply from proponents of a quantum role for microtubules.
- [Kong et al. 2020](../appendix/references.md#kong2020): the hot, strongly interacting vapor that this page records as a counterexample.

### Where this continues
{: .no_toc }

- The numbers for how fast the surroundings act: [Decoherence and ephemerality](ephemerality.md).
- The carriers that quantum theories of mind propose: [Quantum theories of mind](../consciousness/quantum-mind.md).
- Protection against coupling, as two of six requirements: [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md).
- The entangled photon pairs in every PET scan: [MRI, PET and nuclear spins](../evidence/imaging.md).
- The largest worked case of carriers that only carry, sunlight on its way to Earth: [What the Sun supplies](../beyond/sun.md#is-sunlight-entangled).

---

Previous: [Entanglement and entangled ensembles](entanglement.md) · Next: [When entanglement has a classical model](linear-equivalence.md) · Main line resumes at: [When entanglement has a classical model](linear-equivalence.md)
