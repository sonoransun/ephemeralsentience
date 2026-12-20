---
title: When entanglement has a classical model
parent: Physics
nav_order: 4
description: "Gaussian entanglement, made by linear dynamics and measured in position and momentum, has an exact classical model. Escaping it needs a non-Gaussian step."
---

# When entanglement has a classical model
{: .no_toc }

> **In plain words**
>
> Can entanglement made by effects that only add up do anything that ordinary (classical) particles cannot? When it is made from ordinary states (physicists call them Gaussian) and measured in position and momentum, such particles, plus a limit on what observers may know, reproduce every prediction. That match does not prove that nothing quantum is there. On this site's reasoning, anything more that entanglement does requires another kind of state, measurement or interaction, which by itself is not enough.
{: .plain }

Linear dynamics can make as much entanglement as anyone likes. Entanglement made that way from Gaussian starting states, and measured in positions and momenta, has an exact classical model: a cloud of points moving like ordinary particles, plus a limit on what an observer may know, reproduces every prediction about it. That answers the seed question in its most literal form and places whatever is distinctive about entanglement outside the Gaussian regime: it needs a non-Gaussian state, measurement or interaction, even if the dynamics stay linear.

> [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md) showed that a linear coupling, unlike free motion, can entangle. That gives the seed question its sharpest form: can entanglement made by linear dynamics do anything that a classical ensemble of moving points cannot?
{: .thread }

## In brief
{: .no_toc }

- When a system's energy is at most quadratic in positions and momenta, its quantum phase-space distribution moves exactly as a classical cloud of points would.
- Gaussian quantum mechanics (Gaussian states, dynamics and measurements), strongly entangled squeezed pairs included, is efficiently simulable and is reproduced in full by classical mechanics with a restriction on knowledge.
- The founding entangled atomic ensembles of the laboratory are Gaussian; two leading non-Gaussian ones were each prepared with a single photon.
- The way out is a non-Gaussian ingredient: a higher-order interaction, a non-Gaussian source, or a measurement such as photon counting, even while the dynamics stay linear.
- A matching classical model does not prove that nothing quantum is there, but it means Gaussian entanglement probed this way cannot be evidence of anything a kinetic ensemble could not do.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## The literal question

