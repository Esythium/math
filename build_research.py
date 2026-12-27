"""Build or check the research catalog. Python 3.11+, no dependencies."""
import argparse
import datetime
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = "https://esythium.github.io/math/"
URL = ROOT + "research/"
DIR = Path("docs/research")
LEVELS = {"note": "Research note", "draft": "Research draft"}
STATUSES = {"current": "Current", "corrected": "Corrected", "withdrawn": "Withdrawn"}
NOTICE = ("The Esythium collection includes AI-assisted research notes and stage drafts. "
          "Check each statement's assumptions, evidence, verification and limitations. "
          "Inclusion implies no peer review or independent validation.")
TEXT = ("project", "slug", "level", "kind", "evidence", "verification", "status", "title",
        "statement", "assumptions", "basis", "limits", "created_at", "updated_at", "digest", "previous")
e = html.escape


def timestamp(value):
    parsed = datetime.datetime.fromisoformat(value)
    if "T" not in value or parsed.utcoffset() != datetime.timedelta():
        raise ValueError("Expected UTC ISO timestamp")
    return parsed


def records():
    result = []
    for path in sorted(DIR.rglob("record.json")):
        r = json.loads(path.read_text(encoding="utf-8"))
        if type(r) is not dict or set(r) != {*TEXT, "tags", "refs", "version"}:
            raise ValueError(f"{path}: invalid fields")
        if any(type(r[key]) is not str for key in TEXT):
            raise ValueError(f"{path}: expected strings")
        for key in ("project", "slug"):
            if not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", r[key]) or "--" in r[key] or r[key].endswith("-"):
                raise ValueError(f"{path}: invalid identifier")
        if path != DIR / r["project"] / r["slug"] / "record.json":
            raise ValueError(f"{path}: invalid location")
        if r["level"] not in LEVELS or r["status"] not in STATUSES:
            raise ValueError(f"{path}: invalid level or status")
        if type(r["version"]) is not int or r["version"] < 1 or not r["title"].strip():
            raise ValueError(f"{path}: invalid title or version")
        if not re.fullmatch(r"[a-f0-9]{64}", r["digest"]):
            raise ValueError(f"{path}: invalid digest")
        if (r["version"] == 1 and r["previous"]) or (r["version"] > 1 and not re.fullmatch(r"[a-f0-9]{64}", r["previous"])):
            raise ValueError(f"{path}: invalid previous digest")
        if timestamp(r["created_at"]) > timestamp(r["updated_at"]):
            raise ValueError(f"{path}: invalid dates")
        for key in ("tags", "refs"):
            if type(r[key]) is not list or any(type(item) is not str for item in r[key]):
                raise ValueError(f"{path}: invalid array")
        for url in r["refs"]:
            parts = urlsplit(url)
            if not url.startswith("https://") or not parts.hostname or parts.username or parts.password or re.search(r"[\s\x00-\x1f\x7f\\]", url):
                raise ValueError(f"{path}: invalid reference")
        url = f"{URL}{r['project']}/{r['slug']}/"
        result.append({**r, "url": url, "record_url": url + "record.json"})
    return sorted(result, key=lambda r: (timestamp(r["updated_at"]), r["project"], r["slug"]), reverse=True)


def link(url, label, cls=""):
    return f'<a href="{e(url)}" class="{cls}">{e(label)}</a>'


def layout(title, description, url, body, root, research, metadata):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Esythium</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/json" href="{metadata}">
<link rel="icon" href="{root}mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css">
<link rel="stylesheet" href="{research}research.css">
</head>
<body>
<header><nav aria-label="Main"><a class="brand" href="{root}"><img width="37" height="37" src="{root}mark.svg" alt="">Esythium</a>
<a href="{root}">Papers</a><a href="{research}">Research</a><a href="{research}index.json">JSON</a></nav></header>
<main>{body}</main>
<footer><div><strong>Esythium</strong><span>Independent mathematical research</span></div>
<div>{link(research+'index.json', 'Research index · JSON')}{link(root+'papers.json', 'Papers index · JSON')}</div>
<p>{e(NOTICE)}</p></footer>
</body></html>'''


def status(r):
    return {"current": "Current", "corrected": "Corrected. Consult this version.",
            "withdrawn": "Withdrawn. Do not rely on this statement."}[r["status"]]


def excerpt(text, limit=600):
    return text if len(text) <= limit else text[:limit].rstrip() + "…"


def detail(r):
    labels = {"statement": "Statement", "assumptions": "Assumptions", "basis": "Basis and argument",
              "limits": "Limitations", "evidence": "Evidence", "verification": "Verification"}
    sections = "\n".join(f'<h2>{label}</h2><p class="plain">{e(r[key])}</p>' for key, label in labels.items())
    refs = "".join(link(url, url + " ↗") for url in r["refs"])
    if refs:
        refs = "<h3>References</h3>" + refs
    body = f'''
