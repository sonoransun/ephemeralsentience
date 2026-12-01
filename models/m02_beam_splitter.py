#!/usr/bin/env python3
"""m02 - Passive linear coupling cannot entangle classical light; it converts
nonclassicality into entanglement.

CLAIM
A beam splitter is a passive, photon-number-conserving linear coupling of two
field modes: the optical form of a "kinetic" hopping term.  The 50:50 splitter
is the evolution under H = g (a_dag b + b_dag a) for a time pi/(4g), up to
phase shifts of the single modes.  It maps a product of coherent states to
another product of coherent states, so classical light comes out unentangled
however bright it is.  Fed a nonclassical state (one photon, a photon pair,
squeezed vacuum) the same device produces entanglement between its two output
modes.

Reason: a coherent state is a displaced vacuum, |alpha, beta> =
D_a(alpha) D_b(beta) |0,0>.  The beam splitter acts linearly on a_dag and b_dag
and leaves the vacuum alone, so
    |alpha, beta>  ->  |(alpha + beta)/sqrt2, (alpha - beta)/sqrt2>.
"Classical" light is a coherent state or a statistical mixture of coherent
states (non-negative Glauber-Sudarshan P function).  A mixture of products is
separable, so a nonclassical input is necessary for an entangled output.  This
was shown for pure and for Gaussian inputs, and conjectured in general, by Kim,
Son, Buzek and Knight, Phys. Rev. A 65, 032323 (2002); the general statement is
the theorem of Wang Xiang-bin, arXiv:quant-ph/0204039.

MODEL
Two modes a, b in the photon-number basis |m, n>.  hbar = 1, entropies in nats.
50:50 beam splitter U with the real convention
    a_dag -> (a_dag + b_dag)/sqrt2,      b_dag -> (a_dag - b_dag)/sqrt2.
Writing |m, n> = a_dag^m b_dag^n |0,0> / sqrt(m! n!) and expanding both powers,
    <j, k| U |m, n> = [sum over p + q = j of C(m,p) C(n,q) (-1)^(n-q)]
                      * sqrt(j! k!) / (2^((m+n)/2) sqrt(m! n!)),    k = m + n - j,
with p = 0..m and q = 0..n.  Total photon number m + n = j + k is conserved.

Inputs (amplitudes c[m][n]; the output amplitudes are psi[j][k]):
  (i)   coherent state alpha = 1.5 in a, vacuum in b
  (ii)  |1,0>        (iii) |1,1>        (iv) |2,0>
  (v)   squeezed vacuum r = 1.0 in a, vacuum in b
  (vi)  coherent states alpha = 1.0 in a and beta = -0.7i in b
Coherent state:   <n|alpha> = exp(-|alpha|^2/2) alpha^n / sqrt(n!).
Squeezed vacuum:  <2n|S(r)|0> = (-tanh r)^n sqrt((2n)!) / (2^n n! sqrt(cosh r)),
odd photon numbers empty.  With x = (a + a_dag)/sqrt2 and p = (a - a_dag)/(i sqrt2)
(vacuum variance 1/2) this state has Var(x) = exp(-2r)/2, below the vacuum
level, and Var(p) = exp(2r)/2.

Quantity: the Renyi-2 entanglement entropy of the pure output state across the
two modes, S2 = -ln Tr rho_a^2.  Here rho_a[j][j'] = sum_k psi[j][k]
conj(psi[j'][k]) is the reduced state of output mode a, and
    Tr rho_a^2 = sum over j, j' of |rho_a[j][j']|^2,
so no eigen-solver is needed.  For a pure two-mode state S2 = 0 exactly when
the state is a product; S2 > 0 means the two modes are entangled.  S2 never
exceeds the von Neumann entanglement entropy, and the two vanish together.

A sweep, in addition to the six inputs, repeats (v) for r = 0.0 to 1.0 and
sets beside each point a coherent state with the same mean photon number
sinh^2 r.  It shows that the entanglement follows the nonclassicality of the
input, not its brightness.

EXPECTED VALUES (derived by hand, independently of the code)
  (i), (vi)  product coherent states out, S2 = 0.  For (vi) the output means
         are <a> = (alpha + beta)/sqrt2 = (1 - 0.7i)/sqrt2 and
         <b> = (alpha - beta)/sqrt2 = (1 + 0.7i)/sqrt2, checked with the ladder
         operators alone, independently of the coherent-state formula.
  (ii)   (|1,0> + |0,1>)/sqrt2, so rho_a = diag(1/2, 1/2) and S2 = ln 2.
  (iii)  (a_dag^2 - b_dag^2)/2 |0,0> = (|2,0> - |0,2>)/sqrt2: the two ways of
         reaching |1,1> cancel (Hong-Ou-Mandel effect), and S2 = ln 2.
  (iv)   |2,0>/2 + |1,1>/sqrt2 + |0,2>/2: probabilities 1/4, 1/2, 1/4, so
         Tr rho_a^2 = 3/8 and S2 = -ln(3/8).
  (v)    S2 = ln cosh r.  The inputs have quadrature covariances
         diag(exp(-2r), exp(2r))/2 and diag(1, 1)/2.  Output mode a carries
         (x_a + x_b)/sqrt2 and (p_a + p_b)/sqrt2, so its covariance is
         diag(exp(-2r) + 1, exp(2r) + 1)/4, with determinant cosh^2(r)/4.  A
         one-mode Gaussian state with covariance sigma has purity
         1/(2 sqrt(det sigma)) = 1/cosh r.

EXACT AND APPROXIMATE
Exact: the beam-splitter matrix elements (integer binomial sums, then one
correctly rounded division and one square root), and the closure of every
total-photon-number sector.  The output basis holds every |j, k> that the
stored input can reach, so the beam splitter itself adds no truncation error.
The Fock inputs (ii) to (iv) need no truncation at all.
Approximate: the coherent and squeezed inputs are cut off in photon number.
The discarded probability is reported and checked to be below 1e-10, and the
kept amplitudes are renormalised.  Everything else is double-precision
rounding, of order 1e-15.
The squeezed input (v) keeps 100 photons (1.0e-13 discarded).  A cutoff of 60
photons would discard 7.1e-9 of the probability, more than the 1e-10 limit,
while shifting S2 by only -1.4e-8; 76 is the smallest cutoff that meets the
limit.  The numbers for 60 photons are computed and reported for comparison.

LIMITATIONS
Pure states only: the entropy of one output mode measures entanglement only
because the two-mode state is pure.  One ideal, lossless 50:50 coupler and two
modes.  Mixed classical light (thermal states) is covered by the argument
above but is not computed.  Nothing is said about how the entanglement would
be detected.  Nonclassicality is necessary, not sufficient: a_dag^2 + b_dag^2
is unchanged by this beam splitter, so two equally squeezed vacua
S_a(r) S_b(r) |0,0> leave it as the same product state.  That case is stated
here, not computed.

Usage: python3 models/m02_beam_splitter.py [--json]
Standard library only, deterministic, runs in about a second.
"""

