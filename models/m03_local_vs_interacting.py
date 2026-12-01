#!/usr/bin/env python3
"""m03 - Local evolution preserves entanglement exactly; interaction creates it;
classical communication gives correlation without entanglement.

Claim
-----
For two qubits A and B:
  1. any product of local unitaries U_A (x) U_B leaves the entanglement exactly
     unchanged;
  2. an interaction term in the Hamiltonian can create entanglement from a
     product state;
  3. a state prepared with shared classical randomness and local operations
     can be correlated but is not entangled.
Three tiers of joint state result: product, classically correlated, entangled.

Model and conventions
---------------------
hbar = 1. Entropies in nats. Basis order |00>, |01>, |10>, |11> with qubit A
written first: the amplitude of |ab> sits at index 2a + b, and kron(O, 1) acts
on A alone. sigma_x, sigma_y, sigma_z are the Pauli matrices and
|+> = (|0> + |1>)/sqrt 2.

(a) Local evolution. 200 random local unitaries U_A (x) U_B are applied one
    after another to three starting states: |00>, the Bell state
    (|00> + |11>)/sqrt 2, and cos(pi/8)|00> + sin(pi/8)|11>. Each factor is
    U = exp(-i theta n.sigma/2), with the axis n uniform on the sphere and the
    angle theta uniform in [0, 2 pi), drawn from a seeded generator. After
    every step the pure-state concurrence C = 2|ad - bc| of
    a|00> + b|01> + c|10> + d|11> is recorded.
    Expected: C = 0, 1 and sin(pi/4) = 0.70711 at every step, while the
    overlap with the starting state wanders freely.

(b) Interaction. |++> evolves under H = J sigma_z (x) sigma_z, J = 1, at 101
    times from t = 0 to pi. Expected: C(t) = |sin(2 J t)|, and the entropy of
    either qubit is -p ln p - (1 - p) ln(1 - p) with p = cos^2(J t).
    Control: the same state under the local field
    H = J (sigma_z (x) 1 + 1 (x) sigma_z). Each qubit then precesses, so the
    overlap with the start falls as cos^4(J t), but C(t) = 0.

(c) Three tiers. The product state |00><00|; the classical mixture
    (|00><00| + |11><11|)/2, built as the average over one shared random bit r
    of the local preparations |r><r| (x) |r><r|; and the Bell state. For each:
      - quantum mutual information I(A:B) = S(A) + S(B) - S(AB);
      - concurrence from the X-state formula
        C = 2 max(0, |rho_23| - sqrt(rho_11 rho_44),
                     |rho_14| - sqrt(rho_22 rho_33));
      - smallest eigenvalue of the partial transpose (for two qubits it is
        negative if and only if the state is entangled);
      - largest CHSH value 2 sqrt(m1 + m2), where m1 and m2 are the two
        largest eigenvalues of T^T T and T_ij = Tr(rho sigma_i (x) sigma_j)
        (Horodecki criterion; a value above 2 rules out a local
        hidden-variable account).
    Expected: I = 0, ln 2, 2 ln 2; C = 0, 0, 1; smallest eigenvalue 0, 0, -1/2;
    CHSH 2, 2, 2 sqrt 2.

Exact and approximate
---------------------
Every formula above is exact for two qubits; no physical approximation is
made. Numerically, exp(M) is summed as a power series until the terms are
below 1e-18 (terms reach about 86 before they decay, so about 14 digits
survive), and eigenvalues come from Jacobi rotations repeated until the
off-diagonal part is below 1e-14 of the matrix norm. A Hermitian matrix
H = A + iB is handled through the real symmetric matrix [[A, -B], [B, A]],
which has every eigenvalue of H twice.

Self-checks
-----------
Every expected value above is checked to 1e-10, or to 1e-9 where the
eigen-solver is involved. In addition:
  - the eigen-solver is run on two matrices with known spectra;
  - the four diagnostics of part (c) are run on a locally rotated mixture of
    Bell states with known, non-degenerate closed-form values, because the
    three tier states alone cannot tell "the two largest eigenvalues" from any
    other pair and look the same when A and B are swapped; the mutual
    information is also run on a product of two different mixed qubits;
  - every U_A (x) U_B of part (a) is compared with two separate Bloch-sphere
    rotations (Rodrigues' formula), which fixes the sign, the factor 1/2 and
    which qubit is which;
  - the mean overlap with the starting state in part (a) is compared with
    1/4, its value for uniformly random local rotations. This is the only
    statistical check: its tolerance of 0.1 is over four standard errors.

Limitations
-----------
Two qubits, unitary evolution, one shared bit. Part (a) samples 200 local
unitaries; it is a test, not a proof over all of them. The model exhibits the
simplest instance of the theorem that local operations and classical
communication cannot create entanglement; it does not prove the theorem.
Local noise and measurement, which can destroy entanglement but not create
it, are not modelled. A CHSH value above 2 proves entanglement, but a value
of 2 or less does not exclude it (the Bell mixture used in the self-checks is
entangled with 1.789). The X-state concurrence formula and the
partial-transpose test do not carry over unchanged to larger systems.
"""

import argparse
import json
import math
import random
import sys

MODEL = "m03"
TITLE = (
    "Local evolution preserves entanglement exactly; interaction creates it; "
    "classical communication gives correlation without entanglement"
)
CLAIM_LINES = (
    "For two qubits, any product of local unitaries U_A (x) U_B leaves the entanglement",
    "exactly unchanged; an interaction term in the Hamiltonian can create entanglement from",
    "a product state; and a state prepared with shared classical randomness and local",
    "operations can be correlated but is not entangled. Three tiers result: product,",
    "classically correlated, entangled.",
)
NOT_SHOWN_LINES = (
    "- A proof that local operations and classical communication can never create",
    "  entanglement: this is the simplest instance (two qubits, 200 sampled unitaries, one bit).",
    "- Local noise or measurement, which can destroy entanglement but not create it; more qubits.",
    "- Which tier a real signal belongs to: that takes a measured witness, not correlation alone.",
)

