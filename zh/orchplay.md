---
layout: single
title: "orchplay：同时开好几个 Claude Code 和 Codex，让一个 agent 替你管"
description: "同时开好几个 Claude Code 和 Codex，让一个 agent 替你管，该你决定的事在 Slack 上问你。orchplay 免费开源，在 Linux 上运行。"
permalink: /zh/orchplay/
header:
  og_image: /assets/images/orchplay-demo.jpg
en: /orchplay/
---

{% include zh-nav.html %}

**同时开好几个 Claude Code 和 Codex，让一个 agent 替你管。** 这个 agent 派活，检查做完的活，该你决定的事在 Slack 上问你，你用手机回就行。**orchplay** 就是做这件事的工具，在 Linux 上运行，免费开源，是 [StillCuriousCat](/zh/) 做的。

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

## 同时开好几个编程 agent，该用哪个工具？

| 工具 | 谁来管这些 agent | 在哪里用 | 人不在电脑前 | 能用哪些 agent | 要不要钱 |
|---|---|---|---|---|---|
| **orchplay** | 一个 agent 替你管，可以是 Claude Code，也可以是 Codex | Linux 的终端，要装 Herdr | 问题发到 Slack，在 Slack 里回 | Claude Code、Codex、omp | 免费，MIT 许可证 |
| [Orca](https://orca.dev) | 你自己，或者一个 agent 替你拆活（这个功能还在试验） | macOS、Windows、Linux 的桌面软件 | 能在 Slack 里给它派活；要你拿主意时，它在 Orca 里等你，你可以在它的手机应用（测试版）上回 | 能在终端里跑的 agent 都行 | 免费，MIT |
| [Orchestrator.inc](https://orchestrator.inc)（原名 Agent Orchestrator） | 一个主 agent 拆活、派活 | macOS、Windows、Linux 的桌面软件 | 它的 iPhone 和安卓应用：有提醒，能回话 | 35 种以上 | 在自己电脑上免费，Apache-2.0；用它的云，每月 20 美元起 |
| [Cezar](https://cezar.run) | 你自己，或者一个叫 Manager 的 agent，你跟它聊天 | 网页或桌面软件，装在自己电脑或服务器上 | 用手机浏览器（Cezar 装在服务器上时）；手机应用还没上架。能往 Slack 或 Discord 发通知，只能发，不能回 | Claude Code、Codex、OpenCode 等 11 种 | 免费，MIT |
| [Ordewell](https://ordewell.ai) | 一个负责做计划的 agent 把目标拆成任务；你来开始执行，也可以让它自己跑 | 桌面软件、终端、VS Code | 它的 iPhone 应用，还没上架 | Claude Code、Codex 等 14 种 | 免费，Apache-2.0 |
| [T3 Code](https://t3.codes) | 你自己；一个 agent 也能把活分给别的 agent | 电脑、网页、iPhone、安卓 | 它的手机应用；要收提醒，得登录免费的 T3 Connect | Claude Code、Codex 等 | 免费，MIT |
| [Gas Town](https://github.com/gastownhall/gastown)（新功能先出在 [Gas City](https://github.com/gastownhall/gascity)） | 一个叫 Mayor（市长）的 agent，你告诉它要做什么 | 装了 tmux 的终端，另有一个网页看板：macOS、Linux，Windows 要用 WSL | 能把紧急的问题发到 Slack、邮件或短信，只能发，不能回 | Claude Code、Codex、Copilot、Gemini 等 | 免费，MIT |
| Claude Code 自带的 [agent view](https://code.claude.com/docs/en/agent-view) | 你自己 | 终端里敲 `claude agents` | agent view 本身不能在手机上用；用 [Remote Control](https://code.claude.com/docs/en/remote-control) 可以在手机上接着用一个 Claude Code 会话 | Claude Code | Claude Code 自带 |
| Claude Code 的 [Projects](https://code.claude.com/docs/en/claude-projects)（测试版） | 你跟 Claude 在一个对话里说事，它给每件事开一个线程 | claude.ai、桌面应用或 Claude 手机应用；线程在云上跑，也可以在你的电脑上跑 | 在手机上看各个线程、给它们指方向 | Claude | Claude 付费套餐自带（还在分批开放） |
| [tmux](https://github.com/tmux/tmux/wiki) | 你自己 | Linux、macOS、BSD 的终端 | 你自己连回那台电脑看 | 任何程序 | 免费 |

按你要什么来挑：

- **想要一个桌面软件，里面的机器人能从 Slack 派活：** Orca。
- **想要一块看板，每处改动一直跟到过了测试和审查、可以合并：** Orchestrator.inc。
- **想要一个装在自己服务器上的网页，还能排流程：** Cezar。
- **想在执行前先看计划、改计划：** Ordewell。
- **想在一个收件箱里看好几台电脑上的 agent，电脑、网页、手机都能看：** T3 Code。
- **想在终端里让一个主 agent 带 20 到 30 个 agent：** Gas Town。
- **只用 Claude Code，不想装别的：** agent view。
- **只用 Claude，想在 Claude 应用里跟一个对话说事，让它分活：** Projects。
- **只想让终端窗口一直开着：** tmux。
- **在 Linux 终端里干活，想让一个 agent 替你管，在 Slack 里回它的问题：** orchplay。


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
