"""BibTeX file of the second paper's references (paper2/references.bib), for certXiv's reference check.

Entries with a DOI are written from the DOI's own Crossref record (registered title, authors, journal, volume, page,
year), so that title and identifier agree by construction; the DOIs themselves were accepted only after volume, first
page and year matched the reference as cited (reference_dois_check.py).  Entries without a DOI are written by hand
below.  Standard library only (network needed for records not yet in the cache)."""
import json
import os
import re
import time
import urllib.parse
import urllib.request

UA = "reference-check/1.0 (python-urllib)"
CACHE = "paper2/crossref_cache2.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
dois = json.load(open("data/reference_dois.json"))
NO_DOI = {"BS73", "FGS77"}      # registered titles are garbled; cited without the DOI


def record(doi):
    if doi not in cache:
        req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r:
            cache[doi] = json.load(r)["message"]
        time.sleep(0.25)
    return cache[doi]


def tex(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s.replace("&amp;", "&").replace("&", "\\&").replace("%", "\\%").replace("#", "\\#")


MANUAL = {
 "P1": '@article{P1,\n  author = {Maciejewski, Tom},\n  title = {Melting on the Liquid\'s Line: A parameter-free link between the heat, the volume and the pressure dependence of melting, tested on reference equations of state},\n  journal = {certXiv: Journal of Certified and Reproducible Science},\n  volume = {1},\n  number = {12},\n  year = {2026},\n  url = {https://certxiv.org/abs/certxiv:2612.00020},\n  note = {certxiv:2612.00020. Code and data: https://github.com/tommac/melting-on-the-liquids-line}\n}',
 "chem": '@misc{chem,\n  author = {Bell, Caleb and contributors},\n  title = {chemicals: Chemical properties component of Chemical Engineering Design Library (ChEDL)},\n  year = {2024},\n  note = {Version 1.5.2. https://github.com/CalebBell/chemicals}\n}',
 "And72": '@phdthesis{And72,\n  author = {Anderson, M. S.},\n  title = {Experimental equations of state for solid neon, argon, krypton, and xenon},\n  school = {Iowa State University},\n  year = {1972},\n  note = {Ames Laboratory report IS-T-537, https://www.osti.gov/biblio/4658659. Journal version: M. S. Anderson and C. A. Swenson, J. Phys. Chem. Solids 36, 145 (1975)}\n}',
 "Sch73": '@techreport{Sch73,\n  author = {Schwalbe, L. A.},\n  title = {Equilibrium vacancy concentration measurements in solid argon},\n  institution = {University of Illinois},\n  number = {COO-1198-996},\n  year = {1973},\n  note = {Thesis. https://www.osti.gov/biblio/4365972}\n}',
 "Marx82": '@phdthesis{Marx82,\n  author = {Marx, S. V.},\n  title = {Elastic constants of plastic crystals by Schaefer-Bergmann scattering: crystalline cyclohexane and deuteromethane},\n  school = {University of Illinois at Urbana-Champaign},\n  year = {1982},\n  note = {https://hdl.handle.net/2142/77349 (abstract)}\n}',
 "Mar14": '@article{Mar14,\n  author = {Marquet, P.},\n  title = {On the computation of moist-air specific thermal enthalpy},\n  journal = {Quarterly Journal of the Royal Meteorological Society},\n  volume = {141},\n  pages = {67},\n  year = {2015},\n  eprint = {1401.3125},\n  archivePrefix = {arXiv},\n  note = {Appendix B, quoting V. G. Manzhelii and Yu. A. Freiman, Physics of Cryocrystals (AIP, 1997)}\n}',
 "BS73": '@article{BS73,\n  author = {Brookeman, J. R. and Scott, T. A.},\n  title = {NQR study of the alpha-beta ordering transition in solid nitrogen as a function of pressure},\n  journal = {Journal of Low Temperature Physics},\n  volume = {12},\n  pages = {491},\n  year = {1973}\n}',
 "FGS77": '@article{FGS77,\n  author = {Fukushima, E. and Gibson, A. A. V. and Scott, T. A.},\n  title = {Pressure dependence of the melting and alpha-beta phase transition temperatures of carbon monoxide},\n  journal = {Journal of Low Temperature Physics},\n  volume = {28},\n  pages = {157},\n  year = {1977}\n}',
}
src = open("paper2/paper2_src.md", encoding="utf-8").read()
keys = [k for k, _ in re.findall(r"(?m)^- \*\*\[([A-Za-z0-9]+)\]\*\* (.+)$", src)]
for k in json.load(open("data/solid_measurements.json"))["references"]:
    if k not in keys:
        keys.append(k)
out, n_doi = [], 0
for k in keys:
    if k in dois and k not in NO_DOI:
        m = record(dois[k]["doi"])
        au = " and ".join(f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in m.get("author", []) if a.get("family")) or dois[k]["first_author"]
        year = (m.get("issued", {}).get("date-parts") or [[dois[k]["year"]]])[0][0]
        page = m.get("page") or m.get("article-number") or ""
        out.append("@article{%s,\n  author = {%s},\n  title = {%s},\n  journal = {%s},\n  volume = {%s},\n  pages = {%s},\n  year = {%s},\n  doi = {%s}\n}" % (
            k, tex(au), tex((m.get("title") or [""])[0]), tex((m.get("container-title") or [""])[0]), m.get("volume", ""), page, year, dois[k]["doi"]))
        n_doi += 1
    elif k in MANUAL:
        out.append(MANUAL[k])
    else:
        raise SystemExit("no BibTeX entry for " + k)
json.dump(cache, open(CACHE, "w"), ensure_ascii=False)
open("paper2/references.bib", "w", encoding="utf-8").write("\n\n".join(out) + "\n")
print(f"wrote paper2/references.bib: {len(out)} entries, {n_doi} with a DOI")
