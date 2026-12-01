#!/usr/bin/env python3
"""m12 - Thermal nuclear spins are not entangled; cold-prepared singlets can
stay entangled when warm.

Claim
-----
At body temperature the nuclear spins that MRI detects are polarized at parts
per million and, when uncoupled, sit in a product state with no entanglement.
A two-spin state that mixes a singlet with white noise is entangled only above
a threshold singlet fraction of 1/2.  Thermal preparation at body temperature
cannot reach the threshold, but hydrogen converted to its para (nuclear
singlet) form when cold is far above it, and stays there after warming for as
long as the para fraction is not converted back.

Model
-----
SI units throughout this model (hbar = 1 is not used): h = 6.62607015e-34 J s,
k_B = 1.380649e-23 J/K (exact SI values).  Temperatures in kelvin, fields in
tesla, frequencies in hertz.  One-spin basis order (up, down), where up is
m = +1/2; two-spin basis index = 2 * (index of spin 1) + (index of spin 2), so
the order is |uu>, |ud>, |du>, |dd>.  Every matrix is real.

(a) A spin-1/2 nucleus in a field B has Larmor frequency nu = (gamma/2 pi) B
    and Zeeman energy E = -m h nu.  In thermal equilibrium its polarization is
    P = p_up - p_down = tanh(h nu / (2 k_B T)).  Computed for 1H
    (42.577478 MHz/T), 31P (17.235 MHz/T) and 129Xe (11.777 MHz/T, magnitude;
    the sign of gamma only flips the sign of P) at T = 310 K in 50 uT, 3 T
    and 7 T.

(b) Two uncoupled 1H spins at 3 T and 310 K.  The thermal state is built
    directly from the four two-spin Boltzmann weights exp(-E/k_B T), with
    E = -(m1 + m2) h nu, and compared with the tensor product of the two
    one-spin thermal states.  Its partial transpose (Peres-Horodecki test) is
    checked to have no negative eigenvalue.

(c) Werner-type states rho(f) = f |S><S| + (1 - f) (1 - |S><S|) / 3, with the
    singlet |S> = (|ud> - |du>)/sqrt 2 and singlet fraction f = <S|rho|S>.
    Writing rho = a |S><S| + b 1 with a = (4f - 1)/3, b = (1 - f)/3, and using
    that the partial transpose of |S><S| has eigenvalues 1/2 (three times) and
    -1/2, the partial transpose has eigenvalues b + a/2 = (1 + 2f)/6 (three
    times) and b - a/2 = (1 - 2f)/2.  The smallest is (1 - 2f)/2 for f >= 1/4
    and (1 + 2f)/6 for f < 1/4 (there a < 0 and the order swaps; both are
    positive).  For two qubits a negative partial transpose is necessary and
    sufficient for entanglement, so rho(f) is entangled exactly when f > 1/2.
    In the other common form rho = eps |S><S| + (1 - eps) 1/4,
    f = (1 + 3 eps)/4 and the threshold is eps > 1/3 [Werner, Phys. Rev. A 40,
    4277 (1989); Braunstein et al., Phys. Rev. Lett. 83, 1054 (1999)].

(d) The nuclear spin state of an H2 molecule.  Even rotational levels J go
    with the nuclear singlet (para), odd J with the triplet (ortho), so in
    equilibrium
        Z_p = sum over even J of (2J + 1) exp(-J (J + 1) theta_rot / T)
        Z_o = 3 * sum over odd J of (2J + 1) exp(-J (J + 1) theta_rot / T)
        f_para(T) = Z_p / (Z_p + Z_o),
    summed to J = 30, with the rigid-rotor constant theta_rot = 87.6 K taken as
    an input.  The three triplet substates are equally populated (their Zeeman
    splitting is negligible next to k_B T), so the two-proton spin state is
    exactly the Werner state of (c) with f = f_para; it is entangled when
    f_para > 1/2.  The temperature where f_para = 1/2 is found by bisection and
    confirmed by a fixed-point iteration of Z_p = Z_o written as
    T = 2 theta_rot / ln(9 (1 + R_o) / (1 + R_p)), where R_p and R_o are the
    even J >= 2 and odd J >= 3 sums relative to the J = 0 and J = 1 terms.
    Without a catalyst the ortho-para conversion takes days or longer, so a
    para fraction set by cooling over a catalyst survives warming to room
    temperature.  That slow conversion is a known property of hydrogen, not
    something this model computes.
    Independent check: Jacobi's identity prod_{n>=1} (1 - q^n)^3 =
    sum_{J>=0} (-1)^J (2J + 1) q^(J (J + 1) / 2) with q = exp(-2 theta_rot / T)
    gives Z_p - Z_o/3 in closed product form at every temperature.

(e) The singlet fraction of two uncoupled spins in thermal equilibrium is
    <S|rho|S> = p_up p_down = (1 - P^2)/4, never above 1/4 at any field or
    temperature.  At 310 K and 3 T it is 1/4 - 2.4e-11, far below 1/2.

Context from the literature (not computed here).  Hour-long nuclear singlet
lifetimes in room-temperature liquids are measured for singlet order prepared
from thermal polarization; its singlet fraction differs from 1/4 by at most an
amount of order P (about 1e-5), so that singlet order is not entangled.
Equilibrium hydrogen is about 25% para at room temperature, about 51% at 77 K
and about 99.8% at 20 K.  This model shows the threshold and which
preparations exceed it; it does not show that long-lived singlet order is
entanglement.

Exact and approximate
---------------------
Exact: the polarization formula, the product structure of (b), the Werner
partial-transpose spectrum, the Jacobi identity.  Numerical: double-precision
rounding; eigenvalues by Jacobi rotations (rounding level); the rotational sums
truncated at J = 30 (the first omitted term is below 1e-35 of the sum even at
1000 K; checked against sums to J = 60); thresholds by bisection (100
halvings).  Approximate physics: the rigid-rotor levels with theta_rot = 87.6 K
overestimate the measured H2 level spacings by about 3%, so f_para near 77 K
(0.521 here) depends on the constant used; with the measured H2 level energies
(J = 1 at 118.5 cm^-1, about 170.5 K) the figure is 0.506, and the 20 K figure
is 0.998 rather than 0.9986.  Either way 77 K is only just above the threshold:
f_para = 1/2 at 79.99 K here and at about 77.8 K with the measured levels
(the measured-level figures are not computed by this script).

Limitations
-----------
Uncoupled spins only in (a), (b), (e); no relaxation, no ortho-para conversion
kinetics, no spin dynamics.  Whether the two identical protons inside one H2
molecule are usefully entangled is a separate question: the entanglement
becomes accessible once the pair is transferred to a molecule that breaks the
symmetry (as in parahydrogen-induced polarization).  Nothing here says such
pairs exist in brains.

Usage
-----
    python3 models/m12_spin_ensembles.py          text report
    python3 models/m12_spin_ensembles.py --json   one JSON object

Exit code 0 if every self-check passes, 1 otherwise.  Runs in well under a second.
"""

