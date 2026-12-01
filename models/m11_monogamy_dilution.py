#!/usr/bin/env python3
"""m11 - Everything entangled, no two things entangled with each other.

Claim
-----
Entanglement is monogamous.  When many subsystems have interacted, each one is
strongly entangled with the rest taken together, yet almost no pair shares any
entanglement of its own.  Interaction first creates pairwise entanglement and
then dilutes it into the whole.

Model
-----
N qubits in a pure state |psi> = sum_k psi_k |k>.  Qubit 0 is the leftmost
label in a ket, so it is the most significant bit of the basis index k.  Two-
qubit basis order |00>, |01>, |10>, |11> (index = 2 * first + second).
Natural units, hbar = 1; entropies in nats.  There is no Hamiltonian: the
dynamics in (c) is a sequence of two-qubit unitary gates.

(a) Three qubits, exact values.
    GHZ = (|000> + |111>)/sqrt 2 and W = (|001> + |010> + |100>)/sqrt 3.
    For each pair, the concurrence from the X-state formula (indices from 1)
        C = 2 max(0, |rho_14| - sqrt(rho_22 rho_33), |rho_23| - sqrt(rho_11 rho_44)).
    One-versus-rest tangle of qubit A: tau_A = 4 det rho_A (= 1 for a qubit
    maximally entangled with the rest, 0 for a product).  Residual tangle
        tau_res = 4 det rho_A - C_AB^2 - C_AC^2.
    Expected: GHZ  C_AB = C_AC = 0, 4 det rho_A = 1,   tau_res = 1;
              W    C_AB = C_AC = 2/3, 4 det rho_A = 8/9, tau_res = 0.
    The Coffman-Kundu-Wootters (CKW) monogamy inequality
        C_AB^2 + C_AC^2 <= 4 det rho_A
    is verified on 200 random three-qubit pure states with the full Wootters
    concurrence, C = max(0, l1 - l2 - l3 - l4), where l1 >= ... >= l4 are the
    eigenvalues of sqrt(sqrt(rho) rho~ sqrt(rho)) and
    rho~ = (Y x Y) rho* (Y x Y).  As an independent second method, the residual
    tangle must equal the three-tangle tau_ABC = 4 |d1 - 2 d2 + 4 d3| (Cayley's
    hyperdeterminant of the amplitudes), which is the same whichever qubit is
    taken as A [V. Coffman, J. Kundu, W. K. Wootters, PRA 61, 052306 (2000)].

(b) Random pure states of N qubits: psi_k = (x_k + i y_k), x, y independent
    standard Gaussians, then normalised (this is the unitarily invariant, "Haar"
    measure on pure states).  20 samples for each N in {3, 4, 5, 6, 8, 10}.
    For every qubit, the entanglement entropy with the rest, from the 2 x 2
    reduced matrix [[a, b], [b*, 1 - a]]:
        lambda_+- = (1 +- sqrt((2a - 1)^2 + 4 |b|^2)) / 2,
        S = -lambda_+ ln lambda_+ - lambda_- ln lambda_-.
    For every pair, the smallest eigenvalue of the partial transpose of the
    4 x 4 reduced state; a two-qubit state is entangled exactly when it is
    negative (Peres-Horodecki).  Compared with Page's exact mean entropy
        S_Page = sum_{k = d_B + 1}^{d_A d_B} 1/k - (d_A - 1) / (2 d_B),
    d_A = 2, d_B = 2^(N - 1) [D. N. Page, PRL 71, 1291 (1993)].  Page's formula
    is itself checked against a direct integral over the eigenvalue density of
    a random qubit reduced state, P(lambda) ~ (2 lambda - 1)^2
    (lambda (1 - lambda))^(d_B - 2), by Simpson's rule.  For large d_B the
    exact value is ln 2 - 3 / (4 d_B) = ln 2 - 3 / 2^(N + 1); Page's familiar
    short form ln d_A - d_A / (2 d_B) = ln 2 - 1 / 2^(N - 1) assumes d_A >> 1
    and overstates the deficit for a single qubit by a third.

(c) Dilution in time: N = 8 qubits start in |00000000>.  Each layer applies
    independent random two-qubit unitaries in a brick-wall pattern with open
    ends: odd layers on (0,1) (2,3) (4,5) (6,7), even layers on (1,2) (3,4)
    (5,6).  Each gate is Haar random on U(4): Gram-Schmidt on the columns of a
    4 x 4 complex Gaussian matrix (Gram-Schmidt makes the diagonal of R real
    and positive, which is the phase fix that makes Q exactly Haar).  12
    layers.  After each layer: mean single-qubit entropy, number of the 28
    pairs whose partial transpose has a negative eigenvalue, and the largest
    pairwise negativity.

Numerics
--------
Eigenvalues by cyclic Jacobi rotations of real symmetric matrices.  A complex
Hermitian matrix H = A + iB (A symmetric, B antisymmetric) is handled through
its real 8 x 8 embedding [[A, -B], [B, A]], which has each eigenvalue of H
twice.  The solver is tested on the partial transpose of a Bell state
(eigenvalues 1/2, 1/2, 1/2, -1/2) and, with complex entries, on Werner states
rotated by random local unitaries (eigenvalues (1 + p)/4 three times and
(1 - 3p)/4; concurrence max(0, (3p - 1)/2)).

A pair is counted as entangled when the smallest partial-transpose eigenvalue
is below -1e-10.  Rounding errors are about 1e-16, so the margin only stops
rounding from making a separable pair look entangled; the report prints the
eigenvalue closest to zero to show that no pair comes near the threshold.

The Wootters l_i are computed as the singular values of
T = sqrt(rho) (Y x Y) sqrt(rho)*, whose squares are the eigenvalues of
sqrt(rho) rho~ sqrt(rho).  Two details keep this exact to rounding also for
rank-deficient states (a pure state; any pair of a pure three-qubit state has
rank 2), where some l_i are exactly zero.  (1) The singular values are read
off as the eigenvalues +-s_i of [[0, T], [T^dagger, 0]], not as square roots
of the eigenvalues of T T^dagger, which would turn rounding of 1e-16 into an
error of 1e-8 in the zero l_i.  (2) sqrt(rho) is read back from the real
embedding by averaging its two copies of A and B, because the two copies of a
zero eigenvalue can round to +-1e-16 and their square roots then differ by
1e-8.  The concurrence itself is not sensitive near rank-deficient states: it
moves by O(eps) when rho does, and with both details the residual tangle
matches the hyperdeterminant to about 1e-14.

Exact and approximate
---------------------
Exact (to rounding, about 1e-14): parts (a), the eigenvalues, the Wootters
concurrences, the three-tangle, Page's formula, every state and every gate.
Approximate: Monte Carlo averages over 20 random samples in (b) (the report
gives the standard error over samples), and the Simpson integral of the
eigenvalue density (2000 panels, error about 1e-11).  Which pairs are entangled
in (b) and (c) depends on the samples drawn; the seed is fixed.  Outside this
script, seeds 1 to 20 were all tried: every one gave zero entangled pairs for
N = 8 and N = 10 in (b) and after layer 12 in (c), and a final entropy between
0.669 and 0.685; in (c) a stray entangled pair sometimes reappears as late as
layer 11 before vanishing.

Limitations
-----------
Qubits only, and pure global states only.  Random states and random circuits
stand in for "many subsystems that have interacted"; they say nothing about
the actual state of the universe or of any physical system.  Pairwise
entanglement is detected with the partial-transpose test, which is exact for
two qubits but is not a measure of how useful the global entanglement is.

Usage
-----
    python3 models/m11_monogamy_dilution.py          text report
    python3 models/m11_monogamy_dilution.py --json   one JSON object

Exit code 0 if every self-check passes, 1 otherwise.  Runs in a few seconds.
"""

