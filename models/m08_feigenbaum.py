#!/usr/bin/env python3
"""m08 - A universal number that only nonlinear systems can show.

Claim
-----
A one-dimensional map with a single quadratic maximum reaches chaos through a
cascade of period doublings, and the parameter gaps between successive doublings
shrink by a factor that tends to Feigenbaum's constant delta = 4.669201609...
The factor is the same for maps with quite different formulas, here the logistic
map and the sine map, although the parameter values at which they double are not.
A linear map has no cascade at all. The number therefore belongs to a class of
nonlinear systems and not to one formula, which is why it turns up in different
"embodiments".

Model
-----
Everything is a dimensionless real number: x is the state, r the control
parameter, and a "period" counts iterations of the map.

(a) Logistic map  f_r(x) = r x (1 - x),   0 <= r <= 4.
(b) Sine map      f_r(x) = r sin(pi x),   0 <= r <= 1.
    Both send the interval [0, 1] into itself and have their maximum at x = 1/2,
    where df/dx = 0. R_n is the parameter at which x = 1/2 lies on a cycle of
    period 2^n. Such a cycle is called superstable: the slope of the 2^n-fold map
    is zero at every point of it, because the chain-rule product contains the
    factor df/dx = 0 at x = 1/2. With

        g_n(r) = f_r^(2^n)(1/2) - 1/2      (2^n applications of f_r),

    R_n is the first zero of g_n above R_(n-1), and R_0 the first zero of g_0
    above r = 0. It is found by Newton's method. The slope dg_n/dr is carried
    along the orbit by the chain rule, starting from dx/dr = 0 because the
    starting point 1/2 does not depend on r:

        dx'/dr = df/dr + df/dx * dx/dr
               = x (1 - x) + r (1 - 2 x) dx/dr          logistic
               = sin(pi x) + r pi cos(pi x) dx/dr       sine.

    Convention for the ratios (n >= 2):

        delta_n = (R_(n-1) - R_(n-2)) / (R_n - R_(n-1)).

    Finding the right zero. g_n has other zeros: R_(n-1) itself (a point of
    period 2^(n-1) is also back after 2^n steps) and more of them beyond the end
    of the cascade. Newton's method alone could land on any of these, so each
    R_n is bracketed first. The expected gap is (R_(n-1) - R_(n-2)) / delta_est,
    with delta_est the last ratio measured (a rough 4 the first time). The search
    walks upward from R_(n-1) in steps of one eighth of that gap and stops at the
    first sign change of g_n. A dense scan made while writing this script (n = 1
    to 7, both maps) found no other zero of g_n between R_(n-1) and R_n, and the
    next one nearly two gaps beyond R_n. Newton then starts from the predicted
    R_(n-1) + (R_(n-1) - R_(n-2)) / delta_est, moved to the nearer end of the
    bracket if the bracket excludes it, and is not allowed to leave the bracket.
    For n = 0 and n = 1 there is no earlier gap, so the walk uses steps of 1/40
    of the parameter range and Newton starts from the middle of the bracket.
    Every R_n is then tested by following the orbit of 1/2 directly.

    End of the cascade. The remaining gaps form a nearly geometric series, so
    R_infinity is estimated as R_n + (R_n - R_(n-1)) / (delta_n - 1) at the
    deepest level.

(c) Linear map  f_r(x) = r x,  for r from -3 to 3 in steps of 0.01. Its exact
    solution is x_k = r^k x_0. Each orbit is followed for 4000 steps from the
    starts 0.2, 0.4 and 0.7 and then sorted into one of three outcomes: "grows"
    (|x| passes 1e12), "decays" (|x| ends below 1e-12) or "neutral" (the orbit
    repeats and its amplitude is still that of its start).
    An attracting cycle pulls in neighbouring starts. A linear map treats x and
    any multiple c x alike, so a cycle that attracted one of the three starts
    would attract all three. The test is therefore: do the three starts end on
    one common cycle, and what is its period? The same test is run on the two
    nonlinear maps at their own R_1, R_2, R_3 as a control, where it has to find
    periods 2, 4 and 8.

Exact and approximate
---------------------
Exact, and used as checks: R_0 = 2 and R_1 = 1 + sqrt(5) for the logistic map,
R_0 = 1/2 for the sine map, and the behaviour x_k = r^k x_0 of the linear map.
Taken from the literature: delta = 4.669201609102990, the logistic values
R_2 = 3.4985617 and R_3 = 3.5546409, and the end of the logistic cascade at
r = 3.569945672.

Approximate:
- delta_n at finite n is not delta. The difference (truncation error) shrinks
  by a factor of about 4.7 per doubling; at n = 10 it is about 5e-7 for the
  logistic map and 2e-6 for the sine map.
- Rounding. An orbit of 2^n steps collects rounding error, so R_n is known only
  to within that error divided by |dg_n/dr|. The script estimates it with a
  simple model: every step adds an independent error of one machine epsilon
  (2.2e-16), which each later step multiplies by its df/dx; independent errors
  add in quadrature. The estimate is meant to be generous, and it is tested:
  the distance by which each computed orbit misses 1/2 is pure rounding noise
  and has to stay within three standard deviations of the model. (A comparison
  with 50-digit arithmetic, made while writing the script and not repeated
  here, put the actual rounding error at about a quarter of the estimate.)
- Rounding in delta_n. The gaps shrink while the orbits lengthen, so the
  rounding error of delta_n grows by a factor of about 6.6 per doubling: at
  n = 10 the estimate is about 2e-7 for both maps. A level counts as reliable
  when its R_n passed the period test and the estimated rounding error of
  delta_n is smaller than the change of delta_n from the previous level. One or
  two doublings beyond n = 10 that stops being true, which is why the cascade is
  followed no further in double precision.

Limitations
-----------
Two maps are an illustration, not a proof, and both have a quadratic maximum.
The script does not explain why the ratio is universal; that is the
renormalization-group argument cited in the write-up. It says nothing about
systems with more than one variable or about continuous time. The linear scan
covers the one-parameter family x -> r x only.

Usage
-----
    python3 models/m08_feigenbaum.py          human-readable report
    python3 models/m08_feigenbaum.py --json   one JSON object

Exit code 0 if every check passes, 1 otherwise. Standard library only,
deterministic, and it runs in about a second.
"""

