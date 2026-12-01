#!/usr/bin/env python3
"""m06 - What strictly linear classical dynamics cannot do.

Claim
-----
A strictly linear system cannot compute a nonlinear function, cannot gain power
from depth, cannot hold a memory in multiple attractors, and cannot generate a
self-sustained rhythm of fixed amplitude. One nonlinearity changes each of these.

"Linear" means superposition. A map f is linear when f(a u + b v) = a f(u) + b f(v).
A dynamical system is linear when dx/dt = A x with a constant matrix A, so that the
flow x(0) -> x(t) is itself a linear map. "Affine" allows an added constant.

Model
-----
Classical, finite-dimensional and dimensionless: time is measured in units of the
inverse rate (part c) or inverse angular frequency (part d) of each equation.
The four parts are independent of each other.

(a) Depth. Twelve layers x -> W_k x with seeded random real 4x4 matrices W_1 ... W_12
    (entries uniform in [-1, 1]; layer 1 acts first). On 100 seeded random inputs the
    layered output W_12 (... (W_1 x)) is compared with the single matrix
    P = W_12 ... W_1 applied once. Contrast: the same twelve matrices with a single
    ReLU, max(0, .), applied to one unit (the first) of the output of layer 6; the
    other units pass unchanged. The additivity defect of a network f on a pair of
    inputs (x, y) is
        max|f(x + y) - f(x) - f(y)| / (max|f(x)| + max|f(y)|),
    which is zero for every linear map. If it is not zero, no single matrix can
    reproduce the network. (Biases are left out; with them each layer is affine, and
    affine layers compose to one affine map in the same way.)

(b) XOR. Inputs (x1, x2) in {0, 1}^2. Truth tables are listed in the input order
    (0,0), (0,1), (1,0), (1,1), so XOR is (0, 1, 1, 0).
    - Least-squares affine fit y = w1 x1 + w2 x2 + b from the normal equations
      (X^T X) theta = X^T y, the rows of X being (x1, x2, 1), solved in exact fractions.
    - Superposition defect D = f(1,1) - f(1,0) - f(0,1) + f(0,0). It is zero for every
      affine f, and -2 for XOR, which is why no affine map is XOR. The pattern
      (+1, -1, -1, +1) is orthogonal to 1, x1 and x2 on the four inputs, so the part
      of a truth table that no affine map can reach is D/4 times that pattern, and the
      least-squares mean squared error has to be D^2/16. That is used as a second,
      independent route to the error.
    - Linear threshold unit: output 1 when w1 x1 + w2 x2 + b > 0, otherwise 0. Every
      unit with w1, w2 and b in {-2, -1.75, ..., 2} is tried (17^3 = 4913 units).
      Known result used as a check: a threshold unit realises 14 of the 16 two-input
      truth tables, all except XOR and XNOR. The numbers of grid units that compute
      AND and OR are also counted by hand (120 and 204), to confirm that the search
      covers the grid as specified.
    - Networks that do compute XOR: two hidden threshold units, OR = [x1 + x2 > 0.5]
      and AND = [x1 + x2 > 1.5], with the linear read-out OR - AND; and a single
      threshold unit with direct linear paths, x1 + x2 - 2 AND.

(c) Memory. Three one-variable systems, integrated by fourth-order Runge-Kutta (RK4,
    step 0.005) to t = 20 from the starts -2, -0.5, -0.01, 0.01, 0.5, 2:
        dx/dt = -x        linear, with loss   closed form x0 exp(-t)
        dx/dt = +x        linear, with gain   closed form x0 exp(+t)
        dx/dt = x - x^3   the gain system plus one cubic term
                          closed form x0 / sqrt(x0^2 + (1 - x0^2) exp(-2t))
    An attractor is a state that nearby starts converge to. The first system has one
    (x = 0), the second none (it runs away), the third two (x = -1 and x = +1).

(d) Rhythm. Four oscillators in the variables (x, v = dx/dt), integrated by RK4 with
    step 0.005 to t = 100, started at rest (v = 0) from x = 0.1 and from x = 4.0:
        x'' = -mu x' - x               linear, with loss
        x'' = -x                       linear, no loss or gain (harmonic oscillator)
        x'' = +mu x' - x               linear, with gain
        x'' = mu (1 - x^2) x' - x      van der Pol: the gain oscillator plus the single
                                       nonlinear term -mu x^2 x'
    with mu = 1. "Amplitude" is |x| at the last turning point (v = 0) before t = 100.
    A turning point is located by Newton's method on the length of one RK4 step taken
    from the sample just before it, so it is as accurate as the trajectory itself.

Exact and approximate
---------------------
Exact: the least-squares solution (rational arithmetic), the threshold-unit search
(multiples of 1/4 are exact in binary floating point) and the XOR networks.
Rounding only: part (a); the differences reported there are floating-point noise.
Numerical integration: parts (c) and (d). RK4 has global error of order dt^4; it is
measured against the closed forms of every linear system and of the cubic one. The
van der Pol limit cycle has no closed form. Its amplitude at mu = 1, 2.0086, is a
long-established numerical value. Two further checks support the digits printed:
doubling the step changes the amplitude by less than 1e-8 (by 7e-10 in fact, so the
dt = 0.005 value is good to about 5e-11), and the same code run at
mu = 0.2 (started at x = 2, v = 0) reproduces the Lindstedt-Poincare perturbation
series
    amplitude = 2 + mu^2/96 - 1033 mu^4/552960 + O(mu^6).

Limitations
-----------
These are illustrations of theorems, not proofs, and not new science.
- Linear systems can keep an initial value in a neutral mode: dx/dt = 0, or the
  undamped oscillator of part (d), which keeps whatever amplitude it is given. Such
  states are not attractors: a disturbance is neither corrected nor forgotten.
  Parts (c) and (d) are statements about attractors only.
- In part (c) the linear solution x0 exp(-t) keeps the sign of x0 at every finite
  time. What is lost is any trace of finite size: 2e-9 of the start is left at
  t = 20, and that keeps shrinking.
- Part (b) assumes the two inputs enter as the coordinates x1 and x2. A linear map
  acting on a one-hot code of the pair (one basis state per input pair) can realise
  any truth table; making that code from x1 and x2 is itself a nonlinear step.
  Quantum gates act on such a code: CNOT is a linear (permutation) matrix on the
  four basis states and sends |x1, x2> to |x1, x1 XOR x2>. So nothing here limits
  quantum dynamics, which is linear in the state vector.
- Nothing here is infinite-dimensional or time-varying, and nothing shows that
  brains are nonlinear or that nonlinearity is sufficient for anything further.

Standard library only (fractions is used for the exact arithmetic). Deterministic.
Runs in about a second.
"""

