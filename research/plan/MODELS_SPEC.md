# Toy models: shared conventions and per-model specifications

## What these are for

A public research write-up examines whether purely kinetic, linear-only physical dynamics can give rise to consciousness in the way quantum entanglement alone might. Its physics claims are theorem-level statements from the literature. These toy models make each claim concrete, so that a reader can run one short script and see the number. They are illustrations and checks, not new science, and each script must say plainly what it does not show.

The scripts live in `<repo>/models/`. Each agent writes exactly one file there and nothing else in the repository.

## Shared conventions (every model)

- **Python 3.9 or later, standard library only.** No numpy, no scipy, no network, no file writes. Use `math`, `cmath`, `random` (always seeded), `json`, `argparse`, `itertools`, `sys`. Avoid syntax newer than Python 3.9.
- **Deterministic.** Fixed seeds. Two runs give identical output.
- **Fast.** Under 30 seconds on a laptop in pure Python. Say so if you had to shrink a parameter to get there.
- **Command line.** `python3 models/<file>.py` prints a human-readable report. `python3 models/<file>.py --json` prints one JSON object and nothing else. Exit code 0 only if every self-check passes; otherwise exit code 1.
- **Report layout** (plain text): a title line; one paragraph saying what claim is illustrated; a parameters block; one or more fixed-width result tables; a "Checks" block listing each check as PASS or FAIL with the numbers compared; a "What this does not show" block of two to four lines.
- **JSON layout**: `{"model": "m01", "title": ..., "claim": ..., "params": {...}, "results": {...}, "series": {...}, "checks": [{"name": ..., "passed": true, "detail": ...}], "all_passed": true}`. Put arrays suitable for plotting under `series` (for example `{"t": [...], "entropy_coupled": [...]}`), and headline scalars under `results`.
- **Module docstring** at the top: the claim, the model definition with units and conventions, what is exact and what is approximate, and the limitations.
- **Code quality.** Small functions, plain names, comments only where the physics is not obvious from the code. No cleverness. Every formula that comes from the specification should be recognisable in the code.
- **Self-checks must be real.** Each check compares a computed number with an independent expectation (an analytic value, a conservation law, a second method). Never loosen a tolerance to make a check pass. If a result disagrees with this specification, work out which is wrong and say so in your return value; the specification was derived by hand and may contain mistakes.
- Units: natural units with hbar = 1 unless stated. Entropies in nats.

## Reviewer instructions (independent review stage)

You did not write the script you are reviewing. Assume it contains a physics error or a check that cannot fail.

1. Read this file's shared conventions and the model's section. Derive the expected results yourself on paper before reading the code.
2. Read the code line by line against the physics. Look for: wrong factors of 2 or of hbar, basis-ordering mistakes, wrong sign conventions, a check that compares a quantity with itself, tolerances chosen to pass, truncation errors not controlled, results that match the specification only because the specification's formula was pasted in.
3. Run it both ways (`report` and `--json`). Confirm the exit code, that the JSON parses, and the runtime.
4. Mutation-test the checks: temporarily break the physics in two different ways (for example flip a sign, drop a factor) and confirm a check fails each time. Restore the file afterwards.
5. Cross-validate at least two headline numbers by an independent calculation of your own (a few lines of throwaway Python run with `python3 -c`, or by hand).
6. Fix every problem you find in the script itself, keeping the conventions. If the specification is wrong, fix the script to be right and report the specification error.
7. Leave the file passing, deterministic and within the time limit. Return the structured summary.

---

## m01 — `m01_free_particles.py` — Kinetic-only evolution never entangles; linear coupling entangles, and a classical ensemble tracks it exactly

**Claim illustrated.** For two distinguishable particles, a Hamiltonian that is a sum of one-body terms (kinetic energy, plus separate potentials) never changes the entanglement between them. A bilinear (linear) coupling creates Gaussian entanglement. Because the dynamics is linear, the Wigner function is transported exactly like a classical phase-space density, so a classical ensemble of trajectories reproduces the same covariances.

**Setup.** Units hbar = m = 1. Phase-space vector xi = (x1, p1, x2, p2). A Gaussian state is described by its covariance matrix sigma with sigma_ij = (1/2)<{d xi_i, d xi_j}>. A minimum-uncertainty state has sigma = diag(1/2, 1/2) per particle. Under a linear flow xi(t) = S(t) xi(0) the covariance evolves as sigma(t) = S sigma(0) S^T.