import argparse
import json
import math
import sys

MODEL = "m08"
TITLE = "A universal number that only nonlinear systems can show"
CLAIM = (
    "The period-doubling cascade and Feigenbaum's constant delta = 4.669201609... appear in "
    "any one-dimensional map with a quadratic maximum, whatever its formula. Here the logistic "
    "map x -> r x (1 - x) and the sine map x -> r sin(pi x) double their period at quite "
    "different parameter values, yet the gaps between successive doublings shrink by the same "
    "factor. A linear map x -> r x has no such cascade: its orbits decay, grow, or (only at "
    "r = -1 and r = +1) repeat with an amplitude set by the start. The number is a property of "
    "a class of nonlinear systems, which is why it shows up in different embodiments."
)

# Values taken from the literature, used only to compare against.
FEIGENBAUM_DELTA = 4.669201609102990
LOGISTIC_R2_PUBLISHED = 3.4985617
LOGISTIC_R3_PUBLISHED = 3.5546409
LOGISTIC_CASCADE_END = 3.569945672

# Parts (a) and (b): following the cascade.
N_MAX = 10                    # deepest level: period 2^10 = 1024
FIRST_DELTA_GUESS = 4.0       # delta_est before any ratio has been measured
WALK_STEPS_PER_GAP = 8        # the bracketing walk moves 1/8 of the expected gap per step
WALK_LIMIT_GAPS = 8           # ... and gives up after 8 expected gaps
COARSE_STEPS = 40             # for n = 0 and 1: steps of 1/40 of the parameter range
NEWTON_TOL = 1e-12            # Newton stops when its step is shorter than this
MAX_NEWTON_STEPS = 60
RETURN_TOL = 1e-9             # "the orbit is back at 1/2" means closer than this
EPS = sys.float_info.epsilon  # 2.2e-16, the rounding error assumed per map step
NOISE_SIGMAS = 3.0            # a miss is rounding noise if within this many std. dev.

# Tolerances of the comparisons with exact and literature values.
TOL_R0 = 1e-12
TOL_R1 = 1e-10
TOL_PUBLISHED = 5e-8          # half a unit of the last published digit of R_2, R_3
TOL_LOGISTIC_DELTA = 1e-4
TOL_SINE_DELTA = 1e-3
TOL_CASCADE_END = 1e-9        # one unit of the last published digit

# Part (c): the linear map, and the cycle test shared with the nonlinear maps.
LINEAR_R_MAX = 3              # scan r from -3 to +3 ...
LINEAR_STEPS_PER_UNIT = 100   # ... in steps of 1/100
STARTS = (0.2, 0.4, 0.7)      # starting points x0
TRANSIENT = 4000              # steps discarded before looking for a cycle
MAX_PERIOD = 16               # longest cycle looked for
ESCAPE_LEVEL = 1e12           # |x| above this: the orbit grows without bound
DECAY_LEVEL = 1e-12           # |x| below this after the transient: decayed to 0
CYCLE_TOL = 1e-9              # orbit points closer than this count as the same point
CONTROL_LEVELS = (1, 2, 3)    # the cycle test is also run at R_1, R_2, R_3
SHOWN_R_HUNDREDTHS = (-300, -200, -101, -100, -99, -50, 0, 50, 99, 100, 101, 200, 300)


# ---------------------------------------------------------------------------
# The two nonlinear maps
# ---------------------------------------------------------------------------

def logistic(r, x):
    return r * x * (1.0 - x)


def logistic_slopes(r, x):
    """(df/dx, df/dr) of the logistic map."""
    return r * (1.0 - 2.0 * x), x * (1.0 - x)


def sine(r, x):
    return r * math.sin(math.pi * x)


def sine_slopes(r, x):
    """(df/dx, df/dr) of the sine map."""
    return r * math.pi * math.cos(math.pi * x), math.sin(math.pi * x)


SYSTEMS = (
    {"name": "logistic", "part": "(a)", "formula": "x -> r x (1 - x)",
     "f": logistic, "slopes": logistic_slopes, "r_top": 4.0},
    {"name": "sine", "part": "(b)", "formula": "x -> r sin(pi x)",
     "f": sine, "slopes": sine_slopes, "r_top": 1.0},
)


# ---------------------------------------------------------------------------
# Parts (a) and (b): superstable parameters
# ---------------------------------------------------------------------------

def return_map(system, r, n):
    """g_n(r) = f_r^(2^n)(1/2) - 1/2, its slope dg_n/dr, and its rounding error.

    The slope uses the chain rule dx'/dr = df/dr + df/dx * dx/dr.
    The rounding error is an estimate (one standard deviation): every step adds
    an independent error EPS, and each later step multiplies it by df/dx.
    """
    x, dx_dr, error_squared = 0.5, 0.0, 0.0
    for _ in range(2 ** n):
        df_dx, df_dr = system["slopes"](r, x)
        dx_dr = df_dr + df_dx * dx_dr
        error_squared = df_dx * df_dx * error_squared + EPS * EPS
        x = system["f"](r, x)
    return x - 0.5, dx_dr, math.sqrt(error_squared)


