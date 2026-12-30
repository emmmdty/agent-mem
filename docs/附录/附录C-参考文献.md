# 附录 C：参考文献

> **用途**：全书引用的完整清单，按主题分组，每组分「必读」与「选读」。
>
> **更新政策**：正文新增引用时同步更新此页。arXiv 编号一经核实不再变动；
> 会议/期刊信息若有更新（如 arXiv 预印本被正式收录）请提 PR。
>
> **必读清单刻意控制在 12 篇以内**——列一百篇等于没列。

---

## 怎么用这份清单

如果你只有一个周末，先读 **第 1、5、10、36 篇**：它们分别给你一套分类框架、一个长上下文的边界认知、一个检索机制（RRF）、一个长时记忆评测的怀疑视角。

如果你要做研究，按主题分组通读，并注意每篇后面标注的「它解决了什么、没解决什么」。

**关于数字**：本清单里的论文都会报告一些性能数字。本书的立场见第 10 章——这些数字受评测子集、k 值、评判方式、底座模型、是否含写入处理五项影响，**跨论文不可直接比较**。

---

## 一、综述与分类体系

### 必读

⭐ **1. Du, E. Y., et al. _Rethinking Memory in AI: Taxonomy, Operations, Topics, and Future Directions_. arXiv:2505.00675 (2025).**

> **为什么必读**：本书的分类骨架（表征 × 操作）就来自这篇。它把表征分成参数化 / 上下文-结构化 / 上下文-非结构化，并定义了 Consolidation、Updating、Indexing、Forgetting、Retrieval、Compression 六种原子操作。
> 配套仓库：`Elvin-Yiming-Du/Survey_Memory_in_AI`。
> 首次出现：第 1 章 1.5 节。

⭐ **2. Zhang, Z., Bo, X., Ma, C., Li, R., Chen, X., Dai, Q., Zhu, J., Dong, Z., Wen, J.-R. _A Survey on the Memory Mechanism of Large Language Model based Agents_. arXiv:2404.13501 (2024). 后收入 ACM TOIS, DOI: 10.1145/3748302.**

> **为什么必读**：第一篇专门面向 agent memory 的系统综述，按 sources / forms / operations 三维切分。和上一篇对照读，你会直观看到「这个领域连分类轴都没有共识」。
> 首次出现：第 1 章 1.5 节。

### 选读

3. _From Human Memory to AI Memory: A Survey on Memory Mechanisms in the Era of LLMs_. arXiv:2504.15965 (2025). —— 人类记忆到 AI 记忆的映射视角。读它时请对照第 1 章 1.5 节关于「心理学四分法在代码里大多只是标签」的讨论。

4. Li, Z., et al. _MemOS: A Memory OS for AI System_. arXiv:2507.03724 (2025)；短文版 _MemOS: An Operating System for Memory-Augmented Generation (MAG)_, arXiv:2505.22101. —— 提出 MemCube 抽象，把明文/激活/参数三类记忆统一封装。⚠️ 注意与 MemoryOS 是不同项目（见第 7 章 7.2 节）。

---

## 二、长上下文与 KV cache

### 必读

⭐ **5. Liu, N. F., et al. _Lost in the Middle: How Language Models Use Long Contexts_. arXiv:2307.03172, TACL 2024.**

> **为什么必读**：它把「窗口塞得下 ≠ 模型用得好」变成了可测量的事实——关键信息位于长输入中部时，检索准确率明显低于位于首尾时，形成 U 形曲线。这个结论支撑了本书「不要靠加长窗口解决问题」的立场。
> 首次出现：第 1 章 1.3 节。

### 选读

6. Xiao, G., Tian, Y., Chen, B., Han, S., Lewis, M. _Efficient Streaming Language Models with Attention Sinks_. arXiv:2309.17453, ICLR 2024. —— attention sink 的出处。**读它时务必注意**：它解决的是 KV cache 的数值稳定性，**不扩展模型的有效上下文长度**（第 2 章 2.3 节）。

