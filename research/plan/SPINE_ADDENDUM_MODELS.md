# Addendum to the spine: toy model results and figures

Read this with `SPINE_ADDENDUM.md`. Section C gives the headline numbers of each toy model; quote only these, or numbers you get by running the model yourself. Section D lists the figures you may embed.

Every number in section C comes from the model's own output: run `python3 models/<file> --json` from the repository root and look up the key given in brackets under `results` (or `series` where stated). All twelve models pass their self-checks (240 checks). Entropies are in nats (natural logarithms). Cite a model as `[toy model m05](../appendix/toy-models.md#m05)`.

## C. Toy model results

### m01

- **File:** `models/m01_free_particles.py`
- **Illustrates:** T1 (one-body evolution leaves entanglement unchanged), and T7 (a classical ensemble tracks the linear dynamics exactly).
- **Headline numbers:**
  - Position width of a free particle grows from 0.7071 to 14.16 between t = 0 and t = 20, yet the entanglement between the two particles stays at zero: largest value 3.2 × 10⁻¹⁴ nats in free flight and 8.2 × 10⁻¹⁵ nats in separate traps, which is rounding (`width_free_initial`, `width_free_final`, `max_entropy_free`, `max_entropy_traps`).
  - With a linear (spring-like) coupling the entanglement entropy rises to 0.2782 nats, first at t = 1.510 (`max_entropy_coupled`, `closed_form_peak_entropy_coupled`, `closed_form_peak_time_coupled`).
  - The coupled pair returns to a product state at t = 4.967 and repeats with that period; its time-averaged entanglement is 0.1901 nats (`closed_form_revival_time_coupled`, `time_averaged_entropy_coupled`).
  - Peak logarithmic negativity 0.5493, which is (1/2) ln 3 (`max_log_negativity_coupled`).
  - 100,000 classical phase-space points moved by the same linear map reproduce the quantum covariance matrix to within 0.0040, about 1.1 standard errors (`monte_carlo_max_abs_error`, `monte_carlo_max_error_in_standard_errors`).
- **Does not show:** anything about identical particles, mode entanglement, non-Gaussian states or noise; the classical ensemble reproduces only position and momentum statistics, and only covariances are tested.

### m02

- **File:** `models/m02_beam_splitter.py`
- **Illustrates:** T5 (a beam splitter cannot entangle classical light; it turns nonclassicality into entanglement).
- **Headline numbers** (Rényi-2 entanglement entropy of the two output modes):
  - Coherent-state (classical) inputs: at most 1.1 × 10⁻¹⁵ nats, zero to rounding (`max_abs_renyi2_classical_inputs`).
  - One photon in one input and vacuum in the other: 0.6931 nats, which is ln 2 (`renyi2_ii_fock_1_0`).
  - One photon in each input: 0.6931 nats, and the probability of one photon leaving each output is exactly 0, the Hong-Ou-Mandel effect (`renyi2_iii_fock_1_1`, `prob_iii_1_1`).
  - Two photons in one input: 0.9808 nats, which is −ln(3/8) (`renyi2_iv_fock_2_0`).
  - Squeezed vacuum with r = 1 in one input: 0.4338 nats, which is ln cosh 1 (`renyi2_v_squeezed_vacuum`); across r = 0 to 1 the result matches ln cosh r to 2 × 10⁻¹³, while coherent inputs of the same brightness stay at zero (`sweep_max_abs_renyi2_minus_ln_cosh_r`, `sweep_max_abs_renyi2_coherent`).
- **Does not show:** mixed classical light such as thermal light (covered by the argument, not computed), lossy or unbalanced couplers, or how the entanglement would be detected; nonclassical input is necessary, not sufficient (two equally squeezed inputs stay a product, stated but not computed).

### m03