def bracket_next_root(g, r_from, walk_step, r_limit):
    """Walk upward from r_from and return the first interval where g changes sign.

    g is evaluated at r_from + walk_step, r_from + 2 walk_step, ... up to r_limit.
    The walk starts one step above r_from because g may be zero at r_from itself.
    Returns None if g keeps its sign all the way.
    """
    low, g_low = None, None
    for k in range(1, int((r_limit - r_from) / walk_step) + 1):
        high = r_from + k * walk_step
        g_high = g(high)
        if low is not None and g_low * g_high <= 0.0:
            return low, high
        low, g_low = high, g_high
    return None


def newton_in_bracket(g_and_slope, low, high, start):
    """Newton's method for g(r) = 0 on [low, high], across which g changes sign.

    The bracket shrinks as the search goes on. A Newton step that would leave it
    is replaced by a step to its midpoint, so the search cannot jump to another
    zero. The search ends when a Newton step is shorter than NEWTON_TOL: Newton
    converges quadratically, so what is left after such a step is far below
    rounding error. Returns None if that takes more than MAX_NEWTON_STEPS steps.
    """
    g_low = g_and_slope(low)[0]
    if g_low == 0.0:
        return low
    if g_and_slope(high)[0] == 0.0:
        return high
    r = start
    for _ in range(MAX_NEWTON_STEPS):
        g, slope = g_and_slope(r)
        if g == 0.0:
            return r
        if (g > 0.0) == (g_low > 0.0):
            low = r
        else:
            high = r
        newton_point = r - g / slope if slope != 0.0 else None
        if newton_point is None or not low <= newton_point <= high:
            r = 0.5 * (low + high)
        elif abs(newton_point - r) < NEWTON_TOL:
            return newton_point
        else:
            r = newton_point
    return None


def next_superstable_parameter(system, levels):
    """R_n for n = len(levels), given the levels below it; None if the search fails."""
    n = len(levels)

    def g_and_slope(r):
        return return_map(system, r, n)[:2]

    def g(r):
        return return_map(system, r, n)[0]

    r_from = levels[-1]["R"] if levels else 0.0
    if n >= 2:
        delta_est = levels[-1]["delta"] if n >= 3 else FIRST_DELTA_GUESS
        expected_gap = (levels[-1]["R"] - levels[-2]["R"]) / delta_est
        walk_step = expected_gap / WALK_STEPS_PER_GAP
        r_limit = min(system["r_top"], r_from + WALK_LIMIT_GAPS * expected_gap)
    else:
        walk_step = system["r_top"] / COARSE_STEPS
        r_limit = system["r_top"]
    bracket = bracket_next_root(g, r_from, walk_step, r_limit)
    if bracket is None:
        return None
    low, high = bracket
    if n >= 2:
        predicted = r_from + expected_gap    # R_(n-1) + (R_(n-1) - R_(n-2)) / delta_est
        start = min(max(predicted, low), high)
    else:
        start = 0.5 * (low + high)
    return newton_in_bracket(g_and_slope, low, high, start)


def critical_orbit_misses(system, r, steps):
    """Follow the orbit of x = 1/2 for `steps` steps.

    Returns |x - 1/2| at the last step, and the smallest |x - 1/2| at any earlier
    step (None if there is no earlier step).
    """
    x = 0.5
    nearest_earlier = None
    for _ in range(steps - 1):
        x = system["f"](r, x)
        distance = abs(x - 0.5)
        if nearest_earlier is None or distance < nearest_earlier:
            nearest_earlier = distance
    x = system["f"](r, x)
    return abs(x - 0.5), nearest_earlier


def delta_rounding_error(delta, gap, error_n, error_n1, error_n2):
    """Rounding error of delta_n = (R_(n-1) - R_(n-2)) / (R_n - R_(n-1)).

    The derivatives of delta_n with respect to R_n, R_(n-1) and R_(n-2) are
    -delta/gap, (1 + delta)/gap and -1/gap, with gap = R_n - R_(n-1). The three
    root errors are independent and add in quadrature.
    """
    return math.sqrt((delta * error_n) ** 2
                     + ((1.0 + delta) * error_n1) ** 2
                     + error_n2 ** 2) / gap


def describe_level(system, levels, root):
    """Everything the tables and checks need about level n = len(levels)."""
    n = len(levels)
    _, slope, orbit_rounding = return_map(system, root, n)
    return_miss, nearest_earlier = critical_orbit_misses(system, root, 2 ** n)
    level = {
        "n": n,
        "period": 2 ** n,
        "R": root,
        "R_rounding": orbit_rounding / abs(slope),
        "gap": None,
        "delta": None,
        "delta_rounding": None,
        "delta_change": None,
        "return_miss": return_miss,
        "orbit_rounding": orbit_rounding,
        "nearest_earlier": nearest_earlier,
        # Period exactly 2^n: back at 1/2 after 2^n steps, and at no earlier step.
        "verified": (return_miss < RETURN_TOL
                     and (nearest_earlier is None or nearest_earlier >= RETURN_TOL)),
    }
    if n >= 1:
        level["gap"] = root - levels[-1]["R"]
    if n >= 2:
        level["delta"] = levels[-1]["gap"] / level["gap"]
        level["delta_rounding"] = delta_rounding_error(
            level["delta"], level["gap"],
            level["R_rounding"], levels[-1]["R_rounding"], levels[-2]["R_rounding"])
    if n >= 3:
        level["delta_change"] = abs(level["delta"] - levels[-1]["delta"])
    return level


