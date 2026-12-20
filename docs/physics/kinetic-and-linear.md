---
title: What kinetic, linear dynamics can and cannot do
parent: Physics
nav_order: 1
description: "Free motion creates no correlations, and finite linear systems compute only weighted sums. Colliding balls compute because collisions are not linear."
---

# What kinetic, linear dynamics can and cannot do
{: .no_toc }

> **In plain words**
>
> Motion is not the limit, since an idealized, very fragile machine of colliding balls can compute anything a computer can. Adding is: with finitely many variables, a system whose effects only add up cannot compute beyond adding up its inputs with fixed weights. At least one theory of consciousness, this site argues, would exclude such systems, and for some others the question is open.
{: .plain }

This page answers the classical half of the seed question. Read strictly, "kinetic and linear only" describes matter that moves without interacting; read broadly, it also allows interaction whose effects add in proportion to causes. Free motion only carries what is already there. Linear coupling can also mix and correlate, but a system that is linear in its own, finitely many variables cannot compute beyond weighted sums, store a bit in two stable states, sustain a rhythm of its own or organize itself. Motion is not the limit, since idealized colliding balls can compute anything a computer can. Linearity is.

> [The question](../question/index.md) ended with two rungs set against three kinds of "more". This page tests the two rungs on classical ground: what can a system do when nothing in it interacts, and what changes when its parts are coupled but their effects only add?
{: .thread }

## In brief
{: .no_toc }

- Freely moving particles never become correlated with one another, and any correlation they start with is carried unchanged in amount.
- A linear system with finitely many variables gains nothing from depth, cannot compute the exclusive-or of its inputs, cannot hold one of two stable states, and has no self-sustained rhythm or chaos.
- Kinetic dynamics can compute once particles collide: the idealized billiard-ball computer is kinetic but not linear, and very fragile.
- Kinetic theory and real neurons are not linear either: Boltzmann's collision term is quadratic, and neurons fire through thresholds.
- Linearity depends on the level of description, so on this site "linear" means linear in a system's own state variables.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## Two words, made precise

