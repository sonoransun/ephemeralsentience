#!/usr/bin/env python3
"""Rewrite the reading-order line at the foot of every page from the two lists below.

Run from the repository root after adding, removing or moving a page:  python3 tools/reading_order.py

ORDER is every page in reading order: the line's "Previous" and "Next". MAIN_LINE is the shorter path through
the argument, thirteen pages of the fifty-three, for a reader who wants the case without the side rooms; the
line's third part says where that path goes from the page in hand: its next stop, where it starts, or where it
resumes. The same thirteen carry a mark in the site's navigation (the list in docs/_sass/custom/custom.scss,
section 3, must match MAIN_LINE) and are set out on the Explore page.
"""
import pathlib, re
DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
ORDER = [
 ("index.md", "Home"), ("in-plain-words.md", "In plain words"),
 ("question/index.md", "The question"), ("question/readings.md", "Reading the seed question"),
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
MAIN_LINE = [
 "question/readings.md", "question/regimes.md", "physics/kinetic-and-linear.md", "physics/linear-equivalence.md",
 "physics/ephemerality.md", "consciousness/theories.md", "consciousness/unity-argument.md",
 "consciousness/function-or-substrate.md", "beyond/index.md", "evidence/anesthesia-brain.md",
 "evidence/experiments.md", "synthesis/verdict.md", "synthesis/ephemeral-sentience.md",
]
MAIN_LINE_ENDS = "synthesis/open-questions.md"   # where the argument closes, after the last stop
import os
def relpath(src, dst):
    return os.path.relpath(DOCS / dst, (DOCS / src).parent).replace(os.sep, "/")
def main_line(path, position, titles, places):
    """The third part of the line: where the main line goes from this page, or None after it has ended."""
    if path in MAIN_LINE:
        stop = MAIN_LINE.index(path) + 1
        if stop < len(MAIN_LINE):
            target, lead = MAIN_LINE[stop], "Main line, stop %d of %d. Next stop:" % (stop, len(MAIN_LINE))
        else:
            target, lead = MAIN_LINE_ENDS, "Main line, stop %d of %d. The argument closes at:" % (stop, len(MAIN_LINE))
    else:
        ahead = [stop for stop in MAIN_LINE if places[stop] > position]
        if not ahead:
            return None
        target = ahead[0]
        lead = "Main line starts at:" if target == MAIN_LINE[0] else "Main line resumes at:"
    return "%s [%s](%s)" % (lead, titles[target], relpath(path, target))
def main():
    changed = 0
    titles = dict(ORDER)
    places = {path: i for i, (path, title) in enumerate(ORDER)}
    missing = [stop for stop in MAIN_LINE + [MAIN_LINE_ENDS] if stop not in places]
    if missing:
        raise SystemExit("MAIN_LINE names pages that are not in ORDER: %s" % ", ".join(missing))
    for i, (path, title) in enumerate(ORDER):
        f = DOCS / path
        if not f.exists():
            continue
        parts = []
        if i > 0:
            parts.append("Previous: [%s](%s)" % (ORDER[i-1][1], relpath(path, ORDER[i-1][0])))
        if i + 1 < len(ORDER):
            parts.append("Next: [%s](%s)" % (ORDER[i+1][1], relpath(path, ORDER[i+1][0])))
        onward = main_line(path, i, titles, places)
        if onward:
            parts.append(onward)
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