**Scenarios.**
- A, free flight: H = p1^2/2 + p2^2/2. S is block-diagonal with blocks [[1, t], [0, 1]]. Initial sigma = (1/2) I.
- B, separate traps: H = sum_i (p_i^2 + w_i^2 x_i^2)/2 with w1 = 1.0, w2 = 1.7. Initial product state with particle 1 squeezed: block 1 = diag(0.2, 1.25), block 2 = diag(1/2, 1/2). S is block-diagonal with blocks R(w, t) = [[cos wt, sin(wt)/w], [-w sin wt, cos wt]].
- C, linear coupling: H = sum_i (p_i^2 + w^2 x_i^2)/2 + k x1 x2 with w = 1.0, k = 0.6. Normal modes x± = (x1 ± x2)/sqrt 2, p± likewise, with frequencies w± = sqrt(w^2 ± k). S = M^T blockdiag(R(w+, t), R(w-, t)) M, where M is the orthogonal change of variables to (x+, p+, x-, p-). Initial sigma = (1/2) I.

**Quantities** on t = 0 to 20 in 201 steps: det sigma (stays 1/16 for a pure two-mode state); nu = sqrt(det sigma_A) for particle 1's 2x2 block; entanglement entropy S(nu) = (nu + 1/2) ln(nu + 1/2) - (nu - 1/2) ln(nu - 1/2), with S = 0 at nu = 1/2; logarithmic negativity E_N = max(0, -ln(2 nu_minus)), where nu_minus^2 = (D - sqrt(D^2 - 4 det sigma))/2 and D = det A + det B - 2 det C for sigma = [[A, C], [C^T, B]]; classical mutual information of the Gaussian phase-space density I = (1/2) ln(det sigma_A det sigma_B / det sigma); position width sqrt(sigma_x1x1).

**Expected.** A and B: nu = 1/2, entropy 0, E_N 0, I = 0 at all times, while in A the width grows as sqrt((1 + t^2)/2). C: entropy and E_N positive and oscillating. Analytic cross-check for C: sigma_A(t) = (sigma_plus(t) + sigma_minus(t))/2 with sigma_±(t) = (1/2) R(w±, t) R(w±, t)^T.

**Monte Carlo part.** Draw 100,000 phase-space points from N(0, sigma(0)) for scenario C with a fixed seed, push each through S(t*) at t* = 7.0, estimate the covariance matrix, and compare with sigma(t*) entrywise.

**Checks.** Zero entanglement (entropy below 1e-10) at every time in A and B. Width in A matches the formula to 1e-10. det sigma conserved to 1e-10 in all three. nu at least 1/2 - 1e-10 everywhere. Scenario C: maximum entropy greater than 0.01 (report the value and when it first exceeds 0.05); sigma_A matches the analytic average to 1e-10; E_N > 0 exactly when entropy > 0. Monte Carlo covariance within 0.02 absolute of sigma(t*) for every entry.

**Report also.** The time-averaged entropy in C, the maximum E_N, and the maximum classical mutual information.

**Does not show.** Anything about identical particles or mode entanglement; anything about non-Gaussian states; that the classical ensemble reproduces more than quadrature statistics.

---

## m02 — `m02_beam_splitter.py` — Passive linear coupling cannot entangle classical light; it converts nonclassicality into entanglement

**Claim illustrated.** A beam splitter (a passive, number-conserving linear coupling, the optical form of a "kinetic" hopping term) maps coherent states to product coherent states with no entanglement. Fed nonclassical states (single photons, squeezed vacuum) it produces mode entanglement.

**Setup.** Two modes a, b in a truncated Fock basis. 50:50 beam splitter with real convention: a† -> (a† + b†)/sqrt 2, b† -> (a† - b†)/sqrt 2. For an input sum of c[m][n] |m, n>, the output amplitude on |j, k> with k = m + n - j is the sum over p = 0..m, q = 0..n with p + q = j of c[m][n] C(m, p) C(n, q) (-1)^(n - q) sqrt(j! k!) / (2^((m + n)/2) sqrt(m! n!)). Total photon number is conserved, so the transformation is exact within each total-number sector. Use exact integer arithmetic for the combinatorial factors before converting to float.

