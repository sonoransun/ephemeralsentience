# Toy models

Twelve short programs that make the physics claims of the site concrete. Each one states the claim it illustrates, computes the result, and checks itself against an independent expectation (an exact formula, a conservation law or a second method). They are illustrations, not new science, and each says plainly what it does not show.

They need Python 3.9 or later and nothing else.

```
python3 models/run_all.py                         # run everything, one line per model
python3 models/m05_ephemeral_entanglement.py      # one model's full report
python3 models/m05_ephemeral_entanglement.py --json   # the same results as JSON
python3 tools/make_figures.py                     # redraw the site's figures from the models (all but the timescales figure)
```

A model exits with status 0 only if every one of its checks passes.

| Model | What it shows |
|:--|:--|
| `m01_free_particles.py` | Motion without interaction never entangles two particles; a linear coupling does, and a classical ensemble of trajectories tracks the same covariances |
| `m02_beam_splitter.py` | A beam splitter cannot entangle classical light; it turns single-mode nonclassicality into entanglement |
| `m03_local_vs_interacting.py` | Local evolution leaves entanglement unchanged; interaction creates it; shared randomness gives correlation without entanglement |
| `m04_free_fermion_quench.py` | Hopping alone spreads entanglement between regions at a steady rate, as if carried by freely moving pairs |
| `m05_ephemeral_entanglement.py` | Under local noise entanglement decays, and for some states it vanishes completely at a finite time |
| `m06_linear_limits.py` | A strictly linear system cannot compute XOR, gains nothing from depth, holds no memory in multiple attractors and has no rhythm of its own |
| `m07_chsh.py` | Every local model obeys the CHSH bound of 2; the entangled singlet reaches 2√2 |
| `m08_feigenbaum.py` | The period-doubling constant appears in different nonlinear maps and in no linear one |
| `m09_unfolding.py` | A looped network and its loop-free unfolding compute the same thing; a linear system computes parity not at all |
| `m10_squeezed_pairs.py` | Entanglement made by linear dynamics grows without limit yet has an exact classical phase-space model and never violates a Bell inequality with quadrature measurements |
| `m11_monogamy_dilution.py` | After wide interaction every part is entangled with the rest, and almost no pair is entangled with each other |
| `m12_spin_ensembles.py` | Thermal nuclear spins at body temperature are not entangled; hydrogen converted to its para form when cold is, and stays so when warm |

The site's [toy models page](../docs/appendix/toy-models.md) explains each one and gives its headline numbers.
