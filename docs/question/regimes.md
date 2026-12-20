---
title: A ladder of dynamical regimes
parent: The question
nav_order: 2
description: "Seven rungs of physical dynamics, from free motion to proposals beyond physics, what each can and cannot do, and which theories of mind need which rung."
---

# A ladder of dynamical regimes
{: .no_toc }

> **In plain words**
>
> Physical systems can be ranked on a ladder by what their parts can do to one another, and the question's strict and broad readings are its bottom two rungs. On the lowest, nothing interacts. On the next, effects only add up, and a system with finitely many variables cannot keep several separate memories or sustain a self-regulating rhythm. On this site's reading, two theories of consciousness, as stated, ask only for feedback loops, which such systems can have, and the rest disagree about which higher rung is needed.
{: .plain }

Physical systems can be ranked on a ladder of seven rungs by what their dynamics lets the parts do to one another. Nonlinearity marks the key boundary twice, among classical systems and among quantum ones.

> [Reading the seed question](readings.md) left "kinetic and linear only" with a strict reading and a broad one. This page gives the two readings an address, the bottom two rungs of a ladder, so that every later claim can say which rung it is about.
{: .thread }

## In brief
{: .no_toc }

- Read strictly, "kinetic and linear only" means rung 0, free motion, where nothing interacts; read broadly it adds rung 1, linear coupling, where effects add.
- Free motion creates no entanglement between the parts it moves. A linear system with finitely many variables cannot compute exclusive-or from two inputs, keep several separate memories or sustain a self-regulating rhythm.
- Quantum dynamics with energy at most quadratic, Gaussian states and position or momentum measurements has an exact classical model, even when it entangles.
- On this site's reading, workspace theory needs rung 3 (rung 2 on a computational reading), recurrent processing and integrated information theory need loops, which can be linear, quantum proposals rung 4 or 5, and non-physicalist views rung 6 or none.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## The ladder at a glance

Each rung adds one ingredient to those below.

![A ladder of seven rungs, drawn from the top down. Rung 6, beyond physical mechanism, adds non-physical causes or principles. Rung 5, beyond unitary quantum mechanics, adds objective collapse. Rung 4, non-classical quantum, adds Bell-nonlocal correlations, contextuality and quantum computational advantage. Rung 3, nonlinear, closed-loop and driven, adds feedback, attractors, rhythms and self-organized patterns. Rung 2, nonlinear and open-loop, adds thresholds, collisions and logic gates in a chain. Rung 1, linear coupling, adds interaction whose effects add. Rung 0, free motion: nothing interacts. A line between rungs 1 and 2 marks nonlinearity, the classical dividing line; a line between rungs 3 and 4 marks a non-Gaussian ingredient, the quantum dividing line. Rungs 0 and 1 are boxed as what "kinetic and linear only" covers. A last column names the theories whose essential ingredient can first exist at each rung.](../assets/figures/ladder.svg)
*The ladder, with the two dividing lines and the seed question's own regime boxed. The right-hand column is this site's reading of the lowest rung at which each theory's essential ingredient can exist; the table under [Which theories need which rung](#which-theories-need-which-rung) gives the detail.*

| Rung | Name | What it adds |
|:--|:--|:--|
| 0 | Free motion | Nothing interacts |
| 1 | Linear coupling | Interaction whose effects add |
| 2 | Nonlinear, open-loop | Thresholds, collisions, logic gates in a chain |
| 3 | Nonlinear, closed-loop, driven | Feedback, attractors, rhythms, self-organized patterns |
| 4 | Non-classical quantum | Bell-nonlocal correlations, contextuality, quantum computational advantage |
| 5 | Beyond unitary quantum mechanics | Objective collapse |
| 6 | Beyond physical mechanism | Non-physical causes or principles |

The seed question asks whether rungs 0 and 1 can do what rung 4 is hypothesized to do.