import argparse
import itertools
import json
import math
import random
import sys
from fractions import Fraction

MODEL = "m06"
TITLE = "What strictly linear classical dynamics cannot do"
CLAIM_LINES = [
    "A strictly linear system cannot compute a nonlinear function, cannot gain power from",
    "depth, cannot hold a memory in multiple attractors, and cannot generate a self-sustained",
    "rhythm of fixed amplitude. One nonlinearity changes each of these. Parts (a) to (d) take",
    "the four statements in turn; each sets a linear system beside the same system with one",
    "nonlinear element added.",
]
NOT_SHOWN_LINES = [
    "That brains are nonlinear: that is an empirical matter, cited in the write-up, not derived here.",
    "Anything about infinite-dimensional or time-varying linear systems.",
    "Anything about other input codes: on a one-hot code a linear map can be XOR (CNOT is one).",
    "That nonlinearity is sufficient for anything further; the four parts show what it is needed for.",
]

# ------------------------------------------------------------------ parameters

SEED_DEPTH = 6                # (a) depth
N_LAYERS = 12
LAYER_WIDTH = 4
N_INPUTS = 100
RELU_AFTER_LAYER = 6          # the contrast: one ReLU on the first unit of this layer
TOL_DEPTH = 1e-9              # relative
MIN_RELU_DEFECT = 1e-6        # 1000 x TOL_DEPTH; the defect is typically 0.1 to 1

SEED_AFFINE = 7               # (b) XOR
N_AFFINE_MAPS = 100
GRID_MIN, GRID_MAX, GRID_STEP = -2.0, 2.0, 0.25
TOL_AFFINE = 1e-12
INPUT_PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]
TRUTH_TABLES = {"XOR": (0, 1, 1, 0), "AND": (0, 0, 0, 1), "OR": (0, 1, 1, 1)}
XNOR = (1, 0, 0, 1)

DT = 0.005                    # RK4 step for (c) and (d)

MEMORY_T_END = 20.0           # (c) memory
MEMORY_STARTS = [-2.0, -0.5, -0.01, 0.01, 0.5, 2.0]
MEMORY_SERIES_EVERY = 50      # steps between stored points (0.25 time units)
TOL_MEMORY = 1e-6

RHYTHM_T_END = 100.0          # (d) rhythm
RHYTHM_STARTS = [0.1, 4.0]
MU = 1.0
RHYTHM_SERIES_T_END = 40.0
RHYTHM_SERIES_EVERY = 40      # steps between stored points (0.2 time units)
VDP_AMPLITUDE = 2.009         # known numerical value for mu = 1 (2.0086 to five figures)
TOL_VDP = 0.01
TOL_HARMONIC = 1e-3           # relative
TOL_RK4 = 1e-8                # linear oscillators; RK4 theory gives t dt^4/120 = 5.2e-10
TOL_SAME_CYCLE = 1e-9
TOL_STEP = 1e-8               # change of the amplitude when dt is doubled; RK4 error ~ dt^4
TOL_SCALING = 1e-9            # relative
SMALL_MU = 0.2
SMALL_MU_START = 2.0          # the limit-cycle amplitude as mu -> 0
TOL_SERIES = 1e-8             # the next series term, 1019689 mu^6/55738368000, is 1.2e-9
NEWTON_STEPS = 3              # the first guess is already within 1e-5 of the turning point


def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


# ------------------------------------------------------------ part (a): depth

def random_matrix(rng, n):
    return [[rng.uniform(-1.0, 1.0) for _ in range(n)] for _ in range(n)]


def random_vector(rng, n):
    return [rng.uniform(-1.0, 1.0) for _ in range(n)]


def dot(u, v):
    """Sum of products, added left to right.

    A plain loop, because the built-in sum() rounds floats differently from Python 3.12
    on, which would change the rounding-level digits this part reports.
    """
    total = 0.0
    for a, b in zip(u, v):
        total += a * b
    return total


def mat_vec(matrix, vector):
    return [dot(row, vector) for row in matrix]


def mat_mul(a, b):
    columns = list(zip(*b))
    return [[dot(row, column) for column in columns] for row in a]


def run_layers(layers, x, relu_after=None):
    """Feed x through the layers in order, layer 1 first.

    If relu_after is given, the first unit of that layer's output goes through one
    ReLU, max(0, .); every other unit of every layer stays linear.
    """
    for number, weights in enumerate(layers, start=1):
        x = mat_vec(weights, x)
        if number == relu_after:
            x = [max(0.0, x[0])] + x[1:]
    return x


def product_matrix(layers):
    """The single matrix W_L ... W_2 W_1. Layer 1 acts first, so it is the right-most factor."""
    product = layers[0]
    for weights in layers[1:]:
        product = mat_mul(weights, product)
    return product


def max_abs(vector):
    return max(abs(value) for value in vector)


def relative_difference(vector, reference):
    return max_abs([a - b for a, b in zip(vector, reference)]) / max_abs(reference)


def additivity_defect(network, x, y):
    """max|f(x + y) - f(x) - f(y)| / (max|f(x)| + max|f(y)|); zero for a linear map."""
    f_x, f_y = network(x), network(y)
    f_sum = network([a + b for a, b in zip(x, y)])
    defect = max_abs([c - a - b for a, b, c in zip(f_x, f_y, f_sum)])
    return defect / (max_abs(f_x) + max_abs(f_y))


