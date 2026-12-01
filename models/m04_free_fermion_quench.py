#!/usr/bin/env python3
"""m04 - Kinetic-only quantum dynamics spreads mode entanglement ballistically.

Claim
-----
Fermions on a ring evolve under a purely kinetic Hamiltonian: nearest-neighbour
hopping and no interactions.  They start in a product state of site occupations
(the Neel state), in which no region is entangled with any other.  The
entanglement entropy between a block of sites and the rest of the ring then
grows linearly in time and bends over toward its maximum, as if carried by
pairs of quasi-particles flying apart at the group velocity.  This is
entanglement between spatial regions (modes).  The many-body state remains a
single Slater determinant, so nothing here is entanglement between
distinguishable particles.

Model (hbar = 1, lattice spacing = 1; with J = 1, time is in units of 1/J)
--------------------------------------------------------------------------
    H = -J sum_j (cdag_j c_{j+1} + h.c.)      ring of L = 96 sites, J = 1

This is the lattice kinetic energy, with band e_k = -2 J cos k.  Initial state:
sites 0, 2, 4, ... occupied (L/2 = 48 fermions).  In the Heisenberg picture
c_j(t) = sum_m U_jm(t) c_m, where U(t) = exp(-i h t) and h is the L x L hopping
matrix.  On the ring

    U_jm(t) = (1/L) sum_k exp(i k (j - m)) exp(-i e_k t),    k = 2 pi q / L,

which depends only on j - m.  The equal-time correlation matrix is

    C_jl(t) = <cdag_j(t) c_l(t)> = sum over occupied m of conj(U_jm) U_lm.

The state is Gaussian (Wick's theorem holds at all times), so the reduced
density matrix of a block A of l = 16 adjacent sites is fixed by the l x l
restriction C_A, and its Renyi-2 entropy, in nats, is

    S2 = -ln Tr rho_A^2 = -ln det(C_A^2 + (1 - C_A)^2).

Quasi-particle picture
----------------------
In momentum space the Neel state is a product over pairs of modes (k, k + pi);
each pair shares one fermion in an equal superposition.  The two modes move
with opposite group velocities, v_k = de_k/dk = 2 J sin k and -v_k.  A pair
adds ln 2 to the entropy while one member is inside the block and the other
outside, which gives

    S2(t) ~ ln 2 * (1/2pi) * integral_{-pi}^{pi} dk min(2 |v_k| t, l)
          = (8 ln 2 / pi) J t  while 4 J t <= l,  and tends to l ln 2 at late times.

Exact and approximate
---------------------
Exact up to rounding, for this finite ring: U(t), C_A(t) and S2(t).  The script
confirms the momentum-sum formula for U against direct integration of the
lattice Schroedinger equation, the determinant formula against the full
many-body state of a small ring (L = 8, 256 basis states), and that the block
and the rest of the ring have equal entropy, as a pure state requires.
Approximate: the quasi-particle formula, which is asymptotic (large l and t at
fixed t / l).  For l = 16 the exact S2 lies 0.11 to 0.20 nats below it for
1 <= t <= 12: 8% at t = 1, less than 3% from t = 3 on.  Its k-integral is done
by the midpoint rule (error below 1e-6 nats).

Limitations
-----------
Finite ring: once 4 J t reaches L - l (t = 20 here) the two members of a pair,
going round the ring in opposite directions, can both be inside the block
again.  S2 then turns down, having peaked near 10.2 (92% of l ln 2), so this
ring never shows full saturation.  The run ends at t = 12, at 88% of l ln 2.
Only the Renyi-2 entropy is computed, only for a Gaussian state, and only
between regions of identical fermions.  No parameter was shrunk for speed; the
script runs in a second or two.

Usage:  python3 models/m04_free_fermion_quench.py [--json]
"""

import argparse
import cmath
import json
import math
import sys