- **File:** `models/m03_local_vs_interacting.py`
- **Illustrates:** T1 (local unitaries leave entanglement exactly unchanged) and T9 (shared randomness gives correlation without entanglement).
- **Headline numbers:**
  - Under 200 random local unitaries a maximally entangled state keeps concurrence 1 to within 1.5 × 10⁻¹⁴, and a product state keeps 0 to within 1.1 × 10⁻¹⁵, while the overlap with the starting state falls as low as 3.4 × 10⁻⁷ (`local_bell_concurrence_max_drift`, `local_product_concurrence_max_drift`, `local_bell_overlap_min`).
  - An interaction J σz⊗σz takes a product state to concurrence 1.000 and entanglement entropy 0.6931 nats (ln 2) at t = 0.7854 (π/4) (`coupled_concurrence_max`, `coupled_entropy_max_nats`, `coupled_first_max_time`).
  - Control: a local field of the same strength gives concurrence at most 7.7 × 10⁻¹⁵ (`local_field_concurrence_max`).
  - Three tiers (product, classically correlated, entangled): mutual information 0, 0.6931 and 1.386 nats; concurrence 0, 0 and 1.000; largest CHSH value 2, 2 and 2.828 (`tier_*_mutual_information_nats`, `tier_*_concurrence`, `tier_*_chsh_max`).
- **Does not show:** a proof of the theorem that local operations and classical communication cannot create entanglement (200 sampled unitaries are a test, not a proof); local noise or measurement; anything beyond two qubits. A CHSH value of 2 or less does not exclude entanglement.

### m04

- **File:** `models/m04_free_fermion_quench.py`
- **Illustrates:** T6 (in free quantum systems entanglement between regions spreads ballistically).
- **Headline numbers** (ring of 96 sites, hopping only, 16-site block, Rényi-2 entropy):
  - Entropy grows from 0 at a fitted rate of 1.763 nats per unit time, against 1.765 (8 ln 2 / π) predicted by freely moving pairs (`growth_rate_fitted`, `growth_rate_quasiparticle`).
  - The linear phase ends near t = 4 (block length / 4J), after which growth slows to 0.1408 nats per unit time (`linear_regime_ends_at_t`, `growth_rate_late`).
  - At t = 12 the entropy is 9.746 nats, 87.9% of the largest possible value 11.09 (16 ln 2); the pair prediction gives 9.902 (`entropy_at_t_max`, `fraction_of_bound_at_t_max`, `entropy_bound`, `entropy_quasiparticle_at_t_max`).
  - The pair prediction is at most 7.9% off, at t = 1 (`max_relative_deviation`, `max_relative_deviation_time`).
  - Without hopping the entropy stays exactly 0 (`max_entropy_without_hopping`).
- **Does not show:** entanglement between distinguishable particles (the state stays a single Slater determinant; this is entanglement between regions); full saturation (the finite ring turns the entropy down near t = 20); any entropy other than Rényi-2.

### m05

- **File:** `models/m05_ephemeral_entanglement.py`
- **Illustrates:** T14 (entanglement can vanish at a finite time while local coherence decays smoothly).
- **Headline numbers** (times in units of the one-qubit decay time):
  - Pure dephasing of a Bell state: concurrence exp(−2gt), 0.1353 at gt = 1 and 4.2 × 10⁻¹⁸ at gt = 20, small but never exactly zero (`dephasing_concurrence_at_gt_1`, `dephasing_concurrence_at_gt_20`).
  - Energy loss, starting state a = 1: entanglement reaches exactly zero at Gt = 0.5348, when each qubit's own coherence is still 0.7654 of its starting value (`death_Gt_formula_a_1`, `one_qubit_coherence_at_death_a_1`).
  - Starting state a = 0.5: zero at Gt = 1.038, own coherence then 0.5952; a = 0.75: zero at Gt = 0.6194 (`death_Gt_formula_a_0.5`, `one_qubit_coherence_at_death_a_0.5`, `death_Gt_formula_a_0.75`).
  - States with a = 1/3 or less never reach zero (concurrence 1.3 × 10⁻¹⁸ at Gt = 20 for a = 1/3) (`concurrence_at_Gt_20_a_1_over_3`).
  - Re-prepared every 2 death times, the a = 1 pair is entangled 50% of the time with mean concurrence 0.0921; every 20 death times, 5% of the time with mean 0.00921 (`duty_cycle_at_T_2_td`, `mean_concurrence_at_T_2_td`, `duty_cycle_at_T_20_td`, `mean_concurrence_at_T_20_td`).
- **Does not show:** any mechanism of regeneration (re-preparation is assumed ideal and instantaneous); thermal, correlated or non-Markovian noise; more than two qubits; how fast entanglement is lost in any real system (the rates are set to 1).

### m06

