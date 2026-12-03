"""Second pass over data/reference_dois.json: fetch each DOI's own Crossref record and keep the DOI only if the volume
and the first page (or article number) of that record occur in the reference as cited.  Also tries a small list of
DOIs proposed by hand.  Standard library only (network needed)."""
import json
import re
import time
import urllib.parse
import urllib.request

UA = "reference-check/1.0 (python-urllib)"
src = open("paper2/paper2_src.md", encoding="utf-8").read()
refs = {k: v for k, v in re.findall(r"(?m)^- \*\*\[([A-Za-z0-9]+)\]\*\* (.+)$", src)}
for k, v in json.load(open("data/solid_measurements.json"))["references"].items():
    refs.setdefault(k, v)
d = json.load(open("data/reference_dois.json"))
MANUAL = {"CCS58": "10.1098/rspa.1958.0167", "RS82": "10.1139/p82-037", "And72": None, "GJ29": "10.1021/ja01383a003", "RH43": "10.1021/ja01248a047",
          "Mar14": "10.1002/qj.2335"}


def record(doi):
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)["message"]


out = {}
cand = {k: v["doi"] for k, v in d.items()}
for k, doi in MANUAL.items():
    if doi:
        cand[k] = doi
for key in sorted(cand):
    doi, text = cand[key], refs[key]
    try:
        m = record(doi)
    except Exception as e:
        print(f"{key:8s} {doi:36s} record not found ({e})"); time.sleep(0.4); continue
    vol = str(m.get("volume", ""))
    page = str(m.get("page", "")).split("-")[0] or str(m.get("article-number", ""))
    year = str((m.get("issued", {}).get("date-parts") or [[None]])[0][0])
    title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", (m.get("title") or [""])[0])).strip()
    fam = (m.get("author") or [{}])[0].get("family", "")
    nums = re.findall(r"\d+", text)
    ok_vol = vol != "" and vol in nums
    ok_page = page != "" and (page in nums or page.lstrip("0") in nums or page.lower() in text.lower())
    ok_year = year in text or str(int(year) - 1) in text if year.isdigit() else False
    ok = ok_vol and ok_page and ok_year
    print(f"{key:8s} {'KEEP' if ok else 'DROP'} {doi:36s} {(m.get('container-title') or [''])[0][:38]:38s} vol {vol:>4s} p {page:>8s} {year}  [{'v' if ok_vol else '-'}{'p' if ok_page else '-'}{'y' if ok_year else '-'}]  {title[:48]}")
    if ok:
        out[key] = dict(doi=doi, title=title, year=year, first_author=fam, journal=(m.get("container-title") or [""])[0], volume=vol, page=page)
    time.sleep(0.3)
json.dump(out, open("data/reference_dois.json", "w"), indent=1, ensure_ascii=False)
print(f"\n{len(out)} DOIs kept of {len(cand)} candidates; {len(refs)} references in all")