def follow_cascade(system):
    """Levels n = 0 .. N_MAX of one map. Stops early if a root cannot be found."""
    levels = []
    for _ in range(N_MAX + 1):
        root = next_superstable_parameter(system, levels)
        if root is None:
            break
        levels.append(describe_level(system, levels, root))
    return levels


def cascade_end(levels):
    """R_infinity: the last R_n plus the geometric tail gap/delta + gap/delta^2 + ..."""
    last = levels[-1]
    return last["R"] + last["gap"] / (last["delta"] - 1.0)


def is_reliable(level):
    """delta_n can be trusted: R_n passed the period test, and the rounding error
    of delta_n is smaller than the change of delta_n from the previous level."""
    return (level["verified"] and level["delta_change"] is not None
            and level["delta_rounding"] < level["delta_change"])


def rounding_takeover_level(level, growth):
    """First level at which the rounding error of delta would reach its change.

    Extrapolates from `level`: per doubling the rounding error is multiplied by
    `growth` and the change is divided by delta.
    """
    n, rounding, change = level["n"], level["delta_rounding"], level["delta_change"]
    while rounding < change and n < 64:
        n += 1
        rounding *= growth
        change /= level["delta"]
    return n


def highest_reliable_level(levels):
    """The last level of the unbroken run of reliable levels that starts at n = 3
    (the first level with a change to compare against), and why it ends there."""
    chosen = None
    for level in levels[3:]:
        if not is_reliable(level):
            break
        chosen = level
    if chosen is None:
        return None, "No level passed both the period test and the rounding test."
    n = chosen["n"]
    if chosen is not levels[-1]:
        above = levels[n + 1]
        if not above["verified"]:
            return chosen, "The next level failed the period test."
        return chosen, (
            "At the next level the estimated rounding error of delta_%d (%.1e) is no longer "
            "below its change from delta_%d (%.1e)."
            % (n + 1, above["delta_rounding"], n, above["delta_change"]))
    growth = chosen["delta_rounding"] / levels[n - 1]["delta_rounding"]
    return chosen, (
        "It is the deepest level computed, and the estimated rounding error of delta_%d "
        "(%.1e) is still below its change from delta_%d (%.1e). Per doubling the rounding "
        "error grows about %.1f-fold and the change shrinks about %.1f-fold, so by this "
        "estimate rounding takes over at level %d."
        % (n, chosen["delta_rounding"], n - 1, chosen["delta_change"], growth,
           chosen["delta"], rounding_takeover_level(chosen, growth)))


# ---------------------------------------------------------------------------
# Part (c): where orbits end up, for the linear map and as a control
# ---------------------------------------------------------------------------

def long_run(f, x0):
    """Iterate x -> f(x) from x0 and say where the orbit ends up.

    Returns ("escapes", None) once |x| passes ESCAPE_LEVEL. Otherwise, after
    TRANSIENT steps: ("cycle", points) if the orbit then repeats with a period of
    at most MAX_PERIOD, the points of one period sorted; ("irregular", None) if
    it does not.
    """
    x = x0
    for _ in range(TRANSIENT):
        x = f(x)
        if abs(x) > ESCAPE_LEVEL:
            return "escapes", None
    stretch = [x]
    for _ in range(2 * MAX_PERIOD - 1):
        stretch.append(f(stretch[-1]))
    for period in range(1, MAX_PERIOD + 1):
        if all(abs(stretch[i + period] - stretch[i]) < CYCLE_TOL for i in range(MAX_PERIOD)):
            return "cycle", sorted(stretch[:period])
    return "irregular", None


def common_cycle_period(runs):
    """Period of the one cycle that all the runs ended on; None if there is none."""
    if any(kind != "cycle" for kind, _ in runs):
        return None
    first = runs[0][1]
    for _, points in runs[1:]:
        if len(points) != len(first):
            return None
        if any(abs(a - b) >= CYCLE_TOL for a, b in zip(points, first)):
            return None
    return len(first)


def linear_outcome(run, x0):
    """Name the long-run behaviour of one orbit of the linear map."""
    kind, points = run
    if kind == "escapes":
        return "grows"
    if kind == "cycle":
        amplitude = max(abs(p) for p in points)
        if amplitude < DECAY_LEVEL:
            return "decays"
        if abs(amplitude - abs(x0)) < CYCLE_TOL:
            return "neutral"
    return "other"


def expected_linear_outcome(r):
    """What x_k = r^k x_0 does for x_0 != 0."""
    if abs(r) < 1.0:
        return "decays"
    if abs(r) > 1.0:
        return "grows"
    return "neutral"


def common_value(values):
    """The value shared by all entries, or "mixed" if they differ."""
    return values[0] if all(value == values[0] for value in values) else "mixed"


def scan_linear_map():
    """Long-run behaviour of x -> r x for every r on the grid and every start."""
    rows = []
    k_max = LINEAR_R_MAX * LINEAR_STEPS_PER_UNIT
    for k in range(-k_max, k_max + 1):
        r = k / LINEAR_STEPS_PER_UNIT
        runs = [long_run(lambda x: r * x, x0) for x0 in STARTS]
        ratios = [max(abs(p) for p in points) / abs(x0) if kind == "cycle" else None
                  for (kind, points), x0 in zip(runs, STARTS)]
        rows.append({
            "hundredths": k,
            "r": r,
            "expected": expected_linear_outcome(r),
            "found": [linear_outcome(run, x0) for run, x0 in zip(runs, STARTS)],
            "period": common_value([len(points) if kind == "cycle" else None
                                    for kind, points in runs]),
            "amplitude_ratio": None if None in ratios else max(ratios),
            "common_period": common_cycle_period(runs),
        })
    return rows