- **File:** `models/m06_linear_limits.py`
- **Illustrates:** T2 (linear systems gain nothing from depth, cannot compute XOR, and cannot hold multiple attractors or a self-sustained rhythm).
- **Headline numbers:**
  - Twelve linear layers (192 weights) equal one 4 × 4 matrix (16 numbers) to within 4.7 × 10⁻¹⁵; adding one ReLU to one unit makes the network differ from every single matrix by 0.6628 (relative), with additivity defect 0.3127 (`depth_linear_vs_single_matrix`, `depth_weights_in_layers`, `depth_numbers_in_single_matrix`, `depth_relu_vs_single_matrix`, `depth_relu_additivity_defect`).
  - The best affine fit to XOR is the constant 1/2, mean squared error 0.25; the best of 4913 threshold units gets 3 of 4 inputs right; threshold units realize 14 of the 16 two-input truth tables, all but XOR and XNOR (`xor_fit_bias`, `xor_fit_mean_squared_error`, `threshold_units_searched`, `xor_best_threshold_accuracy`, `truth_tables_realised`).
  - Memory: the linear system with loss keeps 2.1 × 10⁻⁹ of its start at t = 20 and ends in 1 state; adding one cubic term gives 2 end states, −1 and +1 (`memory_linear_loss_shrink_factor`, `memory_end_states_linear_loss`, `memory_end_states_bistable`).
  - Rhythm: the van der Pol oscillator reaches amplitude 2.009 from starts 40 times apart (the two agree to 2 × 10⁻¹³); every linear oscillator keeps the 40:1 ratio of its starts (`vdp_limit_cycle_amplitude`, `vdp_amplitude_difference_between_starts`, `rhythm_final_amplitude_ratio`).
- **Does not show:** proofs (these are illustrations of theorems); that brains are nonlinear, or that nonlinearity is sufficient for anything further. A linear map on a one-hot code can realize any truth table, so nothing here limits quantum dynamics, which is linear in the state vector.

### m07

- **File:** `models/m07_chsh.py`
- **Illustrates:** T10 (no local hidden-variable model reproduces entangled correlations).
- **Headline numbers** (CHSH combination S):
  - All 16 deterministic local strategies give S = +2 or −2; 10,000 random mixtures of them never exceed 2.000 (`deterministic_max_abs_S`, `mixtures_max_abs_S`).
  - A mechanical local model (shared random vector) reaches 2.000 at best over the full angle grid (`shared_vector_grid_max_abs_S`).
  - The singlet reaches 2.828 (2√2), the quantum maximum, with no signaling (1.1 × 10⁻¹⁶) (`singlet_grid_max_abs_S`, `singlet_signalling`).
  - The same state with its coherence removed gives 1.414 at the standard settings and 2.000 at best (`dephased_singlet_reference_S`, `dephased_singlet_grid_max_abs_S`).
  - A Popescu-Rohrlich box reaches 4 without signaling; a rule that tells one side the other's setting also reaches 4 but signals (`pr_box_S`, `pr_box_signalling`, `communicating_rule_signalling`).
- **Does not show:** any experiment or its loopholes; settings outside one plane or off the grid of step π/16. A CHSH value of 2 or less in size does not show that a state is separable.

### m08

- **File:** `models/m08_feigenbaum.py`
- **Illustrates:** T21 (period-doubling constants are universal across nonlinear maps; linear maps have no cascade).
- **Headline numbers** (δ is quoted to seven figures because the point is the agreement):
  - Logistic map, tenth doubling: δ = 4.669201, against the literature value 4.669202 (difference −5.6 × 10⁻⁷) (`logistic_delta_10`, `logistic_delta_minus_literature`).
  - Sine map, tenth doubling: δ = 4.669199 (difference −2.3 × 10⁻⁶), although its doublings happen at quite different parameter values (`sine_delta_10`, `sine_delta_minus_literature`).
  - The two maps agree to 1.8 × 10⁻⁶ (`delta_10_logistic_minus_sine`).
  - The cascades end at r = 3.570 (logistic) and r = 0.8656 (sine) (`logistic_cascade_end`, `sine_cascade_end`).
  - The linear map x → r x, scanned over 601 values of r, has no attracting cycle longer than period 1 (`linear_r_values_scanned`, `linear_longest_attracting_cycle_period`).
- **Does not show:** why the ratio is universal (that is the renormalization-group argument); anything about systems with more than one variable or continuous time. Two maps, both with a quadratic maximum, are an illustration, not a proof.

### m09