<article class="paper research-entry">
<a class="back" href="../../">← All research records</a>
<div class="eyebrow">{e(r['project'])} · {LEVELS[r['level']]} · {e(r['kind'])}</div>
<h1>{e(r['title'])}</h1>
<div class="byline"><span class="status {r['status']}">{status(r)}</span> · Version {r['version']} · Updated <time datetime="{e(r['updated_at'])}">{e(r['updated_at'])}</time></div>
<div class="reading"><div class="copy">{sections}
<h2>Keywords</h2><p class="keywords">{e(' · '.join(r['tags']))}</p></div>
<aside aria-label="Record information">
{link('record.json', 'Record · JSON', 'primary')}{refs}
<h3>Version information</h3>
<p>Created <time datetime="{e(r['created_at'])}">{e(r['created_at'])}</time></p>
<p class="fingerprint">Content fingerprint: <code>{e(r['digest'])}</code></p>
<p class="fingerprint">Previous version: <code>{e(r['previous']) or '—'}</code></p>
</aside></div>
</article>'''
    return layout(r["title"], status(r) + " " + excerpt(r["statement"], 160), r["url"], body, "../../../", "../../", "record.json")


def row(r):
    href = f"{r['project']}/{r['slug']}/"
    terms = " ".join([r["slug"], *r["tags"]])
    return f'''<li class="record research-row" data-level="{r['level']}" data-terms="{e(terms)}">
<div class="entry"><div class="eyebrow">{e(r['project'])} · {e(r['kind'])} · <span class="status {r['status']}">{status(r)}</span></div>
<h2>{link(href, r['title'])}</h2><p class="plain">{e(excerpt(r['statement']))}</p>
<div class="info">Version {r['version']} · Updated {e(r['updated_at'][:10])} · {e(' · '.join(r['tags']))}</div></div>
{link(href+'record.json', 'JSON ↗', 'pdf')}</li>'''


def home(entries):
    groups = []
    for level, title in LEVELS.items():
        items = [row(r) for r in entries if r["level"] == level]
        description = "Individual results, observations and open questions." if level == "note" else "Stage manuscripts documenting research, evidence and remaining gaps."
        groups.append(f'''<section class="research-group" data-group="{level}" aria-label="{title}s">
<h2 class="group-title">{title}s</h2><p>{description}</p>
<ol>{''.join(items)}</ol>{'<p>No records yet.</p>' if not items else ''}
</section>''')
    body = f'''
<section class="intro"><div><div class="eyebrow">Mathematics / Esythium</div>
<h1>Research records</h1><p>{e(NOTICE)}</p><p class="research-links">{link('../', 'Research papers ↗')} · {link('index.json', 'Machine-readable index ↗')}</p></div></section>
<div class="tools"><strong id="count" aria-live="polite">{len(entries)} records</strong>
<div hidden id="filters"><select aria-label="Filter by level"><option value="">All levels</option><option value="note">Research notes</option><option value="draft">Research drafts</option></select>
<label><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.8"/><path d="m15 15 6 6"/></svg><input type="search" placeholder="Search records" aria-label="Search records"></label></div></div>
{''.join(groups)}
<p hidden id="empty">No matching records. <button type="button">Clear filters</button></p>
<script src="search.js" defer></script>'''
    return layout("Research records", NOTICE, URL, body, "../", "./", "index.json")


def json_index(entries):
    keys = ("project", "slug", "level", "kind", "status", "title", "statement", "assumptions", "limits",
            "tags", "evidence", "verification", "version", "updated_at", "digest", "previous", "url", "record_url")
    return json.dumps(dict(schema_version=1, collection="Esythium · Research records", url=URL,
                           notice=NOTICE, count=len(entries), records=[{k: r[k] for k in keys} for r in entries]),
                      ensure_ascii=False, indent=2)


def markdown_text(value):
    return ''.join(c if c.isalnum() or c == ' ' else f'&#{ord(c)};' for c in ' '.join(value.split()))


def readme(entries):
    begin, end = "<!-- research:start -->", "<!-- research:end -->"
    intro, old = Path("README.md").read_text(encoding="utf-8").split(begin)
    _, tail = old.split(end)
    rows = [f"- [{markdown_text(r['title'])}]({r['url']}) · {LEVELS[r['level']]} · {STATUSES[r['status']]} · v{r['version']} · {markdown_text(' · '.join(r['tags']))}" for r in entries[:12]]
    return intro + begin + "\n\n" + ("\n".join(rows) or "No research records yet.") + "\n\n" + end + tail


def sitemap(entries):
    papers = json.loads(Path("docs/papers.json").read_text(encoding="utf-8"))["papers"]
    urls = [ROOT] + [p["url"] for p in papers] + [URL] + [r["url"] for r in entries]
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'<url><loc>{e(url)}</loc></url>\n' for url in urls) + '</urlset>')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    entries = records()
    outputs = {DIR / "index.html": home(entries), DIR / "index.json": json_index(entries),
               Path("README.md"): readme(entries), Path("docs/sitemap.xml"): sitemap(entries)}
    for r in entries:
        outputs[DIR / r["project"] / r["slug"] / "index.html"] = detail(r)
    stale = [str(p) for p in DIR.rglob("index.html") if p not in outputs]
    if stale:
        raise SystemExit(f"Review unexpected pages (retain a withdrawn record when applicable): {stale}")
    bad = []
    for path, content in outputs.items():
        data = (content.rstrip() + "\n").encode("utf-8")
        if not path.is_file() or path.read_bytes() != data:
            if args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            else:
                bad.append(str(path))
    if bad:
        raise SystemExit(f"Run python build_research.py --write for {bad}")
    print(f"Research catalog OK: {len(entries)} records, {len(outputs)} generated files")


if __name__ == "__main__":
    main()
