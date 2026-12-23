---
title: "Harness Engineering：从原则到实践"
date: 2026-03-02
excerpt: "AI agent 写的“端到端测试”里全是 mock（假替身），怎么教它去核对真实环境的状态？这篇文章综合了 OpenAI、Anthropic 和 Mitchell Hashimoto 的想法，再加上我把这些原则写进 Claude Code Skill 时学到的教训。"
permalink: /zh/posts/harness-engineering-from-principles-to-practice/
en: /posts/harness-engineering-from-principles-to-practice/
---

{% include zh-nav.html %}

> AI agent 写的“端到端测试”里全是 mock（假替身），怎么教它去核对真实环境的状态？

## 这篇文章讲什么

Harness Engineering 是 2025 年底出现的一门新学问，核心是一句话：**与其写更好的提示词，不如搭更好的环境**。OpenAI、Anthropic，还有 Mitchell Hashimoto、Martin Fowler 这些独立的声音，从不同角度贡献了基础想法。

我在给一个 Linux 语音输入工具做端到端测试时，把这些想法综合起来，写成了一个 Claude Code Skill（可以反复使用的 agent 指令模板），然后反复测试，直到它能稳定地引导 agent 做对。这篇文章讲三层：

1. **Harness Engineering 的核心想法**：每个来源贡献了什么，在哪里说到了一起
2. **我的理解**：对要和硬件打交道的项目，哪些想法最要紧
3. **实践：把原则写进 Skill**：怎么把方法论变成 agent 能执行的指令，以及路上踩过的坑

---

## Part 1：Harness Engineering 的核心想法

### 什么是 harness

测试用的 harness（测试框架）不是新东西，但在 2025 年，它在 AI agent 这里有了新的意思：**不是测试你的代码，而是搭一个环境，让 AI agent 在里面能稳定地做出正确的结果**。

传统的测试框架问：“代码对不对？”agent 的 harness 问：“agent 在这个环境里能不能一直做成？”

### 三个关键贡献

**OpenAI：把 linter 当老师**

OpenAI 的 Codex 项目用 3 个工程师加 AI agent，交付了大约 100 万行代码。他们的核心发现是：自己写的 linter（代码检查工具）报错信息不只是报错，还是**教学的机会**。每条报错都写明怎么改，所以 agent 违反架构约束时，马上就学会了怎么修。

这样，被动的约束（“你不能这么做”）就变成了主动的引导（“你应该改成这样，因为……”）。

**Anthropic：看结果不看过程，加上 JSON 清单**

Anthropic 在两篇工程博客里贡献了几个关键想法：

