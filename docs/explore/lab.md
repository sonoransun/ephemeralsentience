---
title: Experiments with the toy models
parent: Explore
nav_order: 1
description: "A lab notebook for the twelve toy models: for each, something to predict, one line to change, and what the change shows."
---

# Experiments with the toy models
{: .no_toc }

The site's physics claims come with twelve programs that anyone can run, each a single file of about 650 to 1,200 lines that needs only Python. Reading their output checks the site; changing them teaches more. This page gives one experiment for each model: a prediction to make, a line to change, and what to look for. Every change below was run before it was written down, and the outcome is folded away under each experiment so that you can commit to a prediction first.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

## Before you start

The models need Python 3.9 or later and nothing else. From the root of the repository:

```
python3 models/run_all.py
python3 models/m05_ephemeral_entanglement.py
python3 models/m05_ephemeral_entanglement.py --json
```

The first line runs everything and prints one line per model. The second prints one model's full report: what it claims, its parameters, its tables and its self-checks. The third gives the same results in a form a program can read. [Toy models](../appendix/toy-models.md) describes each model and what it does not show.

Three habits make the experiments worth doing:

- **Work on a copy.** Copy the `models` folder somewhere else and edit the copy, so that the originals keep producing the numbers the site quotes.
- **Predict before you run.** Write the number down. A prediction that turns out wrong is the useful kind.
- **Read a failed check as a result.** Each model tests its own output against an independent expectation and exits with an error if a test fails. Several experiments below make a check fail on purpose. The check is telling you which of the model's assumptions your change broke, and that is usually the point of the experiment.

Four terms recur below, and [Toy models](../appendix/toy-models.md) explains each. A qubit is a two-level quantum system. Concurrence measures the entanglement of two qubits, from 0 (none) to 1 (maximal). Entropies are in nats, the natural-logarithm unit of information: one bit is 0.6931 nats. The CHSH test combines four correlations into one score, which no local model can push past 2.

Each model keeps its adjustable numbers in capital letters near the top of the file, after its opening description. Some carry a comment saying what they are, and the quickest way to find one is to search the file for its name. Most experiments change one of them at a time.

## m01: does motion alone ever entangle?

Two particles sit in separate traps and never interact. The model follows them for 20 time units and reports the entanglement between them as zero.

**Predict.** The traps have frequencies 1.0 and 1.7. Make them far more different. Does the entanglement change?

**Change** `TRAP_W2 = 1.7` to `TRAP_W2 = 3.0` in `m01_free_particles.py`.

<details markdown="1">
<summary>What happens</summary>

Nothing, which is the result. The largest entanglement entropy in separate traps stays at 8 × 10⁻¹⁵ nats, rounding error, and all 15 checks pass. However the two particles move, an energy with no term joining them cannot entangle them. The coupled pair in the same report still reaches 0.2782 nats, because the spring is a term that joins them. See [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md).

</details>

## m02: is brighter light more entangling?

A beam splitter mixes two beams. The model feeds it six inputs and measures the entanglement between the outputs.

**Predict.** Squeezed light with squeezing r = 1 gives 0.4338 nats. What does r = 0.5 give? The rule is ln cosh r.

**Change** `SQUEEZE_R = 1.0` to `SQUEEZE_R = 0.5` in `m02_beam_splitter.py`.

<details markdown="1">
<summary>What happens</summary>

The entanglement falls to 0.1201 nats, which is ln cosh 0.5, and all 26 checks pass. The laser-light rows stay at zero whatever their brightness. A passive device hands back as entanglement only the nonclassicality it is given. See the beam-splitter figure on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md#passive-linear-coupling-converts-it-does-not-create).

</details>

## m03: can scrambling each side change what they share?

The model applies 200 random rotations to each qubit of a maximally entangled pair, separately, and tracks the entanglement.

**Predict.** A different random sequence will leave the pair in a different state. Will its entanglement differ?

**Change** `SEED = 3` to `SEED = 4` in `m03_local_vs_interacting.py`.

<details markdown="1">
<summary>What happens</summary>

