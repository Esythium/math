"""Build or check the public catalog with Python 3.11+. No network or dependencies."""
import argparse
import datetime as dt
import hashlib
import html
import json
from pathlib import Path
import re

ROOT = "https://esythium.github.io/math/"
REPO = "https://github.com/Esythium/math"
BLOB = REPO + "/blob/main"
RAW = "https://raw.githubusercontent.com/Esythium/math"
ABOUT = "Independent, AI-assisted research in number theory, tensor theory and synthetic arithmetic cohomology."
e = html.escape
outputs = {}


def read(path):
    return Path(path).read_text(encoding="utf-8")


def emit(path, data):
    if path in outputs:
        raise ValueError(f"Duplicate path: {path}")
    outputs[path] = data if isinstance(data, bytes) else (data.rstrip() + "\n").encode()


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def records():
    bib = read("references.bib").strip().split("\n\n")
    entries = json.loads(read("catalog/manuscripts.json"))
    ids = [p["id"] for p in entries]
    if len(set(ids)) != len(ids) or set(ids) != {f.stem for f in Path("preprints").glob("*/*.pdf")}:
        raise ValueError("Manuscript IDs must match the PDF collection one to one")
    for p in entries:
        key, rev = p["id"], p["revision"]
        if not re.fullmatch(r"[A-Z][0-9]{2,}", key) or not re.fullmatch("[a-f0-9]{40}", rev):
            raise ValueError(key)
        name = key + ".pdf"
        folder = Path("preprints", key)
        pdf = (folder / name).read_bytes()
        if not pdf.startswith(b"%PDF-") or not (folder / p["tex"]).is_file():
            raise ValueError(f"{key}: missing PDF or TeX")
        entry, = [x for x in bib if x.splitlines()[0].endswith(key + ",")]
        if p["title"] not in entry.replace("--", "–") or (bool(p["authors"]) != ("author =" in entry)):
            raise ValueError(f"{key}: check bibliography")
        citation = re.search(r"url = \{(.*?)\}", entry).group(1)
        base = ROOT + f"papers/{key}/"
        raw = f"{RAW}/{rev}/preprints/{key}/"
        sources = [p["tex"]] + sorted(f.name for f in folder.glob("*.tex") if f.name != p["tex"])
        p.update(url=base, pdf_url=base + name, metadata_url=base + "metadata.json",
                 bibtex_url=base + "cite.bib", citation_url=citation,
                 source_url=f"{REPO}/tree/{rev}/preprints/{key}",
                 tex_urls=[raw + t for t in sources], pdf_sha256=hashlib.sha256(pdf).hexdigest(),
                 pdf_bytes=len(pdf), language="en")
        prefix = f"docs/papers/{key}/"
        emit(prefix + name, pdf)
        emit(prefix + "cite.bib", entry)
        emit(prefix + "metadata.json", dump(p))
        emit(prefix + "index.html", detail(p, entry))
    return entries


def link(href, label, cls=""):
    return f'<a href="{e(href)}" class="{cls}">{e(label)}</a>'


def date_label(p):
    date = dt.date.fromisoformat(p["manuscript_date"])
    return f"{date.day} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[date.month-1]} {date.year}"


def layout(title, desc, url, content, schema, meta="", path=""):
    js = dump(schema).replace("<", r"\u003c")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/atom+xml" title="Esythium · Papers" href="{ROOT}feed.atom">
