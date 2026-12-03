"""Assemble the second manuscript ("The Solid in the Liquid").

  paper2_src.md + results_crossphase/tables.md  ->  paper2.md                 (complete Markdown manuscript)
                                                ->  paper2.html               (standalone page for local reading)
                                                ->  web/the-solid-in-the-liquid.html   (page body for publishing)

Maths is converted to MathML by pandoc, so the pages need no JavaScript.  Run from the repository root:
    .venv/bin/python paper2/build.py
"""
import os
import re
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

src = open(os.path.join(HERE, "paper2_src.md"), encoding="utf-8").read()
tables = open(os.path.join(ROOT, "results_crossphase", "tables.md"), encoding="utf-8").read()
parts = re.split(r"(?m)^(?=\*\*Table A?\d\.\*\*)", tables)
tab = {re.match(r"\*\*Table (A?\d)", p).group(1): p.strip() for p in parts if p.strip()}
for i, block in tab.items():
    src = src.replace(f"<!--TABLE{i}-->", block)
src = src.replace("<!--MEASREFS-->", open(os.path.join(ROOT, "results_crossphase", "refs.md"), encoding="utf-8").read().strip())
assert "<!--TABLE" not in src, "a table placeholder was not filled"
# \\rm is plain-TeX and not understood by every converter: write \\mathrm{...} in the assembled manuscript
src = re.sub(r"\{\\rm\s+([^{}]*)\}", lambda k: "{\\mathrm{" + k.group(1) + "}}", src)
open(os.path.join(HERE, "paper2.md"), "w", encoding="utf-8").write(src)

# ---- front matter ------------------------------------------------------------------------------
m = re.match(r"---\n(.*?)\n---\n(.*)", src, re.S)
meta = dict(re.findall(r'(?m)^(\w+):\s*"?(.*?)"?\s*$', m.group(1)))
body_md = m.group(2)
body_tex_md = body_md                      # LaTeX keeps \\tag; the MathML page turns it into trailing text below
# pandoc's MathML writer has no \tag: print equation numbers as trailing text instead
body_md = re.sub(r"\\tag\{([^}]*)\}", lambda k: r"\qquad\text{(" + k.group(1).replace("'", "′") + ")}", body_md)

html = subprocess.run(
    ["pandoc", "-f", "markdown+tex_math_dollars+pipe_tables+implicit_figures", "-t", "html5", "--mathml", "--syntax-highlighting=none", "--columns=100000"],
    input=body_md, capture_output=True, text=True, check=True).stdout

# ---- post-processing ---------------------------------------------------------------------------
html = re.sub(r"<table\b[^>]*>", '<div class="table-wrap"><table>', html).replace("</table>", "</table></div>")
html = re.sub(r"<colgroup>.*?</colgroup>", "", html, flags=re.S)        # let the browser size the columns
html = re.sub(r'(<math display="block".*?</math>)', r'<span class="eq">\1</span>', html, flags=re.S)


WIDTH = {"fig1": 820, "fig2": 700, "fig3": 800, "fig4": 700, "fig5": 992, "fig6": 660}   # display width cap in CSS px


def both_themes(k):
    src_, alt = k.group(1), k.group(2)
    dark = src_.replace(".png", "_dark.png")
    w = WIDTH[os.path.basename(src_)[:4]]
    # never shrink a figure below three quarters of its design width: on a phone it scrolls sideways instead of becoming unreadable
    st = f'style="width:{w}px;min-width:{int(0.75 * w)}px"'
    return ('<div class="fig-scroll">'
            f'<img class="fig-light" src="{src_}" alt="{alt}" {st} loading="lazy" />'
            f'<img class="fig-dark" src="{dark}" alt="{alt}" {st} loading="lazy" /></div>')


html = re.sub(r'<img src="(figures/[^"]+\.png)" alt="([^"]*)" />', both_themes, html)

