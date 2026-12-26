---
layout: single
title: "orchplay: run several Claude Code and Codex sessions, one agent manages them"
description: "Run several Claude Code and Codex sessions, and let one agent manage them. It asks you on Slack. orchplay is free and open source, for Linux."
permalink: /orchplay/
author_profile: true
header:
  og_image: /assets/images/orchplay-demo.jpg
zh: /zh/orchplay/
software:
  name: orchplay
  repository: https://github.com/stillcuriouscat/orchplay
  languages: [Python, Bash]
  platform: Linux
  license: https://opensource.org/license/mit
  keywords: [Claude Code, Codex, omp, coding agents, multi-agent, orchestrator, Slack, Herdr]
---

**Run several Claude Code and Codex sessions, and let one agent manage them.** That agent gives out tasks, checks
finished work and asks you on Slack when a decision is yours. You answer from your phone. **orchplay** is the free,
open-source tool that does this on Linux, made by [StillCuriousCat](/).

[Get orchplay on GitHub](https://github.com/stillcuriouscat/orchplay){: .btn .btn--primary}
[Install it](https://github.com/stillcuriouscat/orchplay#install){: .btn .btn--inverse}

<video autoplay muted loop playsinline width="960" height="540" style="width: 100%; height: auto;" poster="/assets/images/orchplay-demo.jpg" aria-label="Animation: the orchestrator starts an agent, checks its work and asks a question on Slack">
  <source src="/assets/images/orchplay-demo.mp4" type="video/mp4">
</video>

*An animation of orchplay. The manager starts an agent, checks its work and asks a question on Slack.*

<video id="video" controls preload="none" playsinline width="1920" height="1080" style="width: 100%; height: auto;" poster="/assets/images/orchplay-88s.jpg" aria-label="The full 88-second animation, with sound">
  <source src="/assets/images/orchplay-88s.mp4" type="video/mp4">
</video>

*The full animation is 88 seconds long and has sound.*

## What can I use to manage several Claude Code and Codex agents?

If you want one agent to manage them, use orchplay. You talk to that agent only. It talks to the others.

orchplay calls this agent the **orchestrator**. The orchestrator is a Claude Code agent or a Codex agent. You do not need both. All the agents run in
[Herdr TUI](https://herdr.dev/tui/), a free terminal app. The orchestrator uses the `orch` command to do these things:

- It sees the state of every agent. Blocked agents come first.
- It starts a new agent and sends it a task.
- It sends a follow-up to a running agent.
- It collects the result.
- It closes an agent after the agent writes a handoff note.

This command starts a new agent on a project:

```bash
~/.claude/skills/orch/orch dispatch \
  --project ~/code/app --name app-fix \
  --prompt "Fix the failing login test"
```

## Which tool should I use to run several coding agents?

| Tool | Who manages the agents | Where it runs | When you are away | Agents | Price |
|---|---|---|---|---|---|
| **orchplay** | One agent, a Claude Code or a Codex | A terminal on Linux, inside Herdr | Questions come to Slack; you answer there | Claude Code, Codex, omp | Free, MIT |
| [Orca](https://orca.dev) | You, or one agent that splits the work (experimental) | Desktop app for macOS, Windows, Linux | Give it jobs from Slack. When it needs a decision it waits in Orca; you can answer from its phone app (beta) | Any agent that runs in a terminal | Free, MIT |
| [Orchestrator.inc](https://orchestrator.inc) (was Agent Orchestrator) | A main agent plans and hands out the work | Desktop app for macOS, Windows, Linux | Its iPhone and Android app: push and reply | More than 35 | Free on your machine, Apache-2.0; cloud from $20 a month |
| [Cezar](https://cezar.run) | You, or a "Manager" agent you chat with | Web page or desktop app, on your computer or a server | Phone browser (Cezar on a server); its phone app is not in the stores yet. Can post one-way notices to Slack or Discord | Claude Code, Codex, OpenCode and 8 more | Free, MIT |
| [Ordewell](https://ordewell.ai) | A planner splits your goal into tasks; you run the plan, or let it run itself | Desktop app, terminal, VS Code | Its iPhone app, not in the App Store yet | Claude Code, Codex and 12 more | Free, Apache-2.0 |
| [T3 Code](https://t3.codes) | You; an agent can also hand work to others | Desktop, web, iPhone, Android | Its phone app; alerts need a free T3 Connect sign-in | Claude Code, Codex and more | Free, MIT |
| [Gas Town](https://github.com/gastownhall/gastown) (new work lands in [Gas City](https://github.com/gastownhall/gascity) first) | A "Mayor" agent you tell what you want | A terminal with tmux, plus a web dashboard: macOS, Linux, Windows through WSL | Can send urgent problems to Slack, email or SMS, one way | Claude Code, Codex, Copilot, Gemini and more | Free, MIT |
| [Agent view](https://code.claude.com/docs/en/agent-view) in Claude Code | You | `claude agents`, in a terminal | Not part of agent view. [Remote Control](https://code.claude.com/docs/en/remote-control) lets you continue a Claude Code session from your phone | Claude Code | Comes with Claude Code |
| [Projects](https://code.claude.com/docs/en/claude-projects) in Claude Code (beta) | One conversation with Claude starts a thread for each task | claude.ai, the desktop app or the Claude phone app; threads run in the cloud or on your computer | You check and steer the threads from your phone | Claude | Comes with paid Claude plans (still rolling out) |
| [tmux](https://github.com/tmux/tmux/wiki) | You | A terminal on Linux, macOS or BSD | You connect to the computer and look | Any program | Free |

Pick by what you want:

- **A desktop app with bots you can give jobs from Slack:** Orca.
- **A board that follows each change through CI and review until it is ready to merge:** Orchestrator.inc.
- **A web page on your own server, with workflows:** Cezar.
- **A plan you can edit before you run it:** Ordewell.
- **Agents on all your computers in one inbox, from desktop, web or phone:** T3 Code.
- **20 to 30 agents in a terminal under one main agent:** Gas Town.
- **Only Claude Code, nothing to install:** agent view.
- **Only Claude, one conversation that hands out the work, in the Claude app:** Projects.
- **Only terminals that stay open:** tmux.
- **A terminal on Linux, one agent that does the managing, and its questions answered in Slack:** orchplay.


## How can a coding agent ask me a question on Slack?

Give the agent a command that posts to Slack and reads your reply. In orchplay this command is `slack-dm`. It works
with any agent that can run a shell command. It also works without Herdr.

Every message has a number. Every question has a number too. You can answer many questions in one line:

```text
Bot  #20 The migration script is ready. Before I run it:
     20.1 Run it on staging first?  A) yes  B) no
     20.2 Keep the old column?  A) yes  B) no
You  20.1.A 20.2.A
```

You can answer hours later. The number still leads to the right question. The agent checks Slack every 30 seconds. With Codex it can
take up to a minute, and Codex reads your answer only after it finishes what it is doing.

## How do my agents keep working while I am away?

A timer wakes the orchestrator. The example schedule has three times each workday: 09:50, 14:00 and 21:30. You can
change the times.

Each time, the orchestrator looks at your projects. It gives new tasks to free agents. It looks for blocked agents. It
sends you the questions that only you can answer. Between these times it reminds you of only one thing at a time, and
names the one step that takes you a minute or two.

You write its rules in one text file. The file says what good work means to you. orchplay has a template for this file.
The template tells the orchestrator to check finished work and to send bad work back.

## Can one agent manage both Claude Code and Codex?

Yes. The orchestrator can start Claude Code, Codex and omp agents. You see all of them in one list. To start a Codex
agent, add `--kind codex` to the command above.

## How does a new agent continue the work of an old one?

The old agent writes a handoff note before it closes. The note says what is done, what is not done and what comes next.
The new agent reads the note first. It compares the note with git. Then it gets its task.

orchplay has two skills for this: `handoff` and `load-handover`. A skill is a text file with instructions for an agent.
The skills work with Claude Code, Codex and omp.

## What does it cost?

orchplay is free. Its license is MIT. Your agents use your own Claude Code, Codex or omp plan.

## How do I install orchplay?

You need Linux, Python 3, a Slack workspace and [Herdr TUI](https://herdr.dev/tui/). The orchestrator also needs Claude Code or Codex,
installed and logged in.

1. Clone the repository and link its skills. The [install section](https://github.com/stillcuriouscat/orchplay#install)
   has the commands.
2. [Create a Slack app](https://github.com/stillcuriouscat/orchplay#1-create-the-slack-app). The README has the
   settings to paste.
3. [Send yourself a test message](https://github.com/stillcuriouscat/orchplay#3-try-it). Answer it on your phone.
4. [Set up the orchestrator](https://github.com/stillcuriouscat/orchplay#set-up-the-orchestrator).

With Codex, also do the steps that the README marks "Codex".

The code is at [github.com/stillcuriouscat/orchplay](https://github.com/stillcuriouscat/orchplay). My other tools are on
the [projects page](/projects/).

orchplay is not OrchPlayMusic. OrchPlayMusic is a music program for studying orchestral pieces.
