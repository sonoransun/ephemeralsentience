#!/usr/bin/env python3
"""m07 -- No local, separable account reproduces entangled correlations (CHSH).

Claim
-----
Two separated sides, A and B, each choose one of two measurement settings
(a or a' on side A, b or b' on side B) and each record an outcome +1 or -1.
E(x, y) is the average product of the two outcomes for settings x and y, and

    S = E(a, b) + E(a, b') + E(a', b) - E(a', b')        (CHSH combination).

Every local model, in which each side's outcome depends only on its own
setting and on classical variables the two sides share, obeys |S| <= 2.
The two-qubit singlet state reaches |S| = 2 sqrt(2).  A separable state is a
local model (the shared variable says which product state was prepared, and
each side then answers from its own qubit alone), so neither a local
mechanism nor a separable state reproduces the singlet's correlations.

Why 2 is the local limit: if all four answers exist in advance, then

    S = A(a) [B(b) + B(b')] + A(a') [B(b) - B(b')],

where one bracket is 0 and the other is +2 or -2, so S is +2 or -2.  Shared
randomness only averages such values, and randomness used by one side alone
can be counted as part of the shared variables.

Model
-----
(a) All 16 deterministic local strategies: A fixes its answers to (a, a') and
    B fixes its answers to (b, b').
(b) 10,000 random mixtures of them.  Each mixture puts random weights on a
    random subset of 2 to 16 strategies; the subset is random so that the
    samples reach the edge of the set of local models, where the limit is
    tight, instead of clustering near its centre.
(c) A mechanical local model, called the shared-vector model below.  Each pair
    carries a shared unit vector at a uniformly random angle lambda in the
    plane.  A outputs sign(cos(theta_a - lambda)) and B outputs
    -sign(cos(theta_b - lambda)).  Its exact correlation is
    E = -1 + 2 d / pi, where d in [0, pi] is the angle between the two
    settings.  It is also estimated by Monte Carlo (200,000 pairs per setting
    pair) and searched over a grid of settings.
(d) The singlet (|01> - |10>) / sqrt(2).  E(a, b) is computed from the state
    vector and the spin operators as <psi| sigma(theta_a) x sigma(theta_b) |psi>,
    and a second time from Born-rule outcome probabilities.  The textbook
    result -cos(theta_a - theta_b) appears only as the expectation in a check.
    Control: the same state with its coherence removed (dephased),
    (|01><01| + |10><10|) / 2.  It is separable, keeps the perfect
    anticorrelation along z, has E = -cos(theta_a) cos(theta_b), and stays
    within the local limit.
(e) The Popescu-Rohrlich box, a table of outcome probabilities P(s, t | x, y).
    No table can give more than S = 4, because S is four correlations of size
    at most 1.  The box reaches 4 although neither side can use it to signal.
    Control: a deterministic rule that also gives S = 4, but only because B
    is told A's setting; the same no-signalling test must flag it.

Conventions and units
---------------------
- Outcomes are +1 or -1: spin components in units of hbar/2.  Angles are in
  radians.  Nothing else in the model carries a unit.
- A setting is an angle theta measured from the z axis in the x-z plane, and
  sigma(theta) = cos(theta) sigma_z + sin(theta) sigma_x.  These matrices are
  real, so real arithmetic is enough.
- Two-qubit basis order is |00>, |01>, |10>, |11> with A's qubit first and
  0 meaning spin up along z.
- sign(0) is taken as +1; it occurs with probability zero.
- Reference settings: a = 0, a' = pi/2, b = pi/4, b' = -pi/4.  The directions
  b', a, b, a' form a fan with pi/4 between neighbours, and the outer pair
  (a', b') is the one with the minus sign in S.  Which term has the minus
  sign matters: the angles 0, pi/2, pi/4, 3 pi/4 that are often quoted belong
  to the variant with the minus sign on E(a, b').  With the combination used
  here they give S = 0, because b' = 3 pi/4 is the direction b' = -pi/4
  reversed, which flips the sign of both terms that contain b'.  The script
  reports this value.
- Angle grid: k pi/16 for k = 0..31, the full circle, for each of the four
  settings independently: 32^4 = 1,048,576 settings.
- Sweep (for plotting): the family a = 0, a' = 2 phi, b = phi, b' = -phi,
  which passes through the reference settings at phi = pi/4.  Three setting
  pairs are then phi apart and the pair (a', b') is 3 phi apart, so
  S = 3 E(phi) - E(3 phi): cos(3 phi) - 3 cos(phi) for the singlet, and
  -6 + 12 phi / pi clipped to [-2, 2] for the shared-vector model.

Exact and approximate
---------------------
(a) uses integers and is exact.  (b), (d), (e) and the formula in (c) are
exact up to floating-point rounding (about 1e-15); their checks allow 1e-12,
and a grid maximum must also equal its limit within 1e-9.  The Monte Carlo
estimates in (c) are statistical: the standard error of one correlation is
sqrt((1 - E^2) / N) <= 0.0023 for N = 200,000, and the check allows 0.01.
The grid searches are exhaustive on the grid only.

Limitations
-----------
Two sides, two settings and two outcomes each; measurement directions in one
plane; grid step pi/16.  The limits 2 (Bell; Clauser, Horne, Shimony, Holt)
and 2 sqrt(2) (Tsirelson) hold for all settings by theorem; the searches
illustrate them and do not prove them.  Nothing here models an experiment or
its loopholes.  |S| <= 2 does not show that a state is separable: some
entangled states obey it.

Run:  python3 models/m07_chsh.py          (report)
      python3 models/m07_chsh.py --json   (one JSON object)
"""

