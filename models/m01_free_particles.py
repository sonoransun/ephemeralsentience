#!/usr/bin/env python3
"""m01 - Kinetic-only evolution never entangles; linear coupling entangles,
and a classical ensemble tracks it exactly.

Claim
-----
Two distinguishable particles evolve under a Hamiltonian that is a sum of
one-body terms (kinetic energy, plus a separate potential for each particle).
The entanglement between them never changes: a product state stays a product
state, however far the wave packets spread or however hard they breathe.  A
bilinear coupling k*x1*x2 creates Gaussian entanglement.  Every Hamiltonian
used here is quadratic, so the equations of motion are linear, the Wigner
function is carried along the classical trajectories, and a classical ensemble
of trajectories reproduces the same covariance matrix.

Model
-----
Units hbar = m = 1.  Entropies in nats (natural logarithms throughout).
Phase-space vector xi = (x1, p1, x2, p2).  A Gaussian state centred at the
origin is fixed by its covariance matrix sigma_ij = (1/2)<{d xi_i, d xi_j}>;
the unsqueezed minimum-uncertainty wave packet has sigma = diag(1/2, 1/2).
A linear flow xi(t) = S(t) xi(0) gives sigma(t) = S sigma(0) S^T.

  A  free flight      H = p1^2/2 + p2^2/2
                      S = two blocks [[1, t], [0, 1]];  sigma(0) = I/2.
  B  separate traps   H = sum_i (p_i^2 + w_i^2 x_i^2)/2,  w1 = 1.0, w2 = 1.7
                      S = two blocks R(w_i, t), with
                      R(w, t) = [[cos wt, sin(wt)/w], [-w sin wt, cos wt]];
                      sigma(0) = diag(0.2, 1.25, 1/2, 1/2), particle 1 squeezed.
  C  linear coupling  H = sum_i (p_i^2 + w^2 x_i^2)/2 + k x1 x2,  w = 1.0, k = 0.6
                      Normal modes x+- = (x1 +- x2)/sqrt(2), p+- likewise, with
                      frequencies w+- = sqrt(w^2 +- k).
                      S = M^T blockdiag(R(w+, t), R(w-, t)) M, where M is the
                      orthogonal map to (x+, p+, x-, p-);  sigma(0) = I/2.

Quantities on t = 0 ... 20 (201 points), writing sigma = [[A, C], [C^T, B]]:
  det sigma           1/16 for a pure two-mode state; conserved because det S = 1
  nu                  sqrt(det A), the symplectic eigenvalue of particle 1 alone
  entropy             S(nu) = (nu + 1/2) ln(nu + 1/2) - (nu - 1/2) ln(nu - 1/2)
  log-negativity      E_N = max(0, -ln(2 nu_minus)), with
                      nu_minus^2 = (D - sqrt(D^2 - 4 det sigma))/2 and
                      D = det A + det B - 2 det C
  mutual information  I = (1/2) ln(det A det B / det sigma), for the classical
                      Gaussian phase-space density with the same covariance
  width               sqrt(sigma_x1x1)
Time averages use the trapezoid rule on this grid.  As a further test the
entangled state that C reaches at its first peak is evolved under A and B;
its entanglement must stay exactly where it was.

Monte Carlo: 100000 phase-space points drawn from N(0, sigma(0)) of scenario C
(Box-Muller on random.random(), fixed seed) are each moved by S(t*), t* = 7,
and their sample covariance is compared with sigma(t*).  Every entry must
agree within 0.02 and within 5 standard errors.

Closed forms for scenario C (used by the checks, quoted beside the grid values)
------------------------------------------------------------------------------
In normal-mode coordinates the state stays a product of two one-mode Gaussians
with sigma_+-(t) = (1/2) R(w+-, t) R(w+-, t)^T, so A = B = (sigma_+ + sigma_-)/2.
For w = 1, k = 0.6 the two frequencies are in the ratio 2:1, and with
u = sin^2(w- t) this reduces to det A = 1/4 + (9/160) u (4 - 2u - u^2).
That is largest at u = 2/3, where nu = 1/sqrt(3): up to local operations a
two-mode squeezed state with tanh r = 2 - sqrt(3), E_N = (1/2) ln 3 and
I = ln(4/3).  At t = pi/w- the flow is exactly the exchange of the two
particles, so the state is a product state again and the entanglement repeats
with that period.  For any pure two-mode Gaussian state cosh(E_N) = 2 nu.

Exact and approximate
---------------------
Exact: for quadratic Hamiltonians sigma(t) = S sigma(0) S^T is the complete
quantum answer, Gaussian states stay Gaussian, and the entropy and
log-negativity formulas are exact for them.  The main results involve no time
step and no truncated Hilbert space.
Approximate: the Monte Carlo covariance (standard error up to 0.004 per
entry); the Runge-Kutta cross-check of the flow matrices (truncation error
about 1e-12); the time average (trapezoid rule, good to about 1e-5);
floating-point rounding.  One rounding effect is visible: D^2 - 4 det sigma
vanishes for a pure product state, and its square root turns rounding of
order 1e-16 into E_N of order 1e-8 instead of 0.  Log-negativities below 1e-6
are therefore counted as zero; the smallest genuinely nonzero value on the
time grid is about 1e-3.

Limitations
-----------
Two distinguishable particles in Gaussian states, isolated from any noise.
Nothing here concerns identical particles or mode entanglement, or
non-Gaussian states.  The classical ensemble has the Wigner function as its
phase-space density, so it reproduces position and momentum (quadrature)
statistics; only the covariances are tested, and nothing is claimed about
other measurements.
"""