import argparse
import json
import math
import sys

MODEL = "m02"
TITLE = ("Passive linear coupling cannot entangle classical light; "
         "it converts nonclassicality into entanglement")
CLAIM_LINES = (
    "A 50:50 beam splitter is a passive, photon-number-conserving linear coupling of two",
    "field modes, the optical form of a kinetic hopping term. It maps coherent states to",
    "product coherent states, so classical light leaves it with no entanglement between the",
    "output modes. Fed nonclassical states (single photons, squeezed vacuum) the same device",
    "produces mode entanglement, measured here by the Renyi-2 entropy S2 = -ln Tr rho_a^2.",
)
LIMITATION_LINES = (
    "Mixed classical states such as thermal light: they also stay separable, but are not computed.",
    "What measurements could reveal the mode entanglement: only the output state is analysed.",
    "That every nonclassical input gets entangled: two equally squeezed vacua leave as a product.",
    "Loss, unequal splitting or more than two modes: the coupler is one ideal 50:50 beam splitter.",
)

# Inputs (i) to (vi).
COHERENT_ALPHA = 1.5            # (i) coherent amplitude in mode a
COHERENT_CUTOFF = 40            # (i) highest photon number kept
SQUEEZE_R = 1.0                 # (v) squeezing parameter
SQUEEZE_CUTOFF = 100            # (v) highest photon number kept (see the module docstring)
SMALLER_SQUEEZE_CUTOFF = 60     # (v) a smaller cutoff, shown only to report what it would discard
PAIR_ALPHA = 1.0                # (vi) coherent amplitude in mode a
PAIR_BETA = complex(0.0, -0.7)  # (vi) coherent amplitude in mode b: beta = -0.7i, purely imaginary
PAIR_CUTOFF = 30                # (vi) highest photon number kept in each mode
SWEEP_R = [step / 10 for step in range(11)]     # squeezing sweep, r = 0.0, 0.1, ..., 1.0

# Tolerances.
TRUNCATION_LIMIT = 1e-10        # discarded input probability
NORM_TOLERANCE = 1e-10          # output norm against input norm
FOCK_TOLERANCE = 1e-10          # (ii) to (iv): nothing is truncated
TRUNCATED_TOLERANCE = 1e-8      # (i) and (vi), and other properties of truncated inputs
SQUEEZED_TOLERANCE = 1e-6       # (v) and the sweep: S2 against ln cosh r

