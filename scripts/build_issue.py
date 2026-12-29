"""Build one issue of a brief and file the previous one under its date.

Usage:
    python build_issue.py <skill>/briefs/<id> <issue.json> <articles.html>

Writes briefs/<id>/pages/index.html from assets/template.html, or from the brief's own
template.html if it has one, with the settings in its brief.json. If the folder already holds an
index.html with an older issue, that page is first copied to <its date>.html. Building the same
date again replaces that issue. Stops, writing nothing, if a check fails.
Input formats: references/issue-format.md.
"""
import ast, datetime, html, json, re, sys
from pathlib import Path

MORE = '<div class="more"><button type="button" id="more">再看一篇</button><span id="left" role="status"></span></div>'
PRIVATE = re.compile(r"[A-Za-z]:[\\/]Users|AppData|/Users/|/home/|[\w.+-]+@[\w-]+\.\w+")


def past_issues(page):
    m = re.search(r"const issues=(\[.*?\]);\n", page, re.S)
    if not m:
        sys.exit("index.html has no issues list: is it a brief page?")
    return [list(x) for x in ast.literal_eval(m[1])]


def main(brief, meta_file, articles_file):
    brief, bad = Path(brief), []
    folder = brief / "pages"
    conf = json.loads((brief / "brief.json").read_text(encoding="utf-8"))
    topics = conf["topics"]
    palettes = json.loads((Path(__file__).parent.parent / "assets/palettes.json").read_text(encoding="utf-8"))
    look = conf.get("look", "white")
    if look not in palettes:
        bad.append(f"look must be one of {', '.join(palettes)}")
    meta = json.loads(Path(meta_file).read_text(encoding="utf-8"))
    body = Path(articles_file).read_text(encoding="utf-8").strip()
    day = datetime.date.fromisoformat(meta["date"])
    e = lambda t: html.escape(str(t), quote=True)

    follow = re.search(r'<section id="followup">.*?</section>', body, re.S)
    if follow:
        body = body.replace(follow[0], "").strip()
    arts = re.findall(r"<article\b([^>]*)>(.*?)</article>", body, re.S)
    ids = []
    extras = 0
    for attrs, inner in arts:
        i = re.search(r'\bid="([\w-]+)"', attrs)
        name = i[1] if i else "(no id)"
        ids.append(name)
        cats = re.search(r'data-c="([^"]*)"', attrs)
        if not cats or not cats[1] or set(cats[1].split()) - set(topics):
            bad.append(f"{name}: data-c must use {', '.join(topics)}")
        extra = "extra" in attrs
        extras += extra
        if extra and not re.search(r"\bhidden\b", attrs):
            bad.append(f"{name}: an extra needs the hidden attribute")
        for need, what in ((r'class="cat"', "a .cat line"), (r"<h2>", "an <h2>"), (r'class="src">\s*<a href="https://', "a source link in .src")):
            if not re.search(need, inner):
                bad.append(f"{name}: missing {what}")
    if len(arts) == extras:
        bad.append("no main story")
    if len(set(ids)) != len(ids):
        bad.append("two articles share an id")
    targets = set(ids) | ({"followup"} if follow else set())
    hidden = {n for n, (a, _) in zip(ids, arts) if "extra" in a}
    places = meta.get("pins", []) if conf.get("map") else []
    for p in places:
        if p["to"] not in targets or p["to"] in hidden:
            bad.append(f"pin {p['name']}: no visible story '{p['to']}'")
    for text, where in ((body + (follow[0] if follow else ""), "articles"), (json.dumps(meta, ensure_ascii=False), "issue.json")):
        hit = PRIVATE.search(text)
        if hit:
            bad.append(f"{where}: private information? '{hit[0]}'")

    index, issues, archived = folder / "index.html", [], None
    if index.exists():
        old = index.read_text(encoding="utf-8")
        issues = past_issues(old)
        if issues and issues[0][0] > str(day):
            bad.append(f"the page already has a newer issue, {issues[0][0]}")
        elif issues and issues[0][0] != str(day):
            archived = folder / f"{issues[0][0]}.html"
    if bad:
        sys.exit("Not built:\n- " + "\n- ".join(bad))

    issues = [[str(day), "".join(meta["headline"])]] + [x for x in issues if x[0] != str(day)]
    pins = "\n".join(
        f'<a class="pin {"up" if p.get("up") else "dn"}" style="left:{min((p["lon"] + 130) / 285 * 100, 86):.1f}%;top:{(72 - p["lat"]) * 1.25 / 134 * 100:.1f}%" '
        f'href="#{e(p["to"])}"><b>{e(p["name"])}</b><span>{e(p["note"])}</span></a>' for p in places)
    dots = " ".join(f'{p["lon"]},{p["lat"]}' for p in places)
    fill = {
        "DATE": f"{day.year} 年 {day.month} 月 {day.day} 日，星期{'一二三四五六日'[day.weekday()]}",
        "HEADLINE": "".join(f"<span>{e(x)}</span>" for x in meta["headline"]),
        "LEAD": e(meta["lead"]),
        "TITLE": e(conf["title"]),
        "ABOUT": e(conf["about"]),
        "FILTERS": "\n".join(f'<button type="button" id="f-{k}" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{e(v)}</button>'
                             for k, v in {"all": "全部", **topics}.items()),
        "MAP": f'<div class="map">\n<svg id="map"{" data-arc" if meta.get("arc") else ""} data-dots="{dots}" viewBox="-130 0 285 134" aria-hidden="true"></svg>\n{pins}\n</div>'
               if places else '<div class="map" hidden></div>',
        "PALETTE": palettes[look],
        "KEY": conf.get("key", "") + str(day),
        "ARTICLES": body,
        "MORE": MORE if extras else "",
        "FOLLOWUP": follow[0] + "\n" if follow else "",
        "SOURCES": "、".join(map(e, meta["sources"])) + "。",
        "CUTOFF": f"内容截至{e(conf['clock'])} {e(meta['cutoff'])}。",
        "ISSUES": json.dumps(issues, ensure_ascii=False).replace("<", "\\u003c"),
    }
    own = brief / "template.html"
    page = (own if own.exists() else Path(__file__).parent.parent / "assets/template.html").read_text(encoding="utf-8")
    page = re.sub(r"\{\{([A-Z]+)\}\}", lambda m: fill[m[1]], page)

    folder.mkdir(parents=True, exist_ok=True)
    if archived:
        archived.write_text(old, encoding="utf-8", newline="\n")
    index.write_text(page, encoding="utf-8", newline="\n")
    print(f"Built {day}: {len(arts) - extras} stories, {extras} extras, {len(issues)} issues in the calendar.")
    for n, want, what in ((len(arts) - extras, conf["stories"], "stories"), (extras, conf["extras"], "extras")):
        if n != want:
            print(f"Note: {n} {what}, the brief's setting is {want}.")
    if archived:
        print(f"The previous issue is now {archived.name}.")
    print("Next: site.mjs pack, then deploy.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