import argparse
import json
import math
import random
import sys

MODEL = "m01"
TITLE = ("Kinetic-only evolution never entangles; linear coupling entangles, "
         "and a classical ensemble tracks it exactly")
CLAIM = ("Two distinguishable particles evolve under a Hamiltonian that is a sum of one-body "
         "terms (kinetic energy, plus a separate potential for each particle). The entanglement "
         "between them never changes: a product state stays a product state, however far the "
         "wave packets spread. A bilinear coupling k*x1*x2 does entangle them. Because the "
         "dynamics is linear, the Wigner function moves like a classical phase-space density, "
         "so a classical ensemble of trajectories reproduces the same covariance matrix.")
NOT_SHOWN = [
    "Nothing about identical particles or mode entanglement: the two particles are distinguishable.",
    "Nothing about non-Gaussian states: only Gaussian wave packets and quadratic Hamiltonians appear.",
    "Not that the classical ensemble reproduces more than quadrature (x and p) statistics.",
]

# ---------------------------------------------------------------- parameters

T_MAX = 20.0
N_TIMES = 201
TIMES = [T_MAX * i / (N_TIMES - 1) for i in range(N_TIMES)]

TRAP_W1 = 1.0                # scenario B
TRAP_W2 = 1.7
COUPLED_W = 1.0              # scenario C; the closed-form checks assume w = 1, k = 0.6
COUPLED_K = 0.6
W_PLUS = math.sqrt(COUPLED_W ** 2 + COUPLED_K)
W_MINUS = math.sqrt(COUPLED_W ** 2 - COUPLED_K)

MC_SAMPLES = 100000
MC_SEED = 12345
MC_TIME = 7.0
RK4_STEPS = 7000             # step 0.001 up to t = 7

EXACT_TOL = 1e-10            # for quantities that are exact up to rounding
LOGNEG_ZERO = 1e-6           # log-negativity below this is rounding (see docstring)
AVERAGE_TOL = 1e-4           # the time average is quoted to three decimals
MC_TOL = 0.02                # absolute limit on every covariance entry
MC_MAX_STANDARD_ERRORS = 5.0     # sharper: the largest standard error is 0.004
ENTROPY_MIN_PEAK = 0.01
ENTROPY_THRESHOLD = 0.05

COORDINATES = ["x1", "p1", "x2", "p2"]


# ------------------------------------------------------------ small matrices