import argparse
import itertools
import json
import math
import random
import sys

MODEL = "m07"
TITLE = "No local, separable account reproduces entangled correlations"
CLAIM_LINES = [
    "Every local model, in which each side's outcome depends only on its own setting",
    "and on shared classical variables, obeys |S| <= 2 for the CHSH combination",
    "S = E(a,b) + E(a,b') + E(a',b) - E(a',b'). The two-qubit singlet state reaches",
    "|S| = 2 sqrt(2), so no local mechanism and no separable state reproduces its",
    "correlations. No table of probabilities at all can exceed |S| = 4.",
]
CLAIM = " ".join(CLAIM_LINES)

PI = math.pi
OUTCOMES = (1, -1)
SETTING_PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]    # (x, y): 0 = unprimed, 1 = primed
OUTCOME_PAIRS = [(s, t) for s in OUTCOMES for t in OUTCOMES]
TERMS = ["E(a,b)", "E(a,b')", "E(a',b)", "E(a',b')"]

MIXTURES = 10000
MIXTURE_SEED = 1
MONTE_CARLO_SAMPLES = 200000                        # pairs per setting pair
MONTE_CARLO_SEED = 2
GRID_STEP = PI / 16.0
GRID_SIZE = 32                                      # k pi/16, k = 0..31: the full circle
SWEEP_STEPS = 64                                    # phi = k pi/64, k = 0..64
REFERENCE_SETTINGS = (0.0, PI / 2.0, PI / 4.0, -PI / 4.0)    # a, a', b, b'

LOCAL_LIMIT = 2.0
QUANTUM_LIMIT = 2.0 * math.sqrt(2.0)                # Tsirelson's bound
NO_SIGNALLING_LIMIT = 4.0

BOUND_TOLERANCE = 1e-12          # rounding only: a limit may not be exceeded by more
REACH_TOLERANCE = 1e-9           # a grid maximum must equal its limit this closely
MONTE_CARLO_TOLERANCE = 0.01     # at least 4.4 standard errors for 200,000 pairs

# Sums of floats use math.fsum, which is correctly rounded, so that the output
# does not depend on how the Python version in use implements sum().


# ----------------------------------------------------------------------------
# The CHSH combination
# ----------------------------------------------------------------------------

def chsh(e_ab, e_abp, e_apb, e_apbp):
    """S = E(a, b) + E(a, b') + E(a', b) - E(a', b').  A 'p' marks a primed setting."""
    return e_ab + e_abp + e_apb - e_apbp


def four_correlations(correlation, settings):
    """[E(a, b), E(a, b'), E(a', b), E(a', b')] for a function E(theta_a, theta_b)."""
    a, ap, b, bp = settings
    return [correlation(a, b), correlation(a, bp), correlation(ap, b), correlation(ap, bp)]


# ----------------------------------------------------------------------------
# (a), (b)  Deterministic local strategies and their mixtures
# ----------------------------------------------------------------------------

def deterministic_strategies():
    """All 16 ways to fix the answers in advance: A's to (a, a') and B's to (b, b')."""
    answers = list(itertools.product(OUTCOMES, repeat=2))
    return [(answers_a, answers_b) for answers_a in answers for answers_b in answers]


def strategy_chsh(strategy):
    """S for one strategy: each E(x, y) is the product of the two fixed answers."""
    (a, ap), (b, bp) = strategy
    return chsh(a * b, a * bp, ap * b, ap * bp)


def random_mixture(strategies, rng):
    """Random probability weights on a random subset of 2 to 16 strategies."""
    chosen = rng.sample(strategies, rng.randint(2, len(strategies)))
    weights = [rng.expovariate(1.0) for _ in chosen]
    total = math.fsum(weights)
    return [(weight / total, strategy) for weight, strategy in zip(weights, chosen)]


def mixture_chsh(mixture):
    """S for a mixture: each E(x, y) is the weighted average of the strategies' products."""
    e_ab = e_abp = e_apb = e_apbp = 0.0
    for weight, ((a, ap), (b, bp)) in mixture:
        e_ab += weight * a * b
        e_abp += weight * a * bp
        e_apb += weight * ap * b
        e_apbp += weight * ap * bp
    return chsh(e_ab, e_abp, e_apb, e_apbp)


# ----------------------------------------------------------------------------
# (c)  The shared-vector model
# ----------------------------------------------------------------------------

def sign(x):
    """+1 for x >= 0, otherwise -1."""
    return 1 if x >= 0.0 else -1


def outcome_a(theta_a, shared_angle):
    """Side A's outcome.  It uses A's own setting and the shared vector, nothing else."""
    return sign(math.cos(theta_a - shared_angle))


def outcome_b(theta_b, shared_angle):
    """Side B's outcome, with the opposite sign so that equal settings always disagree."""
    return -sign(math.cos(theta_b - shared_angle))


def angle_between(theta_a, theta_b):
    """Angle between two directions in the plane, reduced to the range [0, pi]."""
    d = abs(theta_a - theta_b) % (2.0 * PI)
    return min(d, 2.0 * PI - d)


