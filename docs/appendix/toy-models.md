---
title: Toy models
parent: Appendix
nav_order: 2
description: "Twelve short Python programs that make the site's physics claims concrete, how to run them, and what each one does and does not show."
---

# Toy models
{: .no_toc }

> **In plain words**
>
> Twelve short programs each work out one physics result this site's argument relies on, and check their own answers. They illustrate established results and are not new science. In the first, two particles that only move, without acting on one another, never become entangled with each other, but a spring-like link entangles them. Another illustrates that systems whose effects only add up, with finitely many variables, cannot hold a memory in two stable states. It does not show that brains have effects that do more than add up, or that such effects are enough for anything further.
{: .plain }

A toy model, on this site, is a short program that computes one physics result the argument relies on, in the simplest system that shows it, and checks its own answer against an independent expectation: an exact formula, a conservation law or a second method. There are twelve. They illustrate established results and are not new science, and each one states what it does not show. Every number on this page is printed by the models themselves or follows from their output by arithmetic shown beside it.

## How to run them
{: .no_toc }

The models need Python 3.9 or later and nothing beyond its standard library. Run them from the root of the site's repository:

```
python3 models/run_all.py
python3 models/m05_ephemeral_entanglement.py
python3 models/m05_ephemeral_entanglement.py --json
python3 tools/make_figures.py
```

The first command runs all twelve models and reports pass or fail for each. A model passes only if every one of its self-checks passes; all twelve do, 240 checks in total. The second prints one model's report, and adding `--json` gives the same results in machine-readable form. The last redraws the site's figures. The charts on this page are drawn from the models' output; a few other figures on the site are drawn from values typed into the script from the pages and the research record, and the diagrams restate the pages in pictures (the script's opening comment lists which is which). Random choices use fixed seeds, so every run gives the same numbers. To learn from the models by changing them, see [Experiments with the toy models](../explore/lab.md).

Each table names, in a column or a note beneath it, the key under which a model's `--json` output reports the number, inside `results` unless the key begins with `series`. The reduced Planck constant ħ and most other constants are set to 1, so times are in each model's own units; m12 alone works in SI units. Entropies are in nats, the natural-logarithm unit of information (one bit is ln 2 = 0.6931 nats). Numbers are given to three or four significant figures, except where m08 needs more to show an agreement. A computer rounds at about one part in 10¹⁶, so a result such as 10⁻¹⁴ where theory says zero is zero to rounding.

## Contents
{: .no_toc .text-delta }

- TOC
{:toc}

<a id="m01"></a>

## m01: Free motion never entangles; a spring does

Two particles that fly freely, or sit in separate traps, never become entangled, however far their wave packets spread. Joining them with a spring-like coupling does entangle them. Because every force in the model is linear, a cloud of classical points moved by the same equations reproduces the quantum spreads and correlations.