MODEL = "m04"
TITLE = "Kinetic-only quantum dynamics spreads mode entanglement ballistically"
CLAIM_LINES = [
    "In a quantum system whose Hamiltonian is purely kinetic (nearest-neighbour hopping, no",
    "interactions), a product state across lattice sites develops entanglement between spatial",
    "regions. The Renyi-2 entropy of a block grows linearly in time and then bends over toward",
    "its maximum, as if carried by pairs of freely moving quasi-particles. Kinetic dynamics",
    "carries entanglement between regions (modes), even though it creates none between",
    "distinguishable particles: the state stays a single Slater determinant.",
]
NOT_SHOWN_LINES = [
    "Entanglement between distinguishable particles: the state stays one Slater determinant.",
    "Non-Gaussian or interaction-generated entanglement: Wick's theorem holds throughout.",
    "The von Neumann entropy, beyond the fact that Renyi-2 is a lower bound on it.",
    "Full saturation or the thermodynamic limit: the ring is finite and the run ends below l ln 2.",
]

# Parameters (hbar = 1, lattice spacing = 1; with J = 1, time is in units of 1/J).
RING_SITES = 96                # L
HOPPING = 1.0                  # J
BLOCK_SITES = 16               # l; the block A is sites 0 .. l-1
TIME_STEP = 0.5
N_TIMES = 25                   # t = 0, 0.5, ..., 12
FIT_WINDOW = (1.0, 3.0)        # linear regime used for the fitted growth rate
COMPARE_WINDOW = (1.0, 12.0)   # where the exact entropy is compared with the quasi-particle curve
LATE_WINDOW = (9.0, 12.0)      # used only to quote the late growth rate
QUADRATURE_POINTS = 20000      # midpoint rule for the quasi-particle integral
COMPLEMENT_CHECK_STEPS = (4, 8, 24)   # time steps (t = 2, 4, 12) of the pure-state check

# Exact many-body cross-check on a ring small enough to store the whole state.
SMALL_RING_SITES = 8           # 2^8 = 256 basis states
SMALL_BLOCK_SITES = 3
SMALL_RING_N_TIMES = 9         # t = 0, 0.5, ..., 4

# A 3 x 3 matrix whose first pivot is zero, so that elimination has to swap rows once.
# Cofactor expansion along the first row:
#   det = 0 * (0*0 - 1*4) - 1 * (1j*0 - 1*2) + 2 * (1j*4 - 0*2) = 2 + 8j
PIVOT_TEST_MATRIX = [[0j, 1 + 0j, 2 + 0j],
                     [1j, 0j, 1 + 0j],
                     [2 + 0j, 4 + 0j, 0j]]
PIVOT_TEST_DETERMINANT = 2 + 8j

# Tolerances.  The first four are set by the specification.
ZERO_ENTROPY_TOL = 1e-10
PARTICLE_NUMBER_TOL = 1e-9
QUASIPARTICLE_TOL = 0.15
SLOPE_TOL = 0.10
# The midpoint rule is second order in h = 2 pi / N.  For this integrand (kinks where the min()
# switches) its error is at most about (ln 2 / 2 pi) (pi/3 + 2) J t h^2, which is 4e-7 at t = 12.
QUADRATURE_TOL = 1e-6
# Two exact routes to the same number must agree to rounding.
ROUNDING_TOL = 1e-10
SERIES_CUTOFF = 1e-20          # a Taylor series stops when every term is below this


# ---------------------------------------------------------------------------
# Free-fermion dynamics on the ring
# ---------------------------------------------------------------------------

def neel_sites(n_sites):
    """Initially occupied sites: 0, 2, 4, ..."""
    return list(range(0, n_sites, 2))


def propagator_column(n_sites, hopping, t):
    """u_d(t) = (1/L) sum_k exp(i k d) exp(-i e_k t), with e_k = -2 J cos k and k = 2 pi q / L.

    U_jm(t) = u_{(j - m) mod L}(t) is the amplitude for a fermion to go from site m to site j.
    """
    column = []
    for d in range(n_sites):
        total = 0j
        for q in range(n_sites):
            k = 2.0 * math.pi * q / n_sites
            e_k = -2.0 * hopping * math.cos(k)
            total += cmath.exp(1j * k * d) * cmath.exp(-1j * e_k * t)
        column.append(total / n_sites)
    return column


def correlation(u, occupied, i, j):
    """C_ij(t) = <cdag_i(t) c_j(t)> = sum over occupied m of conj(U_im) U_jm."""
    n_sites = len(u)
    total = 0j
    for m in occupied:
        total += u[(i - m) % n_sites].conjugate() * u[(j - m) % n_sites]
    return total


