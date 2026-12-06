#!/usr/bin/env python3
"""Check the two-spin density matrices published with Gao et al. 2026 (research-record key gao2026).

Run from the repository root:

    python3 tools/bell_matrices.py           # a short report
    python3 tools/bell_matrices.py --json    # the same numbers as JSON

What this is. The article reports Bell states of one electron spin and one carbon-13 nuclear spin at a defect in
hexagonal boron nitride at room temperature, reconstructed by quantum state tomography. Its Source Data file for
Fig. 2 (public at the publisher) holds the reconstructed matrices; they are typed in below, rounded to six decimal
places. The page docs/physics/entanglement.md quotes three things computed here:

1. The overlap of each matrix with the ideal Bell state it was meant to be, <B|rho|B>, and its square root. The
   article's Supplementary Information defines fidelity with a square root, F = Tr sqrt( sqrt(rho_ideal) rho
   sqrt(rho_ideal) ), which for a pure ideal state is sqrt(<B|rho|B>). The preprint quotes "up to 0.89"; the
   overlap that goes with it is 0.79.
2. The smallest eigenvalue mu of each matrix's partial transpose. For two spins a negative value is necessary
   and sufficient for entanglement (the Peres-Horodecki test, also used by toy model m12).
3. The weight eps above which the mixture (1 - eps) I/4 + eps rho_0 is entangled. The Supplementary Information
   models the prepared state in exactly this form and reconstructs rho_0, the polarized part ("the pseudo-pure
   approximation"). The partial transpose of the mixture has smallest eigenvalue (1 - eps)/4 + eps mu, which is
   negative exactly when eps > 1 / (1 - 4 mu). For a perfect Bell state mu = -1/2 and the threshold is 1/3.

What this is not. It is this project's arithmetic on published numbers, not a result from the article, and it
says nothing about the value of eps in the experiment, which the Supplementary Information does not give. The
matrices are used as published: tomography by linear inversion leaves each with one small negative eigenvalue
(printed below), so they are not exactly physical states, and the thresholds inherit that looseness. The
research record (research/dossiers/C30.md) says what was and was not read of the article.

Conventions. Basis order |uu>, |ud>, |du>, |dd>, electron spin first, as the file labels it. The file calls
(|uu> +- |dd>)/sqrt 2 "Psi+-" and (|ud> +- |du>)/sqrt 2 "Phi+-", the reverse of the common textbook naming; the
file's labels are kept. Its imaginary-part sheets are symmetric tables of bar heights, so the upper triangle is
taken as Im(rho_ij) for i < j and the lower triangle is set by Hermiticity; taking the opposite sign conjugates
the matrix and changes none of the numbers reported here (checked below).

Standard library only.
"""

import json
import math
import sys

# gao2026, Source Data Fig. 2: sheets 2d to 2g hold the real parts and 2h to 2k the imaginary parts.
MATRICES = {
    "Psi+": {
        "sheets": ("Fig. 2d", "Fig. 2h"),
        "real":      (( 0.326701, -0.040412, -0.009710,  0.331809),
                     (-0.040412,  0.019660, -0.044757,  0.000692),
                     (-0.009710, -0.044757,  0.055076, -0.040285),
                     ( 0.331809,  0.000692, -0.040285,  0.598562)),
        "imaginary": (( 0.000000,  0.033689, -0.076626,  0.000000),
                     ( 0.033689,  0.000000,  0.064202, -0.048168),
                     (-0.076626,  0.064202,  0.000000,  0.009285),
                     ( 0.000000, -0.048168,  0.009285,  0.000000)),
    },
    "Psi-": {
        "sheets": ("Fig. 2e", "Fig. 2i"),
        "real":      (( 0.461965, -0.023797, -0.015820, -0.217054),
                     (-0.023797, -0.005111, -0.006239,  0.029679),
                     (-0.015820, -0.006239,  0.022696,  0.005615),
                     (-0.217054,  0.029679,  0.005615,  0.520450)),
        "imaginary": (( 0.000000, -0.003387, -0.029679, -0.023369),
                     (-0.003387,  0.000000, -0.005971, -0.044652),
                     (-0.029679, -0.005971,  0.000000,  0.006373),
                     (-0.023369, -0.044652,  0.006373,  0.000000)),
    },
    "Phi+": {
        "sheets": ("Fig. 2f", "Fig. 2j"),
        "real":      (( 0.005255,  0.021894,  0.040809, -0.050605),
                     ( 0.021894,  0.436746,  0.256198,  0.019411),
                     ( 0.040809,  0.256198,  0.539292, -0.016522),
                     (-0.050605,  0.019411, -0.016522,  0.018707)),
        "imaginary": (( 0.000000,  0.007403,  0.005237, -0.050289),
                     ( 0.007403,  0.000000, -0.021483,  0.010293),
                     ( 0.005237, -0.021483,  0.000000, -0.028666),
                     (-0.050289,  0.010293, -0.028666,  0.000000)),
    },
    "Phi-": {
        "sheets": ("Fig. 2g", "Fig. 2k"),
        "real":      ((-0.000361, -0.022950, -0.009902, -0.030789),
                     (-0.022950,  0.472800, -0.251635,  0.008974),
                     (-0.009902, -0.251635,  0.508530,  0.026766),
                     (-0.030789,  0.008974,  0.026766,  0.019030)),
        "imaginary": (( 0.000000, -0.013925, -0.055080,  0.043579),
                     (-0.013925,  0.000000, -0.053105,  0.008355),
                     (-0.055080, -0.053105,  0.000000,  0.006601),
                     ( 0.043579,  0.008355,  0.006601,  0.000000)),
    },
}
# The Bell state each matrix was meant to be, as amplitudes on |uu>, |ud>, |du>, |dd> before normalization.
TARGETS = {"Psi+": (1, 0, 0, 1), "Psi-": (1, 0, 0, -1), "Phi+": (0, 1, 1, 0), "Phi-": (0, 1, -1, 0)}
TOLERANCE = 1e-9


