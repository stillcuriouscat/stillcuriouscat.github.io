"""Make one page under zh/prompts/ from one "今天学一招" post. The words stay; an older post loses experiment and sources.
usage: python3 _tools/prompt_page.py 2026-12-24.md SLUG   (the file name is the date)"""
import json
import re
import sys
from pathlib import Path

post, slug, site = Path(sys.argv[1]), sys.argv[2], Path(__file__).parents[1]
date = post.stem
title, body = re.search(r"^\*(今天学一招：[^*]*)\*[^\n]*\n(.*)", post.read_text().strip(), re.M | re.S).groups()
# Older posts only: the experiment, and a last part that names a source on each line.
body = re.sub(r"^\*(真跑过，差多少|我做了一个小试验)\*\n.*?(?=^\*)", "", body, flags=re.M | re.S)
before, _, sources = body.partition("*别人是怎么写的*")
if "<http" in sources:
    # A source line is "<address|what it is for>：“the Chinese half sentence”（kind）".
    rows = re.findall(r"\|([^>\n]*)>：(“.*”)", sources)
    body = before + "*别人常这样写*\n" + "".join(f"• {re.sub('（[^（）]*）$', '', label)}：{half}\n" for label, half in rows)


def markdown(text):
    """The text between two code boxes. Each line of a post is a paragraph, and list lines stay together."""
    text = re.sub(r"^\*(用途 [^*]*)\*$|^(\d\. .*)$", r"### \1\2", text, flags=re.M)
    text = re.sub(r"^\*([^*\n]+)\*", r"## \1", text, flags=re.M)
    text = re.sub(r"^• ", "- ", text, flags=re.M)
    text = "\n\n".join(filter(None, text.splitlines()))
    return re.sub(r"^(- .*)\n\n(?=- )", r"\1\n", text, flags=re.M)


parts = re.split(r"(^```\n.*?^```$)", body, flags=re.M | re.S)
content = "\n\n".join(part if i % 2 else markdown(part) for i, part in enumerate(parts)).strip()
first = re.search(r"^## .*\n\n(.*)$", content, re.M)[1]
en_line = f"\nen: /prompts/{slug}/" if (site / "prompts" / f"{slug}.md").exists() else ""
page = f"""---
layout: single
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(first, ensure_ascii=False)}
permalink: /zh/prompts/{slug}/{en_line}
posted: {date}
---

{{% include zh-nav.html %}}

{date}
{{: .page__meta}}

{content}

{{% include prompt-copy.html %}}
"""
(site / "zh/prompts" / f"{slug}.md").write_text(page)
