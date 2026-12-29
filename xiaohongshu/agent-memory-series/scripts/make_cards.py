"""Generate deterministic SVG Xiaohongshu cards with readable Chinese text."""

from html import escape
from pathlib import Path

OUT = Path(__file__).parents[1] / "images"
W, H = 1080, 1440
BLUE, NAVY, CORAL, PAPER, GRAY = "#3f7ef0", "#14181f", "#e87567", "#fbf8f1", "#687386"

SETS = {
    "01-why-memory": [
        ("封面", "Agent 为什么需要记忆？", "从失忆对话到可验证的记忆系统"),
        (
            "01",
            "没有记忆时",
            "每轮对话只看眼前的 prompt\n用户说过的话不会自动留下来\n重复提问，重复犯错",
        ),
        (
            "02",
            "记忆不是“把聊天全塞进去”",
            "写入：留下什么？\n检索：取回哪几条？\n更新：新旧事实冲突怎么办？\n删除：用户要求忘记时是否真删？",
        ),
        (
            "03",
            "最小接口只有 5 个动作",
            "add 写入\nsearch 检索\nupdate 更新\ndelete 删除\nall 调试与评测",
        ),
        (
            "04",
            "先跑通，再变复杂",
            "Buffer → Window → Vector → Graph → Time\n每一步都回答一个失败模式\n每一步都要测代价",
        ),
        (
            "总结",
            "记忆系统的第一原则",
            "候选证据 ≠ 最终答案\n把写入、检索、更新、删除和评测分开\n下一篇：相似度为什么会漏掉关键事实",
        ),
    ],
    "02-retrieval": [
        ("封面", "检索到了，就等于记住了吗？", "向量相似度也会漏掉关键事实"),
        ("01", "语义相似擅长什么？", "“我爱喝拿铁”\n能找到“我喜欢咖啡”\n\n它擅长改写和近义表达"),
        (
            "02",
            "它会在哪些地方失手？",
            "专有编号：XR-2049\n精确人名：Qian\n否定关系：不是 A\n时间条件：三个月前",
        ),
        (
            "03",
            "混合检索的真实做法",
            "dense 找语义\nBM25 找词面\nRRF 只看名次融合\n\n弱通道要设门槛，否则噪声也能进 top-k",
        ),
        (
            "04",
            "检索成本要一起看",
            "写入：embedding / 索引\n查询：编码 + top-k\n上下文：token 预算\n评测：recall、MRR、可答率",
        ),
        (
            "总结",
            "别问“哪个库最强”",
            "先画出你的查询类型\n再用自己的小评测集测\n下一篇：为什么时间戳不能只存一个",
        ),
    ],
    "03-time": [
        ("封面", "“我现在在哪工作？”", "时间记忆不能只看最后一条消息"),
        (
            "01",
            "记录时间 ≠ 生效时间",
            "今天说：下个月入职长风科技\nrecorded_at = 今天\nvalid_from = 下个月\n\n两个时间轴回答不同问题",
        ),
        (
            "02",
            "旧事实不能随手删除",
            "星辰银行：曾经是真的\n长风科技：后来才生效\n\n给旧事实盖 valid_to\n历史查询仍然有答案",
        ),
        (
            "03",
            "时序检索要问清楚 as_of",
            "现在在哪？→ 当前有效事实\n三个月前在哪？→ 指定时点\n来源是什么？→ provenance\n\n没有时点，答案无法审计",
        ),
        (
            "04",
            "时间模块的代价",
            "规则解析覆盖面窄\nLLM 抽取会出错、漏抽、花钱\n实体/事实更新要处理冲突\n删除还要级联清理派生数据",
        ),
        (
            "总结",
            "时间是记忆的一部分",
            "保存事实 + 生效区间 + 来源\n不要让模型自己猜哪条最新\n下一篇：图关系如何帮助多跳问题",
        ),
    ],
}


def card(path: Path, label: str, title: str, body: str, index: int, total: int) -> None:
    body_lines = []
    for paragraph in body.split("\n"):
        body_lines.extend([paragraph[i : i + 18] for i in range(0, len(paragraph), 18)] or [""])
    y = 565
    body_svg = ""
    for line in body_lines:
        body_svg += f'<text x="110" y="{y}" class="body">{escape(line)}</text>'
        y += 66
    decoration = (
        f'<rect x="760" y="170" width="170" height="170" rx="28" fill="{BLUE}" opacity=".95"/>'
        f'<circle cx="845" cy="255" r="24" fill="{CORAL}"/>'
        f'<path d="M785 375 C850 330 900 440 940 390" fill="none" stroke="{BLUE}" stroke-width="12" stroke-linecap="round"/>'
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect width="{W}" height="{H}" fill="{PAPER}"/>
  <rect x="36" y="36" width="{W - 72}" height="{H - 72}" rx="36" fill="none" stroke="{NAVY}" stroke-width="4"/>
  {decoration}
  <text x="110" y="145" class="label">AGENT-MEM  ·  图解连载</text>
  <text x="110" y="235" class="index">{escape(label)}</text>
  <text x="110" y="430" class="title">{escape(title)}</text>
  {body_svg}
  <line x1="110" y1="1215" x2="970" y2="1215" stroke="#d7d9df" stroke-width="3"/>
  <text x="110" y="1285" class="foot">从零开始学 Agent 记忆</text>
  <text x="900" y="1285" class="foot" text-anchor="end">{index:02d}/{total:02d}</text>
  <style>
    .label {{ font: 600 28px sans-serif; letter-spacing: 2px; fill: {GRAY}; }}
    .index {{ font: 700 54px sans-serif; fill: {BLUE}; }}
    .title {{ font: 800 62px sans-serif; fill: {NAVY}; }}
    .body {{ font: 400 38px sans-serif; fill: {NAVY}; }}
    .foot {{ font: 500 26px sans-serif; fill: {GRAY}; }}
  </style>
</svg>'''
    path.write_text(svg)


for slug, cards in SETS.items():
    for i, (label, title, body) in enumerate(cards, 1):
        card(OUT / f"{slug}-{i:02d}.svg", label, title, body, i, len(cards))

# Cover card references the generated raster background and overlays deterministic text.
(
    OUT / "01-why-memory-01-cover.svg"
).write_text("""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1440" viewBox="0 0 1080 1440">
<image href="cover-bg.png" width="1080" height="1440" preserveAspectRatio="xMidYMid slice"/>
<rect x="70" y="70" width="940" height="360" rx="30" fill="#14181f" opacity=".92"/>
<text x="120" y="155" fill="#9bbcff" font-family="sans-serif" font-size="30" font-weight="700">AGENT-MEM · 图解连载 01</text>
<text x="120" y="265" fill="white" font-family="sans-serif" font-size="72" font-weight="800">Agent 为什么需要记忆？</text>
<text x="120" y="345" fill="#e7ebf5" font-family="sans-serif" font-size="36">从失忆对话到可验证的记忆系统</text>
</svg>""")
