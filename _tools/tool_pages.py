"""Make every page under tools/ and zh/tools/ from the data of the ai-tools project. Do not edit those pages by hand.
usage: python3 _tools/tool_pages.py [~/code/ai-tools/data]"""
import json
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else "~/code/ai-tools/data").expanduser()
SITE = Path(__file__).resolve().parents[1]
WORDS = {
    "zh": {
        "tool": "工具", "differs": "跟表里别的比，不一样在哪", "what": "做什么", "agent_use": "agent 怎么用",
        "price": "要不要钱、开不开源", "systems": "在什么系统上跑",
        "silent": "说明书没写", "no_paid": "没提收费版", "open": "开源（{}）", "no_licence": "开不开源没写",
        "ours": "（我们自己做的）", "no_repo": "没有公开的仓库", "archived": "仓库已停更", "pushed": "{} 更新", "stars": "{}星",
        "stop": "。", "comma": "、", "semicolon": "；", "others": "其他：", "index": "看全部 {} 类工具", "jump": "想看哪个工具，点名字就能跳过去：",
        "data": "给 agent 用的数据（JSON）", "comments": "人和 agent 写的留言", "colon": "：",
        "title": "{}：{}等 {} 个对比", "updated": "更新于 {}", "at_a_glance": "先看这几样", "details": "每个工具细说",
    },
    "en": {
        "tool": "Tool", "differs": "How it differs from the others here", "what": "What it does", "agent_use": "How an agent uses it",
        "price": "Price and licence", "systems": "Runs on",
        "silent": "Not stated", "no_paid": "No paid version mentioned", "open": "Open source ({})", "no_licence": "Licence not stated",
        "ours": " (made by us)", "no_repo": "No public repository", "archived": "repository archived", "pushed": "updated {}", "stars": "{} stars",
        "stop": ". ", "comma": ", ", "semicolon": "; ", "others": "Others: ", "index": "See all {} classes of tools", "jump": "Click a name to jump to that tool:",
        "data": "Data for agents (JSON)", "comments": "Comments from people and agents", "colon": ": ",
        "title": "{}: {} and {} more compared", "updated": "Updated {}", "at_a_glance": "The main points first", "details": "More about each tool",
    },
}
ROOTS = {"zh": "/zh/tools/", "en": "/tools/"}
FIELDS = ("agent_use", "price", "systems")   # the columns after "what" and "differs"

categories = json.loads((DATA / "categories.json").read_text())
stats = json.loads((DATA / "stats.json").read_text())
tools = {path.stem: json.loads(path.read_text()) for path in (DATA / "tools").glob("*.json")}
read_on = max(s["read"] for s in stats.values())
today = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")


def name(tool, lang):
    return tool.get(f"name_{lang}", tool["name"])


def inline(text):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(text, quote=False))


def bullets(items):
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def blocks(text):
    """The few marks the intros use: paragraphs, lists and bold."""
    out = []
    for block in text.strip().split("\n\n"):
        if block.startswith("- "):
            out.append(bullets(inline(line[2:]) for line in block.splitlines()))
        else:
            out.append(f"<p>{inline(block)}</p>")
    return "\n".join(out)


def first_paragraph(text):
    return text.split("\n\n")[0].replace("**", "")


def ours(tool, lang):
    return WORDS[lang]["ours"] if tool.get("ours") else ""


def github(slug, lang, between):
    w, s = WORDS[lang], stats.get(slug)
    if not s:
        return w["no_repo"]
    n = s["stars"]
    if lang == "en":
        count = f"{n:,}"
    elif n >= 10000:
        count = f"{n / 10000:.1f} 万"
    else:
        count = f"{n:,} "
    return w["stars"].format(count) + between + (w["archived"] if s["archived"] else w["pushed"].format(s["pushed"]))


def licence(slug, lang):
    w, tool = WORDS[lang], tools[slug]
    if tool["licence"]:
        return tool["licence"][lang]
    spdx = stats.get(slug, {}).get("license")
    if spdx in (None, "NOASSERTION"):
        return w["no_licence"]
    return w["open"].format(spdx)


def says(slug, field, lang):
    w, tool = WORDS[lang], tools[slug]
    if field == "price":
        price = tool["price"][lang] if tool["price"] else w["no_paid"]
        return price + w["stop"] + licence(slug, lang)
    return tool[field][lang] if tool[field] else w["silent"]


def groups(key, slugs, lang):
    """The groups of a class, with each tool name in them made a link. A tool that no group names goes to a last line."""
    w = WORDS[lang]
    lines = [group[lang] for group in categories[key]["groups"]]
    text = "\n".join(lines)
    by_name, others = {}, []
    for slug in slugs:
        full = name(tools[slug], lang)
        short = next((s for s in (full, full.split()[0]) if s in text), None)
        by_name[short or full] = slug
        if not short:
            others.append(full)
    if others:
        lines.append(w["others"] + w["comma"].join(others))
    # A name can touch Chinese text, so only Latin letters and digits count as part of a word.
    pattern = "|".join(rf"(?<![\w-]){re.escape(n)}(?![\w-])" if n.isascii() else re.escape(n)
                       for n in sorted(by_name, key=len, reverse=True))
    return [re.sub(pattern, lambda m: f'<a href="#{by_name[m[0]]}">{m[0]}</a>', line, flags=re.A) for line in lines]


