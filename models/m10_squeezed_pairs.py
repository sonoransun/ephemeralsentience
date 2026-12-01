#!/usr/bin/env python3
"""m10 - Entanglement made by linear dynamics has an exact classical phase-space
model.

Claim
-----
A quadratic ("linear") Hamiltonian that creates pairs, H = i g (a+ b+ - a b),
turns the two-mode vacuum into a two-mode squeezed state.  This is the state of
laboratory "entangled ensembles" in collective variables, and of each pair of
opposite-momentum modes of primordial perturbations after cosmic inflation.  It
is entangled, and its entanglement entropy grows without limit.  Yet its Wigner
function is a positive Gaussian, so a classical ensemble of phase-space points
moved by the same linear map reproduces every quadrature statistic, and
sign-binned quadrature measurements never violate a Bell inequality.

Model
-----
hbar = 1, quadratures x = (a + a+)/sqrt 2, p = (a - a+)/(i sqrt 2), so [x, p] = i
and the vacuum variance of every quadrature is 1/2.  Phase-space order
xi = (x_a, p_a, x_b, p_b), symplectic form Omega = [[0, 1], [-1, 0]] on each mode.
Written in quadratures the Hamiltonian is

    H = i g (a+ b+ - a b) = g (x_a p_b + x_b p_a),

a quadratic form, so Heisenberg's equations are the same linear equations as
Hamilton's: d/dt (x_a, p_a, x_b, p_b) = g (x_b, -p_b, x_a, -p_a).  With r = g t
(the squeezing parameter; g = 1 so r is also the time) the solution is

    x_a -> x_a cosh r + x_b sinh r,   p_a -> p_a cosh r - p_b sinh r,

and the same with a and b exchanged.  The covariance matrix,
sigma_jk = <{xi_j, xi_k}>/2 - <xi_j><xi_k>, starts at I/2 and becomes

    sigma(r) = (1/2) [[c, 0, s, 0], [0, c, 0, -s], [s, 0, c, 0], [0, -s, 0, c]],

with c = cosh 2r and s = sinh 2r.  In the Fock basis the state is
|psi(r)> = (1/cosh r) sum_n tanh^n r |n, n>.

Quantities (entropies in nats)
------------------------------
Local symplectic eigenvalue  nu = sqrt(det sigma_a) = (1/2) cosh 2r.
Entanglement entropy         S = (nu + 1/2) ln(nu + 1/2) - (nu - 1/2) ln(nu - 1/2)
                               = cosh^2 r ln cosh^2 r - sinh^2 r ln sinh^2 r.
  For large r, with q = exp(-2r),
      S = 2r + 1 - 2 ln 2 + sum_k 2 q^(2k) / ((2k - 1) 2k (2k + 1))
        = 2r + 1 - 2 ln 2 + q^2/3 + q^4/30 + q^6/105 + ...
  (derived in entropy_large_r_correction).  The cosh/sinh form above cancels in
  floating point (error about 2e-11 at r = 5, 5e-7 at r = 10, no correct digits
  from r ~ 18 on), so the script evaluates the algebraically identical
  S = 2 ln cosh r + sinh^2 r ln(1 + 1/sinh^2 r).
Logarithmic negativity       E_N = max(0, -ln(2 nu~_-)) = 2r, where nu~_- is the
  smaller symplectic eigenvalue of the partially transposed covariance matrix
  (p_b -> -p_b).
EPR variances                Var(x_a - x_b) = Var(p_a + p_b) = exp(-2r).  Their
  sum (Duan et al.) is at least 2 for every separable state; here it is
  2 exp(-2r) < 2 for every r > 0.

Classical ensemble: 200,000 seeded points drawn from N(0, I/2) (the vacuum
Wigner function) are moved by the linear map at r = 1; their covariance and EPR
variances are compared with the exact ones.

Bell test with quadratures: A = sign(x_a cos t + p_a sin t),
B = sign(x_b cos u + p_b sin u).  For a zero-mean Gaussian (Sheppard's formula)
E(t, u) = (2/pi) asin(rho), where rho is the correlation coefficient of the two
quadratures, here rho = tanh(2r) cos(t + u).  CHSH = E(t1,u1) + E(t1,u2)
+ E(t2,u1) - E(t2,u2) is maximised over all four angles on a grid of multiples of
pi/12.

Independent cross-checks used
-----------------------------
- The map is compared with exp(r K), K = Omega Hess(H), summed as a Taylor
  series: an independent solution of Hamilton's equations.
- The map is checked to be symplectic (S Omega S^T = Omega).
- The quantum state is evolved directly in Fock space: the Schroedinger
  equation dc_n/dr = n c_{n-1} - (n + 1) c_{n+1} on the |n, n> ladder, by RK4.
  From its amplitudes: Schmidt coefficients, entropy -sum c_n^2 ln c_n^2,
  E_N = 2 ln sum |c_n| (pure state), and <n> + 1/2 = Var(x_a).
- Symplectic eigenvalues are found two ways: from the Serafini invariants and
  by Williamson's theorem with a Jacobi eigen-solver (eigenvalues of
  sigma^{1/2} Omega^T sigma Omega sigma^{1/2} are the squared symplectic
  eigenvalues).
- The arcsine correlation is checked by Monte Carlo on the classical ensemble.
- CHSH is bounded by 2 for any local model, and (rigorous lower bound, see
  bell_deficit_bound) the grid maximum must be within (8/pi)(1 - tanh 2r) of 2.

Exact and approximate
---------------------
Exact (to double-precision rounding): the linear map, covariance matrices,
symplectic eigenvalues, entropies, E_N, EPR variances, the arcsine correlations
and the CHSH grid.  Approximate: the Taylor series for exp(r K) (60 terms,
truncation far below rounding), the Fock-space evolution (cutoff 700 quanta per
mode, RK4 with step 1/800; amplitude errors below 1e-11 for r <= 2, and below
1e-10 in sums weighted by n such as <n>),
the Jacobi eigen-solver (rounding level; relative accuracy of the smallest
partially transposed eigenvalue degrades as exp(8r) times rounding), and the
Monte Carlo estimates (statistical errors about 0.006 for covariance entries,
0.3 % for EPR variances and 0.002 for correlations, so the 0.03, 3 % and 0.01
tolerances are about five standard errors or more).

Limitations
-----------
Only Gaussian states and quadrature measurements: the same state does violate
Bell inequalities under non-Gaussian measurements (photon-number parity, for
instance), which this script does not compute.  Nothing here models inflation,
loss or decoherence of the pairs; the "classical ensemble" reproduces quadrature
statistics only.

Usage
-----
    python3 models/m10_squeezed_pairs.py          text report
    python3 models/m10_squeezed_pairs.py --json   one JSON object

Exit code 0 if every self-check passes, 1 otherwise.  Runs in a few seconds.
"""

