---
title: Reading the seed question
parent: The question
nav_order: 1
description: "Takes the seed sentence apart word by word, separates the senses of kinetic, linear and alone, and fixes the definitions the site uses."
---

# Reading the seed question
{: .no_toc }

> **In plain words**
>
> On this site's reading, the question's words for moving and adding up, kinetic and linear, each have several technical meanings, and the answer changes with the meaning. Read strictly, they mean parts that never affect one another, so entanglement between those parts never changes. Physics then answers part of the question about consciousness, but looser readings name no single kind of system. This site argues the real contest is among feedback loops whose effects do more than add up, entanglement that no ordinary model reproduces, and something beyond physical mechanism.
{: .plain }

The seed sentence asks whether "kinetic and linear only" dynamics can produce consciousness in a way that quantum entanglement might. Its key words each have several technical meanings, and the answer changes with the reading. This page separates the readings, defines each, and says which ones the rest of the site uses.

> The inquiry starts with one sentence. Before physics or philosophy can say anything about it, its words have to mean one thing at a time, and several do not: "kinetic" has three senses, "linear" four, and "alone" can be read in two ways. This page does that sorting. What the later pages take from it above all is a pair of readings of "kinetic and linear only": strict, in which the parts never interact, and broad, in which they may also be coupled, but only in ways whose effects add.
{: .thread }

## In brief
{: .no_toc }

- "Kinetic" has three senses, and only one of them, energy with no interaction terms, rules out interaction by definition.
- "Linear" has four distinct senses: motions that add (superposition), causes in a one-way chain, a description in linear algebra, and flows proportional to forces near equilibrium. They come apart: a feedback loop can be linear, and a chain of billiard-ball collisions is nonlinear.
- Read strictly, "kinetic and linear only" means parts that never interact, so the entanglement between them never changes; read broadly, it allows couplings that, acting on ordinary (Gaussian) states, make only Gaussian entanglement, which an exact classical model reproduces as long as it is measured in position and momentum.
- "Entanglement alone" can mean that only entanglement will do, or that entanglement by itself is enough; neither implies the other.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## The sentence and what it asks

> EphemeralSentience considers whether kinetic and linear only aspects can engender consciousness, in a way that quantum entanglement, and entangled ensembles alone may support.

