# offline-ok
"""第 2 章实验二。摘要命中了七个关键词，还能答出职业和项目时长吗？

    python docs/chapter2/code/02_compression.py

CPU 离线约 1 秒。比较保留最近消息与正则抽取，再给摘要换一组检查项。
"""

from __future__ import annotations

import re

from minimem.utils.tokens import count_tokens

# 20 轮对话：有价值的事实散落在大量寒暄里
DIALOG = [
    "你好，我叫小明。",
    "今天天气还不错。",
    "我在星辰银行工作，是一名信贷风控工程师。",
    "刚开完一个会，有点累。",
    "我对花生过敏，点餐要注意。",
    "中午在楼下随便吃了点。",
    "我负责的项目代号是 XR-2049，是个反欺诈模型。",
    "这个项目做了快一年了。",
    "我们用的特征平台叫 FeatBase，是自研的。",
    "文档写得不太全，回头要补。",
    "我住在城西的枫林小区。",
    "通勤大概四十分钟。",
    "我喜欢周末去爬山。",
    "上周去了灵山，人挺多。",
    "开会尽量安排在下午，我上午效率低。",
    "早上一般在处理邮件。",
    "文档麻烦发 Markdown，我不太爱看 Word。",
    "格式统一一点会省事。",
    "我的直属领导是李姐，她带我三年了。",
    "团队一共八个人。",
]

# 规则式事实抽取：只保留能匹配上「属性 = 值」的句子。
# 刻意做得简单，好让你看清它丢了什么。
FACT_RULES: list[tuple[str, str]] = [
    (r"我叫(.{1,6}?)[。，]", "姓名：{}"),
    (r"我在(.{2,12}?)工作", "雇主：{}"),
    (r"是一名(.{2,12}?)[。，]", "职业：{}"),
    (r"我对(.{1,6}?)过敏", "过敏原：{}"),
    (r"项目代号是\s*([A-Za-z0-9\-]+)", "负责项目：{}"),
    (r"特征平台叫\s*(\S+?)[，。]", "使用平台：{}"),
    (r"我住在(.{2,12}?)[。，]", "居住地：{}"),
    (r"我喜欢(.{2,10}?)[。，]", "爱好：{}"),
    (r"(会议|开会)尽量安排在(下午|上午)", "会议偏好：{1}"),
    (r"文档麻烦发\s*(\S+?)[，。]", "文档格式偏好：{}"),
    (r"直属领导是(.{1,5}?)[，。]", "上级：{}"),
]


def rule_summarize(lines: list[str]) -> list[str]:
    """从对话里抽出结构化事实，丢掉其余部分。"""
    facts: list[str] = []
    for line in lines:
        for pattern, template in FACT_RULES:
            m = re.search(pattern, line)
            if m:
                value = m.group(2) if "{1}" in template else m.group(1)
                facts.append(template.replace("{1}", "{}").format(value))
                break
    return facts


def head_truncate(lines: list[str], budget: int) -> list[str]:
    """截断：从最新往回保留，直到预算耗尽。"""
    kept: list[str] = []
    used = 0
    for line in reversed(lines):
        t = count_tokens(line)
        if used + t > budget:
            break
        kept.append(line)
        used += t
    return list(reversed(kept))


PROBES = [
    ("姓名", "小明"),
    ("雇主", "星辰"),
    ("过敏原", "花生"),
    ("项目代号", "XR-2049"),
    ("居住地", "枫林"),
    ("会议偏好", "下午"),
    ("上级", "李姐"),
]


DETAILS = [
    ("职业", "信贷风控工程师"),
    ("行动指引", "点餐要注意"),
    ("项目时长", "快一年"),
    ("带教时间", "三年"),
    ("团队人数", "八个人"),
]


def coverage(text: str, probes: list[tuple[str, str]] = PROBES) -> tuple[int, list[str]]:
    missing = [name for name, kw in probes if kw not in text]
    return len(probes) - len(missing), missing


def main() -> None:
    print(f"第 2 章实验二 · {len(DIALOG)} 条消息，先查七个关键词，再查五处细节")
    full = "\n".join(DIALOG)
    facts = rule_summarize(DIALOG)
    summary = "\n".join(facts)
    budget = count_tokens(summary)
    recent = head_truncate(DIALOG, budget)
    print(f"摘要占 {budget} token，以此为上限从末尾选整条消息。")
    print(f"选中 {len(recent)} 条，逐条合计 {sum(count_tokens(t) for t in recent)} token。")
    print("下表把每组文字用换行拼接后重新计数。")
    for label, text in [
        ("原文全带", full),
        ("保留最近", "\n".join(recent)),
        ("规则式摘要", summary),
    ]:
        tokens = count_tokens(text)
        print(f"\n{label}  {tokens} token  占原文 {tokens / count_tokens(full):.1%}")
        for group, probes in [("关键词", PROBES), ("细节", DETAILS)]:
            n_hit, missing = coverage(text, probes)
            print(f"  {group} {n_hit}/{len(probes)}  缺少 {'、'.join(missing) or '无'}")

    print("\n规则式摘要")
    print(summary)
    print(f"把这 {len(facts)} 行再交给相同规则，得到 {len(rule_summarize(facts))} 行。")
    print("""
读法
  先问「雇主是谁」，再问「职业是什么」。同一句里先匹配到雇主，循环就停止了。
  「快一年」整段没有被提取。若写成「一年」，还会多出把估计说成确定值的问题。
  最近几条保住了带教时间和团队人数，摘要没保住。换一组问题就可能改变比较结果。
  第二轮规则期待口语句式，收到的是字段列表。第 7 章用另一种规则，固定上限时会得到不同曲线。
  这里只数指定子串，不判断含义，也没有调用真实模型。
""")


if __name__ == "__main__":
    main()