def correlation_block(u, occupied, sites):
    """Restriction of C(t) to the given sites."""
    return [[correlation(u, occupied, i, j) for j in sites] for i in sites]


def particle_number(u, occupied):
    """Tr C(t), summed over every site of the ring."""
    return math.fsum(correlation(u, occupied, i, i).real for i in range(len(u)))


# ---------------------------------------------------------------------------
# Renyi-2 entropy of a Gaussian fermionic state
# ---------------------------------------------------------------------------

def matrix_product(a, b):
    n = len(a)
    product = [[0j] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                product[i][j] += a[i][k] * b[k][j]
    return product


def determinant(matrix):
    """Determinant by Gaussian elimination with partial pivoting (complex entries).

    The matrices that the entropy formula feeds in are Hermitian with eigenvalues between 1/2
    and 1, so no pivot is ever zero, and in this run partial pivoting never swaps their rows.
    The pivoting is therefore tested separately on PIVOT_TEST_MATRIX.
    """
    a = [list(row) for row in matrix]
    n = len(a)
    det = 1.0 + 0.0j
    for col in range(n):
        pivot_row = col
        for row in range(col + 1, n):
            if abs(a[row][col]) > abs(a[pivot_row][col]):
                pivot_row = row
        if a[pivot_row][col] == 0:
            return 0j
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            det = -det
        det *= a[col][col]
        for row in range(col + 1, n):
            factor = a[row][col] / a[col][col]
            for k in range(col + 1, n):
                a[row][k] -= factor * a[col][k]
    return det


def renyi2_entropy(c_block):
    """S2 = -ln Tr rho_A^2 = -ln det(C_A^2 + (1 - C_A)^2).

    Each eigenvalue nu of C_A is the occupation of one independent mode of the block, whose
    state diag(nu, 1 - nu) has purity nu^2 + (1 - nu)^2; the determinant multiplies them.
    """
    n = len(c_block)
    one_minus_c = [[(1.0 if i == j else 0.0) - c_block[i][j] for j in range(n)] for i in range(n)]
    c_squared = matrix_product(c_block, c_block)
    one_minus_c_squared = matrix_product(one_minus_c, one_minus_c)
    summed = [[c_squared[i][j] + one_minus_c_squared[i][j] for j in range(n)] for i in range(n)]
    purity = determinant(summed).real
    return -math.log(purity) + 0.0   # "+ 0.0" turns the -0.0 of an exactly pure state into 0.0


def block_entropy(n_sites, hopping, sites, t):
    """Renyi-2 entropy at time t of the given sites after the Neel quench."""
    u = propagator_column(n_sites, hopping, t)
    return renyi2_entropy(correlation_block(u, neel_sites(n_sites), sites))


# ---------------------------------------------------------------------------
# Quasi-particle prediction
# ---------------------------------------------------------------------------

def quasiparticle_entropy(t, hopping, block_sites):
    """S2(t) = ln 2 * (1/2pi) * integral_{-pi}^{pi} dk min(2 |v_k| t, l), with v_k = 2 J sin k.

    Midpoint rule.  2 |v_k| t = 4 J |sin k| t is how far apart a pair (k, k + pi) has moved.
    """
    dk = 2.0 * math.pi / QUADRATURE_POINTS
    integrand = []
    for n in range(QUADRATURE_POINTS):
        k = -math.pi + (n + 0.5) * dk
        group_velocity = 2.0 * hopping * math.sin(k)
        integrand.append(min(2.0 * abs(group_velocity) * t, block_sites))
    return math.log(2.0) * math.fsum(integrand) * dk / (2.0 * math.pi)


def quasiparticle_entropy_closed_form(t, hopping, block_sites):
    """The same integral done by hand, with x = 4 J t the largest pair separation.

    x <= l:  (2 ln 2 / pi) x  =  (8 ln 2 / pi) J t
    x >  l:  (2 ln 2 / pi) [x (1 - cos k*) + l (pi/2 - k*)],  where sin k* = l / x
    """
    x = 4.0 * hopping * t
    prefactor = 2.0 * math.log(2.0) / math.pi
    if x <= block_sites:
        return prefactor * x
    k_star = math.asin(block_sites / x)
    return prefactor * (x * (1.0 - math.cos(k_star)) + block_sites * (math.pi / 2.0 - k_star))


def fitted_slope(xs, ys):
    """Least-squares slope of ys against xs."""
    x_mean = math.fsum(xs) / len(xs)
    y_mean = math.fsum(ys) / len(ys)
    covariance = math.fsum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys))
    variance = math.fsum((x - x_mean) ** 2 for x in xs)
    return covariance / variance


