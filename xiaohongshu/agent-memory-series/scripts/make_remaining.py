"""Generate posts 04-24 and six readable SVG cards per post."""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).parents[1]
IMG = ROOT / "images"
POSTS = ROOT
W, H = 1080, 1440
BLUE, NAVY, CORAL, PAPER, GRAY = "#3f7ef0", "#14181f", "#e87567", "#fbf8f1", "#687386"

TOPICS = [
    {
        "n": 4,
        "slug": "04-lifecycle",
        "title": "一条记忆的完整生命周期",
        "subtitle": "从 add 到删除，真正需要维护什么？",
        "chapter": "第一章 / 第十章",
        "chapter_link": "../../docs/chapter1/第一章%20为什么%20Agent%20需要记忆.md",
        "candidates": [
            "一条记忆到底经历了什么？5 个动作串起 Agent 记忆",
            "别只会 search：记忆系统还要负责更新和删除",
            "从 add 到 audit，一条记忆的工程生命周期",
        ],
        "cards": [
            (
                "01",
                "先定义一条记忆",
                "内容、稳定 ID、记录时间\n归属 user_id、可选 metadata\n字段少，边界才清楚",
            ),
            (
                "02",
                "add 不是复制粘贴",
                "要决定保存原文、摘要还是事实\n要记录来源和写入时间\n还要考虑重复写入",
            ),
            (
                "03",
                "search 只返回候选证据",
                "相关性分数不是正确答案\n结果要带 source 和 debug\n上层 agent 再组合回答",
            ),
            (
                "04",
                "update / delete 更难",
                "新旧事实冲突要有规则\n删除要清理向量和图边\n越权操作必须失败",
            ),
            (
                "总结",
                "先跑通生命周期",
                "add → search → update → delete → audit\n再按失败模式增加向量、图和时间",
            ),
        ],
        "body": "做 Agent 记忆时，最容易被忽略的是删除和更新。一个可用的记忆组件至少要把一条记录的生命周期写清楚：它从哪里来，何时被取回，旧事实怎么处理，用户要求忘记时是否真删。\n\nMiniMem 用统一接口把边界钉住，再逐步替换检索实现。先做小而完整的闭环，比先堆一堆框架名更容易定位问题。",
        "tags": "#Agent #AI记忆 #Python教程 #AI工程 #开源项目 #RAG",
        "question": "你的系统最容易漏掉生命周期里的哪一步？",
        "source": "[第一章](../../docs/chapter1/第一章%20为什么%20Agent%20需要记忆.md)、[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)",
    },
    {
        "n": 5,
        "slug": "05-long-context",
        "title": "长上下文为什么仍会忘？",
        "subtitle": "窗口变大，不等于每个 token 都被用好",
        "chapter": "第二章",
        "chapter_link": "../../docs/chapter2/第二章%20上下文与长上下文记忆.md",
        "candidates": [
            "上下文越长越好吗？Agent 仍然会把关键信息忘在中间",
            "长上下文的 3 个误区：能放下，不等于能用好",
            "别把 context window 当永久记忆",
        ],
        "cards": [
            (
                "01",
                "窗口只是容量",
                "能塞进去 ≠ 模型会正确使用\n输入越长，成本和延迟越高\n还可能触发静默截断",
            ),
            (
                "02",
                "关键信息会被埋住",
                "长输入中部常常最难利用\n首尾位置更容易被注意\n这就是 lost in the middle",
            ),
            ("03", "滑窗解决什么？", "保留最近内容\n控制 token 预算\n代价是更早的事实可能被丢掉"),
            ("04", "压缩要可检查", "摘要会丢细节\n重复摘要会累积退化\n保留来源，才能回查原文"),
            (
                "总结",
                "窗口是工作台",
                "记忆库负责长期保存\n上下文负责当前任务\n两者要有明确换入换出规则",
            ),
        ],
        "body": "把上下文窗口加大，确实能让系统暂时装下更多历史，但它解决的是容量问题，不自动解决检索、排序和有效使用问题。长输入还会增加 token 成本，并让关键信息埋在中间。\n\n更稳的做法是把当前任务需要的内容放入上下文，把其余内容留在可检索存储里。摘要可以省 token，但要保留来源并接受信息损失。",
        "tags": "#长上下文 #Agent #LLM #上下文工程 #AI学习 #RAG",
        "question": "你会优先用滑窗、摘要，还是外部检索？为什么？",
        "source": "[第二章](../../docs/chapter2/第二章%20上下文与长上下文记忆.md)、[Lost in the Middle](https://arxiv.org/abs/2307.03172)",
    },
    {
        "n": 6,
        "slug": "06-dense-bm25",
        "title": "dense、BM25、hybrid 怎么选？",
        "subtitle": "先按查询类型分工，再谈哪个更强",
        "chapter": "第三章",
        "chapter_link": "../../docs/chapter3/第三章%20检索增强记忆基础.md",
        "candidates": [
            "向量检索和 BM25 怎么选？先看你要找哪类记忆",
            "dense 不会包打天下：3 种查询的检索分工",
            "Agent 记忆检索入门：语义、词面与混合",
        ],
        "cards": [
            ("01", "dense 擅长语义改写", "喜欢拿铁 ≈ 爱喝咖啡\n适合表达变化\n不保证精确编号"),
            (
                "02",
                "BM25 擅长词面命中",
                "项目编号、专有名词\n错误代码、精确短语\n词出现的位置和频率都重要",
            ),
            ("03", "hybrid 是两路并跑", "dense 找“意思像”\nBM25 找“字面像”\n最后再融合候选"),
            (
                "04",
                "按数据决定方案",
                "偏好问答：dense 常够用\n编号查询：BM25 更稳\n混合会增加写入和查询成本",
            ),
            ("总结", "先画查询分布", "不要从框架名开始\n用自己的小评测集测每类失败"),
        ],
        "body": "检索方案没有脱离数据的冠军。dense 对同义改写友好，BM25 对专有名词、编号和精确词面友好。记忆系统常把两路并跑，再在融合阶段处理候选。\n\n选型时先统计真实查询类型，再用本地小评测集测 recall、MRR 和可答率。把写入 embedding、查询延迟和上下文 token 一起记下来。",
        "tags": "#向量检索 #BM25 #RAG #AgentMemory #AI工程 #Python",
        "question": "你的业务查询里，精确编号多还是自然语言改写多？",
        "source": "[第三章](../../docs/chapter3/第三章%20检索增强记忆基础.md)、[BM25 综述](https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html)",
    },
    {
        "n": 7,
        "slug": "07-rrf-trap",
        "title": "RRF 只看名次的陷阱",
        "subtitle": "融合检索时，弱通道也可能抢走 top-k",
        "chapter": "第三章",
        "chapter_link": "../../docs/chapter3/第三章%20检索增强记忆基础.md",
        "candidates": [
            "RRF 不是魔法：混合检索最容易踩的一个坑",
            "为什么低分候选也能进入 top-k？看懂 RRF 的名次奖励",
            "混合检索调不准，可能不是模型问题",
        ],
        "cards": [
            (
                "01",
                "RRF 解决量纲问题",
                "dense 分数和 BM25 分数\n量纲不同，不能直接相加\nRRF 改看排名",
            ),
            ("02", "只看名次也有副作用", "弱通道的低质量候选\n只要挤进候选列表\n就能获得名次奖励"),
            (
                "03",
                "一个典型错误",
                "PPR 或 BM25 返回大量噪声\nRRF 把它们当成正常名次\n真正答案被挤出 top-k",
            ),
            (
                "04",
                "修法是通道门槛",
                "先丢掉远低于本通道 top1 的候选\n再做 RRF\n门槛要按通道分开设",
            ),
            ("总结", "先排查候选质量", "融合前看每一路 top-k\n不要只调最终权重"),
        ],
        "body": "RRF 的优点是绕开不同检索分数的量纲问题，代价是它基本只看名次。一个弱通道如果返回大量低质量候选，这些候选仍然可能获得名次奖励，最后挤掉真正相关的结果。\n\n排查混合检索时，先分别打印每个通道的候选和分数，再设置 floor ratio 之类的相对门槛，最后才讨论权重。",
        "tags": "#RRF #混合检索 #向量数据库 #AI排错 #Agent #RAG",
        "question": "你会先调融合权重，还是先看每一路候选？",
        "source": "[第三章](../../docs/chapter3/第三章%20检索增强记忆基础.md)、[RRF 原始论文](https://doi.org/10.1145/1571941.1572114)",
    },
    {
        "n": 8,
        "slug": "08-multihop-graph",
        "title": "多跳问题为什么需要关系图？",
        "subtitle": "相似度搜索不会自动替你走两步",
        "chapter": "第四章",
        "chapter_link": "../../docs/chapter4/第四章%20结构化与图记忆.md",
        "candidates": [
            "向量搜不到的多跳问题，关系图怎么补上？",
            "“那个项目带来了什么效果？”需要走几步图？",
            "Agent 记忆里的图检索，用最小例子讲清楚",
        ],
        "cards": [
            (
                "01",
                "多跳问题长这样",
                "我负责哪个项目？\n那个项目带来了什么效果？\n答案分散在两条记忆里",
            ),
            ("02", "先建实体图", "记忆节点连接实体节点\n实体之间再连关系\n同一事实不再孤立"),
            ("03", "查询从实体出发", "抽出“项目”或“人名”\n沿边传播到相邻节点\n再回读相关记忆"),
            ("04", "PPR 是一种传播", "种子分数向邻居扩散\n每跳按阻尼衰减\n多跳能力来自这条路径"),
            ("总结", "图解决关系问题", "它不自动解决抽取和消歧\n写入成本要和多跳收益一起测"),
        ],
        "body": "向量检索把每条记忆当成独立文本，多跳问题需要先找到一个实体，再沿关系找到另一个实体。图记忆把记忆、实体和关系显式连接起来，再用传播或路径查询取回相关记忆。\n\n图不是“加上就变聪明”。实体抽取、实体消歧、图更新和检索成本都要单独验收。",
        "tags": "#知识图谱 #GraphRAG #多跳推理 #AgentMemory #AI教程 #Python",
        "question": "你遇到过答案分散在多条记录里的问题吗？",
        "source": "[第四章](../../docs/chapter4/第四章%20结构化与图记忆.md)、[HippoRAG](https://arxiv.org/abs/2405.14831)",
    },
    {
        "n": 9,
        "slug": "09-entity-resolution",
        "title": "实体消歧：同名节点会怎样？",
        "subtitle": "图断掉，往往不是 PageRank 的错",
        "chapter": "第四章",
        "chapter_link": "../../docs/chapter4/第四章%20结构化与图记忆.md",
        "candidates": [
            "知识图谱最脏的活：同一个人为什么变成三个节点？",
            "实体消歧没做好，图越大答案越乱",
            "先修实体，再调图算法",
        ],
        "cards": [
            (
                "01",
                "三个写法，三个节点",
                "OpenAI、Open AI、openai\n规则抽取可能把它们分开\n关系自然断裂",
            ),
            ("02", "断图会怎样？", "一跳查询还能碰巧命中\n多跳路径会被切断\nPPR 传播不到答案"),
            ("03", "消歧需要证据", "别只靠字符串相等\n结合类型、上下文、来源\n不确定时保留候选"),
            ("04", "合并也有风险", "误把两个同名人合成一个\n会造成跨项目污染\n合并操作要可审计"),
            ("总结", "图质量先于图算法", "记录 canonical ID 和别名\n把消歧错误纳入评测"),
        ],
        "body": "图检索失败时，很多人第一反应是换 PageRank 参数。实际更常见的根因是实体消歧：同一个实体的不同写法被建成不同节点，或者两个同名实体被错误合并。\n\n教学和原型阶段可以维护小词表，生产系统要保留来源、类型和合并记录，并把消歧错误作为可回归测试。",
        "tags": "#实体消歧 #知识图谱 #GraphRAG #数据工程 #Agent #AI安全",
        "question": "你会怎样判断两个同名实体是不是同一个？",
        "source": "[第四章](../../docs/chapter4/第四章%20结构化与图记忆.md)、[Graphiti](https://help.getzep.com/graphiti/getting-started/welcome)",
    },
    {
        "n": 10,
        "slug": "10-invalidation",
        "title": "失效不是删除",
        "subtitle": "旧事实曾经正确，历史查询仍需要它",
        "chapter": "第五章",
        "chapter_link": "../../docs/chapter5/第五章%20时间感知与知识演化.md",
        "candidates": [
            "为什么旧事实不能直接删？时间记忆的失效机制",
            "更新用户偏好时，删除旧值就够了吗？",
            "valid_to 让 Agent 记住变化过程",
        ],
        "cards": [
            (
                "01",
                "旧事实可能曾经正确",
                "星辰银行是过去的工作单位\n长风科技是后来的单位\n两条都不能随意抹掉",
            ),
            ("02", "给事实盖结束时间", "valid_from：何时生效\nvalid_to：何时结束\n历史仍然可查"),
            ("03", "当前查询要过滤", "问“现在在哪”\n优先当前有效的事实\n无效历史可以降权或排除"),
            (
                "04",
                "历史查询换一个 as_of",
                "问“三个月前在哪”\n按指定时点筛选\n答案来自当时有效事实",
            ),
            ("总结", "更新是时间操作", "不要用最后写入覆盖全部历史\n把冲突和失效原因留下来"),
        ],
        "body": "知识更新不等于物理删除。用户换工作后，旧公司可能已经失效，但“他三个月前在哪工作”仍然是合法问题。双时间轴把生效区间保存下来，当前查询和历史查询就能使用不同的 as_of。\n\n真正的难点是冲突判定和删除级联。规则系统可以演示机制，生产系统需要谨慎处理抽取错误。",
        "tags": "#时序知识图谱 #数据建模 #Agent记忆 #知识更新 #AI工程 #GraphRAG",
        "question": "你的业务里哪些信息需要保留历史版本？",
        "source": "[第五章](../../docs/chapter5/第五章%20时间感知与知识演化.md)、[Graphiti 时间图](https://www.getzep.com/platform/graphiti/)",
    },
    {
        "n": 11,
        "slug": "11-provenance",
        "title": "provenance 如何让答案可审计？",
        "subtitle": "记住内容，也要记住它从哪里来",
        "chapter": "第五章 / 第十章",
        "chapter_link": "../../docs/chapter5/第五章%20时间感知与知识演化.md",
        "candidates": [
            "Agent 说错时，怎么追查是哪条记忆污染了它？",
            "只保存答案不够：给记忆加 provenance",
            "可审计的 Agent 记忆，需要一条来源链",
        ],
        "cards": [
            (
                "01",
                "来源链从哪里开始？",
                "原始消息有 episode ID\n抽取事实保存 source_episode\n检索结果保留来源",
            ),
            ("02", "为什么要保留来源？", "能回读原文\n能发现抽取错误\n能解释答案依据"),
            (
                "03",
                "更新也要记录原因",
                "谁触发了更新？\n哪条事实使旧值失效？\n模型和规则版本是什么？",
            ),
            ("04", "删除要沿来源级联", "删掉原始消息\n派生事实和图边也要清理\n否则“删了”只是表面"),
            ("总结", "可追溯比漂亮更重要", "每条派生记忆都能回到源头\n评测和排错才有抓手"),
        ],
        "body": "记忆系统保存的不是一串孤立文本，而是一条有来源的派生链。原始消息被抽成事实，事实又可能被连到图里。没有 provenance，系统出错时只能猜是哪一步污染了答案。\n\n把来源 ID、抽取时间、模型/规则版本和失效原因写进元数据，删除时沿来源清理派生数据，才能把“删除”和“审计”做成真实能力。",
        "tags": "#数据血缘 #AI审计 #Agent安全 #知识图谱 #RAG #AI工程",
        "question": "你希望 Agent 给答案附上哪种来源证据？",
        "source": "[第五章](../../docs/chapter5/第五章%20时间感知与知识演化.md)、[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)",
    },
    {
        "n": 12,
        "slug": "12-agentic",
        "title": "agentic memory 到底自动了什么？",
        "subtitle": "自动组织 = 抽取 + 链接 + 更新决策",
        "chapter": "第六章",
        "chapter_link": "../../docs/chapter6/第六章%20agentic%20memory%20与自组织.md",
        "candidates": [
            "Agentic memory 不是一句口号，它自动做了哪三件事？",
            "让 Agent 自己整理记忆，真实机制是什么？",
            "A-MEM 的“自组织”该怎么拆开理解",
        ],
        "cards": [
            (
                "01",
                "先从对话抽取候选",
                "重要偏好、事实、任务结果\n被转成可存的 note\n抽取本身会出错",
            ),
            ("02", "再建立上下文链接", "和相似记忆连接\n补充主题、实体、时间\n让后续检索有路径"),
            ("03", "新旧记忆要做决策", "ADD：新增\nUPDATE：改旧值\nDELETE：移除\nNOOP：不值得记"),
            (
                "04",
                "自动化带来新成本",
                "每次写入可能调用 LLM\n错误会被继续传播\n需要可观测和人工抽查",
            ),
            ("总结", "自动不等于可靠", "把每个决策记录下来\n用回归集测抽取和更新"),
        ],
        "body": "agentic memory 的“自动”通常不是魔法，而是把抽取、链接、更新决策交给模型或规则流水线。新记忆进入后，系统可能生成结构化 note、连接相似记忆，再决定新增、更新、删除或忽略。\n\n便利的代价是写入路径更长、更贵，也更容易把错误固化。教学时要把每一步的输入、输出和失败边界画出来。",
        "tags": "#AgenticMemory #A-MEM #LLM应用 #AI工程 #记忆系统 #开源研究",
        "question": "哪些信息值得让 Agent 自动写入？",
        "source": "[第六章](../../docs/chapter6/第六章%20agentic%20memory%20与自组织.md)、[A-MEM](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html)",
    },
    {
        "n": 13,
        "slug": "13-extract-update",
        "title": "extract-update 的四种决策",
        "subtitle": "新信息来了，旧记忆到底怎么办？",
        "chapter": "第六章",
        "chapter_link": "../../docs/chapter6/第六章%20agentic%20memory%20与自组织.md",
        "candidates": [
            "用户改了偏好，Agent 该 ADD 还是 UPDATE？",
            "记忆写入的四种决策：ADD / UPDATE / DELETE / NOOP",
            "别让每句话都变成记忆：先做写入决策",
        ],
        "cards": [
            ("01", "ADD：真的出现新事实", "原库没有同类记忆\n未来可能复用\n保存来源和时间"),
            ("02", "UPDATE：旧值发生变化", "用户改了偏好\n职位或住址变化\n保留版本和冲突依据"),
            ("03", "DELETE：明确要求忘记", "用户撤回同意\n隐私删除请求\n清理派生索引和缓存"),
            ("04", "NOOP：不值得长期保存", "寒暄、一次性噪声\n短期任务上下文\n避免记忆库膨胀"),
            ("总结", "先做决策再写入", "四种决策都要可解释\n错误决策要能回滚和重放"),
        ],
        "body": "如果每轮对话都写入，记忆库会充满寒暄、重复和过期内容。一个更清楚的写入流水线先做决策：这是新增事实、旧事实更新、明确删除，还是不值得保存？\n\n四种分支要有日志，尤其是 UPDATE 和 DELETE。它们直接影响历史一致性、隐私要求和后续检索。",
        "tags": "#记忆更新 #AgenticMemory #隐私计算 #LLM工程 #AI产品 #Agent",
        "question": "你会把“我今天有点累”保存成长期记忆吗？",
        "source": "[第六章](../../docs/chapter6/第六章%20agentic%20memory%20与自组织.md)、[Mem0 工作原理](https://github.com/mem0ai/mem0/blob/main/docs/core-concepts/how-it-works.mdx)",
    },
    {
        "n": 14,
        "slug": "14-memory-tiers",
        "title": "core / recall / archival 的区别",
        "subtitle": "分层记忆是可观察的读写协议",
        "chapter": "第七章",
        "chapter_link": "../../docs/chapter7/第七章%20OS%20式分层记忆与调度.md",
        "candidates": [
            "Letta 的分层记忆怎么理解？三层存储各自负责什么",
            "Core、Recall、Archival 不是三个营销词",
            "Agent 记忆分层：什么该一直看见，什么按需取回",
        ],
        "cards": [
            (
                "01",
                "Core：始终可见",
                "少量 persona、当前目标\n每轮都放进上下文\n容量最小，优先级最高",
            ),
            (
                "02",
                "Recall：回看历史",
                "完整事件或会话记录\n按时间、关键词或向量查\n不必每轮都塞进 prompt",
            ),
            ("03", "Archival：长期资料", "大量文档和稳定知识\n通过工具按需检索\n适合更大规模"),
            (
                "04",
                "分层不是复制三份",
                "要有换入换出规则\n说明谁写入、谁读取\n记录 token 和延迟代价",
            ),
            ("总结", "先问访问频率", "常驻信息放 core\n偶尔用的信息留在外部存储\n分层服务于预算"),
        ],
        "body": "分层记忆的价值在于把“始终可见”和“需要时查询”拆开。Letta 文档里的 memory blocks 可以常驻上下文，archival memory 需要工具检索。这个区别可以直接画成读写协议，而不是停留在操作系统比喻。\n\n每一层都要说明容量、访问方式、更新权限和成本。",
        "tags": "#Letta #MemGPT #分层记忆 #上下文工程 #Agent #LLM",
        "question": "哪些信息值得常驻上下文？",
        "source": "[第七章](../../docs/chapter7/第七章%20OS%20式分层记忆与调度.md)、[Letta Memory Blocks](https://docs.letta.com/v1-sdk/memory/memory-blocks)、[Archival Memory](https://docs.letta.com/v1-sdk/memory/archival-memory)",
    },
    {
        "n": 15,
        "slug": "15-paging",
        "title": "换页时如何不丢关键事实？",
        "subtitle": "上下文满了，淘汰策略决定记忆质量",
        "chapter": "第七章",
        "chapter_link": "../../docs/chapter7/第七章%20OS%20式分层记忆与调度.md",
        "candidates": [
            "Agent 上下文满了怎么办？换页策略比“继续摘要”更重要",
            "热度换页如何工作？分层记忆的一个最小实验",
            "不要静默截断：上下文预算要可解释",
        ],
        "cards": [
            ("01", "先承认预算存在", "上下文有 token 上限\n检索也有延迟和费用\n不能假装无限"),
            ("02", "哪些内容留在 core？", "当前目标和约束\n用户明确偏好\n不可丢的安全规则"),
            ("03", "哪些内容可以换出？", "低热度历史\n可从外部存储恢复的事实\n一次性细节"),
            ("04", "换页必须可回查", "记录被移出什么\n保留原始来源\n避免摘要越写越薄"),
            ("总结", "淘汰不是遗忘", "换出上下文 ≠ 删除记忆\n恢复路径和失败告警要存在"),
        ],
        "body": "上下文满了时，最危险的做法是静默截断。分层调度应该先判断哪些内容是当前任务不可丢的，再把可恢复内容换到外部存储。\n\n摘要可以减少 token，但重复摘要会造成不可见的信息流失。保留原文、来源和换页日志，才能知道丢失发生在哪里。",
        "tags": "#上下文管理 #分层记忆 #Agent工程 #Token预算 #LLM应用 #AI教程",
        "question": "你的换页策略会优先保留什么？",
        "source": "[第七章](../../docs/chapter7/第七章%20OS%20式分层记忆与调度.md)、[MemGPT](https://arxiv.org/abs/2310.08560)",
    },
    {
        "n": 16,
        "slug": "16-skill-memory",
        "title": "一次成功经验怎样变成技能？",
        "subtitle": "技能记忆保存的是可复用步骤，不是聊天原文",
        "chapter": "第八章",
        "chapter_link": "../../docs/chapter8/第八章%20经验与技能记忆.md",
        "candidates": [
            "Agent 如何从一次成功任务学会下一次？技能记忆入门",
            "经验和技能不是一回事：从轨迹提炼可复用步骤",
            "把一次排错过程变成 Agent 的 SOP",
        ],
        "cards": [
            ("01", "轨迹里有很多噪声", "工具调用、失败重试\n中间思考和偶然细节\n不能整段照搬"),
            ("02", "先找成功模式", "输入条件是什么？\n关键决策是哪一步？\n最终结果如何验证？"),
            ("03", "技能要有边界", "适用场景\n前置条件\n禁止使用的情况\n验证标准"),
            ("04", "技能要可检索", "按任务类型和触发词索引\n保留版本和来源\n失败案例也有价值"),
            (
                "总结",
                "技能是压缩后的程序",
                "从经验提炼步骤\n用新任务回归验证\n不把一次巧合当通用规律",
            ),
        ],
        "body": "经验记忆保存“发生过什么”，技能记忆保存“下次怎样做”。从一条成功轨迹提炼技能时，要抽出适用条件、关键步骤、验证方法和禁止边界，不能把整段聊天直接当 SOP。\n\n技能必须在新任务上回归测试，否则一次巧合会被误当成通用策略。",
        "tags": "#技能记忆 #Agent #Reflection #AI自动化 #SOP #AI学习",
        "question": "你会把哪类重复工作提炼成技能？",
        "source": "[第八章](../../docs/chapter8/第八章%20经验与技能记忆.md)、[LangMem 概念指南](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/)",
    },
    {
        "n": 17,
        "slug": "17-reflection-trigger",
        "title": "reflection 触发条件为什么难？",
        "subtitle": "反思太少没收益，太多又贵又容易自嗨",
        "chapter": "第八章",
        "chapter_link": "../../docs/chapter8/第八章%20经验与技能记忆.md",
        "candidates": [
            "Agent 什么时候该反思？三个触发信号和一个代价",
            "Reflection 不是每轮总结：触发条件怎么设计",
            "让 Agent 从经验学习，先解决“何时反思”",
        ],
        "cards": [
            ("01", "每轮反思会怎样？", "调用次数变多\n延迟和成本上升\n重复总结制造噪声"),
            ("02", "可以观察哪些信号？", "任务成功且可复用\n连续失败或重试\n用户明确纠正"),
            ("03", "反思要产出什么？", "可复用规则\n技能草稿\n失败原因和边界\n不要只写摘要"),
            ("04", "触发器要可调试", "记录为什么触发\n记录生成了什么\n用新任务验证收益"),
            ("总结", "反思是写入策略", "不是人格设定\n用收益/成本决定频率"),
        ],
        "body": "reflection 的价值不在于让 Agent 说一段漂亮总结，而在于把经验转成下次可用的规则或技能。触发太频繁会增加调用和噪声，触发太稀疏又抓不住失败教训。\n\n可以从成功可复用、连续失败、用户纠正等信号开始，并记录每次触发的理由和产物。",
        "tags": "#Reflection #AgenticMemory #LLM成本 #Agent工程 #技能学习 #AI产品",
        "question": "你会用成功、失败还是用户纠正来触发反思？",
        "source": "[第八章](../../docs/chapter8/第八章%20经验与技能记忆.md)、[LangMem Reflection Executor](https://langchain-ai.github.io/langmem/reference/)",
    },
    {
        "n": 18,
        "slug": "18-parametric-vs-external",
        "title": "参数化记忆和外部记忆的边界",
        "subtitle": "把知识写进权重，改变的是模型本身",
        "chapter": "第九章",
        "chapter_link": "../../docs/chapter9/第九章%20参数化记忆与持续学习.md",
        "candidates": [
            "知识写进模型权重后，还能像数据库一样删除吗？",
            "参数化记忆 vs 外部记忆：先看可撤回性",
            "ROME/MEMIT 适合做 Agent 记忆吗？",
        ],
        "cards": [
            ("01", "外部记忆像数据库", "可增删改查\n能记录来源和版本\n更新路径清楚"),
            ("02", "参数化记忆改权重", "知识融进模型参数\n推理时无需检索\n边界更难观察"),
            ("03", "持续学习的风险", "新知识可能覆盖旧能力\n出现副作用和遗忘\n需要专门测量"),
            ("04", "什么时候考虑它？", "知识稳定、访问频繁\n有训练和回滚能力\n能接受 GPU 成本"),
            ("总结", "先用外部记忆", "可审计、可撤回、可分层\n参数化实验保持清晰前置条件"),
        ],
        "body": "参数化记忆把知识写进模型权重，推理时可以直接使用，但它不像数据库那样天然支持逐条删除、来源追踪和版本回滚。模型编辑还可能影响无关知识，因此必须测副作用和遗忘。\n\n对初学者来说，外部记忆更适合先建立可观察的工程闭环。参数化记忆适合作为独立的研究实验。",
        "tags": "#持续学习 #模型编辑 #ROME #MEMIT #AgentMemory #AI研究",
        "question": "你的知识更新需要逐条撤回吗？如果需要，权重编辑是否合适？",
        "source": "[第九章](../../docs/chapter9/第九章%20参数化记忆与持续学习.md)、[Memit](https://arxiv.org/abs/2210.07229)",
    },
    {
        "n": 19,
        "slug": "19-metrics",
        "title": "recall、MRR、可答率分别看什么？",
        "subtitle": "一个数字无法描述记忆系统",
        "chapter": "第十章",
        "chapter_link": "../../docs/chapter10/第十章%20评测、安全与工程落地.md",
        "candidates": [
            "Agent 记忆怎么评测？3 个指标别再混着看",
            "recall 高就一定答得对吗？看懂记忆评测",
            "从“搜到了”到“答对了”：评测指标分工",
        ],
        "cards": [
            ("01", "Recall@k 看找回多少", "gold 证据有 4 条\ntop-k 找回 3 条\nrecall = 3/4"),
            ("02", "MRR 看第一条对得多前", "第一条正确排第 1\n比排第 5 更适合快速回答\n它关注排序"),
            ("03", "可答率看证据够不够", "返回的上下文\n是否包含回答所需事实\n召回高也可能不可答"),
            ("04", "指标不能互相替代", "检索指标测候选\n生成指标测回答\n安全指标测拒答和隔离"),
            ("总结", "按能力拆评测", "直接检索、更新、时序、多跳、拒答\n每类都要有样本"),
        ],
        "body": "recall@k、MRR 和可答率关注的是不同环节。Recall 看 gold 证据是否被找回，MRR 看第一条正确证据排得多前，可答率则问这些证据能不能支持最终回答。\n\n评测集应按能力分类，加入更新、时间、多跳和拒答。一个总分无法替代失败样本。",
        "tags": "#LLM评测 #AgentMemory #Recall #MRR #AI工程 #RAG",
        "question": "你的评测集里有没有专门的拒答样本？",
        "source": "[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)、[LongMemEval](https://arxiv.org/abs/2410.10813)",
    },
    {
        "n": 20,
        "slug": "20-abstention",
        "title": "为什么评测集一定要有拒答题？",
        "subtitle": "没有证据时，答得像真的也算失败",
        "chapter": "第十章",
        "chapter_link": "../../docs/chapter10/第十章%20评测、安全与工程落地.md",
        "candidates": [
            "Agent 记忆最容易忽略的能力：没有证据时说不知道",
            "只测答对不够：拒答题如何抓住幻觉",
            "LongMemEval 为什么把 abstention 单独列出来？",
        ],
        "cards": [
            ("01", "有证据才能回答", "检索返回支持事实\n模型可以组织答案\n来源要能回查"),
            ("02", "没有证据要停下来", "不要用相似句硬凑\n不要把猜测写回记忆\n明确说明缺少依据"),
            ("03", "拒答题怎么设计？", "问题看似合理\n库里没有支持事实\ngold 标注应拒答"),
            ("04", "两种错误都要测", "该答却拒答：漏答\n该拒却乱答：幻觉\n分别统计"),
            ("总结", "拒答是可靠性指标", "把“不会”测出来\n比只追求命中率更诚实"),
        ],
        "body": "一个记忆系统只测“能不能答出来”，很容易奖励胡猜。拒答题要求系统在没有支持证据时停下来，避免把相似句当事实，更不能把猜测继续写入长期记忆。\n\n评测时要区分该答却拒答和该拒却乱答，这两个错误的风险不同。",
        "tags": "#AI安全 #拒答 #LLM评测 #Agent #幻觉 #RAG",
        "question": "你能接受 Agent 明确说“我没有找到依据”吗？",
        "source": "[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)、[LongMemEval](https://arxiv.org/abs/2410.10813)",
    },
    {
        "n": 21,
        "slug": "21-user-isolation",
        "title": "多用户隔离不能靠 prompt",
        "subtitle": "user_id 是存储契约，不是提醒词",
        "chapter": "第十章",
        "chapter_link": "../../docs/chapter10/第十章%20评测、安全与工程落地.md",
        "candidates": [
            "Agent 记忆的隐私底线：多用户隔离要在存储层做",
            "只在 system prompt 写“别泄露”够吗？",
            "user_id 不是一个字段，而是一条访问边界",
        ],
        "cards": [
            (
                "01",
                "每次读写都带 user_id",
                "add、search、update、delete\n都必须知道归属\n不能默认当前用户",
            ),
            ("02", "先过滤，再排序", "检索前限制数据范围\n不能搜完再靠模型筛\n越权应该抛异常"),
            ("03", "隔离要覆盖派生数据", "向量缓存\n图节点和边\n摘要、日志和导出文件"),
            ("04", "用反例测试边界", "用户 A 写秘密\n用户 B 搜同词\n必须看不到且不能删除"),
            ("总结", "隐私不是提示词", "把隔离写进 API 契约\n用自动测试守住"),
        ],
        "body": "多用户记忆不能靠 system prompt 提醒模型“不要泄露”。如果存储层允许跨用户检索，模型只是最后一道不可靠的过滤器。\n\n每个公开方法都带 user_id，派生索引也按用户隔离，并用跨用户访问测试验证“抛异常而不是静默返回空”。",
        "tags": "#AI安全 #隐私 #多租户 #AgentMemory #软件工程 #RAG",
        "question": "你的向量库和图索引如何做租户隔离？",
        "source": "[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)、[MiniMem 契约](../../ROADMAP.md)",
    },
    {
        "n": 22,
        "slug": "22-memory-poisoning",
        "title": "投毒记忆如何污染后续回答？",
        "subtitle": "一条错误记录，可能被反复检索和传播",
        "chapter": "第十章",
        "chapter_link": "../../docs/chapter10/第十章%20评测、安全与工程落地.md",
        "candidates": [
            "Agent 记忆也会被投毒：一条假事实如何留下来",
            "记忆库的安全测试，先做一次投毒回归",
            "为什么“写入成功”不等于“记住了真相”",
        ],
        "cards": [
            ("01", "投毒从写入开始", "一条恶意或错误事实\n被当成用户偏好保存\n后续查询会反复命中"),
            ("02", "传播路径很长", "原始消息 → 抽取事实\n→ 向量/图索引\n→ 上下文 → 新的总结"),
            (
                "03",
                "检索会放大它",
                "高频、相似、常驻 block\n都会增加暴露机会\n错误可能变成默认答案",
            ),
            ("04", "防线要分层", "来源和置信度\n权限与人工审核\n投毒样本回归测试"),
            ("总结", "把记忆当安全边界", "测试写入、检索、删除和传播\n不要只测最终回答"),
        ],
        "body": "记忆投毒不是单次回答错误。一条错误记录一旦被抽成事实、建入向量或图索引，就可能在后续多轮对话里反复出现，还会被新的摘要和技能继续传播。\n\n防线要覆盖写入权限、来源和置信度、检索过滤、删除级联以及投毒样本回归。",
        "tags": "#AI安全 #记忆投毒 #Agent #RAG安全 #LLM应用 #数据治理",
        "question": "你会给哪些记忆设置人工审核或置信度门槛？",
        "source": "[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)、[安全图示](../../docs/images/fig-10-2-memory-poisoning-light.svg)",
    },
    {
        "n": 23,
        "slug": "23-no-vector-db",
        "title": "什么时候根本不需要向量库？",
        "subtitle": "原型阶段，内存索引可能更诚实",
        "chapter": "附录 B",
        "chapter_link": "../../docs/附录/附录B-选型对比表.md",
        "candidates": [
            "Agent 记忆选向量库前，先问自己这 4 个问题",
            "小数据量上向量数据库，是不是过度设计？",
            "从 numpy 到向量库：什么时候真的值得换",
        ],
        "cards": [
            ("01", "先看数据规模", "几十到几万条记忆\n暴力检索可能已经够用\n先测真实延迟"),
            ("02", "再看过滤需求", "user_id、时间、权限\n强过滤比 ANN 更先要\n数据库不只是相似度"),
            ("03", "再看写入模式", "持续增量写入\n更新和删除要及时\n索引重建成本不能忽略"),
            (
                "04",
                "最后看运维能力",
                "嵌入式：简单好调试\n服务化：并发和规模更强\n每多一层就多一类故障",
            ),
            ("总结", "先测，再上基础设施", "选机制，不选 star 榜\n自己的小评测比宣传页更有用"),
        ],
        "body": "小型 Agent 原型常常不需要立刻引入向量数据库。几十到几万条记忆，用内存数组、关键词索引或简单的 numpy 暴力检索就能测出核心问题。\n\n真正需要换库的信号包括规模、并发、元数据过滤、增量更新和独立运维。先用本地数据测，再决定是否支付基础设施复杂度。",
        "tags": "#向量数据库 #技术选型 #AI工程 #AgentMemory #RAG #程序员",
        "question": "你现在的数据规模，真的需要独立向量服务吗？",
        "source": "[附录 B](../../docs/附录/附录B-选型对比表.md)、[Qdrant](https://qdrant.tech/documentation/)",
    },
    {
        "n": 24,
        "slug": "24-book-summary",
        "title": "一张图复盘 Agent 记忆十章",
        "subtitle": "从上下文到评测，记忆系统的完整路线",
        "chapter": "全书",
        "chapter_link": "../../docs/README.md",
        "candidates": [
            "Agent 记忆十章路线图：从一条记录走到可评测系统",
            "学完 Agent memory 后，你应该能回答这 10 个问题",
            "一张图复盘：记忆系统的表征、操作与载体",
        ],
        "cards": [
            ("01", "先定义问题", "为什么需要记忆？\n哪些信息值得保存？\n失败模式是什么？"),
            ("02", "再选表征", "原文/摘要\n向量/关键词\n图/事实/技能\n参数化权重"),
            ("03", "再做操作", "编码、索引、检索\n更新、遗忘、压缩\n反思与巩固"),
            ("04", "最后做系统", "上下文预算\n时间一致性\n隔离、删除、审计\n成本和延迟"),
            ("总结", "记忆是一套工程协议", "先做小闭环\n再按失败模式扩展\n每一步都能测和回滚"),
        ],
        "body": "这本教程把 Agent 记忆拆成表征、操作和载体三条轴。你可以从 Buffer 开始，经过窗口、向量、图、时间、自组织、分层和技能，最后用评测与安全把系统闭环。\n\n学习顺序不要求一次记住所有框架名。每增加一个机制，都问它解决了什么失败模式，又带来什么写入、检索、成本或安全代价。",
        "tags": "#Agent教程 #AI记忆 #学习路线 #RAG #LLM工程 #开源教程 #Python",
        "question": "你最想先深入哪一章？",
        "source": "[教材首页](../../docs/README.md)、[路线图](../../ROADMAP.md)、[离线练习](../../exercises/README.md)",
    },
]