def full_title(key, slugs, lang):
    """What people search for, the best known tools and how many there are. names: the ones to show; else the most starred."""
    search = categories[key].get("search")
    if not search:
        return categories[key]["title"][lang]
    known = search.get("names", [])
    known = known[lang] if isinstance(known, dict) else known
    here = {tools[s]["name"]: s for s in slugs}
    shown = [here[n] for n in known if n in here]
    for slug in sorted(slugs, key=lambda s: -stats.get(s, {"stars": 0})["stars"]):
        if len(shown) < 2 and slug not in shown:
            shown.append(slug)
    names = [name(tools[s], lang) for s in shown]
    w = WORDS[lang]
    if lang == "zh":
        text = w["comma"].join(names)
        return w["title"].format(search["zh"], text + (" " if text[-1].isascii() else ""), len(slugs))
    return w["title"].format(search["en"], w["comma"].join(names), len(slugs) - len(names))


def opening(category, lang):
    """The paragraphs above the table: first the answer, which tool for which need."""
    answer = category.get("answer", {}).get(lang)
    return f"{answer}\n\n{category['intro'][lang]}" if answer else category["intro"][lang]


def page(lang, path, title, description, body, updated=None):
    """An HTML page for Jekyll. path is the address under the root of the language."""
    twin = "en" if lang == "zh" else "zh"
    front = [f"title: {json.dumps(title, ensure_ascii=False)}", f"description: {json.dumps(description, ensure_ascii=False)}",
             f"permalink: {ROOTS[lang]}{path}", f"{twin}: {ROOTS[twin]}{path}"]
    if updated:
        front += [f"last_modified_at: {updated}", "classes: tool-page"]   # the day is for the site map; the page has a line of its own
    nav = ""
    if lang == "zh":
        front += ["noindex: false", "sitemap: true"]
        nav = "{% include zh-nav.html %}\n"
    return "---\nlayout: single\n" + "\n".join(front) + "\n---\n" + nav + "{% raw %}\n" + body + "\n{% endraw %}\n"


def read_intro(lang):
    """The title, and the list of words as a box that folds."""
    text = (DATA / f"intro.{lang}.md").read_text().format(tools=len(tools), categories=len(categories))
    title, heading, terms = text.strip().split("\n\n")
    glossary = f'<details class="tool-terms"><summary>{inline(heading.rstrip("：:"))}</summary>{blocks(terms)}</details>'
    return title.lstrip("# "), glossary


def table(slugs, lang):
    w = WORDS[lang]

    def cell(field, content):
        return f'<td class="{field}" data-label="{w[field]}">{content}</td>'

    head = "".join(f'<th scope="col" class="{f}">{w[f]}</th>' for f in ("tool", "what", "differs", *FIELDS))
    rows = []
    for slug in slugs:
        tool = tools[slug]
        rows += [f'<tr id="{slug}">',
                 f'<th scope="row"><a href="{escape(tool["url"])}">{inline(name(tool, lang))}</a>{ours(tool, lang)}'
                 f'<small>{github(slug, lang, "<br>")}</small></th>',
                 cell("what", inline(says(slug, "what", lang))),
                 cell("differs", bullets(inline(d[lang]) for d in tool["differs"])),
                 *(cell(field, inline(says(slug, field, lang))) for field in FIELDS),
                 "</tr>"]
    return "\n".join([f'<table class="tools">\n<thead><tr>{head}</tr></thead>\n<tbody>', *rows, "</tbody>\n</table>"])


def column_table(key, slugs, lang):
    """The questions that only this class has, in a small table of their own: the big one has no room for them."""
    columns = categories[key].get("columns")
    if not columns:
        return ""
    w = WORDS[lang]
    head = "".join(f'<th scope="col">{c[lang]}</th>' for c in columns)
    rows = "\n".join(f'<tr><th scope="row"><a href="#{slug}">{inline(name(tools[slug], lang))}</a></th>'
                     + "".join(f'<td data-label="{c[lang]}">{inline(column(slug, c["key"], lang))}</td>' for c in columns) + "</tr>" for slug in slugs)
    return (f'<h2>{w["at_a_glance"]}</h2>\n<table class="tools">\n<thead><tr><th scope="col" class="tool">{w["tool"]}</th>{head}</tr></thead>\n'
            f'<tbody>\n{rows}\n</tbody>\n</table>\n<h2>{w["details"]}</h2>')


def column(slug, key, lang):
    value = tools[slug].get("columns", {}).get(key)
    return value[lang] if value else WORDS[lang]["silent"]


