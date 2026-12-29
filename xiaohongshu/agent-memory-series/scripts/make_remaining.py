"""Generate posts 14-24 and six readable SVG cards per post."""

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