def control_periods(system, levels):
    """The cycle test on a nonlinear map at its R_1, R_2, R_3 (expected: 2, 4, 8)."""
    found = []
    for n in CONTROL_LEVELS:
        if n >= len(levels):
            break
        runs = [long_run(lambda x: system["f"](levels[n]["R"], x), x0) for x0 in STARTS]
        found.append(common_cycle_period(runs))
    return found


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def cascade_checks(logistic_levels, sine_levels, sine_choice):
    """Checks on parts (a) and (b)."""
    if len(logistic_levels) <= N_MAX or len(sine_levels) <= N_MAX:
        return [make_check(
            "(a), (b) both cascades followed to n = %d" % N_MAX, False,
            "logistic reached n = %d, sine reached n = %d; the root search failed at the "
            "next level" % (len(logistic_levels) - 1, len(sine_levels) - 1))]
    checks = []

    r0_logistic, r0_sine = logistic_levels[0]["R"], sine_levels[0]["R"]
    checks.append(make_check(
        "(a), (b) R_0, where the maximum of the map equals 1/2: logistic 2, sine 1/2",
        abs(r0_logistic - 2.0) < TOL_R0 and abs(r0_sine - 0.5) < TOL_R0,
        "logistic %.15f, sine %.15f; exact 2 and 1/2; limit %.0e"
        % (r0_logistic, r0_sine, TOL_R0)))

    r1, r1_exact = logistic_levels[1]["R"], 1.0 + math.sqrt(5.0)
    checks.append(make_check(
        "(a) logistic R_1 = 1 + sqrt(5)",
        abs(r1 - r1_exact) < TOL_R1,
        "computed %.15f, exact %.15f, difference %.1e; limit %.0e"
        % (r1, r1_exact, abs(r1 - r1_exact), TOL_R1)))

    r2, r3 = logistic_levels[2]["R"], logistic_levels[3]["R"]
    checks.append(make_check(
        "(a) logistic R_2 and R_3 match the published values",
        abs(r2 - LOGISTIC_R2_PUBLISHED) < TOL_PUBLISHED
        and abs(r3 - LOGISTIC_R3_PUBLISHED) < TOL_PUBLISHED,
        "R_2 = %.10f, published %.7f, difference %.1e; R_3 = %.10f, published %.7f, "
        "difference %.1e; limit %.0e (half a unit of the last published digit)"
        % (r2, LOGISTIC_R2_PUBLISHED, abs(r2 - LOGISTIC_R2_PUBLISHED),
           r3, LOGISTIC_R3_PUBLISHED, abs(r3 - LOGISTIC_R3_PUBLISHED), TOL_PUBLISHED)))

    every_level = logistic_levels + sine_levels
    checks.append(make_check(
        "(a), (b) every R_n is superstable with period exactly 2^n",
        all(level["verified"] for level in every_level),
        "logistic %d of %d levels, sine %d of %d: the orbit of 1/2 is back within %.0e after "
        "2^n steps (largest miss %.1e) and at no earlier step (closest earlier approach %.1e)"
        % (sum(level["verified"] for level in logistic_levels), len(logistic_levels),
           sum(level["verified"] for level in sine_levels), len(sine_levels), RETURN_TOL,
           max(level["return_miss"] for level in every_level),
           min(level["nearest_earlier"] for level in every_level if level["n"] >= 1))))

    worst = max(every_level, key=lambda level: level["return_miss"] / level["orbit_rounding"])
    checks.append(make_check(
        "(a), (b) the misses are rounding noise no larger than the rounding model allows",
        worst["return_miss"] <= NOISE_SIGMAS * worst["orbit_rounding"],
        "largest miss / estimated rounding error over %d orbits: %.2f (miss %.1e, estimate "
        "%.1e, period %d); limit %.0f standard deviations"
        % (len(every_level), worst["return_miss"] / worst["orbit_rounding"],
           worst["return_miss"], worst["orbit_rounding"], worst["period"], NOISE_SIGMAS)))

    top = logistic_levels[N_MAX]
    checks.append(make_check(
        "(a) logistic delta_%d equals Feigenbaum's delta" % N_MAX,
        abs(top["delta"] - FEIGENBAUM_DELTA) < TOL_LOGISTIC_DELTA,
        "delta_%d = %.10f, literature %.10f, difference %+.1e; limit %.0e; estimated "
        "rounding error %.1e"
        % (N_MAX, top["delta"], FEIGENBAUM_DELTA, top["delta"] - FEIGENBAUM_DELTA,
           TOL_LOGISTIC_DELTA, top["delta_rounding"])))

    chosen, reason = sine_choice
    name = "(b) sine delta_n at the highest reliable n equals Feigenbaum's delta"
    if chosen is None:
        checks.append(make_check(name, False, reason))
    else:
        checks.append(make_check(
            name,
            abs(chosen["delta"] - FEIGENBAUM_DELTA) < TOL_SINE_DELTA,
            "delta_%d = %.10f, literature %.10f, difference %+.1e; limit %.0e; estimated "
            "rounding error %.1e. Level %d is the highest reliable one. %s"
            % (chosen["n"], chosen["delta"], FEIGENBAUM_DELTA,
               chosen["delta"] - FEIGENBAUM_DELTA, TOL_SINE_DELTA,
               chosen["delta_rounding"], chosen["n"], reason)))

    end = cascade_end(logistic_levels)
    checks.append(make_check(
        "(a) the logistic cascade ends at the published r = %.9f" % LOGISTIC_CASCADE_END,
        abs(end - LOGISTIC_CASCADE_END) < TOL_CASCADE_END,
        "R_%d + (R_%d - R_%d) / (delta_%d - 1) = %.12f, published %.9f, difference %+.1e; "
        "limit %.0e"
        % (N_MAX, N_MAX, N_MAX - 1, N_MAX, end, LOGISTIC_CASCADE_END,
           end - LOGISTIC_CASCADE_END, TOL_CASCADE_END)))
    return checks