import argparse
import json
import math
import sys

MODEL = "m12"
TITLE = ("Thermal nuclear spins are not entangled; cold-prepared singlets can stay "
         "entangled when warm")
CLAIM = ("At body temperature the nuclear spins that MRI detects are polarized at parts per "
         "million and, when uncoupled, sit in a product state with no entanglement. A two-spin "
         "state that mixes a singlet with white noise is entangled only above a singlet "
         "fraction of 1/2. Thermal preparation at body temperature cannot reach that "
         "threshold, but hydrogen converted to its para (singlet) form when cold is far above "
         "it and stays there after warming, as long as the para fraction is not converted back.")
NOT_SHOWN_LINES = [
    "- That any such singlet pairs exist in brains, or that any biological process makes them.",
    "- That long-lived singlet order is entanglement: hour-long lifetimes in warm liquids are",
    "  for thermally prepared singlet order, with a singlet fraction within ~P of 1/4.",
    "- Relaxation or ortho-para conversion rates (measured values are cited in the write-up),",
    "  coupled spin systems, or the identical-particle question inside one H2 molecule.",
]

# ------------------------------------------------------------------ parameters

PLANCK = 6.62607015e-34        # h, J s (exact SI value)
BOLTZMANN = 1.380649e-23       # k_B, J/K (exact SI value)
GAMMA_OVER_2PI = [             # nucleus, gamma / 2 pi in Hz/T (magnitude)
    ("1H", 42.577478e6),
    ("31P", 17.235e6),
    ("129Xe", 11.777e6),
]
FIELDS = [("50 uT", 50e-6), ("3 T", 3.0), ("7 T", 7.0)]
BODY_TEMPERATURE = 310.0       # K
PAIR_NUCLEUS = "1H"            # the two-spin system of parts (b) and (e)
PAIR_FIELD = 3.0               # T

THETA_ROT = 87.6               # K, rigid-rotor rotational temperature of H2 (input)
J_MAX = 30                     # rotational sums run over J = 0 .. J_MAX
J_MAX_CHECK = 60               # a longer sum, to show the truncation does not matter
PARA_TEMPERATURES = [20.0, 50.0, 77.0, 150.0, 300.0]
HIGH_TEMPERATURE = 1000.0
PARA_SERIES_TEMPERATURES = [10.0 + 5.0 * i for i in range(79)]     # 10 K .. 400 K
JACOBI_PRODUCT_TERMS = 4000
FIXED_POINT_ITERATIONS = 60    # second method for the f_para = 1/2 temperature

F_GRID = [i / 100.0 for i in range(101)]
EPS_GRID = [i / 20.0 for i in range(21)]
BISECTION_STEPS = 100
JACOBI_MAX_SWEEPS = 30

