# Agent 记忆资料调研与教材差距诊断

> 访问日期：2026-12-29。本文只记录查到的资料和可核实的教学启示。论文数字保留原文语境，不跨论文横比。

## 先给教材的结论

1. **“记住”至少要拆成五类能力。** LongMemEval 将长期交互记忆拆成信息抽取、多会话推理、时间推理、知识更新和拒答。教材已有 MiniBench 和第 10 章评测框架，下一步应在入门练习中把这五类能力显式列成测试清单，而不是只测相似度召回。
2. **分层记忆是读写协议，不是一个漂亮比喻。** MemGPT/Letta 的核心机制是把少量内容放在始终可见的记忆块，把大量内容放在需要工具调用才能取回的 archival memory，并允许 agent 修改块。教学时要画出“当前上下文、可检索存储、写入/换页调用”三条真实数据流。
3. **图记忆的收益来自关系和时间，成本来自抽取与消歧。** Graphiti 记录事实生效/失效时间和系统学习/失效时间，Mem0 Graph Memory 通过实体节点连接跨会话事实。教材不应只展示图查询结果，还要展示错误实体合并、旧事实失效和异步写入的代价。
4. **系统宣传数字不能替代本地评测。** Mem0、MemoryOS、A-MEM 等论文和项目都报告了自己的基准结果，但数据、模型、k 值、写入流程和评判方式不同。沿用本仓库“数字带来源、厂商自述显式标记、自己的实验单列”的规则，正文只引用机制和可复现实验。
5. **初学者入口应从“一个事实的完整生命周期”开始。** 最小闭环是 `add → search → 读入上下文 → update/delete → audit`。先让读者在纯 Python 存储中跑通，再解释 embedding、BM25、图、时间轴和 agentic update。

## 资料卡

### 评测