def linear_checks(rows, controls):
    """Checks on part (c)."""
    checks = []
    runs_total = len(rows) * len(STARTS)
    as_expected = sum(found == row["expected"] for row in rows for found in row["found"])
    neutral = [row for row in rows if "neutral" in row["found"]]
    checks.append(make_check(
        "(c) linear orbits decay for |r| < 1, grow for |r| > 1, are neutral only at r = -1, +1",
        as_expected == runs_total
        and [(row["r"], row["period"]) for row in neutral] == [(-1.0, 2), (1.0, 1)],
        "%d of %d runs (%d values of r, %d starts) end as x_k = r^k x_0 predicts; neutral "
        "orbits, which keep the amplitude of their start, at: %s"
        % (as_expected, runs_total, len(rows), len(STARTS),
           "; ".join("r = %+g with period %s" % (row["r"], row["period"]) for row in neutral)
           or "no r")))

    with_common = [row for row in rows if row["common_period"] is not None]
    checks.append(make_check(
        "(c) linear map: no cycle of period above 1 attracts, for any r",
        all(row["common_period"] == (1 if abs(row["r"]) < 1.0 else None) for row in rows),
        "the three starts end on one common cycle at %d of %d values of r (largest |r| %s); "
        "expected: at the %d with |r| < 1 and nowhere else. Longest common cycle: period %s; "
        "expected 1, the fixed point x = 0"
        % (len(with_common), len(rows),
           max([abs(row["r"]) for row in with_common], default="none"),
           sum(abs(row["r"]) < 1.0 for row in rows),
           max([row["common_period"] for row in with_common], default="none"))))

    expected = [2 ** n for n in CONTROL_LEVELS]
    checks.append(make_check(
        "(c) control: the same cycle test finds periods 2, 4, 8 in both nonlinear maps",
        all(controls[system["name"]] == expected for system in SYSTEMS),
        "common cycle of the three starts at R_1, R_2, R_3: logistic %s; sine %s; expected %s"
        % (period_list(controls["logistic"]), period_list(controls["sine"]),
           period_list(expected))))
    return checks


def period_list(periods):
    return ", ".join("none" if period is None else str(period) for period in periods)


# ---------------------------------------------------------------------------
# Running the model
# ---------------------------------------------------------------------------

def build():
    """Run all three parts and return everything the report and the JSON need."""
    cascades = {system["name"]: follow_cascade(system) for system in SYSTEMS}
    choices = {name: highest_reliable_level(levels) for name, levels in cascades.items()}
    ends = {name: cascade_end(levels) if len(levels) >= 3 else None
            for name, levels in cascades.items()}
    controls = {system["name"]: control_periods(system, cascades[system["name"]])
                for system in SYSTEMS}
    linear_rows = scan_linear_map()
    checks = (cascade_checks(cascades["logistic"], cascades["sine"], choices["sine"])
              + linear_checks(linear_rows, controls))
    return {
        "cascades": cascades,
        "choices": choices,
        "ends": ends,
        "controls": controls,
        "linear_rows": linear_rows,
        "checks": checks,
        "all_passed": all(check["passed"] for check in checks),
    }