- **File:** `models/m09_unfolding.py`
- **Illustrates:** T22 (a recurrent network can be unfolded into a loop-free one with identical behavior), and the linear part of T2.
- **Headline numbers:**
  - For T = 10 steps, the recurrent network (4 nodes, 6 connections, one loop) and its unfolded copy (41 nodes, 60 connections, no loop) agree on all 1024 input sequences, 10,240 output bits, with 0 mismatches (`unfolded_nodes`, `unfolded_edges`, `sequences_compared`, `output_bits_compared`, `mismatches_recurrent_vs_unfolded`).
  - Control: cutting one connection in the unfolded network gives 1280 mismatches (`mismatches_with_one_connection_cut`).
  - The best affine predictor of the parity of 4 fair bits is the constant 0.5, mean squared error 0.25, which equals the parity's variance: 0% explained (`least_squares_coefficients`, `least_squares_mse`, `parity_variance_explained`).
  - 200 linear networks of either shape with random weights: none beats that bound; their smallest error is 0.2597 (`linear_twins_below_least_squares_bound`, `linear_twins_smallest_mse`).
- **Does not show:** whether consciousness depends on causal structure, which stays open; anything beyond T steps (the unfolded copy needs three more units per step); real neurons (the units are abstract 0/1 gates). It puts no limit on dynamics that is linear on a larger space, such as a quantum state vector.

### m10

- **File:** `models/m10_squeezed_pairs.py`
- **Illustrates:** T7 (quadratic Hamiltonians have an exact classical phase-space model; Gaussian states do not violate Bell inequalities under Gaussian measurements) and T20 (the two-mode squeezed state of inflation is entangled yet behaves as a classical ensemble).
- **Headline numbers** (r is the squeezing parameter):
  - Entanglement entropy 0.6595, 1.620 and 3.614 nats at r = 0.5, 1 and 2, and 199.6 nats at r = 100: it grows without limit, like 2r + 1 − 2 ln 2 (`entropy_r_0.5`, `entropy_r_1`, `entropy_r_2`, `entropy_r_100`).
  - Logarithmic negativity exactly 2r (2.000 at r = 1) (`log_negativity_r_1`).
  - EPR variance sum (Duan criterion) 0.2707 at r = 1, against 2 for any separable state (`duan_sum_r_1`).
  - 200,000 classical phase-space points moved by the same linear map reproduce the covariance matrix to 0.0074 and give a Duan sum of 0.2712 (`ensemble_max_covariance_error`, `ensemble_duan_sum`).
  - Largest CHSH value with sign-binned quadrature measurements: 1.448, 1.910, 1.998 and 2 − 1.0 × 10⁻⁸ at r = 0.5, 1, 2 and 5; the classical ensemble gives 1.911 at r = 1 (`chsh_grid_max_r_*`, `chsh_deficit_r_5`, `chsh_ensemble_r_1`).
- **Does not show:** non-Gaussian measurements, under which the same state does violate Bell inequalities (photon-number parity, for instance; not computed); inflation itself, loss or decoherence of the pairs. The classical ensemble reproduces quadrature statistics only.

### m11

- **File:** `models/m11_monogamy_dilution.py`
- **Illustrates:** T12 (entanglement is monogamous; after wide interaction each part is entangled with the rest but pairs are not entangled with each other).
- **Headline numbers:**
  - GHZ state of three qubits: pairwise concurrence 0, one-qubit-versus-rest tangle 1.000. W state: pairwise concurrence 0.6667, tangle 0.8889, no residual three-way tangle (`ghz_C_AB`, `ghz_tangle_A_rest`, `w_C_AB`, `w_tangle_A_rest`, `w_residual_tangle`).
  - Random pure states: the fraction of qubit pairs that are entangled with each other falls from 100% (3 qubits) to 77.5% (4), 18.0% (5), 0.67% (6) and 0% (8 and 10) (`random_N*_entangled_fraction`).
  - Meanwhile each qubit's entanglement with the rest rises to 0.6918 nats for 10 qubits, against Page's exact average 0.6917 and the maximum ln 2 = 0.6931 (`random_N10_mean_entropy`, `random_N10_page`).
  - Circuit of 8 qubits from a product state: 4 entangled pairs after layer 1, a peak of 7 of 28 after layer 2, none from layer 7 on; mean one-qubit entanglement rises from 0.4879 to 0.6806 nats after 12 layers (`circuit_entangled_pairs_after_layer_1`, `circuit_peak_entangled_pairs`, `circuit_peak_layer`, `circuit_entangled_pairs_after_last_layer`, `circuit_mean_entropy_after_layer_1`, `circuit_mean_entropy_after_last_layer`; layer by layer in `series.circuit_entangled_pairs`).
  - The monogamy inequality holds in all 200 random three-qubit states, with smallest margin 0.0105 (`monogamy_min_slack`).
