<div align="center">

# agent-mem

### 从零开始学 Agent 记忆

**给 AI 助手装一个靠得住、看得见、测得出的记忆组件。**
一本面向初学者、也经得起工程核验的中文开源教程：从“说过不要香菜，怎么又问我？”开始，手写 MiniMem 记忆系统，一路走到向量检索、图记忆、时间感知、分层调度与安全评测。

[![CI](https://github.com/emmmdty/agent-mem/actions/workflows/ci.yml/badge.svg)](https://github.com/emmmdty/agent-mem/actions/workflows/ci.yml)
[![在线阅读](https://img.shields.io/badge/在线阅读-GitHub%20Pages-3f7ef0.svg)](https://emmmdty.github.io/agent-mem/)
[![互动教室](https://img.shields.io/badge/互动教室-6%20个离线可用-2ea44f.svg)](./docs/interactive/retrieval.html)
[![练习](https://img.shields.io/badge/动手练习-12%20道分级-orange.svg)](./exercises/README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/内容许可-CC%20BY--NC--SA%204.0-lightgrey.svg)](./LICENSE.txt)
[![Code License: MIT](https://img.shields.io/badge/代码许可-MIT-green.svg)](./LICENSE-CODE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

[在线阅读](https://emmmdty.github.io/agent-mem/) · [30 分钟入门](./docs/入门路线.md) · [互动教室](./docs/interactive/retrieval.html) · [动手练习](./exercises/README.md) · [小红书连载](./xiaohongshu/README.md) · [公众号长文](./wechat/README.md) · [English](./README_en.md)

</div>

![互动教室：两条都写了 XR-2049，哪条回答了问题？](./assets/screenshots/interactive-retrieval.png)

<p align="center"><i>👆 浏览器里直接打开 <a href="./docs/interactive/retrieval.html">docs/interactive/retrieval.html</a>，不用装环境，动手玩一遍向量 + BM25 混合检索。</i></p>

---

## 这是什么

如果你刚接触 Agent 记忆，可以先把它理解成：**给 AI 助手准备一套“该记什么、怎么找回来、什么时候该忘”的机制**。这个仓库不只罗列 MemGPT、Mem0、Zep 这些名字，而是带你从零实现一个叫 **MiniMem** 的小系统，并一直追问三件事：

1. 一个记忆系统由哪些**表征**（记忆存在哪）和**操作**（对记忆做什么）组成？为什么这样拆比纯背心理学名词更适合写代码？
2. 你选的方案，**写一条、查一次**分别花多少 token、多少毫秒、多少钱？
3. 别人往记忆库里投一条毒，会发生什么？你怎么测出来？

前八章沿用 `MemoryStore` 接口，依次实现对话缓冲、滑动窗口、向量 / BM25 检索、图记忆、双时间轴、自组织记忆、分层调度和技能库。第 9 章单独比较参数化记忆，第 10 章用 `EvalHarness` 评测各方案并检查安全边界。

## 你可以得到什么

| 内容 | 数量 / 入口 | 适合什么时候看 |
| :--- | :--- | :--- |
| **教材正文** | 10 章 + 4 个附录 · [在线读](https://emmmdty.github.io/agent-mem/) | 系统学一遍机制、代码与代价 |
| **30 分钟入门路线** | [docs/入门路线.md](./docs/入门路线.md) | 第一次接触，先建立直觉 |
| **互动教室** | [6 个单文件 HTML](./docs/interactive/retrieval.html)，离线可用 | 看代码前，先在浏览器里动手玩明白 |
| **分级练习** | [12 道题](./exercises/README.md)，含 starter / solution / 自动测试 / 解析 | 读完一节就动手写一点 |
| **小红书图卡** | [24 篇连载 + 图卡](./xiaohongshu/README.md)（面向手机阅读、偏图解） | 碎片时间刷概念、转发给朋友 |
| **公众号 / GitHub 长文** | [16 篇长文](./wechat/README.md)，图文 + 代码 + 引用 | 深度阅读、公众号排版发布 |
| **调研笔记** | [2026-12 Agent Memory 资料与差距诊断](./research/2026-12-agent-memory-landscape.md) | 想看最新论文 / 框架与教学取舍 |

**不同层级的读者可以各取所需**：小白先看每章的「一句话 + 生活例子 + 图解」，跳过公式也能懂；想动手的看最小可运行代码和练习；做工程/研究的看「代价与选型」、实测表和论文出处。

## 先看哪个？

| 你的情况 | 推荐路径 |
| :--- | :--- |
| 完全没接触过 Agent 记忆 | [30 分钟入门路线](./docs/入门路线.md) → [互动教室·记忆生命周期](./docs/interactive/lifecycle.html) → 第 1 章 |
| 想系统学成一套知识 | 按顺序读第 1–10 章，每章跑一个离线脚本 + 做对应练习 |
| 要做产品 / 选型 | 第 1 → 3 → 5 → 7 → 10 章，重点看每章末尾的「代价与选型」和[附录 B](./docs/附录/附录B-选型对比表.md) |
| 做研究 / 读论文 | 第 1、3、4、5、10 章 + [附录 C 参考文献](./docs/附录/附录C-参考文献.md)（含未核实条目的诚实标注） |
| 只想先感受一下 | 打开 [互动教室](./docs/interactive/retrieval.html)，或在仓库根目录跑 `python exercises/run_all.py` |

## 全书目录

**准备**：[前言](./docs/前言.md) · [30 分钟入门路线](./docs/入门路线.md) · [学习方法](./docs/学习方法.md) · [学习与环境准备](./docs/学习与环境准备.md)

| 章节 | 主题 | 主线新增模块 | 算力 |
| :--- | :--- | :--- | :--- |
| [第 1 章](./docs/chapter1/第一章%20为什么%20Agent%20需要记忆.md) | 为什么 Agent 需要记忆 | `MemoryStore` / `BufferMemory` | CPU |
| [第 2 章](./docs/chapter2/第二章%20上下文与长上下文记忆.md) | 上下文与长上下文记忆 | `WindowMemory` | CPU（单卡可做扩展对照） |
| [第 3 章](./docs/chapter3/第三章%20检索增强记忆基础.md) | 检索增强记忆基础 | `VectorMemory`（dense + BM25 + RRF） | CPU |
| [第 4 章](./docs/chapter4/第四章%20结构化与图记忆.md) | 结构化与图记忆 | `GraphMemory` | CPU |
| [第 5 章](./docs/chapter5/第五章%20时间感知与知识演化.md) | 时间感知与知识演化 | `TemporalGraphMemory` | CPU |
| [第 6 章](./docs/chapter6/第六章%20agentic%20memory%20与自组织.md) | agentic memory 与自组织 | `AgenticMemory` | CPU + API |
| [第 7 章](./docs/chapter7/第七章%20OS%20式分层记忆与调度.md) | OS 式分层记忆与调度 | `LayeredMemory` | CPU + API |
| [第 8 章](./docs/chapter8/第八章%20经验与技能记忆.md) | 经验与技能记忆 | `SkillMemory` | CPU + API |
| [第 9 章](./docs/chapter9/第九章%20参数化记忆与持续学习.md) | 参数化记忆与持续学习 | 权重编辑对照实验（不入主线） | CPU 演示，模型编辑需 GPU |
| [第 10 章](./docs/chapter10/第十章%20评测、安全与工程落地.md) | 评测、安全与工程落地 | `EvalHarness` | CPU + API |
| [附录 A](./docs/附录/附录A-数据集与API清单.md) | 数据集与 API 清单 | — | — |
| [附录 B](./docs/附录/附录B-选型对比表.md) | 选型对比表 | — | — |
| [附录 C](./docs/附录/附录C-参考文献.md) | 参考文献（必读 / 选读 / 新近引用与审计说明） | — | — |
| [附录 D](./docs/附录/附录D-术语表.md) | 术语表（中英对照） | — | — |

> 十章都有 **CPU 离线实验**。标「CPU + API」的章节可选接入 OpenAI 兼容接口，主线使用模拟调用或离线规则。第 9 章真实模型编辑需另配 GPU 环境。MiniMem 共八种记忆实现：五种核心存储纳入统一的契约测试（`ALL_STORES`），其余三种在对应章节有专项测试。

## 每章怎么写

每章按同一套节奏展开，小白和进阶读者都能各取所需：

1. **本章要解决什么问题** + 学完你能做什么
2. **白话解释 → 严格定义**：先用生活例子说清直觉，再给出代码里的接口与边界
3. **图 + 最小可运行代码**：结构图 / 数据图 / 互动页，代码在仓库里真实可跑
4. **常见误区、检查点与练习**：答案折叠，先猜再看
5. **代价与选型**：token、延迟、存储与失败边界；没跑过的数字不写成已验证

三条编写原则：**讲机制不讲口号**；**第三方数字必须标来源与不确定性**；**每个方案都给出代价**。实验和预期不符时，改叙述而不是改实验——书里专门保留了几处“翻车现场”。

## 快速开始

需要 Python 3.10+；推荐用 [uv](https://docs.astral.sh/uv/)：

```bash
git clone https://github.com/emmmdty/agent-mem.git
cd agent-mem

uv sync --extra graph --extra dev  # 离线实验和测试所需依赖
export AGENT_MEM_EMBED_MODEL=fake
uv run --no-sync python docs/chapter1/code/01_goldfish_agent.py   # 第一个离线实验：无记忆 → 全历史 → 检索
uv run --no-sync python exercises/run_all.py  # 12 道练习的参考解与断言一次跑通
```

不想装 uv？`python -m venv .venv && source .venv/bin/activate && pip install -e ".[graph,dev]"` 也可以。各章依赖也按需拆分（`uv sync --extra vector`、`graph`、`llm`、`eval`）。

**互动教室没有构建步骤**：直接用浏览器打开 `docs/interactive/` 下的任意 HTML 文件即可（无需联网）。

**本地预览文档站**（docsify，无需构建）：

```bash
npm i -g docsify-cli
docsify serve docs      # 打开 http://localhost:3000
```

## 互动教室 · 6 个离线小实验

每个页面都是单文件 HTML，内联 CSS/JS、零外部依赖；左边动手调参数，右边立刻看变化，再往下读解释与出处。

| 页面 | 你会玩到什么 |
| :--- | :--- |
| [01 记忆的读写与删除](./docs/interactive/lifecycle.html) | 走一遍 add / search / update / delete / audit |
| [02 窗口满了留哪条](./docs/interactive/window.html) | 对比 recent / sink / pinned 淘汰策略，看关键信息去哪了 |
| [03 两路检索如何投票](./docs/interactive/retrieval.html) | 切换 dense / BM25 / RRF 融合，看名次怎么翻盘 |
| [04 沿图寻找证据](./docs/interactive/graph.html) | 两跳关系检索与故意连错一条边 |
| [05 消息日期与生效日期](./docs/interactive/time.html) | 改查询日期与消息截止日，看事实何时有效 |
| [06 算一算常驻成本](./docs/interactive/cost.html) | 算清按需检索与每轮常驻的 token 账单 |

![互动教室：窗口满了留哪条](./assets/screenshots/interactive-window.png)

## 三种阅读形态

- **教材**：[docsify 在线站点](https://emmmdty.github.io/agent-mem/) + [30 分钟入门路线](./docs/入门路线.md)
- **动手**：[12 道离线练习](./exercises/README.md)（不需要 API Key）与[互动教室](./docs/interactive/retrieval.html)
- **传播**：[小红书 24 篇图解连载](./xiaohongshu/README.md) · [公众号/GitHub 长文 16 篇](./wechat/README.md)，与教材共用事实、例子和出处

## 仓库结构

```text
docs/            教材正文、互动教室、附录、配图与站内资源
minimem/         MiniMem 参考实现（八种记忆实现 + 评测 harness + 学习模式）
exercises/       12 道分级练习：starter / solution / 自测 / 解析
tests/           契约测试、专项测试与课程结构测试
wechat/          公众号 / GitHub 图文长文（16 篇 + 发布清单）
xiaohongshu/     小红书图解连载（24 篇 + 图卡 / 插画 / 发布包）
research/        2026-12 调研笔记与差距诊断
tools/           内容检查、图表生成等维护脚本
assets/          README 展示用截图
```

## 关于引用的数字与可信度

本领域大量数字来自厂商自述或单篇论文的特定实验条件。本教程中**凡是第三方数字，一律标注来源与可信度等级**：

| 标记 | 含义 |
| :--- | :--- |
| 📄 **论文原文** | 出自同行评议或 arXiv 论文，标注编号与具体表格 |
| 🏢 **厂商自述** | 出自公司博客/文档，无独立第三方复现 |
| ⚠️ **存在争议** | 不同来源互相矛盾，或已被独立审计质疑 |
| 🕐 **时效性内容** | 会随版本迭代过时，标注截止日期 |

例如：LoCoMo 基准已被独立审计发现答案键错误与评判宽松问题，LoCoMo / LongMemEval 上厂商互报的“SOTA”分数也互相矛盾——这类结论在本教程里一律标为 ⚠️ 存在争议，并在[第 10 章](./docs/chapter10/第十章%20评测、安全与工程落地.md)展开分析；本仓库自己的实测数据只报告实际跑出来的结果。

## 参与贡献

欢迎提 Issue 与 PR：内容勘误、论文补充、练习题目、实验复现与框架实测数据都非常需要。请先读 [CONTRIBUTING.md](./CONTRIBUTING.md)；章节写作标准见 [CHAPTER_GUIDE.md](./CHAPTER_GUIDE.md)；阶段目标见 [ROADMAP.md](./ROADMAP.md)。

本教程的形式设计参考了 [Datawhale](https://github.com/datawhalechina) 的开源教程实践（尤其是 [happy-llm](https://github.com/datawhalechina/happy-llm)）；内容框架参考 Du et al. 与 Zhang et al. 的 agent memory 综述，完整清单见[附录 C](./docs/附录/附录C-参考文献.md)。

## 许可

- 教程内容（`docs/`、README、`wechat/`、`xiaohongshu/` 等）：[CC BY-NC-SA 4.0](./LICENSE.txt)
- 源代码（`minimem/`、`exercises/`、`tests/`、`docs/**/code/`）：[MIT](./LICENSE-CODE)
