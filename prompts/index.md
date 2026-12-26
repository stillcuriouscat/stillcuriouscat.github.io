---
layout: single
title: "Prompt of the Day"
description: "One trick for talking to AI on each page, with prompts you can copy and use."
permalink: /prompts/
author_profile: true
zh: /zh/prompts/
---

One trick for talking to AI on each page, with prompts you can copy and use.

{% assign prompts = site.pages | where_exp: "p", "p.url contains '/prompts/'" | where_exp: "p", "p.posted" | where_exp: "p", "p.locale != 'zh-CN'" | sort: "posted" | reverse %}
{% for p in prompts %}
### [{{ p.title }}]({{ p.url }})

{{ p.posted | date: "%B %-d, %Y" }}
{: .page__meta}
{% endfor %}