**Inputs.** (i) coherent state alpha = 1.5 in mode a, vacuum in b, photon cutoff 40. (ii) |1, 0>. (iii) |1, 1>. (iv) |2, 0>. (v) squeezed vacuum with r = 1.0 in mode a, vacuum in b, cutoff 60 photons; squeezed vacuum amplitudes on |2n> are (1/sqrt(cosh r)) (-tanh r)^n sqrt((2n)!) / (2^n n!). (vi) coherent states alpha = 1.0 in a and beta = -0.7i in b, cutoff 30 per mode.

**Quantity.** Rényi-2 entanglement entropy of the output across the two modes, S2 = -ln Tr rho_a^2, computed from the amplitude matrix without any eigen-solver: Tr rho_a^2 = sum over j, j' of |sum_k psi[j][k] conj(psi[j'][k])|^2. Also the output norm.

**Expected.** (i) and (vi): S2 = 0 up to truncation (below 1e-8); for (i) the output amplitudes equal those of the product |alpha/sqrt 2> ⊗ |alpha/sqrt 2> to 1e-8. (ii): S2 = ln 2. (iii): the |1, 1> output amplitude vanishes (Hong-Ou-Mandel) and S2 = ln 2. (iv): output probabilities 1/4, 1/2, 1/4 on |2,0>, |1,1>, |0,2>, so S2 = -ln(3/8). (v): S2 = ln cosh r = ln cosh 1 ≈ 0.43378 (derivation: mode a's reduced state is Gaussian with symplectic eigenvalue (1/2) cosh r, so its purity is 1/cosh r).

**Checks.** The values above, to 1e-10 for (ii) to (iv), 1e-8 for (i) and (vi), 1e-6 for (v). Output norm equals input norm to 1e-10 in every case. Input truncation error (1 minus norm before renormalizing) below 1e-10 for the coherent and squeezed inputs.

**Does not show.** Mixed classical states (thermal light), which also stay separable; anything about what measurements could reveal the entanglement.

---

## m03 — `m03_local_vs_interacting.py` — Local evolution preserves entanglement exactly; interaction creates it; classical communication gives correlation without entanglement

**Claim illustrated.** For two qubits: any product of local unitaries leaves entanglement unchanged; an interaction term creates it; a state prepared by shared randomness and local operations is correlated but not entangled. Three tiers: product, classically correlated, entangled.

**Parts.**
- (a) Apply 200 seeded random local unitaries U_A ⊗ U_B (each U = exp(-i theta n.sigma/2) with random axis and angle) to three states: |00>, the Bell state (|00> + |11>)/sqrt 2, and cos(pi/8)|00> + sin(pi/8)|11>. Pure-state concurrence C = 2|ad - bc| for a|00> + b|01> + c|10> + d|11>. Expected: 0, 1, and sin(pi/4) = 0.70711 throughout.
- (b) Interaction: H = J sigma_z ⊗ sigma_z with J = 1 acting on |++>. Expected concurrence C(t) = |sin(2 J t)|. Evaluate on t = 0 to pi in 101 steps.
- (c) Three-tier table for: the product state |00><00|; the classical mixture (|00><00| + |11><11|)/2, built explicitly by averaging local preparations over one shared random bit; the Bell state. For each give: quantum mutual information (0, ln 2, 2 ln 2); concurrence (0, 0, 1; use the X-state formula C = 2 max(0, |rho_23| - sqrt(rho_11 rho_44), |rho_14| - sqrt(rho_22 rho_33)) with basis order 00, 01, 10, 11); minimum eigenvalue of the partial transpose (0, 0, -1/2); and the maximal CHSH value from the Horodecki criterion 2 sqrt(m1 + m2), where m1, m2 are the two largest eigenvalues of T^T T and T_ij = Tr(rho sigma_i ⊗ sigma_j) (2, 2, 2 sqrt 2).

**Numerics.** Implement a small Jacobi eigenvalue routine for real symmetric matrices. For Hermitian 4x4 matrices H = A + iB use the real symmetric 8x8 embedding [[A, -B], [B, A]], whose eigenvalues are those of H, each doubled. Test the routine on a matrix with known eigenvalues.

**Checks.** All expected values above to 1e-10 (1e-9 where an eigen-solver is involved). The eigen-solver test.

**Does not show.** A proof of the general theorem that local operations and classical communication cannot create entanglement; it exhibits the simplest instance.

---

## m04 — `m04_free_fermion_quench.py` — Kinetic-only quantum dynamics spreads mode entanglement ballistically

**Claim illustrated.** In a quantum system whose Hamiltonian is purely kinetic (hopping only, no interactions), a product state across lattice sites develops entanglement between spatial regions. It grows linearly in time and then saturates, as if carried by pairs of freely moving quasi-particles. Kinetic dynamics carries entanglement between regions even though it creates none between distinguishable particles.

**Setup.** Ring of L = 96 sites, H = -J sum_j (c†_j c_{j+1} + h.c.) with J = 1. Initial Néel state (sites 0, 2, 4, ... occupied). Correlation matrix C_jl(t) = <c†_j(t) c_l(t)> = sum over initially occupied m of conj(U_jm(t)) U_lm(t), with U_jm(t) = (1/L) sum_k exp(i k (j - m)) exp(-i e_k t), e_k = -2 J cos k, k = 2 pi q / L. U depends only on j - m, so compute u_d(t) for d = 0..L-1 once per time.

**Quantity.** Rényi-2 entanglement entropy of a block A of l = 16 adjacent sites: S2 = -ln det(C_A^2 + (1 - C_A)^2), where C_A is the l x l restriction. Compute the determinant by complex Gaussian elimination with partial pivoting. Times t = 0 to 12 in steps of 0.5.

**Expected.** S2(0) = 0. Quasi-particle prediction: S2(t) = ln 2 × (1/(2 pi)) × integral over k from -pi to pi of min(4 J |sin k| t, l), which for 4 J t < l gives S2 = (8 ln 2 / pi) J t ≈ 1.765 J t, bending over toward l ln 2 ≈ 11.09 at late times. The prediction is asymptotic (large l and t), so agreement within several percent is expected, not exact equality.

**Checks.** S2(0) below 1e-10. Particle number Tr C(t) = L/2 to 1e-9 at every time (compute the full trace). 0 <= S2 <= l ln 2. Numerics within 15% of the quasi-particle prediction at every t from 1 to 12; report the maximum relative deviation and where it occurs. Fitted slope over t in [1, 3] within 10% of 8 ln 2 / pi. With J = 0 the entropy stays below 1e-10. If the 15% check fails, investigate and report; do not widen it.

**Does not show.** Entanglement between distinguishable particles; non-Gaussian or interaction-generated entanglement; anything about the von Neumann entropy beyond what Rényi-2 implies.

---

## m05 — `m05_ephemeral_entanglement.py` — Entanglement dies under local noise, sometimes in finite time, and persists only if regenerated

**Claim illustrated.** Under independent local noise, two-qubit entanglement decays. For some states it vanishes completely at a finite time while local coherence is still decaying smoothly ("sudden death"). Entanglement that is destroyed this way is present only for a fraction of the time unless something regenerates it.

**Parts.**
- (a) Pure dephasing of the Bell state (|00> + |11>)/sqrt 2 with each qubit's coherence decaying as exp(-g t). Apply the dephasing channel to the 4x4 density matrix. Expected concurrence C(t) = exp(-2 g t): never exactly zero.
- (b) Amplitude damping at zero temperature on the Yu-Eberly family. Basis order |ee>, |eg>, |ge>, |gg>. rho(0) = (1/3) [[a, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1 - a]]. Each qubit decays with survival probability s = exp(-G t), implemented with explicit Kraus operators K0 = diag(sqrt(s), 1) and K1 = sqrt(1 - s) |g><e| on each qubit (in the single-qubit basis order e, g). Concurrence by the X-state formula. Expected analytic form: C = (2/3) s max(0, 1 - sqrt(a (1 - a + 2 w + a w^2))) with w = 1 - s. Entanglement dies at a finite time exactly when a > 1/3, at w_d = (-1 + sqrt(2 - a + a^2))/a, that is G t_d = -ln(1 - w_d). For a = 1, G t_d = ln((2 + sqrt 2)/2) ≈ 0.53480. Use a in {0, 0.2, 1/3, 0.5, 0.75, 1} and G = 1.
- (c) Bookkeeping for regeneration: suppose an ideal process re-prepares the a = 1 state every period T. Entanglement is then present for a fraction D = min(1, t_d / T) of the time. Tabulate D and the time-averaged concurrence for T / t_d in {0.5, 1, 2, 5, 20}. Label this plainly as arithmetic on the result of (b), not a physical model of regeneration.

**Checks.** (a) numerical C(t) matches exp(-2 g t) to 1e-12 on a grid. (b) the Kraus-evolved concurrence matches the analytic form to 1e-12 on a grid for every a; the state stays of X form and has unit trace; death times found by bisection match the formula to 1e-8 for a in {0.5, 0.75, 1}; for a in {0, 0.2, 1/3} the concurrence is positive at G t = 20. (c) duty cycles equal min(1, t_d / T) to 1e-12.

**Does not show.** A mechanism for regeneration; thermal noise; more than two qubits.

---

## m06 — `m06_linear_limits.py` — What strictly linear classical dynamics cannot do

**Claim illustrated.** A strictly linear system cannot compute a nonlinear function, cannot gain power from depth, cannot hold a memory in multiple attractors, and cannot generate a self-sustained rhythm of fixed amplitude. One nonlinearity changes each of these.

**Parts.**
- (a) Depth collapse: compose 12 seeded random 4x4 real matrices; show the layered network's output equals the single product matrix's output on 100 random inputs (maximum difference below 1e-9 relative).
- (b) XOR: the least-squares affine fit to the XOR truth table has weights (0, 0) and bias 1/2, mean squared error 1/4. Derive by solving the normal equations exactly. Then search a grid of linear threshold units (weights and bias each in -2..2 step 0.25) and show the best classification accuracy is 3/4. Then give an explicit network with two hidden threshold units that computes XOR exactly. Also show the superposition identity out(1,1) = out(1,0) + out(0,1) - out(0,0) holds for a random affine map, which is why no affine map can be AND or XOR.
- (c) Memory: integrate dx/dt = -x (linear) and dx/dt = x - x^3 (nonlinear) with fourth-order Runge-Kutta from x0 in {-2, -0.5, -0.01, 0.01, 0.5, 2} to t = 20. Expected: the linear system ends at 0 from every start (one attractor, no memory of the sign); the nonlinear one ends at sign(x0) (two attractors).
- (d) Rhythm: integrate the harmonic oscillator x'' = -x and the van der Pol oscillator x'' = mu (1 - x^2) x' - x with mu = 1, from initial amplitudes 0.1 and 4.0, to t = 100 with RK4 at dt = 0.005. Expected: the linear oscillator's final amplitude equals its initial amplitude (no preferred amplitude); the van der Pol amplitude converges to about 2.009 from both starts.

**Checks.** Each expectation above with stated tolerances (1e-9 for (a); exact rational arithmetic or 1e-12 for (b); 1e-6 for (c); amplitude within 0.01 of 2.009 for both van der Pol runs and within 1e-3 relative for the linear oscillator).

**Does not show.** That brains are nonlinear (that is an empirical matter cited in the write-up); anything about infinite-dimensional or time-varying linear systems.

---

## m07 — `m07_chsh.py` — No local, separable account reproduces entangled correlations

**Claim illustrated.** Every local model, in which each side's outcome depends only on its own setting and on shared classical variables, obeys |S| <= 2 for the CHSH combination S = E(a, b) + E(a, b') + E(a', b) - E(a', b'). The two-qubit singlet reaches 2 sqrt 2.

**Parts.**
- (a) Enumerate all 16 deterministic local strategies (each side assigns ±1 to each of its two settings). Maximum |S| = 2.
- (b) 10,000 seeded random mixtures of those strategies: maximum |S| <= 2.
- (c) A concrete local "mechanical" model: each pair carries a shared random unit vector lambda in the plane; side A outputs sign(cos(theta_a - lambda)), side B outputs -sign(cos(theta_b - lambda)). Its correlation is E = -1 + 2|d|/pi for angle difference d in [0, pi]. Evaluate analytically and by Monte Carlo with 200,000 samples. Search a grid of settings (angles in steps of pi/16): maximum |S| = 2.
- (d) Singlet state: E(a, b) = -cos(theta_a - theta_b), computed from the state vector and the spin operators, not from the formula. With settings a = 0, a' = pi/2, b = pi/4, b' = 3 pi/4: |S| = 2 sqrt 2. Grid search confirms no setting exceeds 2 sqrt 2.
- (e) For reference, state the no-signalling maximum 4 (Popescu-Rohrlich box) by constructing the box's table and checking it is no-signalling.

**Checks.** (a) exactly 2. (b) at most 2 + 1e-12. (c) analytic grid maximum at most 2 + 1e-12 and equal to 2 within 1e-9; Monte Carlo correlations within 0.01 of the analytic values. (d) |S| = 2 sqrt 2 to 1e-12 and grid maximum at most 2 sqrt 2 + 1e-12. (e) the box gives S = 4 and its marginals are independent of the other side's setting.

**Does not show.** Loophole-free experimental violation (cited in the write-up); steering or entanglement without Bell violation.

---

## m08 — `m08_feigenbaum.py` — A universal number that only nonlinear systems can show

**Claim illustrated.** The period-doubling cascade and Feigenbaum's constant delta ≈ 4.669201609 appear in any one-dimensional map with a quadratic maximum, whatever its formula. A linear map has no such cascade. The number is a property of a class of nonlinear systems, which is why it shows up in different "embodiments".

**Parts.**
- (a) Logistic map x -> r x (1 - x). Find the superstable parameters R_n at which x = 1/2 lies on a cycle of period 2^n, for n = 0..10, by solving g_n(r) = f_r^(2^n)(1/2) - 1/2 = 0 with Newton's method, using the derivative recurrence d x'/dr = x (1 - x) + r (1 - 2x) dx/dr. Start each from R_n ≈ R_{n-1} + (R_{n-1} - R_{n-2})/delta_est. Known values: R_0 = 2, R_1 = 1 + sqrt 5 ≈ 3.2360680, R_2 ≈ 3.4985617, R_3 ≈ 3.5546409. Ratios delta_n = (R_{n-1} - R_{n-2})/(R_n - R_{n-1}).
- (b) Sine map x -> r sin(pi x), superstable point x = 1/2, R_0 = 1/2. Same procedure with d x'/dr = sin(pi x) + r pi cos(pi x) dx/dr. Bracket roots robustly before Newton.
- (c) Linear map x -> r x: show by direct iteration over r in [-3, 3] that orbits either decay to 0, grow without bound, or (only at r = ±1) are neutrally periodic with amplitude set by the start; no isolated attracting cycle of period greater than 1 exists for any r.

**Checks.** R_1 = 1 + sqrt 5 to 1e-10. The verification that each R_n really is superstable with period exactly 2^n (the orbit of 1/2 returns after 2^n steps and not after 2^(n-1)). Logistic delta_10 within 1e-4 of 4.669201609. Sine-map delta at the highest reliable n within 1e-3 of the same constant; report the n used and why you stopped there. Part (c) as stated.

**Does not show.** Why the constant is universal (the renormalization-group argument is cited in the write-up); anything about higher-dimensional systems.

---

## m09 — `m09_unfolding.py` — Same function with and without loops; no function at all without nonlinearity

**Claim illustrated.** A recurrent network computing running parity can be "unfolded" into a loop-free feedforward network that gives identical outputs for every input sequence up to a fixed length. So input-output behaviour cannot distinguish a looped causal structure from a chain-like one. A strictly linear system of either shape cannot compute parity at all.

**Parts.**
- (a) Recurrent network of threshold units with state s_{t+1} = XOR(s_t, x_t), implemented with two hidden threshold units per step feeding back to one state unit. Build its directed graph and confirm it contains a cycle (depth-first search).
- (b) Unfolded network for T = 10 steps: a fresh copy of the units for every step, wired forward only. Confirm the graph is acyclic (topological sort succeeds) and count units and edges.
- (c) Exhaustively compare the two networks' output sequences on all 2^10 input sequences.
- (d) Linear baseline: show that the covariance between the parity of T >= 2 fair bits and any single bit is exactly zero (enumerate all sequences for T = 2..10), so the best affine predictor of parity from the inputs is the constant 1/2 with mean squared error 1/4. Confirm by solving the least-squares problem for T = 4 exactly.

**Checks.** Cycle found in (a); none in (b); zero mismatches in (c); zero covariances and the T = 4 least-squares solution in (d).

**Does not show.** Whether consciousness depends on causal structure (that is the disputed question the write-up discusses); equivalence for unbounded time.

---

## m10 — `m10_squeezed_pairs.py` — Entanglement made by linear dynamics has an exact classical phase-space model

**Claim illustrated.** A quadratic (linear) Hamiltonian that creates pairs, H = i g (a† b† - a b), turns the vacuum into a two-mode squeezed state. This is the state of laboratory "entangled ensembles" in collective variables and of each pair of opposite-momentum modes of primordial perturbations after cosmic inflation. It is entangled, with entropy growing without limit. Yet its Wigner function is a positive Gaussian, so a classical ensemble of phase-space points moved by the same linear map reproduces every quadrature statistic, and sign-binned quadrature measurements never violate a Bell inequality.

**Setup.** hbar = 1, vacuum variance 1/2. Phase-space order (x_a, p_a, x_b, p_b). With r = g t the linear map is x_a -> x_a cosh r + x_b sinh r, p_a -> p_a cosh r - p_b sinh r, and the same with a and b exchanged. Covariance sigma(r) = (1/2) [[c, 0, s, 0], [0, c, 0, -s], [s, 0, c, 0], [0, -s, 0, c]] with c = cosh 2r, s = sinh 2r.

**Quantities** for r in {0, 0.25, 0.5, 1, 1.5, 2}: local symplectic eigenvalue nu = (1/2) cosh 2r; entanglement entropy S = cosh^2 r ln cosh^2 r - sinh^2 r ln sinh^2 r; logarithmic negativity E_N = 2r; EPR variances Var(x_a - x_b) = Var(p_a + p_b) = exp(-2r), so the Duan sum is 2 exp(-2r), below the separable-state bound of 2 for every r > 0. Also print S for r = 5, 50 and 100 from the formula, with the large-r form S ≈ 2r + 1 - 2 ln 2.

**Classical ensemble.** Draw 200,000 seeded points from N(0, (1/2) I), apply the linear map for r = 1, and estimate the covariance matrix and the two EPR variances.

**Bell test with quadratures.** Outcomes A = sign(x_a cos t + p_a sin t), B = sign(x_b cos u + p_b sin u). For a Gaussian the correlation is E = (2/pi) asin(rho) with rho = tanh(2r) cos(t + u). Evaluate CHSH over a grid of four angles (steps of pi/12) for r in {0.5, 1, 2, 5}; also estimate E by Monte Carlo from the ensemble at r = 1 for a few angle pairs.

**Checks.** Covariance from the linear map equals the closed form to 1e-12. Entropy from nu equals the cosh/sinh formula to 1e-12. E_N computed from the partially transposed symplectic eigenvalue equals 2r to 1e-10. Duan sum equals 2 exp(-2r) to 1e-12. Sampled covariance within 0.03 absolute of the exact one (entries are of order cosh 2 ≈ 3.8 at r = 1, so use a relative tolerance of 2%). Sampled EPR variances within 3% of exp(-2). Grid maximum of |CHSH| at most 2 + 1e-12 for every r, and approaching 2 as r grows (report the values). Monte Carlo correlations within 0.01 of the arcsine formula.

**Does not show.** That the state cannot violate a Bell inequality under non-Gaussian measurements (it can, as the write-up cites); a model of inflation; anything about decoherence of the pairs.

---

## m11 — `m11_monogamy_dilution.py` — Everything entangled, no two things entangled with each other

**Claim illustrated.** Entanglement is monogamous. When many subsystems have interacted, each one is strongly entangled with the rest taken together, yet almost no pair shares any entanglement of its own. Interaction first creates pairwise entanglement and then dilutes it into the whole.

**Parts.**
- (a) Three qubits, exact values. GHZ state: pairwise concurrences 0; one-versus-rest tangle 4 det rho_A = 1; residual tangle 1. W state: pairwise concurrences 2/3 each; one-versus-rest tangle 8/9; residual 0. Use the X-state concurrence formula for the pairs.
- (b) Random pure states of N qubits (independent Gaussian complex amplitudes, normalized, seeded), 20 samples each for N in {3, 4, 5, 6, 8, 10}. For each state compute every single-qubit entropy (closed form from the 2x2 reduced matrix) and, for every pair, the minimum eigenvalue of the partial transpose of the 4x4 reduced state (a pair is entangled exactly when it is negative, by the Peres-Horodecki criterion). Report per N: mean single-qubit entropy, with the Page value ln 2 - 1/2^(N-1)... compute the exact Page formula S = sum_{k = d_B + 1}^{d_A d_B} 1/k - (d_A - 1)/(2 d_B) with d_A = 2, d_B = 2^(N-1) for comparison; and the fraction of pairs that are entangled.
- (c) Dilution in time: N = 8 qubits starting in |00000000>. Apply layers of seeded Haar-like random two-qubit unitaries (QR or Gram-Schmidt on a 4x4 complex Gaussian matrix, with phase fix) in a brick-wall pattern, 12 layers. After each layer record the mean single-qubit entropy and the number of entangled pairs out of 28.

**Numerics.** Jacobi eigenvalues for real symmetric matrices, with Hermitian 4x4 matrices handled through the real 8x8 embedding. Test on the Bell state, whose partial transpose has eigenvalues 1/2, 1/2, 1/2, -1/2.

**Expected.** (b): the fraction of entangled pairs falls quickly with N and is 0 for N = 8 and N = 10 while the single-qubit entropy is within 0.01 of ln 2. (c): the number of entangled pairs rises above zero in the first layers and falls to 0 by the last, while the mean single-qubit entropy climbs to above 0.6.

**Checks.** Part (a) values to 1e-10. Eigen-solver test. For N = 10, every pair in every sample has a non-negative partial transpose and mean single-qubit entropy is within 0.01 of the Page value. In (c): at least one entangled pair after layer 1; zero entangled pairs after layer 12; final mean entropy above 0.6. State the monogamy inequality C_AB^2 + C_AC^2 <= 4 det rho_A and verify it on 200 random three-qubit states using the Wootters concurrence if you implement it, or omit this check and say so.

**Does not show.** Anything about the real universe's state; continuous-variable systems; that global entanglement is useless (it is not, but it is not available pair by pair).

---

## m12 — `m12_spin_ensembles.py` — Thermal nuclear spins are not entangled; cold-prepared singlets can stay entangled when warm

**Claim illustrated.** At body temperature the nuclear spins that MRI detects are polarized at parts per million and, when uncoupled, sit in a product state with no entanglement. A two-spin state that mixes a singlet with white noise is entangled only above a threshold singlet fraction. Thermal preparation at body temperature cannot reach the threshold, but hydrogen converted to its para form when cold is far above it and stays there after warming.

**Constants.** Use CODATA values: h = 6.62607015e-34 J s, k_B = 1.380649e-23 J/K. Gyromagnetic ratios gamma/(2 pi): 1H 42.577478 MHz/T; 31P 17.235 MHz/T; 129Xe 11.777 MHz/T (magnitude). Hydrogen rotational temperature theta_rot = 87.6 K (treat as an input; note it in the report).

**Parts.**
- (a) Thermal polarization of a spin-1/2 nucleus, P = tanh(h nu / (2 k_B T)) with nu = (gamma/2 pi) B, for the three nuclei at T = 310 K in fields of 50 microtesla (Earth), 3 T and 7 T. Also the ratio h nu / (k_B T). Expected for 1H at 3 T and 310 K: nu ≈ 127.73 MHz, P ≈ 9.9e-6.
- (b) The thermal state of N uncoupled spins is the product of single-spin states, so its entanglement is exactly zero. Show it for N = 2 at 3 T by building the 4x4 state, confirming it equals the tensor product, and confirming its partial transpose is positive.
- (c) Werner-type states rho(f) = f |S><S| + (1 - f) (1 - |S><S|)/3, where |S> is the two-spin singlet and f the singlet fraction. Compute the minimum eigenvalue of the partial transpose as a function of f and locate the threshold. Expected: entangled exactly when f > 1/2, with minimum eigenvalue (1 - 2f)/2. Also express it in the alternative parametrization rho = eps |S><S| + (1 - eps) I/4, where f = (1 + 3 eps)/4 and the threshold is eps > 1/3. Confirm both.
- (d) Equilibrium para fraction of molecular hydrogen, f_para(T) = Z_p/(Z_p + Z_o), with Z_p = sum over even J of (2J + 1) exp(-J (J + 1) theta_rot / T) and Z_o = 3 × sum over odd J of (2J + 1) exp(-J (J + 1) theta_rot / T), summed to J = 30. Tabulate for T in {20, 50, 77, 150, 300} K and say which exceed the threshold of (c). Expected: about 0.998 at 20 K, between 0.50 and 0.52 at 77 K (the exact figure depends on the rotational constant used), about 0.25 at 300 K. Find the temperature at which f_para = 1/2 by bisection.
- (e) Print the singlet fraction a thermal two-spin system would have at 310 K and 3 T (it is 1/4 to within about 1e-10) to show how far thermal preparation is from the threshold.

**Checks.** (a) the 1H value to three significant figures and P < 1e-4 for every case. (b) product-state equality to 1e-15 and partial transpose eigenvalues all positive. (c) threshold at f = 1/2 to 1e-9 by bisection, the linear formula to 1e-12 on a grid, and the eps mapping. (d) f_para above 0.99 at 20 K, between 0.48 and 0.54 at 77 K, within 0.005 of 0.25 at 300 K; monotonic decrease with T; high-temperature limit 1/4 within 1e-3 at 1000 K. (e) |f - 1/4| below 1e-8.

**Does not show.** That any such singlet pairs exist in brains; relaxation rates of singlet states (measured values are cited in the write-up); coupled spin systems.