- **Does not show:** the actual state of the universe or of any physical system (random states and circuits stand in for "many subsystems that have interacted"); anything beyond qubits and pure global states; how useful the global entanglement is.

### m12

- **File:** `models/m12_spin_ensembles.py`
- **Illustrates:** T19 as corrected in `SPINE_ADDENDUM.md` item 27 (thermal nuclear spins at body temperature are not entangled; cold-prepared singlets can be, and stay so when warm while the para fraction lasts).
- **Headline numbers:**
  - Thermal polarization of protons at 310 K: 9.887 × 10⁻⁶ at 3 T, 2.307 × 10⁻⁵ at 7 T, 1.648 × 10⁻¹⁰ in the Earth-strength field of 50 µT (`polarization_1H_3T`, `polarization_1H_7T`, `polarization_1H_50uT`).
  - Two uncoupled protons in thermal equilibrium at 3 T and 310 K: singlet fraction 1/4 minus 2.4 × 10⁻¹¹, never above 1/4 at any field or temperature, against the entanglement threshold of 1/2 (`thermal_singlet_deficit_from_quarter`, `werner_threshold_f`).
  - A singlet mixed with white noise is entangled exactly when its singlet fraction exceeds 1/2 (`werner_threshold_f`, `werner_threshold_eps` = 1/3 in the other common form).
  - Equilibrium para (singlet) fraction of hydrogen: 0.9986 at 20 K, 0.5209 at 77 K, 0.2508 at 300 K; it crosses 1/2 at 79.99 K (`para_fraction_20K`, `para_fraction_77K`, `para_fraction_300K`, `para_half_temperature_K`).
- **Does not show:** relaxation, ortho-para conversion kinetics or any spin dynamics; whether the two protons inside one H₂ molecule are usefully entangled; that such pairs exist in brains. The rigid-rotor levels make the 77 K figure slightly high: the model's docstring gives 0.506 at 77 K and a crossing near 77.8 K with measured H₂ levels, which the script does not compute, so do not quote those two as model output.

## D. Figures available

Embed each figure as `![<alt text>](../assets/figures/<file>.svg)` followed by its caption in italics on the next line, then the table directly under it. The paths below are relative to `docs/`; from a page in a subfolder of `docs/` the link starts with `../`. All seven are drawn by `python3 tools/make_figures.py` from the models' output.

### kinetic-vs-coupled

- **File:** `assets/figures/kinetic-vs-coupled.svg`
- **Page:** `physics/create-carry-dilute.md`
- **Alt text:** Two line charts. Left: the position width of a free particle grows from 0.7 to 14.2. Right: the entanglement between two particles stays at zero under free flight and separate traps, and oscillates between 0 and 0.278 nats under a linear coupling.
- **Caption:** Motion alone, however much the wave packets spread, leaves two particles unentangled; a coupling between them entangles them, and because the coupling is linear a classical ensemble follows the same covariances exactly (toy model m01).

| Quantity | Value | Model key |
|:--|--:|:--|
| Width of particle 1 at t = 0 | 0.7071 | `width_free_initial` |
| Width of particle 1 at t = 20 | 14.16 | `width_free_final` |
| Largest entanglement, free flight (nats) | 0 (3.2 × 10⁻¹⁴, rounding) | `max_entropy_free` |
| Largest entanglement, separate traps (nats) | 0 (8.2 × 10⁻¹⁵, rounding) | `max_entropy_traps` |
| Largest entanglement, linear coupling (nats) | 0.2782, first at t = 1.510 | `max_entropy_coupled` |
| Coupled pair is a product state again at | t = 4.967, then periodically | `closed_form_revival_time_coupled` |

### free-fermion-growth