import argparse
import json
import math
import random
import sys

MODEL = "m10"
TITLE = "Entanglement made by linear dynamics has an exact classical phase-space model"
CLAIM = ("A quadratic (linear) Hamiltonian that creates pairs, H = i g (a+ b+ - a b), turns the "
         "vacuum into a two-mode squeezed state, the state of laboratory entangled ensembles in "
         "collective variables and of opposite-momentum mode pairs after inflation. It is "
         "entangled, with entropy growing without limit. Yet its Wigner function is a positive "
         "Gaussian, so a classical ensemble of phase-space points moved by the same linear map "
         "reproduces every quadrature statistic, and sign-binned quadrature measurements never "
         "violate a Bell inequality.")
NOT_SHOWN_LINES = [
    "- That the state cannot violate a Bell inequality under non-Gaussian measurements:",
    "  it can (for example with photon-number parity), as the write-up cites.",
    "- A model of inflation, or anything about loss or decoherence of the pairs.",
    "- That the classical ensemble reproduces non-quadrature statistics (photon counts).",
]

# ------------------------------------------------------------------ parameters

R_TABLE = [0.0, 0.25, 0.5, 1.0, 1.5, 2.0]   # squeezing r = g t for the main table
R_LARGE = [5.0, 50.0, 100.0]                # large r: entropy and its asymptotic form
R_SERIES_END = 3.0                          # plotting series r = 0, 0.05, ..., 3
R_SERIES_STEPS = 60
SAMPLES = 200000                            # classical ensemble size
SEED = 1010
R_SAMPLE = 1.0                              # squeezing of the classical ensemble
R_BELL = [0.5, 1.0, 2.0, 5.0]
ANGLE_DIVISIONS = 24                        # Bell angles k pi / 12, k = 0 .. 23
MC_EXTRA_ANGLES = [(0.0, 0.0), (math.pi / 12, math.pi / 3), (math.pi / 4, math.pi / 4),
                   (math.pi / 2, math.pi / 2)]
TAYLOR_TERMS = 60
FOCK_CUTOFF = 700                           # Fock states |n, n> with n < FOCK_CUTOFF
FOCK_STEPS_PER_UNIT = 800                   # RK4 steps per unit of r
JACOBI_MAX_SWEEPS = 50

TOLERANCE = 1e-12                 # closed forms computed two ways
NEGATIVITY_TOLERANCE = 1e-10      # E_N from symplectic invariants
WILLIAMSON_TOLERANCE = 1e-9       # Jacobi route; smallest PT eigenvalue squared ~ exp(-4r)/4
FOCK_TOLERANCE = 1e-9             # RK4 Fock-space evolution
COVARIANCE_SAMPLE_TOLERANCE = 0.03    # absolute; standard errors are <= 0.006
EPR_SAMPLE_RELATIVE_TOLERANCE = 0.03  # relative; standard error is 0.32 %
CORRELATION_SAMPLE_TOLERANCE = 0.01   # absolute; standard errors are <= 0.0023
LOCAL_BOUND = 2.0
CHSH_TOLERANCE = 1e-12

OMEGA = [[0.0, 1.0, 0.0, 0.0],
         [-1.0, 0.0, 0.0, 0.0],
         [0.0, 0.0, 0.0, 1.0],
         [0.0, 0.0, -1.0, 0.0]]
LABELS = ["x_a", "p_a", "x_b", "p_b"]


# ------------------------------------------------------------- small matrices
# math.fsum is correctly rounded, so results do not depend on the Python version.

