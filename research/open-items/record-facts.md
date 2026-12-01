# Facts and figures for the status page (computed from the repository on 30 November 2026)

## The research record
- Distinct source keys in the dossiers: 1853. VERIFIED 1766, CORRECTED 44, UNVERIFIED 42, NOT_FOUND 1.
- The 43 UNVERIFIED or NOT_FOUND keys are never cited on any page. They are in clusters: {'C04': 1, 'C06': 1, 'C08': 2, 'C09': 2, 'C10': 1, 'C11': 5, 'C12': 1, 'C13': 4, 'C14': 5, 'C16': 2, 'C17': 3, 'C19': 1, 'C20': 3, 'C21': 2, 'C22': 2, 'C23': 1, 'C24': 1, 'C28': 2, 'C29': 4}.
- Cited keys: 802 (they print as 798 reference entries because four works carry two keys each). Of the cited keys, 778 are VERIFIED and 24 CORRECTED.
- Claim tags on the cited entries: {'CONFIRMED': 2435, 'CORRECTED': 43, 'PARTLY': 115, 'UNCHECKED': 82, 'NOT_SUPPORTED': 13}. The 82 UNCHECKED claims sit in 72 entries; the 115 PARTLY claims in 93 entries. A PARTLY claim supports only a narrower statement than the one first attributed; an UNCHECKED claim could not be checked because too little of the source could be read. The dossiers record each one. 13 NOT_SUPPORTED claims are recorded on cited entries; no page relies on them.
- Second check of the cited entries: {'audit changed the entry': 157, 'audit ok': 616, 'no audit (cluster C25)': 29}.
- Cited sources that are preprints or posted manuscripts: 49. Cited by year: 2024: 49, 2025: 51, 2026: 56.
- A rough keyword count of the dossiers' evidence notes finds about 300 of the cited keys whose notes cite an abstract and nothing longer. This is a heuristic count, not a measurement: it needs a manual pass.

## The 29 cited sources that come only from the dossier that was not audited (cluster C25)
{
 "appendix/objections.md": [
  "nury2011"
 ],
 "evidence/anesthesia-brain.md": [
  "dickinson2007"
 ],
 "evidence/anesthesia.md": [
  "craddock2015",
  "desousa2000",
  "eger2008",
  "franks1984",
  "franks1991",
  "hansen2020",
  "herold2017",
  "heurteaux2004",
  "jung2022",
  "jurd2003",
  "kelz2019",
  "kim2020",
  "kim2024",
  "koblin1994",
  "krogman2024",
  "mihic1997",
  "nury2011",
  "pavel2020",
  "perouansky2012",
  "riel2025",
  "vanswinderen2020",
  "wague2020"
 ],
 "evidence/isotopes-and-spins.md": [
  "armstrong2012",
  "daplan2025",
  "dickinson2007",
  "vulliemoz1984",
  "wood1982"
 ],
 "evidence/microtubules.md": [
  "pan2007",
  "weiser2014"
 ]
}
Keys on the two provisional pages only: 25. Keys cited on pages that were reviewed: nury2011 (appendix/objections.md), dickinson2007 (evidence/anesthesia-brain.md), pan2007 and weiser2014 (evidence/microtubules.md).

## Claims tables (output of tools/claims_register.py)
```
page                                    rows  Esta  Supp  Cont  Spec  Proj
question/readings.md                       8     6     0     0     0     2
question/regimes.md                        7     5     0     0     0     2
question/answers.md                        8     3     1     1     0     3
physics/kinetic-and-linear.md              8     7     0     0     0     1
physics/entanglement.md                    8     6     1     0     0     1
physics/create-carry-dilute.md             8     5     1     0     0     2
physics/linear-equivalence.md              8     5     0     2     0     1
physics/ephemerality.md                    9     3     3     1     0     2
consciousness/theories.md                 10     2     4     2     0     2
consciousness/unity-argument.md            8     2     4     0     0     2
consciousness/function-or-substrate.md     8     3     0     2     0     3
consciousness/quantum-mind.md              8     4     3     0     0     1
beyond/platonic-ingression.md              7     2     2     1     0     2
beyond/consciousness-as-force.md           7     1     2     1     1     2
beyond/consciousness-as-fundamental.md     8     2     3     1     0     2
beyond/self-organization.md                7     2     2     1     1     1
beyond/cosmic-entanglement.md              8     2     3     1     0     2
beyond/selves.md                           7     1     2     1     0     3
evidence/quantum-biology.md                8     3     1     3     0     1
evidence/anesthesia-brain.md               8     1     4     2     0     1
evidence/microtubules.md                   8     1     3     3     0     3
evidence/imaging.md                        8     2     3     1     0     2
evidence/isotopes-and-spins.md             7     1     2     2     0     2
evidence/experiments.md                    8     2     4     1     0     1
synthesis/verdict.md                       8     2     3     1     0     3
synthesis/ephemeral-sentience.md           8     1     2     0     2     3
synthesis/implications.md                  8     1     3     1     0     3
TOTAL (27 pages)                         213    75    56    28     4    53

Columns: Esta = Established, Supp = Supported, Cont = Contested, Spec = Speculative, Proj = Project inference.

```
Compound status cells such as "Established for the physics; Project inference for consciousness" are counted under both labels.

## Site size
- 42 pages before the status page (43 after it, about 118,000 words excluding the reference list); 798 reference entries; 12 toy models with 240 self-checks; 7 figures.
- tools/check_docs.py: 0 errors, 1 warning (the incomplete page) before the status page and the notice on the isotopes page; 2 warnings after.