SEED = 3
N_LOCAL_UNITARIES = 200
COUPLING_J = 1.0
T_MAX = math.pi
N_TIMES = 101
TOLERANCE = 1e-10          # checks that do not use the eigen-solver
TOLERANCE_EIGEN = 1e-9     # checks that do
# The one statistical check: a 200-step mean of the overlap with the starting
# state has a standard error of about 0.02 (single-step standard deviation at
# most 0.25, successive steps weakly correlated), so 0.1 is over four of them.
OVERLAP_SAMPLING_TOLERANCE = 0.1

SERIES_TERM_CUTOFF = 1e-18
SERIES_MAX_TERMS = 200
JACOBI_OFF_DIAGONAL_LIMIT = 1e-14
JACOBI_MAX_SWEEPS = 50

SQRT_HALF = math.sqrt(0.5)

IDENTITY_2 = [[1.0, 0.0], [0.0, 1.0]]
SIGMA_X = [[0.0, 1.0], [1.0, 0.0]]
SIGMA_Y = [[0.0, -1j], [1j, 0.0]]
SIGMA_Z = [[1.0, 0.0], [0.0, -1.0]]
PAULIS = (SIGMA_X, SIGMA_Y, SIGMA_Z)

X_AXIS = (1.0, 0.0, 0.0)
Y_AXIS = (0.0, 1.0, 0.0)
Z_AXIS = (0.0, 0.0, 1.0)
Z_PLUS_X = (SQRT_HALF, 0.0, SQRT_HALF)
Z_MINUS_X = (-SQRT_HALF, 0.0, SQRT_HALF)

KET_0 = [1.0, 0.0]
KET_1 = [0.0, 1.0]
KET_PLUS = [SQRT_HALF, SQRT_HALF]
KET_PLUS_I = [SQRT_HALF, 1j * SQRT_HALF]


# ----------------------------------------------------------------------
# Small linear algebra on lists of lists (entries may be complex)
# ----------------------------------------------------------------------

def zeros(size):
    return [[0.0] * size for _ in range(size)]


def identity(size):
    return [[1.0 if row == column else 0.0 for column in range(size)] for row in range(size)]