> **Placing a system on the ladder.** Ask four questions in order and stop at the first "no".
>
> 1. Do the parts act on one another at all? If not, rung 0: an ideal gas between collisions.
> 2. Does anything respond out of proportion, with a threshold, a collision or a switch? If not, rung 1: masses on springs, light in a beam splitter.
> 3. Does any output come back as an input, with energy flowing through to keep it going? If not, rung 2: a row of dominoes, a calculation run once through a chain of gates.
> 4. Does describing what it does need quantum states that no classical model reproduces? If not, rung 3: a pendulum clock, a living cell, a brain as neuroscience models it.
>
> A pendulum clock answers yes, yes, yes, no: its escapement is a switch, the swing regulates the escapement that drives it, and a falling weight supplies the energy. So it sits on rung 3, which is why it settles into the same swing from many different pushes. A laser beam crossing an empty room answers no at the first question. So do two entangled photons in flight: they do not act on one another, and free motion only carries the entanglement already between them. What puts a Bell experiment on rung 4 lies in the source that made the pair and the measurements that test it.
>
> A system that gets as far as question 3 and has loops but no supply of energy also stops there. So it lands on rung 2, although that rung is named open-loop: rung 3 needs both the loops and a flow of energy that keeps the system away from equilibrium. The procedure is this site's summary of the rungs, not a classification found in the literature (**Project inference**).
{: .example }

## The seven rungs

### Rung 0: free motion