def hermitian(real, imaginary, sign=1):
    """Build a Hermitian 4 x 4 matrix from a symmetric table of real parts and the upper triangle of imaginary parts."""
    out = [[0j] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            re = 0.5 * (real[i][j] + real[j][i])
            if i == j:
                out[i][j] = complex(re, 0.0)
            elif i < j:
                out[i][j] = complex(re, sign * imaginary[i][j])
            else:
                out[i][j] = complex(re, -sign * imaginary[j][i])
    return out


def eigenvalues(matrix):
    """Eigenvalues of a complex Hermitian matrix, by Jacobi rotations on its real symmetric 2n x 2n embedding."""
    n = len(matrix)
    size = 2 * n
    a = [[0.0] * size for _ in range(size)]
    for i in range(n):
        for j in range(n):
            x, y = matrix[i][j].real, matrix[i][j].imag
            a[i][j] = x
            a[i + n][j + n] = x
            a[i][j + n] = -y
            a[i + n][j] = y
    for _ in range(100):
        off = sum(a[i][j] ** 2 for i in range(size) for j in range(size) if i != j)
        if off < 1e-28:
            break
        for p in range(size):
            for q in range(p + 1, size):
                if abs(a[p][q]) < 1e-300:
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * a[p][q])
                t = (1.0 if theta >= 0 else -1.0) / (abs(theta) + math.sqrt(theta * theta + 1.0))
                c = 1.0 / math.sqrt(t * t + 1.0)
                s = t * c
                for k in range(size):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - s * akq
                    a[k][q] = s * akp + c * akq
                for k in range(size):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - s * aqk
                    a[q][k] = s * apk + c * aqk
    doubled = sorted(a[i][i] for i in range(size))
    return [0.5 * (doubled[2 * i] + doubled[2 * i + 1]) for i in range(n)]      # each eigenvalue appears twice


def partial_transpose(matrix):
    """Transpose the second spin only; the basis index is 2 * (electron) + (nucleus)."""
    out = [[0j] * 4 for _ in range(4)]
    for e1 in range(2):
        for n1 in range(2):
            for e2 in range(2):
                for n2 in range(2):
                    out[2 * e1 + n2][2 * e2 + n1] = matrix[2 * e1 + n1][2 * e2 + n2]
    return out


def overlap(matrix, target):
    norm = math.sqrt(sum(v * v for v in target))
    psi = [v / norm for v in target]
    return sum(psi[i] * psi[j] * matrix[i][j] for i in range(4) for j in range(4)).real


def threshold(mu):
    """Weight eps above which (1 - eps) I/4 + eps rho_0 has a negative partial transpose, given rho_0's smallest one."""
    return 1.0 / (1.0 - 4.0 * mu) if mu < 0 else float("inf")


def projector(target):
    norm = sum(v * v for v in target)
    return [[complex(target[i] * target[j] / norm) for j in range(4)] for i in range(4)]


def mix(eps, rho):
    return [[(1.0 - eps) / 4.0 * (1.0 if i == j else 0.0) + eps * rho[i][j] for j in range(4)] for i in range(4)]


