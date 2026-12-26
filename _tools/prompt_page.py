"""Make one page under zh/prompts/ from one "今天学一招" post. It only takes text out: the experiment and every source.
usage: python3 _tools/prompt_page.py POST.md SLUG"""
import json
import re
import sys
from pathlib import Path

post, slug = Path(sys.argv[1]).read_text(), sys.argv[2]
body = post.split("\n---\n", 1)[1].strip()
title, date = re.match(r"\*(今天学一招：.*?)\* · (\S+)", body).groups()
why = re.search(r"^\*为什么有效\*\n(.*?)(?=^\*)", body, re.M | re.S)[1].strip()
hint, uses = re.search(r"^\*你可以怎么用\*(.*?)\n(.*?)(?=^\*别人是怎么写的\*)", body, re.M | re.S).groups()
# A line of the last part is "<address|what it is for>：“the Chinese half sentence”（kind）".
rows = re.findall(r"\|([^>\n]*)>：(“.*”)", body.split("*别人是怎么写的*", 1)[1])

why = why.replace("\n• ", "\n\n- ", 1).replace("\n• ", "\n- ")
uses = re.sub(r"^\*(用途 .*)\*$", r"### \1", uses.strip(), flags=re.M)
others = "\n".join(f"- {re.sub('（[^（）]*）$', '', label)}：{half}" for label, half in rows)
page = f"""---
layout: single
title: {json.dumps(title, ensure_ascii=False)}
description: {json.dumps(why.splitlines()[0], ensure_ascii=False)}
permalink: /zh/prompts/{slug}/
posted: {date}
---

{{% include zh-nav.html %}}

{date}
{{: .page__meta}}

## 为什么有效

{why}

## 你可以怎么用{hint}

{uses}

## 别人常这样写

{others}

{{% include prompt-copy.html %}}
"""
(Path(__file__).parents[1] / "zh/prompts" / f"{slug}.md").write_text(page)
print(f"zh/prompts/{slug}.md: {len(rows)} lines from other people")