STYLE = r"""
/* Layout: one reading column (about 68 characters) on a quiet paper-white page; figures and tables may run wider.
   Ink text, one blue accent taken from the figures, serif body with a technical sans for headings, captions and tables. */
:root{
  --bg:#fcfcfb; --surface:#f2f2ee; --fg:#15171a; --muted:#5a5c5f; --rule:#dcdbd5; --accent:#1c5fb5;
  --show-light:block; --show-dark:none;
  --font-body:"Source Serif 4","Iowan Old Style","Palatino Linotype",Georgia,serif;
  --font-head:"IBM Plex Sans","Helvetica Neue",Helvetica,Arial,sans-serif;
  --font-mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){ --bg:#1a1a19; --surface:#252523; --fg:#eceae6; --muted:#aaa9a1; --rule:#3b3b37; --accent:#86b5f3;
    --show-light:none; --show-dark:block; color-scheme:dark }
}
:root[data-theme="dark"]{ --bg:#1a1a19; --surface:#252523; --fg:#eceae6; --muted:#aaa9a1; --rule:#3b3b37; --accent:#86b5f3;
  --show-light:none; --show-dark:block; color-scheme:dark }

body{ background:var(--bg); color:var(--fg); font-family:var(--font-body); font-size:1.09rem; line-height:1.62;
  padding-block:2.5rem 5rem; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px));
  -webkit-text-size-adjust:100%; }
.paper{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,68ch) minmax(0,1fr); row-gap:0; }
.paper > *{ grid-column:2; min-width:0; }
.paper > figure, .paper > .table-wrap{ grid-column:1 / -1; justify-self:center; width:100%; max-width:62rem; }

header.masthead{ border-bottom:1px solid var(--rule); padding-bottom:1.6rem; margin-bottom:1.8rem; }
.kicker{ font-family:var(--font-head); font-size:.78rem; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); margin:0 0 .9rem; }
h1{ font-family:var(--font-head); font-weight:600; font-size:clamp(2rem, 5.2vw, 2.9rem); line-height:1.08; letter-spacing:-.015em; margin:0 0 .8rem; text-wrap:balance; }
.subtitle{ font-size:1.22rem; line-height:1.4; margin:0 0 1rem; text-wrap:balance; }
.byline{ font-family:var(--font-head); font-size:.86rem; color:var(--muted); margin:0; }
.keys{ display:grid; grid-template-columns:repeat(auto-fit, minmax(11rem, 1fr)); gap:1.1rem 2rem; margin:1.7rem 0 0; padding:0; }
.keys div{ margin:0; }
.keys dt{ font-family:var(--font-head); font-weight:600; font-size:1.75rem; line-height:1.1; font-variant-numeric:tabular-nums; }
.keys dd{ font-family:var(--font-head); font-size:.84rem; line-height:1.4; color:var(--muted); margin:.3rem 0 0; }

h2{ font-family:var(--font-head); font-weight:600; font-size:1.42rem; line-height:1.25; margin:2.6rem 0 .7rem; text-wrap:balance; }
h3{ font-family:var(--font-head); font-weight:600; font-size:1.08rem; line-height:1.3; margin:1.9rem 0 .5rem; text-wrap:balance; }
p{ margin:0 0 1rem; }
a{ color:var(--accent); text-underline-offset:.15em; }
a:focus-visible{ outline:2px solid var(--accent); outline-offset:2px; }
code{ font-family:var(--font-mono); font-size:.86em; background:var(--surface); padding:.08em .32em; border-radius:3px; overflow-wrap:anywhere; }
strong{ font-weight:600; }
ol, ul{ padding-left:1.4rem; margin:0 0 1rem; }
li{ margin-bottom:.35rem; }

#abstract + p{ background:var(--surface); padding:1.15rem 1.3rem; border-radius:4px; font-size:1.02rem; line-height:1.58; }

math{ font-size:1.04em; }
.eq{ display:block; overflow-x:auto; overflow-y:hidden; padding:.35rem 0; max-width:100%; }

figure{ margin:1.8rem 0 2rem; }
.fig-scroll{ overflow-x:auto; }
figure img{ max-width:100%; height:auto; margin:0 auto; }
.fig-light{ display:var(--show-light); }
.fig-dark{ display:var(--show-dark); }
figcaption{ font-family:var(--font-head); font-size:.86rem; line-height:1.5; color:var(--muted); max-width:68ch; margin:.8rem auto 0; }
figcaption strong{ color:var(--fg); }

.table-wrap{ overflow-x:auto; margin:.4rem 0 1.6rem; }
table{ border-collapse:collapse; font-family:var(--font-head); font-size:.82rem; line-height:1.35; font-variant-numeric:tabular-nums; margin:0 auto; }
th, td{ padding:.42rem .65rem; text-align:left; vertical-align:top; border-bottom:1px solid var(--rule); }
th{ font-weight:600; border-bottom:1.5px solid var(--fg); vertical-align:bottom; }
td:first-child, th:first-child{ white-space:nowrap; }
tbody tr:last-child td{ border-bottom:1.5px solid var(--fg); }

#references ~ ul{ font-size:.93rem; line-height:1.5; overflow-wrap:anywhere; list-style:none; padding-left:0; }
#references ~ ul li{ padding-left:1.6rem; text-indent:-1.6rem; margin-bottom:.45rem; }
footer.colophon{ border-top:1px solid var(--rule); margin-top:3rem; padding-top:1.1rem; font-family:var(--font-head); font-size:.82rem; color:var(--muted); }
@media (max-width: 48rem){ .table-wrap table{ width:max-content; max-width:none; margin:0; } .table-wrap th, .table-wrap td{ max-width:15rem; } }
@media (max-width: 30rem){ body{ font-size:1.02rem; } .keys dt{ font-size:1.5rem; } }
"""