- **File:** `assets/figures/free-fermion-growth.svg`
- **Page:** `physics/create-carry-dilute.md`
- **Alt text:** Line chart. The entanglement entropy of a 16-site block of free fermions rises from 0 almost linearly, then bends over and reaches 9.75 nats at time 12. A prediction from freely moving entangled pairs tracks it closely and reaches 9.90. The maximum possible is 11.09.
- **Caption:** With hopping alone and no interaction, entanglement between a region and the rest grows at a steady rate and then levels off, as if carried by pairs of particles flying apart (toy model m04; Rényi-2 entropy in nats, time in units of 1/J).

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

### sudden-death

- **File:** `assets/figures/sudden-death.svg`
- **Page:** `physics/ephemerality.md`
- **Alt text:** Line chart of entanglement (concurrence) against time for four starting states labeled by a parameter a. For a = 0 and a = 1/3 it decays smoothly and never reaches zero. For a = 0.5 it reaches exactly zero at time 1.04, and for a = 1 at time 0.53, while each qubit's own coherence is still decaying smoothly.
- **Caption:** Two qubits that each lose energy to their own surroundings: for some starting states the entanglement does not just fade but ends at a finite time, while each qubit on its own still has most of its coherence (toy model m05; time in units of the one-qubit decay time).

| Starting state | Concurrence at start | Reaches zero at | Own coherence then |
|:--|--:|--:|--:|
| a = 0 | 0.6667 | never | not applicable |
| a = 1/3 | 0.3524 | never | not applicable |
| a = 0.5 | 0.3333 | 1.038 | 0.5952 |
| a = 1 | 0.6667 | 0.5348 | 0.7654 |

Values from `series.decay_concurrence_a_*` (first point) and `death_Gt_formula_a_*`, `one_qubit_coherence_at_death_a_*`.

### timescales

- **File:** `assets/figures/timescales.svg`
- **Page:** `physics/ephemerality.md`; may also be embedded in `synthesis/ephemeral-sentience.md`.
- **Alt text:** Range chart on a logarithmic time axis from 10⁻²¹ seconds to 10⁶ seconds, in four groups: calculated decoherence times of charge superpositions in the brain (10⁻²⁰ to 10⁻⁴ s); measured lifetimes in warm matter and laboratory ensembles (60 femtoseconds to 300 minutes); lifetimes proposed by quantum theories of mind (25 milliseconds to about a day); and timescales of the brain and of experience (0.1 milliseconds to 3 seconds).
- **Caption:** "Short-lived" depends on what carries the quantum order: published lifetimes near body temperature span more than twenty orders of magnitude. Spin relaxation times and nuclear singlet order are lifetimes of spin order, not of entanglement; hydrogen's para fraction is entangled spin order only while it stays above one half. Calculated and proposed values are labeled as such.