<link rel="alternate" type="application/json" href="{url}{'metadata' if path else 'papers'}.json">
<link rel="icon" href="{path}mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{path}style.css">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="{'article' if path else 'website'}">
{meta}
<script type="application/ld+json">{js}</script>
</head>
<body>
<header><nav aria-label="Main"><a class="brand" href="{path or './'}"><img width="37" height="37" src="{path}mark.svg" alt="">Esythium</a>
<a href="{path or './'}">Papers</a><a href="{path}papers.json">JSON</a><a href="{REPO}">GitHub ↗</a></nav></header>
<main>{content}</main>
<footer><div><strong>Esythium</strong><span>Independent mathematical research</span></div>
<div>{link(path+'papers.json','JSON index')}{link(path+'references.bib','BibTeX')}{link(path+'feed.atom','Atom feed')}{link(BLOB+'/lean/README.md','Verification ↗')}</div>
<p>These AI-assisted manuscripts have different assumptions and verification histories. Inclusion implies no peer review or independent validation. The Collatz and Goldbach conjectures remain open here.</p></footer>
</body></html>"""


def detail(p, bib):
    key, title, url = p["id"], p["title"], p["url"]
    names = ", ".join(p["authors"]) or "No byline"
    tags = [("citation_title", title), *[("citation_author", a) for a in p["authors"]],
            ("citation_publication_date", p["manuscript_date"].replace("-", "/")),
            ("citation_pdf_url", p["pdf_url"]), ("citation_language", "en"),
            ("keywords", ", ".join(p["keywords"]))]
    schema = dict(name=title, headline=title, url=url, abstract=p["abstract"],
                  datePublished=p["manuscript_date"], inLanguage="en", keywords=p["keywords"],
                  creativeWorkStatus=p["status"], pagination=f"1–{p['pages']}",
                  encoding={"@type": "MediaObject", "contentUrl": p["pdf_url"], "encodingFormat": "application/pdf"})
    schema = {"@context": "https://schema.org", "@type": "ScholarlyArticle", **schema}
    if p["authors"]:
        schema["author"] = [{"@type": "Person", "name": a} for a in p["authors"]]
    if "doi" in p:
        tags.append(("citation_doi", p["doi"]))
        schema["sameAs"] = "https://doi.org/" + p["doi"]
    meta = "\n".join(f'<meta name="{k}" content="{e(v)}">' for k,v in tags)
    related = "".join(link(v, k+" ↗") for k,v in p["related"].items())
    if related:
        related = f"<h3>Related material</h3>{related}"
    primary = "DOI · " + p["doi"] if "doi" in p else "Original record ↗"
    content = f"""
<article class="paper">
<a class="back" href="../../">← All papers</a>
<div class="eyebrow">{key} &nbsp; / &nbsp; {e(p['subject'])} &nbsp; / &nbsp; {e(p['status'])}</div>
<h1>{e(title)}</h1>
<div class="byline"><strong>{e(names)}</strong> · <time datetime="{p['manuscript_date']}">{date_label(p)}</time> · {p['pages']} pages</div>
<div class="reading"><div class="copy">
<h2>Abstract</h2><p>{e(p['abstract'])}</p>
<h2>Scope and evidence</h2><p>{e(p['scope'])}</p>
<h2>Keywords</h2><p class="keywords">{e(' · '.join(p['keywords']))}</p>
</div><aside aria-label="Files and references">
{link(key+'.pdf','Read PDF ↗','primary')}
{link(p['source_url'],'LaTeX source ↗')}{link('cite.bib','BibTeX')}{link('metadata.json','Metadata · JSON')}
{link(p['citation_url'],primary)}
{related}
<h3>Repository version</h3>{link(REPO+'/commit/'+p['revision'],p['revision'][:10]+' ↗')}
</aside></div>
<details><summary>Bibliographic entry</summary><pre>{e(bib)}</pre></details>
</article>"""
    return layout(title, p["result"], url, content, schema, meta, "../../")


def home(papers):
    subjects = list(dict.fromkeys(p["subject"] for p in papers))
    controls = "".join(f'<option>{e(s)}</option>' for s in sorted(subjects))
    rows, parts = [], []
    for p in papers:
        key = p["id"]
        folder = "papers/" + key + "/"
        terms = " ".join([*p["keywords"],p["abstract"],p["question"],p["scope"]])
        names = ", ".join(p["authors"]) or "No byline"
        parts.append({"@type":"ScholarlyArticle","name":p["title"],"url":p["url"]})
        rows.append(f"""<li class="record" data-subject="{e(p['subject'])}" data-terms="{e(terms)}">
<div class="code">{key}</div><div class="entry">
<div class="eyebrow">{e(p['subject'])} <span>·</span> {e(p['status'])}</div>
<h2>{link(folder,p["title"])}</h2><p>{e(p['result'])}</p>
<div class="info">{e(names)} &nbsp;·&nbsp; {date_label(p)} &nbsp;·&nbsp; {p['pages']} pages</div></div>
<a class="pdf" href="{folder}{key}.pdf" aria-label="{key} PDF">PDF ↗</a></li>""")
    content = f"""
