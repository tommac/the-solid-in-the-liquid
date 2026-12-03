# The Solid in the Liquid

A pre-registered test of how much of a crystal can be computed from its liquid. Paper: [`paper2/paper2.pdf`](paper2/paper2.pdf)
(also `paper2/paper2.md`, `paper2/paper2.html`). Version 1.0.0, 2026-12-03. Not peer reviewed.

## The claim that was tested

Every condensed phase of a molecular substance (plastic crystal, ordered crystal) shares the liquid's two scaling
functions of density. If so, the liquid's equation of state and calorimetric heats fix a solid's density, stiffness,
thermal expansion and the volume change of its solid-solid transitions.

## The outcome: mixed, and reported as such

- Crystal density: median error 1.1 % over 16 substances with direct measurements.
- Adiabatic bulk modulus: within 17 % of experiment for ten of eleven crystals, within 7 % for five.
- Solid-solid transitions: right for ethane (5 %), wrong by a factor of two for the ordering transitions of nitrogen
  and carbon monoxide. The claim is rejected in its general form; a restricted one survives.
- Nothing in the liquid fixes the melting temperature (shown with isomers).

Predictions were frozen (`results_crossphase/predictions_frozen.json`) and the pass marks written down
(`results_crossphase/preregistration.md`) before the measured values were collected. The procedure was not blind.

## Replay without installing anything

```
python3 anc/verify.py
```

Standard library only, a few seconds. An independent implementation (`anc/purefluid.py`, `anc/purephase.py`) evaluates
the liquid equations of state from published coefficients (`data/eos_coefficients_crossphase.json`), recomputes the
frozen predictions for 28 of the 29 solids, the three tests, the melting-curve volumes and the summary statistics,
and compares them with the committed files, which were produced by different code. Output of the last run:
`anc/verification-output.txt`. Ammonia is not replayed (its equation of state uses a term type the replay does not
implement).

## Reproduce with the main analysis

Needs the packages in `requirements.txt` (CoolProp, numpy, scipy, matplotlib, chemicals) and, for the paper, pandoc
and tectonic. Run from the top of the repository:

```
export PYTHONPATH=analysis:analysis/crossphase
python analysis/crossphase/selftest.py             # identities of Section 2, checked numerically
python analysis/crossphase/build_measurements.py   # data/solid_measurements.json
python analysis/crossphase/compare.py              # results_crossphase/t1_density.csv, t2_transitions.csv, t3_response.csv
python analysis/crossphase/raregas_isobar.py
python analysis/crossphase/melting_volumes.py
python analysis/crossphase/make_tables2.py
python analysis/crossphase/make_figures2.py
python paper2/build.py
```

`freeze_predictions.py` rewrites the frozen predictions with a new time stamp; it is included for the record and should
not be rerun if the time stamp matters.

## Layout

| Path | Contents |
|---|---|
| `analysis/crossphase/xphase.py` | The model: the liquid's line, master curve, line modulus, Grüneisen relations, mean-adiabat integral |
| `analysis/crossphase/compare.py` | The three tests |
| `analysis/hsi.py` | Liquid wrapper and melting model shared with the first paper |
| `anc/` | Dependency-free replay |
| `data/solid_measurements.json` | Every measured value used, with source keys |
| `results_crossphase/` | Pre-registration, frozen predictions, comparison tables, summary |
| `paper2/` | Manuscript source, build script, PDF, figures |

The working notes of the literature search are not redistributed; every value used is in
`data/solid_measurements.json` with its source.

## How this was made

The derivations, the analysis code, the collection of measured values from the literature, the literature search and the text of this paper were produced with an AI system, Claude (Anthropic), run in Claude Code, working at the direction of the author. The author posed the question and directed the work, and read and approved the manuscript. The derivations, code, data collection and literature search were carried out by the AI system and were not independently re-derived or re-checked by the author, who takes responsibility for the submission.

## Related

First paper of the project, "Melting on the Liquid's Line": https://github.com/tommac/melting-on-the-liquids-line

## Licences

Code: MIT (`LICENSE-CODE`). Text, figures and tables: CC BY 4.0 (`LICENSE`). Third-party data: see `NOTICE.md`.
