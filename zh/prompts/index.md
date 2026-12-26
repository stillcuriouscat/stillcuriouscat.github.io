---
layout: single
title: "今天学一招"
description: "一页讲一招写提示词的办法，配几句复制就能用的话。"
permalink: /zh/prompts/
en: /prompts/
---

{% include zh-nav.html %}

一页讲一招写提示词的办法，配几句复制就能用的话。

{% assign prompts = site.pages | where_exp: "p", "p.url contains '/zh/prompts/'" | where_exp: "p", "p.posted" | sort: "posted" | reverse %}
{% for p in prompts %}
### [{{ p.title | remove: "今天学一招：" }}]({{ p.url }})

{{ p.posted | date: "%Y-%m-%d" }}
{: .page__meta}
{% endfor %}