import argparse
import json
import math
import random
import sys

MODEL = "m11"
TITLE = "Everything entangled, no two things entangled with each other"
CLAIM = ("Entanglement is monogamous. When many subsystems have interacted, each one is "
         "strongly entangled with the rest taken together, yet almost no pair shares any "
         "entanglement of its own. Interaction first creates pairwise entanglement and then "
         "dilutes it into the whole.")
NOT_SHOWN_LINES = [
    "- Anything about the actual state of the universe or of any physical system: random",
    "  states and random circuits are stand-ins for 'many subsystems that have interacted'.",
    "- Continuous-variable systems (modes, fields); only qubits and pure global states here.",
    "- That global entanglement is useless: it is not, but it is not available pair by pair.",
]

# ------------------------------------------------------------------ parameters

SEED = 11                         # every random number below comes from this seed
RANDOM_QUBIT_COUNTS = [3, 4, 5, 6, 8, 10]
SAMPLES_PER_N = 20
CIRCUIT_QUBITS = 8
CIRCUIT_LAYERS = 12
MONOGAMY_SAMPLES = 200
WERNER_WEIGHTS = [0.0, 0.2, 1.0 / 3.0, 0.5, 0.8, 1.0]   # p in p |Phi+><Phi+| + (1 - p) I/4

ENTANGLED_BELOW = -1e-10          # partial-transpose eigenvalue below this: entangled
PAGE_PANELS = 2000                # Simpson panels for the eigenvalue-density integral
JACOBI_MAX_SWEEPS = 50
JACOBI_RELATIVE_OFF = 1e-15       # stop when off-diagonal norm < this * matrix norm

TOLERANCE = 1e-10                 # exact values, eigenvalues, concurrences, tangles
PAGE_INTEGRAL_TOLERANCE = 1e-10   # Page formula against the Simpson integral
STANDARD_ERRORS = 4.0             # (b): |sample mean - Page| must be below this many std. errors
PAGE_MONTE_CARLO_TOLERANCE = 0.01  # sample mean against Page value, N = 10 (specification)
FINAL_ENTROPY_FLOOR = 0.6         # part (c): mean entropy after the last layer must exceed this


# ------------------------------------------------------------- small matrices

def identity(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def dagger(a):
    return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]


def kron(a, b):
    """Tensor product a x b: row index = (row of a) * len(b) + (row of b)."""
    return [[x * y for x in a_row for y in b_row] for a_row in a for b_row in b]


def max_abs_difference(a, b):
    return max(abs(a[i][j] - b[i][j]) for i in range(len(a)) for j in range(len(a[0])))


def symmetric_eigen(matrix, with_vectors=False):
    """Eigenvalues (ascending) of a real symmetric matrix by cyclic Jacobi rotations.

    With with_vectors=True also returns V, whose columns are the eigenvectors in the
    same order, so that matrix = V diag(values) V^T.
    """
    a = [[float(x) for x in row] for row in matrix]
    n = len(a)
    v = identity(n)
    norm_squared = sum(x * x for row in a for x in row)
    converged = False
    for _ in range(JACOBI_MAX_SWEEPS):
        off_squared = sum(a[p][q] ** 2 for p in range(n) for q in range(p + 1, n))
        if off_squared <= JACOBI_RELATIVE_OFF ** 2 * norm_squared:
            converged = True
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
                if with_vectors:
                    for k in range(n):
                        v[k][p], v[k][q] = c * v[k][p] - s * v[k][q], s * v[k][p] + c * v[k][q]
    if not converged:
        raise ArithmeticError("Jacobi rotations did not converge in %d sweeps"
                              % JACOBI_MAX_SWEEPS)
    order = sorted(range(n), key=lambda i: a[i][i])
    values = [a[i][i] for i in order]
    if not with_vectors:
        return values
    return values, [[v[k][i] for i in order] for k in range(n)]