**Illustrates:** an energy that is a sum of one-body terms leaves the [entanglement](glossary.md#entanglement) between those bodies unchanged, for that division into parts; and when the energy is at most quadratic in positions and momenta, the equation of motion of the [Wigner function](glossary.md#wigner-function) and the classical Liouville equation "coincide" ([Hillery et al. 1984](references.md#hillery1984)). Used on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md) and [When entanglement has a classical model](../physics/linear-equivalence.md).

**Setup:** two distinguishable particles in Gaussian states, followed from t = 0 to 20 in three cases: free flight, separate harmonic traps, and traps joined by a coupling k x₁x₂ with k = 0.6. Each state is fixed by its covariance matrix (the spreads and correlations of positions and momenta), computed exactly. Entanglement is measured by the [entanglement entropy](glossary.md#entanglement-entropy), the entropy of one particle's own state, which is zero for a [product state](glossary.md#product-state); the logarithmic negativity is a second measure, zero for any unentangled state. As a check, 100,000 classical points are moved by the coupled equations to t = 7 and their covariance compared with the quantum one.

| Quantity | Value | Key |
|:--|--:|:--|
| Coupled pair, time-averaged entanglement entropy (nats) | 0.1901 | `time_averaged_entropy_coupled` |
| Coupled pair, peak logarithmic negativity | 0.5493, which is ½ ln 3 | `max_log_negativity_coupled` |
| Classical points against quantum covariance, largest error | 0.0040, about 1.1 standard errors | `monte_carlo_max_abs_error`, `monte_carlo_max_error_in_standard_errors` |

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

Unlike the beam splitter of m02, this linear coupling is not passive: it contains pair-creating terms, which is how it entangles particles that start unentangled.

**What it does not show:** anything about identical particles, entanglement between regions or modes (m04 covers that), non-Gaussian states or noise. The classical points reproduce position and momentum statistics only, and only their covariances are tested.

<a id="m02"></a>

## m02: A beam splitter converts, it does not create

A beam splitter, such as a half-silvered mirror, mixes two light beams without adding or removing photons. Fed classical light, it gives two output beams that are not entangled, however bright the input. Fed nonclassical light, such as single photons or squeezed light, the same device entangles its two outputs.

**Illustrates:** a passive linear coupling cannot entangle classical light; it converts nonclassicality already present into entanglement. Kim and colleagues proved this for pure and for Gaussian inputs and conjectured it in general ([Kim et al. 2002](references.md#kim2002)); the general theorem reads "If the input state is a classical state, the output state of a beam splitter must be a separable state" ([Wang 2002](references.md#wang2002)). Used on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md).

**Setup:** two light modes, an ideal lossless 50:50 beam splitter and six inputs. Coherent states, the quantum description of laser light, are the classical inputs; a [squeezed state](glossary.md#squeezed-state) is light whose noise is pushed below the vacuum level in one variable, by an amount set by r. Entanglement is measured by the Rényi-2 entropy, a variant of the entanglement entropy that is zero exactly when the output is a product state. A sweep compares squeezed inputs from r = 0 to 1 with coherent inputs of equal brightness.

| Input | Rényi-2 entropy of the outputs (nats) | Key |
|:--|--:|:--|
| Coherent (classical) inputs, largest value | 1.1 × 10⁻¹⁵, zero to rounding | `max_abs_renyi2_classical_inputs` |
| One photon in one port, vacuum in the other | 0.6931, which is ln 2 | `renyi2_ii_fock_1_0` |
| One photon in each port | 0.6931, which is ln 2 | `renyi2_iii_fock_1_1` |
| Two photons in one port | 0.9808, which is −ln(3/8) | `renyi2_iv_fock_2_0` |
| Squeezed vacuum, r = 1, in one port | 0.4338, which is ln cosh 1 | `renyi2_v_squeezed_vacuum` |
| Sweep r = 0 to 1: largest gap from ln cosh r | 2.0 × 10⁻¹³ | `sweep_max_abs_renyi2_minus_ln_cosh_r` |
| Sweep: coherent inputs of the same brightness, largest value | 6.7 × 10⁻¹⁶ | `sweep_max_abs_renyi2_coherent` |

With one photon in each port, the chance that one leaves by each output is exactly 0 (`prob_iii_1_1`): the photons always leave together, the Hong-Ou-Mandel effect. Entanglement follows the input's nonclassicality, not its brightness.

![Horizontal bar chart of the entanglement between the two output beams of a beam splitter for six inputs. Classical inputs give zero: laser light with nothing in the other port, and two laser beams. Nonclassical inputs give more: squeezed light and nothing, 0.434 nats; one photon and nothing, 0.693 nats; one photon in each port, 0.693 nats; two photons in one port, 0.981 nats.](../assets/figures/beam-splitter.svg)
*The six inputs of the table, drawn. Classical light, however bright, leaves the two outputs unentangled; each nonclassical input comes out as entanglement (toy model m02).*

**What it does not show:** thermal light, which the theorem covers but the model does not compute; lossy or unequal couplers; how the entanglement would be detected. Nonclassical input is necessary, not sufficient: two equally squeezed inputs leave as the same product state, a case the model states but does not compute.

<a id="m03"></a>

## m03: Local evolution keeps entanglement; interaction makes it

For two qubits (two-level quantum systems), reversible operations on each qubit separately never change the entanglement between them, however much they change the state. An interaction between the qubits creates entanglement from none. A shared random bit gives correlation without entanglement.

**Illustrates:** evolution that acts on each part separately leaves entanglement unchanged, and the simplest instance of the theorem that local operations and classical communication ([LOCC](glossary.md#locc)) cannot create entanglement. Used on [Entanglement and entangled ensembles](../physics/entanglement.md) and [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md).

**Setup:** 200 random one-qubit rotations, applied in turn to an unentangled pair and to a Bell state (the maximally entangled pair). Then an interaction of strength J = 1 between the qubits' z components acts on a pair that starts unentangled, with each qubit in an equal superposition of 0 and 1; a control uses a local field of the same strength instead. Entanglement is measured by the concurrence, which runs from 0 (none) to 1 (maximal) for two qubits. Finally, three states are compared: an unentangled product, a classically correlated mixture built from one shared random bit, and a Bell state.

| Quantity | Value | Key |
|:--|--:|:--|
| Bell state under local rotations, largest change in concurrence | 1.5 × 10⁻¹⁴ | `local_bell_concurrence_max_drift` |
| Product state under local rotations, largest concurrence | 1.1 × 10⁻¹⁵ | `local_product_concurrence_max_drift` |
| Bell state, smallest overlap with its starting state | 3.4 × 10⁻⁷ | `local_bell_overlap_min` |
| Interaction, peak concurrence | 1.000, first at t = 0.7854 (π/4) | `coupled_concurrence_max` |
| Interaction, peak entanglement entropy (nats) | 0.6931, which is ln 2 | `coupled_entropy_max_nats` |
| Local field control, largest concurrence | 7.7 × 10⁻¹⁵ | `local_field_concurrence_max` |

| State | Mutual information (nats) | Concurrence | Largest CHSH value |
|:--|--:|--:|--:|
| Product | 0 | 0 | 2 |
| Classically correlated | 0.6931 | 0 | 2 |
| Bell state | 1.386 | 1.000 | 2.828 |

Keys: `tier_product_*`, `tier_classical_*` and `tier_bell_*`, with the endings `mutual_information_nats`, `concurrence` and `chsh_max`. Mutual information counts all correlation, classical or quantum; the CHSH value is explained under m07, where 2 is the bound for any local model.

**What it does not show:** a proof of the theorem, since 200 sampled rotations are a test, not a proof; local noise or measurement; anything beyond two qubits. A CHSH value of 2 or less does not rule out entanglement.

<a id="m04"></a>

## m04: Free hopping spreads entanglement between regions

Fermions hop between neighboring sites of a ring without interacting, starting with every second site filled, a state in which no region is entangled with any other. The entanglement between a block of sites and the rest of the ring then grows at a steady rate and bends over, much as if it were carried by pairs of particles flying apart. Without hopping it stays exactly zero.

**Illustrates:** in free quantum systems, entanglement between regions spreads at a steady speed. The flying-pairs picture comes from Calabrese and Cardy, who call it "not an ab initio calculation but rather a simplified model" ([Calabrese and Cardy 2005](references.md#calabrese2005)). Used on [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md).

**Setup:** a ring of 96 sites with nearest-neighbor hopping of strength J = 1 and 48 fermions, and a block of 16 adjacent sites. Time runs to t = 12 in units of 1/J. Entanglement is the Rényi-2 entropy between the block and the rest. The pair picture predicts growth at 8 ln 2 / π nats per unit time until t = 16/4 = 4, the block length divided by 4J.

| Quantity | Value | Key |
|:--|--:|:--|
| Growth rate fitted between t = 1 and 3 (nats per unit time) | 1.763 | `growth_rate_fitted` |
| Growth rate predicted by flying pairs, 8 ln 2 / π | 1.765 | `growth_rate_quasiparticle` |
| End of the linear phase | t = 4 | `linear_regime_ends_at_t` |
| Growth rate between t = 9 and 12 (nats per unit time) | 0.1408 | `growth_rate_late` |
| Entropy at t = 12 as a share of the largest possible | 87.9% | `fraction_of_bound_at_t_max` |
| Largest gap from the pair prediction | 7.9%, at t = 1 | `max_relative_deviation` |
| Largest entropy without hopping | 0 | `max_entropy_without_hopping` |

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

**What it does not show:** entanglement between distinguishable particles. The state stays a single Slater determinant, the simplest state identical fermions can have, so what grows is [mode entanglement](glossary.md#mode-entanglement) between regions. Nor does it show full saturation: on this finite ring the two members of a pair meet again once 4Jt reaches the ring length minus the block length, at t = (96 − 16)/4 = 20, and the entropy then turns down. Only the Rényi-2 entropy is computed.

<a id="m05"></a>

## m05: Entanglement dies under local noise

Two qubits that never interact are each exposed to their own noise. Under loss of phase alone, the entanglement of a Bell state decays smoothly and never quite reaches zero. Under loss of energy, some starting states lose all their entanglement at a finite time, while each qubit on its own still keeps most of its [coherence](glossary.md#coherence).

**Illustrates:** [entanglement sudden death](glossary.md#entanglement-sudden-death), the finite-time end of entanglement while local coherence decays smoothly. The starting states are the family that Yu and Eberly studied, labeled by a number a; they found that "Finite-time complete disentanglement takes place for a > 1/3" ([Yu and Eberly 2004](references.md#yu2004)). Used on [Decoherence and ephemerality](../physics/ephemerality.md).

**Setup:** each qubit's noise is memoryless and acts through an exact closed-form map, with no time stepping. The rates are set to 1, so times are in units of the one-qubit decay time; g is the rate of phase loss and G the rate of energy loss. A last part does bookkeeping, not physics: it assumes the a = 1 pair is re-prepared instantly and perfectly at a fixed interval, and asks what fraction of the time the pair is entangled.

| Quantity | Value | Key |
|:--|--:|:--|
| Phase loss, Bell state: concurrence at gt = 1 | 0.1353, which is e⁻² | `dephasing_concurrence_at_gt_1` |
| Phase loss, Bell state: concurrence at gt = 20 | 4.2 × 10⁻¹⁸, never exactly zero | `dephasing_concurrence_at_gt_20` |
| Energy loss, a = 0.75: entanglement ends at | Gt = 0.6194 | `death_Gt_formula_a_0.75` |
| Energy loss, a = 1/3: concurrence at Gt = 20 | 1.3 × 10⁻¹⁸, no finite end | `concurrence_at_Gt_20_a_1_over_3` |
| Re-prepared every 2 death times: share of time entangled, mean concurrence | 50%, 0.0921 | `duty_cycle_at_T_2_td`, `mean_concurrence_at_T_2_td` |
| Re-prepared every 20 death times: share of time entangled, mean concurrence | 5%, 0.00921 | `duty_cycle_at_T_20_td`, `mean_concurrence_at_T_20_td` |

![Line chart of entanglement (concurrence) against time for four starting states labeled by a parameter a. For a = 0 and a = 1/3 it decays smoothly and never reaches zero. For a = 0.5 it reaches exactly zero at time 1.04, and for a = 1 at time 0.53, while each qubit's own coherence is still decaying smoothly.](../assets/figures/sudden-death.svg)
*Two qubits that each lose energy to their own surroundings: for some starting states the entanglement does not just fade but ends at a finite time, while each qubit on its own still has most of its coherence (toy model m05; time in units of the one-qubit decay time).*

| Starting state | Concurrence at start | Reaches zero at | Own coherence then |
|:--|--:|--:|--:|
| a = 0 | 0.6667 | never | not applicable |
| a = 1/3 | 0.3524 | never | not applicable |
| a = 0.5 | 0.3333 | 1.038 | 0.5952 |
| a = 1 | 0.6667 | 0.5348 | 0.7654 |

Values from `series.decay_concurrence_a_*` (first point) and `death_Gt_formula_a_*`, `one_qubit_coherence_at_death_a_*`.

The re-preparation rows feed the [ephemeral sentience hypothesis](../synthesis/ephemeral-sentience.md): once the interval between renewals is longer than the lifetime, the average entanglement falls in inverse proportion to that interval.

![Two charts. Left: the concurrence of a pair of qubits against time. It starts at 0.667, falls to exactly zero after one lifetime, stays at zero for a second lifetime, and is then re-prepared; the saw-tooth repeats three times, so the pair is entangled half the time. Right: the share of time the pair is entangled against the interval between re-preparations: 100 percent at half a lifetime and at one lifetime, 50 percent at two, 20 percent at five and 5 percent at twenty.](../assets/figures/regeneration.svg)
*Part (c) of the model: the bookkeeping of renewal for the a = 1 pair. "Lifetime" in the figure is the death time in the re-preparation rows above, the time at which the pair's entanglement reaches zero. The same data, at three renewal rates, make the picture at the top of the [home page](../index.md) (toy model m05).*

**What it does not show:** any mechanism that could regenerate entanglement, since re-preparation is assumed ideal and instantaneous; thermal, correlated or memory-bearing noise; more than two qubits; how fast entanglement is lost in any real system, since the rates are set to 1.

<a id="m06"></a>

## m06: What strictly linear dynamics cannot do

A [linear](glossary.md#linear) system obeys superposition: its response to two inputs together is the sum of its responses to each. Four linear systems are set beside the same systems with one [nonlinearity](glossary.md#nonlinearity) added. The linear ones gain nothing from depth, cannot compute exclusive-or (XOR, true when exactly one of two inputs is), hold no memory in two stable states, and keep no rhythm of their own; the nonlinear ones do each.

**Illustrates:** the limits of linear dynamics in finitely many variables. Used on [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md), [A ladder of dynamical regimes](../question/regimes.md) and [What each theory requires](../consciousness/theories.md).

**Setup:** (a) twelve random linear layers of four units against the single matrix they multiply to, and the same layers with the function max(0, x), a ReLU, applied to one unit after layer 6. (b) XOR: the best weighted-sum fit, in exact fractions, all 4,913 threshold units (output 1 when a weighted sum exceeds a threshold) on a grid, and a network of two threshold units, OR and AND, read out as OR minus AND. (c) Memory: dx/dt = −x against dx/dt = x − x³. (d) Rhythm: linear oscillators with loss, without loss and with gain, against the van der Pol oscillator, each started from two amplitudes 40 times apart.

| Quantity | Value | Key |
|:--|--:|:--|
| 12 linear layers (192 weights) against one 4 × 4 matrix (16 numbers), largest relative difference | 4.7 × 10⁻¹⁵ | `depth_linear_vs_single_matrix` |
| Same layers with one ReLU, relative difference from that matrix | 0.6628 | `depth_relu_vs_single_matrix` |
| Same layers with one ReLU, additivity defect (zero for any linear map, so no single matrix reproduces it) | 0.3127 | `depth_relu_additivity_defect` |
| Best weighted-sum fit to XOR | the constant 1/2, mean squared error 0.25 | `xor_fit_bias`, `xor_fit_mean_squared_error` |
| Best threshold unit on XOR | 3 of 4 inputs right | `xor_best_threshold_accuracy` |
| Two-input truth tables a threshold unit realizes | 14 of 16, all but XOR and XNOR | `truth_tables_realised` |
| Two threshold units, OR minus AND | XOR on all 4 inputs | `xor_network_rows` |
| Linear memory with loss: share of the start left at t = 20 | 2.1 × 10⁻⁹, one end state | `memory_linear_loss_shrink_factor` |
| Adding the cubic term: end states | 2, at −1 and +1 | `memory_end_states_bistable` |
| Van der Pol amplitude from both starts | 2.009, agreeing to 2 × 10⁻¹³ | `vdp_limit_cycle_amplitude` |
| Linear oscillators: ratio of final amplitudes | 40, as at the start | `rhythm_final_amplitude_ratio` |

A single threshold unit is nonlinear yet still misses XOR, because its output depends on the inputs only through one weighted sum; two such units in a layer get it. The count of 14 of 16 truth tables matches [Minsky and Papert 1969](references.md#minsky1969).

![Four line charts in two rows. Top row, a state against time from six starting values between −2 and 2: in the linear system with friction every start decays to 0; with one cubic term added the negative starts end at −1 and the positive starts at +1. Bottom row, an oscillation against time from starts of 0.1 and 4: the linear oscillator keeps amplitudes 0.1 and 4, forty to one; the van der Pol oscillator settles at amplitude 2.009 from both.](../assets/figures/linear-limits.svg)
*Parts (c) and (d) of the model. A linear system has one end state and borrows the amplitude of its rhythm from its start; one nonlinear term gives two end states, and a rhythm with an amplitude of its own (toy model m06).*

**What it does not show:** proofs, since these illustrate theorems; that brains are nonlinear, or that nonlinearity suffices for anything further. A linear system can keep a value in a neutral mode, as the lossless oscillator keeps any amplitude it is given, but that is not an attractor. A linear map acting on a code with one slot per input pair can realize any truth table, so nothing here limits quantum dynamics, which is linear in the state vector.

<a id="m07"></a>

## m07: No local model beats the CHSH bound

Two separated sides each choose one of two measurement settings and record an outcome of +1 or −1. The CHSH test combines the average products of the outcomes, E, for the four pairs of settings:

$$ S = E(a,b) + E(a,b') + E(a',b) - E(a',b') $$

Every local model, in which each side's outcome depends only on its own setting and on variables the two sides share, keeps S between −2 and 2. The entangled singlet state of two qubits reaches 2√2 ≈ 2.828.

**Illustrates:** [Bell nonlocality](glossary.md#bell-nonlocality), the fact that no local hidden-variable model reproduces the correlations of suitable entangled states, in the form that [Clauser et al. 1969](references.md#clauser1969) made testable. Used on [Entanglement and entangled ensembles](../physics/entanglement.md).

**Setup:** all 16 deterministic local strategies and 10,000 random mixtures of them; a mechanical local model in which each pair carries a shared random direction; the singlet and the singlet with its coherence removed; and the Popescu-Rohrlich box, a table of outcome probabilities. Settings are searched in steps of π/16 around a circle in one plane, 1,048,576 combinations.

| Model | Largest S found | Key |
|:--|--:|:--|
| 16 deterministic local strategies | 2, each giving +2 or −2 | `deterministic_max_abs_S` |
| 10,000 mixtures of them | 2.000 | `mixtures_max_abs_S` |
| Shared random direction, over the grid | 2.000 | `shared_vector_grid_max_abs_S` |
| Singlet | 2.828 | `singlet_grid_max_abs_S` |
| Singlet with coherence removed | 2.000 (1.414 at the standard settings) | `dephased_singlet_grid_max_abs_S` |
| Popescu-Rohrlich box | 4 | `pr_box_S` |
| A rule that tells one side the other's setting | 4 | `communicating_rule_S` |

[No-signaling](glossary.md#no-signaling) means neither side's outcome statistics depend on the other's choice of setting. That dependence is at most 1.1 × 10⁻¹⁶ for the singlet (`singlet_signalling`) and 0 for the box (`pr_box_signalling`), which exceeds the quantum maximum without signaling, as [Popescu and Rohrlich 1994](references.md#popescu1994) found. The rule that is told the other setting shifts an outcome probability by 1 (`communicating_rule_signalling`): it signals.

![Two line charts against angle from 0 to 180 degrees. Left: the correlation of two spin measurements. A local model with a shared hidden direction gives a straight line from −1 to 1; the entangled singlet gives minus the cosine. They agree at 0, 90 and 180 degrees and differ between: at 45 degrees the local model gives −0.5 and the singlet −0.707. Right: the CHSH combination of four such correlations. The local model stays between −2 and 2; the singlet reaches −2.828 at 45 degrees and 2.828 at 135 degrees.](../assets/figures/bell-correlations.svg)
*The model's two sweeps. A local model matches the entangled pair at a few angles and nowhere between, and the combination of four correlations turns that gap into a broken bound (toy model m07).*

**What it does not show:** any experiment or its loopholes; settings outside one plane or off the grid. A value of S between −2 and 2 does not show that a state is unentangled.

<a id="m08"></a>

## m08: Feigenbaum's constant needs nonlinearity

As a parameter r is raised, a simple nonlinear map, a rule that sends a number x to a new number, repeats with period 2, then 4, then 8, and so on, the doublings coming faster and faster. The gaps between successive doublings shrink by a ratio that tends to the same number, δ, for maps with quite different formulas. A linear map has no such cascade.

**Illustrates:** universality: the period-doubling constant belongs to a class of nonlinear maps, those with a single quadratic maximum, and not to any one formula. Feigenbaum gave δ = 4.669201609... for this class ([Feigenbaum 1978](references.md#feigenbaum1978)). Used on [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md), [Function or substrate](../consciousness/function-or-substrate.md) and [Patterns from beyond the physical](../beyond/platonic-ingression.md).

**Setup:** the logistic map, x → r x (1 − x), and the sine map, x → r sin(π x), each followed through ten doublings, with every doubling point found by Newton's method and tested by following the orbit. The linear map x → r x is scanned for r from −3 to 3 in steps of 0.01, from three starting values. Here δ is given to seven figures, because the point is the agreement.

| Quantity | Value | Key |
|:--|--:|:--|
| Logistic map, ratio at the tenth doubling | 4.669201 | `logistic_delta_10` |
| Difference from the literature value 4.669202 | −5.6 × 10⁻⁷ | `logistic_delta_minus_literature` |
| Sine map, ratio at the tenth doubling | 4.669199 | `sine_delta_10` |
| Difference from the literature value | −2.3 × 10⁻⁶ | `sine_delta_minus_literature` |
| Difference between the two maps | 1.8 × 10⁻⁶ | `delta_10_logistic_minus_sine` |
| End of the cascade, logistic and sine | r = 3.570 and r = 0.8656 | `logistic_cascade_end`, `sine_cascade_end` |
| Linear map: values of r scanned | 601 | `linear_r_values_scanned` |
| Linear map: longest attracting cycle | period 1 | `linear_longest_attracting_cycle_period` |

The two maps double at quite different parameter values, as their cascade ends show, yet agree on δ to six figures. The linear map's orbits only shrink, grow, or, at r = 1 and r = −1, repeat with whatever size they started with.

![Two charts. Left: the long-run values of the logistic map against its parameter r from 2.8 to 3.7. One value below r = 3, then two, four and eight, the doublings crowding together until the cascade ends at r = 3.570, beyond which the values fill bands. Right: the ratio of successive gaps between doublings, for doubling numbers 2 to 10, in the logistic map and in a sine map. Both converge on Feigenbaum's constant, 4.6692.](../assets/figures/period-doubling.svg)
*The cascade in the logistic map, and the ratios of the table for both maps. The left panel is computed from the map itself by the figure script; the marked end of the cascade and the right panel are the model's numbers (toy model m08).*

**What it does not show:** why the ratio is universal, which is the job of the renormalization-group argument; anything about systems with more than one variable or in continuous time. Two maps, both with a quadratic maximum, are an illustration, not a proof.

<a id="m09"></a>

## m09: Unfolding a loop leaves behavior unchanged

A small network with a loop keeps track of whether it has seen an odd or even number of 1s in a stream of bits, the running parity. Unfolded into a loop-free network with one copy of the units for each time step, it gives identical outputs for every input sequence of the chosen length. A strictly linear network of either shape cannot compute parity at all.

**Illustrates:** the premise of the [unfolding argument](glossary.md#unfolding-argument) that for any recurrent system "there exist feedforward systems with the same input-output function" ([Doerig et al. 2019](references.md#doerig2019)), here as an exact case over a bounded time; and the inability of linear systems to compute parity. Used on [Function or substrate](../consciousness/function-or-substrate.md), [What each theory requires](../consciousness/theories.md) and [What kinetic, linear dynamics can and cannot do](../physics/kinetic-and-linear.md).

**Setup:** threshold units, each outputting 1 when its weighted input reaches a threshold: an input line, two hidden units and a state unit that feeds back. The [feedforward](glossary.md#feedforward) copy is built for 10 steps, and both run on all 1,024 sequences of 10 bits. The linear baseline is solved exactly for 4 bits, and 200 linear networks of both shapes with random weights are tried.

| Quantity | Value | Key |
|:--|--:|:--|
| Looped network | 4 nodes, 6 connections, one loop | `recurrent_nodes`, `recurrent_edges` |
| Unfolded network | 41 nodes, 60 connections, no loop | `unfolded_nodes`, `unfolded_edges` |
| Output bits compared | 10,240 | `output_bits_compared` |
| Mismatches between the two | 0 | `mismatches_recurrent_vs_unfolded` |
| Control: one connection cut in the unfolded network | 1,280 mismatches | `mismatches_with_one_connection_cut` |
| Best weighted-sum predictor of the parity of 4 bits | the constant 0.5, mean squared error 0.25 | `least_squares_coefficients`, `least_squares_mse` |
| Share of the parity's variance it explains | 0% | `parity_variance_explained` |
| 200 random linear networks: how many beat that bound | 0; smallest error 0.2597 | `linear_twins_below_least_squares_bound`, `linear_twins_smallest_mse` |

An error of 0.25 is what always guessing one half gives: the best linear predictor learns nothing from the input.

![Two network diagrams. Left, with a loop: an input bit x feeds two threshold units, h1 and h2, which feed a unit s that holds the running parity, and s feeds back to h1 and h2. It has 4 nodes and 6 connections. Right, unfolded over 10 steps with no loop: each step has its own copy of x, h1, h2 and s, and each copy of s feeds the next step's h1 and h2, carrying forward what the loop carried. It has 41 nodes and 60 connections, and gives the same outputs on all 1,024 input sequences of 10 bits.](../assets/figures/unfolding.svg)
*The two networks the model compares, drawn from its own lists of connections (toy model m09).*

**What it does not show:** whether consciousness depends on causal structure, which stays open; anything beyond the 10 steps built, since the unfolded copy needs three more units for each further step; real neurons, since the units are abstract 0 or 1 gates. The zero result is for bits that are 0 or 1 with equal odds. Nothing here limits dynamics that is linear on a larger space, such as a quantum state vector.

<a id="m10"></a>

## m10: Squeezed pairs have a classical model

A pair-creating energy, quadratic in positions and momenta, turns two empty modes into a two-mode squeezed state: the state of the founding laboratory entangled ensembles in their collective spin variables, and of each pair of opposite-momentum modes after cosmic inflation. Its entanglement grows without limit, yet classical points moved by the same linear equations reproduce every position and momentum statistic, and measuring those never violates a Bell inequality.

**Illustrates:** entanglement made by linear dynamics from [Gaussian states](glossary.md#gaussian-state) has an exact classical phase-space model as long as only Gaussian measurements (of positions, momenta and their combinations) are made, and so gives no Bell violation under them; also the two-mode squeezed state that inflation is predicted to leave ([Martin and Vennin 2016](references.md#martin2016)). Used on [When entanglement has a classical model](../physics/linear-equivalence.md) and [Entanglement from the beginning](../beyond/cosmic-entanglement.md).

**Setup:** the squeezing parameter r grows in proportion to time. The covariance matrix is computed exactly and cross-checked photon by photon. The Duan test sums two variances; every unentangled state gives at least 2 ([Duan et al. 2000](references.md#duan2000)). 200,000 classical points drawn from the vacuum's Wigner function are moved by the same linear map to r = 1. The Bell test records the sign of a rotated position-momentum combination on each side, with angles in steps of π/12.

| Quantity | Value | Key |
|:--|--:|:--|
| Logarithmic negativity at r = 1 (exactly 2r) | 2.000 | `log_negativity_r_1` |
| Duan sum at r = 1 (at least 2 if unentangled) | 0.2707 | `duan_sum_r_1` |
| Classical points: largest covariance error | 0.0074 | `ensemble_max_covariance_error` |
| Classical points: Duan sum | 0.2712 | `ensemble_duan_sum` |
| Classical points: CHSH value at r = 1 | 1.911 | `chsh_ensemble_r_1` |

For large r the entropy approaches 2r + 1 − 2 ln 2; at r = 100 that is 200 + 1 − 1.386 = 199.6 nats, the value in the table below.

![Two charts against the squeezing parameter r. Left: the entanglement entropy of a squeezed pair rises from 0 to 5.61 nats at r = 3, almost linearly, and is 199.6 nats at r = 100. Right: the largest CHSH value reachable with quadrature measurements is 1.448, 1.910, 1.998 and 2 minus 10⁻⁸ at r = 0.5, 1, 2 and 5, approaching the local bound of 2 from below, far from the quantum maximum of 2.83.](../assets/figures/squeezing-bell.svg)
*A linear, pair-creating Hamiltonian makes as much entanglement as you like, yet measured in position and momentum the pair never beats the bound that any classical, local model obeys, because an ordinary classical ensemble reproduces those statistics exactly (toy model m10; the right panel shows the four computed values, joined by straight lines).*

| r | Entanglement entropy (nats) | Largest CHSH, quadratures |
|--:|--:|--:|
| 0.5 | 0.6595 | 1.448 |
| 1 | 1.620 | 1.910 |
| 2 | 3.614 | 1.998 |
| 5 | 9.614 | 2 − 1.0 × 10⁻⁸ |
| 100 | 199.6 | not computed |

Local bound 2; quantum maximum 2√2 = 2.828. Values from `entropy_r_*` and `chsh_grid_max_r_*`.

**What it does not show:** non-Gaussian measurements, such as photon-number parity, under which the same state does violate Bell inequalities (not computed here); inflation itself, or loss and decoherence of the pairs. The classical points reproduce position and momentum statistics only.

<a id="m11"></a>

## m11: Monogamy dilutes pairwise entanglement

Entanglement is monogamous: what one qubit shares with a second limits what it can share with a third. When many qubits have interacted at random, each typically ends up strongly entangled with the rest taken together, while almost no pair keeps any entanglement of its own.

**Illustrates:** [monogamy of entanglement](glossary.md#monogamy-of-entanglement), proved for three qubits with squared concurrence by [Coffman et al. 2000](references.md#coffman2000), and the finding that "Above six qubits very few states have any pairwise entanglement" ([Kendon et al. 2002](references.md#kendon2002b)). Used on [Entanglement and entangled ensembles](../physics/entanglement.md), [Interactions create, kinetics carries, environments dilute](../physics/create-carry-dilute.md) and [Entanglement from the beginning](../beyond/cosmic-entanglement.md).

**Setup:** (a) two three-qubit states: GHZ, a superposition of all qubits 0 and all qubits 1, and W, one excitation shared three ways; the tangle measures one qubit's entanglement with the other two, from 0 (none) to 1 (maximal), and the monogamy inequality is tested on 200 random three-qubit states. (b) 20 random pure states each of 3, 4, 5, 6, 8 and 10 qubits; every pair is tested for entanglement exactly, and each qubit's entropy with the rest is compared with the exact average for random states, a formula Page conjectured and others later proved ([Page 1993](references.md#page1993)). (c) Eight qubits start unentangled and receive 12 layers of random two-qubit operations between neighbors.

| Quantity | Value | Key |
|:--|--:|:--|
| GHZ: pairwise concurrence, tangle with the rest | 0, 1.000 | `ghz_C_AB`, `ghz_tangle_A_rest` |
| W: pairwise concurrence, tangle with the rest | 0.6667, 0.8889 | `w_C_AB`, `w_tangle_A_rest` |
| Monogamy inequality on 200 random states | holds in all, smallest margin 0.0105 | `monogamy_min_slack` |
| Entangled pairs, random states of 3, 4, 5 qubits | 100%, 77.5%, 18.0% | `random_N3_entangled_fraction` and similar |
| Entangled pairs, random states of 6, 8, 10 qubits | 0.67%, 0%, 0% | `random_N6_entangled_fraction` and similar |
| One qubit with the rest, 10 qubits (nats) | 0.6918, against Page's 0.6917 and the maximum ln 2 = 0.6931 | `random_N10_mean_entropy`, `random_N10_page` |

The 0.67% for six qubits is 2 entangled pairs among 300 tested (20 states × 15 pairs).

![Two line charts against circuit layer, 1 to 12, for 8 qubits. Left: the number of qubit pairs entangled with each other rises to 7 of 28 after layer 2, then falls to zero from layer 7 on. Right: the mean entanglement of one qubit with the other seven rises from 0.488 to 0.681 nats, close to the maximum ln 2 = 0.693.](../assets/figures/dilution.svg)
*Random two-qubit interactions first entangle neighbors in pairs; as they continue, every qubit becomes almost maximally entangled with the rest while no two qubits stay entangled with each other (toy model m11).*

| Layer | Entangled pairs (of 28) | One qubit with the rest (nats) |
|--:|--:|--:|
| 1 | 4 | 0.4879 |
| 2 | 7 | 0.5714 |
| 3 | 5 | 0.5917 |
| 4 | 3 | 0.6478 |
| 5 | 1 | 0.6556 |
| 6 | 1 | 0.6486 |
| 7 | 0 | 0.6518 |
| 8 | 0 | 0.6614 |
| 9 | 0 | 0.6632 |
| 10 | 0 | 0.6698 |
| 11 | 0 | 0.6779 |
| 12 | 0 | 0.6806 |

Maximum for one qubit: ln 2 = 0.6931. Average for a random 8-qubit state (Page): 0.6873. Values from `series.circuit_entangled_pairs`, `series.circuit_mean_entropy` and `circuit_page_value`.

![Two charts against the number of qubits, 3 to 10. Left: the share of qubit pairs entangled with each other falls from 100 percent for 3 qubits to 77.5 percent for 4, 18 percent for 5, under 1 percent for 6 and none for 8 and 10. Right: the mean entanglement of one qubit with all the rest rises from 0.504 to 0.692 nats, approaching the maximum ln 2 = 0.693.](../assets/figures/monogamy-random.svg)
*Part (b) of the model: random states of growing size. Pairwise entanglement disappears while each qubit's entanglement with the rest approaches its maximum (toy model m11).*

**What it does not show:** the actual state of the universe or of any physical system, since random states and circuits only stand in for many parts that have interacted; anything beyond qubits and pure overall states; how useful the overall entanglement is.

<a id="m12"></a>

## m12: Thermal nuclear spins are not entangled

At body temperature and 3 T, the nuclear spins that MRI detects are aligned with the field by about ten parts per million, and two that do not interact are in an unentangled product state. A two-spin state mixed with noise is entangled only when the weight of the [singlet state](glossary.md#singlet-state), the maximally entangled two-spin state, exceeds one half. Heat cannot get there; hydrogen converted to its para form when cold can, and stays there when warmed while the para fraction lasts.

**Illustrates:** thermal nuclear spins at body temperature are not entangled, while pairs prepared from a cold or chemically ordered source can be. Written with ε as the singlet's weight over a fully mixed background, the threshold is ε above 1/3, the value [Braunstein et al. 1999](references.md#braunstein1999) give for the two-qubit Werner state. Used on [MRI, PET and nuclear spins](../evidence/imaging.md) and [Decoherence and ephemerality](../physics/ephemerality.md).

**Setup:** SI units. Thermal polarization, the net excess of spins aligned with the field, is computed at 310 K for hydrogen, phosphorus-31 and xenon-129 nuclei. Two uncoupled protons in equilibrium at 3 T and 310 K are tested for entanglement. The equilibrium para (singlet) fraction of hydrogen gas is computed from rigid-rotor energy levels.

| Quantity | Value | Key |
|:--|--:|:--|
| Proton polarization at 3 T | 9.887 × 10⁻⁶ | `polarization_1H_3T` |
| Proton polarization at 7 T | 2.307 × 10⁻⁵ | `polarization_1H_7T` |
| Proton polarization in an Earth-strength field of 50 µT | 1.648 × 10⁻¹⁰ | `polarization_1H_50uT` |
| Phosphorus-31 and xenon-129 polarization at 3 T | 4.002 × 10⁻⁶ and 2.735 × 10⁻⁶ | `polarization_31P_3T`, `polarization_129Xe_3T` |
| Two thermal protons at 3 T: singlet fraction | 1/4 minus 2.4 × 10⁻¹¹ | `thermal_singlet_deficit_from_quarter` |
| Singlet fraction needed for entanglement | above 1/2 | `werner_threshold_f` |

Two uncoupled spins in equilibrium never have a singlet fraction above 1/4, at any field or temperature.

![Line chart of the equilibrium para fraction of hydrogen against temperature from 10 to 400 kelvin. It falls from almost 1 at low temperature through the entanglement threshold of one half near 80 K to 0.25 at high temperature. Marked: 0.999 at 20 K, 0.521 at 77 K, 0.251 at 300 K.](../assets/figures/parahydrogen.svg)
*The two proton spins of a hydrogen molecule are entangled only when the singlet (para) fraction exceeds one half, if the three triplet (ortho) states are equally populated. Equilibrium reaches that only below about 80 K, but hydrogen made cold keeps its para fraction for days or longer without a catalyst, so, on this site's reading, it stays entangled when warmed (toy model m12, rigid-rotor levels).*

| Temperature (K) | Equilibrium para fraction | Entangled |
|--:|--:|:--|
| 20 | 0.9986 | yes |
| 50 | 0.7870 | yes |
| 77 | 0.5209 | yes, barely |
| 150 | 0.2899 | no |
| 300 | 0.2508 | no |

Crosses one half at 79.99 K. Values from `para_fraction_*K` and `para_half_temperature_K`. The rigid-rotor levels are an approximation that makes the 77 K value slightly high.

**What it does not show:** relaxation, para-ortho conversion or any spin dynamics; whether the two protons inside one hydrogen molecule are usefully entangled (the entanglement becomes accessible once the pair is transferred to a molecule that breaks their symmetry); that such pairs exist in brains. Nor does it show that long-lived singlet order made by thermal preparation is entanglement; the [imaging page](../evidence/imaging.md) explains why it is not.

---

Previous: [Methodology](methodology.md) · Next: [Objections and replies](objections.md)