def matmul(a, b):
    return [[math.fsum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def transpose(a):
    return [list(column) for column in zip(*a)]


def identity(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def max_abs_difference(a, b):
    return max(abs(x - y) for row_a, row_b in zip(a, b) for x, y in zip(row_a, row_b))


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def block(m, row, col):
    """2x2 block (row, col) of a 4x4 matrix; block 0 is mode a, block 1 is mode b."""
    return [[m[2 * row + i][2 * col + j] for j in range(2)] for i in range(2)]


def det(matrix):
    """Determinant by Gaussian elimination with partial pivoting."""
    a = [row[:] for row in matrix]
    n = len(a)
    result = 1.0
    for col in range(n):
        pivot = max(range(col, n), key=lambda i: abs(a[i][col]))
        if a[pivot][col] == 0.0:
            return 0.0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            result = -result
        result *= a[col][col]
        for i in range(col + 1, n):
            factor = a[i][col] / a[col][col]
            for j in range(col, n):
                a[i][j] -= factor * a[col][j]
    return result


def jacobi_eigen(matrix):
    """Eigenvalues and eigenvectors (columns of V) of a real symmetric matrix."""
    a = [row[:] for row in matrix]
    n = len(a)
    v = identity(n)
    for _ in range(JACOBI_MAX_SWEEPS):
        off = math.fsum(a[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off == 0.0:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if a[p][q] == 0.0:
                    continue
                # Rotation in the (p, q) plane with tan(2 theta) = 2 a_pq / (a_qq - a_pp).
                theta = 0.5 * math.atan2(2.0 * a[p][q], a[q][q] - a[p][p])
                c, s = math.cos(theta), math.sin(theta)
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - s * a[k][q], s * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - s * a[q][k], s * a[p][k] + c * a[q][k]
                for k in range(n):
                    v[k][p], v[k][q] = c * v[k][p] - s * v[k][q], s * v[k][p] + c * v[k][q]
                a[p][q] = a[q][p] = 0.0
    return [a[i][i] for i in range(n)], v


def symmetric_sqrt(matrix):
    """Square root of a symmetric positive definite matrix, V diag(sqrt lambda) V^T."""
    values, v = jacobi_eigen(matrix)
    n = len(matrix)
    return [[math.fsum(v[i][k] * math.sqrt(values[k]) * v[j][k] for k in range(n))
             for j in range(n)] for i in range(n)]


# ------------------------------------------------------------ the linear map

def squeezing_map(r):
    """The Heisenberg (= Hamilton) map xi -> S xi of the pair-creating Hamiltonian at r = g t."""
    ch, sh = math.cosh(r), math.sinh(r)
    return [[ch, 0.0, sh, 0.0],
            [0.0, ch, 0.0, -sh],
            [sh, 0.0, ch, 0.0],
            [0.0, -sh, 0.0, ch]]


def hamiltonian_hessian(g=1.0):
    """H = g (x_a p_b + x_b p_a) = (1/2) xi^T M xi; returns M."""
    m = [[0.0] * 4 for _ in range(4)]
    m[0][3] = m[3][0] = g       # x_a p_b
    m[2][1] = m[1][2] = g       # x_b p_a
    return m


def map_from_hamilton_equations(r):
    """exp(r K) with K = Omega M (Hamilton's equations d xi/dt = Omega grad H), Taylor series."""
    k = matmul(OMEGA, hamiltonian_hessian())
    total = identity(4)
    term = identity(4)
    for n in range(1, TAYLOR_TERMS):
        term = [[r * entry / n for entry in row] for row in matmul(term, k)]
        total = [[total[i][j] + term[i][j] for j in range(4)] for i in range(4)]
    return total


def covariance_from_map(r):
    """sigma(r) = S sigma(0) S^T with the vacuum sigma(0) = I/2."""
    s = squeezing_map(r)
    vacuum = [[0.5 * entry for entry in row] for row in identity(4)]
    return matmul(matmul(s, vacuum), transpose(s))


def covariance_closed_form(r):
    c, s = math.cosh(2.0 * r), math.sinh(2.0 * r)
    return [[0.5 * c, 0.0, 0.5 * s, 0.0],
            [0.0, 0.5 * c, 0.0, -0.5 * s],
            [0.5 * s, 0.0, 0.5 * c, 0.0],
            [0.0, -0.5 * s, 0.0, 0.5 * c]]


def partial_transpose(sigma):
    """Partial transposition of mode b is the reflection p_b -> -p_b."""
    flip = [1.0, 1.0, 1.0, -1.0]
    return [[flip[i] * sigma[i][j] * flip[j] for j in range(4)] for i in range(4)]


def quadrature_variance(sigma, weights):
    """Var(w . xi) = w^T sigma w."""
    return math.fsum(weights[i] * sigma[i][j] * weights[j] for i in range(4) for j in range(4))


# --------------------------------------------------- symplectic eigenvalues

def local_symplectic_eigenvalue(sigma):
    return math.sqrt(det2(block(sigma, 0, 0)))


def symplectic_eigenvalues_from_invariants(sigma):
    """Two-mode symplectic eigenvalues (nu_-, nu_+) from Delta = det A + det B + 2 det C.

    nu_pm^2 are the roots of z^2 - Delta z + det sigma = 0.  The smaller root is taken as
    det sigma / (larger root), which avoids the cancellation in Delta - sqrt(...).
    """
    delta = (det2(block(sigma, 0, 0)) + det2(block(sigma, 1, 1))
             + 2.0 * det2(block(sigma, 0, 1)))
    determinant = det(sigma)
    # The discriminant is zero when nu_- = nu_+ (for example the vacuum); clip rounding below 0.
    larger = 0.5 * (delta + math.sqrt(max(0.0, delta * delta - 4.0 * determinant)))
    return math.sqrt(determinant / larger), math.sqrt(larger)


def symplectic_eigenvalues_williamson(sigma):
    """All four symplectic eigenvalues, ascending, via a Jacobi eigen-solver.

    sigma^{1/2} Omega^T sigma Omega sigma^{1/2} is symmetric and similar to
    -(sigma Omega)^2, whose eigenvalues are the squared symplectic eigenvalues.
    """
    root = symmetric_sqrt(sigma)
    inner = matmul(matmul(transpose(OMEGA), sigma), OMEGA)
    values, _ = jacobi_eigen(matmul(matmul(root, inner), root))
    return sorted(math.sqrt(value) for value in values)


def log_negativity(smallest_pt_eigenvalue):
    return max(0.0, -math.log(2.0 * smallest_pt_eigenvalue))


# ---------------------------------------------------------------- entropies

def x_log_x(x):
    return 0.0 if x <= 0.0 else x * math.log(x)


def entropy_from_nu(nu):
    """Von Neumann entropy of a one-mode Gaussian state with symplectic eigenvalue nu."""
    return x_log_x(nu + 0.5) - x_log_x(nu - 0.5)


def entropy_cosh_sinh(r):
    """S = cosh^2 r ln cosh^2 r - sinh^2 r ln sinh^2 r, evaluated as written."""
    return x_log_x(math.cosh(r) ** 2) - x_log_x(math.sinh(r) ** 2)


def entropy_stable(r):
    """The same S written as 2 ln cosh r + n ln(1 + 1/n), n = sinh^2 r: no cancellation."""
    n = math.sinh(r) ** 2
    if n == 0.0:
        return 0.0
    return 2.0 * math.log(math.cosh(r)) + n * math.log1p(1.0 / n)


def entropy_large_r(r):
    return 2.0 * r + 1.0 - 2.0 * math.log(2.0)


def entropy_large_r_correction(r):
    """S - (2r + 1 - 2 ln 2) = q^2/3 + q^4/30 + q^6/105 + ...,  q = exp(-2r).

    Derivation: with q = exp(-2r), cosh^2 r = (1 + q)^2 / (4q) and sinh^2 r = (1 - q)^2 / (4q),
    so S = (2r - 2 ln 2) + [f(q) - f(-q)] / (2q) with f(q) = (1 + q)^2 ln(1 + q), and the odd
    part of f is q + q^3/3 + q^5/30 + q^7/105 + ..., i.e. the coefficient of q^(2k) in S is
    2 / ((2k - 1) 2k (2k + 1)).  The terms from k = 3 on sum to at most
    q^6 (2 ln 2 - 1 - 1/3 - 1/30) = 0.0196 q^6 < q^6/50 (all terms positive; value at q = 1).
    """
    q = math.exp(-2.0 * r)
    return q ** 2 / 3.0 + q ** 4 / 30.0


# ------------------------------------------------- Fock-space Schroedinger

def fock_derivative(c):
    """dc_n/dr = n c_{n-1} - (n + 1) c_{n+1} for |psi> = sum c_n |n, n>, H/g = i(a+b+ - ab)."""
    size = len(c)
    out = [0.0] * size
    for n in range(size):
        lower = n * c[n - 1] if n > 0 else 0.0
        upper = (n + 1) * c[n + 1] if n + 1 < size else 0.0
        out[n] = lower - upper
    return out


def fock_evolution(r_values):
    """RK4 from the vacuum; returns {r: amplitudes} at each requested r (multiples of the step)."""
    h = 1.0 / FOCK_STEPS_PER_UNIT
    targets = {int(round(r * FOCK_STEPS_PER_UNIT)): r for r in r_values}
    c = [0.0] * FOCK_CUTOFF
    c[0] = 1.0
    snapshots = {}
    for step in range(max(targets) + 1):
        if step in targets:
            snapshots[targets[step]] = c[:]
        if step == max(targets):
            break
        k1 = fock_derivative(c)
        k2 = fock_derivative([x + 0.5 * h * d for x, d in zip(c, k1)])
        k3 = fock_derivative([x + 0.5 * h * d for x, d in zip(c, k2)])
        k4 = fock_derivative([x + h * d for x, d in zip(c, k3)])
        c = [x + h / 6.0 * (d1 + 2.0 * d2 + 2.0 * d3 + d4)
             for x, d1, d2, d3, d4 in zip(c, k1, k2, k3, k4)]
    return snapshots


def fock_quantities(c):
    """Norm, entanglement entropy, E_N and <n> from the Schmidt amplitudes c_n."""
    schmidt = [x * x for x in c]
    return {
        "norm": math.fsum(schmidt),
        "entropy": 0.0 - math.fsum(x_log_x(p) for p in schmidt),
        "log_negativity": 2.0 * math.log(math.fsum(abs(x) for x in c)),
        "mean_quanta": math.fsum(n * p for n, p in enumerate(schmidt)),
    }


def fock_amplitude_error(c, r):
    """Largest |c_n - tanh^n r / cosh r| over the ladder."""
    t, first = math.tanh(r), 1.0 / math.cosh(r)
    return max(abs(x - first * t ** n) for n, x in enumerate(c))


# ------------------------------------------------------- classical ensemble

def sample_ensemble(r):
    """SAMPLES points from the vacuum Wigner function N(0, I/2), moved by the linear map."""
    rng = random.Random(SEED)
    width = math.sqrt(0.5)
    s = squeezing_map(r)
    points = []
    for _ in range(SAMPLES):
        xi = [rng.gauss(0.0, width) for _ in range(4)]
        points.append([math.fsum(s[i][j] * xi[j] for j in range(4)) for i in range(4)])
    return points


def sample_covariance(points):
    columns = list(zip(*points))
    means = [math.fsum(column) / len(column) for column in columns]
    centred = [[value - mean for value in column] for column, mean in zip(columns, means)]
    count = len(points)
    return [[math.fsum(x * y for x, y in zip(centred[i], centred[j])) / (count - 1)
             for j in range(4)] for i in range(4)]


def sample_variance(values):
    mean = math.fsum(values) / len(values)
    return math.fsum((v - mean) ** 2 for v in values) / (len(values) - 1)


def sign(value):
    return 1.0 if value >= 0.0 else -1.0


def sampled_correlation(points, t, u):
    """Monte Carlo <sign(x_a cos t + p_a sin t) sign(x_b cos u + p_b sin u)>."""
    ct, st, cu, su = math.cos(t), math.sin(t), math.cos(u), math.sin(u)
    return math.fsum(sign(p[0] * ct + p[1] * st) * sign(p[2] * cu + p[3] * su)
                     for p in points) / len(points)


# --------------------------------------------------------------- Bell test

def quadrature_weights(mode, angle):
    w = [0.0] * 4
    w[2 * mode], w[2 * mode + 1] = math.cos(angle), math.sin(angle)
    return w


def quadrature_correlation_coefficient(sigma, t, u):
    """rho of X = x_a cos t + p_a sin t and Y = x_b cos u + p_b sin u, from sigma."""
    wa, wb = quadrature_weights(0, t), quadrature_weights(1, u)
    covariance = math.fsum(wa[i] * sigma[i][j] * wb[j] for i in range(4) for j in range(4))
    return covariance / math.sqrt(quadrature_variance(sigma, wa) * quadrature_variance(sigma, wb))


def sign_correlation(rho):
    """Sheppard: <sign X sign Y> = (2/pi) asin(rho) for zero-mean jointly Gaussian X, Y."""
    return 2.0 / math.pi * math.asin(max(-1.0, min(1.0, rho)))


def chsh_grid_maximum(sigma):
    """Max |CHSH| over t1, t2, u1, u2 in multiples of 2 pi / ANGLE_DIVISIONS."""
    angles = [2.0 * math.pi * k / ANGLE_DIVISIONS for k in range(ANGLE_DIVISIONS)]
    e = [[sign_correlation(quadrature_correlation_coefficient(sigma, t, u)) for u in angles]
         for t in angles]
    best, best_setting = -1.0, None
    n = ANGLE_DIVISIONS
    for i1 in range(n):
        for i2 in range(n):
            for j1 in range(n):
                for j2 in range(n):
                    value = e[i1][j1] + e[i1][j2] + e[i2][j1] - e[i2][j2]
                    if abs(value) > best:
                        best, best_setting = abs(value), (i1, i2, j1, j2)
    return best, [angles[k] for k in best_setting]


def bell_deficit_bound(r):
    """Rigorous upper bound on 2 - max CHSH, from the setting (t1, t2, u1, u2) = (0, pi/2, -pi/4, pi/4).

    There t + u = -pi/4, pi/4, pi/4, 3pi/4.  At rho -> 1, E = (2/pi) asin(cos theta) is the
    triangle wave 1 - 2|theta|/pi and CHSH = 2 exactly.  With rho = T cos theta, T = tanh 2r < 1,
    each of the four terms differs from it by at most (2/pi)(1 - T)|cos theta|/|sin theta|
    = (2/pi)(1 - T) (mean-value theorem on asin, whose slope on [0, 1/sqrt 2] is at most
    sqrt 2), so 2 - CHSH <= (8/pi)(1 - tanh 2r).
    """
    return 8.0 / math.pi * (1.0 - math.tanh(2.0 * r))


# ---------------------------------------------------------------------- checks

def make_check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def check_max_difference(name, computed, expected, tolerance):
    worst = max(abs(c - e) for c, e in zip(computed, expected))
    detail = "max |computed - expected| = %.3e over %d values (tolerance %.0e)" % (
        worst, len(computed), tolerance)
    return make_check(name, len(computed) == len(expected) and worst <= tolerance, detail)


# ------------------------------------------------------- part 1: the state

def part_state():
    """Covariance, symplectic eigenvalues, entropy, E_N and EPR variances on R_TABLE."""
    rows = []
    map_symplectic_error, map_hamilton_error, covariance_error = [], [], []
    pure_eigenvalues, sigma_eigenvalues, sigma_expected = [], [], []
    for r in R_TABLE:
        s = squeezing_map(r)
        map_symplectic_error.append(max_abs_difference(matmul(matmul(s, OMEGA), transpose(s)),
                                                       OMEGA))
        map_hamilton_error.append(max_abs_difference(s, map_from_hamilton_equations(r)))
        sigma = covariance_from_map(r)
        covariance_error.append(max_abs_difference(sigma, covariance_closed_form(r)))
        pure_eigenvalues += symplectic_eigenvalues_williamson(sigma)
        sigma_eigenvalues += sorted(jacobi_eigen(sigma)[0])
        sigma_expected += [0.5 * math.exp(-2.0 * r)] * 2 + [0.5 * math.exp(2.0 * r)] * 2

        nu = local_symplectic_eigenvalue(sigma)
        pt = partial_transpose(sigma)
        pt_invariant = symplectic_eigenvalues_from_invariants(pt)[0]
        pt_williamson = symplectic_eigenvalues_williamson(pt)[0]
        epr_x = quadrature_variance(sigma, [1.0, 0.0, -1.0, 0.0])
        epr_p = quadrature_variance(sigma, [0.0, 1.0, 0.0, 1.0])
        rows.append({
            "r": r,
            "nu": nu,
            "entropy_from_nu": entropy_from_nu(nu),
            "entropy_cosh_sinh": entropy_cosh_sinh(r),
            "entropy_stable": entropy_stable(r),
            "pt_nu_minus": pt_invariant,
            "log_negativity": log_negativity(pt_invariant),
            "log_negativity_williamson": log_negativity(pt_williamson),
            "var_x_minus": epr_x,
            "var_p_plus": epr_p,
            "duan_sum": epr_x + epr_p,
            "var_x_a": sigma[0][0],
        })

    fock = fock_evolution(R_TABLE)
    for row in rows:
        c = fock[row["r"]]
        quantities = fock_quantities(c)
        row["fock_entropy"] = quantities["entropy"]
        row["fock_log_negativity"] = quantities["log_negativity"]
        row["fock_mean_quanta"] = quantities["mean_quanta"]
        row["fock_norm"] = quantities["norm"]
        row["fock_amplitude_error"] = fock_amplitude_error(c, row["r"])

    r_list = [row["r"] for row in rows]
    entangled = [row for row in rows if row["r"] > 0.0]
    checks = [
        make_check("map is symplectic: S Omega S^T = Omega (a canonical, unitary evolution)",
                   max(map_symplectic_error) <= TOLERANCE,
                   "max |S Omega S^T - Omega| = %.3e over r = %s (tolerance %.0e)"
                   % (max(map_symplectic_error), r_list, TOLERANCE)),
        make_check("cosh/sinh map equals exp(r Omega Hess H) from Hamilton's equations",
                   max(map_hamilton_error) <= TOLERANCE,
                   "max entry difference = %.3e over r = %s (tolerance %.0e)"
                   % (max(map_hamilton_error), r_list, TOLERANCE)),
        make_check("covariance S sigma(0) S^T equals the closed form sigma(r)",
                   max(covariance_error) <= TOLERANCE,
                   "max entry difference = %.3e over r = %s (tolerance %.0e)"
                   % (max(covariance_error), r_list, TOLERANCE)),
        check_max_difference(
            "Wigner function is a positive Gaussian: eigenvalues of sigma = exp(+-2r)/2 > 0",
            sigma_eigenvalues, sigma_expected, TOLERANCE),
        check_max_difference(
            "pure state: all global symplectic eigenvalues (Williamson, Jacobi) equal 1/2",
            pure_eigenvalues, [0.5] * len(pure_eigenvalues), WILLIAMSON_TOLERANCE),
        check_max_difference("local symplectic eigenvalue sqrt(det sigma_a) = (1/2) cosh 2r",
                             [row["nu"] for row in rows],
                             [0.5 * math.cosh(2.0 * r) for r in r_list], TOLERANCE),
        check_max_difference("entropy from nu equals cosh^2 ln cosh^2 - sinh^2 ln sinh^2",
                             [row["entropy_from_nu"] for row in rows],
                             [row["entropy_cosh_sinh"] for row in rows], TOLERANCE),
        check_max_difference("E_N from the partially transposed symplectic eigenvalue = 2r",
                             [row["log_negativity"] for row in rows],
                             [2.0 * r for r in r_list], NEGATIVITY_TOLERANCE),
        check_max_difference("second method: E_N via Williamson/Jacobi on the PT matrix = 2r",
                             [row["log_negativity_williamson"] for row in rows],
                             [2.0 * r for r in r_list], WILLIAMSON_TOLERANCE),
        check_max_difference("Duan sum Var(x_a - x_b) + Var(p_a + p_b) = 2 exp(-2r)",
                             [row["duan_sum"] for row in rows],
                             [2.0 * math.exp(-2.0 * r) for r in r_list], TOLERANCE),
        make_check("Duan sum is below the separable bound 2 for every r > 0",
                   all(row["duan_sum"] < 2.0 for row in entangled)
                   and abs(rows[0]["duan_sum"] - 2.0) <= TOLERANCE,
                   "sums %s for r = %s; vacuum (r = 0) sum %.15f"
                   % (", ".join("%.6f" % row["duan_sum"] for row in entangled),
                      [row["r"] for row in entangled], rows[0]["duan_sum"])),
        make_check("Fock-space Schroedinger evolution gives c_n = tanh^n r / cosh r, norm 1",
                   max(row["fock_amplitude_error"] for row in rows) <= FOCK_TOLERANCE
                   and max(abs(row["fock_norm"] - 1.0) for row in rows) <= FOCK_TOLERANCE,
                   "max |c_n - formula| = %.3e, max |norm - 1| = %.3e (tolerance %.0e, "
                   "cutoff %d, RK4 step 1/%d)"
                   % (max(row["fock_amplitude_error"] for row in rows),
                      max(abs(row["fock_norm"] - 1.0) for row in rows), FOCK_TOLERANCE,
                      FOCK_CUTOFF, FOCK_STEPS_PER_UNIT)),
        check_max_difference("Fock-space entropy -sum c_n^2 ln c_n^2 equals the Gaussian S",
                             [row["fock_entropy"] for row in rows],
                             [row["entropy_from_nu"] for row in rows], FOCK_TOLERANCE),
        check_max_difference("Fock-space E_N = 2 ln sum |c_n| equals 2r",
                             [row["fock_log_negativity"] for row in rows],
                             [2.0 * r for r in r_list], FOCK_TOLERANCE),
        check_max_difference("Fock-space <n> + 1/2 equals Var(x_a) from the linear map",
                             [row["fock_mean_quanta"] + 0.5 for row in rows],
                             [row["var_x_a"] for row in rows], FOCK_TOLERANCE),
    ]

    results = {}
    for row in rows:
        key = "%g" % row["r"]
        results["local_nu_r_" + key] = row["nu"]
        results["entropy_r_" + key] = row["entropy_from_nu"]
        results["log_negativity_r_" + key] = row["log_negativity"]
        results["epr_variance_r_" + key] = row["var_x_minus"]
        results["duan_sum_r_" + key] = row["duan_sum"]
        results["fock_entropy_r_" + key] = row["fock_entropy"]

    r_grid = [R_SERIES_END * k / R_SERIES_STEPS for k in range(R_SERIES_STEPS + 1)]
    series = {"r": r_grid, "local_nu": [], "entropy": [], "log_negativity": [], "duan_sum": []}
    for r in r_grid:
        sigma = covariance_from_map(r)
        series["local_nu"].append(local_symplectic_eigenvalue(sigma))
        series["entropy"].append(entropy_stable(r))
        series["log_negativity"].append(
            log_negativity(symplectic_eigenvalues_from_invariants(partial_transpose(sigma))[0]))
        series["duan_sum"].append(quadrature_variance(sigma, [1.0, 0.0, -1.0, 0.0])
                                  + quadrature_variance(sigma, [0.0, 1.0, 0.0, 1.0]))
    return rows, results, series, checks


# ------------------------------------------------ part 2: entropy at large r

def part_large_r():
    """S without limit: stable formula, the as-written formula, and the asymptotic form."""
    rows = []
    for r in R_TABLE[1:] + R_LARGE:
        rows.append({
            "r": r,
            "entropy_stable": entropy_stable(r),
            "entropy_cosh_sinh": entropy_cosh_sinh(r),
            "asymptotic": entropy_large_r(r),
            "difference": entropy_stable(r) - entropy_large_r(r),
            "correction": entropy_large_r_correction(r),
        })
    small = [row for row in rows if row["r"] in R_TABLE]
    # Remainder after q^2/3 + q^4/30 is at most q^6/50 (see entropy_large_r_correction),
    # plus a rounding allowance of 1e-13 S for the two evaluations of S.
    worst = max(abs(row["difference"] - row["correction"])
                / (math.exp(-12.0 * row["r"]) / 50.0 + 1e-13 * row["entropy_stable"])
                for row in rows)
    checks = [
        check_max_difference("stable entropy form equals the cosh/sinh form where both are exact",
                             [row["entropy_stable"] for row in small],
                             [row["entropy_cosh_sinh"] for row in small], TOLERANCE),
        make_check("S - (2r + 1 - 2 ln 2) = exp(-4r)/3 + exp(-8r)/30 + O(exp(-12r))",
                   worst <= 1.0,
                   "max |S - (2r + 1 - 2 ln 2) - correction| / (exp(-12r)/50 + 1e-13 S) = %.3f "
                   "(must be <= 1) over r = %s" % (worst, [row["r"] for row in rows])),
        make_check("entropy grows without limit: S(100) - S(50) = 100 (slope 2) to 1e-12",
                   abs(rows[-1]["entropy_stable"] - rows[-2]["entropy_stable"] - 100.0) <= 1e-12,
                   "S(100) - S(50) = %.15f, expected 100" % (
                       rows[-1]["entropy_stable"] - rows[-2]["entropy_stable"])),
    ]
    results = {}
    for row in rows:
        if row["r"] in R_LARGE:
            key = "%g" % row["r"]
            results["entropy_r_" + key] = row["entropy_stable"]
            results["entropy_asymptotic_r_" + key] = row["asymptotic"]
            results["entropy_cosh_sinh_as_written_r_" + key] = row["entropy_cosh_sinh"]
    return rows, results, checks


# ------------------------------------------- part 3: the classical ensemble

def part_ensemble():
    points = sample_ensemble(R_SAMPLE)
    sampled = sample_covariance(points)
    exact = covariance_closed_form(R_SAMPLE)
    epr_x = sample_variance([p[0] - p[2] for p in points])
    epr_p = sample_variance([p[1] + p[3] for p in points])
    epr_expected = math.exp(-2.0 * R_SAMPLE)
    covariance_error = max_abs_difference(sampled, exact)
    epr_relative = max(abs(epr_x / epr_expected - 1.0), abs(epr_p / epr_expected - 1.0))
    checks = [
        make_check("classical ensemble: sampled covariance matches sigma(r = %g)" % R_SAMPLE,
                   covariance_error <= COVARIANCE_SAMPLE_TOLERANCE,
                   "max |sampled - exact| = %.4f over 16 entries (tolerance %.2f, about 5 "
                   "standard errors)" % (covariance_error, COVARIANCE_SAMPLE_TOLERANCE)),
        make_check("classical ensemble: EPR variances match exp(-2r)",
                   epr_relative <= EPR_SAMPLE_RELATIVE_TOLERANCE,
                   "Var(x_a - x_b) = %.5f, Var(p_a + p_b) = %.5f, expected %.5f; max relative "
                   "difference %.4f (tolerance %.2f)"
                   % (epr_x, epr_p, epr_expected, epr_relative, EPR_SAMPLE_RELATIVE_TOLERANCE)),
    ]
    results = {
        "ensemble_max_covariance_error": covariance_error,
        "ensemble_var_x_minus": epr_x,
        "ensemble_var_p_plus": epr_p,
        "ensemble_duan_sum": epr_x + epr_p,
        "exact_epr_variance_r_%g" % R_SAMPLE: epr_expected,
    }
    return points, sampled, exact, results, checks


# ------------------------------------------------- part 4: the Bell test

def part_bell(points):
    rows = []
    formula_errors = []
    for r in R_BELL:
        sigma = covariance_closed_form(r)
        best, setting = chsh_grid_maximum(sigma)
        rows.append({"r": r, "rho_max": math.tanh(2.0 * r), "chsh_max": best,
                     "setting": setting, "deficit": LOCAL_BOUND - best,
                     "deficit_bound": bell_deficit_bound(r)})
        for t, u in [(0.0, 0.0), (0.3, 1.1), (2.0, -0.7)]:
            formula_errors.append(abs(quadrature_correlation_coefficient(sigma, t, u)
                                      - math.tanh(2.0 * r) * math.cos(t + u)))

    sigma = covariance_closed_form(R_SAMPLE)
    t1, t2, u1, u2 = [row for row in rows if row["r"] == R_SAMPLE][0]["setting"]
    pairs = MC_EXTRA_ANGLES + [(t1, u1), (t1, u2), (t2, u1), (t2, u2)]
    mc_rows = []
    for t, u in pairs:
        mc_rows.append({"t": t, "u": u,
                        "formula": sign_correlation(quadrature_correlation_coefficient(sigma, t, u)),
                        "sampled": sampled_correlation(points, t, u)})
    optimal = mc_rows[-4:]
    chsh_formula = (optimal[0]["formula"] + optimal[1]["formula"] + optimal[2]["formula"]
                    - optimal[3]["formula"])
    chsh_sampled = (optimal[0]["sampled"] + optimal[1]["sampled"] + optimal[2]["sampled"]
                    - optimal[3]["sampled"])
    mc_error = max(abs(row["sampled"] - row["formula"]) for row in mc_rows)
    increasing = all(a["chsh_max"] < b["chsh_max"] for a, b in zip(rows, rows[1:]))

    checks = [
        make_check("quadrature correlation from sigma equals rho = tanh(2r) cos(t + u)",
                   max(formula_errors) <= TOLERANCE,
                   "max difference %.3e over %d (r, t, u) (tolerance %.0e)"
                   % (max(formula_errors), len(formula_errors), TOLERANCE)),
        make_check("grid maximum of |CHSH| is at most 2 for every r (local bound)",
                   all(row["chsh_max"] <= LOCAL_BOUND + CHSH_TOLERANCE for row in rows),
                   "max |CHSH| = %s for r = %s (bound 2 + %.0e)"
                   % (", ".join("%.12f" % row["chsh_max"] for row in rows), R_BELL,
                      CHSH_TOLERANCE)),
        make_check("|CHSH| approaches 2: increasing in r, 2 - max <= (8/pi)(1 - tanh 2r)",
                   increasing and all(row["deficit"] <= row["deficit_bound"] + CHSH_TOLERANCE
                                      for row in rows),
                   "2 - max = %s; bounds %s (+ %.0e rounding)"
                   % (", ".join("%.3e" % row["deficit"] for row in rows),
                      ", ".join("%.3e" % row["deficit_bound"] for row in rows), CHSH_TOLERANCE)),
        make_check("Monte Carlo sign correlations of the ensemble match (2/pi) asin(rho)",
                   mc_error <= CORRELATION_SAMPLE_TOLERANCE,
                   "max |sampled - formula| = %.4f over %d angle pairs at r = %g "
                   "(tolerance %.2f)" % (mc_error, len(mc_rows), R_SAMPLE,
                                         CORRELATION_SAMPLE_TOLERANCE)),
    ]
    results = {}
    for row in rows:
        results["chsh_grid_max_r_%g" % row["r"]] = row["chsh_max"]
        results["chsh_deficit_r_%g" % row["r"]] = row["deficit"]
    results["chsh_ensemble_r_%g" % R_SAMPLE] = chsh_sampled
    results["chsh_formula_r_%g" % R_SAMPLE] = chsh_formula
    results["max_correlation_sampling_error"] = mc_error
    series = {"bell_r": R_BELL, "bell_chsh_grid_max": [row["chsh_max"] for row in rows]}
    return rows, mc_rows, chsh_formula, chsh_sampled, results, series, checks


# ----------------------------------------------------------------------- build

def build():
    state_rows, results, series, checks = part_state()
    large_rows, large_results, large_checks = part_large_r()
    points, sampled, exact, ensemble_results, ensemble_checks = part_ensemble()
    bell = part_bell(points)
    bell_rows, mc_rows, chsh_formula, chsh_sampled, bell_results, bell_series, bell_checks = bell

    results.update(large_results)
    results.update(ensemble_results)
    results.update(bell_results)
    series.update(bell_series)
    checks += large_checks + ensemble_checks + bell_checks
    params = {
        "units": "hbar = 1, vacuum quadrature variance 1/2, g = 1 so r = g t; entropies in nats",
        "phase_space_order": LABELS,
        "r_table": R_TABLE,
        "r_large": R_LARGE,
        "samples": SAMPLES,
        "seed": SEED,
        "r_sample": R_SAMPLE,
        "r_bell": R_BELL,
        "bell_angle_step": 2.0 * math.pi / ANGLE_DIVISIONS,
        "taylor_terms": TAYLOR_TERMS,
        "fock_cutoff": FOCK_CUTOFF,
        "fock_rk4_step": 1.0 / FOCK_STEPS_PER_UNIT,
        "tolerance": TOLERANCE,
        "negativity_tolerance": NEGATIVITY_TOLERANCE,
        "williamson_tolerance": WILLIAMSON_TOLERANCE,
        "fock_tolerance": FOCK_TOLERANCE,
        "covariance_sample_tolerance": COVARIANCE_SAMPLE_TOLERANCE,
        "epr_sample_relative_tolerance": EPR_SAMPLE_RELATIVE_TOLERANCE,
        "correlation_sample_tolerance": CORRELATION_SAMPLE_TOLERANCE,
    }
    output = {"model": MODEL, "title": TITLE, "claim": CLAIM, "params": params,
              "results": results, "series": series, "checks": checks,
              "all_passed": all(check["passed"] for check in checks)}
    tables = {"state": state_rows, "large": large_rows, "sampled": sampled, "exact": exact,
              "bell": bell_rows, "mc": mc_rows, "chsh_formula": chsh_formula,
              "chsh_sampled": chsh_sampled}
    return output, tables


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


def angle_text(angle):
    """An angle as a multiple of pi/12."""
    return "%d pi/12" % int(round(angle / (math.pi / 12.0)))


def report(output, tables):
    lines = [MODEL + "  " + TITLE, ""]
    lines += wrap(CLAIM, 88) + [""]

    lines += ["Parameters",
              "  units                hbar = 1, vacuum variance 1/2, g = 1 so r = g t, nats",
              "  phase-space order    (x_a, p_a, x_b, p_b)",
              "  Hamiltonian          H = i g (a+ b+ - a b) = g (x_a p_b + x_b p_a)",
              "  r (main table)       " + ", ".join("%g" % r for r in R_TABLE),
              "  r (large)            " + ", ".join("%g" % r for r in R_LARGE),
              "  classical ensemble   %d points, seed %d, r = %g" % (SAMPLES, SEED, R_SAMPLE),
              "  Bell test            r = %s, angles k pi/12 (%d values each)"
              % (", ".join("%g" % r for r in R_BELL), ANGLE_DIVISIONS),
              "  Fock evolution       cutoff %d quanta per mode, RK4 step 1/%d"
              % (FOCK_CUTOFF, FOCK_STEPS_PER_UNIT),
              ""]

    lines.append("1. The two-mode squeezed state made by the linear map")
    rows = [["%g" % row["r"], "%.6f" % row["nu"], "%.10f" % row["entropy_from_nu"],
             "%.10f" % row["fock_entropy"], "%.10f" % row["log_negativity"],
             "%.10f" % row["fock_log_negativity"], "%.6f" % row["var_x_minus"],
             "%.6f" % row["duan_sum"]] for row in tables["state"]]
    lines += table(["r", "nu", "S (Gaussian)", "S (Fock RK4)", "E_N (PT nu)", "E_N (Fock)",
                    "Var(xa-xb)", "Duan sum"], rows)
    lines += ["  nu = local symplectic eigenvalue; S = entanglement entropy; E_N = log negativity.",
              "  Var(p_a + p_b) equals Var(x_a - x_b); the Duan sum is >= 2 for separable states.",
              ""]

    lines.append("2. Entropy without limit (S in nats)")
    rows = [["%g" % row["r"], "%.12f" % row["entropy_stable"],
             "%.6g" % row["entropy_cosh_sinh"], "%.12f" % row["asymptotic"],
             "%.3e" % row["difference"], "%.3e" % row["correction"]] for row in tables["large"]]
    lines += table(["r", "S (stable form)", "S (as written)", "2r + 1 - 2 ln 2", "difference",
                    "e^-4r/3+e^-8r/30"], rows)
    lines += ["  'As written' evaluates cosh^2 ln cosh^2 - sinh^2 ln sinh^2 directly; at r = 50 and",
              "  100 the two terms (~7e44, ~4e88) cancel and all digits are lost.  The stable form",
              "  2 ln cosh r + sinh^2 r ln(1 + 1/sinh^2 r) is the same function without cancellation.",
              ""]

    lines.append("3. Classical ensemble: %d points from N(0, I/2) moved by the map at r = %g"
                 % (SAMPLES, R_SAMPLE))
    sampled, exact = tables["sampled"], tables["exact"]
    rows = [[LABELS[i] + ", " + LABELS[j], "%.5f" % exact[i][j], "%.5f" % sampled[i][j],
             "%+.5f" % (sampled[i][j] - exact[i][j])]
            for i in range(4) for j in range(i, 4)]
    lines += table(["entry", "exact", "sampled", "difference"], rows)
    results = output["results"]
    lines += ["  EPR variances: Var(x_a - x_b) = %.5f, Var(p_a + p_b) = %.5f; exact exp(-2) = %.5f."
              % (results["ensemble_var_x_minus"], results["ensemble_var_p_plus"],
                 math.exp(-2.0 * R_SAMPLE)),
              ""]

    lines.append("4. Bell test with sign-binned quadratures: E = (2/pi) asin(tanh 2r cos(t + u))")
    rows = [["%g" % row["r"], "%.10f" % row["rho_max"], "%.12f" % row["chsh_max"],
             "%.3e" % row["deficit"], "%.3e" % row["deficit_bound"],
             ", ".join(angle_text(a) for a in row["setting"])] for row in tables["bell"]]
    lines += table(["r", "tanh 2r", "max |CHSH| (grid)", "2 - max", "bound on 2-max",
                    "t1, t2, u1, u2"], rows)
    lines += ["  The local bound is 2; quantum mechanics allows up to 2 sqrt 2 = %.6f for other"
              % (2.0 * math.sqrt(2.0)),
              "  measurements.  Sign-binned quadratures never exceed 2 here.", ""]

    lines.append("   Monte Carlo on the classical ensemble at r = %g" % R_SAMPLE)
    rows = [[angle_text(row["t"]), angle_text(row["u"]), "%.5f" % row["formula"],
             "%.5f" % row["sampled"], "%+.5f" % (row["sampled"] - row["formula"])]
            for row in tables["mc"]]
    lines += table(["t", "u", "E formula", "E sampled", "difference"], rows)
    lines += ["  CHSH at the grid-optimal setting: formula %.5f, classical ensemble %.5f."
              % (tables["chsh_formula"], tables["chsh_sampled"]), ""]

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

    output, tables = build()
    if args.json:
        print(json.dumps(output, allow_nan=False))
    else:
        print(report(output, tables))
    return 0 if output["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