def add(a, b):
    return [[x + y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def scale(a, factor):
    return [[factor * x for x in row] for row in a]


def matmul(a, b):
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


def matvec(a, vector):
    return [sum(x * y for x, y in zip(row, vector)) for row in a]


def dagger(a):
    return [[x.conjugate() for x in column] for column in zip(*a)]


def trace(a):
    return sum(a[k][k] for k in range(len(a)))


def kron(a, b):
    """Kronecker product. kron(A, B) acts with A on qubit A and B on qubit B."""
    return [[x * y for x in row_a for y in row_b] for row_a in a for row_b in b]


def tensor(ket_a, ket_b):
    """|a>|b>: the amplitude of |ab> sits at index 2a + b."""
    return [x * y for x in ket_a for y in ket_b]


def superpose(weight_1, ket_1, weight_2, ket_2):
    return [weight_1 * x + weight_2 * y for x, y in zip(ket_1, ket_2)]


def inner(bra, ket):
    """<bra|ket>."""
    return sum(x.conjugate() * y for x, y in zip(bra, ket))


def projector(ket):
    """|ket><ket|."""
    return [[x * y.conjugate() for y in ket] for x in ket]


def largest_entry(a):
    return max(abs(x) for row in a for x in row)


def matrix_exponential(m):
    """exp(M) = sum_k M^k / k!, summed until every entry of a term is negligible.

    Used only for anti-Hermitian M = -i H t with |H t| <= 2 pi. The terms then
    grow to about 86 before they decay, so about 14 digits survive.
    """
    size = len(m)
    total = identity(size)
    term = identity(size)
    for k in range(1, SERIES_MAX_TERMS + 1):
        term = [[x / k for x in row] for row in matmul(term, m)]
        total = add(total, term)
        if largest_entry(term) < SERIES_TERM_CUTOFF:
            return total
    raise ArithmeticError("power series for exp(M) did not converge")


# Two-qubit states used below (amplitudes in the order 00, 01, 10, 11).
KET_00 = tensor(KET_0, KET_0)
KET_01 = tensor(KET_0, KET_1)
KET_10 = tensor(KET_1, KET_0)
KET_11 = tensor(KET_1, KET_1)
BELL = superpose(SQRT_HALF, KET_00, SQRT_HALF, KET_11)
PARTIAL = superpose(math.cos(math.pi / 8.0), KET_00, math.sin(math.pi / 8.0), KET_11)
PLUS_PLUS = tensor(KET_PLUS, KET_PLUS)


# ----------------------------------------------------------------------
# Eigenvalues: Jacobi rotations for real symmetric matrices
# ----------------------------------------------------------------------

def jacobi_rotate(a, p, q):
    """Rotate the symmetric matrix a in the (p, q) plane so that a[p][q] becomes zero."""
    theta = (a[q][q] - a[p][p]) / (2.0 * a[p][q])
    tangent = math.copysign(1.0, theta) / (abs(theta) + math.hypot(theta, 1.0))
    cosine = 1.0 / math.hypot(tangent, 1.0)
    sine = tangent * cosine
    for k in range(len(a)):
        a_kp, a_kq = a[k][p], a[k][q]
        a[k][p] = cosine * a_kp - sine * a_kq
        a[k][q] = sine * a_kp + cosine * a_kq
    for k in range(len(a)):
        a_pk, a_qk = a[p][k], a[q][k]
        a[p][k] = cosine * a_pk - sine * a_qk
        a[q][k] = sine * a_pk + cosine * a_qk
    a[p][q] = 0.0
    a[q][p] = 0.0


def jacobi_eigenvalues(matrix):
    """Eigenvalues, ascending, of a real symmetric matrix by cyclic Jacobi sweeps."""
    size = len(matrix)
    a = [list(row) for row in matrix]
    norm_squared = sum(x * x for row in a for x in row)
    for _ in range(JACOBI_MAX_SWEEPS):
        off_squared = sum(a[r][c] * a[r][c] for r in range(size) for c in range(size) if r != c)
        if off_squared <= JACOBI_OFF_DIAGONAL_LIMIT ** 2 * norm_squared:
            return sorted(a[k][k] for k in range(size))
        for p in range(size - 1):
            for q in range(p + 1, size):
                if a[p][q] != 0.0:
                    jacobi_rotate(a, p, q)
    raise ArithmeticError("Jacobi sweeps did not converge")


def real_embedding(h):
    """Real symmetric [[A, -B], [B, A]] for the Hermitian matrix H = A + iB."""
    top = [[x.real for x in row] + [-x.imag for x in row] for row in h]
    bottom = [[x.imag for x in row] + [x.real for x in row] for row in h]
    return top + bottom


def hermitian_eigenvalues(h):
    """Eigenvalues, ascending, of a Hermitian matrix.

    The real embedding has each eigenvalue of H twice, so every second entry
    of its sorted spectrum is kept.
    """
    if largest_entry(add(h, scale(dagger(h), -1.0))) > 1e-12:
        raise ValueError("matrix is not Hermitian")
    return jacobi_eigenvalues(real_embedding(h))[0::2]


# ----------------------------------------------------------------------
# Two-qubit quantities (basis order 00, 01, 10, 11)
# ----------------------------------------------------------------------

def pure_concurrence(psi):
    """C = 2|ad - bc| for the pure state a|00> + b|01> + c|10> + d|11>."""
    a, b, c, d = psi
    return 2.0 * abs(a * d - b * c)


def x_state_concurrence(rho):
    """Concurrence of an X state (non-zero entries on the two diagonals only).

    C = 2 max(0, |rho_23| - sqrt(rho_11 rho_44), |rho_14| - sqrt(rho_22 rho_33)),
    with indices counted from 1.
    """
    for row in range(4):
        for column in range(4):
            if column not in (row, 3 - row) and abs(rho[row][column]) > 1e-12:
                raise ValueError("not an X state")
    inner_pair = abs(rho[1][2]) - math.sqrt(rho[0][0].real * rho[3][3].real)
    outer_pair = abs(rho[0][3]) - math.sqrt(rho[1][1].real * rho[2][2].real)
    return 2.0 * max(0.0, inner_pair, outer_pair)


def trace_out_b(rho):
    """State of qubit A: rho_A[a][a'] = sum_b rho[2a + b][2a' + b]."""
    return [[sum(rho[2 * a + b][2 * a2 + b] for b in range(2)) for a2 in range(2)]
            for a in range(2)]


def trace_out_a(rho):
    """State of qubit B: rho_B[b][b'] = sum_a rho[2a + b][2a + b']."""
    return [[sum(rho[2 * a + b][2 * a + b2] for a in range(2)) for b2 in range(2)]
            for b in range(2)]


def partial_transpose_b(rho):
    """Transpose qubit B only: <a b| rho^TB |a' b'> = <a b'| rho |a' b>."""
    result = zeros(4)
    for a in range(2):
        for b in range(2):
            for a2 in range(2):
                for b2 in range(2):
                    result[2 * a + b][2 * a2 + b2] = rho[2 * a + b2][2 * a2 + b]
    return result


def von_neumann_entropy(rho):
    """S = -sum p ln p over the eigenvalues p of rho, in nats, with 0 ln 0 = 0."""
    entropy = 0.0
    for p in hermitian_eigenvalues(rho):
        if p < -1e-12:
            raise ValueError("density matrix has a negative eigenvalue")
        if p > 0.0:
            entropy -= p * math.log(p)
    return entropy


def binary_entropy(p):
    """-p ln p - (1 - p) ln(1 - p) in nats, with 0 ln 0 = 0."""
    entropy = 0.0
    for x in (p, 1.0 - p):
        if x > 0.0:
            entropy -= x * math.log(x)
    return entropy


def mutual_information(rho):
    """I(A:B) = S(A) + S(B) - S(AB), in nats."""
    entropy_a = von_neumann_entropy(trace_out_b(rho))
    entropy_b = von_neumann_entropy(trace_out_a(rho))
    return entropy_a + entropy_b - von_neumann_entropy(rho)


def pauli_vector(axis):
    """n.sigma = n_x sigma_x + n_y sigma_y + n_z sigma_z."""
    result = zeros(2)
    for component, sigma in zip(axis, PAULIS):
        result = add(result, scale(sigma, component))
    return result


def correlator(rho, axis_a, axis_b):
    """<(a.sigma) (x) (b.sigma)> in the state rho."""
    return trace(matmul(rho, kron(pauli_vector(axis_a), pauli_vector(axis_b)))).real


def chsh_maximum(rho):
    """Horodecki criterion: the largest CHSH value is 2 sqrt(m1 + m2)."""
    axes = (X_AXIS, Y_AXIS, Z_AXIS)
    t = [[correlator(rho, axis_i, axis_j) for axis_j in axes] for axis_i in axes]
    t_transpose_t = [[sum(t[k][i] * t[k][j] for k in range(3)) for j in range(3)]
                     for i in range(3)]
    eigenvalues = jacobi_eigenvalues(t_transpose_t)
    return 2.0 * math.sqrt(eigenvalues[-1] + eigenvalues[-2])


def chsh_value(rho, a, a_alt, b, b_alt):
    """<A B> + <A B'> + <A' B> - <A' B'> for spin measurements along unit vectors."""
    return (correlator(rho, a, b) + correlator(rho, a, b_alt)
            + correlator(rho, a_alt, b) - correlator(rho, a_alt, b_alt))


def diagnostics(rho):
    """The four numbers of the three-tier table for one two-qubit state."""
    return {
        "mutual_information": mutual_information(rho),
        "concurrence": x_state_concurrence(rho),
        "min_eig_partial_transpose": min(hermitian_eigenvalues(partial_transpose_b(rho))),
        "chsh_max": chsh_maximum(rho),
    }


# ----------------------------------------------------------------------
# Part (a): random local unitaries
# ----------------------------------------------------------------------

# key, label, starting state, expected concurrence
LOCAL_STATES = (
    ("product", "|00>", KET_00, 0.0),
    ("bell", "(|00> + |11>)/sqrt 2", BELL, 1.0),
    ("partial", "cos(pi/8)|00> + sin(pi/8)|11>", PARTIAL, math.sin(math.pi / 4.0)),
)


def random_rotation(rng):
    """Angle uniform in [0, 2 pi) and axis uniform on the unit sphere."""
    cos_polar = rng.uniform(-1.0, 1.0)
    sin_polar = math.sqrt(1.0 - cos_polar * cos_polar)
    azimuth = rng.uniform(0.0, 2.0 * math.pi)
    axis = (sin_polar * math.cos(azimuth), sin_polar * math.sin(azimuth), cos_polar)
    angle = rng.uniform(0.0, 2.0 * math.pi)
    return angle, axis


def rotation(angle, axis):
    """U = exp(-i angle n.sigma / 2)."""
    return matrix_exponential(scale(pauli_vector(axis), -0.5j * angle))


def bloch_vector(rho):
    """(Tr rho sigma_x, Tr rho sigma_y, Tr rho sigma_z) of a one-qubit state."""
    return [trace(matmul(rho, sigma)).real for sigma in PAULIS]


def rotate_vector(vector, axis, angle):
    """Rodrigues' formula: turn `vector` by `angle` about the unit vector `axis`."""
    vx, vy, vz = vector
    nx, ny, nz = axis
    cross = (ny * vz - nz * vy, nz * vx - nx * vz, nx * vy - ny * vx)
    along = nx * vx + ny * vy + nz * vz
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [v * cos_angle + c * sin_angle + n * along * (1.0 - cos_angle)
            for v, c, n in zip(vector, cross, axis)]


def local_rotation_error(draw, unitary):
    """Largest deviation of U_A (x) U_B from two separate Bloch-sphere rotations.

    Product probes |p>|q> are used, with p and q along different axes out of
    +z, +x, +y. Afterwards the reduced state of each qubit must be its own
    Bloch vector turned by its own angle about its own axis, whatever was done
    to the other qubit.
    """
    (angle_a, axis_a), (angle_b, axis_b) = draw
    deviations = []
    for probe_a, probe_b in ((KET_0, KET_PLUS), (KET_PLUS, KET_PLUS_I), (KET_PLUS_I, KET_0)):
        rho = projector(matvec(unitary, tensor(probe_a, probe_b)))
        found_a = bloch_vector(trace_out_b(rho))
        found_b = bloch_vector(trace_out_a(rho))
        expected_a = rotate_vector(bloch_vector(projector(probe_a)), axis_a, angle_a)
        expected_b = rotate_vector(bloch_vector(projector(probe_b)), axis_b, angle_b)
        deviations += [abs(f - e) for f, e in zip(found_a + found_b, expected_a + expected_b)]
    return max(deviations)


def run_local_unitaries():
    """Part (a): the same random local unitaries applied in sequence to three states."""
    rng = random.Random(SEED)
    draws = [(random_rotation(rng), random_rotation(rng)) for _ in range(N_LOCAL_UNITARIES)]
    unitaries = [kron(rotation(*for_a), rotation(*for_b)) for for_a, for_b in draws]

    tracks = {}
    for key, _, start, _ in LOCAL_STATES:
        psi = start
        track = {"concurrence": [], "overlap": [], "norm": []}
        for step in range(N_LOCAL_UNITARIES + 1):      # step 0 is the starting state
            if step > 0:
                psi = matvec(unitaries[step - 1], psi)
            track["concurrence"].append(pure_concurrence(psi))
            track["overlap"].append(abs(inner(start, psi)) ** 2)
            track["norm"].append(inner(psi, psi).real)
        later_overlaps = track["overlap"][1:]
        track["overlap_min"] = min(later_overlaps)
        track["overlap_mean"] = sum(later_overlaps) / len(later_overlaps)
        tracks[key] = track

    rotation_errors = [local_rotation_error(draw, unitary)
                       for draw, unitary in zip(draws, unitaries)]
    return {"tracks": tracks, "rotation_errors": rotation_errors}


# ----------------------------------------------------------------------
# Part (b): interaction against a local field
# ----------------------------------------------------------------------

def evolve(hamiltonian, time, psi):
    """psi(t) = exp(-i H t) psi(0), with hbar = 1."""
    return matvec(matrix_exponential(scale(hamiltonian, -1j * time)), psi)


def run_interaction():
    """Part (b): |++> under sigma_z (x) sigma_z, and under a local field as control."""
    coupling = scale(kron(SIGMA_Z, SIGMA_Z), COUPLING_J)
    local_field = scale(add(kron(SIGMA_Z, IDENTITY_2), kron(IDENTITY_2, SIGMA_Z)), COUPLING_J)
    times = [T_MAX * k / (N_TIMES - 1) for k in range(N_TIMES)]

    curves = {"t": times, "concurrence_coupled": [], "entropy_coupled": [],
              "concurrence_local_field": [], "overlap_local_field": [], "norm": []}
    for time in times:
        coupled = evolve(coupling, time, PLUS_PLUS)
        local = evolve(local_field, time, PLUS_PLUS)
        curves["concurrence_coupled"].append(pure_concurrence(coupled))
        curves["entropy_coupled"].append(von_neumann_entropy(trace_out_b(projector(coupled))))
        curves["concurrence_local_field"].append(pure_concurrence(local))
        curves["overlap_local_field"].append(abs(inner(PLUS_PLUS, local)) ** 2)
        curves["norm"] += [inner(coupled, coupled).real, inner(local, local).real]

    curves["concurrence_coupled_analytic"] = [abs(math.sin(2.0 * COUPLING_J * t)) for t in times]
    curves["entropy_coupled_analytic"] = [binary_entropy(math.cos(COUPLING_J * t) ** 2)
                                          for t in times]
    curves["overlap_local_field_analytic"] = [math.cos(COUPLING_J * t) ** 4 for t in times]
    return curves


# ----------------------------------------------------------------------
# Part (c): product, classically correlated, entangled
# ----------------------------------------------------------------------

TIER_QUANTITIES = ("mutual_information", "concurrence", "min_eig_partial_transpose", "chsh_max")
QUANTITY_NAMES = {
    "mutual_information": "mutual information",
    "concurrence": "concurrence (X-state formula)",
    "min_eig_partial_transpose": "smallest eigenvalue of the partial transpose",
    "chsh_max": "largest CHSH value (Horodecki)",
}

# key, label, expected (mutual information, concurrence, min eigenvalue of the
# partial transpose, largest CHSH value), settings (a, a', b, b') that reach it
TIER_STATES = (
    ("product", "product |00><00|", (0.0, 0.0, 0.0, 2.0),
     (Z_AXIS, Z_AXIS, Z_AXIS, Z_AXIS)),
    ("classical", "classical mixture", (math.log(2.0), 0.0, 0.0, 2.0),
     (Z_AXIS, Z_AXIS, Z_AXIS, Z_AXIS)),
    ("bell", "Bell state", (2.0 * math.log(2.0), 1.0, -0.5, 2.0 * math.sqrt(2.0)),
     (Z_AXIS, X_AXIS, Z_PLUS_X, Z_MINUS_X)),
)


def shared_bit_mixture():
    """(|00><00| + |11><11|)/2 from one shared random bit and local preparations.

    A fair bit r is drawn and told to both sides; A prepares |r> and B prepares
    |r>. Averaging over r gives rho = sum_r (1/2) |r><r| (x) |r><r|, which is
    separable by construction.
    """
    rho = zeros(4)
    for local_ket in (KET_0, KET_1):
        local_state = projector(local_ket)
        rho = add(rho, scale(kron(local_state, local_state), 0.5))
    return rho


def tier_of(mutual_info, min_eig_partial_transpose):
    """Name the tier from the numbers (positive partial transpose = separable for two qubits)."""
    if mutual_info <= TOLERANCE_EIGEN:
        return "product"
    if min_eig_partial_transpose >= -TOLERANCE_EIGEN:
        return "classically correlated"
    return "entangled"


def run_three_tiers():
    """Part (c): four diagnostics for one state of each tier."""
    states = {"product": projector(KET_00), "classical": shared_bit_mixture(),
              "bell": projector(BELL)}
    target_mixture = add(scale(projector(KET_00), 0.5), scale(projector(KET_11), 0.5))
    mixture_error = largest_entry(add(states["classical"], scale(target_mixture, -1.0)))

    table = {}
    for key, _, _, settings in TIER_STATES:
        table[key] = diagnostics(states[key])
        table[key]["chsh_explicit"] = chsh_value(states[key], *settings)
    return {"table": table, "mixture_error": mixture_error}


# ----------------------------------------------------------------------
# Self-checks
# ----------------------------------------------------------------------

def fixed(value, digits=6):
    """Fixed-point text; a rounded zero is printed without a minus sign."""
    text = "%.*f" % (digits, value)
    if float(text) == 0.0:
        text = "%.*f" % (digits, 0.0)
    return text


def check_value(name, computed, expected, tolerance):
    """Compare one computed number with its independent expectation."""
    difference = abs(computed - expected)
    detail = "computed %s, expected %s, difference %.1e, tolerance %.0e" % (
        fixed(computed, 12), fixed(expected, 12), difference, tolerance)
    return {"name": name, "passed": bool(difference <= tolerance), "detail": detail}


def check_curve(name, computed, expected, tolerance):
    """Compare every point of a computed list with the expected list."""
    if len(computed) != len(expected) or not computed:
        return {"name": name, "passed": False, "detail": "lists are empty or differ in length"}
    differences = [abs(c - e) for c, e in zip(computed, expected)]
    worst = max(range(len(differences)), key=lambda k: differences[k])
    detail = ("largest difference %.1e at point %d of %d (computed %s, expected %s), "
              "tolerance %.0e") % (differences[worst], worst + 1, len(differences),
                                   fixed(computed[worst], 12), fixed(expected[worst], 12),
                                   tolerance)
    return {"name": name, "passed": all(d <= tolerance for d in differences), "detail": detail}


def eigen_solver_checks():
    """The eigen-solver against two matrices whose spectra are known in closed form."""
    size = 6
    second_difference = [[2.0 if r == c else -1.0 if abs(r - c) == 1 else 0.0
                          for c in range(size)] for r in range(size)]
    known_real = [2.0 - 2.0 * math.cos(k * math.pi / (size + 1)) for k in range(1, size + 1)]

    # (a.sigma) (x) 1 + 1 (x) (b.sigma) has eigenvalues +-|a| +- |b|; here |a| = 3, |b| = 7.
    spin_a, spin_b = pauli_vector((1.0, 2.0, 2.0)), pauli_vector((2.0, 3.0, 6.0))
    hermitian = add(kron(spin_a, IDENTITY_2), kron(IDENTITY_2, spin_b))
    known_doubled = [-10.0, -10.0, -4.0, -4.0, 4.0, 4.0, 10.0, 10.0]

    return [
        check_curve("eigen-solver: Jacobi on the 6x6 second-difference matrix, "
                    "eigenvalues 2 - 2 cos(k pi/7)",
                    jacobi_eigenvalues(second_difference), known_real, TOLERANCE_EIGEN),
        check_curve("eigen-solver: complex Hermitian 4x4 through the real 8x8 embedding, "
                    "eigenvalues -10, -4, 4, 10, each twice",
                    jacobi_eigenvalues(real_embedding(hermitian)), known_doubled,
                    TOLERANCE_EIGEN),
    ]


def diagnostics_checks(label, found, expected):
    """One check per diagnostic; only the concurrence does not use the eigen-solver."""
    checks = []
    for quantity, expected_value in zip(TIER_QUANTITIES, expected):
        tolerance = TOLERANCE if quantity == "concurrence" else TOLERANCE_EIGEN
        checks.append(check_value("%s: %s" % (label, QUANTITY_NAMES[quantity]),
                                  found[quantity], expected_value, tolerance))
    return checks


def bell_mixture_checks():
    """The four diagnostics on a state for which none of them is degenerate.

    The state is a mixture of Bell states, with weights 0.6 on
    Psi+ = (|01> + |10>)/sqrt 2, 0.3 on Phi+ = (|00> + |11>)/sqrt 2 and 0.1 on
    Phi- = (|00> - |11>)/sqrt 2, after which qubit B is turned by a quarter
    turn about z. For Bell weights p the closed forms are
    I(A:B) = 2 ln 2 + sum p ln p, C = max(0, 2 p_max - 1), smallest eigenvalue
    of the partial transpose 1/2 - p_max, and T = diag(0.8, 0.4, -0.2) before
    the turn, so the largest CHSH value is 2 sqrt(0.8^2 + 0.4^2) = 1.789:
    entangled, yet below 2. The turn is a local unitary and changes none of
    these numbers, but it makes rho complex and T non-symmetric.

    The three tier states cannot tell the two largest eigenvalues of T^T T
    from any other pair, never use the |rho_23| branch of the X-state formula,
    and look the same when A and B are swapped. This state covers all three.
    """
    weights = (0.6, 0.3, 0.1)
    psi_plus = superpose(SQRT_HALF, KET_01, SQRT_HALF, KET_10)
    phi_minus = superpose(SQRT_HALF, KET_00, -SQRT_HALF, KET_11)
    rho = zeros(4)
    for weight, ket in zip(weights, (psi_plus, BELL, phi_minus)):
        rho = add(rho, scale(projector(ket), weight))
    quarter_turn = math.pi / 2.0
    turn_b = kron(IDENTITY_2, rotation(quarter_turn, Z_AXIS))
    rho = matmul(matmul(turn_b, rho), dagger(turn_b))

    t_x, t_y = 0.8, 0.4
    length = math.sqrt(t_x * t_x + t_y * t_y)
    expected = (2.0 * math.log(2.0) + sum(p * math.log(p) for p in weights),
                2.0 * max(weights) - 1.0, 0.5 - max(weights), 2.0 * length)
    # Settings that reach 2 sqrt(t_x^2 + t_y^2): A along x, A' along y; B and B' at equal
    # angles either side of x in the x-y plane, turned along with qubit B.
    b = rotate_vector((t_x / length, t_y / length, 0.0), Z_AXIS, quarter_turn)
    b_alt = rotate_vector((t_x / length, -t_y / length, 0.0), Z_AXIS, quarter_turn)

    label = "test state 0.6 Psi+ + 0.3 Phi+ + 0.1 Phi-, B turned"
    checks = diagnostics_checks(label, diagnostics(rho), expected)
    checks.append(check_value("%s: explicit settings reach that CHSH value" % label,
                              chsh_value(rho, X_AXIS, Y_AXIS, b, b_alt), 2.0 * length,
                              TOLERANCE))
    return checks


def mixed_product_check():
    """Entropy is additive over a product state, so I(A:B) = 0 even if both parts are mixed.

    The two qubits are given different entropies here; in every other state of
    this model S(A) = S(B).
    """
    rho = kron([[0.9, 0.0], [0.0, 0.1]], [[0.7, 0.0], [0.0, 0.3]])
    return [check_value("test state diag(0.9, 0.1) (x) diag(0.7, 0.3): mutual information",
                        mutual_information(rho), 0.0, TOLERANCE_EIGEN)]


def local_checks(local):
    checks = []
    for key, label, _, expected in LOCAL_STATES:
        concurrence = local["tracks"][key]["concurrence"]
        checks.append(check_curve(
            "(a) %s keeps C = %s through %d local unitaries"
            % (label, fixed(expected, 5), N_LOCAL_UNITARIES),
            concurrence, [expected] * len(concurrence), TOLERANCE))
    errors = local["rotation_errors"]
    checks.append(check_curve(
        "(a) each U_A (x) U_B turns the two Bloch vectors separately, by theta about n "
        "(Rodrigues' formula)", errors, [0.0] * len(errors), TOLERANCE))
    norms = [norm for key, _, _, _ in LOCAL_STATES for norm in local["tracks"][key]["norm"]]
    checks.append(check_curve("(a) the norm stays 1 for all three states at every step",
                              norms, [1.0] * len(norms), TOLERANCE))
    means = [local["tracks"][key]["overlap_mean"] for key, _, _, _ in LOCAL_STATES]
    checks.append(check_curve(
        "(a) the states really move: mean overlap with the start is 1/4, as for uniformly "
        "random local rotations (statistical, standard error 0.02)",
        means, [0.25] * len(means), OVERLAP_SAMPLING_TOLERANCE))
    return checks


def interaction_checks(curves):
    zeros_in_time = [0.0] * len(curves["t"])
    return [
        check_curve("(b) coupled: C(t) = |sin(2 J t)|",
                    curves["concurrence_coupled"], curves["concurrence_coupled_analytic"],
                    TOLERANCE),
        check_curve("(b) coupled: entropy of one qubit = binary entropy of cos^2(J t)",
                    curves["entropy_coupled"], curves["entropy_coupled_analytic"],
                    TOLERANCE_EIGEN),
        check_curve("(b) local field only: C(t) = 0",
                    curves["concurrence_local_field"], zeros_in_time, TOLERANCE),
        check_curve("(b) local field only: overlap with the start = cos^4(J t), "
                    "so the state does move",
                    curves["overlap_local_field"], curves["overlap_local_field_analytic"],
                    TOLERANCE),
        check_curve("(b) the norm stays 1 under both Hamiltonians",
                    curves["norm"], [1.0] * len(curves["norm"]), TOLERANCE),
    ]


def tier_checks(tiers):
    checks = [check_value("(c) shared-bit construction equals (|00><00| + |11><11|)/2, "
                          "largest entry of the difference",
                          tiers["mixture_error"], 0.0, TOLERANCE)]
    for key, label, expected, _ in TIER_STATES:
        checks += diagnostics_checks("(c) " + label, tiers["table"][key], expected)
    checks.append(check_curve(
        "(c) explicit measurement settings reach the CHSH maxima 2, 2, 2 sqrt 2",
        [tiers["table"][key]["chsh_explicit"] for key, _, _, _ in TIER_STATES],
        [expected[3] for _, _, expected, _ in TIER_STATES], TOLERANCE))
    return checks


# ----------------------------------------------------------------------
# Assembly, report and command line
# ----------------------------------------------------------------------

def parameters():
    return {
        "seed": SEED,
        "n_local_unitaries": N_LOCAL_UNITARIES,
        "local_unitary": "exp(-i theta n.sigma/2), n uniform on the sphere, "
                         "theta uniform in [0, 2 pi)",
        "coupling_J": COUPLING_J,
        "t_min": 0.0,
        "t_max": T_MAX,
        "n_times": N_TIMES,
        "basis_order": "00, 01, 10, 11 (qubit A first)",
        "units": "hbar = 1, entropies in nats",
        "tolerance": TOLERANCE,
        "tolerance_eigen": TOLERANCE_EIGEN,
    }


def headline_results(local, curves, tiers):
    results = {}
    for key, _, _, expected in LOCAL_STATES:
        track = local["tracks"][key]
        results["local_%s_concurrence_expected" % key] = expected
        results["local_%s_concurrence_min" % key] = min(track["concurrence"])
        results["local_%s_concurrence_max" % key] = max(track["concurrence"])
        results["local_%s_concurrence_max_drift" % key] = max(
            abs(c - expected) for c in track["concurrence"])
        results["local_%s_overlap_min" % key] = track["overlap_min"]
        results["local_%s_overlap_mean" % key] = track["overlap_mean"]

    concurrence = curves["concurrence_coupled"]
    peak = max(concurrence)
    first_peak = min(k for k, c in enumerate(concurrence) if c >= peak - 1e-12)
    results["coupled_concurrence_max"] = peak
    results["coupled_first_max_time"] = curves["t"][first_peak]
    results["coupled_entropy_max_nats"] = max(curves["entropy_coupled"])
    results["coupled_concurrence_max_error"] = max(
        abs(c - e) for c, e in zip(concurrence, curves["concurrence_coupled_analytic"]))
    results["local_field_concurrence_max"] = max(curves["concurrence_local_field"])
    results["local_field_overlap_min"] = min(curves["overlap_local_field"])

    for key, _, _, _ in TIER_STATES:
        row = tiers["table"][key]
        results["tier_%s_mutual_information_nats" % key] = row["mutual_information"]
        results["tier_%s_concurrence" % key] = row["concurrence"]
        results["tier_%s_min_eig_partial_transpose" % key] = row["min_eig_partial_transpose"]
        results["tier_%s_chsh_max" % key] = row["chsh_max"]
    return results


def plot_series(local, curves, tiers):
    series = {"step": list(range(N_LOCAL_UNITARIES + 1))}
    for key, _, _, _ in LOCAL_STATES:
        series["concurrence_%s" % key] = local["tracks"][key]["concurrence"]
        series["overlap_%s" % key] = local["tracks"][key]["overlap"]
    for name in ("t", "concurrence_coupled", "concurrence_coupled_analytic", "entropy_coupled",
                 "entropy_coupled_analytic", "concurrence_local_field", "overlap_local_field",
                 "overlap_local_field_analytic"):
        series[name] = curves[name]
    series["tier_names"] = [label for _, label, _, _ in TIER_STATES]
    for quantity in TIER_QUANTITIES:
        series["tier_%s" % quantity] = [tiers["table"][key][quantity]
                                        for key, _, _, _ in TIER_STATES]
    return series


def run_model():
    local = run_local_unitaries()
    curves = run_interaction()
    tiers = run_three_tiers()
    checks = (eigen_solver_checks() + bell_mixture_checks() + mixed_product_check()
              + local_checks(local) + interaction_checks(curves) + tier_checks(tiers))
    return {
        "model": MODEL,
        "title": TITLE,
        "claim": " ".join(CLAIM_LINES),
        "params": parameters(),
        "results": headline_results(local, curves, tiers),
        "series": plot_series(local, curves, tiers),
        "checks": checks,
        "all_passed": all(check["passed"] for check in checks),
    }


def local_table(results):
    lines = [
        "(a) %d random local unitaries U_A (x) U_B, applied one after another" % N_LOCAL_UNITARIES,
        "    C = 2|ad - bc| after every step; drift = largest |C - expected| (rounding only);",
        "    overlap = |<start|state>|^2 over the later states (1/4 on average for uniformly",
        "    random local rotations)",
        "",
        "  %-30s %10s %10s %10s %9s %11s %12s" % (
            "starting state", "C expected", "C min", "C max", "drift", "overlap min",
            "overlap mean"),
    ]
    for key, label, _, _ in LOCAL_STATES:
        lines.append("  %-30s %10s %10s %10s %9.1e %11s %12s" % (
            label,
            fixed(results["local_%s_concurrence_expected" % key]),
            fixed(results["local_%s_concurrence_min" % key]),
            fixed(results["local_%s_concurrence_max" % key]),
            results["local_%s_concurrence_max_drift" % key],
            fixed(results["local_%s_overlap_min" % key]),
            fixed(results["local_%s_overlap_mean" % key])))
    return lines


def interaction_table(series, results):
    lines = [
        "(b) |++> under H = J sz(x)sz (coupled) and under H = J (sz(x)1 + 1(x)sz) (local field)",
        "    J = %s; every 5th of the %d times; S_A = entropy of qubit A in nats"
        % (COUPLING_J, N_TIMES),
        "",
        "  %8s %11s %11s %11s %11s %15s" % (
            "t", "C coupled", "|sin 2Jt|", "S_A coupled", "C local", "overlap local"),
    ]
    for k in range(0, N_TIMES, 5):
        lines.append("  %8s %11s %11s %11s %11s %15s" % (
            fixed(series["t"][k], 4),
            fixed(series["concurrence_coupled"][k]),
            fixed(series["concurrence_coupled_analytic"][k]),
            fixed(series["entropy_coupled"][k]),
            fixed(series["concurrence_local_field"][k]),
            fixed(series["overlap_local_field"][k])))
    lines += [
        "",
        "    coupled: largest C = %s, first reached at t = %s (pi/(4J) = %s);"
        % (fixed(results["coupled_concurrence_max"]), fixed(results["coupled_first_max_time"]),
           fixed(math.pi / (4.0 * COUPLING_J))),
        "    largest S_A = %s nats (ln 2 = %s)"
        % (fixed(results["coupled_entropy_max_nats"]), fixed(math.log(2.0))),
    ]
    return lines


def tier_table(results):
    lines = [
        "(c) Three tiers",
        "    PT = partial transpose; a CHSH value above 2 has no local hidden-variable account",
        "",
        "  %-20s %12s %12s %11s %9s  %s" % (
            "state", "I(A:B) nats", "concurrence", "min eig PT", "max CHSH", "tier"),
    ]
    for key, label, _, _ in TIER_STATES:
        mutual_info = results["tier_%s_mutual_information_nats" % key]
        min_eig = results["tier_%s_min_eig_partial_transpose" % key]
        lines.append("  %-20s %12s %12s %11s %9s  %s" % (
            label, fixed(mutual_info), fixed(results["tier_%s_concurrence" % key]),
            fixed(min_eig), fixed(results["tier_%s_chsh_max" % key]),
            tier_of(mutual_info, min_eig)))
    return lines


def format_report(outcome):
    checks = outcome["checks"]
    lines = ["%s - %s" % (outcome["model"], outcome["title"]), ""]
    lines.extend(CLAIM_LINES)
    lines += ["", "Parameters"]
    lines.extend("  %-18s %s" % (name, value) for name, value in outcome["params"].items())
    lines.append("")
    lines.extend(local_table(outcome["results"]))
    lines.append("")
    lines.extend(interaction_table(outcome["series"], outcome["results"]))
    lines.append("")
    lines.extend(tier_table(outcome["results"]))
    lines += ["", "Checks"]
    for check in checks:
        lines.append("  %s  %s" % ("PASS" if check["passed"] else "FAIL", check["name"]))
        lines.append("        %s" % check["detail"])
    lines.append("  %d of %d checks passed"
                 % (sum(1 for check in checks if check["passed"]), len(checks)))
    lines += ["", "What this does not show"]
    lines.extend("  " + line for line in NOT_SHOWN_LINES)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="%s: %s" % (MODEL, TITLE))
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the plain-text report")
    arguments = parser.parse_args()
    outcome = run_model()
    if arguments.json:
        print(json.dumps(outcome, allow_nan=False))
    else:
        print(format_report(outcome))
    return 0 if outcome["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
