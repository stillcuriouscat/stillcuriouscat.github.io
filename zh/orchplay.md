---
layout: single
title: "orchplay：让一个 agent 替你管其他编程 agent"
description: "orchplay 是 StillCuriousCat 做的免费开源工具，在 Linux 上运行。一个 Claude Code 或 Codex agent 管你的其他 AI 编程 agent，该你决定的事在 Slack 上问你。"
permalink: /zh/orchplay/
header:
  og_image: /assets/images/orchplay-demo.jpg
en: /orchplay/
---

{% include zh-nav.html %}

**orchplay** 是 [StillCuriousCat](/zh/) 做的免费开源工具：让一个 AI agent 管你的 AI 编程 agent。编程 agent 是会写代码的 AI 程序，比如 Claude Code 和 Codex。总管自己也是一个 agent：派活，检查做完的活，该你决定的事在 Slack 上问你。

[在 GitHub 上看 orchplay](https://github.com/stillcuriouscat/orchplay){: .btn .btn--primary}
[安装](https://github.com/stillcuriouscat/orchplay#install){: .btn .btn--inverse}

<video autoplay muted loop playsinline width="960" height="540" style="width: 100%; height: auto;" poster="/assets/images/orchplay-demo.jpg" aria-label="动画：总管启动一个 agent，检查做完的活，在 Slack 上提问">
  <source src="/assets/images/orchplay-demo.mp4" type="video/mp4">
</video>

*orchplay 的演示动画：总管启动一个 agent，检查做完的活，在 Slack 上提问。*

<video id="video" controls preload="none" playsinline width="1920" height="1080" style="width: 100%; height: auto;" poster="/assets/images/orchplay-88s.jpg" aria-label="88 秒的完整动画，有声音">
  <source src="/assets/images/orchplay-88s.mp4" type="video/mp4">
</video>

*完整的动画有 88 秒，带英文配音。*

## 想同时管好几个 Claude Code 和 Codex，用什么？

想让一个 agent 去管它们，就用 orchplay。你只和这个 agent 说话，其他 agent 由它去管。

orchplay 把这个 agent 叫作**总管**（orchestrator）。总管可以是一个 Claude Code agent，也可以是一个 Codex agent，两个装一个就行。所有 agent 都在
[Herdr TUI](https://herdr.dev/tui/) 里运行，Herdr TUI 是一个免费的终端程序。总管用 `orch` 命令做这几件事：

- 看每个 agent 的状态，卡住的排在最前面。
- 启动新的 agent，把任务发过去。
- 给正在运行的 agent 追加要求。
- 收结果。
- 让 agent 写好交接文件，再关掉这个 agent。

下面这条命令在一个项目里启动新的 agent：

```bash
~/.claude/skills/orch/orch dispatch \
  --project ~/code/app --name app-fix \
  --prompt "Fix the failing login test"
```

## 编程 agent 怎么在 Slack 上问我问题？

给 agent 一个命令，让它能往 Slack 发消息，也能读你的回复。orchplay 里的这个命令叫 `slack-dm`。能运行 shell 命令的 agent
都能用，没有 Herdr 也能用。

每条消息有编号，每个问题也有编号。你可以用一行字回答好几个问题：

```text
Bot  #20 迁移脚本写好了。运行之前想问：
     20.1 先在测试环境跑一遍吗？ A) 先跑  B) 直接上正式环境
     20.2 旧的那一列再留一周吗？ A) 留  B) 现在就删
你   20.1.A 20.2.A
```

过几个小时再回也行，编号会对上原来的问题。agent 每 30 秒查一次 Slack。用 Codex 时最多要等一分钟，而且要等 Codex 干完手上的活停下来，才会读你的回复。

## 我不在电脑前，agent 怎么继续干活？

定时器会叫醒总管。示例里的时间是每个工作日三次：09:50、14:00 和 21:30，你可以改。

每次醒来，总管会看一遍你的项目，给空闲的 agent 派新的活，找出卡住的 agent，再把只有你能回答的问题发给你。总管平时一次只催你一件事，写明一两分钟就能做完的那一步。

总管的规矩写在一个文本文件里，由你来写：什么样的活算做得好。orchplay 带了一份模板。模板要求总管检查做完的活，做得不好就退回去重做。

## 一个总管能同时管 Claude Code 和 Codex 吗？

能。总管可以启动 Claude Code、Codex 和 omp，所有 agent 都列在一张表里。要启动 Codex，在上面那条命令里加上 `--kind codex`。

## 新的 agent 怎么接着旧的 agent 往下做？

旧的 agent 关掉之前先写一份交接文件：做完了什么，没做完什么，下一步是什么。新的 agent 先读这份文件，再和 git 里的记录核对，然后才接到任务。

orchplay 为这件事带了两个 skill：`handoff` 和 `load-handover`。skill 是写给 agent 看的说明文件。这两个 skill 支持 Claude Code、Codex 和 omp。

## 要花钱吗？

orchplay 免费，许可证是 MIT。agent 用的是你自己的 Claude Code、Codex 或 omp 额度。

## 怎么安装 orchplay？

你需要 Linux、Python 3、一个 Slack 工作区和 [Herdr TUI](https://herdr.dev/tui/)。总管还需要装好并登录 Claude Code 或 Codex。

1. 下载仓库，把里面的 skill 链接好。命令在 README 的 [Install](https://github.com/stillcuriouscat/orchplay#install) 一节。
2. [建一个 Slack app](https://github.com/stillcuriouscat/orchplay#1-create-the-slack-app)。README 里有现成的配置，粘贴就行。
3. [给自己发一条测试消息](https://github.com/stillcuriouscat/orchplay#3-try-it)，在手机上回复。
4. [配置总管](https://github.com/stillcuriouscat/orchplay#set-up-the-orchestrator)。

用 Codex 的话，README 里标了 Codex 的步骤也要做。

代码在 [github.com/stillcuriouscat/orchplay](https://github.com/stillcuriouscat/orchplay)。我的其他工具在[项目页](/zh/projects/)。

orchplay 和 OrchPlayMusic 是两样东西。OrchPlayMusic 是学管弦乐配器用的音乐软件。