# ---------------------------------------------------------------------------
# Second methods: direct integration of the Schroedinger equation
# ---------------------------------------------------------------------------

def taylor_step(apply_h, state, dt):
    """exp(-i H dt)|state> = sum_n (-i dt H)^n / n! |state>, summed until the terms vanish.

    Uses only the action of H on a vector: no momentum sum and no Wick's theorem.
    """
    total = list(state)
    term = list(state)
    n = 0
    while max(abs(x) for x in term) > SERIES_CUTOFF:
        n += 1
        term = [-1j * dt / n * x for x in apply_h(term)]
        total = [a + b for a, b in zip(total, term)]
    return total


def states_on_time_grid(apply_h, state, dt, n_times):
    """|state(t)> at t = 0, dt, 2 dt, ..."""
    states = [state]
    for _ in range(n_times - 1):
        state = taylor_step(apply_h, state, dt)
        states.append(state)
    return states


def apply_hopping_one_particle(amplitudes, hopping):
    """(h v)_j = -J (v_{j-1} + v_{j+1}) on the ring."""
    n_sites = len(amplitudes)
    return [-hopping * (amplitudes[j - 1] + amplitudes[(j + 1) % n_sites]) for j in range(n_sites)]


def is_occupied(bits, site):
    return ((bits >> site) & 1) == 1


def apply_hopping_many_body(psi, n_sites, hopping):
    """H|psi> for H = -J sum_j (cdag_j c_{j+1} + h.c.) on a ring, in the occupation basis.

    The basis index is the bit pattern of occupations (bit j is site j) and stands for
    cdag_j1 cdag_j2 ... |vacuum> with j1 < j2 < ...  Moving a fermion between sites a and b
    costs a factor (-1)^(number of fermions strictly between them); only the bond that
    closes the ring, between sites L-1 and 0, has anything in between.
    """
    result = [0j] * len(psi)
    for bits, amplitude in enumerate(psi):
        if amplitude == 0:
            continue
        for a in range(n_sites):
            b = (a + 1) % n_sites
            if is_occupied(bits, a) == is_occupied(bits, b):
                continue   # both empty or both full: nothing can hop on this bond
            n_between = 0
            for site in range(min(a, b) + 1, max(a, b)):
                if is_occupied(bits, site):
                    n_between += 1
            sign = -1.0 if n_between % 2 else 1.0
            hopped = bits ^ (1 << a) ^ (1 << b)
            result[hopped] += -hopping * sign * amplitude
    return result


def renyi2_from_state(psi, block_sites):
    """-ln Tr rho_A^2 from the full state, with A the first block_sites sites.

    A is the low bits of the basis index, so rho_A(a, a') = sum_b psi(a, b) conj(psi(a', b)).
    """
    dim_a = 1 << block_sites
    dim_b = len(psi) // dim_a
    purity_terms = []
    for a1 in range(dim_a):
        for a2 in range(dim_a):
            rho = 0j
            for b in range(dim_b):
                rho += psi[a1 + (b << block_sites)] * psi[a2 + (b << block_sites)].conjugate()
            purity_terms.append(abs(rho) ** 2)
    return -math.log(math.fsum(purity_terms)) + 0.0


# ---------------------------------------------------------------------------
# Runs
# ---------------------------------------------------------------------------

def time_grid(n_times):
    return [TIME_STEP * n for n in range(n_times)]


def run_main_ring(times):
    """Renyi-2 entropy of the block and total particle number on the L = 96 ring."""
    occupied = neel_sites(RING_SITES)
    entropy, particle_numbers = [], []
    for t in times:
        u = propagator_column(RING_SITES, HOPPING, t)
        entropy.append(renyi2_entropy(correlation_block(u, occupied, range(BLOCK_SITES))))
        particle_numbers.append(particle_number(u, occupied))
    return entropy, particle_numbers