def shared_vector_correlation(theta_a, theta_b):
    """Exact correlation of the shared-vector model: E = -1 + 2 d / pi.

    The two sign(cos) factors differ only when the shared vector lies in one of
    two wedges of opening d, a fraction d / pi of the circle.  There the product
    of the outcomes is +1; elsewhere it is -1.
    """
    return -1.0 + 2.0 * angle_between(theta_a, theta_b) / PI


def shared_vector_monte_carlo(theta_a, theta_b, samples, rng):
    """The same correlation, estimated by drawing a fresh shared vector for every pair."""
    total = 0
    for _ in range(samples):
        shared_angle = 2.0 * PI * rng.random()
        total += outcome_a(theta_a, shared_angle) * outcome_b(theta_b, shared_angle)
    return total / samples


# ----------------------------------------------------------------------------
# (d)  The singlet state, from its state vector
# ----------------------------------------------------------------------------

KET_01 = [0.0, 1.0, 0.0, 0.0]    # A up, B down, in the basis |00>, |01>, |10>, |11>
KET_10 = [0.0, 0.0, 1.0, 0.0]    # A down, B up
SINGLET = [(up_down - down_up) / math.sqrt(2.0) for up_down, down_up in zip(KET_01, KET_10)]


def spin_operator(theta):
    """sigma(theta) = cos(theta) sigma_z + sin(theta) sigma_x, eigenvalues +1 and -1."""
    c, s = math.cos(theta), math.sin(theta)
    return [[c, s],
            [s, -c]]


def kron(op_a, op_b):
    """op_a on A's qubit and op_b on B's, as a 4x4 matrix (A's index is the leading one)."""
    return [[op_a[i][k] * op_b[j][l] for k in (0, 1) for l in (0, 1)]
            for i in (0, 1) for j in (0, 1)]


def expectation(state, operator):
    """<state| operator |state> for a real two-qubit state vector."""
    applied = [math.fsum(operator[row][col] * state[col] for col in range(4))
               for row in range(4)]
    return math.fsum(state[row] * applied[row] for row in range(4))


def singlet_correlation(theta_a, theta_b):
    """E(a, b) = <singlet| sigma(theta_a) x sigma(theta_b) |singlet>."""
    return expectation(SINGLET, kron(spin_operator(theta_a), spin_operator(theta_b)))


def dephased_singlet_correlation(theta_a, theta_b):
    """The same for the separable mixture (|01><01| + |10><10|) / 2."""
    product = kron(spin_operator(theta_a), spin_operator(theta_b))
    return 0.5 * expectation(KET_01, product) + 0.5 * expectation(KET_10, product)


def spin_eigenvector(theta, outcome):
    """Eigenvector of spin_operator(theta) with eigenvalue `outcome` (+1 or -1)."""
    if outcome == 1:
        return [math.cos(theta / 2.0), math.sin(theta / 2.0)]
    return [-math.sin(theta / 2.0), math.cos(theta / 2.0)]


def singlet_probability(theta_a, s, theta_b, t):
    """Born rule: P(s, t | a, b) = |<s along theta_a, t along theta_b | singlet>|^2."""
    u, v = spin_eigenvector(theta_a, s), spin_eigenvector(theta_b, t)
    amplitude = math.fsum(u[i] * v[j] * SINGLET[2 * i + j] for i in (0, 1) for j in (0, 1))
    return amplitude ** 2


def singlet_correlation_from_probabilities(theta_a, theta_b):
    """E(a, b) = sum over outcomes of s t P(s, t | a, b): a second route to the same number."""
    return math.fsum(s * t * singlet_probability(theta_a, s, theta_b, t)
                     for s, t in OUTCOME_PAIRS)


# ----------------------------------------------------------------------------
# (e)  Tables of outcome probabilities P(s, t | x, y)
# ----------------------------------------------------------------------------
# table[(x, y)][(s, t)] with x, y in {0, 1} (0 = unprimed setting, 1 = primed)
# and outcomes s, t in {+1, -1}.

def singlet_table(settings):
    """The singlet's probabilities for A's settings (a, a') and B's settings (b, b')."""
    a, ap, b, bp = settings
    angles_a, angles_b = (a, ap), (b, bp)
    return {(x, y): {(s, t): singlet_probability(angles_a[x], s, angles_b[y], t)
                     for s, t in OUTCOME_PAIRS}
            for x, y in SETTING_PAIRS}


def pr_box_table():
    """Popescu-Rohrlich box: each outcome alone is a fair coin; the two outcomes are
    equal, except that they are opposite when both sides use the primed setting."""
    table = {}
    for x, y in SETTING_PAIRS:
        product = -1 if (x == 1 and y == 1) else 1
        table[(x, y)] = {(s, t): (0.5 if s * t == product else 0.0) for s, t in OUTCOME_PAIRS}
    return table


def communicating_table():
    """A rule that needs communication: A always answers +1; B answers -1 when both
    sides use the primed setting and +1 otherwise, so B must know A's setting."""
    table = {}
    for x, y in SETTING_PAIRS:
        answer_b = -1 if (x == 1 and y == 1) else 1
        table[(x, y)] = {(s, t): (1.0 if (s == 1 and t == answer_b) else 0.0)
                         for s, t in OUTCOME_PAIRS}
    return table


def table_correlation(table, x, y):
    """E(x, y) = sum over outcomes of s t P(s, t | x, y)."""
    return math.fsum(s * t * table[(x, y)][(s, t)] for s, t in OUTCOME_PAIRS)