def to_json(data):
    """The JSON object of the shared conventions."""
    results = {"feigenbaum_delta_literature": FEIGENBAUM_DELTA}
    series = {}
    for name, levels in data["cascades"].items():
        chosen, reason = data["choices"][name]
        results[name + "_deepest_level_computed"] = len(levels) - 1
        results[name + "_cascade_end"] = data["ends"][name]
        results[name + "_highest_reliable_n"] = None if chosen is None else chosen["n"]
        results[name + "_highest_reliable_n_reason"] = reason
        if chosen is not None:
            results[name + "_delta_at_highest_reliable_n"] = chosen["delta"]
            results[name + "_delta_minus_literature"] = chosen["delta"] - FEIGENBAUM_DELTA
            results[name + "_delta_rounding_estimate"] = chosen["delta_rounding"]
        results[name + "_control_periods"] = data["controls"][name]
        for key in ("n", "period", "R", "gap", "delta", "delta_rounding", "return_miss",
                    "orbit_rounding", "nearest_earlier"):
            series[name + "_" + key] = [level[key] for level in levels]
    logistic_levels, sine_levels = data["cascades"]["logistic"], data["cascades"]["sine"]
    if len(logistic_levels) > N_MAX and len(sine_levels) > N_MAX:
        results["logistic_R_1"] = logistic_levels[1]["R"]
        results["logistic_delta_%d" % N_MAX] = logistic_levels[N_MAX]["delta"]
        results["sine_delta_%d" % N_MAX] = sine_levels[N_MAX]["delta"]
        results["delta_%d_logistic_minus_sine" % N_MAX] = (
            logistic_levels[N_MAX]["delta"] - sine_levels[N_MAX]["delta"])
    rows = data["linear_rows"]
    results["linear_r_values_scanned"] = len(rows)
    results["linear_neutral_r"] = [row["r"] for row in rows if "neutral" in row["found"]]
    results["linear_longest_attracting_cycle_period"] = max(
        [row["common_period"] for row in rows if row["common_period"] is not None],
        default=None)
    series["linear_r"] = [row["r"] for row in rows]
    series["linear_expected"] = [row["expected"] for row in rows]
    series["linear_found"] = [common_value(row["found"]) for row in rows]
    series["linear_common_cycle_period"] = [row["common_period"] for row in rows]
    return {
        "model": MODEL,
        "title": TITLE,
        "claim": CLAIM,
        "params": {
            "n_max": N_MAX,
            "first_delta_guess": FIRST_DELTA_GUESS,
            "walk_steps_per_gap": WALK_STEPS_PER_GAP,
            "coarse_steps": COARSE_STEPS,
            "newton_tolerance": NEWTON_TOL,
            "max_newton_steps": MAX_NEWTON_STEPS,
            "return_tolerance": RETURN_TOL,
            "rounding_error_per_step": EPS,
            "noise_limit_standard_deviations": NOISE_SIGMAS,
            "tolerance_logistic_delta": TOL_LOGISTIC_DELTA,
            "tolerance_sine_delta": TOL_SINE_DELTA,
            "published_logistic_R_2": LOGISTIC_R2_PUBLISHED,
            "published_logistic_R_3": LOGISTIC_R3_PUBLISHED,
            "published_logistic_cascade_end": LOGISTIC_CASCADE_END,
            "linear_r_min": -LINEAR_R_MAX,
            "linear_r_max": LINEAR_R_MAX,
            "linear_r_step": 1.0 / LINEAR_STEPS_PER_UNIT,
            "starts": list(STARTS),
            "transient_steps": TRANSIENT,
            "max_period": MAX_PERIOD,
            "escape_level": ESCAPE_LEVEL,
            "decay_level": DECAY_LEVEL,
            "cycle_tolerance": CYCLE_TOL,
            "control_levels": list(CONTROL_LEVELS),
        },
        "results": results,
        "series": series,
        "checks": data["checks"],
        "all_passed": data["all_passed"],
    }


# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

def wrap(text, width, indent=""):
    """Break text into lines of at most `width` characters."""
    lines, line = [], indent
    for word in text.split():
        if len(line) + len(word) > width and line.strip():
            lines.append(line.rstrip())
            line = indent
        line += word + " "
    lines.append(line.rstrip())
    return lines


def cell(value, spec):
    """A formatted number, or a dash where the quantity is not defined."""
    return "-" if value is None else format(value, spec)


def cascade_table(system, levels, choice):
    lines = ["%s %s map %s: superstable parameters R_n and gap ratios delta_n"
             % (system["part"], system["name"].capitalize(), system["formula"]),
             "   n  period  R_n                R_n - R_(n-1)  delta_n       delta_n - F  rounding"]
    for level in levels:
        difference = None if level["delta"] is None else level["delta"] - FEIGENBAUM_DELTA
        lines.append("  %2d  %6d  %-17s  %-13s  %-12s  %-11s  %s" % (
            level["n"], level["period"], cell(level["R"], ".15f"), cell(level["gap"], ".6e"),
            cell(level["delta"], ".10f"), cell(difference, "+.2e"),
            cell(level["delta_rounding"], ".1e")))
    chosen, reason = choice
    label = "none" if chosen is None else "n = %d" % chosen["n"]
    lines.extend(wrap("Highest reliable level: %s. %s" % (label, reason), 92, "  "))
    return lines


def superstability_table(logistic_levels, sine_levels):
    lines = ["(a), (b) Is each R_n superstable with period exactly 2^n? Distance of the orbit of",
             "x = 1/2 from 1/2 after 2^n steps, the rounding error expected of such an orbit, and",
             "the closest the orbit came to 1/2 at any earlier step",
             "              logistic                          sine",
             "   n  period  after 2^n  rounding  earlier     after 2^n  rounding  earlier"]
    for first, second in zip(logistic_levels, sine_levels):
        lines.append("  %2d  %6d  %-9s  %-8s  %-10s  %-9s  %-8s  %s" % (
            first["n"], first["period"],
            cell(first["return_miss"], ".1e"), cell(first["orbit_rounding"], ".1e"),
            cell(first["nearest_earlier"], ".1e"),
            cell(second["return_miss"], ".1e"), cell(second["orbit_rounding"], ".1e"),
            cell(second["nearest_earlier"], ".1e")))
    return lines


def linear_table(rows):
    lines = ["(c) Linear map x -> r x: %d of the %d values of r scanned, starts x0 = %s"
             % (len(SHOWN_R_HUNDREDTHS), len(rows), ", ".join("%g" % x0 for x0 in STARTS)),
             "       r  expected  found    cycle period  amplitude / |x0|  common cycle of all starts"]
    for row in rows:
        if row["hundredths"] not in SHOWN_R_HUNDREDTHS:
            continue
        common = "none" if row["common_period"] is None else "period %d" % row["common_period"]
        lines.append("  %+6.2f  %-8s  %-7s  %-12s  %-16s  %s" % (
            row["r"], row["expected"], common_value(row["found"]),
            "-" if row["period"] is None else row["period"],
            cell(row["amplitude_ratio"], ".1e"), common))
    counts = {outcome: sum(common_value(row["found"]) == outcome for row in rows)
              for outcome in ("decays", "grows", "neutral")}
    lines.extend(wrap(
        "All %d values: %d decay, %d grow, %d are neutral. At r = +1 every start is its own "
        "fixed point and at r = -1 its own 2-cycle {x0, -x0}: a continuum of cycles, none of "
        "which attracts the others. The only common cycle is the fixed point x = 0."
        % (len(rows), counts["decays"], counts["grows"], counts["neutral"]), 92, "  "))
    return lines


