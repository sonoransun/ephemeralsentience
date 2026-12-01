#!/usr/bin/env python3
"""m05 - Entanglement dies under local noise, sometimes in finite time, and
persists only if regenerated.

Claim
-----
Under independent local noise, two-qubit entanglement decays.  For some states
it vanishes completely at a finite time while local coherence is still decaying
smoothly ("sudden death").  Entanglement that is destroyed this way is present
only for a fraction of the time unless something regenerates it.

Model
-----
Two qubits that do not interact with each other.  Each one is coupled to its
own, independent, memoryless noise source, so the pair evolves as

    rho(t) = sum_ij (K_i x K_j) rho(0) (K_i x K_j)^dagger

with the one-qubit Kraus operators K_i given below.  Natural units, hbar = 1.
The rates g and G are set to 1, so times are in units of 1/g and 1/G.
Two-qubit basis index = 2 * (index of qubit 1) + (index of qubit 2).
Every state and operator in this model is real, so matrices are plain lists of
rows of floats and the Hermitian conjugate is the transpose.

(a) Pure dephasing of the Bell state (|00> + |11>)/sqrt 2, basis order
    |00>, |01>, |10>, |11>.  One-qubit channel: K0 = diag(1, c),
    K1 = diag(0, sqrt(1 - c^2)) with c = exp(-g t).  It leaves populations
    alone and multiplies each qubit's coherence by c.
    Expected concurrence: C(t) = exp(-2 g t), small but never exactly zero.

(b) Amplitude damping at zero temperature (spontaneous decay e -> g) of the
    Yu-Eberly family [T. Yu and J. H. Eberly, Phys. Rev. Lett. 93, 140404
    (2004)], basis order |ee>, |eg>, |ge>, |gg>:

        rho(0) = (1/3) [[a, 0, 0, 0    ],
                        [0, 1, 1, 0    ],
                        [0, 1, 1, 0    ],
                        [0, 0, 0, 1 - a]]

    One-qubit channel in the basis order (e, g): K0 = diag(sqrt(s), 1),
    K1 = sqrt(1 - s) |g><e|, where s = exp(-G t) is the probability that an
    excitation has survived.  The coherence of a single qubit under this
    channel decays as sqrt(s) = exp(-G t / 2) and never reaches zero.  That is
    the "local coherence" of the claim: it is measured on one qubit prepared in
    a superposition and exposed to the same noise, because the one-qubit
    reduced states of the Yu-Eberly family are diagonal at all times.
    Expected concurrence, with w = 1 - s:

        C = (2/3) s max(0, 1 - sqrt(a (1 - a + 2 w + a w^2)))

    Entanglement dies at a finite time exactly when a > 1/3, at
    w_d = (-1 + sqrt(2 - a + a^2)) / a, that is G t_d = -ln(1 - w_d).
    For a = 1 this is G t_d = ln((2 + sqrt 2)/2) = 0.53480.  It dies when
    sqrt(rho_11 rho_44), built from the populations of |ee> and |gg>, overtakes
    the coherence |rho_23|; every matrix element is still changing smoothly then.

(c) Regeneration bookkeeping.  Suppose an ideal process re-prepares the a = 1
    state every period T.  Entanglement is then present for a fraction
    D = min(1, t_d / T) of the time, and the time-averaged concurrence is
    (1/T) times the integral of C(t) from 0 to min(T, t_d).  This is arithmetic
    on the result of (b), not a physical model of regeneration.

Entanglement measures
---------------------
Concurrence, from the formula for X states (density matrices whose only
nonzero entries lie on the two diagonals), with indices counted from 1:

    C = 2 max(0, |rho_14| - sqrt(rho_22 rho_33), |rho_23| - sqrt(rho_11 rho_44))

As a second method that does not use this formula, the script also computes
the negativity N = max(0, -(smallest eigenvalue of the partial transpose)).
For two qubits N > 0 if and only if the state is entangled (Peres-Horodecki),
so N must reach zero at the same time as C.  For the states of part (a), which
are diagonal in the Bell basis, C = 2 N exactly.

Exact and approximate
---------------------
Exact: the Kraus maps (closed-form solutions of the memoryless master equations
for these two kinds of noise, so there is no time stepping), the X-state
concurrence formula, and the closed forms quoted above.
Numerical: double-precision rounding (about 1e-16); death times by bisection
(60 halvings, converged to rounding); time averages by Simpson's rule with 2000
panels (error below 1e-14, falling as panels^-4, checked against the
closed-form integral); eigenvalues by Jacobi rotations (rounding level).

Limitations
-----------
No mechanism for regeneration is modelled: part (c) assumes an ideal,
instantaneous re-preparation.  The noise is independent on each qubit,
memoryless and, in (b), at zero temperature; thermal, correlated or
non-Markovian noise is not treated.  Only two qubits.  The rates are set to 1,
so nothing here says how fast entanglement is lost in any particular physical
system.

Usage
-----
    python3 models/m05_ephemeral_entanglement.py          text report
    python3 models/m05_ephemeral_entanglement.py --json   one JSON object

Exit code 0 if every self-check passes, 1 otherwise.  Runs in about a second.
"""