The [reading of the seed question](../question/readings.md) separates three senses of [kinetic](../appendix/glossary.md#kinetic) and four of [linear](../appendix/glossary.md#linear). Kinetic in the Hamiltonian sense (K3): the energy is a sum of one-particle terms, so nothing couples one part to another, as in an ideal gas. Linear in the dynamical sense (L1): effects superpose, so doubling a cause doubles its effect and two causes together give the sum of their separate effects. Two masses on an ideal spring interact but are still linear. These are rungs 0 and 1 of the [ladder of regimes](../question/regimes.md).

## Free motion creates no correlations

If nothing interacts, each particle's future depends only on its own present. A free particle moves as

$$ x(t) = x(0) + v \, t $$

and the equation for particle 2 never mentions particle 1. Suppose the two particles start statistically independent: the joint probability is the product of the separate ones. Each particle's later state is a fixed, reversible function of its own start, so the joint probability stays a product forever. Correlations present at the start survive too: mutual information, which measures how much knowing one particle tells you about the other, is unchanged by reversible transformations applied to each particle separately. This is elementary mechanics and **Established**; the derivation is this site's.

The quantum version matches: one-particle energies leave entanglement between the particles unchanged while wave packets spread ([toy model m01](../appendix/toy-models.md#m01)). Entanglement between regions of space is another matter, since particles hopping from one region to the next do change it; details are in [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md).

## What linear systems cannot do

A linearly coupled system comes apart into independent pieces: "a linear system is precisely equal to the sum of its parts" ([Strogatz 2015](../appendix/references.md#strogatz2015)). A chain of masses and springs is exactly a set of independent vibrations, each oscillating as if the others did not exist. Four consequences follow for finitely many variables. They are **Established**, and [toy model m06](../appendix/toy-models.md#m06) illustrates each.

**Depth adds nothing.** "A linear network does not gain expressive power from depth" ([Saxe et al. 2014](../appendix/references.md#saxe2014); also [Goodfellow et al. 2016](../appendix/references.md#goodfellow2016)). In m06, twelve linear layers with 192 weights equal one 4 × 4 matrix of 16 numbers to within 4.7 × 10⁻¹⁵, rounding error.

**No exclusive-or.** Exclusive-or (XOR) outputs 1 when exactly one of two inputs is 1. Of the 16 functions of two binary inputs, XOR and its complement are the only two that are not linear threshold functions, meaning a weighted sum of the inputs compared with a threshold ([Minsky and Papert 1969](../appendix/references.md#minsky1969)). Their perceptron, allowed features that combine two inputs, does compute XOR; the limit is on weighted sums of raw inputs. In m06 the best affine fit to XOR (a linear map plus a constant) is the constant 1/2, and the best of 4,913 threshold units gets 3 of 4 cases right. For networks, the one activation that fails to give universal approximation in every setting, shallow or deep, is the affine one ([Leshno et al. 1993](../appendix/references.md#leshno1993); [Kidger and Lyons 2020](../appendix/references.md#kidger2020)).

> **Why no weighted sum computes exclusive-or.** Suppose a unit answers 1 when w₁a + w₂b reaches a threshold θ, and 0 otherwise. Exclusive-or asks four things of it:
>
> - inputs 0, 0 must give 0, so θ is greater than 0;
> - inputs 1, 0 must give 1, so w₁ is at least θ;
> - inputs 0, 1 must give 1, so w₂ is at least θ;
> - inputs 1, 1 must give 0, so w₁ + w₂ is less than θ.
>
> Add the two middle lines: w₁ + w₂ is at least 2θ, which is more than θ because θ is positive. That contradicts the last line, so no choice of weights and threshold works. The trouble is the fourth case: a sum can only say that two inputs together count for more than one, and exclusive-or needs them to count for less. The result is Minsky and Papert's and **Established**; this four-line version is this site's.
{: .example }

**No choice between stable states.** A linear system has one isolated resting point or a whole line or plane of them, never two isolated ones ([Strogatz 2015](../appendix/references.md#strogatz2015)): "A linear model, however detailed, cannot capture multiple fixed points" ([Brunton et al. 2022](../appendix/references.md#brunton2022)). A line of resting points can hold a value, but any disturbance along the line persists, so it cannot keep one of two distinct states. In m06, a linear system with friction ends in the same state from every start; one added cubic term gives two end states, −1 and +1, a one-bit memory.

**No self-sustained rhythm, no chaos.** "Limit cycles are inherently nonlinear phenomena; they can't occur in linear systems" ([Strogatz 2015](../appendix/references.md#strogatz2015)). In m06 the van der Pol oscillator, a nonlinear circuit model, settles at amplitude 2.009 from starts 40 times apart, while every linear oscillator keeps the 40 to 1 ratio of its starts. Chaos likewise needs nonlinearity.

![Four line charts in two rows. Top row, a state against time from six starting values between −2 and 2: in the linear system with friction every start decays to 0; with one cubic term added the negative starts end at −1 and the positive starts at +1. Bottom row, an oscillation against time from starts of 0.1 and 4: the linear oscillator keeps amplitudes 0.1 and 4, forty to one; the van der Pol oscillator settles at amplitude 2.009 from both.](../assets/figures/linear-limits.svg)
*Two of the four limits, as m06 computes them. A linear system forgets where it started or remembers it exactly, but cannot settle into one of two states; and its oscillation has whatever size it was given, where a nonlinear oscillator finds its own (toy model m06).*

| Quantity | Value | Model key |
|:--|--:|:--|
| End states reached from six starts, linear with friction | 1 (all at 0) | `memory_end_states_linear_loss` |
| End states reached with one cubic term added | 2 (at −1 and +1) | `memory_end_states_bistable` |
| Linear oscillator, final amplitudes from starts 0.1 and 4 | 0.1000 and 4.000 | `rhythm_final_amplitudes` |
| Van der Pol oscillator, final amplitudes from the same starts | 2.009 and 2.009 | `rhythm_final_amplitudes` |
| Van der Pol amplitude at the end of the run | 2.0086 | `vdp_limit_cycle_amplitude` |

"Finitely many" matters. Siegelmann and Sontag report Wolpert's machines "with just linear activation functions" at least as powerful as any Turing machine, provided the number of units may "be allowed to be infinite" ([Siegelmann and Sontag 1995](../appendix/references.md#siegelmann1995)).

Loops do not rescue linearity. The founders of cybernetics treated "linear (i.e., output proportional to input) and non-linear" as an axis separate from feedback ([Rosenblueth et al. 1943](../appendix/references.md#rosenblueth1943)), so a loop can be linear. In [toy model m09](../appendix/toy-models.md#m09), no linear network predicts the parity of four bits better than a constant, whether wired with a loop or as a chain. Chain-like causation (L2) and superposition (L1) are different properties; whether a nonlinear chain can match a loop is taken up in [Function or substrate](../consciousness/function-or-substrate.md).

## Collisions compute: the billiard-ball machine

In an idealized model, matter in motion, with only contact between particles, can compute anything a computer can.

Fredkin and Toffoli built logic from identical hard balls bouncing off each other and off fixed mirrors. Any computation a conventional sequential network can do follows, "provided that an external supply of constants and an external drain for garbage are available", requirements they then argue "can be made essentially to vanish"; a computer's behavior "can be reproduced by a perfect gas placed in a suitably shaped container" ([Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982)).

The logic happens at collisions. Two balls, p and q, head for the same point; if both arrive they deflect each other, and if one arrives it passes straight. The gate's outputs are pq, (not p)q, p(not q) and pq. The output pq is 1 only when both arrive: it is the product of the inputs, and no weighted sum of p and q gives it. The authors never say "nonlinear", though they call the gate universal "Owing to its AND and NOT capabilities"; reading the collision as the model's nonlinearity is this site's. The machine is kinetic but not linear, so it is no counterexample to the limits above.

It is an idealization, as its authors say, and they decline to say whether noise is "amplified by an enormous factor". Bennett estimated that for classical balls, "Because the balls are convex", errors are "amplified by roughly a factor of 2 at each collision between balls", so an error of one part in 10¹⁵ makes the trajectory unpredictable "after a few dozen collisions" ([Bennett 1982](../appendix/references.md#bennett1982)). Square balls would escape this, he notes, but "there are no square atoms in nature". Correcting the balls makes the machine dissipative; Zurek puts the cost at "a one-bit increase of entropy per step of computation" ([Zurek 1984](../appendix/references.md#zurek1984)). **Project inference:** the logic and the fragility sit at the same event, the collision of two round balls.

## Kinetic theory is not linear either

The kinetic theory of gases (the sense K2) describes a gas by a one-particle distribution f, the number of particles at each position and velocity, changed by collisions ([Boltzmann 1872](../appendix/references.md#boltzmann1872)). Its key assumption, molecular chaos, takes the number of pairs about to collide with velocities v₁ and v₂ to be proportional to f(v₁)f(v₂) ([Uffink 2004](../appendix/references.md#uffink2004)), "assuming independence of states between different particles" ([Deng et al. 2024](../appendix/references.md#deng2024)).

Because the collision rate multiplies two copies of f, the collision term is quadratic: "Because of the nonlinear nature of the collision term, the Boltzmann equation is very difficult to solve and to analyse" ([Cercignani 1988](../appendix/references.md#cercignani1988)). For a gas whose particles collide with one another, linear transport equations appear only after linearizing about equilibrium. Kinetic theory proper is defined by discarding correlations between particles, not by linear dynamics.

**Project inference:** molecular chaos is the classical counterpart of assuming a [product state](../appendix/glossary.md#product-state). It removes correlations between particles, and with them entanglement, by assumption rather than by law; its success for dilute gases shows that they often matter little, not that they are absent.

## Near equilibrium, no dissipative structures

The thermodynamic sense of linear (L4) is the near-equilibrium regime where flows are proportional to the forces driving them, as heat flow is to a small temperature difference. There, steady states are automatically stable, so the instabilities that create [dissipative structures](../appendix/glossary.md#dissipative-structure) (patterns kept up by a flow of energy, such as convection cells) cannot occur.

The theorem is Prigogine's: "for steady states sufficiently close to equilibrium entropy production reaches its minimum", in "a 'strictly' linear theory" with constant coefficients, and these steady states "are automatically stable" ([Prigogine 1978](../appendix/references.md#prigogine1978)). Leaving that regime is not enough, since in chemistry "autocatalytic steps are necessary (but not sufficient)", and order near equilibrium is not forbidden: Prigogine contrasts dissipative structures with "equilibrium structures such as crystals".

How much the theorem says is disputed. Jaynes reduces it to two lines: "This is the entire content of his theorem" ([Jaynes 1980](../appendix/references.md#jaynes1980)). Landauer: "Even in monostable linear circuits the steady state need not correspond to minimum entropy production" ([Landauer 1975](../appendix/references.md#landauer1975)). The narrow stability point used here is **Established**; the theorem's wider reach is not.

This thermodynamic sense must be kept apart from dynamical linearity. Turing's 1952 theory of chemical patterns is linear in the dynamical sense, which he says is justified only for "a system just beginning to leave a homogeneous condition" ([Turing 1952](../appendix/references.md#turing1952)). Linear analysis says which patterns start to grow; nonlinear terms decide the outcome ([Cross and Hohenberg 1993](../appendix/references.md#cross1993)). More is in [Self-organization to realization](../beyond/self-organization.md).

## Real neurons work through thresholds

The brain's parts are not linear devices. Hodgkin and Huxley's nerve model has "a definite threshold", about 6 mV calculated against about 8 mV measured, and a depolarization that "rapidly becomes regenerative"; its equations "can be reduced to a linear form" only when displacements from rest are small ([Hodgkin and Huxley 1952](../appendix/references.md#hodgkin1952)). They never call it nonlinear; the word is the reader's.

Dendrites, the branches that receive inputs, add thresholds. Clustered basal inputs trigger local NMDA-receptor spikes that amplify the response at the cell body by 226 ± 46% ([Schiller et al. 2000](../appendix/references.md#schiller2000)). In human cortical neurons studied outside the body, dendrites were reported to "classify linearly nonseparable inputs" ([Gidon et al. 2020](../appendix/references.md#gidon2020)), the XOR-type task.

In networks, global workspace theory describes conscious access as "ignition", where a recurrently connected system "exhibits a dynamical threshold" ([Dehaene and Changeux 2011](../appendix/references.md#dehaene2011)). A preregistered adversarial test found no ignition at stimulus offset ([Cogitate Consortium et al. 2025](../appendix/references.md#cogitate2025)), which the theory's proponents say was not a core prediction ([Naccache et al. 2025](../appendix/references.md#naccache2025)); see [What each theory requires](../consciousness/theories.md).

Nonlinearity is not sufficient. The tendency of cortical neurons "to fall into a down-state after a transient activation" breaks off reliable responses to stimulation in non-REM sleep ([Pigorini et al. 2015](../appendix/references.md#pigorini2015)), and such silent periods appeared in 16 unresponsive brain-injured patients but never in 20 healthy awake subjects ([Rosanova et al. 2018](../appendix/references.md#rosanova2018)). **Project inference:** a strictly linear system cannot produce thresholds, ignition or bistability at all, but having them does not make a system conscious.

## Linear at one level, nonlinear at another

Whether a system is linear depends on which variables describe it. Koopman showed in 1931 that for Hamiltonian systems the evolution of functions of the state is a linear, indeed unitary, transformation of the space of those functions ([Koopman 1931](../appendix/references.md#koopman1931)), and the idea was later extended to dissipative systems ([Brunton et al. 2022](../appendix/references.md#brunton2022)). Followed through distributions or functions of the state, classical dynamics is linear, at the price of infinite dimension, what Brunton and colleagues call "a conservation of difficulty". A finite linear description including the state is "only possible when there is a single isolated fixed point" ([Brunton et al. 2016](../appendix/references.md#brunton2016)). The limits above concern linearity in a system's own, finitely many variables, the ones that carry its input.

A worked example shows where the nonlinearity goes. Code two bits a and b as four numbers with a single 1 in the slot for that pair: (0,0) becomes 1,0,0,0 and (1,1) becomes 0,0,0,1. A weighted sum with weights 0, 1, 1, 0 now gives XOR. The map is linear, but the code is not: its last slot is the product ab. A quantum state vector is a code of this kind, so these limits do not constrain quantum dynamics as such; which quantum dynamics have an exact classical model is the subject of [When entanglement has a classical model](linear-equivalence.md).

This bears on the third sense of linear (L3), Levin's comparison of knowing linear algebra with knowing "the rules of chemistry" ([Levin 2026](../appendix/references.md#levin2026); see [Reading the seed question](../question/readings.md)). Small transformers have a "deeply linear" backbone, with the attention softmax and the activation function as the nonlinear steps ([Elhage et al. 2021](../appendix/references.md#elhage2021)); remove those steps and the depth result above says what is left.

## A pattern only nonlinear systems show

**Technical detail, in short:** Across a class of systems whose effects do more than add up, cycles keep doubling as a setting is raised, at gaps whose ratio tends to the same number, and where effects only add up no such cascade appears.
{: .es-gist }

Period doubling yields a pattern shared by different nonlinear systems and absent from linear ones. In the logistic map, a population model where next year's value is r x (1 − x), raising r makes the long-run behavior repeat every 1, 2, 4, 8 years, until the cascade ends at r = 3.570. The gaps between doublings shrink by a ratio tending to δ ≈ 4.669. Feigenbaum found the same δ for maps with a single smooth maximum of quadratic shape; "the universal details depend only upon" the order of the maximum, so other orders give other constants. He called that treatment "heuristic" ([Feigenbaum 1978](../appendix/references.md#feigenbaum1978)); an exact theory, resting on one conjecture, followed ([Feigenbaum 1979](../appendix/references.md#feigenbaum1979)), and then rigorous treatments ([Collet et al. 1980](../appendix/references.md#collet1980)).

In [toy model m08](../appendix/toy-models.md#m08) the logistic map gives δ = 4.669201 at the tenth doubling, against the literature value 4.669202, and a sine map, which doubles at quite different parameter values, gives 4.669199. The linear map x → r x, over 601 values of r, has no attracting cycle longer than period 1. Convection in mercury gave 4.4 ± 0.1 from three doublings ([Libchaber et al. 1982](../appendix/references.md#libchaber1982)).

![Two charts. Left: the long-run values of the logistic map against its parameter r from 2.8 to 3.7. One value below r = 3, then two, four and eight, the doublings crowding together until the cascade ends at r = 3.570, beyond which the values fill bands. Right: the ratio of successive gaps between doublings, for doubling numbers 2 to 10, in the logistic map and in a sine map. Both converge on Feigenbaum's constant, 4.6692.](../assets/figures/period-doubling.svg)
*The cascade, and the number hidden in it. The left panel is the logistic map itself; the right panel shows two maps with different formulas closing on the same ratio (toy model m08). A linear map has no left panel to draw: its long-run value is zero, infinity or wherever it started.*

| Doubling n | Logistic map: parameter | Logistic map: ratio | Sine map: ratio |
|--:|--:|--:|--:|
| 2 | 3.498562 | 4.7089 | 4.0457 |
| 3 | 3.554641 | 4.6808 | 4.5559 |
| 4 | 3.566667 | 4.6630 | 4.6452 |
| 6 | 3.569795 | 4.66895 | 4.66811 |
| 8 | 3.569939 | 4.669191 | 4.669151 |
| 10 | 3.569945 | 4.669201 | 4.669199 |

The parameter is the value of r at which the cycle of period 2ⁿ is most stable; the ratio compares the last two gaps between such values. The cascade ends at r = 3.569946 (`logistic_cascade_end`). Values from `series.logistic_R`, `series.logistic_delta` and `series.sine_delta`.

Levin offers the logistic map and Feigenbaum's constant as mathematical facts that, he argues, do not depend on physics ([Levin 2026](../appendix/references.md#levin2026)), a claim weighed on [Patterns from beyond the physical](../beyond/platonic-ingression.md); universality as an account of one pattern in many substrates is taken up in [Function or substrate](../consciousness/function-or-substrate.md). **Project inference:** whatever its metaphysical status, this substrate-independent pattern exists only for nonlinear dynamics.

## Where this leaves the question

Free motion carries correlations but does not create them. Linear coupling can create them, but with finitely many variables it cannot compute beyond weighted sums, store a bit in two stable states, sustain a rhythm of its own or organize itself. **Project inference:** no theory reviewed on [What each theory requires](../consciousness/theories.md) discusses strictly linear systems. Workspace ignition is a threshold event that finite linear dynamics cannot produce, so that theory would exclude them. Higher-order, attention-schema and predictive-processing accounts state no requirement of nonlinearity, so for them the question is open. Integrated information theory, which turns on loops rather than linearity, does not disqualify a loop of linear elements, though it does disqualify a strict chain.

In its broader form, that matter in motion is enough, the thesis survives this page: idealized colliding balls compute. What decides is interaction, not motion, so the [four families of answer](../question/answers.md) contest kinds of "more" than linear dynamics. On the quantum side, linear dynamics acting on Gaussian states makes entanglement whose position and momentum statistics a classical ensemble reproduces exactly ([When entanglement has a classical model](linear-equivalence.md)); the next page says what [entanglement](../appendix/glossary.md#entanglement) is and how it differs from the correlations discussed here.

## Claims and their status

| Claim | Status | Basis |
|:--|:--|:--|
| Freely moving particles never become correlated with one another, and the mutual information between them stays constant | **Established** | Derivation on this page; quantum counterpart in [toy model m01](../appendix/toy-models.md#m01) |
| Linear systems with finitely many variables gain nothing from depth, cannot compute XOR as a weighted sum, and have no pair of isolated stable states, limit cycle or chaos | **Established** | [Strogatz 2015](../appendix/references.md#strogatz2015), [Brunton et al. 2022](../appendix/references.md#brunton2022), [Saxe et al. 2014](../appendix/references.md#saxe2014), [Minsky and Papert 1969](../appendix/references.md#minsky1969), [toy model m06](../appendix/toy-models.md#m06), [toy model m09](../appendix/toy-models.md#m09) |
| Idealized elastic collisions of hard balls suffice for universal computation, with errors roughly doubling at each collision | **Established** | [Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982), [Bennett 1982](../appendix/references.md#bennett1982), [Zurek 1984](../appendix/references.md#zurek1984) |
| The billiard-ball computer's logic comes from a nonlinear event, the collision of two balls, which is also where its errors grow | **Project inference** | Gate table in [Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982) read with [Bennett 1982](../appendix/references.md#bennett1982) |
| The Boltzmann collision term is nonlinear, and kinetic theory discards correlations between particles by assumption | **Established** | [Cercignani 1988](../appendix/references.md#cercignani1988), [Uffink 2004](../appendix/references.md#uffink2004), [Deng et al. 2024](../appendix/references.md#deng2024) |
| In the strictly linear thermodynamic regime steady states are automatically stable, so dissipative structures need conditions beyond it | **Established** | [Prigogine 1978](../appendix/references.md#prigogine1978); on the theorem's limited scope, [Jaynes 1980](../appendix/references.md#jaynes1980), [Landauer 1975](../appendix/references.md#landauer1975) |
| Neurons respond through thresholds and regenerative events, and nonlinearity alone does not ensure integration | **Established** | [Hodgkin and Huxley 1952](../appendix/references.md#hodgkin1952), [Schiller et al. 2000](../appendix/references.md#schiller2000), [Rosanova et al. 2018](../appendix/references.md#rosanova2018) |
| Period-doubling universality belongs to a class of nonlinear maps, and linear maps show no cascade | **Established** | [Feigenbaum 1978](../appendix/references.md#feigenbaum1978), [Collet et al. 1980](../appendix/references.md#collet1980), [toy model m08](../appendix/toy-models.md#m08) |

## Explore further

### Try it
{: .no_toc }

- Run `python3 models/m06_linear_limits.py`. Its report has four parts, (a) depth, (b) exclusive-or, (c) memory and (d) rhythm, one for each limit in [What linear systems cannot do](#what-linear-systems-cannot-do). Read each part against the paragraph it illustrates.
- In that script, change `RHYTHM_STARTS = [0.1, 4.0]` to `[0.5, 3.0]` and predict the last check before you run it. The linear oscillators should end six-fold apart, as they began; the van der Pol oscillator should still end at 2.009 from both.
- Add `0.0` to `MEMORY_STARTS` and run it again. One self-check now fails, and the report says why: a start placed exactly between the two end states stays there, on a point that the smallest disturbance would tip either way. That balance point is what a linear system cannot have alongside two stable ones.
- Run `python3 models/m08_feigenbaum.py` and compare its tables (a) and (b). The two maps double at quite different parameter values, yet the last column of ratios converges on the same number.

### Questions to take further
{: .no_toc }

- The billiard-ball computer is kinetic and universal, and its errors double at every collision. Is there a way to have the logic without the fragility, or do the two come from the same place?
- A code can hide a nonlinearity: the four-slot code in [Linear at one level, nonlinear at another](#linear-at-one-level-nonlinear-at-another) makes exclusive-or a weighted sum. What, then, makes one set of variables a system's own? The question returns, for quantum states, on [When entanglement has a classical model](linear-equivalence.md), and for subjects on [Function or substrate](../consciousness/function-or-substrate.md).
- The page notes, under [Real neurons work through thresholds](#real-neurons-work-through-thresholds), that nonlinearity is not enough: a cortex that falls silent after each input is as nonlinear as one that does not. What would have to be added to nonlinearity to make a sufficient condition, and which theory on [What each theory requires](../consciousness/theories.md) names it?

### Sources to start with
{: .no_toc }

- [Strogatz 2015](../appendix/references.md#strogatz2015): the textbook behind this page's account of fixed points, limit cycles and chaos, and the source of "a linear system is precisely equal to the sum of its parts".
- [Fredkin and Toffoli 1982](../appendix/references.md#fredkin1982) with [Bennett 1982](../appendix/references.md#bennett1982): the billiard-ball computer and the estimate of how fast its errors grow. Read together they show computation by motion alone, and its price.
- [Minsky and Papert 1969](../appendix/references.md#minsky1969): the classic analysis of what weighted sums with a threshold can and cannot compute.
- [Brunton et al. 2022](../appendix/references.md#brunton2022): a modern review of Koopman's idea that nonlinear dynamics becomes linear in infinitely many variables, and of what that costs.
- [Feigenbaum 1978](../appendix/references.md#feigenbaum1978): the paper that found one constant in many maps.

### Where this continues
{: .no_toc }

- The quantum counterpart of each limit: [Interactions create, kinetics carries, environments dilute](create-carry-dilute.md) and [When entanglement has a classical model](linear-equivalence.md).
- What self-organization needs beyond the linear regime: [Self-organization to realization](../beyond/self-organization.md).
- Feigenbaum's constant as an argument about patterns beyond physics: [Patterns from beyond the physical](../beyond/platonic-ingression.md).
- More to run: [Experiments with the toy models](../explore/lab.md).

---

Previous: [Physics](index.md) · Next: [Entanglement and entangled ensembles](entanglement.md) · Main line, stop 3 of 13. Next stop: [When entanglement has a classical model](linear-equivalence.md)