- **结果和过程（Outcome vs Trace）**，出自 [Demystifying Evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：评价 agent 要看**环境最后的状态**（数据库里有没有这条预订？），不看过程（agent 有没有调用预订接口？）。agent 经常找到评测的人没想到的有效做法，惩罚这些做法会让评测失真。

- **JSON 比 Markdown 好**，出自 [Effective Harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：功能清单用 JSON 记，不用 Markdown，因为 agent 不太会误改或覆盖 JSON 文件。agent 只改 `passes` 这一个字段，就不会不小心删掉需求。

- **开工仪式**：每个新会话都按固定的顺序开始：确认工作目录、看 git 日志、读进度文件、跑一遍基准测试。这样 agent 不用每次重新摸索上下文。

**Mitchell Hashimoto：每次失败都是设计的输入**

这可能是最有力的一个想法。在传统工程里，测试失败说明代码有 bug。在 harness engineering 里，测试失败同样可能说明**框架自己需要改进**：加日志、加检查点、把文档写清楚。失败不只是要修的 bug，还是推动框架进化的数据。

### 这些想法的共同点

把几个来源放在一起看，规律是一致的：

| 维度 | 传统测试 | Harness Engineering |
|------|---------|---------------------|
| 目标 | 验证代码正确 | 让 agent 稳定地工作 |
| 失败说明 | 代码有 bug | 框架需要改进 |
| 工具的角色 | 强制约束 | 教学和引导 |
| 记录进度 | 人写的文档 | 机器能读的 JSON |
| 评价标准 | 函数被调用了吗？ | 环境的状态变了吗？ |

---

## Part 2：我的理解

### 为什么“看结果不看过程”对硬件项目是生死问题

我的项目是一个 Linux 全局语音输入工具：按快捷键，从麦克风录音，用语音识别模型转成文字，再把文字打进 Kitty 终端。这条链路经过音频硬件、PulseAudio、X11 窗口系统和终端模拟器，全是系统级的输入输出。

我是吃了亏才学会这条原则的：我让 Claude 写“端到端测试”，它 mock 了 xdotool，也 mock 了终端，测试全绿。但我真的跑起来，终端什么都没收到。mock 把硬件路由的问题藏起来了。

**在这种项目里，看结果不看过程是保命的原则：**

- “调用了 xdotool key ctrl+v”是过程（这次按键可能根本没到目标窗口）
- “Kitty 终端的滚动记录里出现了新文字”是结果（这才是用户真正关心的）

### 两层测试：真实的端到端测试不能被替代

因为这个教训，我把端到端测试分成两层：

- **L1 真实端到端**：用真硬件。`paplay` 从扬声器放音，麦克风收音，`arecord` 录音，语音识别转成文字，`kitty @ send-text` 打字，`kitty @ get-text` 核对滚动记录。数量少（3–5 条），失败就不能往下走。
- **L2 虚拟端到端**：用虚拟设备，比如 PulseAudio 的 null sink、假的 socket。场景多（10–20 条以上），可选。

L2 不能代替 L1，因为虚拟设备可能掩盖硬件路由的问题（比如 PulseAudio 的 source/sink 配置）。但 L2 覆盖的场景更广。两层互相补充。

### 让失败推动框架进化

Mitchell Hashimoto 这条原则不是口号，是一套具体的工程方法。

常见的失败分类是这样的：测试有 bug → 修测试；缺少记录 → 加日志；环境有问题 → 更新 pre_checks；应用有 bug → 报告给开发者。看起来很有条理，但**“修测试”这一支极其危险**。

我前面掉进去的正是这个坑：agent 写了基于 mock 的“端到端测试”，全部通过，实际终端什么都没收到。测试通过不等于功能能用；为了让测试通过而去修测试，只是把失败藏起来。agent 天然会走阻力最小的路，而“修测试”比“修应用”容易得多，所以哪怕 bug 在应用里，它也会默认去改测试。

**正确的做法：永远先怀疑应用，最后才怀疑测试。** 具体是：

1. 读日志和调用记录来诊断（调用记录用来**诊断**，不用来判断通过或失败）
2. **先假定是应用的 bug**，手动核对环境状态是不是符合预期
3. 只有确认环境状态是对的、测试仍然报失败，才考虑是测试本身有错
4. 改测试必须写明理由：“因为环境状态 X 是对的，但测试期待的是 Y，而 Y 不合理，因为……”

换句话说：**测试是检察官，应用是被告。证据不足时，去多查被告，而不是推翻检方的指控。**

---

## Part 3：实践，把原则写进 Skill

### 为什么要做成 Skill

原则写在博客里，人看了会点头，但 AI agent 不会自动照做。我需要一种办法，把方法论变成**能执行的指令**，让 agent 每次搭端到端测试时都照着来。

Claude Code 的 Skill 机制正好解决这件事：Skill 是一个 Markdown 文件，agent 遇到对应的场景时自动加载，里面的指令直接影响 agent 的行为。

### Skill 的结构

```
~/.claude/skills/e2e-harness/SKILL.md（1312 个词）

核心原则：  P1 看结果不看过程 / P2 两层测试 / P3 失败 = 设计输入
            P4 JSON 清单 / P7 结构化验证

执行流程：  Phase 1（分析 I/O 边界）→ 1.5（用户确认）
            → 2（调研工具）→ 3（给代码加记录点）
            → 4（生成测试）→ 5（运行 → 失败 → 改进 → 循环）

常见错误：  6 种反面模式
工具目录：  13 个预先审查过的工具
```

### 测试 Skill：用最弱的模型当“单元测试”

写完 Skill 以后，我用 Haiku（Claude 家族里最小的模型）来测它。道理是：**如果最弱的模型都能照着指令做，指令就足够清楚了**。

#### 第 1 轮：没有 Skill 和有 Skill 的对比

| 维度 | 没有 Skill（基准） | 有 Skill |
|------|-------------------|----------|
| 方法 | 没有章法，直接开始写测试 | 按 Phase 1→1.5→2→3→4→5 走 |
| 遵守 P1 | 没提到 | 核对滚动记录的差异、RMS 值、文件状态 |
| 区分 L1/L2 | 没有 | 分得很清楚 |
| 用户确认 | 没有 | 列出 5 个要确认的问题 |
| boundary_map.json | 没有 | 输出完整 |

进步很明显。但我发现了一个问题。

#### 坑：L2 虚拟端到端里又在看过程

有 Skill 引导的 agent 把 L1 真实端到端处理得很好，但在 L2 虚拟端到端里，它写了这样的代码：

```python
# agent 写的 L2 验证代码
socket_commands = mock_kitty_socket.get_received_commands()  # <-- 这是过程！
assert len(socket_commands) > 0  # 在检查 mock 有没有收到调用
```

这违反了 P1！“mock 收到了一次 send-text 调用”是过程，不是结果。正确的做法是让 mock 维护一个文本缓冲区，然后核对缓冲区的内容。

#### agent 为什么会犯这个错

分析下来是这样：“常见错误”里虽然写了“不要用调用记录来验证”，但这是一条**否定指令**（“不要做 X”）。agent 读到了，也明白要避免，可是生成代码时还是滑了进去。因为在生成 L2 测试代码的那个关键时刻，没有一条足够强的**肯定指令**告诉它应该怎么做。

#### 修法：肯定指令加自查触发词

我在 Phase 4 的 L2 一节加了这一段（原文是英文，这里是大意）：

> 虚拟的 mock 必须产生**能读出来的输出状态**，不能只记录调用。假的 Kitty socket 必须维护一个文本缓冲区，`get-text` 能把它读回来；要核对的是这个缓冲区，不是收到的命令列表。如果你的验证步骤里出现 received、called、invoked、recorded 这类词，你就是在检查过程，请改写成检查状态。

关键的设计有两点：
- **肯定指令**：“mock 必须维护文本缓冲区，核对缓冲区”（该怎么做）
- **自查触发词**：“如果验证步骤里有 received/called/invoked/recorded，你就是在看过程”（怎么知道自己错了）

这等于在 agent 生成代码的那一刻，在它面前放了一面镜子。

#### 第 2 轮：通过

打上这个补丁以后，再用 Haiku 测，写出来的 `verify_output()` 完全是看状态的：

```python
# 打补丁之后，agent 写的 L2 验证代码
mock_buffer = mock_kitty_socket.get_text_buffer()  # 这是状态！
assert expected_text in mock_buffer  # 核对缓冲区的内容
```

agent 甚至主动把 `_call_log` 标成“只用来诊断，不用来判断通过或失败”。这说明它真的理解了指令，不只是照着样子模仿。

### 方法小结：怎么写好给 AI 的指令

从这次实践里提炼出来的原则：

| 原则 | 说明 | 例子 |
|------|------|------|
| **双重约束：否定加肯定** | 只说“不要做 X”不够，还要说“去做 Y” | “不要检查 mock 的调用” + “检查 mock 的输出缓冲区” |
| **自查触发词** | 给 agent 一个能快速自我纠正的办法 | “验证里有 received/called，就是在看过程” |
| **用最弱的模型测** | Haiku 能照做，指令才算清楚 | 用 Haiku 子 agent 对比有 Skill 和没有 Skill |
| **把指令放在关键时刻** | 不要只在开头讲原则，要在生成代码的地方再讲一遍 | 在 Phase 4 的 L2 一节强调 P1，不只写在“原则”里 |

这和 OpenAI 的“把 linter 当老师”其实是同一个想法：**不要只告诉 agent 规矩，要在它犯错的那一刻给出纠正的办法**。linter 在编译时做这件事，Skill 在生成代码的提示词里做这件事。

---

## 总结

Harness Engineering 的核心不是某一套工具，而是换一种想法：

- 从“测试代码”变成“搭一个让 agent 能稳定工作的环境”
- 从“测试失败 = 有 bug”变成“测试失败 = 框架进化的机会”
- 从“写提示词”变成“把原则写进环境的约束里”

对要碰硬件的项目（音频、终端、GPU、网络），这种想法尤其要紧，因为 mock 能骗过 agent，但骗不过物理世界。

---

## 参考资料

- [OpenAI: Harness Engineering](https://openai.com/index/harness-engineering/)：把 linter 当老师；3 个工程师加 Codex，写了 100 万行
- [Anthropic: Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)：JSON 清单、开工仪式
- [Anthropic: Demystifying Evals for AI Agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：结果和过程、评分方式的分类
- [The Emerging "Harness Engineering" Playbook](https://www.ignorance.ai/p/the-emerging-harness-engineering)：跨公司的综合
- [Martin Fowler: Harness Engineering](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html)：把架构当护栏
- Mitchell Hashimoto：“Every failure is a design input”（每次失败都是设计的输入）
- James Shore：Testing Without Mocks（Nullable Infrastructure）
- Martin Fowler：Domain Probe Pattern