**Consciousness** here means [phenomenal consciousness](../appendix/glossary.md#phenomenal-consciousness): there is something it is like to be the system. **Sentience** is the capacity for experience at all (some authors keep it for experience that feels good or bad). **Engender** means "be sufficient for, given suitable organization."

## Three senses of "kinetic"

**K1, mechanical.** Matter in motion, with causes acting by contact. Example: pool balls. The classic statement is Leibniz's mill: in a thinking machine enlarged until one could walk inside, "we should, on examining its interior, find only parts which work one upon another, and never anything by which to explain a perception" ([Leibniz 1714](../appendix/references.md#leibniz1714)). He concluded that perception belongs to simple substances; it was not an argument for a non-mechanical force. A recent echo is Michael Levin's "Billiard-ball models of causation, even if they were otherwise viable, are guaranteed to only allow physicalism" ([Levin 2026](../appendix/references.md#levin2026)), written while setting aside the assumption that causes must be physical at both ends. His dualist proposal, which "does not require quantum effects", is discussed with its critics, among them Sara Walker and the Quanta columnist Natalie Wolchover ([Wolchover 2026](../appendix/references.md#wolchover2026)), in [Patterns from beyond the physical](../beyond/platonic-ingression.md).

K1 stops being linear when bodies collide: in the idealized billiard-ball computer the logic happens where two balls collide, and that gate's outputs are the logical products pq, (not p)q and p(not q) of its inputs ([Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982)).

**K2, kinetic-theoretic.** A gas is described by the distribution of one molecule's position and velocity, with correlations between molecules discarded by assumption. Example: air settling to its spread of molecular speeds. Boltzmann's "molecular chaos" assumption makes the collision rate proportional to a product of two one-particle distributions ([Uffink 2004](../appendix/references.md#uffink2004)), and the equation is nonlinear: "Because of the nonlinear nature of the collision term, the Boltzmann equation is very difficult to solve and to analyse" ([Cercignani 1988](../appendix/references.md#cercignani1988)).

**K3, Hamiltonian.** The energy is a sum of terms, each belonging to one part, and no term couples one part to another:

$$ H = H_1 + H_2 + \dots + H_N $$

Example: two photons crossing empty space. Each evolves on its own, and the entanglement between them never changes ([Horodecki et al. 2009](../appendix/references.md#horodecki2009)). In [toy model m01](../appendix/toy-models.md#m01) a free particle's position spread grows from 0.7071 to 14.16 while its entanglement with a second free particle stays at zero to rounding error; joining them with a spring, a coupling that is linear in sense L1 below but no longer K3, raises it to a peak of 0.2782 nats (natural-log units). (A maximally entangled pair of two-state systems carries ln 2 ≈ 0.693 nats.) The result holds for a fixed division into parts; divided into regions of space, free motion can spread entanglement ([Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md)).

## Four senses of "linear"

**L1, dynamically linear.** The superposition principle holds: if two motions are allowed, so is their sum. For a mechanical system the energy is at most quadratic, which still allows springs between masses. Example: two ripples on a pond pass through each other unchanged. In Strogatz's words, "a linear system is precisely equal to the sum of its parts" ([Strogatz 2015](../appendix/references.md#strogatz2015)). "Linear" here means linear in the system's own state variables, since nonlinear dynamics can be rewritten as linear in infinitely many variables ([Brunton et al. 2022](../appendix/references.md#brunton2022)).

The Schrödinger equation is linear in the quantum state, but every closed quantum system obeys it, quantum computers included, so in that sense "linear only" would rule nothing out. This site calls it **Hilbert-space linearity**, never L1.

**L2, causally linear.** Causes run in a chain: open-loop, feedforward, no feedback. Example: falling dominoes. The founders of cybernetics defined non-feedback (open-loop) behavior as behavior "in which there are no signals from the goal which modify the activity of the object in the course of the behavior" ([Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943)). The contrast is circular causation: "When this circularity of action exists between the parts of a dynamic system, feedback may be said to be present" ([Ashby 1956](../appendix/references.md#ashby1956)). Example: a thermostat. Rosenblueth and colleagues treated "linear (i.e., output proportional to input)" as an axis separate from feedback, so a feedback loop can be linear.

> **Is a row of dominoes linear?** It depends on the sense, which is the reason for separating them.
>
> - In sense L2, yes. Each domino is knocked over by the one before it and nothing comes back: a chain.
> - In sense L1, no. A domino falls only if it is pushed hard enough. Half a push does not give half a fall, and two half-pushes at different times do not add up to one: the response is a threshold, and a threshold is not a sum.
>
> Now take a thermostat whose heater responds in proportion to the temperature error. In sense L2 it is not linear, because the room's temperature feeds back to the heater. In sense L1 it is, because its response is proportional. So one system is linear only in the causal sense and the other only in the dynamical sense, and a sentence that calls either of them "linear" has not yet said anything definite. The examples are this site's.
{: .example }

**L3, linear algebra as the base-level description.** Levin writes: "Thinking we understand AIs ... because we know linear algebra is like thinking we understand cognition because we know the rules of chemistry" ([Levin 2026](../appendix/references.md#levin2026)). On this reading, "kinetic and linear only" means the chemistry of brains and the linear algebra of machines, and the point is that knowing the low-level rules is not understanding the system. Researchers who dissect such networks point out the nonlinear steps inside them ([Elhage et al. 2021](../appendix/references.md#elhage2021)), so L3 is a claim about the level of description, not about L1.

**L4, thermodynamically linear.** Near equilibrium, flows are proportional to the forces that drive them. Example: heat conduction along a rod. Prigogine showed that in a "strictly" linear regime steady states "are automatically stable", so the instabilities that produce [dissipative structures](../appendix/glossary.md#dissipative-structure) such as convection cells cannot occur ([Prigogine 1978](../appendix/references.md#prigogine1978)). Jaynes and Landauer dispute how much his theorem says ([Jaynes 1980](../appendix/references.md#jaynes1980), [Landauer 1975](../appendix/references.md#landauer1975)). **Project inference:** L4 and L1 are different properties. Turing's 1952 equations for the onset of biological patterns are linear in sense L1 ([Turing 1952](../appendix/references.md#turing1952)), yet describe the kind of instability that L4 excludes.

## Mechanism need not be a chain

The older [mechanist](../appendix/glossary.md#mechanism) picture is K1, but current philosophy of science is explicit: "Mechanisms are often not sequential or linear. Mechanisms can have feedback loops and cycles" ([Craver et al. 2024](../appendix/references.md#craver2015)). The mainstream neuroscientific bet on recurrent organization is therefore mechanistic; anti-mechanist views claim instead that no physical mechanism, however organized, is enough ([A fundamental force of consciousness?](../beyond/consciousness-as-force.md)).

## "Entanglement alone" and "entangled ensembles"

Two systems are [entangled](../appendix/glossary.md#entanglement) when the whole is neither a list of its parts' states nor a statistical mixture of such lists. [Coherence](../appendix/glossary.md#coherence), superposition within one system, is different.

"Alone" has two readings. On the **necessity** reading, only entanglement can support consciousness. On the **sufficiency** reading, entanglement by itself is enough. Neither implies the other: entanglement could be needed yet not enough. Some proposals fit neither reading cleanly. Orch OR, the theory of Hameroff and Penrose, holds that "consciousness consists of a sequence of discrete events, each being a moment of 'objective reduction' (OR) of a quantum state" ([Hameroff and Penrose 2014](../appendix/references.md#hameroff2014)), so entanglement there is a means, not the conscious event (see [Quantum theories of mind](../consciousness/quantum-mind.md)). [Four families of answer](answers.md) works out the consequences of each reading.

An [entangled ensemble](../appendix/glossary.md#entangled-ensemble) is a many-particle system entangled in collective variables, such as the total spin of each of two atomic clouds, or among its members. The paradigm experiment entangled two room-temperature cells of cesium vapor, about 10¹² atoms each, for 0.5 milliseconds, in a Gaussian (two-mode squeezed) state of the collective spins, prepared by measuring them with light: "Entanglement manifests itself only in the collective properties of the two ensembles" ([Julsgaard et al. 2001](../appendix/references.md#julsgaard2001)). Gaussian states, whose position and momentum statistics follow bell curves, are what L1 dynamics makes from Gaussian starting states, and when measured, as here, in variables that play the role of position and momentum, they have an exact classical model ([Bartlett et al. 2012](../appendix/references.md#bartlett2012); [When entanglement has a classical model](../physics/linear-equivalence.md)). Not every entangled ensemble is of this kind: 16 million atoms in a solid-state memory that had absorbed a single photon were certified as entangled, with a test that relies on the non-classical light they emit ([Fröwis et al. 2017](../appendix/references.md#frowis2017)). **Project inference:** the best-known entangled ensembles lie inside the broad linear regime; quantum theories of mind propose other kinds of entanglement for brains.

## "Ephemeral"

Ephemeral means having a bounded lifetime. The site keeps four uses apart:

1. **The lifetime of entanglement.** In the experiment above, measurements later than 0.8 milliseconds showed none ([Julsgaard et al. 2001](../appendix/references.md#julsgaard2001)).
2. **Regeneration in driven systems.** Engineered dissipation kept two such ensembles entangled for 0.04 seconds; with the mechanism off, the state decayed in 2 milliseconds ([Krauter et al. 2011](../appendix/references.md#krauter2011)).
3. **The brief "moments" of experience**, which have no single agreed duration ([Decoherence and ephemerality](../physics/ephemerality.md)).
4. **Short-lived subjects** ([How self-aware entities arise](../beyond/selves.md)).

The site's name stands for a hypothesis, not a claim: if consciousness required entanglement in the brain, sentience in warm tissue would be a series of brief episodes, continually regenerated by classical, nonlinear, driven processes ([The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md)).

## From phrases to formal objects

**Project inference:** the mapping is this site's own.

| Phrase | Reading | Formal object | Example |
|:--|:--|:--|:--|
| kinetic | K1, mechanical | Contact forces between moving bodies | Pool balls |
| kinetic | K2, kinetic-theoretic | One-particle distributions, correlations discarded | Air reaching a speed distribution |
| kinetic | K3, Hamiltonian | Energy a sum of one-body terms | Two photons crossing empty space |
| linear | L1, dynamical | Superposition; energy at most quadratic | Crossing ripples |
| linear | L2, causal | Open-loop, feedforward chain | Falling dominoes |
| linear | L3, descriptive | Linear algebra as base-level description | A neural network's matrices |
| linear | L4, thermodynamic | Flows proportional to forces | Heat conduction |
| kinetic and linear only | Strict | K3 with L1: uncoupled, quadratic | Photons in vacuum |
| kinetic and linear only | Broad | L1, couplings allowed | Masses on springs |
| entanglement alone | Necessity | Consciousness requires entanglement | Only entangled systems are subjects |
| entanglement alone | Sufficiency | Entanglement suffices for experience | Every entangled pair has experience |
| entangled ensemble | Collective | Entanglement in collective variables | Two cesium vapor cells |

## Which readings the later pages use

The strict reading is the bottom rung of [A ladder of dynamical regimes](regimes.md) and the broad reading the rung above; the Physics part tests both. L2 matters in [What each theory requires](../consciousness/theories.md), L3 in [Function or substrate](../consciousness/function-or-substrate.md), L4 in [Self-organization to realization](../beyond/self-organization.md), K1 wherever a force of consciousness is proposed, and the two readings of "alone" in [Four families of answer](answers.md).

## Where this leaves the question

On the strict reading, physics answers part of the seed question: parts that never interact cannot compute, organize themselves or become entangled with one another, so such dynamics can only carry what is already there ([What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md)). On looser readings the phrase names no single regime: K1 and K2 involve nonlinear collisions, L2 and L3 allow nonlinear dynamics, and the best-known entangled ensembles are Gaussian, the kind the broad L1 regime produces.

**Project inference:** the real contest is therefore among three ways of going beyond the bottom rungs: nonlinear, closed-loop organization; entanglement that no classical model reproduces; and something beyond physical mechanism.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| "Kinetic" and "linear" each have several distinct technical senses, and the answer to the seed question depends on which is meant | **Project inference** | This page; [Strogatz 2015](../appendix/references.md#strogatz2015), [Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943), [Prigogine 1978](../appendix/references.md#prigogine1978) |
| Under a sum of one-body Hamiltonians, entanglement between a fixed set of parts does not change, however far the parts move | **Established** | [Horodecki et al. 2009](../appendix/references.md#horodecki2009), [Vedral et al. 1997](../appendix/references.md#vedral1997); [toy model m01](../appendix/toy-models.md#m01) |
| Quadratic (L1) dynamics acting on Gaussian states makes only Gaussian entanglement, which an exact classical model reproduces under position and momentum measurements | **Established** | [Bartlett et al. 2002](../appendix/references.md#bartlett2002), [Bartlett et al. 2012](../appendix/references.md#bartlett2012) |
| The Boltzmann collision term is nonlinear, so kinetic theory in sense K2 is not linear in sense L1 | **Established** | [Cercignani 1988](../appendix/references.md#cercignani1988), [Uffink 2004](../appendix/references.md#uffink2004) |
| Superposition (L1) and open-loop causation (L2) are independent properties; a feedback loop can be linear | **Established** | [Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943), [Ashby 1956](../appendix/references.md#ashby1956) |
| In current philosophy of science a mechanism can contain feedback loops and cycles | **Established** | [Craver et al. 2024](../appendix/references.md#craver2015) |
| The paradigm room-temperature entangled ensemble is entangled only in collective variables, in a Gaussian state | **Established** | [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001) |
| The necessity and sufficiency readings of "entanglement alone" are logically independent, and Orch OR, which places the conscious event in collapse, fits neither cleanly | **Project inference** | [Hameroff and Penrose 2014](../appendix/references.md#hameroff2014); [Four families of answer](answers.md) |

## Explore further

### Try it
{: .no_toc }

- Run `python3 models/m01_free_particles.py`. It is the strict reading in numbers: two particles whose energy has no coupling term, a wave packet that spreads twentyfold, and entanglement that stays at zero; then one spring, and entanglement that rises and falls.
- Before reading on, sort five systems by the senses above: a gas in a box, a laser beam crossing a room, a neuron, a thermostat, a weather system. For each, ask in which of the three senses it is kinetic and in which of the four it is linear. Most land on both sides of at least one line.

### Questions to take further
{: .no_toc }

- The Schrödinger equation is linear in the quantum state, and this site sets that linearity aside because every closed quantum system obeys it. Is that the right call? What would the seed question become if Hilbert-space linearity were the sense intended?
- The site reads "entanglement alone" in two ways, necessity and sufficiency. Is there a third reading on which entanglement is neither required nor enough but still does some of the work, and which page would have to answer it?
- The mapping from phrases to formal objects is labeled as this site's own. Where is it most open to challenge?

### Sources to start with
{: .no_toc }

- [Leibniz 1714](../appendix/references.md#leibniz1714): the mill argument, the classic statement of the mechanical picture and of the doubt that parts pushing on parts could explain a perception.
- [Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943) and [Ashby 1956](../appendix/references.md#ashby1956): the founding texts of cybernetics, used here for the difference between a chain of causes and a loop.
- [Strogatz 2015](../appendix/references.md#strogatz2015): the textbook statement that a linear system is the sum of its parts.
- [Julsgaard et al. 2001](../appendix/references.md#julsgaard2001): the paradigm "entangled ensemble", two room-temperature vapor cells entangled in their collective spins.
- [Levin 2026](../appendix/references.md#levin2026) with [Wolchover 2026](../appendix/references.md#wolchover2026): the paper and the column that the inquiry started from.

### Where this continues
{: .no_toc }

- The readings arranged by what each lets the parts do to one another: [A ladder of dynamical regimes](regimes.md).
- What each reading implies for consciousness, row by row: the first table of the [Verdict](../synthesis/verdict.md).
- The terms themselves, in plain words: [kinetic](../appendix/glossary.md#kinetic) and [linear](../appendix/glossary.md#linear) in the glossary.

---

Previous: [The question](index.md) · Next: [A ladder of dynamical regimes](regimes.md) · Main line, stop 1 of 13. Next stop: [A ladder of dynamical regimes](regimes.md)