def control_table(cascades, controls):
    lines = ["(c) Control: the same cycle test on the nonlinear maps at their own R_n",
             "  map       n  R_n           expected  common cycle of all starts"]
    for system in SYSTEMS:
        name = system["name"]
        for n, found in zip(CONTROL_LEVELS, controls[name]):
            level = cascades[name][n]
            lines.append("  %-8s  %d  %.10f  period %d  %s" % (
                name, n, level["R"], level["period"],
                "none" if found is None else "period %d" % found))
    return lines


def headline_table(data):
    lines = ["Headline numbers",
             "  map       level n  delta_n       delta_n - F  cascade ends at r"]
    for system in SYSTEMS:
        name = system["name"]
        chosen = data["choices"][name][0]
        if chosen is None:
            lines.append("  %-8s  no reliable level" % name)
            continue
        lines.append("  %-8s  %-7d  %.10f  %+.2e    %.10f" % (
            name, chosen["n"], chosen["delta"], chosen["delta"] - FEIGENBAUM_DELTA,
            data["ends"][name]))
    lines.append("  linear    -        no cascade: no cycle of period above 1 attracts")
    return lines


def report(data):
    lines = ["%s  %s" % (MODEL, TITLE), ""]
    lines.extend(wrap(CLAIM, 88))
    lines.extend([
        "",
        "Parameters",
        "  maps               logistic x -> r x (1 - x), sine x -> r sin(pi x), linear x -> r x",
        "  levels followed    n = 0 .. %d, periods 1 .. %d" % (N_MAX, 2 ** N_MAX),
        "  R_n                first zero above R_(n-1) of g_n(r) = f_r^(2^n)(1/2) - 1/2",
        "  ratio              delta_n = (R_(n-1) - R_(n-2)) / (R_n - R_(n-1))",
        "  search for R_n     walk in steps of 1/%d of the expected gap (R_(n-1) - R_(n-2)) / delta_est,"
        % WALK_STEPS_PER_GAP,
        "                     delta_est = last ratio (%g the first time); n = 0, 1: 1/%d of the range"
        % (FIRST_DELTA_GUESS, COARSE_STEPS),
        "  Newton's method    inside the bracket, until a step is shorter than %.0e" % NEWTON_TOL,
        "  back at 1/2        means |x - 1/2| < %.0e" % RETURN_TOL,
        "  rounding model     %.1e per map step, multiplied by df/dx at each later step,"
        % EPS,
        "                     independent errors added in quadrature (one standard deviation)",
        "  linear scan        r = %+d .. %+d in steps of %g (%d values), starts x0 = %s"
        % (-LINEAR_R_MAX, LINEAR_R_MAX, 1.0 / LINEAR_STEPS_PER_UNIT,
           len(data["linear_rows"]), ", ".join("%g" % x0 for x0 in STARTS)),
        "  cycle test         %d steps discarded, then a period of at most %d, points equal within %.0e"
        % (TRANSIENT, MAX_PERIOD, CYCLE_TOL),
        "  grows / decays     |x| above %.0e / below %.0e" % (ESCAPE_LEVEL, DECAY_LEVEL),
        "",
    ])
    for system in SYSTEMS:
        name = system["name"]
        lines.extend(cascade_table(system, data["cascades"][name], data["choices"][name]))
        lines.append("")
    lines.extend(wrap(
        "F = %.10f is the literature value of Feigenbaum's delta. 'rounding' is the estimated "
        "rounding error of delta_n (one standard deviation) under the rounding model above. A "
        "level is reliable when its R_n passes the period test below and that rounding error is "
        "smaller than the change of delta_n from the previous level." % FEIGENBAUM_DELTA,
        92, "  "))
    lines.append("")
    lines.extend(superstability_table(data["cascades"]["logistic"], data["cascades"]["sine"]))
    lines.append("")
    lines.extend(linear_table(data["linear_rows"]))
    lines.append("")
    lines.extend(control_table(data["cascades"], data["controls"]))
    lines.append("")
    lines.extend(headline_table(data))
    lines.extend(["", "Checks"])
    for check in data["checks"]:
        lines.append("  %s  %s" % ("PASS" if check["passed"] else "FAIL", check["name"]))
        lines.extend(wrap(check["detail"], 92, "        "))
    lines.append("  %d of %d checks passed" % (
        sum(check["passed"] for check in data["checks"]), len(data["checks"])))
    lines.extend([
        "",
        "What this does not show",
        "  Why the ratio is universal: that is the renormalization-group argument cited in the write-up.",
        "  A proof: two maps with a quadratic maximum are examples; other maxima are not tested.",
        "  Anything about systems with more than one variable, or about continuous time.",
        "  That nonlinearity is sufficient for anything further; only that a linear map has no cascade.",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=MODEL + ": " + TITLE)
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the report")
    args = parser.parse_args()
    data = build()
    if args.json:
        print(json.dumps(to_json(data), indent=2, allow_nan=False))
    else:
        print(report(data))
    return 0 if data["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