HEAD = f"""<title>{meta["title"]}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap">
<style>{STYLE}</style>
"""

KEYS = [k.split("|", 1) for k in meta.get("keys", "").split(";;") if "|" in k]
MAST = (f"""<header class="masthead">
<p class="kicker">{meta.get("kicker", "Working draft · not peer reviewed")}</p>
<h1>{meta["title"]}</h1>
<p class="subtitle">{meta["subtitle"]}</p>
<p class="byline">{meta["author"]}{" · " + meta["affiliation"] if meta.get("affiliation") else ""}{" · " + meta["date"] if meta.get("date") else ""}</p>
<dl class="keys">
""" + "".join(f"<div><dt>{a.strip()}</dt><dd>{b.strip()}</dd></div>\n" for a, b in KEYS) + """</dl>
</header>
""")

FOOT = """<footer class="colophon">Every number, table and figure on this page is generated by the code in the accompanying repository
(<code>analysis/crossphase/</code>, outputs in <code>results_crossphase/</code>; measured values and their sources in
<code>data/solid_measurements.json</code>). Liquid properties: CoolProp 8.1.0 reference equations of state.</footer>
"""

page = HEAD + '<main class="paper">\n' + MAST + html + FOOT + "</main>\n"
os.makedirs(os.path.join(HERE, "web"), exist_ok=True)
open(os.path.join(HERE, "web", "the-solid-in-the-liquid.html"), "w", encoding="utf-8").write(page)
standalone = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
              '<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>\n<body style="margin:0">\n'
              + page + "</body>\n</html>\n")
open(os.path.join(HERE, "paper2.html"), "w", encoding="utf-8").write(standalone)
# ---- LaTeX and PDF ---------------------------------------------------------------------------------------------
PREAMBLE = r"""
\usepackage[a4paper,margin=2.3cm]{geometry}
\usepackage{pdflscape}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\footnotesize\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.12}}
\setlength{\emergencystretch}{2em}
\usepackage{titlesec}
\titleformat{\section}{\large\bfseries}{\thesection}{0.6em}{}
\titleformat{\subsection}{\normalsize\bfseries}{\thesubsection}{0.6em}{}
\usepackage[font=small,labelformat=empty]{caption}
\usepackage{xurl}
\usepackage{newunicodechar}
\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{β}{\ensuremath{\beta}}
\newunicodechar{γ}{\ensuremath{\gamma}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{≤}{\ensuremath{\le}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{³}{\textsuperscript{3}}
"""
open(os.path.join(HERE, "_preamble.tex"), "w", encoding="utf-8").write(PREAMBLE)
tex_md = (f"---\ntitle: \"{meta['title']}\"\nsubtitle: \"{meta['subtitle']}\"\nauthor: \"{meta['author']}\"\ndate: \"{meta.get('date', '')}\"\n"
          "documentclass: article\nfontsize: 10.5pt\n---\n" + body_tex_md)
tex = subprocess.run(["pandoc", "-f", "markdown+tex_math_dollars+pipe_tables+implicit_figures+autolink_bare_uris", "-t", "latex", "-s",
                      "--columns=100000", "--shift-heading-level-by=-1", "-H", os.path.join(HERE, "_preamble.tex"), "-V", "colorlinks=true", "-V", "linkcolor=black", "-V", "urlcolor=blue!45!black"],
                     input=tex_md, capture_output=True, text=True, check=True).stdout
os.remove(os.path.join(HERE, "_preamble.tex"))
if meta.get("affiliation"):                      # affiliation under the name; the PDF metadata keeps the bare name
    author_tex = "\\author{" + meta["author"] + "}"
    assert tex.count(author_tex) == 1, "author line not found in the LaTeX output"
    tex = tex.replace(author_tex, "\\author{" + meta["author"] + "\\\\[3pt] {\\normalsize " + meta["affiliation"] + "}}")