- **LongMemEval**，Zhang et al., arXiv:2410.10813（2024）。论文介绍五类长期记忆能力，并把索引、检索、阅读阶段的设计选择放在同一框架中。
  - 来源：[arXiv 摘要](https://arxiv.org/abs/2410.10813)
  - 教材用法：第 10 章增加“按能力分类的小评测集”说明，练习要求至少包含更新和拒答。
- **LoCoMo**，Maharana et al., ACL 2024。数据包含最多约 32 个会话，论文摘要给出平均约 600 turns、16K tokens 的对话规模，并评估问答、事件摘要和多模态对话生成。
  - 来源：[ACL Anthology PDF](https://aclanthology.org/2024.acl-long.747.pdf)
  - 教材用法：把它作为公开基准案例，明确说明公开 benchmark 与本地小数据集的互补关系。

### 记忆分类与操作

- **Rethinking Memory in AI**，Du et al., arXiv:2505.00675（2025）。以 representation 和 atomic operations 重新组织长期记忆、长上下文、参数修改和多源记忆。
  - 来源：[arXiv 摘要](https://arxiv.org/abs/2505.00675)
  - 教材用法：维持本书“表征 × 操作 × 载体”的三轴框架，并把 `encoding / consolidation / indexing / retrieval / updating / forgetting / compression / reflection` 做成初学者术语卡。

### 分层与可编辑记忆

- **MemGPT**，Packer et al., arXiv:2310.08560（2023）。提出 virtual context management，用分页式机制在固定上下文与外部存储之间移动信息。
  - 来源：[arXiv 摘要](https://arxiv.org/abs/2310.08560)
- **Letta memory blocks**。官方文档区分始终在上下文中的 memory blocks 与需工具检索的 archival memory。block 有 value 和 description，agent 可以读写，多个 agent 也可共享。
  - 来源：[Memory blocks](https://docs.letta.com/v1-sdk/memory/memory-blocks)、[Archival memory](https://docs.letta.com/v1-sdk/memory/archival-memory)、[Context hierarchy](https://docs.letta.com/v1-sdk/memory/context-hierarchy)
  - 教材用法：第 7 章用“可见块/按需取回/换页”三个可观察动作替代笼统的“像操作系统一样”。
- **LangMem**。官方文档提供结构化 profile、collection、memory manager 和后台 reflection executor。
  - 来源：[概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)、[Memory API](https://langchain-ai.github.io/langmem/reference/memory/)
  - 教材用法：在生态附录中作为“结构化 schema + 后台抽取”的实例，不把 API 当成教材主线。

### Agentic / 图 / 时间

- **A-MEM**，Xu et al., NeurIPS 2025。论文描述基于 Zettelkasten 的 agentic memory，新增记忆时生成结构化笔记、建立链接，并可能更新已有记忆的上下文属性。
  - 来源：[NeurIPS 2025 页面](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html)、[arXiv](https://arxiv.org/abs/2502.12110)
  - 教材用法：第 6 章明确“自动组织 = 抽取 + 链接 + 更新决策”，并讨论启发式触发与写入成本。
- **Graphiti / Zep**。官方文档将 Graphiti 定义为增量更新的 temporal knowledge graph。边上记录事实何时生效、失效，以及系统何时学习到和判定失效。
  - 来源：[Graphiti 入门](https://help.getzep.com/graphiti/getting-started/welcome)、[Zep Graphiti](https://www.getzep.com/platform/graphiti/)
  - 教材用法：第 5 章继续用双时间轴示例，补充 provenance 和旧事实失效的可视化。
- **Mem0**。论文将系统描述为从对话中抽取、巩固和检索显著信息。官方文档说明默认保存抽取后的记忆而非逐字 transcript，并提供可选 Graph Memory。
  - 来源：[论文](https://arxiv.org/abs/2504.19413)、[工作原理](https://github.com/mem0ai/mem0/blob/main/docs/core-concepts/how-it-works.mdx)、[Graph Memory](https://github.com/fenmo-ai/mem0/blob/main/docs/platform/features/graph-memory.mdx)
  - 教材用法：用来对照“抽取式记忆”和“原文日志”，同时提醒更新/删除必须是显式操作。
- **MemoryOS**。项目仓库和论文将其描述为包含 Storage、Updating、Retrieval、Generation 的分层记忆操作系统。
  - 来源：[项目仓库](https://github.com/BAI-LAB/MemoryOS)、[论文](https://arxiv.org/abs/2506.06326)
  - 教材用法：与 MemOS 分开写，避免名字相近造成概念混淆。
- **MemOS**。论文提出 MemCube 作为统一封装，用于跟踪、融合和迁移异构记忆。
  - 来源：[论文](https://arxiv.org/abs/2505.22101)
  - 教材用法：只解释 MemCube 的数据封装与 provenance 机制，不把“memory OS”当成性能结论。
- **Cognee**。官方文档把 Add、Cognify、Search、Memify 等步骤和图、向量、关系存储组合成可查询记忆管线。
  - 来源：[官方介绍](https://docs.cognee.ai/getting-started/introduction)、[FAQ](https://www.cognee.ai/faq)
  - 教材用法：作为“显式数据管线”案例，强调部署形态和可删除性。

## 差距诊断与改进动作

| 差距 | 证据 | 改进动作 |
|---|---|---|
| 零基础读者缺少全书路线图 | 现有章节偏工程参考，术语密度高 | 在 `docs/README.md` 增加 30 分钟成功路径、章节依赖图、无 API 运行方式 |
| 练习入口不够集中 | 代码分散在章节目录，难以自测 | 新建 `exercises/`，每题配 starter、断言测试、参考答案和难度 |
| 公开系统更新很快 | 附录已有 2026-07 更新政策 | 增加本次调研笔记，引用访问日期，避免写死价格和 star 数 |
| 图卡内容尚未独立交付 | `IMAGE_PROMPTS.md` 主要是提示词，未形成发布稿 | 新建 `xiaohongshu/`，先写目录/日历，再生成 SVG/HTML 卡片 |
| 长文形态缺失 | 当前主体是 docsify 章节 | 新建 `wechat/`，从“记忆到底是什么”整合第一篇深度文 |

## 不确定性与限制

- 本笔记没有把不同论文的 benchmark 数字放在同一排行榜中。模型、数据、写入处理、检索 k 值和评判方式不同，直接比较会误导初学者。
- 官方文档说明的是当前产品机制，不能证明它在所有数据集上更准确或更便宜。
- 截至访问日，框架 API、模型名和托管服务形态仍会变化，教材应优先解释稳定机制，具体 API 链接只作为延伸阅读。