def build_depth():
    rng = random.Random(SEED_DEPTH)
    layers = [random_matrix(rng, LAYER_WIDTH) for _ in range(N_LAYERS)]
    inputs = [random_vector(rng, LAYER_WIDTH) for _ in range(N_INPUTS)]
    single = product_matrix(layers)

    def linear_network(x):
        return run_layers(layers, x)

    def relu_network(x):
        return run_layers(layers, x, relu_after=RELU_AFTER_LAYER)

    gap_linear = [relative_difference(linear_network(x), mat_vec(single, x)) for x in inputs]
    gap_relu = [relative_difference(relu_network(x), mat_vec(single, x)) for x in inputs]
    pairs = list(zip(inputs[0::2], inputs[1::2]))
    defect_linear = max(additivity_defect(linear_network, x, y) for x, y in pairs)
    defect_relu = max(additivity_defect(relu_network, x, y) for x, y in pairs)

    results = {
        "depth_linear_vs_single_matrix": max(gap_linear),
        "depth_relu_vs_single_matrix": max(gap_relu),
        "depth_linear_additivity_defect": defect_linear,
        "depth_relu_additivity_defect": defect_relu,
        "depth_weights_in_layers": N_LAYERS * LAYER_WIDTH ** 2,
        "depth_numbers_in_single_matrix": LAYER_WIDTH ** 2,
    }
    series = {
        "depth_input_index": list(range(1, N_INPUTS + 1)),
        "depth_linear_gap_per_input": gap_linear,
        "depth_relu_gap_per_input": gap_relu,
    }
    checks = [
        make_check(
            "(a) %d linear layers equal the single product matrix" % N_LAYERS,
            max(gap_linear) < TOL_DEPTH,
            "max relative difference over %d inputs %.1e; limit %.0e"
            % (N_INPUTS, max(gap_linear), TOL_DEPTH)),
        make_check(
            "(a) superposition holds for the linear layers and fails with a single ReLU",
            defect_linear < TOL_DEPTH and defect_relu > MIN_RELU_DEFECT,
            "max additivity defect over %d input pairs: linear %.1e (limit %.0e); one ReLU %.3f "
            "(far above rounding expected; must exceed %.0e)"
            % (len(pairs), defect_linear, TOL_DEPTH, defect_relu, MIN_RELU_DEFECT)),
    ]
    return results, series, checks


# -------------------------------------------------------------- part (b): XOR