<section class="intro">
<div><div class="eyebrow">Mathematics &nbsp; / &nbsp; Esythium</div>
<h1>Research papers</h1><p>{ABOUT}</p></div>
<img src="orbits.svg" alt="" width="362" height="204">
</section>
<section aria-label="Manuscript list">
<div class="tools"><strong id="count" aria-live="polite">{len(rows)} papers</strong>
<div hidden id="filters"><select aria-label="Filter by subject"><option value="">All subjects</option>{controls}</select>
<label><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.8"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="Search papers" aria-label="Search papers"></label></div></div>
<ol>{''.join(rows)}</ol>
<p hidden id="empty">No matching papers. <button type="button">Clear filters</button></p>
</section>
<script src="search.js" defer></script>"""
    return layout("Research papers · Esythium",ABOUT,ROOT,content,
                  {"@context":"https://schema.org","@type":"CollectionPage","name":"Esythium · Research papers",
                   "url":ROOT,"hasPart":parts})


def feeds(papers):
    urls = [ROOT] + [p["url"] for p in papers]
    emit("docs/sitemap.xml", '<?xml version="1.0" encoding="utf-8"?>\n'
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
         ''.join(f'<url><loc>{url}</loc></url>\n' for url in urls) + '</urlset>')
    latest = max(dt.datetime.fromisoformat(p["revision_date"]) for p in papers)
    items = []
    for p in papers:
        authors = "".join(f"<author><name>{e(a)}</name></author>" for a in p["authors"])
        items.append(f"""<entry><id>{p['url']}</id><title>{e(p['title'])}</title>
<updated>{p['revision_date']}</updated>{authors}
<link href="{p['url']}"/><link rel="enclosure" type="application/pdf" href="{p['pdf_url']}"/>
<summary>{e(p['result'])} {e(p['scope'])}</summary></entry>""")
    emit("docs/feed.atom",f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<id>{ROOT}</id><title>Esythium · Mathematics</title><updated>{latest.isoformat()}</updated>
<author><name>Esythium catalog</name></author><link href="{ROOT}"/><link rel="self" href="{ROOT}feed.atom"/>
{chr(10).join(items)}
</feed>""")


def readme(papers):
    begin, end = "<!-- papers:start -->", "<!-- papers:end -->"
    intro, old = read("README.md").split(begin)
    tail = old.split(end)[1]
    rows = []
    for p in papers:
        key = p["id"]
        name = ", ".join(p["authors"]) or "No byline"
        rows.append(f"""### {key} · [{p['title']}]({p['url']})

{name} · {date_label(p)} · {p['status']} · [PDF](preprints/{key}/{key}.pdf) · [TeX](preprints/{key}/{p['tex']}) · [JSON]({p['metadata_url']})

**{p['question']}** {p['result']} {p['scope']}""")
    emit("README.md", intro + begin + "\n\n" + "\n\n".join(rows) + "\n\n" + end + tail)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    papers = records()
    readme(papers)
    feeds(papers)
    emit("docs/index.html",home(papers))
    emit("docs/papers.json",dump(dict(schema_version=1,collection="Esythium · Mathematics",
         url=ROOT,repository=REPO,description=ABOUT,notice="Inclusion does not imply peer review or validation.",
         count=len(papers),papers=papers)))
    emit("docs/references.bib",read("references.bib"))
    bad = []
    for name, data in outputs.items():
        path = Path(name)
        if not path.is_file() or path.read_bytes() != data:
            if args.write:
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(data)
            else:
                bad.append(name)
    stale = [f.as_posix() for f in Path("docs/papers").rglob("*") if f.is_file() and f.as_posix() not in outputs]
    if bad or stale:
        raise SystemExit(f"Run python build_site.py --write for {bad}. Review unexpected files: {stale}")
    print(f"Catalog OK: {len(papers)} papers, {len(outputs)} generated files")


if __name__ == "__main__":
    main()