def complement_mismatch(times, entropy):
    """Largest |S2(block) - S2(rest of the ring)|; a pure state makes the two equal."""
    rest_of_ring = range(BLOCK_SITES, RING_SITES)
    worst = 0.0
    for n in COMPLEMENT_CHECK_STEPS:
        entropy_of_rest = block_entropy(RING_SITES, HOPPING, rest_of_ring, times[n])
        worst = max(worst, abs(entropy[n] - entropy_of_rest))
    return worst


def propagator_mismatch(times):
    """Largest |u_d(t)| difference between the momentum sum and real-space integration."""

    def apply_h(amplitudes):
        return apply_hopping_one_particle(amplitudes, HOPPING)

    one_particle_on_site_0 = [1.0 + 0.0j] + [0j] * (RING_SITES - 1)
    real_space = states_on_time_grid(apply_h, one_particle_on_site_0, TIME_STEP, len(times))
    worst = 0.0
    for t, u_real_space in zip(times, real_space):
        u = propagator_column(RING_SITES, HOPPING, t)
        for d in range(RING_SITES):
            worst = max(worst, abs(u[d] - u_real_space[d]))
    return worst


def run_small_ring(times):
    """Renyi-2 entropy on the small ring: determinant formula, and from the full state."""

    def apply_h(psi):
        return apply_hopping_many_body(psi, SMALL_RING_SITES, HOPPING)

    neel_bits = 0
    for site in neel_sites(SMALL_RING_SITES):
        neel_bits += 1 << site
    psi_start = [0j] * (1 << SMALL_RING_SITES)
    psi_start[neel_bits] = 1.0 + 0.0j
    states = states_on_time_grid(apply_h, psi_start, TIME_STEP, len(times))

    block = range(SMALL_BLOCK_SITES)
    by_determinant = [block_entropy(SMALL_RING_SITES, HOPPING, block, t) for t in times]
    by_full_state = [renyi2_from_state(psi, SMALL_BLOCK_SITES) for psi in states]
    return by_determinant, by_full_state


def window_points(times, values, window):
    """The times inside the closed window, and the values at those times."""
    inside = [n for n, t in enumerate(times) if window[0] <= t <= window[1]]
    return [times[n] for n in inside], [values[n] for n in inside]


def largest_relative_deviation(times, entropy, prediction, window):
    """max |S2 - S2_qp| / S2_qp inside the window, and the time at which it occurs."""
    window_times, window_entropy = window_points(times, entropy, window)
    _, window_prediction = window_points(times, prediction, window)
    deviations = [abs(s - p) / p for s, p in zip(window_entropy, window_prediction)]
    worst = deviations.index(max(deviations))
    return deviations[worst], window_times[worst]


def compute():
    """All numbers of the model: headline scalars and plottable series."""
    times = time_grid(N_TIMES)
    entropy, particle_numbers = run_main_ring(times)
    entropy_no_hopping = [block_entropy(RING_SITES, 0.0, range(BLOCK_SITES), t) for t in times]
    prediction = [quasiparticle_entropy(t, HOPPING, BLOCK_SITES) for t in times]
    closed_form = [quasiparticle_entropy_closed_form(t, HOPPING, BLOCK_SITES) for t in times]
    small_times = time_grid(SMALL_RING_N_TIMES)
    small_determinant, small_full_state = run_small_ring(small_times)

    fit_times, fit_entropy = window_points(times, entropy, FIT_WINDOW)
    late_times, late_entropy = window_points(times, entropy, LATE_WINDOW)
    deviation, deviation_time = largest_relative_deviation(
        times, entropy, prediction, COMPARE_WINDOW)
    entropy_bound = BLOCK_SITES * math.log(2.0)

    results = {
        "entropy_at_t0": entropy[0],
        "entropy_at_t_max": entropy[-1],
        "entropy_quasiparticle_at_t_max": prediction[-1],
        "entropy_min": min(entropy),
        "entropy_max": max(entropy),
        "entropy_bound": entropy_bound,
        "fraction_of_bound_at_t_max": entropy[-1] / entropy_bound,
        "growth_rate_fitted": fitted_slope(fit_times, fit_entropy),
        "growth_rate_quasiparticle": 8.0 * math.log(2.0) * HOPPING / math.pi,
        "growth_rate_late": fitted_slope(late_times, late_entropy),
        "linear_regime_ends_at_t": BLOCK_SITES / (4.0 * HOPPING),
        "max_relative_deviation": deviation,
        "max_relative_deviation_time": deviation_time,
        "max_entropy_without_hopping": max(abs(s) for s in entropy_no_hopping),
        "max_particle_number_error": max(abs(n - RING_SITES / 2) for n in particle_numbers),
        "max_quadrature_error": max(abs(p - c) for p, c in zip(prediction, closed_form)),
        "max_propagator_mismatch": propagator_mismatch(times),
        "max_small_ring_mismatch": max(
            abs(d - f) for d, f in zip(small_determinant, small_full_state)),
        "max_complement_mismatch": complement_mismatch(times, entropy),
        "determinant_test_error": abs(determinant(PIVOT_TEST_MATRIX) - PIVOT_TEST_DETERMINANT),
    }
    series = {
        "t": times,
        "renyi2": entropy,
        "renyi2_quasiparticle": prediction,
        "renyi2_no_hopping": entropy_no_hopping,
        "particle_number": particle_numbers,
        "small_ring_t": small_times,
        "small_ring_renyi2_determinant": small_determinant,
        "small_ring_renyi2_full_state": small_full_state,
    }
    return results, series


