# offline-ok
"""第 7 章实验二。反复摘要和缩小字数上限，哪个让项目编号变短？

    python docs/chapter7/code/02_summary_decay.py

CPU 离线预计几秒。对同一组原文测五轮，再把字数上限调回初始值。
"""

from __future__ import annotations

from minimem.layered import summarize_by_rule
from minimem.utils.tokens import count_tokens

ORIGINAL = [
    "我在星辰银行工作，是一名信贷风控工程师，主要负责对公业务。",
    "我对花生过敏，点餐时一定要提前确认配料，这个很重要。",
    "我负责的项目代号是 XR-2049，是个反欺诈模型，上线后复核量降了四成。",
    "开会尽量安排在下午，我上午效率低，通常在处理邮件。",
    "我住在城东的沿江花园，通勤大概四十分钟。",
]

PROBES = [
    ("雇主", "星辰银行"),
    ("职业", "风控"),
    ("过敏原", "花生"),
    ("行动指引", "确认配料"),
    ("项目号", "XR-2049"),
    ("项目效果", "四成"),
    ("会议偏好", "下午"),
    ("住址", "沿江花园"),
]


def coverage(text: str) -> tuple[int, list[str]]:
    hit = [name for name, kw in PROBES if kw in text]
    missing = [name for name, kw in PROBES if kw not in text]
    return len(hit), missing


LIMITS = (78, 66, 54, 42, 30)


def report(label: str, text: str) -> None:
    n_hit, missing = coverage(text)
    lost = "、".join(missing) or "无"
    print(
        f"  {label}  {len(text)} 字符  {count_tokens(text)} token  {n_hit}/{len(PROBES)}  缺少 {lost}"
    )


def main() -> None:
    print("第 7 章实验二 · 逐轮检查八段原文是否还在")
    report("原文", "\n".join(ORIGINAL))
    fixed = shrinking = ORIGINAL
    for i, limit in enumerate(LIMITS, 1):
        fixed = [summarize_by_rule(fixed, max_chars=LIMITS[0])]
        shrinking = [summarize_by_rule(shrinking, max_chars=limit)]
        direct = summarize_by_rule(ORIGINAL, max_chars=limit)
        print(f"\n第 {i} 轮")
        report(f"固定 {LIMITS[0]}", fixed[0])
        report(f"递减组上限 {limit}", shrinking[0])
        print(f"  递减组与本轮从原文直接摘要逐字相同？{shrinking[0] == direct}")
        print(f"  递减组「{shrinking[0]}」")

    print(f"\n把上限放宽到 {LIMITS[0]} 字符")
    for label, source in [("沿用短摘要", shrinking), ("回到原文", ORIGINAL)]:
        text = summarize_by_rule(source, max_chars=LIMITS[0])
        report(label, text)
        print(f"  「{text}」")

    print("""
读法
  分母是八个指定子串，逐字匹配无法判断语义或否定。字符上限和 token 数分开看。
  第一轮在中文逗号或句号处切开每条原文。固定组随后保持不变。
  递减组第四轮截掉了「下午」的「午」，第五轮只剩「XR-2」。
  放宽上限后，原文能补回完整编号，短摘要不能。两者都没留下「确认配料」。
  这里把五条合并演示。库默认逐条归档，未测试大模型摘要。
""")


if __name__ == "__main__":
    main()
