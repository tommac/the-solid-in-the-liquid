"""Look up the DOI of every reference of the second paper in Crossref and keep it only when the registered title,
first author and year all match the reference as cited.  Writes data/reference_dois.json.

A DOI is accepted when (i) the registered title, normalised, is contained in the cited text or shares at least 90 %
of its words with the cited title, (ii) the first author's family name occurs in the cited text and (iii) the year
occurs in the cited text.  Everything else is left without a DOI.  Standard library only (network needed)."""
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

UA = "reference-check/1.0 (python-urllib)"


def norm(t):
    t = re.sub(r"<[^>]+>", " ", t)                         # mark-up in registered titles
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def lookup(text):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": text[:400], "rows": 4,
                                                                      "select": "DOI,title,author,issued,container-title,volume,page"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)["message"]["items"]


refs = {}
src = open("paper2/paper2_src.md", encoding="utf-8").read()
for k, v in re.findall(r"(?m)^- \*\*\[([A-Za-z0-9]+)\]\*\* (.+)$", src):
    refs[k] = v
for k, v in json.load(open("data/solid_measurements.json"))["references"].items():
    refs.setdefault(k, v)

out = {}
for key, text in sorted(refs.items()):
    nt = norm(text)
    best = None
    try:
        items = lookup(text)
    except Exception as e:                                  # one retry
        time.sleep(3)
        try:
            items = lookup(text)
        except Exception as e2:
            print(f"{key:8s} lookup failed: {e2}"); continue
    for it in items:
        title = (it.get("title") or [""])[0]
        ntitle = norm(title)
        if len(ntitle) < 12:
            continue
        words = ntitle.split()
        share = sum(1 for w in words if w in nt.split()) / len(words)
        fam = norm((it.get("author") or [{}])[0].get("family", ""))
        year = str((it.get("issued", {}).get("date-parts") or [[None]])[0][0])
        ok = (ntitle in nt or share >= 0.9) and fam and fam in nt and year in text
        if ok and (best is None or share > best["share"]):
            best = dict(doi=it["DOI"], title=re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", title)).strip(), year=year, first_author=(it.get("author") or [{}])[0].get("family", ""),
                        journal=(it.get("container-title") or [""])[0], share=round(share, 3), contained=ntitle in nt)
    if best:
        out[key] = best
        print(f"{key:8s} {best['doi']:38s} {best['year']} {best['first_author'][:14]:14s} share={best['share']:.2f} contained={best['contained']}  {best['title'][:70]}")
    else:
        print(f"{key:8s} -- no accepted match --   {text[:90]}")
    time.sleep(0.35)
json.dump(out, open("data/reference_dois.json", "w"), indent=1, ensure_ascii=False)
print(f"\n{len(out)} of {len(refs)} references have an accepted DOI")
