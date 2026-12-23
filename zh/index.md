---
layout: single
title: "stillcuriouscat：编程 agent 的工具和文章"
description: "关于 AI 编程 agent、Claude Code 和安全的开源工具与文章。orchplay、Permission Patrol 和 votype 都在这里。"
permalink: /zh/
en: /
---

{% include zh-nav.html %}

写 AI 开发工具、安全和 Claude Code。

**新的：[orchplay](/zh/orchplay/)。** 让一个 agent 管你的其他编程 agent，该你决定的事在 Slack 上问你。全部项目在[项目页](/zh/projects/)。

## 最近的文章

{% assign zh_posts = site.pages | where_exp: "p", "p.url contains '/zh/posts/'" | sort: "date" | reverse %}
{% for post in zh_posts %}
### [{{ post.title }}]({{ post.url }})

{{ post.date | date: "%Y-%m-%d" }}　{{ post.excerpt }}
{% endfor %}