Linear dynamics does create entanglement; the question is whether that entanglement can do anything a classical system cannot. Free motion never changes the entanglement between distinguishable systems, for a fixed division into parts. A spring-like coupling creates it (0.2782 nats for two particles in [toy model m01](../appendix/toy-models.md#m01)), while a passive coupling such as a beam splitter only converts nonclassicality already present ([Interactions create, kinetics carries, environments dilute](create-carry-dilute.md)).

"Linear" here means sense L1 of [Reading the seed question](../question/readings.md): superposition holds for the system's own variables, so the energy (the Hamiltonian) has no term beyond second order in positions and momenta. Free particles, springs, beam splitters and squeezers qualify. Quantum theory's own linearity, in how the state vector evolves, is a different thing.

## Phase space and the Wigner function

**Technical detail, in short:** When effects only add up, the quantum description (the Wigner function) moves exactly as a cloud of ordinary (classical) particles would. A fully ordinary account also needs a starting description that does not dip below zero, and ordinary measurements.
{: .es-gist }

Under quadratic Hamiltonians the quantum description moves exactly like a classical one. A classical particle's state is a point in phase space, a plane with position q on one axis and momentum p on the other. An uncertain state is a probability distribution over that plane, which the Liouville equation moves by carrying each point along its trajectory. The quantum counterpart, the [Wigner function](../appendix/glossary.md#wigner-function), lives on the same plane and gives the predictions for position and momentum, but it may dip below zero, so it is called a quasi-probability. For a particle of mass m in a potential V it obeys

$$ \frac{\partial W}{\partial t} = -\frac{p}{m}\,\frac{\partial W}{\partial q} + V'(q)\,\frac{\partial W}{\partial p} + (\text{terms in } \hbar^2 V''' , \ \hbar^4 V^{(5)} , \dots) $$

The first two terms are the classical Liouville equation; the corrections involve only third and higher derivatives of the potential, so for a Hamiltonian at most quadratic, "e.g. a free particle or an harmonic oscillator", the quantum and classical equations coincide ([Hillery et al. 1984](../appendix/references.md#hillery1984)). In m01, 100,000 classical points moved by the same linear map as the spring-coupled, entangled pair reproduce its quantum covariances to within 0.0040.

The equation holds for negative Wigner functions too, so classical-looking motion does not by itself make a state classical: "the difference between a classical and a quantum ensemble is the restriction on the initial conditions" (Hillery et al.). A fully classical account also needs a non-negative starting distribution and measurements with a classical description ([Bartlett et al. 2012](../appendix/references.md#bartlett2012)).

## Gaussian states

A [Gaussian state](../appendix/glossary.md#gaussian-state) has a Wigner function shaped like a smooth hump: the vacuum, laser light, thermal light, and [squeezed states](../appendix/glossary.md#squeezed-state), whose hump is narrowed in one direction and stretched in the other. Quadratic Hamiltonians keep Gaussian states Gaussian, and a pure state has a nowhere-negative Wigner function only if it is Gaussian (Hudson's theorem, as restated by [Gross 2006](../appendix/references.md#gross2006)).

The standard entangled example is the two-mode squeezed state, made from two empty modes by a pair-creating quadratic Hamiltonian with squeezing parameter r. In [toy model m10](../appendix/toy-models.md#m10) its entanglement entropy is 1.620 nats at r = 1 and 199.6 at r = 100, growing without limit. The Duan criterion, a sum of two variances, detects it: every separable state gives at least 2, and for Gaussian states falling below 2 is necessary and sufficient for entanglement ([Duan et al. 2000](../appendix/references.md#duan2000)). At r = 1 the sum is 0.2707.

Yet the state's Wigner function is positive everywhere ([Martin 2019](../appendix/references.md#martin2019)). In m10, 200,000 classical points moved by the same linear map reproduce its covariances to within 0.0074 and give a Duan sum of 0.2712. **Project inference**: classical points can pass the test because its bound of 2 assumes that each subsystem obeys the quantum uncertainty principle. The witness shows the state is not a mixture of quantum product states; it does not exclude a classical model.

> **Reading the entanglement test.** The Duan sum adds two variances (a variance is a spread squared): that of the difference of the two positions and that of the sum of the two momenta. Any state that is a mixture of quantum product states gives at least 2. For the squeezed pair each variance is e<sup>−2r</sup>, in units where an empty mode, the vacuum, has variance ½ in position and in momentum, so the sum is 2e<sup>−2r</sup>:
>
> - r = 0, no squeezing: 2 × 1 = 2.000, exactly on the boundary;
> - r = 0.5: 2 × 0.3679 = 0.7358;
> - r = 1: 2 × 0.1353 = 0.2707;
> - r = 2: 2 × 0.0183 = 0.0366.
>
> Each unit of squeezing divides the sum by e², about 7.4, so the test is passed by an ever wider margin. Now move 200,000 classical points, each with a definite position and momentum, by the same linear map: at r = 1 their sum is 0.2712, the same number to within sampling error. The test tells the squeezed pair from every unentangled quantum state and cannot tell it from a cloud of classical points (toy model m10, keys `duan_sum_r_1` and `ensemble_duan_sum`; the reading is **Project inference**).
{: .example }

## A classical reconstruction

Bartlett, Rudolph and Spekkens built a classical theory that matches Gaussian quantum mechanics prediction for prediction. They take Liouville mechanics, the statistics of classical particles, and add an [epistemic restriction](../appendix/glossary.md#epistemic-restriction): a classical uncertainty principle on what can be known about positions and momenta, with maximum entropy for what is known. The allowed preparations, transformations and measurements are isomorphic to those of Gaussian quantum mechanics "and generate the same experimental statistics" ([Bartlett et al. 2012](../appendix/references.md#bartlett2012)). Every system has a definite position and momentum; the quantum state describes knowledge of them.

The model reproduces no-cloning, the original Einstein-Podolsky-Rosen correlations, teleportation, dense coding, key distribution and many aspects of entanglement theory. It does not reproduce Bell-inequality violations, contextuality (outcomes depending on what else is measured), exponential speed-up, or the Pusey-Barrett-Rudolph phenomenon discussed below, and "Quantum interference phenomena and quantization of quantities such as angular momentum and energy are also absent from the theory". Its measurements exclude direct photon counting. The authors call it a foil: "We are certainly not proposing this theory as an empirical competitor to quantum theory."

![Two columns and a row beneath. Left, inside the Gaussian regime (Gaussian states, energies at most quadratic, position and momentum measurements), a classical ensemble with a limit on knowledge reproduces: entanglement in any amount; the original Einstein-Podolsky-Rosen correlations; teleportation, dense coding and key distribution; no-cloning. Right, outside it, with at least one non-Gaussian state, measurement or interaction, that model does not give: violation of a Bell inequality; contextuality; exponential computational speed-up; interference and quantized energy. Beneath, three ways across, each a non-Gaussian ingredient: a higher-order interaction, a non-Gaussian source such as single photons, and a non-Gaussian measurement such as photon counting.](../assets/figures/gaussian-boundary.svg)
*The boundary this page draws. Everything on the left can be made by linear dynamics and matched by classical points; what is distinctive about entanglement is on the right, and reaching it takes one of the three ingredients beneath, which is necessary but not sufficient.*

## Bell's observation and the measurements that escape it

Whether a classical model exists depends on the measurement as well as the state. [Bell nonlocality](../appendix/glossary.md#bell-nonlocality) means no local hidden-variable model reproduces the correlations; on the CHSH test the local bound is 2 and the quantum maximum 2√2 ≈ 2.83 ([Entanglement and entangled ensembles](entanglement.md)). Bell observed that the state Einstein, Podolsky and Rosen used "has a non-negative Wigner distribution. This distribution gives an explicitly local account of the correlations" ([Bell 1986](../appendix/references.md#bell1986)). His argument covers position measurements on free particles. He left open whether a negative Wigner function suffices for nonlocality.

Change the measurement and the same state violates the inequality. Measuring displaced photon-number parity (whether a mode holds an even or odd number of photons) gives about 2.19 in the limit of infinite squeezing, without optimization, and Banaszek and Wódkiewicz conclude that Wigner positivity "has a rather weak relation to the locality or the nonlocality of quantum correlations" ([Banaszek and Wódkiewicz 1998](../appendix/references.md#banaszek1998)). Parity is not a Gaussian measurement; that Gaussian measurements cannot violate follows from Bell's argument with the reconstruction.

![Two charts against the squeezing parameter r. Left: the entanglement entropy of a squeezed pair rises from 0 to 5.61 nats at r = 3, almost linearly, and is 199.6 nats at r = 100. Right: the largest CHSH value found with quadrature measurements, in which each side records the sign of a rotated position-momentum combination and the angles are scanned in steps of π/12, is 1.448, 1.910, 1.998 and 2 minus 10⁻⁸ at r = 0.5, 1, 2 and 5, approaching the local bound of 2 from below, far from the quantum maximum of 2.83.](../assets/figures/squeezing-bell.svg)
*A linear, pair-creating Hamiltonian makes as much entanglement as you like, yet measured in position and momentum the pair never beats the bound that any classical, local model obeys, because an ordinary classical ensemble reproduces those statistics exactly (toy model m10; the Bell test records the sign of a rotated position-momentum combination on each side, with angles in steps of π/12; the right panel shows the four computed values, joined by straight lines).*

| r | Entanglement entropy (nats) | Largest CHSH, quadratures |
|--:|--:|--:|
| 0.5 | 0.6595 | 1.448 |
| 1 | 1.620 | 1.910 |
| 2 | 3.614 | 1.998 |
| 5 | 9.614 | 2 − 1.0 × 10⁻⁸ |
| 100 | 199.6 | not computed |

Local bound 2; quantum maximum 2√2 = 2.828. The classical ensemble of m10 gives 1.911 at r = 1.

One case is disputed. For a proposed Bell test with Gaussian light and quadrature measurements, critics offered "a local hidden variable model which reproduces all the expectation values predicted" ([Banaszek et al. 2000](../appendix/references.md#banaszek2000)); the proposers called this "a blatant misreading" ([Ralph and Munro 2001](../appendix/references.md#ralph2001)), in an exchange of preprints. The experiment reported 2.31 ± 0.02 assuming Gaussian statistics and trusted detectors; its authors write that it "fails to address any loopholes" ([Thearle et al. 2018](../appendix/references.md#thearle2018)).

## Efficient simulation

**Technical detail, in short:** When a process starts from ordinary states (physicists call them Gaussian), has effects that only add up, and is measured in position or momentum, an ordinary computer can simulate it cheaply however entangled it becomes.
{: .es-gist }

The classical model is also cheap. A continuous-variable process is efficiently simulable if it starts from Gaussian states and uses quadratic Hamiltonians, position or momentum measurements with finite losses, and operations conditioned on their outcomes ([Bartlett et al. 2002](../appendix/references.md#bartlett2002)). Entangling operations are inside these sufficient conditions: such processes "do not provide any speedup over a classical process". The simulation tracks 4n² real numbers for n oscillators, so 100 modes need 4 × 100² = 40,000 numbers however entangled they become. Outside the class lie Hamiltonians of cubic or higher order and "measurement-induced nonlinearity (using ideal photodetection)". The result extends to all circuits with positive Wigner functions ([Mari and Eisert 2012](../appendix/references.md#mari2012)).

## The paradigm entangled ensembles

The founding laboratory "entangled ensembles" are Gaussian. In 2001 two room-temperature cells of cesium vapor, about 10¹² atoms each, were entangled for 0.5 milliseconds in "a two-mode squeezed state for the continuous spin variables" of their collective spins, made by a light pulse acting as a joint measurement. They stress it is "not a maximally entangled 'Schrödinger cat' state, which for 10^12 atoms would not survive even for a femtosecond" ([Julsgaard et al. 2001](../appendix/references.md#julsgaard2001)). The 2011 sequel maintained EPR-type entanglement for 0.04 s at room temperature by engineered dissipation ([Krauter et al. 2011](../appendix/references.md#krauter2011)). The largest count, at least 1.52 × 10¹³ atoms in a 463 K vapor, is of the collective, spin-squeezing kind ([Kong et al. 2020](../appendix/references.md#kong2020)).

Two leading non-Gaussian examples, an entanglement depth of 2,910 atoms with a negative Wigner function ([McConnell et al. 2015](../appendix/references.md#mcconnell2015)) and 16 million genuinely entangled atoms in a solid ([Fröwis et al. 2017](../appendix/references.md#frowis2017)), were each prepared by detecting or absorbing a single photon. **Project inference**: this fits the rule that the non-classical ingredient enters at a source or a detector.

## The discrete parallel

Qubits have a similar boundary, but there it is an analogy and not a statement about nonlinearity. Stabilizer circuits use a restricted gate set (Clifford gates) and Pauli measurements. By what Gottesman called "Knill's theorem", such a computer "can be perfectly simulated in polynomial time on a probabilistic classical computer" ([Gottesman 1998](../appendix/references.md#gottesman1998)), and the class "does not impose any limit on entanglement" ([Aaronson and Gottesman 2004](../appendix/references.md#aaronson2004)).

For qubits, simulable does not mean local. "Any graph state violates local realism" with Pauli measurements ([Gühne et al. 2005](../appendix/references.md#guehne2005)), and a local simulation of GHZ correlations works only once classical communication is added ([Tessier et al. 2004](../appendix/references.md#tessier2004)). Spekkens's discrete toy theory, forerunner of the reconstruction, reproduces teleportation and remote steering but not Bell violation ([Spekkens 2007](../appendix/references.md#spekkens2007)).

## Routes out of the linear regime

There are three ways out, each a route to what this site calls rung 4, [non-classical quantum](../question/regimes.md); two keep the dynamics linear.

- **A higher-order interaction.** Quadratic operations generate "any Hamiltonian that is quadratic in X and P, and of no Hamiltonian of higher order"; one nonlinearity of order three or more, even on a single mode, plus linear couplings lets any polynomial Hamiltonian be approximated ([Lloyd and Braunstein 1999](../appendix/references.md#lloyd1999)).
- **Non-Gaussian sources and detectors.** Efficient quantum computation is possible "using only beam splitters, phase shifters, single photon sources and photo-detectors", with feedback from the detectors ([Knill et al. 2001](../appendix/references.md#knill2001)).
- **Boson sampling.** Photons pass through a linear network and are counted; the model "is not known or believed to be universal", and its hardness rests on conjectures ([Aaronson and Arkhipov 2013](../appendix/references.md#aaronson2013)). In the Gaussian version the inputs are squeezed states ([Hamilton et al. 2017](../appendix/references.md#hamilton2017)), so photon counting is the only non-Gaussian step.

Large experiments claimed a quantum advantage ([Madsen et al. 2022](../appendix/references.md#madsen2022)). A classical algorithm exploiting photon loss "disputes the experimental quantum advantage claims" ([Oh et al. 2024](../appendix/references.md#oh2024)); a 2025 preprint reports a larger experiment beyond that algorithm ([Liu et al. 2025](../appendix/references.md#liu2025)); two 2026 preprints give efficient classical approximations for lossy cases ([Goodman et al. 2026](../appendix/references.md#goodman2026), [Angrisani and Mhiri 2026](../appendix/references.md#angrisani2026)). The question is open. **Project inference**: in the second and third routes the non-Gaussian step is a single-photon source or a detector click, and in Gaussian boson sampling the click alone, an irreversible, amplifying threshold event.

## What a classical model does not settle

A classical model with the same statistics shows what the data require, not what is really there. By the criterion of quantum discord the two-mode squeezed state is "not a classical state at all", if one accepts that criterion ([Martin 2019](../appendix/references.md#martin2019)).

For quantum theory as a whole, the knowledge reading meets a theorem: a model in which the quantum state is information about an underlying physical state, "and in which systems that are prepared independently have independent physical states", contradicts quantum predictions ([Pusey et al. 2012](../appendix/references.md#pusey2012)). That second assumption is essential: without it "additional assumptions are always necessary to rule out such a model" ([Lewis et al. 2012](../appendix/references.md#lewis2012b)), and models evading the theorem exist ([Schlosshauer and Fine 2012](../appendix/references.md#schlosshauer2012)). The Gaussian reconstruction does not reproduce the phenomenon behind the theorem, so the two are consistent.

**Project inference**: a view that ties experience to the presence of entanglement itself, rather than to anything entanglement does, is therefore not refuted here. What it loses, in this regime, is any way to show from behavior or measurement that the entanglement is doing work.

## Where this leaves the question

Read literally, the seed question has an answer. Classical particles moving under linear forces, with a limit on knowledge, reproduce every observable statistic of entanglement made by linear dynamics from Gaussian states and probed by Gaussian measurements, including its witnesses and its computational power. **Project inference**: this is the quantum half of the thesis that [nonlinearity is the dividing line twice over](../question/regimes.md). Whatever entanglement adds to classical organization must come from non-Gaussian states, measurements or interactions, which bears on [which kind of entanglement the unity argument needs](../consciousness/unity-argument.md). This narrows the entanglement view rather than refuting it: the leading [quantum theories of mind](../consciousness/quantum-mind.md) invoke collapse or discrete spins, not Gaussian modes.

The largest case is cosmological. Inflation leaves pairs of field modes in Gaussian two-mode squeezed states, with squeezing parameter about 50 at the end of inflation for the scales seen in the cosmic microwave background, and with large-scale two-point correlations that a classical stochastic description reproduces exactly ([Martin and Vennin 2016](../appendix/references.md#martin2016)). Current data are "consistent with either possibility", quantum or classical origin ([Green and Porto 2020](../appendix/references.md#green2020)). The meaning is disputed: some hold that, for what can be observed, the perturbations are equivalent to a classical random field ([Polarski and Starobinsky 1996](../appendix/references.md#polarski1996)); critics reply that "new physics is required" ([Perez et al. 2006](../appendix/references.md#perez2006)) or that the squeezing depends on how the modes are chosen ([Agullo et al. 2022](../appendix/references.md#agullo2022)). See [Entanglement from the beginning](../beyond/cosmic-entanglement.md).

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| Under Hamiltonians at most quadratic, the Wigner function obeys the classical Liouville equation | **Established** | [Hillery et al. 1984](../appendix/references.md#hillery1984), [Bell 1986](../appendix/references.md#bell1986) |
| Gaussian quantum mechanics has a local classical model and is efficiently simulable, however entangled | **Established** | [Bartlett et al. 2012](../appendix/references.md#bartlett2012), [Bartlett et al. 2002](../appendix/references.md#bartlett2002), [toy model m10](../appendix/toy-models.md#m10) |
| The two-mode squeezed state, in the limit of infinite squeezing, violates a Bell inequality under a non-Gaussian measurement, displaced parity | **Established** | [Banaszek and Wódkiewicz 1998](../appendix/references.md#banaszek1998) |
| A homodyne Bell test on Gaussian light shows a violation only if its detectors are trusted, and whether such a test counts at all is disputed | **Contested** | [Banaszek et al. 2000](../appendix/references.md#banaszek2000), [Ralph and Munro 2001](../appendix/references.md#ralph2001), [Thearle et al. 2018](../appendix/references.md#thearle2018) |
| The founding room-temperature atomic-ensemble experiments made Gaussian, EPR-type entanglement of collective spins | **Established** | [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001), [Krauter et al. 2011](../appendix/references.md#krauter2011) |
| For qubits, efficiently simulable stabilizer circuits can still violate Bell inequalities, so simulable does not mean local | **Established** | [Aaronson and Gottesman 2004](../appendix/references.md#aaronson2004), [Gühne et al. 2005](../appendix/references.md#guehne2005) |
| Photonic boson sampling has shown a quantum computational advantage | **Contested** | [Madsen et al. 2022](../appendix/references.md#madsen2022), [Oh et al. 2024](../appendix/references.md#oh2024), [Liu et al. 2025](../appendix/references.md#liu2025) |
| Anything entanglement does beyond what a classical ensemble can do requires a non-Gaussian state, measurement or interaction, which is necessary but not sufficient | **Project inference** | The results above, [Calcluth et al. 2022](../appendix/references.md#calcluth2022) |

## Explore further

### Try it
{: .no_toc }

- Run `python3 models/m10_squeezed_pairs.py`. Its first table is the worked example above; its third sets the classical points beside the exact quantum covariances; its fourth is the Bell test with position and momentum measurements.
- In that script, change `R_BELL = [0.5, 1.0, 2.0, 5.0]` to `[0.5, 1.0, 2.0, 3.0, 5.0]` and predict the new value before you run it. It will be closer to 2 than the value at r = 2 and still below it.
- In `models/m01_free_particles.py`, find the check that compares 100,000 classical points with the quantum covariances of the spring-coupled pair. It is the same demonstration for two particles on a spring.

### Questions to take further
{: .no_toc }

- A classical model with the same statistics shows what the data require, not what is there. If two descriptions agree on every measurement in a regime, is there any sense in which one of them is the right account of that regime?
- The three ways out of the Gaussian regime are a higher-order interaction, a non-Gaussian source and a non-Gaussian measurement. Which of them, if any, has a plausible counterpart in warm tissue?
- For qubits, efficiently simulable does not mean local. Does that weaken the parallel this page draws between Gaussian and stabilizer systems, or only mark its limit?

### Sources to start with
{: .no_toc }

- [Bartlett et al. 2012](../appendix/references.md#bartlett2012): the classical theory that reproduces Gaussian quantum mechanics, with the authors' own list of what it does and does not reproduce.
- [Bell 1986](../appendix/references.md#bell1986): the short paper observing that the original Einstein-Podolsky-Rosen state has a non-negative Wigner distribution, and so a local account.
- [Banaszek and Wódkiewicz 1998](../appendix/references.md#banaszek1998): the same state violating a Bell inequality once the measurement is non-Gaussian.
- [Bartlett et al. 2002](../appendix/references.md#bartlett2002): the proof that Gaussian processes, entangling ones included, can be simulated efficiently.
- [Knill et al. 2001](../appendix/references.md#knill2001): quantum computing with linear optics, where single-photon sources and detectors supply what the linear elements cannot.
- [Pusey et al. 2012](../appendix/references.md#pusey2012): the theorem that limits reading the quantum state as mere knowledge.

### Where this continues
{: .no_toc }

- How long entanglement kept within a system lasts in warm matter, and what is exempt: [Decoherence and ephemerality](ephemerality.md).
- Which kind of entanglement the unity argument needs: [The unity argument for entanglement](../consciousness/unity-argument.md).
- The largest Gaussian entangled state on record, in theory: [Entanglement from the beginning](../beyond/cosmic-entanglement.md).
- What quantum theories of mind invoke instead of Gaussian modes: [Quantum theories of mind](../consciousness/quantum-mind.md).
- The same dividing line, on the ladder: [A ladder of dynamical regimes](../question/regimes.md).

---

Previous: [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md) · Next: [Decoherence and ephemerality](ephemerality.md) · Main line, stop 4 of 13. Next stop: [Decoherence and ephemerality](ephemerality.md)
