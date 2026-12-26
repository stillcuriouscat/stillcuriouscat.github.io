---
layout: single
title: "stillcuriouscat：编程 agent 的工具和文章"
description: "关于 AI 编程 agent、Claude Code 和安全的开源工具与文章。orchplay、Permission Patrol 和 votype 都在这里。"
permalink: /zh/
comments: false
en: /
---

{% include zh-nav.html %}

StillCuriousCat 写 AI 开发工具和安全方面的文章，也做给编程 agent 和 Linux 用的开源工具。最新的是 [orchplay](/zh/orchplay/)：让一个 AI agent 管你的编程 agent，该你决定的事在 Slack 上问你。[Permission Patrol](/zh/posts/permission-patrol-ai-security-guard-for-claude-code/) 在 Claude Code 运行脚本之前先读脚本。用 [votype](https://github.com/stillcuriouscat/votype) 可以在 Linux 的任何程序里说话打字。全部项目在[项目页](/zh/projects/)。

## 最近的文章

{% assign zh_posts = site.pages | where_exp: "p", "p.url contains '/zh/posts/'" | sort: "date" | reverse %}
{% for post in zh_posts %}
### [{{ post.title }}]({{ post.url }})

{{ post.date | date: "%Y-%m-%d" }}　{{ post.excerpt }}
{% endfor %}