| Group | Item | Value | Basis | Source key |
|:--|:--|:--|:--|:--|
| Brain, calculated | Neuron firing state, superposed ions (Tegmark) | 10⁻²⁰ to 10⁻¹⁹ s | calculated | tegmark2000 |
| Brain, calculated | Microtubule kink of about 1,000 charges (Tegmark) | 10⁻¹³ s | calculated | tegmark2000 |
| Brain, calculated | Microtubule with Orch OR inputs (Hagan et al.) | 10⁻⁵ to 10⁻⁴ s | calculated, by proponents | hagan2002 |
| Warm matter | Photosynthetic protein (FMO), electronic coherence, 296 K | 60 fs | measured | duan2017 |
| Warm matter | Two diamonds sharing one phonon, 300 K: phonon coherence (entanglement verified 350 fs after creation) | 7 ps | measured | lee2011 |
| Warm matter | Cryptochrome radical pair, purified robin protein | about 100 ns | measured | xu2021 |
| Warm matter | Two cesium vapor cells of about 10¹² atoms, room temperature: entanglement | 0.5 ms (2001) to 0.04 s (2011) | measured | julsgaard2001, krauter2011 |
| Warm matter | Brain water protons at 3 T, T2 to T1: spin relaxation, not entanglement | 0.08 to 1.3 s | measured | wansapura1999 |
| Warm matter | Brain phosphorus-31 metabolites at 7 T, T1: spin relaxation, not entanglement | 1.1 to 6.8 s | measured | ren2015 |
| Warm matter | Nuclear singlet order of a carbon-13 pair in solution: spin order, not entanglement | 71 min (4250 s) | measured | stevanato2015 |
| Warm matter | Parahydrogen dissolved in water or diluted blood, 300 K: para-ortho conversion time | 10 to 300 min | measured | schmidt2019 |
| Proposed | Orch OR conscious event, collapse time (25 ms in 2014, 500 ms in 1996) | 25 to 500 ms | proposed | hameroff2014, hameroff1996b |
| Proposed | Phosphorus spins in a Posner molecule (Fisher's estimate) | about 10⁵ s, about a day | proposed | fisher2015 |
| Proposed | Entanglement between Posner molecules, upper bound under ideal conditions | 37 min | calculated | player2018 |
| Brain and experience | Neuron firing | 0.1 to 1 ms | measured, as cited by Tegmark | tegmark2000 |
| Brain and experience | Telling which of two stimuli came first | 20 to 50 ms | measured | herzog2016 |
| Brain and experience | Time for a stimulus to reach experience | 60 to 500 ms | measured | dainton2023 |
| Brain and experience | Specious present, published estimates (Strawson to Pöppel) | 0.3 to 3 s | proposed, estimates differ | dainton2023 |

Cite each row by its key; all are VERIFIED. Each row is also commented with its key in `tools/make_figures.py` (the `TIMESCALES` list).

### squeezing-bell

- **File:** `assets/figures/squeezing-bell.svg`
- **Page:** `physics/linear-equivalence.md`
- **Alt text:** Two charts against the squeezing parameter r. Left: the entanglement entropy of a squeezed pair rises from 0 to 5.61 nats at r = 3, almost linearly, and is 199.6 nats at r = 100. Right: the largest CHSH value reachable with quadrature measurements is 1.448, 1.910, 1.998 and 2 minus 10⁻⁸ at r = 0.5, 1, 2 and 5, approaching the local bound of 2 from below, far from the quantum maximum of 2.83.
- **Caption:** A linear, pair-creating Hamiltonian makes as much entanglement as you like, yet measured in position and momentum the pair never beats the bound that any classical, local model obeys, because an ordinary classical ensemble reproduces those statistics exactly (toy model m10; the right panel shows the four computed values, joined by straight lines).

| r | Entanglement entropy (nats) | Largest CHSH, quadratures |
|--:|--:|--:|
| 0.5 | 0.6595 | 1.448 |
| 1 | 1.620 | 1.910 |
| 2 | 3.614 | 1.998 |
| 5 | 9.614 | 2 − 1.0 × 10⁻⁸ |
| 100 | 199.6 | not computed |

Local bound 2; quantum maximum 2√2 = 2.828. Values from `entropy_r_*` and `chsh_grid_max_r_*`.

### dilution

- **File:** `assets/figures/dilution.svg`
- **Page:** `beyond/cosmic-entanglement.md`
- **Alt text:** Two line charts against circuit layer, 1 to 12, for 8 qubits. Left: the number of qubit pairs entangled with each other rises to 7 of 28 after layer 2, then falls to zero from layer 7 on. Right: the entanglement of one qubit with the rest rises from 0.488 to 0.681 nats, close to the maximum ln 2 = 0.693.
- **Caption:** Random two-qubit interactions first entangle neighbors in pairs; as they continue, every qubit becomes almost maximally entangled with the rest while no two qubits stay entangled with each other (toy model m11).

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

### parahydrogen

- **File:** `assets/figures/parahydrogen.svg`
- **Page:** `evidence/imaging.md`
- **Alt text:** Line chart of the equilibrium para fraction of hydrogen against temperature from 10 to 400 kelvin. It falls from almost 1 at low temperature through the entanglement threshold of one half near 80 K to 0.25 at high temperature. Marked: 0.999 at 20 K, 0.521 at 77 K, 0.251 at 300 K.
- **Caption:** The two proton spins of a hydrogen molecule are entangled only when the singlet (para) fraction exceeds one half. Equilibrium reaches that only below about 80 K, but hydrogen made cold keeps its para fraction for days or longer without a catalyst, so it stays entangled when warmed (toy model m12, rigid-rotor levels).

| Temperature (K) | Equilibrium para fraction | Entangled |
|--:|--:|:--|
| 20 | 0.9986 | yes |
| 50 | 0.7870 | yes |
| 77 | 0.5209 | yes, barely |
| 150 | 0.2899 | no |
| 300 | 0.2508 | no |

Crosses one half at 79.99 K. Values from `para_fraction_*K` and `para_half_temperature_K`. With measured rather than rigid-rotor levels the 77 K value is lower (the model's docstring gives 0.506); that figure is not model output.