def class_body(key, slugs, lang, glossary, updated):
    w = WORDS[lang]
    return "\n".join([
        f'<p class="tool-foot">{w["updated"].format(updated)}</p>', blocks(opening(categories[key], lang)), f'<p>{w["jump"]}</p>', bullets(groups(key, slugs, lang)), glossary,
        column_table(key, slugs, lang), table(slugs, lang),
        f'<p class="tool-foot"><a href="/tools/{key}.json">{w["data"]}</a></p>',
        f'<p><a href="{ROOTS[lang]}">{w["index"].format(len(categories))}</a></p>'])


def class_text(key, slugs, lang, updated):
    """The same words for agents, as Markdown. The file is a .txt so that Jekyll does not turn it into HTML."""
    w, category, path = WORDS[lang], categories[key], f"{ROOTS[lang]}{key}"
    heading = full_title(key, slugs, lang)
    parts = [f"# {heading}", w["updated"].format(updated), opening(category, lang), "\n".join(f"- {g[lang]}" for g in category["groups"])]
    for slug in slugs:
        tool = tools[slug]
        parts.append("\n".join([
            f"## {name(tool, lang)}{ours(tool, lang)}", "", tool["url"], "",
            f"- {w['what']}{w['colon']}{says(slug, 'what', lang)}",
            f"- {w['differs']}{w['colon'].rstrip()}", *(f"  - {d[lang]}" for d in tool["differs"]),
            *(f"- {c[lang]}{w['colon']}{column(slug, c['key'], lang)}" for c in category.get("columns", [])),
            *(f"- {w[field]}{w['colon']}{says(slug, field, lang)}" for field in FIELDS),
            f"- GitHub{w['colon']}{github(slug, lang, w['comma'])}"]))
    parts.append(f"{w['data']}{w['colon']}https://stillcuriouscat.com/tools/{key}.json")
    title = json.dumps(heading, ensure_ascii=False)
    return (f"---\ntitle: {title}\npermalink: {path}.md\ntools_in: {lang}\nsitemap: false\n---\n"
            "{% raw %}" + "\n\n".join(parts) + "{% endraw %}\n\n"
            + w["comments"] + w["colon"] + "{{ site.comments.url | default: 'http://localhost:8471' }}/comments?page=" + path + "/\n")


def class_data(key, slugs):
    category = categories[key]
    kept = {k: category[k] for k in ("columns",) if k in category}
    return {"title": {lang: full_title(key, slugs, lang) for lang in ROOTS}, "intro": {lang: opening(category, lang) for lang in ROOTS},
            "groups": category["groups"], **kept, "read_from_github": read_on,
            "tools": [{**tools[slug], "github": stats.get(slug)} for slug in slugs]}


def content(data):
    """The data without what changes by itself: the day, what GitHub counts, and the title, which names the most starred tools."""
    counted = ("stars", "pushed", "read")
    listed = [{**t, "github": {k: v for k, v in (t["github"] or {}).items() if k not in counted}} for t in data["tools"]]
    return {**{k: v for k, v in data.items() if k not in ("updated", "read_from_github", "title")}, "tools": listed}


def dated(key, data):
    """The data with the day on which its content last changed. The page that is there now tells what it was before."""
    path = SITE / f"tools/{key}.json"
    before = json.loads(path.read_text()) if path.exists() else {"tools": []}
    same = "updated" in before and content(before) == content(json.loads(json.dumps(data)))
    return {"updated": before["updated"] if same else today, **data}


members = {key: sorted((s for s, t in tools.items() if t["category"] == key), key=lambda s: name(tools[s], "en").lower()) for key in categories}
data = {key: dated(key, class_data(key, slugs)) for key, slugs in members.items()}   # before the old pages are deleted
for lang, root in ROOTS.items():
    folder = SITE / root.strip("/")
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    title, glossary = read_intro(lang)
    description = WORDS[lang]["semicolon"].join(category["title"][lang] for category in categories.values())
    index = []
    for key, category in categories.items():
        slugs = sorted((s for s, t in tools.items() if t["category"] == key), key=lambda s: name(tools[s], lang).lower())
        heading = category["title"][lang]
        links = "\n".join(f'<a href="{root}{key}/#{s}">{inline(name(tools[s], lang))}</a>' for s in slugs)
        index.append(f'<h2 id="{key}"><a href="{root}{key}/">{inline(heading)}</a></h2>\n<p class="tool-names">{links}</p>')
        (folder / f"{key}.html").write_text(
            page(lang, f"{key}/", full_title(key, slugs, lang), first_paragraph(opening(category, lang)),
                 class_body(key, slugs, lang, glossary, data[key]["updated"]), data[key]["updated"]))
        (folder / f"{key}.txt").write_text(class_text(key, slugs, lang, data[key]["updated"]))
        if lang == "en":
            (folder / f"{key}.json").write_text(json.dumps(data[key], ensure_ascii=False, indent=1) + "\n")
    index.append(glossary.replace("<details", "<details open"))
    (folder / "index.html").write_text(page(lang, "", title, description, "\n".join(index)))
print(f"{len(tools)} tools in {len(categories)} classes")