7. Zhang, Z., et al. [H2O: Heavy-Hitter Oracle for Efficient Generative Inference of Large Language Models](https://arxiv.org/abs/2306.14048). arXiv:2306.14048, NeurIPS 2023. —— KV cache 驱逐。

8. Li, Y., et al. [SnapKV: LLM Knows What You are Looking for Before Generation](https://arxiv.org/abs/2404.14469). arXiv:2404.14469, NeurIPS 2024.

9. Behrouz, A., et al. _Titans: Learning to Memorize at Test Time_. arXiv:2501.00663, NeurIPS 2025. —— 用「surprise」（关联记忆损失的梯度）决定记什么。思路值得借鉴（第 8 章讨论「什么值得记」时会回到它）。⚠️ 部分 SOTA 声称在社区中有呼吁更严格对比的声音。

---

## 三、检索增强

### 必读

⭐ **10. Cormack, G. V., Clarke, C. L. A., Buettcher, S. _Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods_. SIGIR 2009.**

> **为什么必读**：RRF 的原始论文，$k=60$ 的出处。本书第 3、4 章都在用它，而且都踩到了同一个坑（弱通道的噪声候选按名次劫持融合结果）。理解 RRF「只看名次」的设计，才能理解那个坑为什么必然存在。
> 首次出现：第 3 章 3.4.2 节。

### 选读

11. Robertson, S., Zaragoza, H. _The Probabilistic Relevance Framework: BM25 and Beyond_. Foundations and Trends in IR, 2009. [DOI: 10.1561/1500000019](https://doi.org/10.1561/1500000019) —— BM25 的权威综述。

12. Gao, L., Ma, X., Lin, J., Callan, J. _Precise Zero-Shot Dense Retrieval without Relevance Labels_. arXiv:2212.10496. —— HyDE：先让 LLM 编一个假想答案，再用它检索。

13. Asai, A., Wu, Z., Wang, Y., Sil, A., Hajishirzi, H. _Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection_. arXiv:2310.11511, ICLR 2024. —— 它提出的那个问题值得记住：**不是每个查询都需要检索**。

---

## 四、结构化与图记忆

### 必读

⭐ **14. Gutiérrez, B. J., et al. _HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models_. arXiv:2405.14831, NeurIPS 2024.**

> **对照读法**　先看查询节点如何获得重启权重，再看节点分数怎样映射回段落。本书直接给记忆建节点，读的是记忆节点分数。
> 📄 [论文表 2](https://arxiv.org/pdf/2405.14831#page=6) 的单步检索中，ColBERTv2 与 HippoRAG（ColBERTv2）的 Recall@5 在 2WikiMultiHopQA 上分别为 68.2、89.1，在 HotpotQA 上分别为 79.3、77.7。作者自报，未独立复现。
> 对应第 4 章 4.3、4.7 节和动手挑战。

### 选读

15. Sarthi, P., et al. [RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval](https://arxiv.org/abs/2401.18059). arXiv:2401.18059, ICLR 2024. —— GMM 软聚类 + LLM 摘要建树。

16. Edge, D., et al. _From Local to Global: A Graph RAG Approach to Query-Focused Summarization_. Microsoft, 2024. —— 实体图 + 社区检测 + 社区摘要。[原文](https://arxiv.org/abs/2404.16130)讨论整批材料的全局问题。

17. Guo, Z., et al. [LightRAG: Simple and Fast Retrieval-Augmented Generation](https://arxiv.org/abs/2410.05779). arXiv:2410.05779 (2024). —— 双层检索 + 增量更新。

18. [HippoRAG 2](https://arxiv.org/pdf/2502.14802) 用问题匹配三元组，检查关系筛选如何影响后续检索。

19. Page, L., Brin, S., et al. _The PageRank Citation Ranking: Bringing Order to the Web_. Stanford InfoLab Technical Report 1999-66. —— PPR 的源头。

---

## 五、时间感知与知识演化

### 必读

⭐ **20. Rasmussen, P., et al. _Zep: A Temporal Knowledge Graph Architecture for Agent Memory_. arXiv:2501.13956.**

> **为什么必读**：bi-temporal（生效时间 vs 记录时间）与 provenance 的设计范例，本书第 5 章的直接来源。
> ⚠️ **它还有一个额外的阅读价值**：论文自己指出所用的 DMR 基准「each conversation contains only 60 messages, easily fitting within current LLM context windows」——**这种自我限定比大多数技术报告都诚实**，而这类自承恰恰是判断一份报告可信度的好信号。
> 首次出现：第 5 章 5.2.1 节。

---

## 六、agentic 记忆与自组织

### 选读

21. Xu, W., et al. _A-MEM: Agentic Memory for LLM Agents_. arXiv:2502.12110, NeurIPS 2025. —— Zettelkasten 式的 note 生成与动态链接。

22. Chhikara, P., et al. _Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory_. arXiv:2504.19413, ECAI 2025. —— extract-update 流水线。

> ⚠️ 对照第 20、22 条时，区分 Zep 的架构论文与厂商评测。[第 10 章](../chapter10/第十章%20评测、安全与工程落地.md) 10.4 节用的是 📄 [Mem0 论文表 2](https://arxiv.org/pdf/2504.19413#page=11)里的 Zep 行和 🏢 [Zep 厂商更正](https://www.getzep.com/blog/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/)里的 LoCoMo 结果。两份报告的实验条件有争议，本书未独立复现。访问于 2026-12-30。

---

## 七、OS 式分层

### 必读

⭐ **23. Packer, C., et al. _MemGPT: Towards LLMs as Operating Systems_. arXiv:2310.08560.**

> 📄 对照 [图 3 和第 2.2 节](https://arxiv.org/pdf/2310.08560#page=3)，看主上下文与外部存储怎样交换信息。第 7 章 7.2 节把这套读写机制与 MiniMem 的三层换页分开讲。

### 选读

24. 📄 [Memory OS of AI Agent](https://arxiv.org/pdf/2506.06326#page=4)，arXiv:2506.06326。第 3.3 节式 4 按段计算热度，考虑检索次数、对话页数和时间衰减。另一个项目 [MemOS](https://arxiv.org/pdf/2507.03724#page=14) 在第 4.2 节介绍 MemCube。

---

## 八、经验与技能记忆

### 必读

⭐ **25. Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., Bernstein, M. S. _Generative Agents: Interactive Simulacra of Human Behavior_. UIST 2023, DOI: 10.1145/3586183.3606763.**

> 说明：第 25–27 条的原文或作者项目页访问于 2026-12-30。本书未复现论文实验。

> **为什么必读**：recency / relevance / importance 三项打分与 reflection 的出处，被后续大量工作沿用。
> 📄 [论文摘要](https://arxiv.org/abs/2304.03442)报告，观察、规划和反思均有助于提升智能体行为的可信度。
> 第 8 章实验一单独比较是否加入重要性打分。哈希组总召回从 32.6% 升到 50.7%，两道多跳题的召回都保持在 0%。
> 首次出现：第 1 章 1.7 节。

### 选读

26. Shinn, N., et al. [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366). arXiv:2303.11366, NeurIPS 2023. —— 📄 [论文表 1](https://arxiv.org/pdf/2303.11366#page=7)中 HumanEval（Python）的 pass@1 分别为 80.1%（GPT-4 基线）和 91.0%（Reflexion）。核心思想：**把失败的教训写进记忆**。

27. Wang, G., et al. [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291). arXiv:2305.16291 (2023). —— 技能库存**可执行代码**。📄 [作者项目页](https://voyager.minedojo.org/)按提示迭代次数比较解锁木制阶段的速度，完整系统达到基线的 15.3 倍。这个对照无法单独估计技能库的贡献。⚠️ **这是 Minecraft 环境的结果（动作空间明确、成功可自动验证），不可外推。**

28. Wang, Z., et al. [Agent Workflow Memory](https://arxiv.org/abs/2409.07429). arXiv:2409.07429 (2024). —— 带 trigger 与参数槽的 workflow，本书第 8 章走的路线。

29. ExpeL（[arXiv:2308.10144](https://arxiv.org/abs/2308.10144)）、Synapse（[arXiv:2306.07863](https://arxiv.org/abs/2306.07863)）、ReasoningBank（[arXiv:2509.25140](https://arxiv.org/abs/2509.25140)）—— 同一族的其他做法。

---

## 九、参数化记忆与模型编辑

### 选读

30. Meng, K., et al. _Locating and Editing Factual Associations in GPT_ (ROME). NeurIPS 2022.

31. Meng, K., et al. _Mass-Editing Memory in a Transformer_ (MEMIT). ICLR 2023. —— ROME 的批量版。

32. Mitchell, E., et al. _Fast Model Editing at Scale_ (MEND). ICLR 2022.

33. Wang, Y., et al. _MemoryLLM: Towards Self-Updatable Large Language Models_. arXiv:2402.04624；后续工作 M+（ICML 2025）。

34. Memory³（[arXiv:2407.01178](https://arxiv.org/abs/2407.01178)）、Larimar（[arXiv:2403.11901](https://arxiv.org/abs/2403.11901)）、TTT layers（[arXiv:2407.04620](https://arxiv.org/abs/2407.04620)）—— 各自给模型加一块显式或隐式的记忆结构。

35. [EasyEdit](https://github.com/zjunlp/EasyEdit) —— 把上述编辑方法统一在同一 API 下的工具箱。🕐 API 在版本间变动较大。

---

## 十、评测基准

### 必读

⭐ **36. Wu, D., et al. _LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory_. arXiv:2410.10813, ICLR 2025.**

> 📄 [论文摘要](https://arxiv.org/abs/2410.10813)列出信息提取、跨会话推理、时序推理、知识更新和拒答五类能力。历史能完整放入窗口时，可加第 10 章 10.3.4 节的全文对照。
> 首次出现：第 10 章 10.2.1 节。

### 选读

37. 📄 [LoCoMo](https://arxiv.org/abs/2402.17753)。第 10 章 10.3 节分别检查答案键和评判者。

38. RULER（[arXiv:2404.06654](https://arxiv.org/abs/2404.06654)）/ HELMET（[arXiv:2410.02694](https://arxiv.org/abs/2410.02694)）/ ∞Bench（[arXiv:2402.13718](https://arxiv.org/abs/2402.13718)）/ LongBench（[arXiv:2308.14508](https://arxiv.org/abs/2308.14508)）系列 —— 长上下文基准。🕐 迭代较快。

39. HotpotQA（[arXiv:1809.09600](https://arxiv.org/abs/1809.09600)）/ 2WikiMultihopQA（[arXiv:2011.01060](https://arxiv.org/abs/2011.01060)）/ MuSiQue（[arXiv:2108.00573](https://arxiv.org/abs/2108.00573)）—— 多跳问答。

> 2025–2026 年的对话记忆与跨域基准（ConvoMem、MemoryCD、MEMTRACK）见第十二节。

---

## 十一、安全与隐私

### 必读

⭐ **40. Dong, S., et al. [Memory Injection Attacks on LLM Agents via Query-Only Interaction](https://arxiv.org/abs/2503.03704). arXiv:2503.03704.**

> **为什么必读**：它描述的威胁模型最反直觉也最重要——**攻击者不需要访问你的记忆库，只需要能正常对话**。说过的话被写进记忆，记忆在将来被检索时发作。这让「一次对话」变成「一次持久化的注入」。
> ⚠️ 论文报告的高注入成功率是特定数据集、特定 agent 配置、攻击者可多轮交互条件下的结果，**不可外推**。
> 首次出现：第 10 章 10.8 节。

### 选读

41. [AgentPoison](https://arxiv.org/abs/2407.12784)（arXiv:2407.12784）—— 假设攻击者能直接访问记忆库，用优化过的触发器植入后门。

42. MEXTRA（[Unveiling Privacy Risks in LLM Agent Memory](https://arxiv.org/abs/2502.13172)，arXiv:2502.13172）—— 记忆内容泄漏。

---

## 十二、新近引用与审计说明（2025–2026）

以下 4 条跨 2025–2026 年的引用已于 2026-12-30 核对 arXiv 页面编号与题名（本书未复现其论文实验）：

| 编号 | 文献 | 本书用法 / 状态 |
| :--- | :--- | :--- |
| [arXiv:2603.07670](https://arxiv.org/abs/2603.07670) | Du, P. _Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers_ (2026) | 第 1 章引为「巩固很少自动发生」的线索；该判断另有第 6、8 章独立实证，本书未复现该综述 |
| [arXiv:2511.10523](https://arxiv.org/abs/2511.10523) | Pakhomov, E., Nijkamp, E., Xiong, C. _ConvoMem Benchmark: Why Your First 150 Conversations Don't Need RAG_ (2025) | 对话记忆评测基准；转述的「多数类别样本量 < 100」需以论文表格为准，本书未复现 |
| [arXiv:2603.25973](https://arxiv.org/abs/2603.25973) | Zhang, W., et al. _MemoryCD: Benchmarking Long-Context User Memory of LLM Agents for Lifelong Cross-Domain Personalization_ (2026) | 跨域长期记忆基准，延伸阅读 |
| [arXiv:2510.01353](https://arxiv.org/abs/2510.01353) | _MEMTRACK: Evaluating Long-Term Memory and State Tracking in Multi-Platform Dynamic Agent Environments_ (2025) | 多平台动态环境记忆与状态追踪基准，延伸阅读 |

⚠️ **区分两种审计结果。** Penfield Labs 的[审计报告](https://github.com/dial481/locomo-audit/blob/main/AUDIT_REPORT.md)检查非对抗题的答案与证据，[评判实验](https://github.com/dial481/locomo-audit)的 v2 组用特意构造的含糊错答测试评判者。两项比例不能相加，也不能直接估算日常回答的错误率。本书未独立复现，访问于 2026-12-30。

> **为什么要单列这一节**：一份参考文献清单的价值，一半在于它列了什么，
> 另一半在于它**诚实交代了哪些没核实**。本节的 4 条编号/题名已核实，但论文里的数字与结论仍以原文为准。

---

## 十三、非论文来源

🕐 以下内容变动频繁，标注为「截至 2026-12」。

- **Anthropic**. _Effective Context Engineering for AI Agents_（2025-09）—— 主张 just-in-time 加载与轻量持久化。
- **Anthropic**. Claude memory tool（2025-09-29 beta，`memory_20250818`）与 context editing（`clear_tool_uses_20250919`）。🏢 官方自述的 token 节省数字见第 7、10 章的可信度讨论。
- **阿里**. MemoryScope（`modelscope/MemoryScope`）—— 中文生态里少见的开源分层记忆实现，详见附录 B.5。
- **MTEB / C-MTEB** —— 嵌入模型榜单。🕐 变动频繁，且榜单排名与你的具体任务相关性有限。**用它筛候选，不要用它做决定。**

---

← [附录 B 选型对比表](附录B-选型对比表.md)　|　[附录 D 术语表](附录D-术语表.md) →
