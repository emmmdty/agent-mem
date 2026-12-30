"""第 6 章的交互式课程。"""

from __future__ import annotations

from minimem.learn.models import Apply, Card, Cliff, Explain, Lesson, Motto, Predict, Recall, Run

LESSON = Lesson(
    chapter=6,
    title="agentic memory 与自组织",
    minutes=35,
    difficulty=2,
    prerequisites=[3, 5],
    steps=[
        Motto("加工笔记增加了写入成本。能否靠检索省回来，要看每次少传多少内容和读写比。"),
        Predict(
            question=(
                "实验一把门槛调到 -1，搬家消息触发 UPDATE。"
                "查「沿江花园」时，as_context 拼入哪个住址？"
            ),
            options={"A": "沿江花园，来自新摘要", "B": "枫林小区，来自旧原文"},
            answer="B",
            reveal=(
                "自动 UPDATE 换了笔记和向量，旧 ID 下的原文仍是枫林小区。"
                "检索用摘要向量，as_context 取原文。"
            ),
            trap=(
                "两种设计解决的是不同问题：\n"
                "  extract-update → 更新当前笔记，未记录各版本的有效期\n"
                "  bi-temporal    → 让**历史**可查（代价：检索要处理多版本）\n"
                "真实系统往往两个都要，代价是两套机制都要维护。"
            ),
        ),
        Run(
            script="docs/chapter6/code/01_extract_update.py",
            why="看门槛如何让 6 条输入变成 6 条或 3 条记录，以及 NOOP 的返回值陷阱。",
            look_for="NOOP 那一行——有返回值，但这个 ID 不在记录表中。",
            minutes=1,
        ),
        Recall(
            question="extract-update 决策失败时，默认动作该选哪个？为什么？",
            answer=(
                "**ADD**。因为它是唯一「错了也能补救」的选项——多存一条只是浪费空间。\n"
                "默认 UPDATE 会让一次 JSON 解析失败**覆盖掉一条正确的记忆**；"
                "默认 NOOP 会让用户说过的话凭空消失且无报错。\n"
                "一般原则：**写入路径上，失败的默认行为要选可逆的那个。**"
            ),
        ),
        Predict(
            question=(
                "这批 30 条记忆的加工共花 4744 token（0 次决策）。从混合检索传原文改成笔记检索传摘要后，"
                "每次少传 103/24 ≈ 4.29 token。至少要检索多少次才回本？"
            ),
            options={"A": "约 60 次", "B": "约 500 次", "C": "至少 1106 次"},
            answer="C",
            reveal=(
                "4744 ÷ (103/24) ≈ 1105.4，向上取整得 **1106 次**。脚本会用未舍入的均值。\n"
                "30 条记忆被检索一千多次是什么场景？高频个人助理可能达到，"
                "用完即走的客服会话绝对达不到。"
            ),
            trap=(
                "「判断依据是读写比」这句话本书说了五次，这里是它的**具体公式**：\n"
                "  打平所需检索次数 = 写入侧额外 token ÷ 每次检索省下的 token\n"
                "从现在起，任何「让记忆更聪明」的提议，你都可以要求先算这个数。"
            ),
        ),
        Predict(
            question="把 note 加工失败率拉到 50%（每两条失败一次，退回原文），平均召回@5 会掉多少？",
            options={"A": "掉一半左右", "B": "掉几个百分点", "C": "一点不掉"},
            answer="B",
            reveal=(
                "77.1% → 77.1%（每五条失败一次）→ **71.5%**（每两条失败一次），掉约 5.6 个百分点，"
                "q05 的 m12 和 q16 的 m17 掉出前五。这是哈希向量对字面变化的敏感，不是语义模型上的结论。"
            ),
            trap=(
                "把它和打平点放在一起看：写入多花 4744 token、换检索器后每次只省约 4.3 token、"
                "加工失败一半只掉约 5.6 个百分点——在这份语料上收益很薄。\n"
                "这不代表 A-MEM 类方法没价值，而是**你必须在自己的语料上验证**："
                "**把组件弄坏，看指标掉不掉**（第 3 章 FakeEmbedder 方法的再次应用）。"
            ),
        ),
        Run(
            script="docs/chapter6/code/02_cost_and_failure.py",
            why="算清账单，并看 LLM 出错时系统怎么办。",
            look_for="打平点那个数字，以及失败率拉到 50% 时召回率的变化。",
            minutes=1,
        ),
        Recall(
            question="为什么「抽取错误」比「回答错误」严重得多？",
            answer=(
                "一次回答错误只影响一次对话；一条错误记忆影响之后的**每一次**对话，"
                "而且它看起来和正确记忆一模一样。\n"
                "最危险的是「抽错了但格式正确」——「我不对花生过敏」被总结成"
                "「过敏原：花生」，JSON 完全合法，系统欣然接受。"
            ),
        ),
        Explain(
            task="向同事解释：我们该不该给产品加上 A-MEM 式的自组织记忆。",
            checklist=[
                "先算打平点，给出具体数字而不是「感觉有用」",
                "说明 extract-update 与双时间轴的取舍（当前状态 vs 历史可查）",
                "指出失败模式：退回原文会悄悄退化，必须有 degraded 监控",
                "强调抽取错误会固化，比回答错误严重",
            ],
        ),
        Apply(
            level="🟢",
            task="把 enable_update 关掉，重跑实验一，比较两档门槛下的调用次数和记忆条数。",
            starting_point="docs/chapter6/code/01_extract_update.py",
            success_looks_like="两组都保留 6 条、调用 6 次。门槛 0.4 时调用数不变，-1 时省去 5 次决策。",
        ),
        Apply(
            level="🟡",
            task=(
                "实现抽取校验：note 的 summary 必须能在原文里找到依据"
                "（关键词覆盖率 ≥ 50%），否则标记为低置信。"
                "构造一个「LLM 抽反了」的用例验证它能拦住。"
            ),
            starting_point="minimem/agentic.py 的 make_note",
            success_looks_like="「我不对花生过敏 → 过敏原：花生」这类反转被标记出来",
            verify="python -m pytest tests/test_agentic.py -q",
        ),
        Apply(
            level="🔴",
            task=(
                "把 extract-update 和第 5 章的双时间轴合起来：UPDATE 时不覆盖，"
                "而是给旧记忆盖 valid_to，同时维护一份「当前视图」。"
                "验证它既能答「我现在住哪」也能答「我三个月前住哪」。"
            ),
            starting_point="minimem/agentic.py 与 minimem/temporal.py",
            success_looks_like="两个问题都答对，代价是存储与写入复杂度都上升",
        ),
        Cliff(
            text=(
                "自组织解决了「记忆怎么变干净」，但没解决一个更基础的问题："
                "**记忆越来越多，而上下文就那么大**。"
            ),
            next_chapter="第 7 章：分层调度，以及那个 OS 隐喻到底兑现了多少。",
        ),
    ],
    cards=[
        Card(
            front="extract-update 和双时间轴分别解决什么问题？",
            back=(
                "extract-update 更新当前笔记，未记录各版本的有效期；"
                "双时间轴让**历史**可查（代价：检索要处理多版本）。"
                "真实系统往往两个都要：前者维护当前视图，后者保留完整历史。"
            ),
            chapter=6,
        ),
        Card(
            front="写入路径上，操作失败时的默认动作该怎么选？",
            back=(
                "选**可逆**的那个。extract-update 里就是 ADD——"
                "多存一条只是浪费空间，可以事后清理。"
                "默认 UPDATE 会让一次解析失败覆盖正确记忆；"
                "默认 NOOP 会让消息凭空消失且无报错。"
            ),
            chapter=6,
        ),
        Card(
            front="怎么算「让记忆更聪明」的方案值不值？",
            back=(
                "**打平所需检索次数 = 写入侧额外 token ÷ 每次检索省下的 token。**"
                "这批 30 条记忆写入多花 4744 token、每次检索只省约 4.3 token，"
                "至少需要 1106 次检索才回本。"
                "「值得」是可计算的问题，不是态度问题。"
            ),
            chapter=6,
        ),
        Card(
            front="怎么验证某个记忆组件到底有没有用？",
            back=(
                "**把它弄坏，看指标掉不掉。** 本章把 note 加工的失败率拉到 50%，"
                "哈希组的平均召回@5 从 77.1% 降到 71.5%。对照 q05、q16 的第五和第六名。"
                "这是第 3 章 FakeEmbedder 手法的推广。"
            ),
            chapter=6,
            tag="方法论",
        ),
        Card(
            front="为什么「抽取错误」比「回答错误」严重得多？",
            back=(
                "一次回答错误只影响一次对话；一条错误记忆影响之后的**每一次**对话，"
                "且看起来和正确记忆一模一样。最危险的是「抽错但格式正确」——"
                "JSON 合法，系统欣然接受，错误就此固化。"
            ),
            chapter=6,
        ),
    ],
)