The state wanders differently: its smallest overlap with where it started changes from 3.4 × 10⁻⁷ to 1.6 × 10⁻⁶. The concurrence does not move from 1 by more than 1.6 × 10⁻¹⁴, and all 33 checks pass. Operations on one side at a time can turn an entangled state into an unrecognizable one and cannot change how entangled it is. See [Entanglement and entangled ensembles](../physics/entanglement.md#what-local-actions-and-messages-cannot-do).

</details>

## m04: how much entanglement can a region hold?

Fermions hop around a ring of 96 sites without interacting. The entanglement between a block of 16 sites and the rest grows steadily, then levels off below the most a block that size can hold, 16 ln 2 = 11.09 nats.

**Predict.** Halve the block. What is the new ceiling, and does the growth level off sooner or later?

**Change** `BLOCK_SITES = 16` to `BLOCK_SITES = 8` in `m04_free_fermion_quench.py`.

<details markdown="1">
<summary>What happens</summary>

The ceiling halves to 8 ln 2 = 5.545 nats, and the steady growth ends at about t = 2 where before it ended at about t = 4: a smaller region fills sooner, because the pairs that carry the entanglement cross it sooner. One self-check now fails, the one comparing the early growth rate with theory. It measures the rate between t = 1 and t = 3, and with the smaller block the steady phase is over before t = 3. The check assumed a block large enough to keep growing through its window. See [Free motion carries](../physics/create-carry-dilute.md#free-motion-carries).

</details>

## m05: what does renewal buy?

Two qubits lose energy to their surroundings, and for some starting states their entanglement ends at a finite time. Call that time the pair's lifetime (the model and its tables call it the death time). The model then asks, as bookkeeping, what happens if the pair is prepared afresh at a fixed interval.

**Predict.** Re-prepared every five lifetimes, the pair is entangled 20% of the time with mean concurrence 0.0368; every twenty, 5% and 0.00921. What are the figures for every ten?

**Change** `PERIODS_OVER_DEATH_TIME = [0.5, 1.0, 2.0, 5.0, 20.0]` to `[0.5, 1.0, 2.0, 5.0, 10.0, 20.0]` in `m05_ephemeral_entanglement.py`.

<details markdown="1">
<summary>What happens</summary>

10% of the time, mean concurrence 0.0184, and all 14 checks pass. Once the interval is longer than the lifetime, both figures are the lifetime's own figures divided by the interval. This is the arithmetic behind the picture at the top of the [home page](../index.md) and the Regeneration section of [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md#regeneration). The model says nothing about what would do the renewing.

</details>

## m06: where is the edge between two memories?

A system with one cubic term settles at −1 from every negative start and at +1 from every positive one: two stable states, a one-bit memory of a kind that no linear system with finitely many variables has.

**Predict.** What happens to a start placed exactly at zero?

**Change** `MEMORY_STARTS = [-2.0, -0.5, -0.01, 0.01, 0.5, 2.0]` to include `0.0` in `m06_linear_limits.py`.

<details markdown="1">
<summary>What happens</summary>

The start at zero stays at zero, so the report counts three end states and one self-check fails: the one asserting that every start ends at −1 or +1. Zero is a balance point between the two memories. Nothing pushes a state away from it, and the smallest disturbance would tip it one way or the other for good. Two stable states with an unstable point between them is the simplest structure a linear system with finitely many variables cannot have. For a second experiment in the same file, change `RHYTHM_STARTS = [0.1, 4.0]` to `[0.5, 3.0]`: the linear oscillators end six-fold apart, as they began, and the nonlinear one still ends at 2.009 from both. See [What linear systems cannot do](../physics/kinetic-and-linear.md#what-linear-systems-cannot-do).

</details>

## m07: can more tries beat a bound?

The model tries all 16 local "instruction sheets" on the CHSH test, then 10,000 random mixtures of them, and never finds a value above 2. The entangled singlet reaches 2.828.

**Predict.** With five times as many random mixtures, how close to 2.828 will the best one come?

**Change** `MIXTURES = 10000` to `MIXTURES = 50000` in `m07_chsh.py`.

<details markdown="1">
<summary>What happens</summary>

The best mixture still scores 2.000, and all 18 checks pass. The bound is not a statistical tendency that a lucky draw could beat. Every instruction sheet gives exactly +2 or −2, and no average of numbers between −2 and 2 lies outside that range. See the worked example on [Entanglement and entangled ensembles](../physics/entanglement.md#bells-theorem-and-the-experiments).

</details>

## m08: why not compute the constant to more digits?

The model follows the period-doubling cascade through ten doublings and gets Feigenbaum's constant to about six decimal places.

**Predict.** Two more doublings should give a better value. Will they?

**Change** `N_MAX = 10` to `N_MAX = 12` in `m08_feigenbaum.py`.

<details markdown="1">
<summary>What happens</summary>

The model computes levels 11 and 12 and then declines to trust them. For the logistic map the highest reliable level stays at 10: at level 11 the estimated rounding error, about 10⁻⁶, is larger than the change in the ratio from the level before. Each doubling shrinks the gaps between parameter values about 4.7-fold while rounding error grows about 6.6-fold, so ordinary double-precision arithmetic runs out of room after about ten doublings. The constant is exact; the computer is not. All 11 checks still pass, because the model reports only the levels it can vouch for. See [A pattern only nonlinear systems show](../physics/kinetic-and-linear.md#a-pattern-only-nonlinear-systems-show).

</details>

## m09: how big does a loop-free copy have to be?

A network of 4 nodes with a loop tracks the parity of its input bits. Unfolded over 10 steps it becomes a network of 41 nodes with no loop, and the two agree on all 1,024 input sequences.

**Predict.** Unfold over 12 steps. How many nodes, and how many sequences to check?

**Change** `T_UNFOLD = 10` to `T_UNFOLD = 12` in `m09_unfolding.py`, and add two bits to the end of `EXAMPLE_INPUT` so that it has twelve.

<details markdown="1">
<summary>What happens</summary>

49 nodes, 72 connections and a depth of 24, agreeing with the looped network on all 4,096 sequences; all 19 checks pass. The loop-free copy needs four nodes for every step it covers (an input line and the three threshold units that [Toy models](../appendix/toy-models.md#m09) counts), plus one node for the starting state. That growth is the price of removing the loop: the looped network handles inputs of any length with the same four nodes, and the unfolded one must be rebuilt for each length. Whether that difference matters for consciousness is the dispute on [Function or substrate](../consciousness/function-or-substrate.md).

</details>

## m10: does more squeezing ever break the bound?

A linear, pair-creating interaction makes a squeezed pair whose entanglement grows without limit. Measured in position and momentum, the pair's best score on the CHSH test is 1.910 at r = 1 and 1.998 at r = 2, against a classical bound of 2.

**Predict.** What is the score at r = 3?

**Change** `R_BELL = [0.5, 1.0, 2.0, 5.0]` to `[0.5, 1.0, 2.0, 3.0, 5.0]` in `m10_squeezed_pairs.py`.

<details markdown="1">
<summary>What happens</summary>

1.99997, and all 24 checks pass. The score creeps toward 2 and never reaches it, however much entanglement the pair holds: 5.6 nats at r = 3, more than eight times what a maximally entangled pair of qubits carries. With these measurements a classical ensemble of points reproduces every statistic, so there is nothing for a Bell test to find. See [When entanglement has a classical model](../physics/linear-equivalence.md).

</details>

## m11: at what size does pairwise entanglement disappear?

In random states of several qubits, the share of pairs that are entangled with each other falls from all of them at 3 qubits to 18% at 5 and under 1% at 6, and is zero at 8.

**Predict.** What is the share at 7?

**Change** `RANDOM_QUBIT_COUNTS = [3, 4, 5, 6, 8, 10]` to `[3, 4, 5, 6, 7, 8]` in `m11_monogamy_dilution.py`.

<details markdown="1">
<summary>What happens</summary>

Zero: none of the pairs in the 20 random 7-qubit states is entangled, and all 24 checks pass. Meanwhile each qubit's entanglement with all the others together keeps rising toward its maximum. For a second experiment, change `CIRCUIT_LAYERS = 12` to `20`: in this circuit the pairwise entanglement is gone after the sixth layer, and eight more layers of interaction do not bring it back. That is one random circuit, fixed by the seed. In others an entangled pair sometimes reappears briefly after a layer with none, then vanishes again: of seeds 1 to 20, seven show this, the latest at layer 11. To see one, also change `SEED = 11` to `SEED = 8`. See [Monogamy](../physics/entanglement.md#monogamy) and [Entanglement from the beginning](../beyond/cosmic-entanglement.md).

</details>

## m12: can cooling entangle nuclear spins?

At body temperature in a 3 tesla scanner, only about ten protons in a million are net aligned with the field (of a million, about 500,005 point along it and 499,995 against it), and two uncoupled proton spins are not entangled.

**Predict.** Cool the sample to 4 kelvin, the temperature of liquid helium. The polarization rises. Do the two spins become entangled?

**Change** `BODY_TEMPERATURE = 310.0` to `BODY_TEMPERATURE = 4.0` in `m12_spin_ensembles.py`.

<details markdown="1">
<summary>What happens</summary>

The polarization rises about eighty-fold, to 7.7 × 10⁻⁴, and the entanglement test for the two spins still says none. Three self-checks fail, all of them tests of numbers the model expects at 310 K, such as the polarization being 9.89 × 10⁻⁶. Cooling aligns uncoupled spins without entangling them: their joint state is a product of two single-spin states at every temperature. Entanglement between nuclear spins needs a state like the singlet of parahydrogen, which the same model shows is reached only when hydrogen is equilibrated cold, below about 80 K. See [MRI, PET and nuclear spins](../evidence/imaging.md).

</details>

## Larger projects

The experiments above change a number. These change a model, and none of them has been done here: they are suggestions, with no promised outcome.

- **A measurement that escapes.** Model m10 uses only position and momentum measurements, which is why its squeezed pair never violates a Bell inequality. Add the non-Gaussian measurement described on [When entanglement has a classical model](../physics/linear-equivalence.md#bells-observation-and-the-measurements-that-escape-it), displaced photon-number parity, and look for the violation that page reports from the literature.
- **Renewal with a mechanism.** Model m05 re-prepares its pair by decree. Replace the decree with a physical process, for instance the driven two-spin model described under Regeneration on [The ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md#regeneration), and see what the renewal costs.
- **A third particle.** Model m01 has two particles. Add a third, coupled to the second only, and follow how the entanglement between the first two changes: a small case of dilution, to set beside m11.
- **A noisy billiard ball.** [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md#collisions-compute-the-billiard-ball-machine) quotes an estimate that errors double at each collision of round balls. Simulate two discs colliding in a box and measure how fast two nearly identical starts separate.
- **A spin pair with partial polarization.** `tools/bell_matrices.py` takes four published two-spin matrices and asks how heavily each would have to weigh in a mixture with noise for the whole to be entangled ([Two spins in a warm crystal](../physics/entanglement.md#two-spins-in-a-warm-crystal)). Start instead from two spins polarized by given amounts, apply the two conditional rotations that turn a fully polarized pair into a Bell state, and map out which pairs of polarizations leave the result entangled.
- **A sheltered pair.** In model m11's circuit, exempt two qubits from the random gates, or add a step that resets them every few layers, and follow how long their entanglement lasts while everything around them scrambles ([A thread held against chaos?](../synthesis/thread.md)).
- **Unfolding with a budget.** Model m09 unfolds a loop into a chain that grows with the number of steps. Fix the number of nodes instead and ask how long an input the best loop-free network of that size can handle.

If you build one of these, the conventions that keep the existing models checkable are in `models/README.md` and at the top of each model file: state the claim, compute the result, and test it against an expectation obtained some other way.

---

Previous: [Explore](index.md) · Next: [Trails through the sources](trails.md)