# Column layouts (fractions of the line width) keyed by table label; True = landscape page.  "0" = the scorecard.
LAYOUT = {
    "1": ([0.10, 0.13, 0.05, 0.05, 0.07, 0.07, 0.07, 0.30, 0.08, 0.08], True),
    "2": ([0.20, 0.06, 0.07, 0.19, 0.08, 0.07, 0.05, 0.08, 0.13, 0.07], True),
    "3": ([0.09, 0.14, 0.08, 0.08, 0.13, 0.13, 0.08, 0.12, 0.08], False),
    "A1": ([0.17, 0.08, 0.08, 0.11, 0.11, 0.12, 0.09, 0.12, 0.12], False),
    "A2": ([0.10, 0.17, 0.05, 0.05, 0.07, 0.07, 0.08, 0.05, 0.22, 0.08, 0.06], True),
    "A3": ([0.11, 0.07, 0.10, 0.10, 0.09, 0.09, 0.10, 0.09, 0.09, 0.10], False),
    "0": ([0.20, 0.18, 0.36, 0.26], False),
}


def spec(fr):
    n, tot = len(fr), sum(fr)
    return "@{}" + "".join(r">{\raggedright\arraybackslash}p{(\linewidth - %d\tabcolsep) * \real{%.4f}}" % (2 * (n - 1), f / tot) for f in fr) + "@{}"


def retable(mt):
    caption, group, cols, body, close = mt.group(1) or "", mt.group(3) or "", mt.group(4), mt.group(5), mt.group(6) or ""
    fr, land = LAYOUT.get(mt.group(2) or "0", LAYOUT["0"])
    if len(cols) != len(fr):
        fr = [1.0 / len(cols)] * len(cols)
    block = caption + group + r"\begin{longtable}[]{" + spec(fr) + "}" + body + r"\end{longtable}" + close
    return (r"\begin{landscape}" + "\n" + block + "\n" + r"\end{landscape}") if land else block


# file paths set in typewriter type may break after a slash or an underscore
tex = re.sub(r"\\texttt\{((?:[^{}]|\\[{}_])*)\}",
             lambda k: "\\texttt{" + k.group(1).replace("/", "/\\allowbreak{}").replace("\\_", "\\_\\allowbreak{}") + "}", tex)
n_tab = len(re.findall(r"\\begin\{longtable\}", tex))
tex = re.sub(r"(\\textbf\{Table (A?\d)\.\}[^\n]*\n\n)?(\{\\def\\LTcaptype\{none\}[^\n]*\n)?\\begin\{longtable\}\[\]\{@\{\}([lcr]+)@\{\}\}(.*?)\\end\{longtable\}(\n\})?",
             retable, tex, flags=re.S)
open(os.path.join(HERE, "paper2.tex"), "w", encoding="utf-8").write(tex)
pdf_ok = False
if shutil.which("tectonic"):
    r = subprocess.run(["tectonic", "-X", "compile", "paper2.tex"], cwd=HERE, capture_output=True, text=True)
    pdf_ok = r.returncode == 0
    if not pdf_ok:
        print(r.stderr[-3500:])
    else:
        over = [ln for ln in r.stderr.splitlines() if "Overfull" in ln]
        big = [ln for ln in over if float(re.search(r"\(([\d.]+)pt", ln).group(1)) > 15]
        miss = [ln for ln in r.stderr.splitlines() if "Missing character" in ln or "could not represent" in ln]
        print(f"tectonic: {n_tab} tables, {len(over)} overfull boxes, {len(big)} wider than 15 pt, {len(miss)} missing-glyph warnings")
        for ln in (big + miss)[:14]:
            print("   ", ln[:160])
print("wrote paper2.md, paper2.html, web/the-solid-in-the-liquid.html, paper2.tex" + (", paper2.pdf" if pdf_ok else " (no PDF)") + ";",
      len(page) // 1024, "KB;", html.count("<math"), "formulas;", html.count("<figure"), "figures;", html.count("<table"), "tables")
left = re.findall(r"\\[a-zA-Z]+\{[^<]{0,40}", re.sub(r"<math.*?</math>", "", html, flags=re.S))
print("unconverted TeX fragments:", left[:8])
print("formulas left as raw TeX:", len(re.findall(r'class="math (?:inline|display)"', html)))