TOLERANCE = 1e-12              # matrices, closed forms, eigenvalue formula
PRODUCT_TOLERANCE = 1e-15      # (b) product-state equality, (e) (1 - P^2)/4
THRESHOLD_TOLERANCE = 1e-9     # thresholds found by bisection
SUM_TOLERANCE = 1e-13          # Jacobi identity: absolute, the alternating sum cancels


# ------------------------------------------------------------- small matrices
# math.fsum is correctly rounded, so the sums below do not depend on the Python version.

def matmul(a, b):
    return [[math.fsum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def kron(a, b):
    """Tensor product a x b: row index = (row of a) * len(b) + (row of b)."""
    return [[a_entry * b_entry for a_entry in a_row for b_entry in b_row]
            for a_row in a for b_row in b]


def identity(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def combine(x, a, y, b):
    """x a + y b for matrices a, b and numbers x, y."""
    return [[x * a[i][j] + y * b[i][j] for j in range(len(a))] for i in range(len(a))]


def max_difference(a, b):
    return max(abs(a[i][j] - b[i][j]) for i in range(len(a)) for j in range(len(a)))


def expectation(vector, matrix):
    """<v|M|v> for a real vector v."""
    n = len(vector)
    return math.fsum(vector[i] * matrix[i][j] * vector[j] for i in range(n) for j in range(n))


def symmetric_eigenvalues(matrix):
    """Eigenvalues of a real symmetric matrix by cyclic Jacobi rotations, ascending."""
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


def partial_transpose(rho):
    """Transpose the second spin only: <i j| rho^T2 |k m> = <i m| rho |k j>."""
    out = [[0.0] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for m in range(2):
                    out[2 * i + j][2 * k + m] = rho[2 * i + m][2 * k + j]
    return out


def min_partial_transpose_eigenvalue(rho):
    """Negative exactly when the two-spin state is entangled (Peres-Horodecki)."""
    return symmetric_eigenvalues(partial_transpose(rho))[0]


def bisect_threshold(is_entangled, low, high):
    """Point in (low, high) where is_entangled switches from False (at low) to True."""
    for _ in range(BISECTION_STEPS):
        middle = 0.5 * (low + high)
        if is_entangled(middle):
            high = middle
        else:
            low = middle
    return 0.5 * (low + high)


# ----------------------------------------------------------- spin-1/2 physics

def larmor_frequency(gamma_over_2pi, field):
    """nu = (gamma / 2 pi) B, in Hz."""
    return gamma_over_2pi * field


def zeeman_ratio(frequency, temperature):
    """x = h nu / (k_B T): Zeeman splitting over thermal energy."""
    return PLANCK * frequency / (BOLTZMANN * temperature)


def polarization(frequency, temperature):
    """P = tanh(h nu / (2 k_B T))."""
    return math.tanh(0.5 * zeeman_ratio(frequency, temperature))


def one_spin_thermal_state(frequency, temperature):
    """diag(p_up, p_down) with p_up/down = (1 +- P)/2; basis order (up, down)."""
    p = polarization(frequency, temperature)
    return [[0.5 * (1.0 + p), 0.0], [0.0, 0.5 * (1.0 - p)]]


def two_spin_boltzmann_state(frequency, temperature):
    """exp(-H / k_B T) / Z for two uncoupled spins, E = -(m1 + m2) h nu, built directly."""
    x = zeeman_ratio(frequency, temperature)
    weights = [math.exp(x), 1.0, 1.0, math.exp(-x)]        # |uu>, |ud>, |du>, |dd>
    total = math.fsum(weights)
    return [[weights[i] / total if i == j else 0.0 for j in range(4)] for i in range(4)]


def singlet_vector():
    """(|ud> - |du>)/sqrt 2 in the basis |uu>, |ud>, |du>, |dd>."""
    r = 1.0 / math.sqrt(2.0)
    return [0.0, r, -r, 0.0]


def heisenberg_operator():
    """sigma_1 . sigma_2 = XX + YY + ZZ; YY is real: (i)(i) = -1 on |uu>,|dd>."""
    x = [[0.0, 1.0], [1.0, 0.0]]
    z = [[1.0, 0.0], [0.0, -1.0]]
    yy = [[0.0, 0.0, 0.0, -1.0], [0.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [-1.0, 0.0, 0.0, 0.0]]
    return combine(1.0, combine(1.0, kron(x, x), 1.0, kron(z, z)), 1.0, yy)


def singlet_projector():
    s = singlet_vector()
    return [[s[i] * s[j] for j in range(4)] for i in range(4)]


def werner_state(f):
    """f |S><S| + (1 - f) (1 - |S><S|) / 3."""
    projector = singlet_projector()
    triplet_mix = combine(1.0 / 3.0, identity(4), -1.0 / 3.0, projector)
    return combine(f, projector, 1.0 - f, triplet_mix)


def werner_min_pt_formula(f):
    """Smallest partial-transpose eigenvalue of rho(f): min((1 - 2f)/2, (1 + 2f)/6)."""
    return min((1.0 - 2.0 * f) / 2.0, (1.0 + 2.0 * f) / 6.0)


def werner_state_eps(eps):
    """eps |S><S| + (1 - eps) 1/4."""
    return combine(eps, singlet_projector(), 0.25 * (1.0 - eps), identity(4))


# ------------------------------------------------------------- hydrogen rotor

def rotor_weight(j, temperature):
    return (2 * j + 1) * math.exp(-j * (j + 1) * THETA_ROT / temperature)


def para_ortho_sums(temperature, j_max=J_MAX):
    """Z_p (even J, nuclear singlet) and Z_o (odd J, nuclear triplet, weight 3)."""
    z_para = math.fsum(rotor_weight(j, temperature) for j in range(0, j_max + 1, 2))
    z_ortho = 3.0 * math.fsum(rotor_weight(j, temperature) for j in range(1, j_max + 1, 2))
    return z_para, z_ortho


def para_fraction(temperature, j_max=J_MAX):
    z_para, z_ortho = para_ortho_sums(temperature, j_max)
    return z_para / (z_para + z_ortho)


def jacobi_product(temperature):
    """prod_{n>=1} (1 - q^n)^3 with q = exp(-2 theta_rot / T); equals Z_p - Z_o / 3."""
    q = math.exp(-2.0 * THETA_ROT / temperature)
    product = 1.0
    for n in range(1, JACOBI_PRODUCT_TERMS + 1):
        product *= (1.0 - q ** n) ** 3
    return product


def half_temperature_fixed_point(start, iterations=FIXED_POINT_ITERATIONS):
    """T where Z_p = Z_o, by iterating T = 2 theta / ln(9 (1 + R_o) / (1 + R_p)).

    Z_p = 1 + R_p and Z_o = 9 exp(-2 theta / T) (1 + R_o), with
    R_p = sum over even J >= 2 of (2J + 1) exp(-J (J + 1) theta / T) and
    R_o = sum over odd J >= 3 of (2J + 1)/3 exp(-(J (J + 1) - 2) theta / T).
    R_p and R_o are below 1e-2 near 80 K, so the map contracts quickly.
    """
    t = start
    for _ in range(iterations):
        r_para = math.fsum(rotor_weight(j, t) for j in range(2, J_MAX + 1, 2))
        r_ortho = math.fsum((2 * j + 1) / 3.0 * math.exp(-(j * (j + 1) - 2) * THETA_ROT / t)
                            for j in range(3, J_MAX + 1, 2))
        t = 2.0 * THETA_ROT / math.log(9.0 * (1.0 + r_ortho) / (1.0 + r_para))
    return t


def two_level_para_fraction(temperature):
    """Low-temperature form keeping only J = 0 and J = 1: 1 / (1 + 9 exp(-2 theta_rot / T))."""
    return 1.0 / (1.0 + 9.0 * math.exp(-2.0 * THETA_ROT / temperature))


# ---------------------------------------------------------------------- checks

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def check_value(name, computed, expected, tolerance, fmt="%.12g"):
    difference = abs(computed - expected)
    detail = ("computed " + fmt + ", expected " + fmt + ", |difference| = %.3e (tolerance %.0e)") % (
        computed, expected, difference, tolerance)
    return make_check(name, difference <= tolerance, detail)


def check_max_difference(name, computed, expected, tolerance):
    worst = max(abs(c - e) for c, e in zip(computed, expected))
    detail = "max |computed - expected| = %.3e over %d values (tolerance %.0e)" % (
        worst, len(computed), tolerance)
    return make_check(name, len(computed) == len(expected) and worst <= tolerance, detail)


def check_range(name, computed, low, high):
    detail = "computed %.6f, expected in [%g, %g]" % (computed, low, high)
    return make_check(name, low <= computed <= high, detail)


# -------------------------------------------------- part (a): polarizations

def key_for(nucleus, field_label):
    return "%s_%s" % (nucleus, field_label.replace(" ", ""))


def part_a():
    rows = []
    for nucleus, gamma in GAMMA_OVER_2PI:
        for field_label, field in FIELDS:
            nu = larmor_frequency(gamma, field)
            rows.append({"nucleus": nucleus, "field": field_label, "nu_hz": nu,
                         "x": zeeman_ratio(nu, BODY_TEMPERATURE),
                         "P": polarization(nu, BODY_TEMPERATURE)})
    proton = [r for r in rows if r["nucleus"] == "1H" and r["field"] == "3 T"][0]
    # Second form of P: the Taylor series tanh(x/2) = x/2 - x^3/24 + x^5/240 - ...,
    # whose next term (17 x^7 / 40320) is below 1e-30 relative for every x here.
    series_p = [r["x"] / 2.0 - r["x"] ** 3 / 24.0 + r["x"] ** 5 / 240.0 for r in rows]
    relative = max(abs(r["P"] / s - 1.0) for r, s in zip(rows, series_p))
    largest_row = max(rows, key=lambda r: r["P"])
    largest = largest_row["P"]

    checks = [
        check_value("(a) 1H Larmor frequency at 3 T is 127.73 MHz (to +-0.005 MHz)",
                    proton["nu_hz"] / 1e6, 127.73, 0.005, "%.6f"),
        check_value("(a) 1H polarization at 3 T, 310 K is 9.89e-6 to three significant figures",
                    proton["P"], 9.89e-6, 0.005e-6, "%.6e"),
        make_check("(a) tanh(x/2) agrees with its Taylor series x/2 - x^3/24 + x^5/240, all cases",
                   relative <= TOLERANCE,
                   "max relative difference %.3e over %d cases (tolerance %.0e)"
                   % (relative, len(rows), TOLERANCE)),
        make_check("(a) P < 1e-4 for every nucleus and field at 310 K", largest < 1e-4,
                   "largest P = %.4e (%s at %s); expected < 1e-4"
                   % (largest, largest_row["nucleus"], largest_row["field"])),
    ]
    results = {"polarization_" + key_for(r["nucleus"], r["field"]): r["P"] for r in rows}
    results.update({"zeeman_ratio_" + key_for(r["nucleus"], r["field"]): r["x"] for r in rows})
    results["larmor_MHz_1H_3T"] = proton["nu_hz"] / 1e6
    return rows, results, checks


# ---------------------------------------- part (b): two thermal spins at 3 T

def pair_frequency():
    return larmor_frequency(dict(GAMMA_OVER_2PI)[PAIR_NUCLEUS], PAIR_FIELD)


def part_b():
    nu = pair_frequency()
    direct = two_spin_boltzmann_state(nu, BODY_TEMPERATURE)
    one = one_spin_thermal_state(nu, BODY_TEMPERATURE)
    product = kron(one, one)
    difference = max_difference(direct, product)
    pt_eigenvalues = symmetric_eigenvalues(partial_transpose(direct))
    p = polarization(nu, BODY_TEMPERATURE)
    # For a diagonal state the partial transpose is the state itself, so its eigenvalues
    # are the populations; the smallest is p_down^2 = (1 - P)^2 / 4.
    smallest_expected = 0.25 * (1.0 - p) ** 2

    checks = [
        make_check("(b) Boltzmann state of two uncoupled spins equals rho_1 x rho_1",
                   difference <= PRODUCT_TOLERANCE,
                   "max |entry difference| = %.3e (tolerance %.0e)"
                   % (difference, PRODUCT_TOLERANCE)),
        make_check("(b) partial transpose has no negative eigenvalue (separable)",
                   pt_eigenvalues[0] > 0.0,
                   "eigenvalues %s; expected all > 0" % ", ".join("%.12f" % e for e in pt_eigenvalues)),
        check_value("(b) smallest partial-transpose eigenvalue equals (1 - P)^2 / 4",
                    pt_eigenvalues[0], smallest_expected, TOLERANCE, "%.15f"),
    ]
    results = {"pair_product_state_max_difference": difference,
               "pair_min_partial_transpose_eigenvalue": pt_eigenvalues[0]}
    return direct, pt_eigenvalues, results, checks


# ----------------------------------------------- part (c): Werner threshold

def part_c():
    numeric = [min_partial_transpose_eigenvalue(werner_state(f)) for f in F_GRID]
    formula = [werner_min_pt_formula(f) for f in F_GRID]
    singlet = singlet_vector()
    fractions = [expectation(singlet, werner_state(f)) for f in F_GRID]
    threshold_f = bisect_threshold(
        lambda f: min_partial_transpose_eigenvalue(werner_state(f)) < 0.0, 0.0, 1.0)
    threshold_eps = bisect_threshold(
        lambda e: min_partial_transpose_eigenvalue(werner_state_eps(e)) < 0.0, 0.0, 1.0)
    mapping = max(max_difference(werner_state_eps(e), werner_state((1.0 + 3.0 * e) / 4.0))
                  for e in EPS_GRID)
    eps_fractions = [expectation(singlet, werner_state_eps(e)) for e in EPS_GRID]

    # Total spin 0 identifies the singlet: <S|sigma_1 . sigma_2|S> = -3 (triplets give +1).
    spin_value = expectation(singlet, heisenberg_operator())

    checks = [
        check_value("(c) |S> is the total-spin-0 state: <S|sigma_1 . sigma_2|S> = -3", spin_value,
                    -3.0, TOLERANCE, "%.15f"),
        check_max_difference("(c) <S|rho(f)|S> equals f on the grid", fractions, F_GRID,
                             TOLERANCE),
        check_max_difference("(c) smallest PT eigenvalue equals (1 - 2f)/2 for f >= 1/4, (1 + 2f)/6 below",
                             numeric, formula, TOLERANCE),
        check_value("(c) entanglement threshold by bisection is f = 1/2", threshold_f, 0.5,
                    THRESHOLD_TOLERANCE, "%.15f"),
        make_check("(c) eps |S><S| + (1 - eps) 1/4 equals rho(f) at f = (1 + 3 eps)/4",
                   mapping <= TOLERANCE,
                   "max |entry difference| = %.3e over %d eps values (tolerance %.0e)"
                   % (mapping, len(EPS_GRID), TOLERANCE)),
        check_max_difference("(c) <S|rho_eps|S> equals (1 + 3 eps)/4", eps_fractions,
                             [(1.0 + 3.0 * e) / 4.0 for e in EPS_GRID], TOLERANCE),
        check_value("(c) threshold in the eps form by bisection is eps = 1/3", threshold_eps,
                    1.0 / 3.0, THRESHOLD_TOLERANCE, "%.15f"),
    ]
    results = {"werner_threshold_f": threshold_f, "werner_threshold_eps": threshold_eps,
               "werner_min_pt_eigenvalue_at_f_1": numeric[-1]}
    series = {"werner_f": F_GRID, "werner_min_pt_eigenvalue": numeric,
              "werner_min_pt_eigenvalue_formula": formula}
    return results, series, checks


# --------------------------------------------- part (d): para-hydrogen

def part_d():
    rows = []
    for t in PARA_TEMPERATURES:
        z_para, z_ortho = para_ortho_sums(t)
        f = z_para / (z_para + z_ortho)
        rows.append({"T": t, "Z_p": z_para, "Z_o": z_ortho, "f": f,
                     "min_pt": min_partial_transpose_eigenvalue(werner_state(f))})
    by_t = {row["T"]: row["f"] for row in rows}
    series_f = [para_fraction(t) for t in PARA_SERIES_TEMPERATURES]
    decreasing = all(b < a for a, b in zip(series_f, series_f[1:]))
    high = para_fraction(HIGH_TEMPERATURE)
    # f_para decreases with T, so it is above 1/2 (entangled) below the crossing.
    t_half = bisect_threshold(lambda t: para_fraction(t) < 0.5, 20.0, 300.0)
    f_at_half = para_fraction(t_half)
    # Start the second method from the two-level estimate 2 theta / ln 9, not from t_half.
    t_half_fixed_point = half_temperature_fixed_point(2.0 * THETA_ROT / math.log(9.0))

    check_temperatures = PARA_TEMPERATURES + [HIGH_TEMPERATURE]
    series_difference = []
    product_value = []
    for t in check_temperatures:
        z_para, z_ortho = para_ortho_sums(t)
        series_difference.append(z_para - z_ortho / 3.0)
        product_value.append(jacobi_product(t))
    truncation = max(abs(para_fraction(t) - para_fraction(t, J_MAX_CHECK))
                     for t in check_temperatures)
    low_t = PARA_TEMPERATURES[0]
    first_neglected = 5.0 * math.exp(-6.0 * THETA_ROT / low_t)     # the J = 2 term

    checks = [
        check_max_difference("(d) Jacobi identity: Z_p - Z_o/3 equals prod (1 - q^n)^3, "
                             "q = exp(-2 theta/T)", series_difference, product_value,
                             SUM_TOLERANCE),
        check_value("(d) at %g K f_para equals 1/(1 + 9 exp(-2 theta/T)) within the J = 2 term"
                    % low_t, by_t[low_t], two_level_para_fraction(low_t), first_neglected,
                    "%.12f"),
        make_check("(d) sums to J = %d equal sums to J = %d" % (J_MAX, J_MAX_CHECK),
                   truncation <= TOLERANCE,
                   "max |difference| = %.3e over %d temperatures (tolerance %.0e)"
                   % (truncation, len(check_temperatures), TOLERANCE)),
        check_range("(d) f_para above 0.99 at 20 K", by_t[20.0], 0.99, 1.0),
        check_range("(d) f_para between 0.48 and 0.54 at 77 K", by_t[77.0], 0.48, 0.54),
        check_value("(d) f_para within 0.005 of 1/4 at 300 K", by_t[300.0], 0.25, 0.005, "%.6f"),
        make_check("(d) f_para decreases monotonically with T",
                   decreasing, "strictly decreasing over %d temperatures from %g K to %g K: %s"
                   % (len(series_f), PARA_SERIES_TEMPERATURES[0], PARA_SERIES_TEMPERATURES[-1],
                      decreasing)),
        check_value("(d) high-temperature limit: f_para within 1e-3 of 1/4 at %g K"
                    % HIGH_TEMPERATURE, high, 0.25, 1e-3, "%.9f"),
        check_value("(d) f_para at the bisected temperature equals 1/2", f_at_half, 0.5,
                    THRESHOLD_TOLERANCE, "%.15f"),
        check_value("(d) bisected f_para = 1/2 temperature equals the fixed point of "
                    "T = 2 theta / ln(9 (1 + R_o)/(1 + R_p))", t_half, t_half_fixed_point,
                    THRESHOLD_TOLERANCE * t_half, "%.12f"),
        make_check("(d) entangled (negative partial transpose) exactly at the tabulated T below "
                   "T_half", all((row["min_pt"] < 0.0) == (row["T"] < t_half) for row in rows),
                   "T_half = %.4f K; smallest PT eigenvalues %s"
                   % (t_half, ", ".join("%.4f" % row["min_pt"] for row in rows))),
    ]
    results = {"para_fraction_%gK" % row["T"]: row["f"] for row in rows}
    results["para_fraction_%gK" % HIGH_TEMPERATURE] = high
    results["para_half_temperature_K"] = t_half
    results["para_entangled_temperatures_K"] = [row["T"] for row in rows if row["min_pt"] < 0.0]
    series = {"para_T": PARA_SERIES_TEMPERATURES, "para_fraction": series_f}
    return rows, t_half, results, series, checks


# --------------------------------------- part (e): thermal singlet fraction

def part_e(direct_state):
    nu = pair_frequency()
    p = polarization(nu, BODY_TEMPERATURE)
    f = expectation(singlet_vector(), direct_state)
    all_cases = []
    for _, gamma in GAMMA_OVER_2PI:
        for _, field in FIELDS:
            n = larmor_frequency(gamma, field)
            all_cases.append((expectation(singlet_vector(),
                                          two_spin_boltzmann_state(n, BODY_TEMPERATURE)),
                              0.25 * (1.0 - polarization(n, BODY_TEMPERATURE) ** 2)))
    checks = [
        make_check("(e) thermal singlet fraction at 310 K, 3 T: |f - 1/4| < 1e-8",
                   abs(f - 0.25) < 1e-8, "f = %.15f, |f - 1/4| = %.3e" % (f, abs(f - 0.25))),
        check_max_difference("(e) <S|rho_thermal|S> equals (1 - P^2)/4 for every nucleus and field",
                             [c for c, _ in all_cases], [e for _, e in all_cases],
                             PRODUCT_TOLERANCE),
    ]
    results = {"thermal_singlet_fraction_1H_3T_310K": f,
               "thermal_singlet_deficit_from_quarter": 0.25 - f,
               "thermal_singlet_deficit_formula_P2_over_4": p * p / 4.0,
               "thermal_gap_to_threshold": 0.5 - f}
    return results, checks


# ----------------------------------------------------------------------- build

def build():
    polarization_rows, results, checks = part_a()
    direct_state, pt_eigenvalues, b_results, b_checks = part_b()
    c_results, series, c_checks = part_c()
    para_rows, t_half, d_results, d_series, d_checks = part_d()
    e_results, e_checks = part_e(direct_state)
    for part_results in (b_results, c_results, d_results, e_results):
        results.update(part_results)
    series.update(d_series)
    series["polarization_table"] = polarization_rows
    series["para_table"] = para_rows
    checks += b_checks + c_checks + d_checks + e_checks
    params = {
        "units": "SI; temperatures in K, fields in T, frequencies in Hz",
        "planck_J_s": PLANCK,
        "boltzmann_J_per_K": BOLTZMANN,
        "gamma_over_2pi_Hz_per_T": dict(GAMMA_OVER_2PI),
        "fields_T": dict(FIELDS),
        "body_temperature_K": BODY_TEMPERATURE,
        "pair_nucleus": PAIR_NUCLEUS,
        "pair_field_T": PAIR_FIELD,
        "theta_rot_K": THETA_ROT,
        "j_max": J_MAX,
        "j_max_check": J_MAX_CHECK,
        "para_temperatures_K": PARA_TEMPERATURES,
        "high_temperature_K": HIGH_TEMPERATURE,
        "bisection_steps": BISECTION_STEPS,
        "tolerance": TOLERANCE,
        "product_tolerance": PRODUCT_TOLERANCE,
        "threshold_tolerance": THRESHOLD_TOLERANCE,
        "sum_tolerance": SUM_TOLERANCE,
    }
    return {"model": MODEL, "title": TITLE, "claim": CLAIM, "params": params,
            "results": results, "series": series, "checks": checks,
            "all_passed": all(check["passed"] for check in checks)}


# ---------------------------------------------------------------------- report

def wrap(text, width):
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = word if not line else line + " " + word
    return lines + [line]


def table(header, rows):
    widths = [max(len(cell) for cell in column) for column in zip(header, *rows)]
    return ["  " + "  ".join(cell.rjust(width) for cell, width in zip(row, widths))
            for row in [header] + rows]


def report(output):
    results, series = output["results"], output["series"]
    lines = [MODEL + "  " + TITLE, ""]
    lines += wrap(CLAIM, 88) + [""]

    lines += ["Parameters",
              "  units                 SI: h = %.8e J s, k_B = %.6e J/K" % (PLANCK, BOLTZMANN),
              "  gamma / 2 pi          " + ", ".join("%s %.6g MHz/T" % (n, g / 1e6)
                                                    for n, g in GAMMA_OVER_2PI)
              + " (129Xe: magnitude)",
              "  fields                " + ", ".join(label for label, _ in FIELDS),
              "  temperature           %g K (body)" % BODY_TEMPERATURE,
              "  two-spin system       two uncoupled %s at %g T" % (PAIR_NUCLEUS, PAIR_FIELD),
              "  theta_rot of H2       %g K (rigid-rotor input; sums to J = %d)"
              % (THETA_ROT, J_MAX),
              "  numerics              %d bisection steps, Jacobi eigenvalues" % BISECTION_STEPS,
              ""]

    lines.append("(a) Thermal polarization P = tanh(h nu / 2 k_B T) at %g K" % BODY_TEMPERATURE)
    lines += table(["nucleus", "field", "nu (MHz)", "h nu / k_B T", "P"],
                   [[r["nucleus"], r["field"], "%.6f" % (r["nu_hz"] / 1e6), "%.4e" % r["x"],
                     "%.4e" % r["P"]] for r in series["polarization_table"]])
    lines.append("")

    lines.append("(b) Two uncoupled 1H spins, %g T, %g K: a product state"
                 % (PAIR_FIELD, BODY_TEMPERATURE))
    lines.append("  max |Boltzmann state - rho_1 x rho_1| = %.3e"
                 % results["pair_product_state_max_difference"])
    lines.append("  smallest partial-transpose eigenvalue  = %.12f  (> 0: not entangled)"
                 % results["pair_min_partial_transpose_eigenvalue"])
    lines.append("")

    lines.append("(c) Werner states rho(f) = f |S><S| + (1 - f)(1 - |S><S|)/3")
    picks = [0, 25, 40, 50, 60, 75, 100]
    lines += table(["f", "eps = (4f - 1)/3", "min eig PT (numeric)", "formula", "entangled"],
                   [["%.2f" % series["werner_f"][i],
                     "%.4f" % ((4.0 * series["werner_f"][i] - 1.0) / 3.0),
                     "%.12f" % series["werner_min_pt_eigenvalue"][i],
                     "%.12f" % series["werner_min_pt_eigenvalue_formula"][i],
                     "yes" if series["werner_min_pt_eigenvalue"][i] < 0.0 else "no"]
                    for i in picks])
    lines.append("  formula: (1 - 2f)/2 for f >= 1/4; (1 + 2f)/6 for f < 1/4 (both positive there).")
    lines.append("  Threshold by bisection: f = %.15f, eps = %.15f"
                 % (results["werner_threshold_f"], results["werner_threshold_eps"]))
    lines.append("")

    lines.append("(d) Equilibrium para fraction of H2 (theta_rot = %g K)" % THETA_ROT)
    lines += table(["T (K)", "Z_p", "Z_o", "f_para", "min eig PT", "above f = 1/2"],
                   [["%g" % r["T"], "%.6f" % r["Z_p"], "%.6e" % r["Z_o"], "%.6f" % r["f"],
                     "%.6f" % r["min_pt"], "yes" if r["min_pt"] < 0.0 else "no"]
                    for r in series["para_table"]])
    lines.append("  f_para = 1/2 at T = %.4f K (bisection); f_para(%g K) = %.9f"
                 % (results["para_half_temperature_K"], HIGH_TEMPERATURE,
                    results["para_fraction_%gK" % HIGH_TEMPERATURE]))
    lines.append("  Para fraction set over a catalyst when cold persists after warming because")
    lines.append("  uncatalysed ortho-para conversion is slow (not modelled).  At 77 K the")
    lines.append("  figure depends on theta_rot; measured H2 levels give about 0.506, and put")
    lines.append("  f_para = 1/2 near 77.8 K (not computed here), so 77 K is only just entangled.")
    lines.append("")

    lines.append("(e) Singlet fraction of two thermal 1H spins at %g K, %g T"
                 % (BODY_TEMPERATURE, PAIR_FIELD))
    lines.append("  f = <S|rho|S> = %.15f;  1/4 - f = %.3e  (P^2/4 = %.3e)"
                 % (results["thermal_singlet_fraction_1H_3T_310K"],
                    results["thermal_singlet_deficit_from_quarter"],
                    results["thermal_singlet_deficit_formula_P2_over_4"]))
    lines.append("  Gap to the threshold f = 1/2: %.6f.  For uncoupled spins f = (1 - P^2)/4 <= 1/4"
                 % results["thermal_gap_to_threshold"])
    lines.append("  at any field and temperature.")
    lines.append("")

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