def table_chsh(table):
    """S for a table, with E(a, b) = E(0, 0), E(a, b') = E(0, 1), and so on."""
    return chsh(table_correlation(table, 0, 0), table_correlation(table, 0, 1),
                table_correlation(table, 1, 0), table_correlation(table, 1, 1))


def is_probability_table(table):
    """True if no entry is negative and each setting pair's four entries sum to 1."""
    return all(min(row.values()) >= 0.0
               and abs(math.fsum(row.values()) - 1.0) <= BOUND_TOLERANCE
               for row in table.values())


def signalling(table):
    """Largest change in one side's outcome probabilities when only the other side's
    setting changes.  Zero means neither side can signal to the other."""
    worst = 0.0
    for x in (0, 1):
        for s in OUTCOMES:    # A's P(s | x), compared between B's two settings
            seen = [table[(x, y)][(s, 1)] + table[(x, y)][(s, -1)] for y in (0, 1)]
            worst = max(worst, abs(seen[0] - seen[1]))
    for y in (0, 1):
        for t in OUTCOMES:    # B's P(t | y), compared between A's two settings
            seen = [table[(x, y)][(1, t)] + table[(x, y)][(-1, t)] for x in (0, 1)]
            worst = max(worst, abs(seen[0] - seen[1]))
    return worst


# ----------------------------------------------------------------------------
# Searches over settings
# ----------------------------------------------------------------------------

def grid_angles():
    return [k * GRID_STEP for k in range(GRID_SIZE)]


def correlation_grid(correlation):
    """grid[i][j] = E(grid angle i on side A, grid angle j on side B)."""
    angles = grid_angles()
    return [[correlation(theta_a, theta_b) for theta_b in angles] for theta_a in angles]


def grid_maximum(grid):
    """Largest |S| over every (a, a', b, b') on the grid, and the grid indices
    (a, a', b, b') of the first setting that reaches it."""
    largest, first = -1.0, None
    indices = range(len(grid))
    for a in indices:
        for ap in indices:
            for b in indices:
                for bp in indices:
                    size = abs(chsh(grid[a][b], grid[a][bp], grid[ap][b], grid[ap][bp]))
                    if size > largest:
                        if size > largest + REACH_TOLERANCE:    # a new maximum, not rounding
                            first = (a, ap, b, bp)
                        largest = size
    return largest, first


def sweep_settings(phi):
    """The family a = 0, a' = 2 phi, b = phi, b' = -phi (reference settings at pi/4)."""
    return (0.0, 2.0 * phi, phi, -phi)


def singlet_sweep_formula(phi):
    """S = 3 E(phi) - E(3 phi) with E(d) = -cos(d)."""
    return math.cos(3.0 * phi) - 3.0 * math.cos(phi)


def shared_vector_sweep_formula(phi):
    """S = 3 E(phi) - E(3 phi) with E(d) = -1 + 2 d / pi, for phi in [0, pi]:
    -2 up to phi = pi/3, a straight line to +2 at phi = 2 pi/3, then +2."""
    return max(-2.0, min(2.0, -6.0 + 12.0 * phi / PI))


# ----------------------------------------------------------------------------
# The parts, each adding its results, series and checks
# ----------------------------------------------------------------------------

def check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def part_a(results, series, checks):
    """All 16 deterministic local strategies."""
    values = [strategy_chsh(strategy) for strategy in deterministic_strategies()]
    largest = max(abs(value) for value in values)
    # Expected: every S is +2 or -2 (see the module docstring), and reversing both of
    # A's answers reverses S, so the 16 strategies split into eight of each sign.
    plus, minus = values.count(2), values.count(-2)

    series["deterministic_S"] = values
    results["deterministic_max_abs_S"] = largest
    results["deterministic_count_S_plus_2"] = plus
    results["deterministic_count_S_minus_2"] = minus
    checks.append(check(
        "(a) 16 deterministic local strategies: max |S| is exactly 2",
        largest == 2,
        f"max |S| = {largest} over {len(values)} strategies; expected exactly 2"))
    checks.append(check(
        "(a) every strategy gives S = +2 or S = -2, eight of each",
        plus == 8 and minus == 8,
        f"{plus} strategies at +2 and {minus} at -2, of {len(values)}; expected 8 and 8"))


def part_b(results, checks):
    """Random mixtures of the deterministic strategies, that is, shared randomness."""
    rng = random.Random(MIXTURE_SEED)
    strategies = deterministic_strategies()
    sizes = [abs(mixture_chsh(random_mixture(strategies, rng))) for _ in range(MIXTURES)]
    largest = max(sizes)

    results["mixtures_max_abs_S"] = largest
    results["mixtures_mean_abs_S"] = math.fsum(sizes) / len(sizes)
    checks.append(check(
        "(b) random mixtures of those strategies: max |S| <= 2",
        largest <= LOCAL_LIMIT + BOUND_TOLERANCE,
        f"max |S| = {largest:.15f} over {MIXTURES} mixtures; allowed 2 + {BOUND_TOLERANCE:g}"))