Free motion carries what is already there. The energy is a sum of terms each belonging to one part ([kinetic](../appendix/glossary.md#kinetic) in the Hamiltonian sense), so each part evolves alone, like gas molecules between collisions.

Two systems are [entangled](../appendix/glossary.md#entanglement) when their joint state is not a mixture of states each has on its own ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)). Separate evolution of each part leaves every measure of entanglement between them unchanged ([Vedral et al. 1997](../appendix/references.md#vedral1997)). In [toy model m01](../appendix/toy-models.md#m01) a free particle's spread grows twentyfold while its entanglement with a second free particle stays at zero. This holds for a fixed division into parts, and entanglement is relative to the division ([Zanardi 2001](../appendix/references.md#zanardi2001)): particles hopping freely between sites entangle regions of space ([toy model m04](../appendix/toy-models.md#m04); [details](../physics/create-carry-dilute.md)).

### Rung 1: linear coupling

[Linear](../appendix/glossary.md#linear) means that effects add: doubling a cause doubles its effect, and two ripples crossing on a pond simply sum. "A linear system is precisely equal to the sum of its parts" ([Strogatz 2015](../appendix/references.md#strogatz2015)).

So a linear system with finitely many variables has no isolated self-sustaining rhythm, no set of separate stable states to serve as memories, and no chaos ([Strogatz 2015](../appendix/references.md#strogatz2015)). Stacking linear layers adds no expressive power ([Saxe et al. 2014](../appendix/references.md#saxe2014)), and exclusive-or (output 1 when exactly one of two inputs is 1) is not a linear threshold function of its inputs ([Minsky and Papert 1969](../appendix/references.md#minsky1969)). These limits concern systems linear in the variables that carry the input; with infinitely many variables, a linear description can capture nonlinear dynamics exactly ([Brunton et al. 2022](../appendix/references.md#brunton2022); [details](../physics/kinetic-and-linear.md)).

In quantum terms rung 1 means energies at most quadratic acting on [Gaussian](../appendix/glossary.md#gaussian-state) states, the bell-shaped states such energies produce, measured in position and momentum. Such coupling can create entanglement: a spring-like coupling entangles two particles, up to 0.2782 nats (natural-log units) in [toy model m01](../appendix/toy-models.md#m01). A beam splitter cannot entangle classical light; it needs nonclassical light at its input ([Wang 2002](../appendix/references.md#wang2002)).

### Rung 2: nonlinear, open-loop

Once responses can switch or multiply, a system can compute, but without feedback it holds nothing beyond the passing signal, like a row of dominoes, each falling only if pushed hard enough.

Motion is not what limits the lower rungs; linearity is. In an idealized model, hard balls bouncing off each other and off fixed mirrors realize any conservative logic circuit, so a computer's behavior "can be reproduced by a perfect gas placed in a suitably shaped container and given appropriate initial conditions" ([Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982)). The logic happens in collisions, whose outputs are products of the inputs. It is fragile: errors grow "by roughly a factor of 2 at each collision between balls" ([Bennett 1982](../appendix/references.md#bennett1982)).

Neurons have thresholds too ([Hodgkin and Huxley 1952](../appendix/references.md#hodgkin1952)). Over any fixed number of steps, a recurrent network has [feedforward](../appendix/glossary.md#feedforward) twins, with signals running one way only, that compute the same input-output function ([Doerig et al. 2019](../appendix/references.md#doerig2019); [toy model m09](../appendix/toy-models.md#m09)). Whether the twin would also be conscious is disputed ([Function or substrate](../consciousness/function-or-substrate.md)).

### Rung 3: nonlinear, closed-loop, driven

Feedback, nonlinearity and a steady energy supply together make possible stable rhythms, several memories and self-forming patterns. Closed-loop means outputs return as inputs ([recurrence](../appendix/glossary.md#recurrence)); driven means a flow of energy keeps the system away from equilibrium. Living cells and brains are examples.

Feedback alone is not enough, since a feedback loop can be linear ([Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943)). A pendulum clock settles into the same swing from a range of starting pushes, which no linear oscillator does ([toy model m06](../appendix/toy-models.md#m06)). Convection cells in a heated pan, a [dissipative structure](../appendix/glossary.md#dissipative-structure), need an instability, which cannot occur in the strictly linear thermodynamic regime near equilibrium because its steady states are automatically stable ([Prigogine 1978](../appendix/references.md#prigogine1978)); [Jaynes 1980](../appendix/references.md#jaynes1980) and [Landauer 1975](../appendix/references.md#landauer1975) dispute how much that theorem says.

Rung 3 is not enough by itself: in patients left unresponsive by brain injury, cortex tends to fall silent after an input, which the authors blame for the loss of brain complexity ([Rosanova et al. 2018](../appendix/references.md#rosanova2018)).

### Rung 4: non-classical quantum

Rung 4 holds quantum behavior that no classical model reproduces locally or efficiently, as in loophole-free Bell experiments, where correlations beat the bound of 2 that any local classical model obeys ([Hensen et al. 2015](../appendix/references.md#hensen2015)), and quantum computers.

Reaching it from rung 1 takes a non-Gaussian ingredient: an energy term of third order or higher ([Lloyd and Braunstein 1999](../appendix/references.md#lloyd1999)), or single-photon sources and detectors, with feedback, around linear optics ([Knill et al. 2001](../appendix/references.md#knill2001)). Entanglement alone gives no computational advantage: some circuits make highly entangled qubit states, even ones no local model reproduces, yet are efficiently simulable ([Aaronson and Gottesman 2004](../appendix/references.md#aaronson2004)).

### Rung 5: beyond unitary quantum mechanics

Objective-collapse models change quantum dynamics itself, adding "a stochastic non-linear modification of the Schrödinger equation" ([Bassi et al. 2013](../appendix/references.md#bassi2013)).

Orch OR belongs here, not at rung 4. It proposes that "consciousness consists of a sequence of discrete events, each being a moment of 'objective reduction' (OR) of a quantum state" ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014)); entanglement serves the collapse. An underground experiment excluded the parameter-free gravity-related model under Diósi's dynamics ([Donadi et al. 2021](../appendix/references.md#donadi2021)), which critics take to make Orch OR on that dynamics "highly implausible" ([Derakhshani et al. 2022](../appendix/references.md#derakhshani2022)). Three of the experiment's authors stress, in a preprint, that Penrose's proposal as a whole was not excluded ([Curceanu et al. 2026](../appendix/references.md#curceanu2026)). See [Quantum theories of mind](../consciousness/quantum-mind.md).

### Rung 6: beyond physical mechanism

Rung 6 views hold that something beyond physical dynamics is essential. Levin proposes non-physical patterns that inform physical systems; dropping the assumption that causation must be physical on both ends, he writes that "Billiard-ball models of causation, even if they were otherwise viable, are guaranteed to only allow physicalism" ([Levin 2026](../appendix/references.md#levin2026)). A force of consciousness would add a term to the dynamics; the view that experience is the intrinsic nature of matter adds none. **Project inference:** views of the second kind sit beside every rung rather than above rung 5. [Four families of answer](answers.md) sorts them.

## Nonlinearity, twice over

Nonlinearity divides the ladder twice: classically between rungs 1 and 2, and quantum mechanically between entanglement with an exact classical model and entanglement without one.

The quantum half uses the [Wigner function](../appendix/glossary.md#wigner-function), which writes a quantum state like a classical probability distribution over positions and momenta, except that it can go negative. When the energy is at most quadratic, its equation of motion and the classical one "coincide" for any state ([Hillery et al. 1984](../appendix/references.md#hillery1984)). Started in Gaussian states, whose Wigner functions are never negative, and measured in position and momentum, such dynamics can be simulated efficiently even when it entangles ([Bartlett et al. 2002](../appendix/references.md#bartlett2002)), and it is equivalent to classical mechanics with a limit on what an observer can know, a theory with no Bell violation, interference or energy quantization ([Bartlett et al. 2012](../appendix/references.md#bartlett2012)). In [toy model m10](../appendix/toy-models.md#m10) a squeezed pair carries 1.620 nats of entanglement, yet position and momentum measurements score at most 1.910 on a Bell test whose classical bound is 2.

Three limits apply. A non-Gaussian measurement (displaced photon-number parity) on such a squeezed pair reaches about 2.19 in the limit of infinite squeezing ([Banaszek and Wódkiewicz 1998](../appendix/references.md#banaszek1998)). For qubits the corresponding line, between stabilizer circuits and the rest ([Gottesman 1998](../appendix/references.md#gottesman1998)), is an analogy, not literally nonlinearity, and there simulable does not mean local: graph states, which such circuits make, violate Bell inequalities under Pauli measurements ([Gühne et al. 2005](../appendix/references.md#guehne2005)). And the Schrödinger equation is always linear in the quantum state, a different linearity that quantum computers share. [When entanglement has a classical model](../physics/linear-equivalence.md) gives the details.

**Project inference:** with Gaussian states and position or momentum measurements, a classical ensemble does whatever the entanglement made at rungs 0 and 1 does, so anything distinctive about entanglement needs a non-Gaussian ingredient, which puts it at rung 4 or above.

## Which theories need which rung

| Theory | Essential ingredient | Lowest rung | Strictly linear system | Sources |
|:--|:--|:--|:--|:--|
| Global workspace | Global broadcast through all-or-none ignition | 3 for its brain model; 2 on the computational reading | Excluded, by inference | [Dehaene and Changeux 2011](../appendix/references.md#dehaene2011), [Butlin et al. 2023](../appendix/references.md#butlin2023) |
| Recurrent processing | Recurrence; the feedforward sweep is not conscious | 1 or above with physical loops; 2 on the algorithmic reading Lamme has allowed | Not excluded as stated, by inference | [Lamme 2006](../appendix/references.md#lamme2006), [Butlin et al. 2023](../appendix/references.md#butlin2023) |
| Integrated information | Integrated cause-effect structure; feedforward scores zero | 1, if the coupling forms loops | A loop of copying units forms a complex, with little structure | [Oizumi et al. 2014](../appendix/references.md#oizumi2014), [Albantakis et al. 2023](../appendix/references.md#albantakis2023) |
| Fisher's nuclear spins | Entangled phosphorus spins (about cognition, not consciousness) | 4 | Insufficient | [Fisher 2015](../appendix/references.md#fisher2015) |
| Orch OR | Orchestrated objective reduction | 5 | Insufficient | [Hameroff and Penrose 2014](../appendix/references.md#hameroff2014) |
| Consciousness-collapse models | Conscious states resist superposition (explored, not endorsed) | 5 | Insufficient | [Chalmers and McQueen 2022](../appendix/references.md#chalmers2022) |
| Non-physicalist views | A non-physical pattern, force or principle | 6, or none for views that add no dynamics | Not settled by the dynamics | [Levin 2026](../appendix/references.md#levin2026) |

[Integrated information theory](../appendix/glossary.md#integrated-information) is the one major theory whose own texts credit a loop of simple copying units with a complex, so on it effects that merely add are not disqualifying while chain-like causation is. The rung column, the lowest rung at which each essential ingredient can exist, is this site's reading; [What each theory requires](../consciousness/theories.md) treats each theory in full.

## Where this leaves the question

Rung 0 creates nothing between its parts. Rung 1 can create entanglement but, with finitely many variables, cannot compute exclusive-or from its inputs, keep several memories or organize itself, and with Gaussian states and measurements its entanglement has an exact classical model.

Except on integrated information theory, which accepts a loop of simple units, and recurrent processing theory as stated, which asks only for loops, the live disagreement is about which higher rung is needed. [Four families of answer](answers.md) states those positions and what would count as evidence for each.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| Evolution under a sum of one-body energies leaves entanglement between those subsystems unchanged, relative to that division into parts | **Established** | [Vedral et al. 1997](../appendix/references.md#vedral1997), [Zanardi 2001](../appendix/references.md#zanardi2001), [toy model m01](../appendix/toy-models.md#m01) |
| Linear systems with finitely many variables have no isolated self-sustaining rhythms, several isolated stable states or chaos, gain no expressive power from depth, and cannot give exclusive-or as a threshold function of two inputs | **Established** | [Strogatz 2015](../appendix/references.md#strogatz2015), [Saxe et al. 2014](../appendix/references.md#saxe2014), [Minsky and Papert 1969](../appendix/references.md#minsky1969), [toy model m06](../appendix/toy-models.md#m06) |
| In an idealized model, elastic collisions of hard balls suffice for universal computation, but errors roughly double at each collision | **Established** | [Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982), [Bennett 1982](../appendix/references.md#bennett1982) |
| Quadratic dynamics with Gaussian states and position or momentum measurements has an exact, efficiently simulable classical model, even when it entangles | **Established** | [Hillery et al. 1984](../appendix/references.md#hillery1984), [Bartlett et al. 2002](../appendix/references.md#bartlett2002), [Bartlett et al. 2012](../appendix/references.md#bartlett2012), [toy model m10](../appendix/toy-models.md#m10) |
| Orch OR places the conscious event in objective collapse (rung 5), with entanglement in a supporting role | **Established** | [Hameroff and Penrose 2014](../appendix/references.md#hameroff2014) |
| Nonlinearity marks the boundary twice, classically and quantum mechanically (exact for continuous variables, an analogy for qubits) | **Project inference** | [Strogatz 2015](../appendix/references.md#strogatz2015), [Bartlett et al. 2012](../appendix/references.md#bartlett2012), [Gottesman 1998](../appendix/references.md#gottesman1998) |
| The rung each theory needs, and its verdict on strictly linear systems where the theory is silent | **Project inference** | [Butlin et al. 2023](../appendix/references.md#butlin2023), [Oizumi et al. 2014](../appendix/references.md#oizumi2014) |

## Explore further

### Try it
{: .no_toc }

- Rung 0 against rung 1: `python3 models/m01_free_particles.py` shows free flight creating no entanglement and a spring creating some.
- Rung 1 against rungs 2 and 3: `python3 models/m06_linear_limits.py` shows what one nonlinear term adds: exclusive-or, a stored bit, a rhythm with its own amplitude.
- Rung 1 against rung 4: `python3 models/m10_squeezed_pairs.py` makes as much entanglement as you like with a linear (quadratic) Hamiltonian, then fails to beat the classical bound of 2 on a Bell test using position and momentum measurements.
- All twelve at once: `python3 models/run_all.py`.

### Questions to take further
{: .no_toc }

- The ladder orders regimes by what the dynamics lets the parts do. Rung 6 views that add nothing to the dynamics "sit beside every rung". Does that make them compatible with every answer, or untouched by the question?
- Where does a present-day digital computer sit: on the rung of its hardware, or on the rung of the computation it runs? [Function or substrate](../consciousness/function-or-substrate.md) argues that theories disagree about which matters.
- The quantum dividing line is exact for continuous variables and only an analogy for qubits. What would a single statement covering both look like, and is one available?

### Sources to start with
{: .no_toc }

- [Strogatz 2015](../appendix/references.md#strogatz2015): what linear systems lack, the ground for the line between rungs 1 and 2.
- [Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982): computation from colliding balls, which shows that motion is not what limits the lower rungs.
- [Bartlett et al. 2012](../appendix/references.md#bartlett2012): the classical reconstruction of Gaussian quantum mechanics, the ground for the quantum line.
- [Bassi et al. 2013](../appendix/references.md#bassi2013): a review of collapse models, the content of rung 5.
- [Butlin et al. 2023](../appendix/references.md#butlin2023): an assessment of what the scientific theories of consciousness require, used here for the computational readings of workspace and recurrent processing theories.

### Where this continues
{: .no_toc }

- Rungs 0 and 1 examined in full: [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md) and [When entanglement has a classical model](../physics/linear-equivalence.md).
- Each theory's requirement, and its verdict on linear and feedforward systems: [What each theory requires](../consciousness/theories.md).
- The positions that the rungs make possible: [Four families of answer](answers.md).

---

Previous: [Reading the seed question](readings.md) · Next: [Four families of answer](answers.md) · Main line, stop 2 of 13. Next stop: [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md)