def real_embedding(h):
    """Hermitian H = A + iB  ->  real symmetric [[A, -B], [B, A]] (each eigenvalue twice)."""
    n = len(h)
    out = [[0.0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            re, im = h[i][j].real, h[i][j].imag
            out[i][j] = out[i + n][j + n] = re
            out[i][j + n] = -im
            out[i + n][j] = im
    return out


def from_real_embedding(m):
    """Inverse of real_embedding: A + iB from a 2n x 2n matrix of the form [[A, -B], [B, A]].

    Both copies of A and of B are averaged.  For a function of the embedding computed from
    its eigenvectors, a doubly degenerate eigenvalue near zero can come out as +1e-16 and
    -1e-16; the square root then breaks the [[A, -B], [B, A]] form by about 1e-8, and the
    average projects that error away (reading one half alone keeps it).
    """
    n = len(m) // 2
    return [[complex((m[i][j] + m[i + n][j + n]) / 2.0, (m[i + n][j] - m[i][j + n]) / 2.0)
             for j in range(n)] for i in range(n)]


def hermitian_eigenvalues(h):
    """Eigenvalues (ascending) of a complex Hermitian matrix through its real embedding."""
    doubled = symmetric_eigen(real_embedding(h))
    return doubled[0::2]          # every value appears twice, next to its copy


def hermitian_sqrt(h):
    """Square root of a positive semidefinite Hermitian matrix (negative rounding set to 0).

    f(embedding of H) = embedding of f(H) for any function f, so the root is taken in the
    real embedding and read back.
    """
    values, vectors = symmetric_eigen(real_embedding(h), with_vectors=True)
    size = len(values)
    roots = [math.sqrt(max(0.0, value)) for value in values]
    root = [[sum(vectors[i][k] * roots[k] * vectors[j][k] for k in range(size))
             for j in range(size)] for i in range(size)]
    return from_real_embedding(root)


def singular_values(t):
    """Singular values (descending) of a complex n x n matrix T.

    The Hermitian matrix [[0, T], [T^dagger, 0]] has eigenvalues +-s_i, so the s_i come out
    with absolute error about 1e-16 |T|.  Taking sqrt of the eigenvalues of T T^dagger would
    instead turn a rounding error of 1e-16 into an error of 1e-8 in a small s_i.
    """
    n = len(t)
    t_dagger = dagger(t)
    block = [[0j] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            block[i][n + j] = t[i][j]
            block[n + i][j] = t_dagger[i][j]
    return sorted(hermitian_eigenvalues(block)[n:], reverse=True)


# ---------------------------------------------------------------------- states

def ghz_state():
    amplitude = 1.0 / math.sqrt(2.0)
    return [amplitude + 0j, 0j, 0j, 0j, 0j, 0j, 0j, amplitude + 0j]


def w_state():
    amplitude = 1.0 / math.sqrt(3.0)
    psi = [0j] * 8
    for k in (1, 2, 4):           # |001>, |010>, |100>
        psi[k] = amplitude + 0j
    return psi


def random_state(qubits, rng):
    """Normalised vector of independent complex Gaussian amplitudes (Haar-random state)."""
    psi = [complex(rng.gauss(0.0, 1.0), rng.gauss(0.0, 1.0)) for _ in range(2 ** qubits)]
    norm = math.sqrt(sum(abs(x) ** 2 for x in psi))
    return [x / norm for x in psi]


def haar_unitary(size, rng):
    """Haar-random unitary: Gram-Schmidt on the columns of a complex Gaussian matrix.

    Gram-Schmidt gives Q R with a real positive diagonal of R, which is the phase fix
    needed for Q to be exactly Haar distributed (Mezzadri, Notices AMS 54, 592 (2007)).
    """
    columns = [[complex(rng.gauss(0.0, 1.0), rng.gauss(0.0, 1.0)) for _ in range(size)]
               for _ in range(size)]
    basis = []
    for column in columns:
        vector = column[:]
        for done in basis:        # modified Gram-Schmidt
            overlap = sum(d.conjugate() * x for d, x in zip(done, vector))
            vector = [x - overlap * d for d, x in zip(done, vector)]
        norm = math.sqrt(sum(abs(x) ** 2 for x in vector))
        basis.append([x / norm for x in vector])
    return [[basis[c][r] for c in range(size)] for r in range(size)]


def apply_two_qubit_gate(psi, qubits, first, second, gate):
    """|psi> -> (gate on qubits first, second) |psi>; gate in basis |00>, |01>, |10>, |11>."""
    bit_first = 1 << (qubits - 1 - first)
    bit_second = 1 << (qubits - 1 - second)
    out = psi[:]
    for k in range(len(psi)):
        if k & bit_first or k & bit_second:
            continue
        indices = [k, k | bit_second, k | bit_first, k | bit_first | bit_second]
        old = [psi[i] for i in indices]
        for row, i in enumerate(indices):
            out[i] = sum(gate[row][col] * old[col] for col in range(4))
    return out


# ------------------------------------------------------------ reduced states

def amplitudes_by_bits(psi, qubits, chosen):
    """Split the amplitudes by the bits of the chosen qubits, keeping the rest in order."""
    shifts = [qubits - 1 - q for q in chosen]
    groups = [[] for _ in range(2 ** len(chosen))]
    for k, amplitude in enumerate(psi):
        label = 0
        for shift in shifts:
            label = 2 * label + ((k >> shift) & 1)
        groups[label].append(amplitude)
    return groups


def reduced_state(psi, qubits, chosen):
    """rho_chosen = Tr_rest |psi><psi|, basis ordered by the chosen qubits' bits."""
    groups = amplitudes_by_bits(psi, qubits, chosen)
    size = len(groups)
    rho = [[0j] * size for _ in range(size)]
    for r in range(size):
        for c in range(r, size):
            rho[r][c] = sum(x * y.conjugate() for x, y in zip(groups[r], groups[c]))
            rho[c][r] = rho[r][c].conjugate()
    return rho


def all_pairs(qubits):
    return [(i, j) for i in range(qubits) for j in range(i + 1, qubits)]


# ------------------------------------------------------ entanglement measures

def qubit_entropy(rho):
    """Entropy of a 2 x 2 density matrix [[a, b], [b*, 1 - a]] in nats, in closed form."""
    a, b = rho[0][0].real, abs(rho[0][1])
    radius = math.sqrt((2.0 * a - 1.0) ** 2 + 4.0 * b * b)
    return -sum(lam * math.log(lam) for lam in ((1.0 + radius) / 2.0, (1.0 - radius) / 2.0)
                if lam > 0.0)


def one_versus_rest_tangle(rho):
    """tau = 4 det rho for a qubit reduced state."""
    return 4.0 * (rho[0][0] * rho[1][1] - rho[0][1] * rho[1][0]).real


def partial_transpose(rho):
    """Transpose the second qubit only: <i j| rho^T2 |k m> = <i m| rho |k j>."""
    out = [[0j] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for m in range(2):
                    out[2 * i + j][2 * k + m] = rho[2 * i + m][2 * k + j]
    return out


def min_partial_transpose_eigenvalue(rho):
    return hermitian_eigenvalues(partial_transpose(rho))[0]


def is_entangled(min_pt_eigenvalue):
    return min_pt_eigenvalue < ENTANGLED_BELOW


def x_state_concurrence(rho):
    """C = 2 max(0, |rho_14| - sqrt(rho_22 rho_33), |rho_23| - sqrt(rho_11 rho_44)).

    Valid for X states.  Indices in the formula count from 1.
    """
    outer = abs(rho[0][3]) - math.sqrt(rho[1][1].real * rho[2][2].real)
    inner = abs(rho[1][2]) - math.sqrt(rho[0][0].real * rho[3][3].real)
    return 2.0 * max(0.0, outer, inner)


Y_TENSOR_Y = [[0.0, 0.0, 0.0, -1.0],
              [0.0, 0.0, 1.0, 0.0],
              [0.0, 1.0, 0.0, 0.0],
              [-1.0, 0.0, 0.0, 0.0]]


def wootters_concurrence(rho):
    """C = max(0, l1 - l2 - l3 - l4), l_i the eigenvalues of sqrt(sqrt(rho) rho~ sqrt(rho)),
    rho~ = (Y x Y) rho* (Y x Y).

    With S = sqrt(rho) and T = S (Y x Y) S*, one has T T^dagger = S (Y x Y) S* S^T (Y x Y) S
    = sqrt(rho) rho~ sqrt(rho), because S^T = S* for Hermitian S and S* S* = rho*.  So the
    l_i are the singular values of T, taken directly (not as square roots of eigenvalues,
    which would lose half the digits of the small l_i of a rank-deficient state).
    """
    root = hermitian_sqrt(rho)
    root_conjugate = [[x.conjugate() for x in row] for row in root]
    t = matmul(matmul(root, Y_TENSOR_Y), root_conjugate)
    l_values = singular_values(t)
    return max(0.0, l_values[0] - l_values[1] - l_values[2] - l_values[3])


def three_tangle(psi):
    """tau_ABC = 4 |d1 - 2 d2 + 4 d3|, Cayley's hyperdeterminant of the amplitudes a_ijk."""
    a = {(k >> 2 & 1, k >> 1 & 1, k & 1): psi[k] for k in range(8)}
    d1 = (a[0, 0, 0] ** 2 * a[1, 1, 1] ** 2 + a[0, 0, 1] ** 2 * a[1, 1, 0] ** 2
          + a[0, 1, 0] ** 2 * a[1, 0, 1] ** 2 + a[1, 0, 0] ** 2 * a[0, 1, 1] ** 2)
    d2 = (a[0, 0, 0] * a[1, 1, 1] * a[0, 1, 1] * a[1, 0, 0]
          + a[0, 0, 0] * a[1, 1, 1] * a[1, 0, 1] * a[0, 1, 0]
          + a[0, 0, 0] * a[1, 1, 1] * a[1, 1, 0] * a[0, 0, 1]
          + a[0, 1, 1] * a[1, 0, 0] * a[1, 0, 1] * a[0, 1, 0]
          + a[0, 1, 1] * a[1, 0, 0] * a[1, 1, 0] * a[0, 0, 1]
          + a[1, 0, 1] * a[0, 1, 0] * a[1, 1, 0] * a[0, 0, 1])
    d3 = (a[0, 0, 0] * a[1, 1, 0] * a[1, 0, 1] * a[0, 1, 1]
          + a[1, 1, 1] * a[0, 0, 1] * a[0, 1, 0] * a[1, 0, 0])
    return 4.0 * abs(d1 - 2.0 * d2 + 4.0 * d3)


def tangle_budget(psi, focus):
    """4 det rho_A, C_AB^2 + C_AC^2 (Wootters) and their difference, for qubit A = focus."""
    others = [q for q in range(3) if q != focus]
    whole = one_versus_rest_tangle(reduced_state(psi, 3, [focus]))
    pairs = sum(wootters_concurrence(reduced_state(psi, 3, [focus, other])) ** 2
                for other in others)
    return whole, pairs, whole - pairs


# ------------------------------------------------------------------ Page value

def page_entropy(d_a, d_b):
    """S = sum_{k = d_B + 1}^{d_A d_B} 1/k - (d_A - 1)/(2 d_B), for d_A <= d_B."""
    return math.fsum(1.0 / k for k in range(d_b + 1, d_a * d_b + 1)) - (d_a - 1) / (2.0 * d_b)


def binary_entropy(lam):
    return -sum(x * math.log(x) for x in (lam, 1.0 - lam) if x > 0.0)


def page_entropy_by_integral(d_b):
    """Mean qubit entropy from the eigenvalue density P(l) ~ (2l - 1)^2 (l(1 - l))^(d_B - 2).

    This is the joint eigenvalue density of a random pure state's reduced matrix
    (prod (l_i - l_j)^2 prod l_k^(d_B - d_A)) for d_A = 2, with l_2 = 1 - l_1.  The factor
    (4 l (1 - l))^(d_B - 2) is used instead of (l (1 - l))^(d_B - 2) to avoid underflow;
    the constant cancels in the ratio.  Simpson's rule on [0, 1].
    """
    def weight(lam):
        product = 4.0 * lam * (1.0 - lam)
        if product <= 0.0:
            return 0.0 if d_b > 2 else (2.0 * lam - 1.0) ** 2
        return (2.0 * lam - 1.0) ** 2 * math.exp((d_b - 2) * math.log(product))

    step = 1.0 / PAGE_PANELS
    numerator, denominator = [], []
    for i in range(PAGE_PANELS + 1):
        lam = i * step
        simpson_weight = 1.0 if i in (0, PAGE_PANELS) else (4.0 if i % 2 else 2.0)
        numerator.append(simpson_weight * weight(lam) * binary_entropy(lam))
        denominator.append(simpson_weight * weight(lam))
    return math.fsum(numerator) / math.fsum(denominator)


# ---------------------------------------------------------------------- checks

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def check_max_difference(name, computed, expected, tolerance):
    """Pass if every computed number is within `tolerance` of its expected value."""
    worst = max(abs(c - e) for c, e in zip(computed, expected))
    detail = "max |computed - expected| = %.3e over %d values (tolerance %.0e)" % (
        worst, len(computed), tolerance)
    return make_check(name, len(computed) == len(expected) and worst <= tolerance, detail)


# --------------------------------------------- eigen-solver and measure tests

def werner_state(p):
    """p |Phi+><Phi+| + (1 - p) I/4, Phi+ = (|00> + |11>)/sqrt 2."""
    rho = [[(1.0 - p) / 4.0 + 0j if i == j else 0j for j in range(4)] for i in range(4)]
    for i in (0, 3):
        for j in (0, 3):
            rho[i][j] += p / 2.0
    return rho


def rotate_locally(rho, rng):
    """(U_A x U_B) rho (U_A x U_B)^dagger with Haar-random one-qubit unitaries."""
    local = kron(haar_unitary(2, rng), haar_unitary(2, rng))
    return matmul(matmul(local, rho), dagger(local))


def solver_tests():
    """Bell-state partial transpose, then locally rotated Werner states (complex entries)."""
    rng = random.Random(SEED * 1000 + 1)
    bell = werner_state(1.0)
    bell_values = hermitian_eigenvalues(partial_transpose(bell))
    bell_concurrence = wootters_concurrence(bell)

    pt_computed, pt_expected = [], []
    c_computed, c_expected, x_computed, x_expected = [], [], [], []
    for p in WERNER_WEIGHTS:
        rho = rotate_locally(werner_state(p), rng)
        pt_computed += hermitian_eigenvalues(partial_transpose(rho))
        pt_expected += sorted([(1.0 - 3.0 * p) / 4.0] + [(1.0 + p) / 4.0] * 3)
        x_computed.append(x_state_concurrence(werner_state(p)))
        x_expected.append(max(0.0, (3.0 * p - 1.0) / 2.0))
        if p < 1.0:               # full rank; p = 1 is the Bell state, tested separately
            c_computed.append(wootters_concurrence(rho))
            c_expected.append(max(0.0, (3.0 * p - 1.0) / 2.0))
    rotated_bell_concurrence = wootters_concurrence(rotate_locally(bell, rng))

    # The real embedding must reproduce a complex Hermitian matrix with known spectrum.
    spectrum = [-0.7, -0.1, 0.25, 1.3]
    u = haar_unitary(4, rng)
    diagonal = [[spectrum[i] if i == j else 0.0 for j in range(4)] for i in range(4)]
    built = matmul(matmul(u, diagonal), dagger(u))
    embedded_values = hermitian_eigenvalues(built)
    unitarity_error = max_abs_difference(matmul(dagger(u), u), identity(4))

    checks = [
        check_max_difference("solver: partial transpose of the Bell state has eigenvalues "
                             "-1/2, 1/2, 1/2, 1/2", bell_values, [-0.5, 0.5, 0.5, 0.5],
                             TOLERANCE),
        check_max_difference("solver: complex Hermitian U diag(-0.7, -0.1, 0.25, 1.3) U^dagger "
                             "through the real embedding", embedded_values, spectrum,
                             TOLERANCE),
        check_max_difference("solver: locally rotated Werner states, partial-transpose "
                             "eigenvalues (1 - 3p)/4, (1 + p)/4 x 3", pt_computed, pt_expected,
                             TOLERANCE),
        check_max_difference("Wootters concurrence: locally rotated full-rank Werner states, "
                             "max(0, (3p - 1)/2)", c_computed, c_expected, TOLERANCE),
        check_max_difference("Wootters concurrence: Bell state and locally rotated Bell state "
                             "(rank 1), C = 1", [bell_concurrence, rotated_bell_concurrence],
                             [1.0, 1.0], TOLERANCE),
        check_max_difference("X-state concurrence formula on Werner states equals "
                             "max(0, (3p - 1)/2)", x_computed, x_expected, TOLERANCE),
    ]
    results = {
        "bell_partial_transpose_min_eigenvalue": bell_values[0],
        "random_unitary_max_unitarity_error": unitarity_error,
    }
    return results, {}, checks


# ------------------------------------------------- part (a): GHZ and W states

def three_qubit_values(psi):
    """Pair concurrences (X formula and Wootters), 4 det rho_A, residual and three-tangle."""
    rho_ab = reduced_state(psi, 3, [0, 1])
    rho_ac = reduced_state(psi, 3, [0, 2])
    c_ab, c_ac = x_state_concurrence(rho_ab), x_state_concurrence(rho_ac)
    whole = one_versus_rest_tangle(reduced_state(psi, 3, [0]))
    return {
        "C_AB": c_ab,
        "C_AC": c_ac,
        "C_AB_wootters": wootters_concurrence(rho_ab),
        "C_AC_wootters": wootters_concurrence(rho_ac),
        "tangle_A_rest": whole,
        "residual_tangle": whole - c_ab ** 2 - c_ac ** 2,
        "three_tangle_hyperdeterminant": three_tangle(psi),
    }


def part_a():
    ghz, w = three_qubit_values(ghz_state()), three_qubit_values(w_state())
    keys = ["C_AB", "C_AC", "tangle_A_rest", "residual_tangle"]
    ghz_expected = [0.0, 0.0, 1.0, 1.0]
    w_expected = [2.0 / 3.0, 2.0 / 3.0, 8.0 / 9.0, 0.0]

    # CKW monogamy on random three-qubit states, every qubit in turn as A.
    rng = random.Random(SEED * 1000 + 3)
    residual, hyper = [], []
    for _ in range(MONOGAMY_SAMPLES):
        psi = random_state(3, rng)
        tau = three_tangle(psi)
        for focus in range(3):
            residual.append(tangle_budget(psi, focus)[2])
            hyper.append(tau)
    min_slack = min(residual)

    checks = [
        check_max_difference("(a) GHZ: C_AB = C_AC = 0, 4 det rho_A = 1, residual tangle = 1",
                             [ghz[k] for k in keys], ghz_expected, TOLERANCE),
        check_max_difference("(a) W: C_AB = C_AC = 2/3, 4 det rho_A = 8/9, residual tangle = 0",
                             [w[k] for k in keys], w_expected, TOLERANCE),
        check_max_difference("(a) second method: Wootters concurrence equals the X formula "
                             "(GHZ, W)",
                             [ghz["C_AB_wootters"], ghz["C_AC_wootters"],
                              w["C_AB_wootters"], w["C_AC_wootters"]],
                             [ghz["C_AB"], ghz["C_AC"], w["C_AB"], w["C_AC"]], TOLERANCE),
        check_max_difference("(a) second method: residual tangle equals the hyperdeterminant "
                             "three-tangle (GHZ, W)",
                             [ghz["residual_tangle"], w["residual_tangle"]],
                             [ghz["three_tangle_hyperdeterminant"],
                              w["three_tangle_hyperdeterminant"]], TOLERANCE),
        make_check("(a) CKW monogamy C_AB^2 + C_AC^2 <= 4 det rho_A on %d random states, "
                   "each qubit as A" % MONOGAMY_SAMPLES,
                   min_slack >= -TOLERANCE,
                   "smallest 4 det rho_A - C_AB^2 - C_AC^2 = %.3e over %d cases; expected "
                   ">= 0 (tolerance %.0e)" % (min_slack, len(residual),
                                              TOLERANCE)),
        check_max_difference("(a) residual tangle equals the hyperdeterminant three-tangle on "
                             "the same random states, each qubit as A (pairs have rank 2)",
                             residual, hyper, TOLERANCE),
    ]
    results = {}
    for name, values in (("ghz", ghz), ("w", w)):
        for key, value in values.items():
            results["%s_%s" % (name, key)] = value
    results["monogamy_min_slack"] = min_slack
    results["monogamy_max_residual_tangle"] = max(residual)
    results["monogamy_mean_residual_tangle"] = sum(residual) / len(residual)
    return results, {}, checks


# ---------------------------------------------- part (b): random pure states

def survey_state(psi, qubits):
    """Every single-qubit entropy and every pair's smallest partial-transpose eigenvalue."""
    entropies = [qubit_entropy(reduced_state(psi, qubits, [q])) for q in range(qubits)]
    pair_minima = [min_partial_transpose_eigenvalue(reduced_state(psi, qubits, [i, j]))
                   for i, j in all_pairs(qubits)]
    return entropies, pair_minima


def survey_random_states(qubits):
    rng = random.Random(SEED * 1000 + qubits)
    sample_means, all_minima = [], []
    for _ in range(SAMPLES_PER_N):
        entropies, minima = survey_state(random_state(qubits, rng), qubits)
        sample_means.append(sum(entropies) / qubits)
        all_minima += minima
    mean = sum(sample_means) / len(sample_means)
    spread = math.sqrt(sum((m - mean) ** 2 for m in sample_means) / (len(sample_means) - 1))
    entangled = sum(1 for value in all_minima if is_entangled(value))
    return {
        "mean_entropy": mean,
        "standard_error": spread / math.sqrt(len(sample_means)),
        "page": page_entropy(2, 2 ** (qubits - 1)),
        "page_integral": page_entropy_by_integral(2 ** (qubits - 1)),
        "pairs": len(all_minima),
        "entangled_pairs": entangled,
        "entangled_fraction": entangled / len(all_minima),
        "most_negative_pt": min(all_minima),
        "closest_to_zero_pt": min(all_minima, key=abs),
    }


def part_b():
    rows = {n: survey_random_states(n) for n in RANDOM_QUBIT_COUNTS}
    largest = rows[RANDOM_QUBIT_COUNTS[-1]]
    n_max = RANDOM_QUBIT_COUNTS[-1]
    worst_z = max(abs(rows[n]["mean_entropy"] - rows[n]["page"]) / rows[n]["standard_error"]
                  for n in RANDOM_QUBIT_COUNTS)
    fractions = [rows[n]["entangled_fraction"] for n in RANDOM_QUBIT_COUNTS]
    large = [n for n in RANDOM_QUBIT_COUNTS if n >= 8]
    checks = [
        check_max_difference("(b) Page formula equals the integral over the eigenvalue "
                             "density, every N",
                             [rows[n]["page"] for n in RANDOM_QUBIT_COUNTS],
                             [rows[n]["page_integral"] for n in RANDOM_QUBIT_COUNTS],
                             PAGE_INTEGRAL_TOLERANCE),
        make_check("(b) N = %d: every pair in every sample has a non-negative partial "
                   "transpose" % n_max,
                   largest["entangled_pairs"] == 0 and largest["most_negative_pt"] >= 0.0,
                   "%d of %d pairs entangled; smallest eigenvalue %.6f; expected 0 pairs, "
                   "eigenvalue >= 0" % (largest["entangled_pairs"], largest["pairs"],
                                        largest["most_negative_pt"])),
        make_check("(b) N = %d: mean single-qubit entropy within %g of the Page value"
                   % (n_max, PAGE_MONTE_CARLO_TOLERANCE),
                   abs(largest["mean_entropy"] - largest["page"]) <= PAGE_MONTE_CARLO_TOLERANCE,
                   "computed %.6f, Page %.6f, |difference| = %.3e (tolerance %g)"
                   % (largest["mean_entropy"], largest["page"],
                      abs(largest["mean_entropy"] - largest["page"]),
                      PAGE_MONTE_CARLO_TOLERANCE)),
        make_check("(b) every N: sample mean entropy within %g standard errors of the Page "
                   "value" % STANDARD_ERRORS, worst_z <= STANDARD_ERRORS,
                   "largest |mean - Page| / standard error = %.2f; expected <= %g"
                   % (worst_z, STANDARD_ERRORS)),
        make_check("(b) N >= 8: no entangled pair, and mean entropy within %g of ln 2"
                   % PAGE_MONTE_CARLO_TOLERANCE,
                   all(rows[n]["entangled_pairs"] == 0 and
                       math.log(2.0) - rows[n]["mean_entropy"] <= PAGE_MONTE_CARLO_TOLERANCE
                       for n in large),
                   "; ".join("N = %d: %d entangled pairs, ln 2 - S = %.4f"
                             % (n, rows[n]["entangled_pairs"],
                                math.log(2.0) - rows[n]["mean_entropy"]) for n in large)),
        make_check("(b) the fraction of entangled pairs never rises with N",
                   all(later <= earlier for earlier, later in zip(fractions, fractions[1:])),
                   "fractions %s for N = %s" % (", ".join("%.4f" % f for f in fractions),
                                                ", ".join("%d" % n for n in RANDOM_QUBIT_COUNTS))),
    ]
    results, series = {}, {"random_N": RANDOM_QUBIT_COUNTS}
    for key in ("mean_entropy", "standard_error", "page", "entangled_fraction",
                "most_negative_pt"):
        series["random_" + key] = [rows[n][key] for n in RANDOM_QUBIT_COUNTS]
    for n in RANDOM_QUBIT_COUNTS:
        for key in ("mean_entropy", "page", "entangled_pairs", "entangled_fraction",
                    "most_negative_pt"):
            results["random_N%d_%s" % (n, key)] = rows[n][key]
    results["random_closest_to_zero_pt"] = min(
        (rows[n]["closest_to_zero_pt"] for n in RANDOM_QUBIT_COUNTS), key=abs)
    return results, series, checks


# ------------------------------------------------- part (c): dilution in time

def brick_wall_pairs(layer, qubits):
    """Layer 1, 3, ...: (0,1) (2,3) ...; layer 2, 4, ...: (1,2) (3,4) ...; open ends."""
    start = 0 if layer % 2 == 1 else 1
    return [(q, q + 1) for q in range(start, qubits - 1, 2)]


def pure_pair_entropy(gate):
    """Entropy of either qubit of gate |00> (the gate's first column), via its concurrence.

    For a pure two-qubit state (u0, u1, u2, u3): C = 2 |u0 u3 - u1 u2| and the reduced
    eigenvalues are (1 +- sqrt(1 - C^2)) / 2.
    """
    u0, u1, u2, u3 = (gate[r][0] for r in range(4))
    c = 2.0 * abs(u0 * u3 - u1 * u2)
    return binary_entropy((1.0 + math.sqrt(max(0.0, 1.0 - c * c))) / 2.0)


def part_c():
    rng = random.Random(SEED * 1000 + 100)
    qubits = CIRCUIT_QUBITS
    psi = [0j] * (2 ** qubits)
    psi[0] = 1.0 + 0j
    pairs = all_pairs(qubits)
    layer_entropy, layer_entangled, layer_max_negativity, layer_closest = [], [], [], []
    first_layer_gates, first_layer_entangled_pairs = {}, []
    unitarity_error, norm_error = 0.0, 0.0
    for layer in range(1, CIRCUIT_LAYERS + 1):
        for first, second in brick_wall_pairs(layer, qubits):
            gate = haar_unitary(4, rng)
            unitarity_error = max(unitarity_error,
                                  max_abs_difference(matmul(dagger(gate), gate), identity(4)))
            if layer == 1:
                first_layer_gates[first] = gate
                first_layer_gates[second] = gate
            psi = apply_two_qubit_gate(psi, qubits, first, second, gate)
        norm_error = max(norm_error, abs(sum(abs(x) ** 2 for x in psi) - 1.0))
        entropies = [qubit_entropy(reduced_state(psi, qubits, [q])) for q in range(qubits)]
        minima = [min_partial_transpose_eigenvalue(reduced_state(psi, qubits, [i, j]))
                  for i, j in pairs]
        layer_entropy.append(sum(entropies) / qubits)
        layer_entangled.append(sum(1 for value in minima if is_entangled(value)))
        layer_max_negativity.append(max(0.0, -min(minima)))
        layer_closest.append(min(minima, key=abs))
        if layer == 1:
            first_entropies = entropies
            first_layer_entangled_pairs = [pair for pair, value in zip(pairs, minima)
                                           if is_entangled(value)]
            # Each gated pair is in the pure state U|00>: its reduced state must be
            # U|00><00|U^dagger, which tests gate and partial-trace index conventions together.
            first_pair_error = 0.0
            for first, second in brick_wall_pairs(1, qubits):
                column = [first_layer_gates[first][r][0] for r in range(4)]
                expected_rho = [[x * y.conjugate() for y in column] for x in column]
                first_pair_error = max(first_pair_error, max_abs_difference(
                    reduced_state(psi, qubits, [first, second]), expected_rho))

    expected_first = [pure_pair_entropy(first_layer_gates[q]) for q in range(qubits)]
    gated = brick_wall_pairs(1, qubits)
    peak = max(layer_entangled)
    checks = [
        make_check("(c) every gate is unitary and the state keeps unit norm",
                   unitarity_error <= TOLERANCE and norm_error <= TOLERANCE,
                   "max |U^dagger U - I| = %.3e, max |<psi|psi> - 1| = %.3e (tolerance %.0e)"
                   % (unitarity_error, norm_error, TOLERANCE)),
        make_check("(c) layer 1: each gated pair's reduced state equals U|00><00|U^dagger",
                   first_pair_error <= TOLERANCE,
                   "max |entry difference| = %.3e over %d pairs (tolerance %.0e)"
                   % (first_pair_error, len(brick_wall_pairs(1, qubits)), TOLERANCE)),
        check_max_difference("(c) layer 1: each qubit's entropy equals that of its gate's "
                             "two-qubit pure state, from C = 2|u0 u3 - u1 u2|",
                             first_entropies, expected_first, TOLERANCE),
        make_check("(c) layer 1: entangled pairs are exactly the %d gated pairs" % len(gated),
                   first_layer_entangled_pairs == gated and len(gated) >= 1,
                   "entangled after layer 1: %s; expected %s"
                   % (first_layer_entangled_pairs, gated)),
        make_check("(c) layer %d: no entangled pair is left" % CIRCUIT_LAYERS,
                   layer_entangled[-1] == 0,
                   "%d of %d pairs entangled after layer %d (peak %d); expected 0"
                   % (layer_entangled[-1], len(pairs), CIRCUIT_LAYERS, peak)),
        make_check("(c) layer %d: mean single-qubit entropy above %g"
                   % (CIRCUIT_LAYERS, FINAL_ENTROPY_FLOOR),
                   layer_entropy[-1] > FINAL_ENTROPY_FLOOR,
                   "computed %.6f; expected > %g (Page value for N = %d is %.6f)"
                   % (layer_entropy[-1], FINAL_ENTROPY_FLOOR, qubits,
                      page_entropy(2, 2 ** (qubits - 1)))),
    ]
    results = {
        "circuit_entangled_pairs_after_layer_1": layer_entangled[0],
        "circuit_peak_entangled_pairs": peak,
        "circuit_peak_layer": layer_entangled.index(peak) + 1,
        "circuit_entangled_pairs_after_last_layer": layer_entangled[-1],
        "circuit_mean_entropy_after_layer_1": layer_entropy[0],
        "circuit_mean_entropy_after_last_layer": layer_entropy[-1],
        "circuit_page_value": page_entropy(2, 2 ** (qubits - 1)),
        "circuit_max_pair_negativity_after_last_layer": layer_max_negativity[-1],
        "circuit_closest_to_zero_pt": min(layer_closest, key=abs),
    }
    series = {
        "circuit_layer": list(range(1, CIRCUIT_LAYERS + 1)),
        "circuit_mean_entropy": layer_entropy,
        "circuit_entangled_pairs": layer_entangled,
        "circuit_max_pair_negativity": layer_max_negativity,
    }
    return results, series, checks


# ----------------------------------------------------------------------- build

def build():
    """Run every part and assemble the output object."""
    results, series, checks = {}, {}, []
    for part in (solver_tests, part_a, part_b, part_c):
        part_results, part_series, part_checks = part()
        results.update(part_results)
        series.update(part_series)
        checks += part_checks
    params = {
        "units": "hbar = 1; entropies in nats",
        "seed": SEED,
        "random_state_qubit_counts": RANDOM_QUBIT_COUNTS,
        "samples_per_N": SAMPLES_PER_N,
        "circuit_qubits": CIRCUIT_QUBITS,
        "circuit_layers": CIRCUIT_LAYERS,
        "circuit_boundary": "open",
        "monogamy_samples": MONOGAMY_SAMPLES,
        "werner_weights": WERNER_WEIGHTS,
        "entangled_below": ENTANGLED_BELOW,
        "page_simpson_panels": PAGE_PANELS,
        "tolerance": TOLERANCE,
        "page_integral_tolerance": PAGE_INTEGRAL_TOLERANCE,
        "standard_errors": STANDARD_ERRORS,
        "page_monte_carlo_tolerance": PAGE_MONTE_CARLO_TOLERANCE,
        "final_entropy_floor": FINAL_ENTROPY_FLOOR,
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


def three_qubit_table(results):
    rows = []
    for name, label in (("ghz", "GHZ"), ("w", "W")):
        rows.append([label] + ["%.10f" % results["%s_%s" % (name, key)] for key in
                               ("C_AB", "C_AC", "C_AB_wootters", "tangle_A_rest",
                                "residual_tangle", "three_tangle_hyperdeterminant")])
    return table(["state", "C_AB (X)", "C_AC (X)", "C_AB (Wootters)", "4 det rho_A",
                  "residual", "three-tangle"], rows)


def random_state_table(results, series):
    rows = []
    for i, n in enumerate(series["random_N"]):
        rows.append(["%d" % n, "%.6f" % series["random_mean_entropy"][i],
                     "%.6f" % series["random_standard_error"][i],
                     "%.6f" % series["random_page"][i],
                     "%.6f" % (math.log(2.0) - series["random_mean_entropy"][i]),
                     "%d / %d" % (results["random_N%d_entangled_pairs" % n],
                                  SAMPLES_PER_N * n * (n - 1) // 2),
                     "%.4f" % series["random_entangled_fraction"][i],
                     "%+.6f" % series["random_most_negative_pt"][i]])
    return table(["N", "mean S_1", "std. err.", "Page S", "ln2 - S_1", "entangled pairs",
                  "fraction", "min PT eig."], rows)


def circuit_table(series):
    rows = [["%d" % layer, "%.6f" % entropy, "%d / 28" % count, "%.6f" % negativity]
            for layer, entropy, count, negativity in zip(
                series["circuit_layer"], series["circuit_mean_entropy"],
                series["circuit_entangled_pairs"], series["circuit_max_pair_negativity"])]
    return table(["layer", "mean S_1", "entangled pairs", "max pair negativity"], rows)


def report(output):
    results, series = output["results"], output["series"]
    lines = [MODEL + "  " + TITLE, ""]
    lines += wrap(CLAIM, 88) + [""]

    lines += ["Parameters",
              "  units                 hbar = 1; entropies in nats",
              "  seed                  %d (every random number is drawn from it)" % SEED,
              "  (a) monogamy test     %d random three-qubit states, each qubit as A"
              % MONOGAMY_SAMPLES,
              "  (b) random states     N = %s qubits, %d samples each"
              % (", ".join("%d" % n for n in RANDOM_QUBIT_COUNTS), SAMPLES_PER_N),
              "  (c) circuit           N = %d qubits from |0...0>, %d brick-wall layers of "
              "Haar two-qubit gates, open ends" % (CIRCUIT_QUBITS, CIRCUIT_LAYERS),
              "  entangled pair        smallest partial-transpose eigenvalue < %g"
              % ENTANGLED_BELOW,
              ""]

    lines.append("(a) Three qubits: pair concurrences against one-versus-rest tangle")
    lines += three_qubit_table(results)
    lines += ["  residual = 4 det rho_A - C_AB^2 - C_AC^2 (X formula); three-tangle from "
              "Cayley's hyperdeterminant.",
              "  Monogamy on %d random states x 3 choices of A: smallest slack %.3e, mean "
              "residual %.4f." % (MONOGAMY_SAMPLES, results["monogamy_min_slack"],
                                  results["monogamy_mean_residual_tangle"]),
              ""]

    lines.append("(b) Random pure states: every qubit entangled with the rest, pairs "
                 "not with each other")
    lines += random_state_table(results, series)
    lines += ["  S_1: entropy of one qubit with the rest (ln 2 = %.6f is the maximum).  "
              "min PT eig.: most" % math.log(2.0),
              "  negative partial-transpose eigenvalue over all pairs and samples.  "
              "Eigenvalue closest",
              "  to zero anywhere in (b): %.3e." % results["random_closest_to_zero_pt"],
              ""]

    lines.append("(c) Dilution in time: %d qubits, brick-wall random circuit" % CIRCUIT_QUBITS)
    lines += circuit_table(series)
    lines += ["  Page value for N = %d: %.6f.  Partial-transpose eigenvalue closest to zero "
              "in (c): %.3e."
              % (CIRCUIT_QUBITS, results["circuit_page_value"],
                 results["circuit_closest_to_zero_pt"]),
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
