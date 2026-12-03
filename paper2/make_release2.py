"""Assemble the public release of "The Solid in the Liquid".  Python standard library only.

    python3 paper2/make_release2.py [OUT_DIR]        default OUT_DIR: release/the-solid-in-the-liquid

Copies the files that belong to this paper, and nothing else, into OUT_DIR:
  * the paths listed in INCLUDE; the replay scripts of paper2/anc/ are placed in anc/ at the top of the release;
  * analysis/hsi.py and data/triple_point_table_raw.csv are shared with the first paper ("Melting on the Liquid's
    Line") and are copied unchanged because the analysis imports them;
  * the working notes of the literature search (data/literature/) are left out: they quote the sources at length;
  * README.md, LICENSE (CC BY 4.0), LICENSE-CODE (MIT), CITATION.cff, NOTICE.md and requirements.txt are written here
    from paper2/submission.json, which records the author's decisions; without that file the script stops.
It refuses to write into a non-empty directory that it did not create itself, and leaves a .git directory alone.
"""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = os.path.abspath(ARGS[0]) if ARGS else os.path.join(ROOT, "release", "the-solid-in-the-liquid")
MARK = ".release-of-the-solid-in-the-liquid"
SUB = json.load(open(os.path.join(HERE, "submission.json"), encoding="utf-8"))

INCLUDE = [
    "analysis/hsi.py",
    "analysis/crossphase/xphase.py", "analysis/crossphase/freeze_predictions.py", "analysis/crossphase/build_measurements.py",
    "analysis/crossphase/measurements_extra.py", "analysis/crossphase/compare.py", "analysis/crossphase/gauge_test.py",
    "analysis/crossphase/gauge_test2.py", "analysis/crossphase/raregas_isobar.py", "analysis/crossphase/melting_volumes.py",
    "analysis/crossphase/make_tables2.py", "analysis/crossphase/make_figures2.py", "analysis/crossphase/figstyle.py",
    "analysis/crossphase/selftest.py", "analysis/crossphase/export_eos2.py", "analysis/crossphase/reference_dois.py",
    "analysis/crossphase/reference_dois_check.py", "analysis/crossphase/make_bib2.py", "analysis/exploratory/probe_solid.py",
    "data/solid_measurements.json", "data/eos_coefficients_crossphase.json", "data/reference_dois.json", "data/triple_point_table_raw.csv",
    "results_crossphase",
    "paper2/paper2_src.md", "paper2/build.py", "paper2/make_release2.py", "paper2/submission.json", "paper2/paper2.md", "paper2/paper2.html",
    "paper2/paper2.tex", "paper2/paper2.pdf", "paper2/figures", "paper2/web",
    "paper2/references.bib",
]
MOVE = {"paper2/anc/purefluid.py": "anc/purefluid.py", "paper2/anc/purephase.py": "anc/purephase.py", "paper2/anc/verify.py": "anc/verify.py",
        "paper2/anc/verification-output.txt": "anc/verification-output.txt", "paper/LICENSE-CC-BY-4.0.txt": "LICENSE"}
SKIP = {".DS_Store", "__pycache__"}

MIT = """MIT License

Copyright (c) {year} {holder}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

README = """# The Solid in the Liquid

A pre-registered test of how much of a crystal can be computed from its liquid. Paper: [`paper2/paper2.pdf`](paper2/paper2.pdf)
(also `paper2/paper2.md`, `paper2/paper2.html`). {version_line}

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

{ai_statement}

## Related

First paper of the project, "Melting on the Liquid's Line": {first_paper}

## Licences

Code: MIT (`LICENSE-CODE`). Text, figures and tables: CC BY 4.0 (`LICENSE`). Third-party data: see `NOTICE.md`.
"""

NOTICE = """# Third-party material

- Equation-of-state coefficients in `data/eos_coefficients_crossphase.json` are copied unchanged from the fluid files
  of CoolProp (MIT licence, https://github.com/CoolProp/CoolProp), which reproduce the original publications.
- Enthalpies of fusion are values of the CRC Handbook of Chemistry and Physics as distributed with the `chemicals`
  package (MIT licence, https://github.com/CalebBell/chemicals).
- Measured properties of solids in `data/solid_measurements.json` are numerical values taken from the publications
  cited with each value (reference list in the paper). They are facts quoted with attribution; the publications
  themselves are not redistributed.
- `analysis/hsi.py` and `data/triple_point_table_raw.csv` come from the first paper of this project and are under the
  same licences as this repository.
"""


def copy(src_rel, dst_rel, stats):
    src, dst = os.path.join(ROOT, src_rel), os.path.join(OUT, dst_rel)
    if os.path.isdir(src):
        for base, dirs, files in os.walk(src):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for f in sorted(files):
                if f in SKIP:
                    continue
                rel = os.path.relpath(os.path.join(base, f), src)
                copy(os.path.join(src_rel, rel), os.path.join(dst_rel, rel), stats)
        return
    if not os.path.exists(src):
        sys.exit("missing: " + src_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    stats.append(dst_rel)


def write(rel, text, stats):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    stats.append(rel)


if os.path.exists(OUT):
    entries = [e for e in os.listdir(OUT) if e != ".git"]
    if entries and not os.path.exists(os.path.join(OUT, MARK)):
        sys.exit(f"{OUT} is not empty and was not created by this script")
    for e in entries:
        p = os.path.join(OUT, e)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, MARK), "w").write("created by paper2/make_release2.py\n")
stats = []
for rel in INCLUDE:
    copy(rel, rel, stats)
for src, dst in MOVE.items():
    copy(src, dst, stats)
# the public copy of the submission record carries the author's decisions, not the notes on how they were collected
pub = {k: v for k, v in SUB.items() if k not in ("status", "decisions")}
json.dump(pub, open(os.path.join(OUT, "paper2", "submission.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
a = SUB["authors"][0]
write("LICENSE-CODE", MIT.format(year=SUB["year"], holder=SUB["copyright_holder"]), stats)
write("NOTICE.md", NOTICE, stats)
write("requirements.txt", "CoolProp==8.1.0\nnumpy\nscipy\nmatplotlib\nchemicals==1.5.2\n", stats)
write("README.md", README.format(version_line=f"Version {SUB['version']}, {SUB['date']}. Not peer reviewed.", ai_statement=SUB["ai_statement_for_the_paper"],
                                 first_paper=SUB.get("first_paper", "https://github.com/tommac/melting-on-the-liquids-line")), stats)
cff = ["cff-version: 1.2.0", 'message: "If you use this work, please cite it as below."', f'title: "{SUB["title"]}"', "type: software", "authors:",
       f'  - given-names: "{a["given"]}"', f'    family-names: "{a["family"]}"']
if a.get("orcid"):
    cff.append(f'    orcid: "https://orcid.org/{a["orcid"]}"')
cff += [f'version: "{SUB["version"]}"', f'date-released: "{SUB["date"]}"', f'repository-code: "{SUB["repository"]}"', 'license: "MIT"']
write("CITATION.cff", "\n".join(cff) + "\n", stats)
h, size = hashlib.sha256(), 0
for rel in sorted(stats):
    b = open(os.path.join(OUT, rel), "rb").read()
    h.update(rel.encode()); h.update(b); size += len(b)
print(f"release written to {OUT}: {len(stats)} files, {size/1e6:.2f} MB, sha256 over the tree {h.hexdigest()[:16]}")
