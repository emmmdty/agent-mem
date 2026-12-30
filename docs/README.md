# agent-mem · 从零开始学 Agent 记忆

上次说过“周报发 PDF”，换个对话，助手还能记得吗？这本书带你写一个小型记忆系统 **MiniMem**，从存下一句话开始，逐步学会找证据、改过期记录和检查回答。

## 先试一下，不用装 Python

<a href="interactive/lifecycle.html">打开互动教室，记下一条周报偏好 →</a>

每页都能独立操作。离线时，双击仓库里 `docs/interactive/` 下对应的 HTML 文件即可。刷新页面会重置实验。

| 想弄清的问题 | 可以动手做的事 |
| :--- | :--- |
| <a href="interactive/lifecycle.html">换个对话，还记得吗？</a> | 写入、查询、修改和删除，换个用户再问 |
| <a href="interactive/window.html">聊天变长，哪句话会消失？</a> | 调小窗口，看旅行预算能否留下 |
| <a href="interactive/retrieval.html">搜到项目号就找对了吗？</a> | 切换关键词和向量检索，核对融合排名 |
| <a href="interactive/graph.html">只知道人名，怎样查到项目效果？</a> | 走两步，再故意连错一条边 |
| <a href="interactive/time.html">上周搬家，今天才说，怎么算？</a> | 分开调整消息截止日和查询日 |
| <a href="interactive/cost.html">周报偏好每次都带吗？</a> | 算出按需查找多花多少、能省多少 |

## 从哪里开始

| 你的情况 | 建议路径 |
| :--- | :--- |
| 第一次接触 Agent 记忆 | [30 分钟入门路线](入门路线.md) → [前言](前言.md) → [学习与环境准备](学习与环境准备.md) → 第 1 章 |
| 想快速建立全局观（约 1 周） | 第 1 章 → 第 3 章 → 第 10 章 |
| 做产品选型（约 2 周） | 第 1 → 3 → 5 → 7 → 10 章，重点看每章末的「代价与选型」 |
| 做研究、准备读论文（约 3 周） | 按顺序通读 + 附录 C 必读清单 |

如果你还没有 API Key，先跑 `python exercises/run_all.py`。练习全部使用标准库和 mock 数据，能先把存储、衰减、关系图和评测指标的骨架跑起来。

想用手机复习，可以读[小红书图卡](https://github.com/emmmdty/agent-mem/tree/main/xiaohongshu)或[公众号长文](https://github.com/emmmdty/agent-mem/tree/main/wechat)。这两个目录位于 GitHub 仓库，离线阅读时可在项目根目录打开。

## 全书结构

**第一部分 · 基础**：记忆的问题定义与最朴素的两种解法——把历史塞进上下文，或把历史检索回来。

- 第 1 章 为什么 Agent 需要记忆 —— `MemoryStore` 接口 / `BufferMemory`
- 第 2 章 上下文与长上下文记忆 —— `WindowMemory`
- 第 3 章 检索增强记忆基础 —— `VectorMemory`

**第二部分 · 结构化记忆**：当记忆之间有关系、有时间，扁平的向量库就不够用了。

- 第 4 章 结构化与图记忆 —— `GraphMemory`
- 第 5 章 时间感知与知识演化 —— `TemporalGraphMemory`

**第三部分 · 系统与自主性**：让记忆自己组织自己、自己调度自己、自己从经验里长出技能。

- 第 6 章 agentic memory 与自组织 —— `AgenticMemory`
- 第 7 章 OS 式分层记忆与调度 —— `LayeredMemory`
- 第 8 章 经验与技能记忆 —— `SkillMemory`

**第四部分 · 边界与落地**：把记忆写进权重可行吗？以及，你怎么知道你的记忆系统是好的、安全的？

- 第 9 章 参数化记忆与持续学习
- 第 10 章 评测、安全与工程落地 —— `EvalHarness`

## 全书统一的分析框架

我们采用 **表征 × 操作 × 载体** 三轴：

| 轴 | 取值 | 对应章节 |
| :--- | :--- | :--- |
| **表征** | 参数化 | 第 9 章 |
| | 上下文-非结构化 | 第 2、3 章 |
| | 上下文-结构化 | 第 4~8 章 |
| **操作** | 编码、巩固、索引、检索、更新、遗忘、压缩、反思 | 每章聚焦 1~2 种 |
| **载体** | 内存 / 文件 / 向量库 / 图库 / 关系库 / 模型权重 | 附录 B 选型对比 |

为什么不用「工作记忆 / 情景记忆 / 语义记忆 / 程序记忆」这套心理学四分法作为主骨架，见第 1 章的讨论。

## 阅读约定

正文中所有第三方数字都带可信度标记：

| 标记 | 含义 |
| :--- | :--- |
| 📄 | 论文原文，标注 arXiv 编号与具体表格 |
| 🏢 | 厂商自述，无独立第三方复现 |
| ⚠️ | 存在争议：来源互相矛盾，或已被独立审计质疑 |
| 🕐 | 时效性内容，标注截止日期 |

## 许可

内容采用 [CC BY-NC-SA 4.0](https://github.com/emmmdty/agent-mem/blob/main/LICENSE.txt)，代码采用 [MIT](https://github.com/emmmdty/agent-mem/blob/main/LICENSE-CODE)。
