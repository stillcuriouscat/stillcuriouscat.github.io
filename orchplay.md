---
layout: single
title: "orchplay: one agent manages your other coding agents"
description: "orchplay is a free, open-source Linux tool by StillCuriousCat. One Claude Code or Codex agent manages your other AI coding agents and asks you on Slack."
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

**orchplay** is a free, open-source tool made by [StillCuriousCat](/). With orchplay, one AI agent manages your AI
coding agents. A coding agent is an AI program that writes code, such as Claude Code or Codex. The manager is also an
agent. It gives out tasks and checks finished work. It asks you on Slack when a decision is yours.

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
