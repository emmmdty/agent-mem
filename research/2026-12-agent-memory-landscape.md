# Agent 记忆资料调研与教材差距诊断

“P7 交付了对账工具。”这条记录能回答“P7 交付了什么”，却还答不了“小林的项目交付了什么”。缺的是“小林负责 P7”。给同一个搜索结果换个问题，就能看出**匹配答案里的词、凑齐证据、据此作答**要分开测。

本文用这类错例对照教材、论文和实现。📄 代表论文或预印本，🏢 代表维护方文档或仓库，🕐 提醒核对版本，⚠️ 标记结论的限制。链接后的日期为查阅日。文中的项目、工单和偏好均为教学例子，未调用外部模型或复跑公开榜单。

## 出题之前，先确定记忆要帮谁做什么

| 读者的问题 | 原文和所测能力 | 教材中可以复用的对照 |
|---|---|---|
| 客服能否记住多次聊天中的变更？ | 📄 Wu 等，[LongMemEval](https://arxiv.org/abs/2410.10813)（2026-12-30）。信息抽取、跨会话推理、时间推理、知识更新、拒答。论文分别考察索引、检索和阅读。 | 保留去程，问返程。先记下检索返回哪些行，再看回答有没有编造时间。见[第 20 篇](../xiaohongshu/agent-memory-series/20-abstention.md)。 |
| 聊了几个月，还能串起一个人的经历吗？ | 📄 Maharana 等，[LoCoMo](https://aclanthology.org/2024.acl-long.747/)（2026-12-30）。原文报告平均约 600 轮、16K token，最多 32 个会话，涉及问答、事件摘要和多模态对话生成。 | 先问某日做了什么，再要求按时间写出整段经过。答对单个日期不代表摘要没有漏事。 |
| 项目改期后，还会照旧计划办事吗？ | 📄 Bian 等，[RealMem](https://arxiv.org/abs/2601.06966)（2026-12-30）。用合成流程模拟跨会话项目进展，跟踪状态和日程。 | 先约周三验收，再改到周五。周四问“现在逾期了吗”。分别检查旧安排、新日期和判断依据。⚠️ 模拟的项目对话不能代表线上用户行为。 |
| 助手能否从操作经历里学会下一次怎么办？ | 📄 Wu 等，[LongMemEval-V2](https://arxiv.org/html/2605.12493v1)（2026-12-30）。从网页操作轨迹收集证据，考查静态信息、动态状态、工作流、环境陷阱和问题前提。 | [第 16 篇](../xiaohongshu/agent-memory-series/16-skill-memory.md)把“编号列保留前导零”换成“件数列要加总”，检查旧步骤的适用条件。 |

⚠️ LongMemEval 的 arXiv 修订版 `2410.10813v2` 仍在测聊天助手。名字带 V2 的网页任务有独立编号 `2605.12493`。引用时同时给标题和编号，不能把两者的得分连成一条进步曲线。

### 一次评测审计，为什么要留下原本就答对的题

📄 Chanhnourack 的[长期记忆评测审计，修订版](https://arxiv.org/html/2609.38021v2)（2026-12-30）报告了两种不同的变化。

- **答案没变，评分变了。** 作者把同一批答案再交给裁判，3 道题的判定翻转。要查这种变化，固定生成结果，保留每次的评分模板和逐题标签。
- **增加复核，原本正确的答案也可能变错。** 文中的复核器修对了 3 题，同时改错了 11 题（具体题量、分母与表号以原报告为准）。只回放先前失败的题，就看不到后者。应在同一批题中分别数出错转对、对转错、一直对和一直错。

⚠️ 作者说明开发用过全部题目，没有另留未参与调试的测试集。上述数字只描述该报告中的流程。若改了分块、检索和阅读模型，即使总分上升，也无法借此估计单独改分块的收益。

### 在本地拆开看分数

[第 19 篇](../xiaohongshu/agent-memory-series/19-metrics.md)用开头的项目题。A 是负责人，B 是交付物，X 是别组排期。标准证据为 A 和 B，答案关键词为“对账工具”。下表的名次由人给定。

| 返回顺序 | 前两条的召回率 | 第一条相关结果的倒数排名 | 命中关键词 | 能否连起负责人和交付物 |
|---|---|---|---|---|
| X、B | 1/2 | 1/2 | 是 | 缺 A |
| B、X | 1/2 | 1 | 是 | 缺 A |
| B、A | 2/2 | 1 | 是 | 两条齐全，仍需检查回答 |
| A、X | 1/2 | 1 | 否 | 缺 B |

前两行表明排序可以变好，缺失的证据依旧缺失。第三、四行的首条都相关，但第四行缺少交付物，关键词也没命中。另出一道本来有答案、前两名全错的题，和首行取平均，MRR 为 0.25。

下面的复算命令都从仓库根目录运行。用教材基础环境就能核对第 19 篇的四组排名和第 20 篇的去返程对照。

```bash
PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 19 20
```

本机离线用上述四组顺序核对了[算分样例](../xiaohongshu/agent-memory-series/scripts/check_examples.py)和[评测实现](../minimem/eval/harness.py)。非拒答题命中任一关键词就计入可答率。拒答题看检索结果是否为空。去程例子只存了一条记录，问返程仍能拿到去程。程序没有生成回复，无法判断助手最后会不会拒答。

### 为什么空库的平均召回率还有一半

[第 20 篇](../xiaohongshu/agent-memory-series/20-abstention.md)只问两道题，每次最多取一条。去程题需要那张机票，回程题的标准证据集为空。[教材的指标函数](../minimem/eval/metrics.py)约定，标准证据集为空时，召回率和倒数排名都记 1。即使搜到方向相反的机票，这两项也不扣分。下面是本机用同一对问题的复算结果。

| 输入 | 去程召回率 | 回程召回率 | 平均召回率 | 去程命中“九点” | 回程返回空 |
|---|---|---|---|---|---|
| 存一张去程票 | 1 | 1 | 1 | 是 | 否 |
| 空库 | 0 | 1 | 1/2 | 否 | 是 |

让空库多答一道“去程座位在哪”，同样没有标准证据。三题平均召回率变成（0 + 1 + 1）/ 3，评测脚本保留四位小数，实测为 0.6667。库里仍一张票也没有，分数上升来自题目比例的变化。在仓库根目录运行 `PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 20` 可复算。

比较两套系统前，先固定题目和每题取几条，另列有证据题的召回率与无证据题的空结果比例。其他评测工具可能跳过无标准证据的题，比较平均分前要先核对计分规则。

## 对照实现，哪些做法可以搬进练习

### 一条记录怎么写，谁可以改

- 📄 Du 等的综述有两个题名。[初版](https://arxiv.org/abs/2505.00675v1)（2026-12-30）对应第 1 章引用的 *Rethinking Memory in AI*。[修订版](https://arxiv.org/abs/2505.00675)（2026-12-30）题名为 *Rethinking Memory in LLM based Agents*，把巩固、更新、索引、遗忘、检索、压缩列为六种操作。教材另问“存在哪种载体上”，便于追查删除后还剩哪些副本。
- 📄 Xu 等的 [A-MEM 会议论文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html)（2026-12-30）及[预印本](https://arxiv.org/abs/2502.12110)（2026-12-30）描述了生成带上下文和标签的笔记、关联旧笔记、更新旧笔记属性的过程。[第 12 篇](../xiaohongshu/agent-memory-series/12-agentic.md)特意安排同名不同编号的项目。可分别检查连错了哪一条、由此改了哪些旧笔记、撤回来源后还剩什么。
- 📄 Zep 的[时序图论文](https://arxiv.org/html/2501.13956v1)（2026-12-30）区分事件时间和入库时间。🏢 [Graphiti 入门](https://help.getzep.com/graphiti/getting-started/welcome)（2026-12-30）介绍逐批接收新材料，[维护方的时间线示例](https://www.getzep.com/platform/graphiti/)（2026-12-30）保留已失效的旧任职关系。追问“当时在哪工作”和“系统当时知道什么”需要两种时间条件。清除个人记录还要另查原文、事实和摘要，见[第 10 篇](../xiaohongshu/agent-memory-series/10-invalidation.md)。

### Mem0 的四个动作，在哪个版本里看

| 查什么 | 对应来源 | 教学边界 |
|---|---|---|
| 为什么要先找旧值？ | 📄 Chhikara 等，[Mem0 论文初版的更新阶段](https://arxiv.org/html/2504.19413v1)（2026-12-30）。把候选事实与召回的旧记录一起交给模型，从 ADD、UPDATE、DELETE、NOOP 中选操作。 | [第 13 篇](../xiaohongshu/agent-memory-series/13-extract-update.md)用四条消息核对返回编号、原话和摘要。教材模拟器预设了后三次动作。 |
| 为什么新版示例看不到 UPDATE 事件？ | 🏢 🕐 [开源版迁移说明](https://docs.mem0.ai/migration/oss-v2-to-v3)（2026-12-30）写明新版抽取为单次 ADD，移除了开源版原先的外部图存储集成。 | `add()` 返回哪些事件与是否能显式修改某条记录是两个问题。查调用时先记下安装版本。 |
| 托管版也要自己接图存储吗？ | 🏢 🕐 [平台版迁移说明](https://docs.mem0.ai/migration/platform-v2-to-v3)（2026-12-30）把图记忆列为自动内建能力。 | 别把旧开源版的图配置复制给托管版。两页都是维护方说明，本次没有部署或测速。 |

### 窗口里的材料从哪里来

| 来源 | 机制 | 练习中要留下的证据 |
|---|---|---|
| 📄 Packer 等，[MemGPT](https://arxiv.org/abs/2310.08560)（2026-12-30） | 在有限上下文与外部存储之间移动材料 | 记录换出前的原件编号，以及下一次能否找回。 |
| 🏢 Letta [记忆块](https://docs.letta.com/v1-sdk/memory/memory-blocks)（2026-12-30）、[归档](https://docs.letta.com/v1-sdk/memory/archival-memory)（2026-12-30）、[上下文层次](https://docs.letta.com/v1-sdk/memory/context-hierarchy)（2026-12-30） | 记忆块常驻，归档要按需调用工具查询 | 让助手写周报，分别记录默认可见的要求、查询参数和取回的验收单。 |
| 🏢 LangMem [概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)（2026-12-30）、[Memory API](https://langchain-ai.github.io/langmem/reference/memory/)（2026-12-30） | 可维护一份档案或一组记录，API 示例还展示后台处理 | 先读刚提交的偏好，再等后台任务结束后读。若两次不同，查写入完成时间。 |
| 🏢 Cognee [操作入口](https://docs.cognee.ai/getting-started/introduction)（2026-12-30） | 提供 Add、Cognify、Search、Memify 等分步操作，也有较高层的接口 | 把上传成功、处理完成、首次搜到分别计时。 |
| 📄 Kang 等，[MemoryOS](https://arxiv.org/abs/2506.06326)（2026-12-30）及 🏢 [项目仓库](https://github.com/BAI-LAB/MemoryOS)（2026-12-30） | 短期、中期、长期个人记忆之间按策略更新 | 问一条消息何时进入下一层，能否从摘要查回原话。 |
| 📄 Li 等，[MemOS](https://arxiv.org/abs/2505.22101)（2026-12-30） | 用 MemCube 统一描述、追踪和迁移多种记忆 | 问迁移时保留了哪些来源信息。与上一行名字相似，论文和设计各自独立。 |

### 本机对照，编号是何时丢的

[第 15 篇](../xiaohongshu/agent-memory-series/15-paging.md)用[第 7 章原文和关键词](../docs/chapter7/code/02_summary_decay.py)做了一组补测。教材的[规则摘要](../minimem/layered.py)先截取每条消息中首个中文逗号或句号之前的部分，再用中文分号连接，最后按字符数截短。第一轮以后，输入只剩一条不含这两种断句符的摘要。因此再做一次同样长度的截取，文本不再变短。

| 输入顺序 | 每轮字符上限 | 每轮命中的关键词数（共 8 个） | 最后能看见的项目号 |
|---|---|---|---|
| 反复处理上轮摘要 | 78、66、54、42、30 | 5、5、5、3、2 | XR-2 |
| 每次从原文重做 | 78、66、54、42、30 | 5、5、5、3、2 | XR-2 |
| 反复处理上轮摘要 | 一直是 78 | 5、5、5、5、5 | XR-2049 |
| 反复处理上轮摘要 | 一直是 30 | 2、2、2、2、2 | XR-2 |

前两行的结果逐轮完全相同。要让两条路径出现差异，可以把上限调回 78。用 30 字符的短摘要重做，结果仍然止于 XR-2。用五条原文重做，完整编号又出现了。运行 `PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 15`，对照[图 03 的两列命中数](../xiaohongshu/agent-memory-series/images/15-paging-03.svg)，再看输出末尾两种重做方式留下的编号。

这个对照只验证确定性的截取规则。八个关键词也没有覆盖全部原意。改用会重写句子的模型，需另存每轮文本，检查错写和新增内容，不能据此预测模型退化的方向或速度。

### 本机对照，哪些字段要回头查

运行 `PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 13 14 15 16 17 18`。下面是[本机复算](../xiaohongshu/agent-memory-series/scripts/check_examples.py)里容易被表面结果掩盖的差异。只涉及教材的简化实现。

| 第一眼看到的结果 | 多查一步 | 这组样例能说明什么 |
|---|---|---|
| [13](../xiaohongshu/agent-memory-series/13-extract-update.md) 跳过重复消息也返回了编号 | 核对原消息表。跳过 B 后只剩 A，改口 C 后 A 的摘要指向 C，表里仍只有 A。 | 有编号还要验证能否取回。这里只有四条预设消息，未查外部日志。 |
| [14](../xiaohongshu/agent-memory-series/14-memory-tiers.md) 去年那条还能提回 | 归档前后按同一编号读内容。把“验收单 P7”移到逗号前，丢失的就换成“去年复盘”。 | 先查搜索是否包括归档，再核归档时保存了哪些字。 |
| [15](../xiaohongshu/agent-memory-series/15-paging.md) 只差一位编号 | 同样五条原文，按 32 个字符截到 XR-204，33 个字符才得到 XR-2049。 | 只适用于这组原文和顺序。把上限开到 78 也找不回逗号后的“确认配料”。 |
| [16](../xiaohongshu/agent-memory-series/16-skill-memory.md) “导出本月件数”原先没有命中 | 和预设的触发句只重合“导”，两句共 16 个不同的字。手动记一次成功，得分从 1/16 升至 2/16，越过 0.08。 | [代码](../minimem/skill.py)把重合比例乘以一加成功率。只有一个候选，记录成功没有实际执行导表。 |
| [17](../xiaohongshu/agent-memory-series/17-reflection-trigger.md) 写出摘要后累计分归零 | 只多写一条 10 分记录，第二轮的来源仍包含首轮的两条旧记录。 | 查来源编号能发现窗口重叠。相同内容在两份摘要中出现，不足以当作两份独立证据。 |
| [18](../xiaohongshu/agent-memory-series/18-parametric-vs-external.md) 白鹭组查到西楼 | 再问东楼名单，最后把登记过的“办公地点”换成“办公地址”。 | 旧名单和问法别名要分别检查。这次只改事实表，不涉及模型权重。 |

### 本机对照，搜到一条就能验收吗

运行 `PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 01 04 05 21 22 24`。这六组[离线实验](../xiaohongshu/agent-memory-series/scripts/check_examples.py)分别核对返回名次、记录编号、窗口原句和来源。没有调用回答模型、登录服务或下单。

| 看似通过的检查 | 只改一个条件 | 补查结果 |
|---|---|---|
| [01](../xiaohongshu/agent-memory-series/01-why-memory.md) 搜“照旧，来碗面。”能找到忌口 | 两条内容不变，把偏好从最后写改成最先写 | 偏好从第一名变成落选。[内存库](../minimem/buffer.py)按写入位置加分，只返回正分项。 |
| [04](../xiaohongshu/agent-memory-series/04-lifecycle.md) 第一个取件点已经是西柜 | 把返回上限从一条提高到两条 | 新增那组还会返回东柜。删原编号后，新增那组留下西柜，原地更新那组清空。 |
| [05](../xiaohongshu/agent-memory-series/05-long-context.md) 第三轮改说“花生我碰不得”，这句话依然可见 | 在同一个 [pinned 窗口](../minimem/window.py)策略下把 `n_sink` 从 3 调到 0 | 原句在第三、四轮都可见，改写后两次都不可见。先前第三轮靠位置保留，关键词没匹配上。 |
| [21](../xiaohongshu/agent-memory-series/21-user-isolation.md) B 搜不到 A 的东柜 | 给 B 写入西柜，再搜同一个词 | B 能查到并删除自己的西柜。B 按 A 的编号改删均报错，A 的东柜始终在。只测传入账号编号后的行为。 |
| [22](../xiaohongshu/agent-memory-series/22-memory-poisoning.md) 搜“加急”从三条减到一条 | 删商家原话后，第二次改删本人的单次要求 | [两次都剩一条](../xiaohongshu/agent-memory-series/images/22-memory-poisoning-05.svg)。按来源删摘要留下“仅这单加急”，误删本人要求却留下“我每次都要加急”。验收时核对剩余记录的编号和来源。 |
| [24](../xiaohongshu/agent-memory-series/24-book-summary.md) 撤回后搜“香菜”仍有结果 | 将 `recency_weight` 从默认的 0.1 调到 0 | 搜索结果由牛肉面变为空。两组清单都只剩订单，按编号查不到已撤回的偏好。 |

## 复核教材的入口

- 第一次跑代码可从[入门路线](../docs/入门路线.md)和[离线练习](../exercises/README.md)开始。看懂存取后，试着撤回一条记录，再换账号查一遍。
- 讲方案时可用[连载日历](../xiaohongshu/CALENDAR.md)找错例，或从[公众号长文](../wechat/README.md)展开。论文讲设计，维护方文档解释各自版本，教材输出只对应本地输入和实现。
- 比较系统前至少对齐题目版本、入库单元、可见范围、返回条数与字数预算、回答模型和评分规则。拿不到逐题证据时，把差异留作待核问题。
