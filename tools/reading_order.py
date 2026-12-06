#!/usr/bin/env python3
"""Rewrite the Previous/Next line at the foot of every page from the reading order listed below.

Run from the repository root after adding, removing or moving a page:  python3 tools/reading_order.py
"""
import pathlib, re
DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
ORDER = [
 ("index.md", "Home"), ("question/index.md", "The question"), ("question/readings.md", "Reading the seed question"),
 ("question/regimes.md", "A ladder of dynamical regimes"), ("question/answers.md", "Four families of answer"),
 ("physics/index.md", "Physics"), ("physics/kinetic-and-linear.md", "What kinetic, linear dynamics can and cannot do"),
 ("physics/entanglement.md", "Entanglement and entangled ensembles"),
 ("physics/create-carry-dilute.md", "Interactions create, kinetics carries, environments dilute"),
 ("physics/linear-equivalence.md", "When entanglement has a classical model"), ("physics/ephemerality.md", "Decoherence and ephemerality"),
 ("consciousness/index.md", "Consciousness"), ("consciousness/theories.md", "What each theory requires"),
 ("consciousness/unity-argument.md", "The unity argument for entanglement"), ("consciousness/function-or-substrate.md", "Function or substrate"),
 ("consciousness/strange-loops.md", "Strange loops: Gödel, Escher, Bach"),
 ("consciousness/quantum-mind.md", "Quantum theories of mind"), ("beyond/index.md", "Beyond mechanism"),
 ("beyond/platonic-ingression.md", "Patterns from beyond the physical"), ("beyond/consciousness-as-force.md", "A fundamental force of consciousness?"),
 ("beyond/consciousness-as-fundamental.md", "Consciousness as fundamental, without a force"), ("beyond/self-organization.md", "Self-organization to realization"),
 ("beyond/sun.md", "What the Sun supplies"), ("beyond/wu-li.md", "The dancing Wu Li masters"),
 ("beyond/cosmic-entanglement.md", "Entanglement from the beginning"), ("beyond/selves.md", "How self-aware entities arise"),
 ("evidence/index.md", "Evidence"), ("evidence/quantum-biology.md", "Quantum effects in living matter"),
 ("evidence/anesthesia.md", "What anesthesia shows"), ("evidence/anesthesia-brain.md", "The brain under anesthesia"),
 ("evidence/microtubules.md", "Coherence in neuronal microtubules"), ("evidence/imaging.md", "MRI, PET and nuclear spins"),
 ("evidence/isotopes-and-spins.md", "Isotopes, spins and radical pairs"), ("evidence/experiments.md", "Experiments that could decide"),
 ("synthesis/index.md", "Synthesis"), ("synthesis/verdict.md", "Verdict"), ("synthesis/ephemeral-sentience.md", "The ephemeral sentience hypothesis"),
 ("synthesis/thread.md", "A thread held against chaos?"), ("synthesis/constellation.md", "A lasting constellation of knowledge?"),
 ("synthesis/implications.md", "Implications for machines, transient observers and ethics"), ("synthesis/open-questions.md", "Open questions"),
 ("explore/index.md", "Explore"), ("explore/lab.md", "Experiments with the toy models"),
 ("explore/trails.md", "Trails through the sources"), ("explore/questions.md", "Questions for discussion"),
 ("appendix/index.md", "Appendix"), ("appendix/methodology.md", "Methodology"), ("appendix/toy-models.md", "Toy models"),
 ("appendix/objections.md", "Objections and replies"), ("appendix/status.md", "Status and future evaluation"),
 ("appendix/glossary.md", "Glossary"), ("appendix/references.md", "References"),
]
NAV = {"consciousness/strange-loops.md": 4, "consciousness/quantum-mind.md": 5,
       "beyond/sun.md": 5, "beyond/wu-li.md": 6, "beyond/cosmic-entanglement.md": 7, "beyond/selves.md": 8,
       "synthesis/thread.md": 3, "synthesis/constellation.md": 4, "synthesis/implications.md": 5, "synthesis/open-questions.md": 6,
       "evidence/quantum-biology.md": 1, "evidence/anesthesia.md": 2, "evidence/anesthesia-brain.md": 3, "evidence/microtubules.md": 4,
       "evidence/imaging.md": 5, "evidence/isotopes-and-spins.md": 6, "evidence/experiments.md": 7,
       "explore/lab.md": 1, "explore/trails.md": 2, "explore/questions.md": 3,
       "appendix/methodology.md": 1, "appendix/toy-models.md": 2, "appendix/objections.md": 3, "appendix/status.md": 4,
       "appendix/glossary.md": 5, "appendix/references.md": 6}
import os
def relpath(src, dst):
    return os.path.relpath(DOCS / dst, (DOCS / src).parent).replace(os.sep, "/")
def main():
    changed = 0
    for i, (path, title) in enumerate(ORDER):
        f = DOCS / path
        if not f.exists():
            continue
        parts = []
        if i > 0:
            parts.append("Previous: [%s](%s)" % (ORDER[i-1][1], relpath(path, ORDER[i-1][0])))
        if i + 1 < len(ORDER):
            parts.append("Next: [%s](%s)" % (ORDER[i+1][1], relpath(path, ORDER[i+1][0])))
        line = " · ".join(parts)
        text = f.read_text(encoding="utf-8")
        lines = text.rstrip("\n").split("\n")
        idx = None
        for k in range(len(lines) - 1, -1, -1):
            if lines[k].startswith("Previous:") or lines[k].startswith("Next:"):
                idx = k; break
        if idx is None:
            lines += ["", "---", "", line]
        else:
            lines[idx] = line
        new = "\n".join(lines) + "\n"
        if path in NAV:
            new = re.sub(r"(?m)^nav_order:\s*\d+\s*$", "nav_order: %d" % NAV[path], new, count=1)
        if new != text:
            f.write_text(new, encoding="utf-8"); changed += 1
    print("reading order applied; files changed:", changed)


if __name__ == "__main__":
    main()