def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def specified_checks(results):
    """The six checks listed in the specification."""
    start = abs(results["entropy_at_t0"])
    number_error = results["max_particle_number_error"]
    lowest, highest = results["entropy_min"], results["entropy_max"]
    bound = results["entropy_bound"]
    deviation = results["max_relative_deviation"]
    slope, rate = results["growth_rate_fitted"], results["growth_rate_quasiparticle"]
    frozen = results["max_entropy_without_hopping"]
    return [
        make_check(
            "entropy is zero at t = 0",
            start < ZERO_ENTROPY_TOL,
            f"|S2(0)| = {start:.1e}, required < {ZERO_ENTROPY_TOL:.0e}"),
        make_check(
            "particle number is conserved",
            number_error < PARTICLE_NUMBER_TOL,
            f"max over t of |Tr C(t) - L/2| = {number_error:.1e}, required <"
            f" {PARTICLE_NUMBER_TOL:.0e} (L/2 = {RING_SITES // 2})"),
        make_check(
            "entropy stays within 0 <= S2 <= l ln 2",
            lowest > -ZERO_ENTROPY_TOL and highest <= bound,
            f"min S2 = {lowest:.1e} (rounding allowance {ZERO_ENTROPY_TOL:.0e}),"
            f" max S2 = {highest:.6f}, l ln 2 = {bound:.6f}"),
        make_check(
            "exact entropy within 15% of the quasi-particle prediction for 1 <= t <= 12",
            deviation < QUASIPARTICLE_TOL,
            f"max |S2 - S2_qp| / S2_qp = {100 * deviation:.2f}% at"
            f" t = {results['max_relative_deviation_time']:g},"
            f" required < {100 * QUASIPARTICLE_TOL:.0f}%"),
        make_check(
            "early growth rate within 10% of 8 ln 2 J / pi",
            abs(slope - rate) < SLOPE_TOL * rate,
            f"slope over {FIT_WINDOW[0]:g} <= t <= {FIT_WINDOW[1]:g} is {slope:.6f},"
            f" 8 ln 2 J / pi = {rate:.6f}: {100 * (slope - rate) / rate:+.2f}%,"
            f" required within {100 * SLOPE_TOL:.0f}%"),
        make_check(
            "without hopping (J = 0) no entanglement appears",
            frozen < ZERO_ENTROPY_TOL,
            f"max over t of |S2| with J = 0 is {frozen:.1e}, required < {ZERO_ENTROPY_TOL:.0e}"),
    ]