VACUUM = [1.0]                  # one mode in the vacuum: amplitude 1 on |0>


# ---------------------------------------------------------------------------
# Single-mode states
# ---------------------------------------------------------------------------

def coherent_amplitudes(alpha, cutoff):
    """<n|alpha> = exp(-|alpha|^2/2) alpha^n / sqrt(n!) for n = 0..cutoff."""
    prefactor = math.exp(-abs(alpha) ** 2 / 2)
    return [prefactor * alpha ** n / math.sqrt(math.factorial(n)) for n in range(cutoff + 1)]


def squeezed_vacuum_amplitudes(r, cutoff):
    """<m|S(r)|0> for m = 0..cutoff; only the even photon numbers m = 2n are occupied."""
    amplitudes = [0.0] * (cutoff + 1)
    for n in range(cutoff // 2 + 1):
        amplitudes[2 * n] = ((-math.tanh(r)) ** n * math.sqrt(math.factorial(2 * n))
                             / (2 ** n * math.factorial(n)) / math.sqrt(math.cosh(r)))
    return amplitudes


def quadrature_variances(amplitudes):
    """Var(x), Var(p) of a zero-mean one-mode state; x = (a + a_dag)/sqrt2, p = (a - a_dag)/(i sqrt2).

    x^2 = n + 1/2 + (a^2 + a_dag^2)/2 and p^2 = n + 1/2 - (a^2 + a_dag^2)/2.
    """
    norm = math.fsum(abs(c) ** 2 for c in amplitudes)
    mean_n = math.fsum(n * abs(c) ** 2 for n, c in enumerate(amplitudes)) / norm
    mean_aa = sum(amplitudes[n - 2].conjugate() * amplitudes[n] * math.sqrt(n * (n - 1))
                  for n in range(2, len(amplitudes))) / norm
    return mean_n + 0.5 + mean_aa.real, mean_n + 0.5 - mean_aa.real


# ---------------------------------------------------------------------------
# Two-mode states: c[m][n] is the amplitude on |m, n>
# ---------------------------------------------------------------------------

def product_state(amplitudes_a, amplitudes_b):
    """c[m][n] = a[m] b[n]."""
    return [[x * y for y in amplitudes_b] for x in amplitudes_a]


def fock_state(m, n):
    """The number state |m, n>."""
    c = [[0.0] * (n + 1) for _ in range(m + 1)]
    c[m][n] = 1.0
    return c


def norm_squared(c):
    """<psi|psi>, the sum of |amplitude|^2."""
    return math.fsum(abs(z) ** 2 for row in c for z in row)


# ---------------------------------------------------------------------------
# The 50:50 beam splitter
# ---------------------------------------------------------------------------

def signed_binomial_sum(m, n, j):
    """Exact integer sum over p + q = j of C(m, p) C(n, q) (-1)^(n - q)."""
    total = 0
    for p in range(max(0, j - n), min(m, j) + 1):
        q = j - p
        total += math.comb(m, p) * math.comb(n, q) * (-1) ** (n - q)
    return total


def beam_splitter_element(m, n, j):
    """<j, k| U |m, n> with k = m + n - j."""
    k = m + n - j
    # sqrt(j! k!) / (2^((m+n)/2) sqrt(m! n!)), from one exact ratio of integers
    ratio = (math.factorial(j) * math.factorial(k)
             / (2 ** (m + n) * math.factorial(m) * math.factorial(n)))
    return signed_binomial_sum(m, n, j) * math.sqrt(ratio)


def apply_beam_splitter(c):
    """Output amplitudes psi[j][k] for input amplitudes c[m][n]."""
    most_photons = (len(c) - 1) + (len(c[0]) - 1)
    psi = [[0.0] * (most_photons + 1) for _ in range(most_photons + 1)]
    for m, row in enumerate(c):
        for n, amplitude in enumerate(row):
            if amplitude == 0:
                continue
            for j in range(m + n + 1):
                psi[j][m + n - j] += amplitude * beam_splitter_element(m, n, j)
    return psi


# ---------------------------------------------------------------------------
# Entanglement of the output
# ---------------------------------------------------------------------------

def reduced_purity(psi):
    """Tr rho_a^2 = sum over j, j' of |sum_k psi[j][k] conj(psi[j'][k])|^2."""
    conjugates = [[z.conjugate() for z in row] for row in psi]
    purity = 0.0
    for row in psi:
        for other in conjugates:
            overlap = sum(x * y for x, y in zip(row, other))
            purity += abs(overlap) ** 2
    return purity


def analyse(c):
    """Renormalise the stored input, send it through the beam splitter, measure the output."""
    kept_probability = norm_squared(c)
    scale = 1.0 / math.sqrt(kept_probability)
    c = [[z * scale for z in row] for row in c]
    psi = apply_beam_splitter(c)
    purity = reduced_purity(psi)
    return {
        "truncation_error": 1.0 - kept_probability,
        "norm_in": norm_squared(c),
        "norm_out": norm_squared(psi),
        "purity": purity,
        "renyi2": -math.log(purity) + 0.0,      # "+ 0.0" only turns the -0.0 of purity 1.0 into 0.0
        "psi": psi,
    }


def max_product_mismatch(psi, amplitudes_a, amplitudes_b):
    """Largest |psi[j][k] - a[j] b[k]| over the stored output amplitudes."""
    return max(abs(psi[j][k] - amplitudes_a[j] * amplitudes_b[k])
               for j in range(len(psi)) for k in range(len(psi)))


def mean_annihilation(psi):
    """<a> and <b> of the output, using a|j,k> = sqrt(j)|j-1,k> and b|j,k> = sqrt(k)|j,k-1>.

    This uses only the ladder operators, not the coherent-state formula, so it tests
    the Heisenberg-picture map a -> (a + b)/sqrt2, b -> (a - b)/sqrt2 independently.
    """
    size = len(psi)
    mean_a = sum(complex(psi[j - 1][k]).conjugate() * psi[j][k] * math.sqrt(j)
                 for j in range(1, size) for k in range(size))
    mean_b = sum(complex(psi[j][k - 1]).conjugate() * psi[j][k] * math.sqrt(k)
                 for j in range(size) for k in range(1, size))
    return mean_a, mean_b


# ---------------------------------------------------------------------------
# The calculation
# ---------------------------------------------------------------------------

def build_inputs():
    """The six inputs, each with the hand-derived S2 of its output and the tolerance to meet."""
    coherent = coherent_amplitudes(COHERENT_ALPHA, COHERENT_CUTOFF)
    squeezed = squeezed_vacuum_amplitudes(SQUEEZE_R, SQUEEZE_CUTOFF)
    pair_a = coherent_amplitudes(PAIR_ALPHA, PAIR_CUTOFF)
    pair_b = coherent_amplitudes(PAIR_BETA, PAIR_CUTOFF)
    return [
        {"key": "i", "name": "coherent_vacuum",
         "label": "coherent alpha={}, vacuum".format(COHERENT_ALPHA),
         "classical": True, "amplitudes": product_state(coherent, VACUUM),
         "expected": 0.0, "form": "0", "tolerance": TRUNCATED_TOLERANCE},
        {"key": "ii", "name": "fock_1_0", "label": "one photon |1,0>",
         "classical": False, "amplitudes": fock_state(1, 0),
         "expected": math.log(2.0), "form": "ln 2", "tolerance": FOCK_TOLERANCE},
        {"key": "iii", "name": "fock_1_1", "label": "photon pair |1,1>",
         "classical": False, "amplitudes": fock_state(1, 1),
         "expected": math.log(2.0), "form": "ln 2", "tolerance": FOCK_TOLERANCE},
        {"key": "iv", "name": "fock_2_0", "label": "two photons |2,0>",
         "classical": False, "amplitudes": fock_state(2, 0),
         "expected": -math.log(3.0 / 8.0), "form": "-ln(3/8)", "tolerance": FOCK_TOLERANCE},
        {"key": "v", "name": "squeezed_vacuum",
         "label": "squeezed vacuum r={}, vacuum".format(SQUEEZE_R),
         "classical": False, "amplitudes": product_state(squeezed, VACUUM),
         "expected": math.log(math.cosh(SQUEEZE_R)), "form": "ln cosh r",
         "tolerance": SQUEEZED_TOLERANCE},
        {"key": "vi", "name": "coherent_coherent",
         "label": "coherent alpha={}, beta={}i".format(PAIR_ALPHA, PAIR_BETA.imag),
         "classical": True, "amplitudes": product_state(pair_a, pair_b),
         "expected": 0.0, "form": "0", "tolerance": TRUNCATED_TOLERANCE},
    ]


def single_input_details(by_key):
    """Numbers quoted for individual inputs; by_key maps "i" ... "vi" to the analysed input."""
    arm = coherent_amplitudes(COHERENT_ALPHA / math.sqrt(2), COHERENT_CUTOFF)
    arm_a = coherent_amplitudes((PAIR_ALPHA + PAIR_BETA) / math.sqrt(2), 2 * PAIR_CUTOFF)
    arm_b = coherent_amplitudes((PAIR_ALPHA - PAIR_BETA) / math.sqrt(2), 2 * PAIR_CUTOFF)
    psi_ii, psi_iii, psi_iv = by_key["ii"]["psi"], by_key["iii"]["psi"], by_key["iv"]["psi"]
    var_x, var_p = quadrature_variances(squeezed_vacuum_amplitudes(SQUEEZE_R, SQUEEZE_CUTOFF))
    at_smaller_cutoff = analyse(product_state(
        squeezed_vacuum_amplitudes(SQUEEZE_R, SMALLER_SQUEEZE_CUTOFF), VACUUM))
    mean_a_vi, mean_b_vi = mean_annihilation(by_key["vi"]["psi"])
    return {
        "mean_a_out_vi_re": mean_a_vi.real,
        "mean_a_out_vi_im": mean_a_vi.imag,
        "mean_b_out_vi_re": mean_b_vi.real,
        "mean_b_out_vi_im": mean_b_vi.imag,
        "amplitude_error_i": max_product_mismatch(by_key["i"]["psi"], arm, arm),
        "amplitude_error_vi": max_product_mismatch(by_key["vi"]["psi"], arm_a, arm_b),
        "prob_ii_1_0": abs(psi_ii[1][0]) ** 2,
        "prob_ii_0_1": abs(psi_ii[0][1]) ** 2,
        "hom_amplitude_iii_1_1": abs(psi_iii[1][1]),
        "prob_iii_2_0": abs(psi_iii[2][0]) ** 2,
        "prob_iii_1_1": abs(psi_iii[1][1]) ** 2,
        "prob_iii_0_2": abs(psi_iii[0][2]) ** 2,
        "prob_iv_2_0": abs(psi_iv[2][0]) ** 2,
        "prob_iv_1_1": abs(psi_iv[1][1]) ** 2,
        "prob_iv_0_2": abs(psi_iv[0][2]) ** 2,
        "squeezed_input_var_x": var_x,
        "squeezed_input_var_p": var_p,
        "squeezed_truncation_error_at_smaller_cutoff": at_smaller_cutoff["truncation_error"],
        "squeezed_renyi2_shift_at_smaller_cutoff": (at_smaller_cutoff["renyi2"]
                                                    - math.log(math.cosh(SQUEEZE_R))),
    }


def squeezing_sweep():
    """S2 for squeezed vacuum of strength r and for a coherent state of equal mean photon number."""
    sweep = {"r": [], "mean_photons": [], "renyi2_squeezed": [], "renyi2_expected": [],
             "renyi2_coherent": [], "truncation_error": []}
    for r in SWEEP_R:
        squeezed = analyse(product_state(squeezed_vacuum_amplitudes(r, SQUEEZE_CUTOFF), VACUUM))
        alpha = math.sinh(r)        # |alpha|^2 = sinh^2 r, the mean photon number of the squeezed vacuum
        coherent = analyse(product_state(coherent_amplitudes(alpha, COHERENT_CUTOFF), VACUUM))
        sweep["r"].append(r)
        sweep["mean_photons"].append(math.sinh(r) ** 2)
        sweep["renyi2_squeezed"].append(squeezed["renyi2"])
        sweep["renyi2_expected"].append(math.log(math.cosh(r)))
        sweep["renyi2_coherent"].append(coherent["renyi2"])
        sweep["truncation_error"].append(max(abs(squeezed["truncation_error"]),
                                             abs(coherent["truncation_error"])))
    return sweep


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_close(name, computed, expected, tolerance, labels=("computed", "expected")):
    """Pass when |computed - expected| <= tolerance."""
    difference = abs(computed - expected)
    detail = "{} {!r}, {} {!r}, |difference| {:.1e}, tolerance {:.0e}".format(
        labels[0], computed, labels[1], expected, difference, tolerance)
    return {"name": name, "passed": difference <= tolerance, "detail": detail}


def check_below(name, quantity, value, limit):
    """Pass when |value| < limit; quantity says in words what the value is."""
    detail = "{} {:.3e}, limit {:.0e}".format(quantity, abs(value), limit)
    return {"name": name, "passed": abs(value) < limit, "detail": detail}


def build_checks(cases, details, sweep):
    """Each check sets a computed number against a hand-derived value or a conservation law."""
    checks = []
    for case in cases:
        if case["key"] in ("i", "v", "vi"):
            checks.append(check_below(
                "({}) discarded input probability below {:.0e}".format(case["key"], TRUNCATION_LIMIT),
                "1 - <in|in> before renormalising", case["truncation_error"], TRUNCATION_LIMIT))
    for case in cases:
        checks.append(check_close("({}) output norm equals input norm".format(case["key"]),
                                  case["norm_out"], case["norm_in"], NORM_TOLERANCE,
                                  labels=("<out|out>", "<in|in>")))
    for case in cases:
        checks.append(check_close("({}) {}: S2 = {}".format(case["key"], case["label"], case["form"]),
                                  case["renyi2"], case["expected"], case["tolerance"]))

    checks.append(check_below("(i) output amplitudes equal |alpha/sqrt2> x |alpha/sqrt2>",
                              "largest |amplitude difference|",
                              details["amplitude_error_i"], TRUNCATED_TOLERANCE))
    checks.append(check_below("(iii) Hong-Ou-Mandel: output amplitude on |1,1> vanishes",
                              "|amplitude on |1,1>|",
                              details["hom_amplitude_iii_1_1"], FOCK_TOLERANCE))
    probabilities = [details["prob_iv_2_0"], details["prob_iv_1_1"], details["prob_iv_0_2"]]
    worst = max(abs(p - q) for p, q in zip(probabilities, [0.25, 0.5, 0.25]))
    checks.append({
        "name": "(iv) output probabilities on |2,0>, |1,1>, |0,2> are 1/4, 1/2, 1/4",
        "passed": worst <= FOCK_TOLERANCE,
        "detail": "computed {!r}, {!r}, {!r}, largest |difference| {:.1e}, tolerance {:.0e}".format(
            probabilities[0], probabilities[1], probabilities[2], worst, FOCK_TOLERANCE)})
    checks.append(check_below("(vi) output amplitudes equal |(alpha+beta)/sqrt2> x |(alpha-beta)/sqrt2>",
                              "largest |amplitude difference|",
                              details["amplitude_error_vi"], TRUNCATED_TOLERANCE))
    # Independent of coherent_amplitudes: alpha = 1, beta = -0.7i give
    # <a_out> = (1 - 0.7i)/sqrt2 and <b_out> = (1 + 0.7i)/sqrt2.
    mean_a = complex(details["mean_a_out_vi_re"], details["mean_a_out_vi_im"])
    mean_b = complex(details["mean_b_out_vi_re"], details["mean_b_out_vi_im"])
    checks.append(check_close("(vi) <a_out> = (alpha + beta)/sqrt2 from the ladder operators",
                              mean_a, (PAIR_ALPHA + PAIR_BETA) / math.sqrt(2), TRUNCATED_TOLERANCE))
    checks.append(check_close("(vi) <b_out> = (alpha - beta)/sqrt2 from the ladder operators",
                              mean_b, (PAIR_ALPHA - PAIR_BETA) / math.sqrt(2), TRUNCATED_TOLERANCE))
    checks.append(check_close("(v) squeezed input has Var(x) = exp(-2r)/2, below the vacuum 1/2",
                              details["squeezed_input_var_x"], math.exp(-2 * SQUEEZE_R) / 2,
                              TRUNCATED_TOLERANCE))
    checks.append(check_close("(v) squeezed input has Var(p) = exp(+2r)/2",
                              details["squeezed_input_var_p"], math.exp(2 * SQUEEZE_R) / 2,
                              TRUNCATED_TOLERANCE))

    checks.append(check_below(
        "sweep: discarded input probability below {:.0e} at every r".format(TRUNCATION_LIMIT),
        "largest 1 - <in|in> before renormalising", max(sweep["truncation_error"]), TRUNCATION_LIMIT))
    worst = max(abs(s - e) for s, e in zip(sweep["renyi2_squeezed"], sweep["renyi2_expected"]))
    checks.append(check_below("sweep: squeezed-input S2 equals ln cosh r at every r",
                              "largest |S2 - ln cosh r|", worst, SQUEEZED_TOLERANCE))
    worst = max(abs(s) for s in sweep["renyi2_coherent"])
    checks.append(check_below("sweep: coherent input with the same mean photon number gives S2 = 0",
                              "largest |S2|", worst, TRUNCATED_TOLERANCE))
    return checks


# ---------------------------------------------------------------------------
# Assemble the output
# ---------------------------------------------------------------------------

def run_model():
    """Run everything and return the JSON-ready dictionary that both output modes are built from."""
    cases = build_inputs()
    for case in cases:
        case.update(analyse(case["amplitudes"]))
    details = single_input_details({case["key"]: case for case in cases})
    sweep = squeezing_sweep()
    checks = build_checks(cases, details, sweep)

    params = {
        "beam_splitter": "50:50, a_dag -> (a_dag + b_dag)/sqrt(2), b_dag -> (a_dag - b_dag)/sqrt(2)",
        "coherent_alpha": COHERENT_ALPHA,
        "coherent_photon_cutoff": COHERENT_CUTOFF,
        "squeeze_r": SQUEEZE_R,
        "squeeze_photon_cutoff": SQUEEZE_CUTOFF,
        "squeeze_photon_cutoff_smaller_for_comparison": SMALLER_SQUEEZE_CUTOFF,
        "pair_alpha": PAIR_ALPHA,
        "pair_beta": {"re": PAIR_BETA.real, "im": PAIR_BETA.imag},
        "pair_photon_cutoff_per_mode": PAIR_CUTOFF,
        "sweep_r": SWEEP_R,
        "truncation_limit": TRUNCATION_LIMIT,
        "tolerance_norm": NORM_TOLERANCE,
        "tolerance_fock_inputs": FOCK_TOLERANCE,
        "tolerance_truncated_coherent_inputs": TRUNCATED_TOLERANCE,
        "tolerance_squeezed_input": SQUEEZED_TOLERANCE,
        "units": "hbar = 1, vacuum quadrature variance 1/2, entropies in nats",
    }

    results = {}
    for case in cases:
        results["renyi2_{}_{}".format(case["key"], case["name"])] = case["renyi2"]
    results["max_abs_renyi2_classical_inputs"] = max(
        abs(case["renyi2"]) for case in cases if case["classical"])
    results["min_renyi2_nonclassical_inputs"] = min(
        case["renyi2"] for case in cases if not case["classical"])
    results.update(details)
    results["max_discarded_input_probability"] = max(abs(case["truncation_error"]) for case in cases)
    results["max_norm_change"] = max(abs(case["norm_out"] - case["norm_in"]) for case in cases)
    results["sweep_max_abs_renyi2_minus_ln_cosh_r"] = max(
        abs(s - e) for s, e in zip(sweep["renyi2_squeezed"], sweep["renyi2_expected"]))
    results["sweep_max_abs_renyi2_coherent"] = max(abs(s) for s in sweep["renyi2_coherent"])

    series = {
        "case": [case["key"] for case in cases],
        "label": [case["label"] for case in cases],
        "classical_input": [case["classical"] for case in cases],
        "truncation_error": [case["truncation_error"] for case in cases],
        "norm_in": [case["norm_in"] for case in cases],
        "norm_out": [case["norm_out"] for case in cases],
        "purity": [case["purity"] for case in cases],
        "renyi2": [case["renyi2"] for case in cases],
        "renyi2_expected": [case["expected"] for case in cases],
        "renyi2_expected_form": [case["form"] for case in cases],
        "sweep_r": sweep["r"],
        "sweep_mean_photons": sweep["mean_photons"],
        "sweep_renyi2_squeezed": sweep["renyi2_squeezed"],
        "sweep_renyi2_squeezed_expected": sweep["renyi2_expected"],
        "sweep_renyi2_coherent": sweep["renyi2_coherent"],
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
# Plain-text report
# ---------------------------------------------------------------------------

def fixed(value, digits=12):
    """Fixed-point text.  Rounding first, then adding 0.0, keeps -0.000 from being printed."""
    return "{:.{}f}".format(round(value, digits) + 0.0, digits)


def print_report(output):
    """Human-readable report: claim, parameters, result tables, checks, limitations."""
    params, results, series = output["params"], output["results"], output["series"]
    heading = "{}  {}".format(output["model"], output["title"])
    print(heading)
    print("=" * len(heading))
    print()
    for line in CLAIM_LINES:
        print(line)

    print()
    print("Parameters")
    print("  beam splitter  {}".format(params["beam_splitter"]))
    print("  input (i)      coherent state alpha = {} in mode a, vacuum in b; photon cutoff {}".format(
        params["coherent_alpha"], params["coherent_photon_cutoff"]))
    print("  input (ii)     Fock state |1,0>: one photon in mode a")
    print("  input (iii)    Fock state |1,1>: one photon in each mode")
    print("  input (iv)     Fock state |2,0>: two photons in mode a")
    print("  input (v)      squeezed vacuum r = {} in mode a, vacuum in b; photon cutoff {}".format(
        params["squeeze_r"], params["squeeze_photon_cutoff"]))
    print("                 (a cutoff of {} photons would discard {:.1e} of the probability,".format(
        params["squeeze_photon_cutoff_smaller_for_comparison"],
        results["squeezed_truncation_error_at_smaller_cutoff"]))
    print("                 above the limit {:.0e}, and would shift S2 by {:+.1e})".format(
        params["truncation_limit"], results["squeezed_renyi2_shift_at_smaller_cutoff"]))
    print("  input (vi)     coherent states alpha = {} in a, beta = {}i in b; cutoff {} photons".format(
        params["pair_alpha"], params["pair_beta"]["im"], params["pair_photon_cutoff_per_mode"]))
    print("                 per mode")
    print("  sweep          squeezed vacuum r = {}, {}, ..., {}; beside each, a coherent state".format(
        params["sweep_r"][0], params["sweep_r"][1], params["sweep_r"][-1]))
    print("                 alpha = sinh r with the same mean photon number sinh^2 r")
    print("  units          {}".format(params["units"]))

    print()
    print("Input truncation and norm conservation")
    print("  {:<6}{:<32}{:>10}  {:>17}  {:>17}  {:>10}".format(
        "input", "", "discarded", "<in|in>", "<out|out>", "out - in"))
    for i, key in enumerate(series["case"]):
        print("  {:<6}{:<32}{:>10.1e}  {:>17.15f}  {:>17.15f}  {:>+10.1e}".format(
            "(" + key + ")", series["label"][i], series["truncation_error"][i],
            series["norm_in"][i], series["norm_out"][i], series["norm_out"][i] - series["norm_in"][i]))
    print("  discarded = 1 - <in|in> before the stored input is renormalised; it cannot be")
    print("  resolved below about 1e-16, so 0.0e+00 means smaller than that.")

    print()
    print("Entanglement between the two output modes: S2 = -ln Tr rho_a^2, in nats")
    print("  {:<6}{:<32}{:<11}{:>14}  {:>14}  {:>14}  {:<10}{:>13}".format(
        "input", "", "classical?", "Tr rho_a^2", "S2", "expected S2", "", "S2 - expected"))
    for i, key in enumerate(series["case"]):
        print("  {:<6}{:<32}{:<11}{:>14}  {:>14}  {:>14}  {:<10}{:>+13.1e}".format(
            "(" + key + ")", series["label"][i], "yes" if series["classical_input"][i] else "no",
            fixed(series["purity"][i]), fixed(series["renyi2"][i]), fixed(series["renyi2_expected"][i]),
            series["renyi2_expected_form"][i], series["renyi2"][i] - series["renyi2_expected"][i]))
    print("  Classical inputs: |S2| at most {:.1e}.  Nonclassical inputs: S2 at least {:.6f}.".format(
        results["max_abs_renyi2_classical_inputs"], results["min_renyi2_nonclassical_inputs"]))
    print("  Squeezed input (v): Var(x) = {:.6f}, below the vacuum value 0.5; Var(p) = {:.6f}.".format(
        results["squeezed_input_var_x"], results["squeezed_input_var_p"]))

    print()
    print("Output photon-number probabilities for the Fock inputs")
    print("  {:<6}{:<8}{:>8}{:>8}{:>8}{:>8}{:>8}".format(
        "input", "", "P(1,0)", "P(0,1)", "P(2,0)", "P(1,1)", "P(0,2)"))
    print("  {:<6}{:<8}{:>8.4f}{:>8.4f}{:>8}{:>8}{:>8}".format(
        "(ii)", "|1,0>", results["prob_ii_1_0"], results["prob_ii_0_1"], "-", "-", "-"))
    for key, ket in (("iii", "|1,1>"), ("iv", "|2,0>")):
        print("  {:<6}{:<8}{:>8}{:>8}{:>8.4f}{:>8.4f}{:>8.4f}".format(
            "(" + key + ")", ket, "-", "-", results["prob_{}_2_0".format(key)],
            results["prob_{}_1_1".format(key)], results["prob_{}_0_2".format(key)]))

    print()
    print("Squeezing sweep: squeezed vacuum against a coherent state of the same mean photon number")
    print("  {:>4}  {:>12}  {:>14}  {:>14}  {:>14}  {:>11}".format(
        "r", "mean photons", "S2 squeezed", "ln cosh r", "S2 - ln cosh r", "S2 coherent"))
    for i, r in enumerate(series["sweep_r"]):
        print("  {:>4.1f}  {:>12.6f}  {:>14}  {:>14}  {:>+14.1e}  {:>+11.1e}".format(
            r, series["sweep_mean_photons"][i], fixed(series["sweep_renyi2_squeezed"][i]),
            fixed(series["sweep_renyi2_squeezed_expected"][i]),
            series["sweep_renyi2_squeezed"][i] - series["sweep_renyi2_squeezed_expected"][i],
            series["sweep_renyi2_coherent"][i]))

    print()
    print("Checks")
    for check in output["checks"]:
        print("  {}  {}".format("PASS" if check["passed"] else "FAIL", check["name"]))
        print("        {}".format(check["detail"]))
    passed = sum(1 for check in output["checks"] if check["passed"])
    print("  {} of {} checks passed".format(passed, len(output["checks"])))

    print()
    print("What this does not show")
    for line in LIMITATION_LINES:
        print("  - {}".format(line))


def main():
    parser = argparse.ArgumentParser(description="{}: {}".format(MODEL, TITLE))
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the report")
    arguments = parser.parse_args()
    output = run_model()
    if arguments.json:
        print(json.dumps(output, indent=2, allow_nan=False))
    else:
        print_report(output)
    return 0 if output["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