def analyse():
    results, checks = {}, []

    def check(name, passed, detail):
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    # Known cases first: a perfect Bell state and a half-and-half Werner mixture.
    for label, target in TARGETS.items():
        bell = projector(target)
        mu = min(eigenvalues(partial_transpose(bell)))
        check("ideal %s: overlap 1, partial-transpose eigenvalue -1/2, threshold 1/3" % label,
              abs(overlap(bell, target) - 1.0) < TOLERANCE and abs(mu + 0.5) < TOLERANCE
              and abs(threshold(mu) - 1.0 / 3.0) < TOLERANCE, "mu = %.12f" % mu)
    bell = projector(TARGETS["Psi+"])
    for eps in (0.2, 1.0 / 3.0, 0.5, 0.9):
        mu = min(eigenvalues(partial_transpose(mix(eps, bell))))
        check("Werner mixture, eps = %.4f: smallest partial-transpose eigenvalue is (1 - 3 eps)/4" % eps,
              abs(mu - (1.0 - 3.0 * eps) / 4.0) < TOLERANCE, "mu = %.12f" % mu)

    for label, entry in MATRICES.items():
        rho = hermitian(entry["real"], entry["imaginary"])
        conjugate = hermitian(entry["real"], entry["imaginary"], sign=-1)
        trace = sum(rho[i][i].real for i in range(4))
        spectrum = eigenvalues(rho)
        f = overlap(rho, TARGETS[label])
        mu = min(eigenvalues(partial_transpose(rho)))
        eps = threshold(mu)
        results[label] = {
            "sheets": list(entry["sheets"]),
            "trace": trace,
            "eigenvalues": spectrum,
            "overlap_with_bell_state": f,
            "square_root_fidelity": math.sqrt(f),
            "min_partial_transpose_eigenvalue": mu,
            "threshold_weight": eps,
            "threshold_from_overlap_test": 1.0 / (4.0 * f - 1.0),
        }
        check("%s: trace is 1" % label, abs(trace - 1.0) < 1e-5, "trace = %.6f" % trace)
        check("%s: real-part table is symmetric" % label,
              max(abs(entry["real"][i][j] - entry["real"][j][i]) for i in range(4) for j in range(4)) < 1e-6, "as published")
        check("%s: the sign convention for the imaginary part changes nothing" % label,
              abs(min(eigenvalues(partial_transpose(conjugate))) - mu) < TOLERANCE
              and abs(overlap(conjugate, TARGETS[label]) - f) < TOLERANCE, "mu = %.6f either way" % mu)
        check("%s: at the threshold the mixture's partial transpose just reaches zero" % label,
              abs(min(eigenvalues(partial_transpose(mix(eps, rho))))) < 1e-9, "eps = %.6f" % eps)
        check("%s: the overlap test (overlap above 1/2) is no weaker than the exact test" % label,
              1.0 / (4.0 * f - 1.0) >= eps - 1e-9, "%.4f >= %.4f" % (1.0 / (4.0 * f - 1.0), eps))
    overlaps = [results[k]["overlap_with_bell_state"] for k in MATRICES]
    thresholds = [results[k]["threshold_weight"] for k in MATRICES]
    summary = {
        "best_overlap": max(overlaps), "worst_overlap": min(overlaps),
        "best_square_root_fidelity": math.sqrt(max(overlaps)),
        "lowest_threshold_weight": min(thresholds), "highest_threshold_weight": max(thresholds),
        "ideal_threshold_weight": 1.0 / 3.0,
    }
    check("the best square-root fidelity rounds to the preprint's 0.89", round(summary["best_square_root_fidelity"], 2) == 0.89,
          "%.4f" % summary["best_square_root_fidelity"])
    return {"tool": "bell_matrices", "source": "gao2026, Source Data Fig. 2 (sheets 2d to 2k)", "results": results,
            "summary": summary, "checks": checks}


def main(argv):
    report = analyse()
    failed = [c for c in report["checks"] if not c["passed"]]
    if "--json" in argv:
        print(json.dumps(report, indent=1, ensure_ascii=False))
        return 1 if failed else 0
    print("Two-spin density matrices published with Gao et al. 2026 (Source Data Fig. 2), as reconstructed for the")
    print("polarized part of the state. Labels are the file's: Psi = uu +- dd, Phi = ud +- du (electron, nucleus).")
    print()
    print("state   overlap   sqrt     smallest      smallest partial-    weight needed for")
    print("        <B|r|B>            eigenvalue    transpose eigenvalue the whole state")
    for label in MATRICES:
        r = report["results"][label]
        print("%-6s  %.3f     %.3f    %+.3f        %+.3f               %.3f" % (
            label, r["overlap_with_bell_state"], r["square_root_fidelity"], min(r["eigenvalues"]),
            r["min_partial_transpose_eigenvalue"], r["threshold_weight"]))
    s = report["summary"]
    print()
    print("Overlaps run from %.2f to %.2f; the square root of the best is %.2f." % (
        s["worst_overlap"], s["best_overlap"], s["best_square_root_fidelity"]))
    print("If the prepared state is (1 - eps) I/4 + eps rho_0, it is entangled only for eps above %.2f to %.2f,"
          % (s["lowest_threshold_weight"], s["highest_threshold_weight"]))
    print("depending on the state; a perfect Bell state would need eps above 1/3.")
    print()
    print("self-checks: %d of %d passed" % (len(report["checks"]) - len(failed), len(report["checks"])))
    for c in failed:
        print("  FAILED  %s (%s)" % (c["name"], c["detail"]))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