def solve_exact(matrix, rhs):
    """Solve matrix * x = rhs by Gauss-Jordan elimination in exact fractions."""
    n = len(rhs)
    rows = [[Fraction(value) for value in row] + [Fraction(b)] for row, b in zip(matrix, rhs)]
    for col in range(n):
        pivot = next(r for r in range(col, n) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [value / rows[col][col] for value in rows[col]]
        for r in range(n):
            if r != col:
                factor = rows[r][col]
                rows[r] = [value - factor * p for value, p in zip(rows[r], rows[col])]
    return [rows[r][n] for r in range(n)]


def least_squares_affine(table):
    """Exact least-squares fit of a truth table by y = w1 x1 + w2 x2 + b.

    Solves the normal equations (X^T X) theta = X^T y with rows X = (x1, x2, 1).
    Returns w1, w2, b and the mean squared error, all as fractions.
    """
    design = [(x1, x2, 1) for x1, x2 in INPUT_PAIRS]
    normal = [[sum(row[i] * row[j] for row in design) for j in range(3)] for i in range(3)]
    moments = [sum(row[i] * y for row, y in zip(design, table)) for i in range(3)]
    w1, w2, b = solve_exact(normal, moments)
    errors = [w1 * x1 + w2 * x2 + b - y for (x1, x2), y in zip(INPUT_PAIRS, table)]
    mse = sum(error * error for error in errors) / len(errors)
    return w1, w2, b, mse


def superposition_defect(table):
    """D = f(1,1) - f(1,0) - f(0,1) + f(0,0) for outputs listed in INPUT_PAIRS order."""
    f00, f01, f10, f11 = table
    return f11 - f10 - f01 + f00


def threshold_unit(w1, w2, b, x1, x2):
    """Linear threshold unit: 1 when w1 x1 + w2 x2 + b > 0, otherwise 0."""
    return 1 if w1 * x1 + w2 * x2 + b > 0 else 0


def grid_truth_tables():
    """Truth table of every threshold unit on the grid, as {table: number of units}."""
    n_values = int(round((GRID_MAX - GRID_MIN) / GRID_STEP)) + 1
    values = [GRID_MIN + GRID_STEP * k for k in range(n_values)]
    counts = {}
    for w1, w2, b in itertools.product(values, repeat=3):
        table = tuple(threshold_unit(w1, w2, b, x1, x2) for x1, x2 in INPUT_PAIRS)
        counts[table] = counts.get(table, 0) + 1
    return counts


def agreement(table, target):
    """Number of the four input pairs on which two truth tables agree."""
    return sum(1 for a, b in zip(table, target) if a == b)


def xor_network(x1, x2):
    """Hidden units OR and AND, then two read-outs that both equal XOR.

    Returns (OR, AND, OR - AND, x1 + x2 - 2 AND). The first read-out uses two hidden
    threshold units; the second uses one, plus direct linear paths from the inputs.
    """
    h_or = threshold_unit(1.0, 1.0, -0.5, x1, x2)
    h_and = threshold_unit(1.0, 1.0, -1.5, x1, x2)
    return h_or, h_and, h_or - h_and, x1 + x2 - 2 * h_and


def hand_counts(steps):
    """Number of grid units that compute AND and OR, counted by hand.

    Work in units of the grid step, with `steps` steps from 0 to GRID_MAX, and write
    b = -c. AND needs c >= 0, w1 <= c, w2 <= c and w1 + w2 > c, which leaves
    c (c + 1) / 2 units for each c. OR needs c >= 0, w1 > c and w2 > c, which leaves
    (steps - c)^2 units for each c.
    """
    and_units = sum(c * (c + 1) // 2 for c in range(steps + 1))
    or_units = sum((steps - c) ** 2 for c in range(steps + 1))
    return and_units, or_units


def best_on_grid(grid, target):
    """Most inputs any grid unit gets right for a target table, and how many units reach that."""
    top = max(agreement(table, target) for table in grid)
    units = sum(count for table, count in grid.items() if agreement(table, target) == top)
    return {"correct": top, "units": units}


def largest_affine_defect():
    """Largest |D| over seeded random affine maps y = a1 x1 + a2 x2 + a0."""
    rng = random.Random(SEED_AFFINE)
    largest = 0.0
    for _ in range(N_AFFINE_MAPS):
        a1, a2, a0 = (rng.uniform(-2.0, 2.0) for _ in range(3))
        outputs = [a1 * x1 + a2 * x2 + a0 for x1, x2 in INPUT_PAIRS]
        largest = max(largest, abs(superposition_defect(outputs)))
    return largest


def table_name(table):
    names = {TRUTH_TABLES["XOR"]: "XOR", XNOR: "XNOR"}
    return names.get(table, str(table))


def build_xor():
    xor = TRUTH_TABLES["XOR"]

    fits = {}
    for name, table in TRUTH_TABLES.items():
        w1, w2, b, mse = least_squares_affine(table)
        fits[name] = {"w1": w1, "w2": w2, "b": b, "mse": mse,
                      "defect": superposition_defect(table)}

    grid = grid_truth_tables()
    n_units = sum(grid.values())
    best = {name: best_on_grid(grid, table) for name, table in TRUTH_TABLES.items()}
    units_by_xor_score = [sum(count for table, count in grid.items()
                              if agreement(table, xor) == score) for score in range(5)]
    missing = [table for table in itertools.product((0, 1), repeat=4) if table not in grid]

    steps = int(round(GRID_MAX / GRID_STEP))
    values_per_axis = 2 * steps + 1
    and_units_by_hand, or_units_by_hand = hand_counts(steps)
    and_units = grid.get(TRUTH_TABLES["AND"], 0)
    or_units = grid.get(TRUTH_TABLES["OR"], 0)

    network_rows = [[x1, x2] + list(xor_network(x1, x2)) for x1, x2 in INPUT_PAIRS]
    two_hidden = tuple(row[4] for row in network_rows)
    one_hidden = tuple(row[5] for row in network_rows)

    affine_defect = largest_affine_defect()

    results = {
        "affine_fits": {name: {key: str(value) for key, value in fit.items()}
                        for name, fit in fits.items()},
        "xor_fit_weights": [float(fits["XOR"]["w1"]), float(fits["XOR"]["w2"])],
        "xor_fit_bias": float(fits["XOR"]["b"]),
        "xor_fit_mean_squared_error": float(fits["XOR"]["mse"]),
        "threshold_units_searched": n_units,
        "threshold_best": best,
        "xor_best_threshold_accuracy": best["XOR"]["correct"] / 4.0,
        "truth_tables_realised": len(grid),
        "truth_tables_missing": [table_name(table) for table in missing],
        "xor_network_rows": network_rows,
        "random_affine_maps_largest_defect": affine_defect,
    }
    series = {
        "xor_inputs_correct": list(range(5)),
        "xor_threshold_units_with_that_score": units_by_xor_score,
    }

    f = fits["XOR"]
    checks = [
        make_check(
            "(b) least-squares affine fit to XOR is w = (0, 0), b = 1/2, error 1/4",
            (f["w1"], f["w2"], f["b"], f["mse"]) == (0, 0, Fraction(1, 2), Fraction(1, 4)),
            "normal equations give w1 = %s, w2 = %s, b = %s, mean squared error %s (exact fractions)"
            % (f["w1"], f["w2"], f["b"], f["mse"])),
        make_check(
            "(b) least-squares error equals D^2/16 (second method)",
            all(fit["mse"] == Fraction(fit["defect"] ** 2, 16) for fit in fits.values()),
            "; ".join("%s: error %s, D = %d, D^2/16 = %s"
                      % (name, fit["mse"], fit["defect"], Fraction(fit["defect"] ** 2, 16))
                      for name, fit in fits.items())),
        make_check(
            "(b) no threshold unit on the grid computes XOR; best is 3 of 4",
            best["XOR"]["correct"] == 3 and best["AND"]["correct"] == 4 and best["OR"]["correct"] == 4,
            "best over %d units: XOR %d/4, AND %d/4, OR %d/4 (AND and OR show the search can succeed)"
            % (n_units, best["XOR"]["correct"], best["AND"]["correct"], best["OR"]["correct"])),
        make_check(
            "(b) the search covers the grid as specified (unit counts agree with a hand count)",
            n_units == values_per_axis ** 3
            and and_units == and_units_by_hand and or_units == or_units_by_hand,
            "%d units, expected %d^3 = %d; units that compute AND %d (by hand %d), OR %d (by hand %d)"
            % (n_units, values_per_axis, values_per_axis ** 3,
               and_units, and_units_by_hand, or_units, or_units_by_hand)),
        make_check(
            "(b) the grid realises 14 of the 16 truth tables, all but XOR and XNOR",
            len(grid) == 14 and sorted(missing) == sorted([xor, XNOR]),
            "realised %d; missing %s; known count of linearly separable two-input functions is 14"
            % (len(grid), ", ".join(table_name(table) for table in missing))),
        make_check(
            "(b) networks with hidden threshold units compute XOR exactly",
            two_hidden == xor and one_hidden == xor,
            "OR - AND gives %s; x1 + x2 - 2 AND gives %s; XOR is %s" % (two_hidden, one_hidden, xor)),
        make_check(
            "(b) superposition identity holds for random affine maps, not for XOR or AND",
            affine_defect < TOL_AFFINE
            and fits["XOR"]["defect"] == -2 and fits["AND"]["defect"] == 1,
            "largest |D| over %d random affine maps %.1e (limit %.0e); D = %d for XOR, %d for AND"
            % (N_AFFINE_MAPS, affine_defect, TOL_AFFINE,
               fits["XOR"]["defect"], fits["AND"]["defect"])),
    ]
    return results, series, checks


# ------------------------------------------------------- Runge-Kutta integrator

def rk4_step(deriv, state, dt):
    """One classical fourth-order Runge-Kutta step for d(state)/dt = deriv(state)."""
    k1 = deriv(state)
    k2 = deriv(tuple(s + 0.5 * dt * k for s, k in zip(state, k1)))
    k3 = deriv(tuple(s + 0.5 * dt * k for s, k in zip(state, k2)))
    k4 = deriv(tuple(s + dt * k for s, k in zip(state, k3)))
    return tuple(s + dt / 6.0 * (a + 2.0 * b + 2.0 * c + d)
                 for s, a, b, c, d in zip(state, k1, k2, k3, k4))


def integrate(deriv, start, dt, n_steps):
    """RK4 trajectory [state(0), state(dt), ..., state(n_steps dt)]."""
    states = [tuple(start)]
    for _ in range(n_steps):
        states.append(rk4_step(deriv, states[-1], dt))
    return states


# ----------------------------------------------------------- part (c): memory

def decay(state):
    """dx/dt = -x"""
    return (-state[0],)


def growth(state):
    """dx/dt = +x"""
    return (state[0],)


def bistable(state):
    """dx/dt = x - x^3"""
    x = state[0]
    return (x - x ** 3,)


def decay_exact(x0, t):
    return x0 * math.exp(-t)


def growth_exact(x0, t):
    return x0 * math.exp(t)


def bistable_exact(x0, t):
    """Closed form of dx/dt = x - x^3: with u = 1/x^2, du/dt = 2 - 2u."""
    return x0 / math.sqrt(x0 * x0 + (1.0 - x0 * x0) * math.exp(-2.0 * t))


MEMORY_SYSTEMS = [
    ("linear_loss", decay, decay_exact),
    ("linear_gain", growth, growth_exact),
    ("bistable", bistable, bistable_exact),
]


def count_distinct(values, resolution):
    """Number of different values once each is rounded to the given resolution."""
    return len(set(round(value / resolution) for value in values))


def build_memory():
    n_steps = int(round(MEMORY_T_END / DT))
    finals = {}
    worst_error = {}
    series = {"memory_t": [i * DT for i in range(0, n_steps + 1, MEMORY_SERIES_EVERY)]}
    for key, deriv, exact in MEMORY_SYSTEMS:
        finals[key] = []
        worst_error[key] = 0.0
        for x0 in MEMORY_STARTS:
            xs = [state[0] for state in integrate(deriv, (x0,), DT, n_steps)]
            for i, x in enumerate(xs):
                reference = exact(x0, i * DT)
                error = abs(x - reference) / max(1.0, abs(reference))
                worst_error[key] = max(worst_error[key], error)
            finals[key].append(xs[-1])
            series["memory_%s_start_%g" % (key, x0)] = xs[::MEMORY_SERIES_EVERY]

    signs = [math.copysign(1.0, x0) for x0 in MEMORY_STARTS]
    loss_miss = max(abs(x) for x in finals["linear_loss"])
    bistable_miss = max(abs(x - s) for x, s in zip(finals["bistable"], signs))
    loss_states = count_distinct(finals["linear_loss"], TOL_MEMORY)
    bistable_states = count_distinct(finals["bistable"], TOL_MEMORY)

    results = {
        "memory_starts": MEMORY_STARTS,
        "memory_final_linear_loss": finals["linear_loss"],
        "memory_final_linear_gain": finals["linear_gain"],
        "memory_final_bistable": finals["bistable"],
        "memory_end_states_linear_loss": loss_states,
        "memory_end_states_bistable": bistable_states,
        "memory_linear_loss_shrink_factor": math.exp(-MEMORY_T_END),
        "memory_linear_gain_growth_factor": math.exp(MEMORY_T_END),
        "memory_rk4_worst_error": worst_error,
    }
    checks = [
        make_check(
            "(c) linear dx/dt = -x ends at 0 from every start (one attractor)",
            loss_miss < TOL_MEMORY and loss_states == 1,
            "largest |x(%g)| %.1e; limit %.0e; distinct end states %d"
            % (MEMORY_T_END, loss_miss, TOL_MEMORY, loss_states)),
        make_check(
            "(c) dx/dt = x - x^3 ends at sign(x0) from every start (two attractors)",
            bistable_miss < TOL_MEMORY and bistable_states == 2,
            "largest |x(%g) - sign(x0)| %.1e; limit %.0e; distinct end states %d"
            % (MEMORY_T_END, bistable_miss, TOL_MEMORY, bistable_states)),
        make_check(
            "(c) RK4 follows the closed-form solutions of all three systems",
            max(worst_error.values()) < TOL_MEMORY,
            "max |x - exact| / max(1, |exact|) over every step and start: "
            "%.1e (-x), %.1e (+x), %.1e (x - x^3); limit %.0e"
            % (worst_error["linear_loss"], worst_error["linear_gain"],
               worst_error["bistable"], TOL_MEMORY)),
    ]
    return results, series, checks


# ----------------------------------------------------------- part (d): rhythm

def linear_oscillator(gain):
    """x'' = gain x' - x as a first-order system in (x, v). gain = 0 is the harmonic oscillator."""
    def deriv(state):
        x, v = state
        return (v, gain * v - x)
    return deriv


def van_der_pol(mu):
    """x'' = mu (1 - x^2) x' - x: the linear oscillator with gain mu plus the term -mu x^2 x'."""
    def deriv(state):
        x, v = state
        return (v, mu * (1.0 - x * x) * v - x)
    return deriv


def linear_oscillator_exact(a0, gain, t):
    """Closed-form (x, v) of x'' = gain x' - x started at x = a0, v = 0 (needs |gain| < 2)."""
    w = math.sqrt(1.0 - 0.25 * gain * gain)
    envelope = a0 * math.exp(0.5 * gain * t)
    x = envelope * (math.cos(w * t) - 0.5 * gain / w * math.sin(w * t))
    v = -envelope * math.sin(w * t) / w
    return x, v


def last_turning_point_exact(a0, gain, t_end):
    """Closed-form time and size |x| of the last turning point of that solution before t_end.

    v(t) is proportional to sin(w t), so the turning points are at t_k = k pi / w,
    where |x| = a0 exp(gain t_k / 2).
    """
    w = math.sqrt(1.0 - 0.25 * gain * gain)
    t_k = math.floor(t_end * w / math.pi) * math.pi / w
    return t_k, a0 * math.exp(0.5 * gain * t_k)


def linear_oscillator_errors(a0, gain, final_state, last_turning_point):
    """How far an RK4 run of x'' = gain x' - x is from its closed form.

    Returns the error of (x, v) at RHYTHM_T_END relative to the envelope
    a0 exp(gain t / 2), the error in the time of the last turning point, and the
    relative error of |x| there.
    """
    x, v = final_state
    x_exact, v_exact = linear_oscillator_exact(a0, gain, RHYTHM_T_END)
    envelope = a0 * math.exp(0.5 * gain * RHYTHM_T_END)
    t_found, size_found = last_turning_point
    t_exact, size_exact = last_turning_point_exact(a0, gain, RHYTHM_T_END)
    return {"state": max(abs(x - x_exact), abs(v - v_exact)) / envelope,
            "turning_time": abs(t_found - t_exact),
            "turning_size": abs(size_found / size_exact - 1.0)}


def turning_points(deriv, states, dt):
    """Times and sizes |x| of the turning points (v = 0) of an oscillation.

    A turning point lies between two samples whose velocities differ in sign. It is
    located by Newton's method on the length s of one RK4 step taken from the earlier
    sample: solve v(s) = 0, with dv/ds given by the equation of motion. The turning
    points are the peaks of |x(t)|. A sample with v exactly zero (the start, which is
    at rest) does not open an interval.
    """
    points = []
    for i in range(len(states) - 1):
        v_before, v_after = states[i][1], states[i + 1][1]
        if v_before != 0.0 and v_before * v_after <= 0.0:
            s = dt * v_before / (v_before - v_after)
            for _ in range(NEWTON_STEPS):
                state = rk4_step(deriv, states[i], s)
                s -= state[1] / deriv(state)[1]
            x, _ = rk4_step(deriv, states[i], s)
            points.append((i * dt + s, abs(x)))
    return points


def final_amplitude(deriv, a0, dt, n_steps):
    """|x| at the last turning point of a run released at rest from x = a0.

    The release point counts as a turning point, so a run that never turns (one that
    runs away) reports its start and fails the checks instead of stopping the script.
    """
    states = integrate(deriv, (a0, 0.0), dt, n_steps)
    peaks = [(0.0, a0)] + turning_points(deriv, states, dt)
    return peaks[-1][1]


def lindstedt_amplitude(mu):
    """Limit-cycle amplitude of the van der Pol oscillator to fourth order in mu."""
    return 2.0 + mu ** 2 / 96.0 - 1033.0 * mu ** 4 / 552960.0


RHYTHM_SYSTEMS = [
    # key, label, right-hand side, gain of the linear system (None for van der Pol)
    ("linear_loss", "linear, with loss        x'' = -mu x' - x", linear_oscillator(-MU), -MU),
    ("harmonic", "linear, no loss or gain  x'' = -x", linear_oscillator(0.0), 0.0),
    ("linear_gain", "linear, with gain        x'' = +mu x' - x", linear_oscillator(MU), MU),
    ("van_der_pol", "van der Pol              x'' = mu (1 - x^2) x' - x", van_der_pol(MU), None),
]


def run_oscillators(n_steps):
    """Integrate every oscillator from every start.

    Returns the final amplitudes by system, one table row per run, the series for
    plotting, and the worst closed-form errors of the three linear oscillators.
    """
    n_series = int(round(RHYTHM_SERIES_T_END / DT))
    series = {"rhythm_t": [i * DT for i in range(0, n_series + 1, RHYTHM_SERIES_EVERY)]}
    finals = {}
    runs = []
    linear_error = {"state": 0.0, "turning_time": 0.0, "turning_size": 0.0}
    for key, label, deriv, gain in RHYTHM_SYSTEMS:
        finals[key] = []
        for a0 in RHYTHM_STARTS:
            states = integrate(deriv, (a0, 0.0), DT, n_steps)
            peaks = [(0.0, a0)] + turning_points(deriv, states, DT)   # released at rest
            amplitude = peaks[-1][1]
            finals[key].append(amplitude)
            runs.append({"system": key, "label": label, "start": a0,
                         "final_amplitude": amplitude, "final_over_start": amplitude / a0})
            tag = "%s_start_%g" % (key, a0)
            series["rhythm_peak_t_" + tag] = [t for t, _ in peaks]
            series["rhythm_peak_height_" + tag] = [height for _, height in peaks]
            if key in ("harmonic", "van_der_pol"):
                series["rhythm_x_" + tag] = [state[0] for state
                                             in states[:n_series + 1:RHYTHM_SERIES_EVERY]]
            if gain is not None:
                errors = linear_oscillator_errors(a0, gain, states[-1], peaks[-1])
                for name, error in errors.items():
                    linear_error[name] = max(linear_error[name], error)
    return finals, runs, series, linear_error


def build_rhythm():
    n_steps = int(round(RHYTHM_T_END / DT))
    finals, runs, series, linear_error = run_oscillators(n_steps)

    start_ratio = RHYTHM_STARTS[1] / RHYTHM_STARTS[0]
    final_ratio = {key: values[1] / values[0] for key, values in finals.items()}
    linear_keys = ["linear_loss", "harmonic", "linear_gain"]
    scaling_miss = max(abs(final_ratio[key] / start_ratio - 1.0) for key in linear_keys)
    harmonic_miss = max(abs(amplitude / a0 - 1.0)
                        for amplitude, a0 in zip(finals["harmonic"], RHYTHM_STARTS))
    vdp = finals["van_der_pol"]

    coarse_amplitude = final_amplitude(van_der_pol(MU), RHYTHM_STARTS[0], 2.0 * DT, n_steps // 2)
    step_change = abs(coarse_amplitude - vdp[0])

    small_mu_amplitude = final_amplitude(van_der_pol(SMALL_MU), SMALL_MU_START, DT, n_steps)
    small_mu_series = lindstedt_amplitude(SMALL_MU)

    results = {
        "rhythm_runs": runs,
        "rhythm_final_amplitudes": finals,
        "rhythm_final_amplitude_ratio": final_ratio,
        "rhythm_start_amplitude_ratio": start_ratio,
        "vdp_limit_cycle_amplitude": 0.5 * (vdp[0] + vdp[1]),
        "vdp_amplitude_difference_between_starts": abs(vdp[1] - vdp[0]),
        "vdp_amplitude_change_when_dt_doubled": step_change,
        "vdp_perturbation_series_amplitude": lindstedt_amplitude(MU),
        "vdp_small_mu": SMALL_MU,
        "vdp_small_mu_amplitude": small_mu_amplitude,
        "vdp_small_mu_perturbation_series_amplitude": small_mu_series,
        "rhythm_rk4_worst_linear_error": linear_error,
    }
    checks = [
        make_check(
            "(d) harmonic oscillator keeps the amplitude it was given",
            harmonic_miss < TOL_HARMONIC,
            "final amplitudes %.9f and %.9f from starts %g and %g; max relative change %.1e; limit %.0e"
            % (finals["harmonic"][0], finals["harmonic"][1], RHYTHM_STARTS[0], RHYTHM_STARTS[1],
               harmonic_miss, TOL_HARMONIC)),
        make_check(
            "(d) RK4 and the turning-point finder match the closed forms of the linear oscillators",
            max(linear_error.values()) < TOL_RK4,
            "worst over the three: (x, v) at t = %g off by %.1e of the envelope; last turning point "
            "off by %.1e in time and %.1e in relative size; RK4 theory t dt^4/120 = %.1e; limit %.0e"
            % (RHYTHM_T_END, linear_error["state"], linear_error["turning_time"],
               linear_error["turning_size"], RHYTHM_T_END * DT ** 4 / 120.0, TOL_RK4)),
        make_check(
            "(d) van der Pol amplitude is %.3f from both starts" % VDP_AMPLITUDE,
            all(abs(amplitude - VDP_AMPLITUDE) < TOL_VDP for amplitude in vdp),
            "final amplitudes %.6f and %.6f from starts %g and %g; expected %.3f within %.2f"
            % (vdp[0], vdp[1], RHYTHM_STARTS[0], RHYTHM_STARTS[1], VDP_AMPLITUDE, TOL_VDP)),
        make_check(
            "(d) van der Pol forgets its starting amplitude; the linear oscillators scale with it",
            abs(vdp[1] - vdp[0]) < TOL_SAME_CYCLE and scaling_miss < TOL_SCALING,
            "starts differ %g-fold; van der Pol final amplitudes differ by %.1e (limit %.0e); "
            "linear ones stay %g-fold apart to within %.1e (relative limit %.0e)"
            % (start_ratio, abs(vdp[1] - vdp[0]), TOL_SAME_CYCLE,
               start_ratio, scaling_miss, TOL_SCALING)),
        make_check(
            "(d) van der Pol amplitude is converged in the step size",
            step_change < TOL_STEP,
            "dt = %g gives %.12f, dt = %g gives %.12f; change %.1e (limit %.0e); "
            "with error ~ dt^4 the finer value is off by about %.0e"
            % (2.0 * DT, coarse_amplitude, DT, vdp[0], step_change, TOL_STEP, step_change / 15.0)),
        make_check(
            "(d) van der Pol at mu = %g matches the perturbation series" % SMALL_MU,
            abs(small_mu_amplitude - small_mu_series) < TOL_SERIES,
            "integrated %.9f; 2 + mu^2/96 - 1033 mu^4/552960 = %.9f; difference %.1e; limit %.0e"
            % (small_mu_amplitude, small_mu_series,
               abs(small_mu_amplitude - small_mu_series), TOL_SERIES)),
    ]
    return results, series, checks


# ---------------------------------------------------------------------- build

def build():
    results, series, checks = {}, {}, []
    for part in (build_depth, build_xor, build_memory, build_rhythm):
        part_results, part_series, part_checks = part()
        results.update(part_results)
        series.update(part_series)
        checks.extend(part_checks)
    params = {
        "depth_seed": SEED_DEPTH, "depth_layers": N_LAYERS, "depth_width": LAYER_WIDTH,
        "depth_inputs": N_INPUTS, "depth_relu_after_layer": RELU_AFTER_LAYER,
        "depth_weight_range": [-1.0, 1.0],
        "xor_affine_seed": SEED_AFFINE, "xor_affine_maps": N_AFFINE_MAPS,
        "xor_grid": {"min": GRID_MIN, "max": GRID_MAX, "step": GRID_STEP},
        "xor_input_order": INPUT_PAIRS,
        "dt": DT,
        "memory_t_end": MEMORY_T_END, "memory_starts": MEMORY_STARTS,
        "rhythm_t_end": RHYTHM_T_END, "rhythm_starts": RHYTHM_STARTS, "rhythm_mu": MU,
        "rhythm_small_mu": SMALL_MU, "rhythm_small_mu_start": SMALL_MU_START,
        "tolerances": {
            "depth_relative": TOL_DEPTH, "depth_min_relu_defect": MIN_RELU_DEFECT,
            "affine_defect": TOL_AFFINE, "memory": TOL_MEMORY,
            "harmonic_relative": TOL_HARMONIC, "vdp_amplitude": TOL_VDP,
            "rk4_linear_relative": TOL_RK4, "vdp_same_cycle": TOL_SAME_CYCLE,
            "vdp_step_doubling": TOL_STEP,
            "linear_scaling_relative": TOL_SCALING, "vdp_series": TOL_SERIES,
        },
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


# --------------------------------------------------------------------- report

def table(header, rows):
    """Fixed-width table: first column left-aligned, the rest right-aligned."""
    widths = [max(len(cell) for cell in column) for column in zip(header, *rows)]
    lines = []
    for row in [header] + rows:
        cells = [row[0].ljust(widths[0])] + [cell.rjust(w) for cell, w in zip(row[1:], widths[1:])]
        lines.append("  " + "  ".join(cells))
    return lines


def amplitude_text(value):
    """Fixed point for ordinary amplitudes, scientific notation for runaway or vanishing ones."""
    if 1e-3 <= value < 1e3:
        return "%.6f" % value
    return "%.3e" % value


def parameter_lines(results):
    return ["Parameters",
            "  (a) depth     %d layers of %dx%d real matrices, entries uniform in [-1, 1], seed %d;"
            % (N_LAYERS, LAYER_WIDTH, LAYER_WIDTH, SEED_DEPTH),
            "                %d random inputs; contrast: one ReLU on one unit of layer %d"
            % (N_INPUTS, RELU_AFTER_LAYER),
            "  (b) XOR       threshold unit fires when w1 x1 + w2 x2 + b > 0; w1, w2, b from %g to %g"
            % (GRID_MIN, GRID_MAX),
            "                in steps of %g (%d units); %d random affine maps, seed %d"
            % (GRID_STEP, results["threshold_units_searched"], N_AFFINE_MAPS, SEED_AFFINE),
            "  (c) memory    RK4, dt = %g, to t = %g; starts %s"
            % (DT, MEMORY_T_END, ", ".join("%g" % x0 for x0 in MEMORY_STARTS)),
            "  (d) rhythm    RK4, dt = %g, to t = %g; mu = %g; started at rest from x = %s"
            % (DT, RHYTHM_T_END, MU, " and ".join("%g" % a0 for a0 in RHYTHM_STARTS)),
            "  units         dimensionless; time in units of the inverse rate or angular frequency"]


def depth_lines(results):
    lines = ["(a) Depth: %d layers against the single matrix W%d ... W1, on %d random inputs"
             % (N_LAYERS, N_LAYERS, N_INPUTS)]
    lines += table(
        ["network", "max rel. difference from W%d ... W1" % N_LAYERS, "max additivity defect"],
        [["%d linear layers" % N_LAYERS,
          "%.1e" % results["depth_linear_vs_single_matrix"],
          "%.1e" % results["depth_linear_additivity_defect"]],
         ["same, one unit of layer %d through a ReLU" % RELU_AFTER_LAYER,
          "%.3f" % results["depth_relu_vs_single_matrix"],
          "%.3f" % results["depth_relu_additivity_defect"]]])
    lines += ["  The %d weights of the layered network act as the %d numbers of one matrix."
              % (results["depth_weights_in_layers"], results["depth_numbers_in_single_matrix"]),
              "  A non-zero additivity defect means no single matrix reproduces the network."]
    return lines


def xor_lines(results):
    lines = ["(b) XOR: least-squares affine fit y = w1 x1 + w2 x2 + b (normal equations, exact)"]
    rows = []
    for name, fit in results["affine_fits"].items():
        defect = int(fit["defect"])
        rows.append([name, fit["w1"], fit["w2"], fit["b"], fit["mse"], fit["defect"],
                     str(Fraction(defect * defect, 16))])
    lines += table(["target", "w1", "w2", "b", "mean squared error", "defect D", "D^2/16"], rows)
    lines += ["  D = f(1,1) - f(1,0) - f(0,1) + f(0,0) is zero for every affine map;",
              "  the largest |D| over %d random affine maps is %.1e."
              % (N_AFFINE_MAPS, results["random_affine_maps_largest_defect"]),
              ""]

    lines.append("(b) XOR: best single threshold unit among the %d on the grid"
                 % results["threshold_units_searched"])
    rows = [[name, "%d of 4" % entry["correct"], "%d" % entry["units"]]
            for name, entry in results["threshold_best"].items()]
    lines += table(["target", "inputs correct", "units reaching that"], rows)
    lines += ["  The grid realises %d of the 16 two-input truth tables; missing: %s."
              % (results["truth_tables_realised"], ", ".join(results["truth_tables_missing"])),
              ""]

    lines.append("(b) XOR: networks with hidden threshold units,"
                 " OR = [x1 + x2 > 0.5], AND = [x1 + x2 > 1.5]")
    rows = [["%d" % value for value in row] + ["%d" % xor_value]
            for row, xor_value in zip(results["xor_network_rows"], TRUTH_TABLES["XOR"])]
    lines += table(["x1", "x2", "OR", "AND", "OR - AND", "x1 + x2 - 2 AND", "XOR"], rows)
    return lines


def memory_lines(results):
    lines = ["(c) Memory: state at t = %g" % MEMORY_T_END]
    rows = []
    for i, x0 in enumerate(MEMORY_STARTS):
        rows.append(["%g" % x0,
                     "%+.3e" % results["memory_final_linear_loss"][i],
                     "%+.3e" % results["memory_final_linear_gain"][i],
                     "%+.9f" % results["memory_final_bistable"][i]])
    lines += table(["start x0", "linear dx/dt = -x", "linear dx/dt = +x", "dx/dt = x - x^3"], rows)
    lines += ["  Distinct end states within %.0e: %d for dx/dt = -x, %d for dx/dt = x - x^3."
              % (TOL_MEMORY, results["memory_end_states_linear_loss"],
                 results["memory_end_states_bistable"]),
              "  dx/dt = -x shrinks every start by exp(-%g) = %.1e; dx/dt = +x grows it by %.1e"
              % (MEMORY_T_END, results["memory_linear_loss_shrink_factor"],
                 results["memory_linear_gain_growth_factor"]),
              "  and has no attractor. The cubic term turns that runaway into two attractors."]
    return lines


def rhythm_lines(results):
    lines = ["(d) Rhythm: amplitude at t = %g (|x| at the last turning point), mu = %g"
             % (RHYTHM_T_END, MU)]
    rows = [[run["label"], "%g" % run["start"], amplitude_text(run["final_amplitude"]),
             amplitude_text(run["final_over_start"])] for run in results["rhythm_runs"]]
    lines += table(["system", "start", "final amplitude", "final / start"], rows)
    ratio = results["rhythm_final_amplitude_ratio"]
    lines += ["  Final amplitude from start %g divided by that from start %g:"
              % (RHYTHM_STARTS[1], RHYTHM_STARTS[0]),
              "    with loss %.6f, no loss or gain %.6f, with gain %.6f, van der Pol %.6f"
              % (ratio["linear_loss"], ratio["harmonic"], ratio["linear_gain"], ratio["van_der_pol"]),
              "  A linear oscillator dies, keeps what it was given, or grows without bound.",
              "  Perturbation series 2 + mu^2/96 - 1033 mu^4/552960 for the van der Pol amplitude:",
              "    mu = %g: series %.6f, integrated %.6f (not a check: this mu is not small)"
              % (MU, results["vdp_perturbation_series_amplitude"],
                 results["vdp_limit_cycle_amplitude"]),
              "    mu = %g: series %.9f, integrated %.9f (started at x = %g)"
              % (SMALL_MU, results["vdp_small_mu_perturbation_series_amplitude"],
                 results["vdp_small_mu_amplitude"], SMALL_MU_START)]
    return lines


def report(output):
    results = output["results"]
    lines = [MODEL + "  " + TITLE, ""] + CLAIM_LINES + [""]
    for block in (parameter_lines, depth_lines, xor_lines, memory_lines, rhythm_lines):
        lines += block(results) + [""]

    lines.append("Checks")
    for check in output["checks"]:
        lines.append("  %s  %s" % ("PASS" if check["passed"] else "FAIL", check["name"]))
        lines.append("        " + check["detail"])
    passed = sum(check["passed"] for check in output["checks"])
    lines += ["  %d of %d checks passed" % (passed, len(output["checks"])), ""]

    lines.append("What this does not show")
    lines += ["  " + line for line in NOT_SHOWN_LINES]
    return "\n".join(lines)


def finite_or_none(value):
    """Copy of a JSON-ready structure with inf and nan replaced by None (null).

    Only a broken run (one that overflows) produces them; JSON has no way to write them.
    """
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, dict):
        return {key: finite_or_none(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [finite_or_none(item) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=MODEL + ": " + TITLE)
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the text report")
    args = parser.parse_args()

    output = build()
    if args.json:
        print(json.dumps(finite_or_none(output), allow_nan=False))
    else:
        print(report(output))
    return 0 if output["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