def write_card(path: Path, label: str, title: str, body: str, index: int) -> None:
    lines = []
    for para in body.split("\n"):
        if not para:
            lines.append("")
        else:
            lines.extend(para[i : i + 18] for i in range(0, len(para), 18))
    body_svg = ""
    y = 570
    for line in lines:
        body_svg += f'<text x="110" y="{y}" class="body">{escape(line)}</text>'
        y += 64
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{PAPER}"/><rect x="36" y="36" width="{W - 72}" height="{H - 72}" rx="36" fill="none" stroke="{NAVY}" stroke-width="4"/>
<path d="M760 280 L900 170 L970 250 L830 360 Z" fill="{BLUE}"/><circle cx="880" cy="400" r="30" fill="{CORAL}"/><path d="M790 450 C850 390 915 500 965 430" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round"/>
<text x="110" y="145" class="label">AGENT-MEM · 图解连载</text><text x="110" y="235" class="index">{escape(label)}</text><text x="110" y="430" class="title">{escape(title)}</text>{body_svg}
<line x1="110" y1="1215" x2="970" y2="1215" stroke="#d7d9df" stroke-width="3"/><text x="110" y="1285" class="foot">从零开始学 Agent 记忆</text><text x="900" y="1285" class="foot" text-anchor="end">{index:02d}/06</text>
<style>.label {{font:600 28px sans-serif;letter-spacing:2px;fill:{GRAY};}} .index {{font:700 54px sans-serif;fill:{BLUE};}} .title {{font:800 62px sans-serif;fill:{NAVY};}} .body {{font:400 38px sans-serif;fill:{NAVY};}} .foot {{font:500 26px sans-serif;fill:{GRAY};}}</style></svg>'''
    path.write_text(svg)


def write_post(topic: dict) -> None:
    n, slug = topic["n"], topic["slug"]
    image_names = []
    for idx, (label, title, body) in enumerate(
        [("封面", topic["title"], topic["subtitle"]), *topic["cards"]], 1
    ):
        name = f"{slug}-{idx:02d}.svg"
        write_card(IMG / name, label, title, body, idx)
        image_names.append(name)
    card_rows = "\n".join(
        f"| {i} | `{name}` | {title} | {body.replace(chr(10), '；')} |"
        for i, (name, (_, title, body)) in enumerate(
            zip(
                image_names,
                [("封面", topic["title"], topic["subtitle"]), *topic["cards"]],
                strict=True,
            ),
            1,
        )
    )
    images = "\n".join(f"- `images/{name}`" for name in image_names)
    text = (
        f"""# {n:02d}｜{topic["title"]}\n\n## 标题候选\n\n"""
        + "\n".join(f"{i}. {x}" for i, x in enumerate(topic["candidates"], 1))
        + f"""\n\n## 封面文案\n\n**{topic["title"]}**\n副标题：{topic["subtitle"]}\n\n## 图解脚本\n\n| 图 | 文件 | 画面文字 | 图注 |\n|---|---|---|---|\n{card_rows}\n\n落地图片：\n{images}\n\n## 正文\n\n{topic["body"]}\n\n## 标签\n\n{topic["tags"]}\n\n## 发布顺序\n\n第 {n:02d} 篇，排在基础三篇之后，承接 {topic["chapter"]}。建议先发封面，再按 02–06 顺序发布。\n\n## 评论区问题\n\n{topic["question"]}\n\n## 出处与延伸\n\n- 教材：{topic["source"]}\n"""
    )
    (POSTS / f"{slug}.md").write_text(text)


for topic in TOPICS:
    write_post(topic)
print(f"generated {len(TOPICS)} posts and {len(TOPICS) * 6} SVG cards")