def part_c(results, series, checks):
    """The shared-vector model: exact formula, Monte Carlo, grid search."""
    rng = random.Random(MONTE_CARLO_SEED)

    def sampled_correlation(theta_a, theta_b):
        return shared_vector_monte_carlo(theta_a, theta_b, MONTE_CARLO_SAMPLES, rng)

    angles = [k * GRID_STEP for k in range(GRID_SIZE // 2 + 1)]    # d = 0, pi/16, ..., pi
    exact = [shared_vector_correlation(d, 0.0) for d in angles]
    sampled = [sampled_correlation(d, 0.0) for d in angles]
    exact_ref = four_correlations(shared_vector_correlation, REFERENCE_SETTINGS)
    sampled_ref = four_correlations(sampled_correlation, REFERENCE_SETTINGS)
    worst = max(abs(m - e) for m, e in zip(sampled + sampled_ref, exact + exact_ref))
    largest, _ = grid_maximum(correlation_grid(shared_vector_correlation))

    series["angle"] = angles
    series["E_shared_vector"] = exact
    series["E_shared_vector_monte_carlo"] = sampled
    series["reference_terms"] = TERMS
    series["reference_E_shared_vector"] = exact_ref
    series["reference_E_shared_vector_monte_carlo"] = sampled_ref
    results["shared_vector_reference_S"] = chsh(*exact_ref)
    results["shared_vector_monte_carlo_reference_S"] = chsh(*sampled_ref)
    results["shared_vector_monte_carlo_reference_S_std_error"] = math.sqrt(
        math.fsum(1.0 - e * e for e in sampled_ref) / MONTE_CARLO_SAMPLES)
    results["shared_vector_monte_carlo_max_error"] = worst
    results["shared_vector_grid_max_abs_S"] = largest
    checks.append(check(
        "(c) shared-vector model: Monte Carlo correlations match E = -1 + 2 d / pi",
        worst <= MONTE_CARLO_TOLERANCE,
        f"largest |Monte Carlo - formula| = {worst:.5f} over {len(sampled) + len(sampled_ref)}"
        f" correlations; allowed {MONTE_CARLO_TOLERANCE:g}"))
    checks.append(check(
        "(c) shared-vector model: grid maximum of |S| is 2 and not more",
        largest <= LOCAL_LIMIT + BOUND_TOLERANCE and abs(largest - LOCAL_LIMIT) <= REACH_TOLERANCE,
        f"max |S| = {largest:.15f}; allowed 2 + {BOUND_TOLERANCE:g};"
        f" |max - 2| = {abs(largest - LOCAL_LIMIT):.1e}, allowed {REACH_TOLERANCE:g}"))


def grid_pairs():
    """Every pair (theta_a, theta_b) of grid angles."""
    angles = grid_angles()
    return [(theta_a, theta_b) for theta_a in angles for theta_b in angles]


def part_d(results, series, checks):
    """The singlet, from its state vector and the spin operators."""
    pairs = grid_pairs()
    formula_gap = max(abs(singlet_correlation(ta, tb) + math.cos(ta - tb)) for ta, tb in pairs)
    born_gap = max(
        abs(singlet_correlation(ta, tb) - singlet_correlation_from_probabilities(ta, tb))
        for ta, tb in pairs)

    reference = four_correlations(singlet_correlation, REFERENCE_SETTINGS)
    s_reference = chsh(*reference)
    a, ap, b, bp = REFERENCE_SETTINGS
    s_reversed = chsh(*four_correlations(singlet_correlation, (a, ap, b, bp + PI)))
    largest, first = grid_maximum(correlation_grid(singlet_correlation))
    first_settings = [k * GRID_STEP for k in first]
    first_is_reference = all(angle_between(found, wanted) <= REACH_TOLERANCE
                             for found, wanted in zip(first_settings, REFERENCE_SETTINGS))
    table = singlet_table(REFERENCE_SETTINGS)
    valid, signal = is_probability_table(table), signalling(table)

    series["E_singlet"] = [singlet_correlation(d, 0.0) for d in series["angle"]]
    series["reference_E_singlet"] = reference
    series["singlet_grid_first_maximum_settings"] = first_settings
    results["singlet_max_deviation_from_minus_cos"] = formula_gap
    results["singlet_reference_S"] = s_reference
    results["singlet_S_with_b_prime_reversed"] = s_reversed
    results["singlet_grid_max_abs_S"] = largest
    results["singlet_grid_first_maximum_is_reference"] = first_is_reference
    results["singlet_signalling"] = signal

    checks.append(check(
        "(d) singlet: E from the state vector equals -cos(theta_a - theta_b)",
        formula_gap <= BOUND_TOLERANCE,
        f"largest difference {formula_gap:.1e} over {len(pairs)} setting pairs;"
        f" allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "(d) singlet: E from Born-rule probabilities equals E from the operator",
        born_gap <= BOUND_TOLERANCE,
        f"largest difference {born_gap:.1e} over {len(pairs)} setting pairs;"
        f" allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "(d) singlet: |S| = 2 sqrt(2) at the reference settings",
        abs(abs(s_reference) - QUANTUM_LIMIT) <= BOUND_TOLERANCE,
        f"S = {s_reference:.15f}, 2 sqrt(2) = {QUANTUM_LIMIT:.15f}; difference"
        f" {abs(abs(s_reference) - QUANTUM_LIMIT):.1e}, allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "(d) singlet: grid maximum of |S| is 2 sqrt(2) and not more",
        largest <= QUANTUM_LIMIT + BOUND_TOLERANCE
        and abs(largest - QUANTUM_LIMIT) <= REACH_TOLERANCE,
        f"max |S| = {largest:.15f}; allowed 2 sqrt(2) + {BOUND_TOLERANCE:g};"
        f" |max - 2 sqrt(2)| = {abs(largest - QUANTUM_LIMIT):.1e}, allowed {REACH_TOLERANCE:g}"))
    checks.append(check(
        "(d) sign convention: with b' reversed (b' = 3 pi/4) the singlet gives S = 0",
        abs(s_reversed) <= BOUND_TOLERANCE,
        f"|S| = {abs(s_reversed):.1e}; expected 0, allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "(d) singlet: valid probabilities, and no signalling",
        valid and signal <= BOUND_TOLERANCE,
        f"valid table: {valid}; largest change of one side's probabilities ="
        f" {signal:.1e}, allowed {BOUND_TOLERANCE:g}"))


def part_d_control(results, series, checks):
    """The separable control: the singlet with its coherence removed."""
    pairs = grid_pairs()
    control_gap = max(abs(dephased_singlet_correlation(ta, tb) + math.cos(ta) * math.cos(tb))
                      for ta, tb in pairs)
    control_reference = four_correlations(dephased_singlet_correlation, REFERENCE_SETTINGS)
    control_largest, _ = grid_maximum(correlation_grid(dephased_singlet_correlation))

    series["reference_E_dephased_singlet"] = control_reference
    results["dephased_singlet_reference_S"] = chsh(*control_reference)
    results["dephased_singlet_grid_max_abs_S"] = control_largest

    checks.append(check(
        "(d) control: dephased singlet has E = -cos(theta_a) cos(theta_b)",
        control_gap <= BOUND_TOLERANCE,
        f"largest difference {control_gap:.1e} over {len(pairs)} setting pairs;"
        f" allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "(d) control: dephased singlet (separable) has grid maximum |S| = 2, not more",
        control_largest <= LOCAL_LIMIT + BOUND_TOLERANCE
        and abs(control_largest - LOCAL_LIMIT) <= REACH_TOLERANCE,
        f"max |S| = {control_largest:.15f}; allowed 2 + {BOUND_TOLERANCE:g};"
        f" |max - 2| = {abs(control_largest - LOCAL_LIMIT):.1e}, allowed {REACH_TOLERANCE:g}"))


def part_e(results, series, checks):
    """The Popescu-Rohrlich box, and a rule that needs communication."""
    box = pr_box_table()
    s_box, box_valid, box_signal = table_chsh(box), is_probability_table(box), signalling(box)
    rule = communicating_table()
    s_rule, rule_signal = table_chsh(rule), signalling(rule)

    series["pr_box_setting_pairs"] = [list(pair) for pair in SETTING_PAIRS]
    series["pr_box_outcome_pairs"] = [list(pair) for pair in OUTCOME_PAIRS]
    series["pr_box_probabilities"] = [[box[xy][st] for st in OUTCOME_PAIRS]
                                      for xy in SETTING_PAIRS]
    series["pr_box_correlations"] = [table_correlation(box, x, y) for x, y in SETTING_PAIRS]
    results["pr_box_S"] = s_box
    results["pr_box_signalling"] = box_signal
    results["communicating_rule_S"] = s_rule
    results["communicating_rule_signalling"] = rule_signal
    checks.append(check(
        "(e) Popescu-Rohrlich box: S = 4, the largest value any table can give",
        s_box == NO_SIGNALLING_LIMIT,
        f"S = {s_box:g}; expected exactly 4"))
    checks.append(check(
        "(e) Popescu-Rohrlich box: valid probabilities, and no signalling",
        box_valid and box_signal == 0.0,
        f"valid table: {box_valid}; largest change of one side's probabilities ="
        f" {box_signal:g}, expected exactly 0"))
    checks.append(check(
        "(e) control: a rule that needs communication reaches S = 4 and is flagged",
        s_rule == NO_SIGNALLING_LIMIT and rule_signal == 1.0,
        f"S = {s_rule:g}, largest change of one side's probabilities = {rule_signal:g};"
        f" expected 4 and 1"))


def part_sweep(series, checks):
    """S along the family a = 0, a' = 2 phi, b = phi, b' = -phi, for plotting."""
    phis = [k * PI / SWEEP_STEPS for k in range(SWEEP_STEPS + 1)]
    local = [chsh(*four_correlations(shared_vector_correlation, sweep_settings(phi)))
             for phi in phis]
    singlet = [chsh(*four_correlations(singlet_correlation, sweep_settings(phi)))
               for phi in phis]
    local_gap = max(abs(s - shared_vector_sweep_formula(phi)) for s, phi in zip(local, phis))
    singlet_gap = max(abs(s - singlet_sweep_formula(phi)) for s, phi in zip(singlet, phis))

    series["phi"] = phis
    series["S_shared_vector"] = local
    series["S_singlet"] = singlet
    checks.append(check(
        "sweep: shared-vector S equals -6 + 12 phi/pi clipped to [-2, 2]",
        local_gap <= BOUND_TOLERANCE,
        f"largest difference {local_gap:.1e} over {len(phis)} values of phi;"
        f" allowed {BOUND_TOLERANCE:g}"))
    checks.append(check(
        "sweep: singlet S equals cos(3 phi) - 3 cos(phi)",
        singlet_gap <= BOUND_TOLERANCE,
        f"largest difference {singlet_gap:.1e} over {len(phis)} values of phi;"
        f" allowed {BOUND_TOLERANCE:g}"))


def parameters():
    a, ap, b, bp = REFERENCE_SETTINGS
    return {
        "chsh_combination": "S = E(a,b) + E(a,b') + E(a',b) - E(a',b')",
        "outcomes": "+1 or -1 on each side",
        "mixtures": MIXTURES,
        "mixture_seed": MIXTURE_SEED,
        "mixture_weights": "random weights on a random subset of 2 to 16 strategies",
        "shared_vector_model": "A = sign(cos(theta_a - lambda)), B = -sign(cos(theta_b - lambda)),"
                               " lambda uniform on the circle",
        "separable_control": "dephased singlet (|01><01| + |10><10|)/2",
        "monte_carlo_samples_per_setting_pair": MONTE_CARLO_SAMPLES,
        "monte_carlo_seed": MONTE_CARLO_SEED,
        "grid_step": GRID_STEP,
        "grid_angles": GRID_SIZE,
        "grid_settings": GRID_SIZE ** 4,
        "sweep_steps": SWEEP_STEPS,
        "reference_a": a,
        "reference_a_prime": ap,
        "reference_b": b,
        "reference_b_prime": bp,
        "spin_measurement": "sigma(theta) = cos(theta) sigma_z + sin(theta) sigma_x",
        "angle_unit": "radian",
        "bound_tolerance": BOUND_TOLERANCE,
        "reach_tolerance": REACH_TOLERANCE,
        "monte_carlo_tolerance": MONTE_CARLO_TOLERANCE,
    }


def run():
    """Compute everything and return the JSON-ready result."""
    results = {
        "local_limit": LOCAL_LIMIT,
        "quantum_limit": QUANTUM_LIMIT,
        "no_signalling_limit": NO_SIGNALLING_LIMIT,
    }
    series, checks = {}, []
    part_a(results, series, checks)
    part_b(results, checks)
    part_c(results, series, checks)
    part_d(results, series, checks)
    part_d_control(results, series, checks)
    part_e(results, series, checks)
    part_sweep(series, checks)
    return {
        "model": MODEL,
        "title": TITLE,
        "claim": CLAIM,
        "params": parameters(),
        "results": results,
        "series": series,
        "checks": checks,
        "all_passed": all(item["passed"] for item in checks),
    }


# ----------------------------------------------------------------------------
# Report
# ----------------------------------------------------------------------------

LIMITATION_LINES = [
    "  - A loophole-free experimental violation; the experiments are cited in the write-up.",
    "  - Steering, or entanglement without Bell violation: |S| <= 2 does not prove a state"
    " separable.",
    "  - More sides, settings or outcomes, or measurement directions outside one plane.",
    "  - A proof for all settings: the grid has step pi/16; the limits 2 and 2 sqrt(2)"
    " are theorems.",
]


def fmt(value, digits=6):
    """Signed fixed-point text; a value that rounds to zero is printed as +0."""
    return f"{round(value, digits) + 0.0:+.{digits}f}"


def parameter_lines():
    return [
        "Parameters",
        "  CHSH combination     S = E(a,b) + E(a,b') + E(a',b) - E(a',b'); outcomes are +1 or -1",
        f"  random mixtures      {MIXTURES} (seed {MIXTURE_SEED}); random weights on 2 to 16"
        " strategies",
        "  shared-vector model  A = sign(cos(theta_a - lambda)), B = -sign(cos(theta_b - lambda)),"
        " with",
        "                       lambda uniform on the circle",
        f"  Monte Carlo          {MONTE_CARLO_SAMPLES} pairs per setting pair"
        f" (seed {MONTE_CARLO_SEED})",
        "  spin measurement     sigma(theta) = cos(theta) sigma_z + sin(theta) sigma_x,"
        " units of hbar/2",
        "  singlet              (|01> - |10>)/sqrt(2)",
        "  dephased singlet     (|01><01| + |10><10|)/2: the singlet without its coherence;"
        " separable",
        f"  angle grid           step pi/16 over the full circle: {GRID_SIZE} angles for each of"
        " a, a', b, b'",
        "  reference settings   a = 0, a' = pi/2, b = pi/4, b' = -pi/4",
    ]


def limit_row(model, searched, largest, limit):
    return f"  {model:<36}{searched:<24}{largest:>9.6f}   {limit}"


def limit_lines(r, s):
    """Table: the largest |S| that each kind of model reaches."""
    grid = f"{GRID_SIZE ** 4} grid settings"
    # Directions in units of pi, shown in the range (-1, 1].
    first = ", ".join(f"{(angle if angle <= PI else angle - 2.0 * PI) / PI:g}"
                      for angle in s["singlet_grid_first_maximum_settings"])
    lines = [
        "Largest |S| found",
        f"  {'model':<36}{'searched over':<24}{'max |S|':>9}   limit",
        limit_row("(a) deterministic local strategies", "all 16",
                  r["deterministic_max_abs_S"], "2"),
        limit_row("(b) mixtures of those strategies", f"{MIXTURES} random mixtures",
                  r["mixtures_max_abs_S"], "2"),
        limit_row("(c) shared-vector model", grid, r["shared_vector_grid_max_abs_S"], "2"),
        limit_row("(d) dephased singlet (separable)", grid,
                  r["dephased_singlet_grid_max_abs_S"], "2"),
        limit_row("(d) singlet state", grid, r["singlet_grid_max_abs_S"],
                  f"2 sqrt(2) = {QUANTUM_LIMIT:.6f}"),
        limit_row("(e) Popescu-Rohrlich box", "its one table", abs(r["pr_box_S"]), "4"),
        f"  The singlet maximum is first reached at (a, a', b, b') = ({first}) pi.",
    ]
    if r["singlet_grid_first_maximum_is_reference"]:
        lines.append("  These are the reference settings.")
    return lines


def reference_row(model, correlations, note=""):
    cells = "".join(f"{fmt(e, 4):>10}" for e in correlations)
    return f"  {model:<28}{cells}{fmt(chsh(*correlations)):>12}{note}"


def reference_lines(r, s):
    """Table: the four correlations and S at the reference settings."""
    return [
        "S at the reference settings",
        "  {:<28}{:>10}{:>10}{:>10}{:>10}{:>12}".format("model", *(TERMS + ["S"])),
        reference_row("shared-vector, formula", s["reference_E_shared_vector"]),
        reference_row("shared-vector, Monte Carlo", s["reference_E_shared_vector_monte_carlo"],
                      f"  +/- {r['shared_vector_monte_carlo_reference_S_std_error']:.4f}"),
        reference_row("dephased singlet", s["reference_E_dephased_singlet"]),
        reference_row("singlet, state vector", s["reference_E_singlet"]),
        "  The Monte Carlo row carries sampling error (one standard error of S shown); the"
        " formula is exact.",
        "  With b' = 3 pi/4 (the direction b' reversed) the singlet gives S ="
        f" {fmt(r['singlet_S_with_b_prime_reversed'])}: the angles",
        "  0, pi/2, pi/4, 3 pi/4 go with the variant of S that has the minus sign on E(a,b').",
    ]


def correlation_lines(s):
    """Table: E against the angle between the settings."""
    lines = [
        "Correlation E against the angle d between the two settings (A at d, B at 0)",
        "  {:>7}{:>16}{:>14}{:>12}{:>12}{:>12}".format(
            "d/pi", "shared-vector", "Monte Carlo", "MC error", "singlet", "-cos(d)"),
    ]
    for d, exact, sampled, singlet in zip(s["angle"], s["E_shared_vector"],
                                          s["E_shared_vector_monte_carlo"], s["E_singlet"]):
        lines.append(f"  {d / PI:>7.4f}{fmt(exact):>16}{fmt(sampled):>14}"
                     f"{fmt(sampled - exact):>12}{fmt(singlet):>12}{fmt(-math.cos(d)):>12}")
    return lines


def sweep_lines(s):
    """Table: S along the one-parameter family of settings (every eighth point)."""
    lines = [
        "S along the settings a = 0, a' = 2 phi, b = phi, b' = -phi (reference settings at"
        " phi = pi/4)",
        "  {:>7}{:>16}{:>12}   {}".format("phi/pi", "shared-vector", "singlet",
                                         "singlet beyond the local limit"),
    ]
    for k in range(0, SWEEP_STEPS + 1, SWEEP_STEPS // 8):
        beyond = "yes" if abs(s["S_singlet"][k]) > LOCAL_LIMIT + REACH_TOLERANCE else "no"
        lines.append(f"  {s['phi'][k] / PI:>7.4f}{fmt(s['S_shared_vector'][k]):>16}"
                     f"{fmt(s['S_singlet'][k]):>12}   {beyond}")
    return lines


def box_lines(r, s):
    """Table: the Popescu-Rohrlich box."""
    lines = [
        "Popescu-Rohrlich box: P(s, t | x, y), with x, y = 0 for the unprimed setting and 1"
        " for the primed",
        "  {:>3}{:>3}{:>10}{:>10}{:>10}{:>10}{:>9}".format(
            "x", "y", "(+1,+1)", "(+1,-1)", "(-1,+1)", "(-1,-1)", "E(x,y)"),
    ]
    for (x, y), row, e in zip(s["pr_box_setting_pairs"], s["pr_box_probabilities"],
                              s["pr_box_correlations"]):
        cells = "".join(f"{p:>10.1f}" for p in row)
        lines.append(f"  {x:>3}{y:>3}{cells}{e:>+9.0f}")
    lines += [
        f"  S = {r['pr_box_S']:g}; change of one side's probabilities with the other side's"
        f" setting: {r['pr_box_signalling']:g}",
        f"  A rule that needs communication: S = {r['communicating_rule_S']:g}; the same"
        f" change is {r['communicating_rule_signalling']:g}",
    ]
    return lines


def check_lines(checks):
    lines = ["Checks"]
    for item in checks:
        lines.append(f"  {'PASS' if item['passed'] else 'FAIL'}  {item['name']}")
        lines.append(f"        {item['detail']}")
    passed = sum(1 for item in checks if item["passed"])
    lines.append(f"  {passed} of {len(checks)} checks passed")
    return lines


def format_report(result):
    """The plain-text report: claim, parameters, tables, checks, limitations."""
    r, s = result["results"], result["series"]
    blocks = [
        [f"{result['model']}  {result['title']}"],
        CLAIM_LINES,
        parameter_lines(),
        limit_lines(r, s),
        reference_lines(r, s),
        correlation_lines(s),
        sweep_lines(s),
        box_lines(r, s),
        check_lines(result["checks"]),
        ["What this does not show"] + LIMITATION_LINES,
    ]
    return "\n\n".join("\n".join(block) for block in blocks)


def main():
    parser = argparse.ArgumentParser(description=TITLE)
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the report")
    args = parser.parse_args()
    result = run()
    if args.json:
        print(json.dumps(result, allow_nan=False))
    else:
        print(format_report(result))
    return 0 if result["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