def independent_checks(results):
    """Checks beyond the specification: each redoes one step by an independent route."""
    quadrature_error = results["max_quadrature_error"]
    propagator_error = results["max_propagator_mismatch"]
    small_ring_error = results["max_small_ring_mismatch"]
    complement_error = results["max_complement_mismatch"]
    determinant_error = results["determinant_test_error"]
    complement_times = ", ".join(f"{TIME_STEP * n:g}" for n in COMPLEMENT_CHECK_STEPS)
    return [
        make_check(
            "quasi-particle integral: midpoint rule agrees with the closed form",
            quadrature_error < QUADRATURE_TOL,
            f"max over t of |midpoint rule - closed form| = {quadrature_error:.1e} nats,"
            f" required < {QUADRATURE_TOL:.0e}"),
        make_check(
            "propagator: momentum sum agrees with integrating i du/dt = h u in real space",
            propagator_error < ROUNDING_TOL,
            f"max over t and d of |u_d (momentum sum) - u_d (real space)| ="
            f" {propagator_error:.1e}, required < {ROUNDING_TOL:.0e}"),
        make_check(
            "determinant formula agrees with the full many-body state on a small ring",
            small_ring_error < ROUNDING_TOL,
            f"L = {SMALL_RING_SITES}, block of {SMALL_BLOCK_SITES}:"
            f" max |S2 (determinant) - S2 (full state)| = {small_ring_error:.1e},"
            f" required < {ROUNDING_TOL:.0e}"),
        make_check(
            "block and rest of the ring have equal entropy, as a pure state requires",
            complement_error < ROUNDING_TOL,
            f"t = {complement_times}: max |S2 ({BLOCK_SITES} sites) -"
            f" S2 (other {RING_SITES - BLOCK_SITES} sites)| = {complement_error:.1e},"
            f" required < {ROUNDING_TOL:.0e}"),
        make_check(
            "determinant routine reproduces a hand-computed 3 x 3 case that needs a row swap",
            determinant_error < ROUNDING_TOL,
            f"|determinant - ({PIVOT_TEST_DETERMINANT.real:g}{PIVOT_TEST_DETERMINANT.imag:+g}j)|"
            f" = {determinant_error:.1e}, required < {ROUNDING_TOL:.0e}"),
    ]


def run_model():
    """Run everything and return the report as one JSON-ready dictionary."""
    results, series = compute()
    checks = specified_checks(results) + independent_checks(results)
    params = {
        "ring_sites": RING_SITES,
        "hopping": HOPPING,
        "block_sites": BLOCK_SITES,
        "n_fermions": len(neel_sites(RING_SITES)),
        "initial_state": "Neel: sites 0, 2, 4, ... occupied",
        "time_step": TIME_STEP,
        "t_max": series["t"][-1],
        "fit_window": list(FIT_WINDOW),
        "compare_window": list(COMPARE_WINDOW),
        "late_window": list(LATE_WINDOW),
        "quadrature_points": QUADRATURE_POINTS,
        "complement_check_times": [series["t"][n] for n in COMPLEMENT_CHECK_STEPS],
        "small_ring_sites": SMALL_RING_SITES,
        "small_ring_block_sites": SMALL_BLOCK_SITES,
        "units": "hbar = 1, lattice spacing = 1, time in units of 1/J, entropy in nats",
    }
    return {
        "model": MODEL,
        "title": TITLE,
        "claim": " ".join(CLAIM_LINES),
        "params": params,
        "results": results,
        "series": series,
        "checks": checks,
        "all_passed": all(check["passed"] for check in checks),
    }


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def print_parameters(params):
    print("Parameters")
    print("  Hamiltonian      H = -J sum_j (cdag_j c_(j+1) + h.c.), hopping only,"
          f" J = {params['hopping']:g}")
    print(f"  ring             L = {params['ring_sites']} sites, periodic")
    print(f"  initial state    {params['initial_state']} ({params['n_fermions']} fermions)")
    print(f"  block A          l = {params['block_sites']} adjacent sites"
          f" (0 to {params['block_sites'] - 1})")
    print(f"  times            t = 0 to {params['t_max']:g} in steps of {params['time_step']:g}")
    print("  entropy          Renyi-2, S2 = -ln det(C_A^2 + (1 - C_A)^2)")
    print("  prediction       S2_qp = ln 2 (1/2pi) integral dk min(4 J |sin k| t, l),")
    print(f"                   midpoint rule with {params['quadrature_points']} points")
    print(f"  small ring       L = {params['small_ring_sites']}, block of"
          f" {params['small_ring_block_sites']} sites, for the many-body cross-check")
    print(f"  units            {params['units']}")