import argparse
import json
import math
import sys

MODEL = "m05"
TITLE = ("Entanglement dies under local noise, sometimes in finite time, "
         "and persists only if regenerated")
CLAIM = ("Under independent local noise, two-qubit entanglement decays. For some states it "
         "vanishes completely at a finite time while local coherence is still decaying "
         "smoothly (\"sudden death\"). Entanglement that is destroyed this way is present "
         "only for a fraction of the time unless something regenerates it.")
NOT_SHOWN_LINES = [
    "- A mechanism for regeneration: part (c) is arithmetic on the decay curve of part (b).",
    "- Thermal, correlated or non-Markovian noise: the noise here is independent on each",
    "  qubit, memoryless and, in (b), at zero temperature.",
    "- More than two qubits, or how fast entanglement is lost in any real system (g = G = 1).",
]

# ------------------------------------------------------------------ parameters

DEPHASING_RATE = 1.0          # g: each qubit's coherence decays as exp(-g t)
DECAY_RATE = 1.0              # G: each qubit's excitation survives with probability exp(-G t)
A_VALUES = [0.0, 0.2, 1.0 / 3.0, 0.5, 0.75, 1.0]
A_LABELS = ["0", "0.2", "1/3", "0.5", "0.75", "1"]
GRID_END = 3                  # time grid: rate * t = 0, 0.05, 0.10, ..., GRID_END
GRID_STEPS_PER_UNIT = 20
LATE_TIME = 20.0              # rate * t of the late-time rows and checks
LATE_KEY = "%g" % LATE_TIME   # how the late time appears inside JSON keys
REGENERATED_A = 1.0           # the state that part (c) re-prepares
PERIODS_OVER_DEATH_TIME = [0.5, 1.0, 2.0, 5.0, 20.0]
SAWTOOTH_PERIOD_OVER_DEATH_TIME = 2.0     # the one time trace kept for plotting
SAWTOOTH_PERIODS = 3
SAWTOOTH_STEPS_PER_PERIOD = 40
BISECTION_STEPS = 60
SIMPSON_PANELS = 2000
JACOBI_MAX_SWEEPS = 30

TOLERANCE = 1e-12             # curves, traces, duty cycles, time averages
DEATH_TIME_TOLERANCE = 1e-8   # death times found by bisection


# ------------------------------------------------------------- small matrices
# math.fsum is correctly rounded, so the sums below do not depend on the Python
# version (the built-in sum() of floats changed its algorithm in Python 3.12).