def diagonal(entries):
    n = len(entries)
    return [[entries[i] if i == j else 0.0 for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[math.fsum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def apply(a, v):
    return [math.fsum(a_ij * v_j for a_ij, v_j in zip(row, v)) for row in a]


def det(a):
    """Determinant by cofactor expansion along the first row (2x2 and 4x4 here)."""
    if len(a) == 1:
        return a[0][0]
    total = 0.0
    for j, entry in enumerate(a[0]):
        minor = [row[:j] + row[j + 1:] for row in a[1:]]
        total += (-1) ** j * entry * det(minor)
    return total


def max_abs_difference(a, b):
    return max(abs(x - y) for row_a, row_b in zip(a, b) for x, y in zip(row_a, row_b))


def block_diagonal(first, second):
    return [first[0] + [0.0, 0.0], first[1] + [0.0, 0.0],
            [0.0, 0.0] + second[0], [0.0, 0.0] + second[1]]


def blocks(sigma):
    """Split sigma = [[A, C], [C^T, B]] into A (particle 1), B (particle 2) and C."""
    block_a = [row[0:2] for row in sigma[0:2]]
    block_b = [row[2:4] for row in sigma[2:4]]
    block_c = [row[2:4] for row in sigma[0:2]]
    return block_a, block_b, block_c


# ------------------------------------------------- flows and initial states

VACUUM_PAIR = diagonal([0.5, 0.5, 0.5, 0.5])
SQUEEZED_PAIR = diagonal([0.2, 1.25, 0.5, 0.5])

ROOT_HALF = math.sqrt(0.5)
TO_NORMAL_MODES = [[ROOT_HALF * entry for entry in row] for row in [
    [1, 0, 1, 0],        # x+ = (x1 + x2)/sqrt(2)
    [0, 1, 0, 1],        # p+ = (p1 + p2)/sqrt(2)
    [1, 0, -1, 0],       # x- = (x1 - x2)/sqrt(2)
    [0, 1, 0, -1],       # p- = (p1 - p2)/sqrt(2)
]]


def free_block(t):
    """x -> x + p t, p -> p."""
    return [[1.0, t], [0.0, 1.0]]


def oscillator_block(w, t):
    """R(w, t): x -> x cos wt + (p/w) sin wt, p -> -w x sin wt + p cos wt."""
    c, s = math.cos(w * t), math.sin(w * t)
    return [[c, s / w], [-w * s, c]]


def flow_free(t):
    return block_diagonal(free_block(t), free_block(t))


def flow_traps(t):
    return block_diagonal(oscillator_block(TRAP_W1, t), oscillator_block(TRAP_W2, t))


def flow_coupled(t):
    modes = block_diagonal(oscillator_block(W_PLUS, t), oscillator_block(W_MINUS, t))
    return matmul(transpose(TO_NORMAL_MODES), matmul(modes, TO_NORMAL_MODES))


def evolve_covariance(flow_matrix, sigma0):
    """sigma(t) = S sigma(0) S^T."""
    return matmul(flow_matrix, matmul(sigma0, transpose(flow_matrix)))


# Forces -dH/dx_i, used only to cross-check the flow matrices by integration.

def force_free(x1, x2):
    return 0.0, 0.0


def force_traps(x1, x2):
    return -TRAP_W1 ** 2 * x1, -TRAP_W2 ** 2 * x2


def force_coupled(x1, x2):
    return -COUPLED_W ** 2 * x1 - COUPLED_K * x2, -COUPLED_W ** 2 * x2 - COUPLED_K * x1


SCENARIOS = [
    {"key": "free", "label": "A free flight", "flow": flow_free,
     "force": force_free, "sigma0": VACUUM_PAIR},
    {"key": "traps", "label": "B separate traps", "flow": flow_traps,
     "force": force_traps, "sigma0": SQUEEZED_PAIR},
    {"key": "coupled", "label": "C linear coupling", "flow": flow_coupled,
     "force": force_coupled, "sigma0": VACUUM_PAIR},
]


# ------------------------------------------------- entanglement quantities

def local_symplectic_eigenvalue(sigma):
    """nu = sqrt(det A) for particle 1 alone; nu = 1/2 means a pure reduced state."""
    block_a, _, _ = blocks(sigma)
    return math.sqrt(det(block_a))


def entropy_from_nu(nu):
    """S(nu) = (nu + 1/2) ln(nu + 1/2) - (nu - 1/2) ln(nu - 1/2), in nats."""
    excess = nu - 0.5
    if excess <= 0.0:
        # S = 0 at nu = 1/2.  A value below 1/2 can only be rounding here; a
        # separate check verifies that nu never falls below 1/2 by more than that.
        return 0.0
    return (nu + 0.5) * math.log(nu + 0.5) - excess * math.log(excess)


def log_negativity(sigma):
    """E_N = max(0, -ln(2 nu_minus)), nu_minus from the partially transposed state."""
    block_a, block_b, block_c = blocks(sigma)
    d = det(block_a) + det(block_b) - 2.0 * det(block_c)
    discriminant = d * d - 4.0 * det(sigma)
    # The discriminant is never negative for a physical state; clip rounding.
    nu_minus = math.sqrt((d - math.sqrt(max(discriminant, 0.0))) / 2.0)
    return max(0.0, -math.log(2.0 * nu_minus))


def classical_mutual_information(sigma):
    """I = (1/2) ln(det A det B / det sigma) for a Gaussian phase-space density."""
    block_a, block_b, _ = blocks(sigma)
    return 0.5 * math.log(det(block_a) * det(block_b) / det(sigma))


def scenario_series(scenario):
    """Every reported quantity on the time grid for one scenario."""
    history = [evolve_covariance(scenario["flow"](t), scenario["sigma0"]) for t in TIMES]
    nu = [local_symplectic_eigenvalue(sigma) for sigma in history]
    return {
        "sigma": history,
        "det_sigma": [det(sigma) for sigma in history],
        "nu": nu,
        "entropy": [entropy_from_nu(value) for value in nu],
        "log_negativity": [log_negativity(sigma) for sigma in history],
        "mutual_information": [classical_mutual_information(sigma) for sigma in history],
        "width": [math.sqrt(sigma[0][0]) for sigma in history],
    }


def time_average(values):
    """Trapezoid-rule average of equally spaced samples."""
    interior = math.fsum(values[1:-1])
    return (0.5 * values[0] + interior + 0.5 * values[-1]) / (len(values) - 1)


def first_time_above(values, threshold):
    for t, value in zip(TIMES, values):
        if value > threshold:
            return t
    return None


# ------------------------------------------- independent reference results

def normal_mode_covariance(w, t):
    """(1/2) R(w, t) R(w, t)^T written out: one mode started in diag(1/2, 1/2)."""
    c, s = math.cos(w * t), math.sin(w * t)
    xx = 0.5 * (c * c + s * s / (w * w))
    xp = 0.5 * (1.0 / w - w) * s * c
    pp = 0.5 * (c * c + w * w * s * s)
    return [[xx, xp], [xp, pp]]


def analytic_block_a_coupled(t):
    """Scenario C: A(t) = (sigma_plus(t) + sigma_minus(t)) / 2."""
    plus = normal_mode_covariance(W_PLUS, t)
    minus = normal_mode_covariance(W_MINUS, t)
    return [[0.5 * (plus[i][j] + minus[i][j]) for j in range(2)] for i in range(2)]


def analytic_entropy_coupled(t):
    return entropy_from_nu(math.sqrt(det(analytic_block_a_coupled(t))))


def schmidt_entropy(tanh_r, n_terms=60):
    """-sum p_n ln p_n for the two-mode squeezed state sum_n tanh(r)^n |n, n> / cosh(r).

    p_n = (1 - q) q^n with q = tanh(r)^2.  Sixty terms leave a tail below 1e-60
    for the value of q used here.
    """
    q = tanh_r ** 2
    probabilities = [(1.0 - q) * q ** n for n in range(n_terms)]
    return -math.fsum(p * math.log(p) for p in probabilities)


def closed_forms_coupled():
    """Hand-derived reference values for scenario C with w = 1, k = 0.6 (see docstring)."""
    return {
        "peak_time": math.asin(math.sqrt(2.0 / 3.0)) / W_MINUS,
        "peak_entropy": schmidt_entropy(2.0 - math.sqrt(3.0)),
        "peak_log_negativity": 0.5 * math.log(3.0),
        "peak_mutual_information": math.log(4.0 / 3.0),
        "revival_time": math.pi / W_MINUS,
    }


def entangled_peak_state(closed):
    """The state that scenario C reaches at its first entanglement peak."""
    return evolve_covariance(flow_coupled(closed["peak_time"]), VACUUM_PAIR)


def rk4_trajectory(force, start, t_end, n_steps):
    """Hamilton's equations dx_i/dt = p_i, dp_i/dt = force_i by fourth-order Runge-Kutta."""
    def rate(xi):
        f1, f2 = force(xi[0], xi[2])
        return [xi[1], f1, xi[3], f2]

    def shifted(xi, slope, step):
        return [a + step * b for a, b in zip(xi, slope)]

    h = t_end / n_steps
    xi = list(start)
    for _ in range(n_steps):
        k1 = rate(xi)
        k2 = rate(shifted(xi, k1, h / 2.0))
        k3 = rate(shifted(xi, k2, h / 2.0))
        k4 = rate(shifted(xi, k3, h))
        xi = [a + h * (b1 + 2.0 * b2 + 2.0 * b3 + b4) / 6.0
              for a, b1, b2, b3, b4 in zip(xi, k1, k2, k3, k4)]
    return xi


def integrated_flow(force, t_end, n_steps):
    """Flow matrix from integration: the trajectory from unit vector j is column j."""
    columns = [rk4_trajectory(force, unit, t_end, n_steps) for unit in diagonal([1.0] * 4)]
    return transpose(columns)


# ---------------------------------------------------------------- Monte Carlo

def standard_normal_pair(rng):
    """Two independent standard normal numbers (Box-Muller)."""
    radius = math.sqrt(-2.0 * math.log(1.0 - rng.random()))      # 1 - u is in (0, 1]
    angle = 2.0 * math.pi * rng.random()
    return radius * math.cos(angle), radius * math.sin(angle)


def sample_covariance(points):
    n = len(points)
    dim = len(points[0])
    mean = [math.fsum(point[i] for point in points) / n for i in range(dim)]
    cov = [[0.0] * dim for _ in range(dim)]
    for i in range(dim):
        for j in range(i, dim):
            total = math.fsum((point[i] - mean[i]) * (point[j] - mean[j]) for point in points)
            cov[i][j] = cov[j][i] = total / (n - 1)
    return cov


def monte_carlo(flow_matrix, sigma0, sigma_exact):
    """Classical ensemble: draw xi(0) from N(0, sigma0), move every point by the flow."""
    rng = random.Random(MC_SEED)
    # sigma0 is diagonal, so the four coordinates are independent.
    spreads = [math.sqrt(sigma0[i][i]) for i in range(4)]
    moved = []
    for _ in range(MC_SAMPLES):
        normals = standard_normal_pair(rng) + standard_normal_pair(rng)
        start = [spread * g for spread, g in zip(spreads, normals)]
        moved.append(apply(flow_matrix, start))
    estimate = sample_covariance(moved)

    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    # Standard error of a sample covariance of Gaussian data.
    standard_error = [math.sqrt((sigma_exact[i][i] * sigma_exact[j][j] + sigma_exact[i][j] ** 2)
                                / MC_SAMPLES) for i, j in pairs]
    errors = [abs(estimate[i][j] - sigma_exact[i][j]) for i, j in pairs]
    return {
        "entry": [COORDINATES[i] + " " + COORDINATES[j] for i, j in pairs],
        "exact": [sigma_exact[i][j] for i, j in pairs],
        "estimate": [estimate[i][j] for i, j in pairs],
        "standard_error": standard_error,
        "max_abs_error": max(errors),
        "max_error_in_standard_errors": max(e / se for e, se in zip(errors, standard_error)),
    }


# --------------------------------------------------------------------- checks

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def checks_one_body(free, traps, closed):
    """Scenarios A and B: no coupling, so the entanglement must never change."""
    checks = []

    max_s_free, max_s_traps = max(free["entropy"]), max(traps["entropy"])
    checks.append(make_check(
        "A, B: entanglement entropy is zero at every time",
        max(max_s_free, max_s_traps) < EXACT_TOL,
        "max entropy %.1e (A), %.1e (B); limit %.0e" % (max_s_free, max_s_traps, EXACT_TOL)))

    max_en = max(free["log_negativity"] + traps["log_negativity"])
    max_mi = max(abs(v) for v in free["mutual_information"] + traps["mutual_information"])
    checks.append(make_check(
        "A, B: log-negativity and classical mutual information are zero too",
        max_en < LOGNEG_ZERO and max_mi < EXACT_TOL,
        "max E_N %.1e (limit %.0e, the zero level of the E_N formula); max |I| %.1e (limit %.0e)"
        % (max_en, LOGNEG_ZERO, max_mi, EXACT_TOL)))

    # The same must hold for a state that is already entangled: take the state
    # that scenario C reaches at its peak and let it evolve without coupling.
    entangled = entangled_peak_state(closed)
    entropy_change, negativity_change = 0.0, 0.0
    for flow in [flow_free, flow_traps]:
        for t in TIMES:
            sigma = evolve_covariance(flow(t), entangled)
            entropy = entropy_from_nu(local_symplectic_eigenvalue(sigma))
            entropy_change = max(entropy_change, abs(entropy - closed["peak_entropy"]))
            negativity_change = max(negativity_change,
                                    abs(log_negativity(sigma) - closed["peak_log_negativity"]))
    checks.append(make_check(
        "A, B: an already entangled state keeps exactly the entanglement it had",
        max(entropy_change, negativity_change) < EXACT_TOL,
        "peak state of C evolved under A and B: entropy stays %.6f (max change %.1e), E_N stays "
        "%.6f (max change %.1e); limit %.0e"
        % (closed["peak_entropy"], entropy_change, closed["peak_log_negativity"],
           negativity_change, EXACT_TOL)))

    width_error = max(abs(width - math.sqrt((1.0 + t * t) / 2.0))
                      for t, width in zip(TIMES, free["width"]))
    checks.append(make_check(
        "A: wave-packet width equals sqrt((1 + t^2)/2)",
        width_error < EXACT_TOL,
        "max difference %.1e (limit %.0e); width grows from %.4f to %.4f"
        % (width_error, EXACT_TOL, free["width"][0], free["width"][-1])))

    return checks


def checks_coupled(coupled, closed):
    """Scenario C: the coupling entangles, by the amounts the closed forms give."""
    checks = []
    entropy, negativity = coupled["entropy"], coupled["log_negativity"]

    first_above = first_time_above(entropy, ENTROPY_THRESHOLD)
    checks.append(make_check(
        "C: coupling creates entanglement (max entropy > %.2f)" % ENTROPY_MIN_PEAK,
        max(entropy) > ENTROPY_MIN_PEAK,
        "max entropy %.4f nats at t = %.1f; first above %.2f at t = %s"
        % (max(entropy), TIMES[entropy.index(max(entropy))], ENTROPY_THRESHOLD,
           "never" if first_above is None else "%.1f" % first_above)))

    block_error = max(max_abs_difference(blocks(sigma)[0], analytic_block_a_coupled(t))
                      for t, sigma in zip(TIMES, coupled["sigma"]))
    checks.append(make_check(
        "C: block A equals the normal-mode average (sigma_plus + sigma_minus)/2",
        block_error < EXACT_TOL,
        "max entry difference %.1e; limit %.0e" % (block_error, EXACT_TOL)))

    by_entropy = [value > EXACT_TOL for value in entropy]
    by_negativity = [value > LOGNEG_ZERO for value in negativity]
    disagreements = sum(a != b for a, b in zip(by_entropy, by_negativity))
    positive = [value for value, flag in zip(negativity, by_negativity) if flag]
    zero = [value for value, flag in zip(negativity, by_negativity) if not flag]
    checks.append(make_check(
        "C: log-negativity is positive exactly when the entropy is",
        disagreements == 0 and len(positive) > 0 and len(zero) > 0,
        "entropy > %.0e at %d times, E_N > %.0e at %d times, %d disagreements; "
        "E_N: smallest positive %.1e, largest zero-level %.1e"
        % (EXACT_TOL, sum(by_entropy), LOGNEG_ZERO, sum(by_negativity), disagreements,
           min(positive) if positive else float("nan"), max(zero) if zero else float("nan"))))

    identity_error = max(abs(math.cosh(e) - 2.0 * nu) for e, nu in zip(negativity, coupled["nu"]))
    checks.append(make_check(
        "C: pure-state identity cosh(E_N) = 2 nu links the two measures",
        identity_error < EXACT_TOL,
        "max |cosh(E_N) - 2 nu| = %.1e; limit %.0e" % (identity_error, EXACT_TOL)))

    sigma_peak = entangled_peak_state(closed)
    at_peak = [entropy_from_nu(local_symplectic_eigenvalue(sigma_peak)),
               log_negativity(sigma_peak), classical_mutual_information(sigma_peak)]
    expected = [closed["peak_entropy"], closed["peak_log_negativity"],
                closed["peak_mutual_information"]]
    grid_max = [max(entropy), max(negativity), max(coupled["mutual_information"])]
    peak_error = max(abs(a - b) for a, b in zip(at_peak, expected))
    overshoot = max(g - e for g, e in zip(grid_max, expected))
    checks.append(make_check(
        "C: peak values match the closed forms for tanh r = 2 - sqrt(3)",
        peak_error < EXACT_TOL and overshoot < EXACT_TOL,
        "at t = %.4f: entropy %.8f vs %.8f, E_N %.8f vs %.8f, I %.8f vs %.8f (limit %.0e); "
        "largest (grid maximum - closed form) = %.1e, must not be positive"
        % (closed["peak_time"], at_peak[0], expected[0], at_peak[1], expected[1],
           at_peak[2], expected[2], EXACT_TOL, overshoot)))

    exchange = [[0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0],
                [1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0]]
    exchange_error = max_abs_difference(flow_coupled(closed["revival_time"]), exchange)
    checks.append(make_check(
        "C: at t = pi/w- the flow is the exchange of the two particles",
        exchange_error < EXACT_TOL,
        "max |flow matrix - exchange| = %.1e at t = %.4f; limit %.0e"
        % (exchange_error, closed["revival_time"], EXACT_TOL)))

    fine_times = [T_MAX * i / (10 * (N_TIMES - 1)) for i in range(10 * (N_TIMES - 1) + 1)]
    fine_average = time_average([analytic_entropy_coupled(t) for t in fine_times])
    checks.append(make_check(
        "C: time-averaged entropy agrees with a ten times finer closed-form average",
        abs(time_average(entropy) - fine_average) < AVERAGE_TOL,
        "grid %.6f, finer grid %.6f, difference %.1e; limit %.0e"
        % (time_average(entropy), fine_average, abs(time_average(entropy) - fine_average),
           AVERAGE_TOL)))

    return checks


def checks_all_scenarios(data):
    """Properties every flow must have, and the flows themselves."""
    checks = []

    det_error = max(abs(value - 1.0 / 16.0) for s in data.values() for value in s["det_sigma"])
    checks.append(make_check(
        "A, B, C: det sigma stays 1/16 (pure state)",
        det_error < EXACT_TOL,
        "max |det sigma - 1/16| = %.1e; limit %.0e" % (det_error, EXACT_TOL)))

    nu_margin = min(value - 0.5 for s in data.values() for value in s["nu"])
    checks.append(make_check(
        "A, B, C: nu >= 1/2 at every time (uncertainty principle)",
        nu_margin >= -EXACT_TOL,
        "min (nu - 1/2) = %.1e; must not be below -%.0e" % (nu_margin, EXACT_TOL)))

    flow_errors = [max_abs_difference(scenario["flow"](MC_TIME),
                                      integrated_flow(scenario["force"], MC_TIME, RK4_STEPS))
                   for scenario in SCENARIOS]
    checks.append(make_check(
        "A, B, C: flow matrix S(t) agrees with Runge-Kutta integration of Hamilton's equations",
        max(flow_errors) < EXACT_TOL,
        "max entry difference at t = %.1f: %.1e (A), %.1e (B), %.1e (C); limit %.0e"
        % (MC_TIME, flow_errors[0], flow_errors[1], flow_errors[2], EXACT_TOL)))

    return checks


def check_monte_carlo(mc):
    return make_check(
        "C: Monte Carlo ensemble covariance matches sigma(t*) entry by entry",
        (mc["max_abs_error"] < MC_TOL
         and mc["max_error_in_standard_errors"] < MC_MAX_STANDARD_ERRORS),
        "max |difference| = %.4f (limit %.2f); at most %.1f standard errors (limit %.0f)"
        % (mc["max_abs_error"], MC_TOL, mc["max_error_in_standard_errors"],
           MC_MAX_STANDARD_ERRORS))


# -------------------------------------------------------------------- assembly

def build():
    data = {scenario["key"]: scenario_series(scenario) for scenario in SCENARIOS}
    free, traps, coupled = data["free"], data["traps"], data["coupled"]
    closed = closed_forms_coupled()

    flow_at_t_star = flow_coupled(MC_TIME)
    mc = monte_carlo(flow_at_t_star, VACUUM_PAIR, evolve_covariance(flow_at_t_star, VACUUM_PAIR))

    checks = (checks_one_body(free, traps, closed) + checks_coupled(coupled, closed)
              + checks_all_scenarios(data) + [check_monte_carlo(mc)])

    entropy = coupled["entropy"]
    results = {
        "max_entropy_free": max(free["entropy"]),
        "max_entropy_traps": max(traps["entropy"]),
        "max_log_negativity_free": max(free["log_negativity"]),
        "max_log_negativity_traps": max(traps["log_negativity"]),
        "max_abs_mutual_information_free": max(abs(v) for v in free["mutual_information"]),
        "max_abs_mutual_information_traps": max(abs(v) for v in traps["mutual_information"]),
        "width_free_initial": free["width"][0],
        "width_free_final": free["width"][-1],
        "max_entropy_coupled": max(entropy),
        "time_of_max_entropy_coupled": TIMES[entropy.index(max(entropy))],
        "entropy_threshold": ENTROPY_THRESHOLD,
        "first_time_entropy_above_threshold_coupled": first_time_above(entropy, ENTROPY_THRESHOLD),
        "time_averaged_entropy_coupled": time_average(entropy),
        "max_log_negativity_coupled": max(coupled["log_negativity"]),
        "max_mutual_information_coupled": max(coupled["mutual_information"]),
        "closed_form_peak_time_coupled": closed["peak_time"],
        "closed_form_peak_entropy_coupled": closed["peak_entropy"],
        "closed_form_peak_log_negativity_coupled": closed["peak_log_negativity"],
        "closed_form_peak_mutual_information_coupled": closed["peak_mutual_information"],
        "closed_form_revival_time_coupled": closed["revival_time"],
        "monte_carlo_max_abs_error": mc["max_abs_error"],
        "monte_carlo_max_error_in_standard_errors": mc["max_error_in_standard_errors"],
    }

    series = {"t": TIMES}
    for scenario in SCENARIOS:
        key = scenario["key"]
        for quantity in ["width", "nu", "entropy", "log_negativity",
                         "mutual_information", "det_sigma"]:
            series[quantity + "_" + key] = data[key][quantity]
    series["monte_carlo_entry"] = mc["entry"]
    series["monte_carlo_sigma_exact"] = mc["exact"]
    series["monte_carlo_sigma_estimate"] = mc["estimate"]
    series["monte_carlo_standard_error"] = mc["standard_error"]

    params = {
        "units": "hbar = m = 1; entropies in nats",
        "t_max": T_MAX,
        "n_times": N_TIMES,
        "free": {"sigma0_diagonal": [0.5, 0.5, 0.5, 0.5]},
        "traps": {"w1": TRAP_W1, "w2": TRAP_W2, "sigma0_diagonal": [0.2, 1.25, 0.5, 0.5]},
        "coupled": {"w": COUPLED_W, "k": COUPLED_K, "w_plus": W_PLUS, "w_minus": W_MINUS,
                    "sigma0_diagonal": [0.5, 0.5, 0.5, 0.5]},
        "monte_carlo": {"samples": MC_SAMPLES, "seed": MC_SEED, "t_star": MC_TIME},
        "rk4_steps": RK4_STEPS,
        "tolerances": {"exact": EXACT_TOL, "log_negativity_zero": LOGNEG_ZERO,
                       "time_average": AVERAGE_TOL, "monte_carlo": MC_TOL,
                       "monte_carlo_standard_errors": MC_MAX_STANDARD_ERRORS},
    }

    return {
        "model": MODEL,
        "title": TITLE,
        "claim": CLAIM,
        "params": params,
        "results": results,
        "series": series,
        "checks": checks,
        "all_passed": all(check["passed"] for check in checks),
    }


# --------------------------------------------------------------------- report

def number(value):
    """Fixed point for ordinary numbers, scientific notation for rounding-level ones."""
    if value == 0.0 or abs(value) >= 1e-4:
        return "%.4f" % value
    return "%.1e" % value


def wrap(text, indent="", width=96):
    """Break text at spaces so that no line is longer than the width."""
    lines, current = [], indent
    for word in text.split():
        if len(current) + len(word) > width and current != indent:
            lines.append(current.rstrip())
            current = indent
        current += word + " "
    lines.append(current.rstrip())
    return lines


def table(header, rows):
    """Fixed-width table: first column left-aligned, the rest right-aligned."""
    widths = [max(len(cell) for cell in column) for column in zip(header, *rows)]
    lines = []
    for row in [header] + rows:
        cells = [row[0].ljust(widths[0])] + [cell.rjust(w) for cell, w in zip(row[1:], widths[1:])]
        lines.append("  " + "  ".join(cells))
    return lines


def report(output):
    results, series = output["results"], output["series"]
    lines = [MODEL + "  " + TITLE, ""]
    lines += wrap(CLAIM) + [""]

    lines += [
        "Parameters",
        "  units              hbar = m = 1; entropies and log-negativity in nats",
        "  time grid          t = 0 to %g, %d points" % (T_MAX, N_TIMES),
        "  A free flight      H = p1^2/2 + p2^2/2; sigma(0) = diag(1/2, 1/2, 1/2, 1/2)",
        "  B separate traps   w1 = %g, w2 = %g; sigma(0) = diag(0.2, 1.25, 1/2, 1/2)"
        % (TRAP_W1, TRAP_W2),
        "  C linear coupling  w = %g, k = %g, so w+ = %.6f, w- = %.6f; sigma(0) as in A"
        % (COUPLED_W, COUPLED_K, W_PLUS, W_MINUS),
        "  Monte Carlo        %d classical trajectories, seed %d, t* = %g"
        % (MC_SAMPLES, MC_SEED, MC_TIME),
        "  tolerances         %.0e exact quantities; %.0e zero level of E_N; %.0e time average;"
        % (EXACT_TOL, LOGNEG_ZERO, AVERAGE_TOL),
        "                     Monte Carlo %.2f absolute and %.0f standard errors"
        % (MC_TOL, MC_MAX_STANDARD_ERRORS),
        ""]

    lines.append("Summary over the time grid "
                 "(E_N log-negativity, I classical mutual information)")
    rows = []
    for scenario in SCENARIOS:
        key = scenario["key"]
        widths = series["width_" + key]
        rows.append([scenario["label"],
                     number(max(series["entropy_" + key])),
                     number(max(series["log_negativity_" + key])),
                     number(max(abs(v) for v in series["mutual_information_" + key])),
                     "%.1e" % max(abs(v - 1.0 / 16.0) for v in series["det_sigma_" + key]),
                     "%.4f" % min(widths), "%.4f" % max(widths)])
    lines += table(["scenario", "max entropy", "max E_N", "max |I|", "max |det-1/16|",
                    "min width", "max width"], rows)
    lines += ["  E_N near 1e-8 in A and B is rounding in the formula's square root, not entanglement;",
              "  values below %.0e count as zero." % LOGNEG_ZERO,
              ""]

    lines.append("Time series, every tenth grid point (width = sqrt(sigma_x1x1))")
    rows = []
    for i in range(0, N_TIMES, 10):
        rows.append(["%.1f" % series["t"][i],
                     "%.4f" % series["width_free"][i], "%.1e" % series["entropy_free"][i],
                     "%.4f" % series["width_traps"][i], "%.1e" % series["entropy_traps"][i],
                     "%.4f" % series["width_coupled"][i], "%.4f" % series["entropy_coupled"][i],
                     "%.4f" % series["log_negativity_coupled"][i],
                     "%.4f" % series["mutual_information_coupled"][i]])
    lines += table(["t", "width A", "entropy A", "width B", "entropy B", "width C", "entropy C",
                    "E_N C", "I C"], rows)
    lines.append("")

    first_above = results["first_time_entropy_above_threshold_coupled"]
    lines.append("Scenario C headline numbers")
    lines += table(
        ["quantity", "grid maximum", "closed-form peak"],
        [["entropy (nats)", "%.4f" % results["max_entropy_coupled"],
          "%.4f" % results["closed_form_peak_entropy_coupled"]],
         ["log-negativity E_N", "%.4f" % results["max_log_negativity_coupled"],
          "%.4f = ln(3)/2" % results["closed_form_peak_log_negativity_coupled"]],
         ["classical mutual information I", "%.4f" % results["max_mutual_information_coupled"],
          "%.4f = ln(4/3)" % results["closed_form_peak_mutual_information_coupled"]]])
    lines += [
        "  All peaks are equally high; the first is at t = %.4f and the grid comes closest at t = %.1f."
        % (results["closed_form_peak_time_coupled"], results["time_of_max_entropy_coupled"]),
        "  Entropy first exceeds %.2f at t = %s."
        % (ENTROPY_THRESHOLD, "never" if first_above is None else "%.1f" % first_above),
        "  Time-averaged entropy over t = 0 to %g: %.3f nats."
        % (T_MAX, results["time_averaged_entropy_coupled"]),
        "  The state is a product state again at t = %.4f (pi/w-) and its multiples."
        % results["closed_form_revival_time_coupled"],
        ""]

    lines.append("Monte Carlo, scenario C at t* = %g: classical ensemble against sigma(t*)" % MC_TIME)
    rows = [[entry, "%.4f" % exact, "%.4f" % estimate, "%+.4f" % (estimate - exact), "%.4f" % se]
            for entry, exact, estimate, se in zip(
                series["monte_carlo_entry"], series["monte_carlo_sigma_exact"],
                series["monte_carlo_sigma_estimate"], series["monte_carlo_standard_error"])]
    lines += table(["entry", "sigma(t*)", "ensemble", "difference", "std error"], rows)
    lines.append("")

    lines.append("Checks")
    for check in output["checks"]:
        lines.append("  %s  %s" % ("PASS" if check["passed"] else "FAIL", check["name"]))
        lines += wrap(check["detail"], indent="        ")
    passed = sum(check["passed"] for check in output["checks"])
    lines += ["  %d of %d checks passed" % (passed, len(output["checks"])), ""]

    lines.append("What this does not show")
    lines += ["  " + line for line in NOT_SHOWN]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=MODEL + ": " + TITLE)
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the text report")
    args = parser.parse_args()

    output = build()
    if args.json:
        print(json.dumps(output, allow_nan=False))
    else:
        print(report(output))
    return 0 if output["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