def print_entropy_table(params, series):
    print("Renyi-2 entropy of block A, in nats")
    print("(S2_qp: quasi-particle prediction; deviation: S2 / S2_qp - 1)")
    print(f"{'t':>7}{'S2 exact':>12}{'S2_qp':>12}{'deviation':>11}"
          f"{'S2 (J = 0)':>13}{'|Tr C - L/2|':>15}")
    for n, t in enumerate(series["t"]):
        exact = series["renyi2"][n]
        predicted = series["renyi2_quasiparticle"][n]
        deviation = f"{100 * (exact / predicted - 1):+.2f}%" if predicted > 0 else "-"
        number_error = abs(series["particle_number"][n] - params["ring_sites"] / 2)
        print(f"{t:7.1f}{exact:12.6f}{predicted:12.6f}{deviation:>11}"
              f"{series['renyi2_no_hopping'][n]:13.1e}{number_error:15.1e}")


def print_headline_numbers(params, results):
    fit, late, compare = params["fit_window"], params["late_window"], params["compare_window"]
    t_max = params["t_max"]
    rows = [
        (f"growth rate fitted over {fit[0]:g} <= t <= {fit[1]:g}",
         f"{results['growth_rate_fitted']:10.6f}  nats per unit time"),
        ("growth rate predicted, 8 ln 2 J / pi",
         f"{results['growth_rate_quasiparticle']:10.6f}"),
        (f"growth rate fitted over {late[0]:g} <= t <= {late[1]:g}",
         f"{results['growth_rate_late']:10.6f}"),
        ("end of the linear regime, t = l / 4J",
         f"{results['linear_regime_ends_at_t']:10.6f}"),
        (f"S2 at t = {t_max:g}",
         f"{results['entropy_at_t_max']:10.6f}  nats,"
         f" {100 * results['fraction_of_bound_at_t_max']:.1f}% of the upper bound"),
        (f"S2_qp at t = {t_max:g}",
         f"{results['entropy_quasiparticle_at_t_max']:10.6f}"),
        ("upper bound l ln 2",
         f"{results['entropy_bound']:10.6f}"),
        (f"largest |deviation| for {compare[0]:g} <= t <= {compare[1]:g}",
         f"{100 * results['max_relative_deviation']:9.2f}%  at"
         f" t = {results['max_relative_deviation_time']:g}"),
    ]
    print("Headline numbers")
    for label, value in rows:
        print(f"  {label:<40}{value}")


def print_small_ring_table(params, series):
    print(f"Cross-check on a small ring (L = {params['small_ring_sites']}, Neel start,"
          f" block of {params['small_ring_block_sites']} sites), in nats")
    print(f"{'t':>7}{'S2 determinant':>18}{'S2 full state':>18}{'difference':>13}")
    for n, t in enumerate(series["small_ring_t"]):
        by_determinant = series["small_ring_renyi2_determinant"][n]
        by_full_state = series["small_ring_renyi2_full_state"][n]
        print(f"{t:7.1f}{by_determinant:18.10f}{by_full_state:18.10f}"
              f"{abs(by_determinant - by_full_state):13.1e}")


def print_checks(checks):
    print("Checks")
    for check in checks:
        print(f"  {'PASS' if check['passed'] else 'FAIL'}  {check['name']}")
        print(f"        {check['detail']}")
    n_passed = sum(1 for check in checks if check["passed"])
    print(f"  {n_passed} of {len(checks)} checks passed")


def print_report(report):
    heading = f"{report['model']}  {report['title']}"
    print(heading)
    print("=" * len(heading))
    print()
    for line in CLAIM_LINES:
        print(line)
    print()
    print_parameters(report["params"])
    print()
    print_entropy_table(report["params"], report["series"])
    print()
    print_headline_numbers(report["params"], report["results"])
    print()
    print_small_ring_table(report["params"], report["series"])
    print()
    print_checks(report["checks"])
    print()
    print("What this does not show")
    for line in NOT_SHOWN_LINES:
        print(f"  - {line}")


def main():
    parser = argparse.ArgumentParser(description=f"{MODEL}: {TITLE}")
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the text report")
    args = parser.parse_args()

    report = run_model()
    if args.json:
        # allow_nan=False: refuse to print NaN or Infinity, which are not valid JSON.
        print(json.dumps(report, indent=2, allow_nan=False))
    else:
        print_report(report)
    return 0 if report["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