def matmul(a, b):
    return [[math.fsum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def transpose(a):
    return [list(column) for column in zip(*a)]


def trace(a):
    return math.fsum(a[i][i] for i in range(len(a)))


def kron(a, b):
    """Tensor product a x b: row index = (row of a) * len(b) + (row of b)."""
    return [[a_entry * b_entry for a_entry in a_row for b_entry in b_row]
            for a_row in a for b_row in b]


def symmetric_eigenvalues(matrix):
    """Eigenvalues of a real symmetric matrix by cyclic Jacobi rotations, ascending.

    Sweeps until no off-diagonal entry is left.  Convergence is quadratic, so this
    takes a handful of sweeps (one sweep for the X-shaped matrices of this model).
    """
    a = [row[:] for row in matrix]
    n = len(a)
    for _ in range(JACOBI_MAX_SWEEPS):
        if all(a[i][j] == 0.0 for i in range(n) for j in range(n) if i != j):
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if a[p][q] == 0.0:
                    continue
                # Rotation in the (p, q) plane that zeroes a[p][q]:
                # tan(2 theta) = 2 a_pq / (a_qq - a_pp).
                theta = 0.5 * math.atan2(2.0 * a[p][q], a[q][q] - a[p][p])
                c, s = math.cos(theta), math.sin(theta)
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - s * a[k][q], s * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - s * a[q][k], s * a[p][k] + c * a[q][k]
                a[p][q] = a[q][p] = 0.0
    return sorted(a[i][i] for i in range(n))


# ------------------------------------------------------------ states and noise

def bell_state():
    """(|00> + |11>)/sqrt 2 as a density matrix; basis order |00>, |01>, |10>, |11>."""
    return [[0.5, 0.0, 0.0, 0.5],
            [0.0, 0.0, 0.0, 0.0],
            [0.0, 0.0, 0.0, 0.0],
            [0.5, 0.0, 0.0, 0.5]]


def yu_eberly_state(a):
    """Yu-Eberly initial state; basis order |ee>, |eg>, |ge>, |gg>."""
    third = 1.0 / 3.0
    return [[a * third, 0.0, 0.0, 0.0],
            [0.0, third, third, 0.0],
            [0.0, third, third, 0.0],
            [0.0, 0.0, 0.0, (1.0 - a) * third]]


def dephasing_kraus(coherence):
    """Pure dephasing of one qubit: off-diagonal elements are multiplied by `coherence`."""
    return [[[1.0, 0.0], [0.0, coherence]],
            [[0.0, 0.0], [0.0, math.sqrt(1.0 - coherence ** 2)]]]


def amplitude_damping_kraus(survival):
    """Zero-temperature decay e -> g of one qubit; basis order (e, g)."""
    k0 = [[math.sqrt(survival), 0.0], [0.0, 1.0]]
    k1 = [[0.0, 0.0], [math.sqrt(1.0 - survival), 0.0]]      # sqrt(1 - s) |g><e|
    return [k0, k1]


def on_both_qubits(kraus_ops):
    """Kraus operators of the same one-qubit channel acting independently on each qubit."""
    return [kron(first, second) for first in kraus_ops for second in kraus_ops]


def apply_channel(rho, kraus_ops):
    """rho -> sum_k K rho K^dagger.  All matrices are real, so K^dagger is the transpose."""
    size = len(rho)
    out = [[0.0] * size for _ in range(size)]
    for k in kraus_ops:
        term = matmul(matmul(k, rho), transpose(k))
        out = [[out[i][j] + term[i][j] for j in range(size)] for i in range(size)]
    return out


def dephased_bell_state(t):
    coherence = math.exp(-DEPHASING_RATE * t)
    return apply_channel(bell_state(), on_both_qubits(dephasing_kraus(coherence)))


def decayed_yu_eberly_state(a, t):
    survival = math.exp(-DECAY_RATE * t)
    return apply_channel(yu_eberly_state(a), on_both_qubits(amplitude_damping_kraus(survival)))


def one_qubit_coherence(kraus_ops):
    """Coherence left in one qubit prepared in (|0> + |1>)/sqrt 2, relative to its start."""
    plus = [[0.5, 0.5], [0.5, 0.5]]
    return apply_channel(plus, kraus_ops)[0][1] / 0.5


def one_qubit_excited_population(kraus_ops):
    """Population left in the first basis state (the excited state e in part (b))."""
    excited = [[1.0, 0.0], [0.0, 0.0]]
    return apply_channel(excited, kraus_ops)[0][0]


# ------------------------------------------------------- entanglement measures

def x_state_concurrence(rho):
    """C = 2 max(0, |rho_14| - sqrt(rho_22 rho_33), |rho_23| - sqrt(rho_11 rho_44)).

    Valid for two-qubit X states.  Indices in the formula count from 1, so rho_14 is
    rho[0][3] and rho_23 is rho[1][2].
    """
    outer = abs(rho[0][3]) - math.sqrt(rho[1][1] * rho[2][2])
    inner = abs(rho[1][2]) - math.sqrt(rho[0][0] * rho[3][3])
    return 2.0 * max(0.0, outer, inner)


def largest_non_x_entry(rho):
    """Largest |entry| off the two diagonals; exactly zero for an X state."""
    return max(abs(rho[i][j]) for i in range(4) for j in range(4) if i != j and i + j != 3)


def partial_transpose(rho):
    """Transpose the second qubit only: <i j| rho^T2 |k m> = <i m| rho |k j>."""
    out = [[0.0] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for m in range(2):
                    out[2 * i + j][2 * k + m] = rho[2 * i + m][2 * k + j]
    return out


def negativity(rho):
    """Size of the negative eigenvalue of the partial transpose; zero if separable."""
    return max(0.0, -symmetric_eigenvalues(partial_transpose(rho))[0])


def decayed_concurrence(a, t):
    return x_state_concurrence(decayed_yu_eberly_state(a, t))


# ---------------------------------------------------------------- closed forms

def analytic_concurrence(a, survival):
    """C = (2/3) s max(0, 1 - sqrt(a (1 - a + 2 w + a w^2))), with w = 1 - s."""
    w = 1.0 - survival
    return (2.0 / 3.0) * survival * max(0.0, 1.0 - math.sqrt(a * (1.0 - a + 2.0 * w + a * w * w)))


def analytic_death_time(a):
    """Time t_d at which the concurrence reaches zero, or None if it never does (a <= 1/3)."""
    if a <= 1.0 / 3.0:
        return None
    w_death = (-1.0 + math.sqrt(2.0 - a + a * a)) / a
    return -math.log(1.0 - w_death) / DECAY_RATE


def concurrence_area_closed_form(t_end):
    """Integral of C(t) from 0 to t_end for a = 1, valid while C > 0 (t_end <= t_d).

    For a = 1 the closed form is C = (2/3) s (1 - sqrt((1 - s)(3 - s))).  With u = 2 - s,
    (1 - s)(3 - s) = u^2 - 1 and du = G s dt, so with r = sqrt(u^2 - 1)

        integral C dt = (2 / (3 G)) * integral from 1 to u of (1 - sqrt(v^2 - 1)) dv
                      = (2 / (3 G)) * [(u - 1) - u r / 2 + ln(u + r) / 2].
    """
    u = 2.0 - math.exp(-DECAY_RATE * t_end)
    root = math.sqrt(u * u - 1.0)
    return (2.0 / (3.0 * DECAY_RATE)) * ((u - 1.0) - 0.5 * u * root + 0.5 * math.log(u + root))


# ------------------------------------------------------------- numerical tools

def grid_times(rate):
    """Times with rate * t = 0, 0.05, 0.10, ..., GRID_END."""
    return [i / GRID_STEPS_PER_UNIT / rate for i in range(GRID_END * GRID_STEPS_PER_UNIT + 1)]


def death_time_by_bisection(is_entangled, t_end):
    """Time in (0, t_end) at which is_entangled(t) switches from True to False.

    Assumes the state starts entangled and that lost entanglement does not come back,
    which holds for the noise models here.  Returns None if the state is still
    entangled at t_end.
    """
    if is_entangled(t_end):
        return None
    t_low, t_high = 0.0, t_end
    for _ in range(BISECTION_STEPS):
        t_mid = 0.5 * (t_low + t_high)
        if is_entangled(t_mid):
            t_low = t_mid
        else:
            t_high = t_mid
    return 0.5 * (t_low + t_high)


def death_time_from_concurrence(a, t_end):
    """Bisection on the statement "the X-state concurrence is positive"."""
    return death_time_by_bisection(lambda t: decayed_concurrence(a, t) > 0.0, t_end)


def death_time_from_partial_transpose(a, t_end):
    """Bisection on the statement "the partial transpose has a negative eigenvalue"."""
    return death_time_by_bisection(
        lambda t: negativity(decayed_yu_eberly_state(a, t)) > 0.0, t_end)


def simpson(function, lower, upper, panels):
    """Composite Simpson rule with an even number of panels."""
    step = (upper - lower) / panels
    total = function(lower) + function(upper)
    for i in range(1, panels):
        weight = 4.0 if i % 2 == 1 else 2.0
        total += weight * function(lower + i * step)
    return total * step / 3.0


def concurrence_area_numeric(t_end):
    """Integral of the Kraus-evolved a = 1 concurrence from 0 to t_end, by Simpson's rule.

    C(t) starts with infinite slope, C ~ (2/3)(1 - sqrt(2 G t)), which would spoil Simpson's
    rule in t.  Substituting t = x^2 gives the smooth integrand 2 x C(x^2).
    """
    def integrand(x):
        return 2.0 * x * decayed_concurrence(REGENERATED_A, x * x)

    return simpson(integrand, 0.0, math.sqrt(t_end), SIMPSON_PANELS)


def entangled_stretch(period):
    """Time per period during which the re-prepared state is entangled, read off the decay."""
    death = death_time_from_concurrence(REGENERATED_A, period)
    return period if death is None else death


# ---------------------------------------------------------------------- checks

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def check_max_difference(name, computed, expected, tolerance):
    """Pass if every computed number is within `tolerance` of its expected value."""
    if None in computed or len(computed) != len(expected):
        return make_check(name, False, "computed %s, expected %s" % (computed, expected))
    worst = max(abs(c - e) for c, e in zip(computed, expected))
    detail = "max |computed - expected| = %.3e over %d values (tolerance %.0e)" % (
        worst, len(computed), tolerance)
    return make_check(name, worst <= tolerance, detail)


def check_value(name, computed, expected, tolerance):
    """Pass if one computed number is within `tolerance` of its expected value."""
    if computed is None:
        return make_check(name, False, "computed None, expected %.12f" % expected)
    difference = abs(computed - expected)
    detail = "computed %.12f, expected %.12f, |difference| = %.3e (tolerance %.0e)" % (
        computed, expected, difference, tolerance)
    return make_check(name, difference <= tolerance, detail)


def check_trace_and_x_form(name, states):
    """Pass if every state has unit trace and nonzero entries only on the two diagonals."""
    trace_error = max(abs(trace(rho) - 1.0) for rho in states)
    leak = max(largest_non_x_entry(rho) for rho in states)
    detail = ("max |trace - 1| = %.3e, max |entry off the X| = %.3e over %d states "
              "(tolerance %.0e)" % (trace_error, leak, len(states), TOLERANCE))
    return make_check(name, trace_error <= TOLERANCE and leak <= TOLERANCE, detail)


# ------------------------------------------------------- part (a): dephasing

def part_a():
    """Pure dephasing of the Bell state on the time grid and at one late time."""
    times = grid_times(DEPHASING_RATE)
    states = [dephased_bell_state(t) for t in times]
    concurrence = [x_state_concurrence(rho) for rho in states]
    expected = [math.exp(-2.0 * DEPHASING_RATE * t) for t in times]
    twice_negativity = [2.0 * negativity(rho) for rho in states]
    coherence = [one_qubit_coherence(dephasing_kraus(math.exp(-DEPHASING_RATE * t)))
                 for t in times]

    late = LATE_TIME / DEPHASING_RATE
    late_state = dephased_bell_state(late)
    late_concurrence = x_state_concurrence(late_state)
    late_expected = math.exp(-2.0 * DEPHASING_RATE * late)
    late_relative_error = abs(late_concurrence / late_expected - 1.0)

    checks = [
        check_max_difference("(a) one-qubit coherence under dephasing equals exp(-g t)",
                             coherence, [math.exp(-DEPHASING_RATE * t) for t in times],
                             TOLERANCE),
        check_max_difference("(a) concurrence of the dephased Bell state equals exp(-2 g t)",
                             concurrence, expected, TOLERANCE),
        check_max_difference("(a) second method: 2 x negativity equals exp(-2 g t)",
                             twice_negativity, expected, TOLERANCE),
        check_trace_and_x_form("(a) the state keeps unit trace and X form", states),
        make_check("(a) still entangled at g t = %g: concurrence equals exp(-2 g t)" % LATE_TIME,
                   late_concurrence > 0.0 and late_relative_error <= TOLERANCE,
                   "computed %.6e, expected %.6e, relative difference %.3e (tolerance %.0e)"
                   % (late_concurrence, late_expected, late_relative_error, TOLERANCE)),
    ]
    results = {
        "dephasing_concurrence_at_gt_1": concurrence[GRID_STEPS_PER_UNIT],
        "dephasing_concurrence_at_gt_" + LATE_KEY: late_concurrence,
        "dephasing_concurrence_expected_at_gt_" + LATE_KEY: late_expected,
        "dephasing_twice_negativity_at_gt_" + LATE_KEY: 2.0 * negativity(late_state),
        "dephasing_one_qubit_coherence_at_gt_" + LATE_KEY: one_qubit_coherence(
            dephasing_kraus(math.exp(-DEPHASING_RATE * late))),
    }
    series = {
        "dephasing_gt": [DEPHASING_RATE * t for t in times],
        "dephasing_one_qubit_coherence": coherence,
        "dephasing_concurrence": concurrence,
        "dephasing_concurrence_expected": expected,
        "dephasing_twice_negativity": twice_negativity,
    }
    return results, series, checks


# ------------------------------------------------ part (b): amplitude damping

def key_for(label):
    """Label of an a value as it appears inside JSON keys ("1/3" -> "1_over_3")."""
    return label.replace("/", "_over_")


def rate_times(t):
    """The dimensionless product G t; None (no death time found) stays None."""
    return None if t is None else DECAY_RATE * t


def decay_curves(times):
    """Concurrence of every Yu-Eberly state on the time grid: computed, expected, states."""
    computed, expected, states = {}, {}, []
    for a, label in zip(A_VALUES, A_LABELS):
        evolved = [decayed_yu_eberly_state(a, t) for t in times]
        states += evolved
        computed[label] = [x_state_concurrence(rho) for rho in evolved]
        expected[label] = [analytic_concurrence(a, math.exp(-DECAY_RATE * t)) for t in times]
    return computed, expected, states


def one_qubit_decay(times):
    """Excited population and coherence of a single qubit under the decay channel."""
    kraus_on_grid = [amplitude_damping_kraus(math.exp(-DECAY_RATE * t)) for t in times]
    population = [one_qubit_excited_population(kraus_ops) for kraus_ops in kraus_on_grid]
    coherence = [one_qubit_coherence(kraus_ops) for kraus_ops in kraus_on_grid]
    return population, coherence


def death_times(t_end):
    """Death time for every a that has one: formula, and bisection on two measures."""
    formula, from_concurrence, from_partial_transpose = {}, {}, {}
    for a, label in zip(A_VALUES, A_LABELS):
        if analytic_death_time(a) is None:
            continue
        formula[label] = analytic_death_time(a)
        from_concurrence[label] = death_time_from_concurrence(a, t_end)
        from_partial_transpose[label] = death_time_from_partial_transpose(a, t_end)
    return formula, from_concurrence, from_partial_transpose


def part_b():
    """Amplitude damping of the Yu-Eberly states: curves, death times, late-time values."""
    times = grid_times(DECAY_RATE)
    late = LATE_TIME / DECAY_RATE
    population, coherence = one_qubit_decay(times)
    computed, expected, states = decay_curves(times)
    formula, from_concurrence, from_partial_transpose = death_times(late)
    dying = list(formula)                                     # labels with a death time
    lasting = [label for label in A_LABELS if label not in formula]
    late_concurrence = {label: decayed_concurrence(a, late)
                        for a, label in zip(A_VALUES, A_LABELS)}
    late_analytic = {label: analytic_concurrence(a, math.exp(-DECAY_RATE * late))
                     for a, label in zip(A_VALUES, A_LABELS)}
    yu_eberly_time = math.log((2.0 + math.sqrt(2.0)) / 2.0) / DECAY_RATE

    checks = [
        check_max_difference(
            "(b) one qubit under decay: population = exp(-G t), coherence = exp(-G t / 2)",
            population + coherence,
            [math.exp(-DECAY_RATE * t) for t in times]
            + [math.exp(-0.5 * DECAY_RATE * t) for t in times], TOLERANCE),
        check_max_difference(
            "(b) Kraus-evolved concurrence equals the analytic form, every a",
            [value for label in A_LABELS for value in computed[label]],
            [value for label in A_LABELS for value in expected[label]], TOLERANCE),
        check_trace_and_x_form("(b) the state keeps unit trace and X form, every a", states),
        check_max_difference(
            "(b) death time by bisection on the concurrence equals the formula, a = "
            + ", ".join(dying),
            [from_concurrence[label] for label in dying],
            [formula[label] for label in dying], DEATH_TIME_TOLERANCE),
        check_value("(b) a = 1 death time equals ln((2 + sqrt 2)/2) / G (Yu-Eberly)",
                    from_concurrence["1"], yu_eberly_time, DEATH_TIME_TOLERANCE),
        check_max_difference(
            "(b) second method: partial transpose turns positive at the same time, a = "
            + ", ".join(dying),
            [from_partial_transpose[label] for label in dying],
            [formula[label] for label in dying], DEATH_TIME_TOLERANCE),
        make_check(
            "(b) no death for a <= 1/3: concurrence still positive at G t = %g" % LATE_TIME,
            all(late_concurrence[label] > 0.0 for label in lasting),
            "a = %s: C = %s (analytic form %s); expected all > 0" % (
                ", ".join(lasting),
                ", ".join("%.3e" % late_concurrence[label] for label in lasting),
                ", ".join("%.3e" % late_analytic[label] for label in lasting))),
    ]

    results = {}
    for label in dying:
        key = key_for(label)
        results["death_Gt_formula_a_" + key] = rate_times(formula[label])
        results["death_Gt_bisection_a_" + key] = rate_times(from_concurrence[label])
        results["death_Gt_partial_transpose_a_" + key] = rate_times(
            from_partial_transpose[label])
        results["one_qubit_coherence_at_death_a_" + key] = one_qubit_coherence(
            amplitude_damping_kraus(math.exp(-DECAY_RATE * formula[label])))
    for label in A_LABELS:
        results["concurrence_at_Gt_%s_a_%s" % (LATE_KEY, key_for(label))] = late_concurrence[label]

    series = {
        "decay_Gt": [DECAY_RATE * t for t in times],
        "decay_one_qubit_coherence": coherence,
    }
    for label in A_LABELS:
        series["decay_concurrence_a_" + key_for(label)] = computed[label]
    return results, series, checks


# ------------------------------------- part (c): regeneration bookkeeping

def sawtooth(period, death):
    """Concurrence against t / t_d when the state is re-prepared every `period`."""
    steps = SAWTOOTH_STEPS_PER_PERIOD
    times_over_death, concurrence = [], []
    for k in range(SAWTOOTH_PERIODS * steps + 1):
        time_since_preparation = (k % steps) * period / steps
        times_over_death.append(k * period / steps / death)
        concurrence.append(decayed_concurrence(REGENERATED_A, time_since_preparation))
    return times_over_death, concurrence


def part_c():
    """Duty cycle and time-averaged concurrence if the a = 1 state is re-prepared every T."""
    death = analytic_death_time(REGENERATED_A)
    duty_expected, duty_measured, mean_numeric, mean_closed_form = [], [], [], []
    for ratio in PERIODS_OVER_DEATH_TIME:
        period = ratio * death
        stretch = entangled_stretch(period)
        duty_expected.append(min(1.0, death / period))
        duty_measured.append(stretch / period)
        mean_numeric.append(concurrence_area_numeric(stretch) / period)
        mean_closed_form.append(concurrence_area_closed_form(min(period, death)) / period)

    checks = [
        check_max_difference(
            "(c) duty cycle read off the Kraus-evolved decay equals min(1, t_d / T)",
            duty_measured, duty_expected, TOLERANCE),
        check_max_difference(
            "(c) time-averaged concurrence by Simpson's rule equals the closed-form integral",
            mean_numeric, mean_closed_form, TOLERANCE),
    ]
    results = {
        "regeneration_death_Gt": DECAY_RATE * death,
        "regeneration_concurrence_area_times_G": DECAY_RATE * concurrence_area_closed_form(death),
        "regeneration_mean_concurrence_while_entangled":
            concurrence_area_closed_form(death) / death,
    }
    for ratio, duty, mean in zip(PERIODS_OVER_DEATH_TIME, duty_expected, mean_numeric):
        results["duty_cycle_at_T_%g_td" % ratio] = duty
        results["mean_concurrence_at_T_%g_td" % ratio] = mean

    saw_times, saw_concurrence = sawtooth(SAWTOOTH_PERIOD_OVER_DEATH_TIME * death, death)
    series = {
        "regeneration_period_over_death_time": PERIODS_OVER_DEATH_TIME,
        "regeneration_duty_cycle": duty_expected,
        "regeneration_duty_cycle_measured": duty_measured,
        "regeneration_mean_concurrence": mean_numeric,
        "regeneration_mean_concurrence_closed_form": mean_closed_form,
        "sawtooth_t_over_death_time": saw_times,
        "sawtooth_concurrence": saw_concurrence,
    }
    return results, series, checks


# ----------------------------------------------------------------------- build

def build():
    """Run the three parts and assemble the output object."""
    results, series, checks = {}, {}, []
    for part in (part_a, part_b, part_c):
        part_results, part_series, part_checks = part()
        results.update(part_results)
        series.update(part_series)
        checks += part_checks
    params = {
        "units": "hbar = 1; times in units of 1/g in part (a) and 1/G in parts (b), (c)",
        "g_dephasing_rate": DEPHASING_RATE,
        "G_decay_rate": DECAY_RATE,
        "a_values": A_VALUES,
        "a_labels": A_LABELS,
        "a_keys": [key_for(label) for label in A_LABELS],
        "grid_end": GRID_END,
        "grid_step": 1.0 / GRID_STEPS_PER_UNIT,
        "late_time": LATE_TIME,
        "regenerated_a": REGENERATED_A,
        "periods_over_death_time": PERIODS_OVER_DEATH_TIME,
        "sawtooth_period_over_death_time": SAWTOOTH_PERIOD_OVER_DEATH_TIME,
        "sawtooth_periods": SAWTOOTH_PERIODS,
        "sawtooth_steps_per_period": SAWTOOTH_STEPS_PER_PERIOD,
        "bisection_steps": BISECTION_STEPS,
        "simpson_panels": SIMPSON_PANELS,
        "tolerance": TOLERANCE,
        "death_time_tolerance": DEATH_TIME_TOLERANCE,
    }
    return {"model": MODEL, "title": TITLE, "claim": CLAIM, "params": params,
            "results": results, "series": series, "checks": checks,
            "all_passed": all(check["passed"] for check in checks)}


# ---------------------------------------------------------------------- report

def wrap(text, width):
    """Break text into lines of at most `width` characters."""
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = word if not line else line + " " + word
    return lines + [line]


def table(header, rows):
    """Fixed-width table with right-aligned columns; every cell is already a string."""
    widths = [max(len(cell) for cell in column) for column in zip(header, *rows)]
    return ["  " + "  ".join(cell.rjust(width) for cell, width in zip(row, widths))
            for row in [header] + rows]


def concurrence_cell(value):
    """Six decimals, except that an exact zero (a separable state) is printed as 0."""
    return "0" if value == 0.0 else "%.6f" % value


def late_cell(value):
    """Scientific notation, except that an exact zero is printed as 0."""
    return "0" if value == 0.0 else "%.3e" % value


def death_cell(rate_time):
    """A death time as G t_d, or 'none' if the bisection found no death."""
    return "none" if rate_time is None else "%.10f" % rate_time


def dephasing_table(results, series):
    rows = [["%.2f" % series["dephasing_gt"][i],
             "%.6e" % series["dephasing_one_qubit_coherence"][i],
             "%.6e" % series["dephasing_concurrence"][i],
             "%.6e" % series["dephasing_concurrence_expected"][i],
             "%.6e" % series["dephasing_twice_negativity"][i]]
            for i in range(0, len(series["dephasing_gt"]), 10)]
    rows.append(["%.2f" % LATE_TIME,
                 "%.6e" % results["dephasing_one_qubit_coherence_at_gt_" + LATE_KEY],
                 "%.6e" % results["dephasing_concurrence_at_gt_" + LATE_KEY],
                 "%.6e" % results["dephasing_concurrence_expected_at_gt_" + LATE_KEY],
                 "%.6e" % results["dephasing_twice_negativity_at_gt_" + LATE_KEY]])
    return table(["g t", "1-qubit coherence", "C (X formula)", "exp(-2 g t)", "2 x negativity"],
                 rows)


def decay_table(series):
    rows = [["%.2f" % series["decay_Gt"][i], "%.6f" % series["decay_one_qubit_coherence"][i]]
            + [concurrence_cell(series["decay_concurrence_a_" + key_for(label)][i])
               for label in A_LABELS]
            for i in range(0, len(series["decay_Gt"]), 5)]
    return table(["G t", "1-qubit coh."] + ["a = " + label for label in A_LABELS], rows)


def death_table(results):
    rows = []
    for label in A_LABELS:
        key = key_for(label)
        late = late_cell(results["concurrence_at_Gt_%s_a_%s" % (LATE_KEY, key)])
        if "death_Gt_formula_a_" + key in results:
            rows.append([label,
                         death_cell(results["death_Gt_formula_a_" + key]),
                         death_cell(results["death_Gt_bisection_a_" + key]),
                         death_cell(results["death_Gt_partial_transpose_a_" + key]),
                         "%.6f" % results["one_qubit_coherence_at_death_a_" + key],
                         late])
        else:
            rows.append([label, "never", "-", "-", "-", late])
    return table(["a", "G t_d formula", "G t_d from C", "G t_d from PPT",
                  "1-qubit coh. at t_d", "C at G t = %g" % LATE_TIME], rows)


def regeneration_table(results, series):
    death = results["regeneration_death_Gt"]
    rows = [["%g" % ratio, "%.6f" % (ratio * death), "%.6f" % expected, "%.12f" % measured,
             "%.10f" % numeric, "%.10f" % closed_form]
            for ratio, expected, measured, numeric, closed_form in zip(
                series["regeneration_period_over_death_time"],
                series["regeneration_duty_cycle"],
                series["regeneration_duty_cycle_measured"],
                series["regeneration_mean_concurrence"],
                series["regeneration_mean_concurrence_closed_form"])]
    return table(["T / t_d", "G T", "D = min(1, t_d/T)", "D measured",
                  "mean C (Simpson)", "mean C (closed form)"], rows)


def report(output):
    results, series = output["results"], output["series"]
    lines = [MODEL + "  " + TITLE, ""]
    lines += wrap(CLAIM, 88) + [""]

    lines += ["Parameters",
              "  units                 hbar = 1; times in units of 1/g (a) and 1/G (b, c)",
              "  g, dephasing rate     %g   (each qubit's coherence = exp(-g t))"
              % DEPHASING_RATE,
              "  G, decay rate         %g   (survival probability s = exp(-G t))" % DECAY_RATE,
              "  a, Yu-Eberly family   " + ", ".join(A_LABELS),
              "  time grid             rate * t = 0 to %d in steps of %g (%d points)"
              % (GRID_END, 1.0 / GRID_STEPS_PER_UNIT, len(series["decay_Gt"])),
              "  late time             rate * t = %g" % LATE_TIME,
              "  regeneration          a = %g re-prepared every T, T / t_d = %s"
              % (REGENERATED_A, ", ".join("%g" % r for r in PERIODS_OVER_DEATH_TIME)),
              "  numerics              %d bisection steps, %d Simpson panels"
              % (BISECTION_STEPS, SIMPSON_PANELS),
              ""]

    lines.append("(a) Pure dephasing of (|00> + |11>)/sqrt 2: entanglement decays but never "
                 "reaches zero")
    lines += dephasing_table(results, series)
    lines += ["  C is the concurrence of the Kraus-evolved state; 2 x negativity is the second "
              "method",
              "  (partial transpose, no X-state formula).",
              ""]

    lines.append("(b) Amplitude damping of the Yu-Eberly states: concurrence C(t) for each a")
    lines += decay_table(series)
    lines += ["  An entry 0 is an exact zero: the state is separable.  The 1-qubit coherence "
              "column is",
              "  the factor exp(-G t / 2) left of one qubit's coherence under the same noise; "
              "it is never 0.",
              ""]

    lines.append("(b) Death time of entanglement, in units of 1/G")
    lines += death_table(results)
    lines += ["  From C: bisection on the concurrence.  From PPT: bisection on the sign of the "
              "smallest",
              "  eigenvalue of the partial transpose.  Last column: 0 is an exact zero.",
              ""]

    lines.append("(c) Regeneration bookkeeping for a = %g, t_d = %.6f / G.  Arithmetic on "
                 "part (b),"
                 % (REGENERATED_A, results["regeneration_death_Gt"]))
    lines.append("    not a physical model of regeneration.  D = fraction of time with "
                 "entanglement present.")
    lines += regeneration_table(results, series)
    lines += ["  Integral of C over one decay = %.6f / G; mean C while entangled = %.6f."
              % (results["regeneration_concurrence_area_times_G"],
                 results["regeneration_mean_concurrence_while_entangled"]),
              ""]

    lines.append("Checks")
    for check in output["checks"]:
        lines.append("  %s  %s" % ("PASS" if check["passed"] else "FAIL", check["name"]))
        lines.append("        " + check["detail"])
    passed = sum(check["passed"] for check in output["checks"])
    lines += ["  %d of %d checks passed" % (passed, len(output["checks"])), ""]

    lines.append("What this does not show")
    lines += ["  " + line for line in NOT_SHOWN_LINES]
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
