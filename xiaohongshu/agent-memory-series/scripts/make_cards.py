# offline-ok
"""python3 xiaohongshu/agent-memory-series/scripts/make_cards.py [--check] [篇号 ...]

从稿件中的图解表生成 SVG，或用 --check 查漏图和漂移。全系列约一秒。
"""

from __future__ import annotations

import argparse
import re
from base64 import b64encode
from dataclasses import dataclass
from html import escape
from pathlib import Path
from unicodedata import east_asian_width
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "images"
BLUE, INK, PALE = "#3f7ef0", "#102849", "#e6efff"
TEXT, MUTED, RUST = "#184da7", "#465d78", "#a33c32"
WHITE, PAPER, PINK = "#ffffff", "#faf9f5", "#fbe6e1"
FONT = "Noto Sans CJK SC,Source Han Sans SC,Microsoft YaHei,sans-serif"


@dataclass(frozen=True)
class Card:
    path: Path
    kind: str
    title: str
    lines: list[str]
    note: str
    icons: tuple[str, ...] = ()

    def pairs(self):
        pairs = [tuple(line.split(" ↔ ")) for line in self.lines]
        if (
            len(pairs) != 3
            or len(set(pairs)) != 3
            or any(len(pair) != 2 or not all(s.strip() for s in pair) for pair in pairs)
            or any(len(set(side)) != 2 for side in zip(*pairs, strict=True))
        ):
            raise ValueError(f"{self.path.name} 连线图需要两种称呼、两个工号和三条不同的线")
        return pairs

    def reading_lines(self) -> list[str]:
        """纯文本没有列对齐，逐行补上表头，避免把相邻两格读作先后步骤。"""
        if self.kind == "连线":
            return [f"称呼“{name}”与工号 {code} 同句出现" for name, code in self.pairs()]
        if self.kind not in {"表格", "双刻度"}:
            return self.lines
        rows = [line.split(" → ") for line in self.lines]
        for j, row in enumerate(rows, 1):
            if len(row) != 3 or not all(s.strip() for s in row):
                raise ValueError(f"{self.path.name} {self.kind}第 {j} 行须有三列")
        headers = rows[0]
        return [
            "，".join(f"{head} {cell}" for head, cell in zip(headers, row, strict=True))
            for row in rows[1:]
        ]


def read_post(path: Path) -> tuple[dict[str, str], list[Card]]:
    sections = re.split(r"^## (.+)\n", path.read_text(encoding="utf-8"), flags=re.M)
    post = dict(zip(sections[1::2], (s.strip() for s in sections[2::2]), strict=True))
    post["标题"] = sections[0].strip().split("｜", 1)[1]
    for key in (
        "栏目",
        "正文",
        "封面文案",
        "发布顺序",
        "标签",
        "出处与延伸",
        "评论区问题",
        "图解脚本",
    ):
        if not post.get(key):
            raise ValueError(f"{path.name} 缺少 {key}")
    cards = []
    for i, row in enumerate(post["图解脚本"].splitlines()[2:], 1):
        link, kind, title, diagram, note = (part.strip() for part in row.strip("|").split("|"))
        suffix = "-cover" if path.stem == "01-why-memory" and i == 1 else ""
        target = IMG / f"{path.stem}-{i:02d}{suffix}.svg"
        if link != f"[{i:02d}](images/{target.name})":
            raise ValueError(f"{path.name} 图序有误 {link}")
        lines = diagram.split("<br>")
        icons = ()
        if i == 1 and kind == "封面":
            # “问·说过了”中的“问”只选择图标，读屏说明和发布文本只保留标签。
            parts = [line.partition("·") for line in lines]
            if any(not icon.strip() or not label.strip() for icon, _, label in parts):
                raise ValueError(f"{path.name} 封面每项需写 图标·标签")
            icons = tuple(icon.strip() for icon, _, _ in parts)
            lines = [label.strip() for _, _, label in parts]
        cards.append(Card(target, kind, title, lines, note, icons))
    if len(cards) != 6 or cards[0].kind not in ("封面", "插画封面") or cards[-1].kind != "清单":
        raise ValueError(f"{path.name} 需要封面、四张解说和清单")
    if cards[0].title.replace("<br>", "") != post["标题"] or cards[0].note != post["封面文案"]:
        raise ValueError(f"{path.name} 封面与标题或副题不一致")
    return post, cards


def width(s: str) -> float:
    # 中文引号属于东亚宽度 A，Chrome 用中文字体渲染时可占一整格。
    return sum(
        1
        if east_asian_width(c) in "WF" or c in "MW@→“”‘’·"
        else 0.69
        if c.isupper() or c.isdigit()
        else 0.56
        for c in s
    )


def scale_parts(label, value, where, span, gap):
    if not label.strip() or not re.fullmatch(r"[0-9]+/[0-9]+", value):
        raise ValueError(f"{where} 需写成 标签 → 次数/总数")
    num, den = map(int, value.split("/"))
    if den == 0 or num > den:
        raise ValueError(f"{where} 总数须为正，次数不能超过总数")
    block_width = span // den - gap
    if block_width <= 0:
        raise ValueError(f"{where} 格数过多，色块宽度须为正")
    return num, den, block_width


class Art:
    def __init__(self, card: Card):
        self.card = card
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1440" viewBox="0 0 1080 1440" font-family="{FONT}" xml:lang="zh-CN" role="img">',
            "<title>" + escape(card.title.replace("<br>", "")) + "</title>",
            "<desc>" + escape("。".join([*card.reading_lines(), card.note])) + "</desc>",
        ]
        self.rect(0, 0, 1080, 1440, PAPER, 0)

    def rect(self, x, y, w, h, color, r=24):
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'
        )

    def line(self, x, y, end, bottom, color=BLUE, stroke=6):
        self.parts.append(
            f'<path d="M{x} {y} L{end} {bottom}" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round"/>'
        )

    def circle(self, x, y, r, color):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def text(self, x, y, s, size, limit, color=INK, bold=500, anchor="start"):
        sz = min(size, int(limit / max(0.01, width(s))))
        if sz < min(size, 40) or not s:
            raise ValueError(f"{self.card.path.name} 字号 {sz} 太小，精简「{s}」")
        self.parts.append(
            f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{bold}" text-anchor="{anchor}" fill="{color}">{escape(s)}</text>'
        )

    def header(self, n, i, topic):
        self.rect(70, 68, 20, 43, BLUE, 6)
        self.text(110, 104, f"记忆图解   /   {n:02}   {topic}", 36, 650, INK, 700)
        self.text(1008, 104, f"{i:02}  /  06", 34, 210, MUTED, 600, "end")
        for j in range(6):
            self.rect(72 + j * 158, 140, 146, 7, BLUE if j < i else "#cedaec", 3)

    def cover(self, n):
        a, b = self.card.title.split("<br>")
        self.text(70, 330, a, 104, 940, INK, 900)
        self.text(70, 470, b, 104, 940, TEXT, 900)
        self.text(73, 585, self.card.note, 49, 934, MUTED)
        if self.card.kind == "插画封面":
            self.scene(n)
        else:
            self.steps()
        self.text(72, 1330, "从零开始学 Agent 记忆", 38, 650, INK, 700)
        self.text(1008, 1330, "向左滑动  →", 36, 300, TEXT, 700, "end")

    def scene(self, n):
        # 嵌入 JPEG，让离线预览、单独分享和 rsvg-convert 使用同一份图。
        path = IMG / "scenes" / f"{n:02}.jpg"
        data = path.read_bytes()
        if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
            raise ValueError(f"封面插画需要完整的 JPEG：{path}")
        self.parts.append(
            '<image x="70" y="645" width="940" height="470" '
            'xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'xlink:href="data:image/jpeg;base64,{b64encode(data).decode()}"/>'
        )
        self.rect(70, 1115, 940, 112, INK, 0)
        for j, label in enumerate(self.card.lines):
            x = 228 + j * 312
            self.text(x, 1187, label, 48, 246, WHITE, 700, "middle")
            if j:
                self.text(x - 156, 1187, "→", 48, 60, "#99beff", 700, "middle")

    def steps(self):
        self.rect(70, 695, 940, 513, INK, 40)
        self.line(215, 917, 865, 917, "#99beff", 7)
        for j, (icon, label) in enumerate(zip(self.card.icons, self.card.lines, strict=True)):
            x = 225 + j * 315
            if j:
                self.line(x - 176, 899, x - 154, 917, WHITE)
                self.line(x - 176, 935, x - 154, 917, WHITE)
            self.circle(x, 917, 102, BLUE if j == 1 else "#243f66")
            self.symbol(x, 917, icon)
            self.text(x, 1112, label, 50, 275, WHITE, 700, "middle")

    def symbol(self, x, y, icon):
        if icon == "查":
            self.circle(x - 12, y - 11, 44, WHITE)
            self.circle(x - 12, y - 11, 34, INK)
            self.line(x + 21, y + 22, x + 56, y + 57, WHITE, 12)
        elif icon == "时":
            self.circle(x, y, 57, WHITE)
            self.line(x, y, x, y - 35, INK, 10)
            self.line(x, y, x + 26, y + 13, INK, 10)
        elif icon == "图":
            for a, b, c, d in [(-46, 36, 0, -41), (0, -41, 48, 36), (-46, 36, 48, 36)]:
                self.line(x + a, y + b, x + c, y + d, WHITE, 8)
                self.circle(x + a, y + b, 20, WHITE)
        elif icon == "锁":
            self.circle(x, y - 20, 36, WHITE)
            self.circle(x, y - 20, 24, INK)
            self.rect(x - 48, y - 9, 96, 67, WHITE, 10)
            self.circle(x, y + 22, 11, INK)
        elif icon == "问":
            self.rect(x - 60, y - 48, 120, 90, WHITE, 23)
            self.parts.append(f'<path d="M{x - 33} {y + 35}v28l36 -28Z" fill="white"/>')
            for dx in [-30, 0, 30]:
                self.circle(x + dx, y - 3, 7, INK)
        elif icon == "表":
            for j, h in enumerate([49, 107, 76]):
                self.rect(x - 53 + j * 40, y + 52 - h, 25, h, WHITE, 4)
        elif icon == "纸":
            self.rect(x - 46, y - 58, 92, 116, WHITE, 9)
            for j in range(3):
                self.line(
                    x - 23, y - 24 + j * 24, x + (10 if j == 2 else 24), y - 24 + j * 24, INK, 7
                )
        elif icon == "对":
            self.line(x - 49, y, x - 14, y + 35, WHITE, 15)
            self.line(x - 14, y + 35, x + 53, y - 35, WHITE, 15)
        elif icon == "错":
            for d in [-1, 1]:
                self.line(x - 37, y + 37 * d, x + 37, y - 37 * d, "#ffc6bd", 15)
        else:
            raise ValueError(icon)

    def table(self, rows):
        for j, row in enumerate(rows):
            y = 366 + j * 190
            fill = INK if j == 0 else PALE if j % 2 else WHITE
            self.rect(70, y, 940, 174, fill, 18)
            for k, value in enumerate(row):
                x = 228 + k * 312
                color = WHITE if j == 0 else TEXT if k == 0 else INK
                self.text(x, y + 106, value, 52 if j == 0 else 60, 282, color, 700, "middle")

    def paired_scales(self, rows):
        self.rect(70, 357, 940, 100, INK, 18)
        for x, heading in zip((166, 444, 816), rows[0], strict=True):
            self.text(x, 424, heading, 46, 240, WHITE, 700, "middle")
        for j, (label, *cells) in enumerate(rows[1:], 1):
            y = 470 + (j - 1) * 134
            self.rect(70, y, 940, 124, WHITE if j % 2 else PALE, 16)
            self.text(166, y + 78, label, 43, 170, INK, 700, "middle")
            for x, cell, color in zip((288, 660), cells, (TEXT, RUST), strict=True):
                limit, _, value = cell.rpartition(" ")
                where = f"{self.card.path.name} 双刻度第 {j + 1} 行「{cell}」"
                num, den, block = scale_parts(limit, value, where, 320, 8)
                self.text(x, y + 56, limit, 41, 192, INK, 600)
                self.text(x + 312, y + 56, value, 46, 112, color, 800, "end")
                for k in range(den):
                    self.rect(
                        x + 320 * k // den, y + 77, block, 26, color if k < num else "#d5deea", 6
                    )

    def connections(self):
        pairs = self.card.pairs()
        names, codes = zip(*pairs, strict=True)
        left = dict(zip(dict.fromkeys(names), (584, 920), strict=True))
        right = dict(zip(dict.fromkeys(codes), (584, 920), strict=True))
        for name, code in pairs:
            self.line(383, left[name], 697, right[code], BLUE, 12)
        for x, title, nodes in [(239, "称呼", left), (841, "工号", right)]:
            self.text(x, 413, title, 48, 260, MUTED, 700, "middle")
            for label, y in nodes.items():
                self.rect(x - 148, y - 95, 296, 190, INK, 36)
                self.text(x, y + 23, label, 70, 255, WHITE, 800, "middle")

    def diagram(self):
        kind = self.card.kind
        rows = [s.split(" → ") for s in self.card.lines]
        self.text(70, 285, self.card.title, 73, 940, INK, 800)
        if kind == "表格":
            self.table(rows)
        elif kind == "双刻度":
            self.paired_scales(rows)
        elif kind == "连线":
            self.connections()
        elif kind == "对照":
            for j, (label, value, reason) in enumerate(rows):
                y = 368 + j * 366
                self.rect(70, y, 940, 332, PALE if j == 0 else "#e4eee9")
                self.text(116, y + 77, label, 42, 840, TEXT if not j else "#165847", 700)
                self.text(116, y + 182, value, 64, 840, INK, 800)
                self.text(116, y + 274, reason, 45, 840, MUTED)
        elif kind == "刻度":
            for j, line in enumerate(self.card.lines):
                label, _, value = line.partition(" → ")
                where = f"{self.card.path.name} 刻度第 {j + 1} 行「{line}」"
                num, den, block_width = scale_parts(label, value, where, 924, 10)
                y = 453 + j * 244
                self.text(77, y, label, 50, 650, INK, 700)
                self.text(1000, y, value, 62, 240, TEXT, 800, "end")
                for k in range(den):
                    self.rect(
                        78 + 924 * k // den,
                        y + 45,
                        block_width,
                        61,
                        BLUE if k < num else "#d5deea",
                        9,
                    )
        elif kind in ("流程", "时间"):
            self.line(130, 464, 130, 960, BLUE, 7)
            for j, (label, detail) in enumerate(rows):
                y = 465 + j * 249
                self.circle(130, y, 48, BLUE)
                if kind == "时间":
                    self.circle(130, y, 29, WHITE)
                    self.circle(130, y, 14, TEXT)
                else:
                    self.text(130, y + 15, str(j + 1), 43, 85, WHITE, 800, "middle")
                self.text(223, y - 8, label, 58, 786, TEXT, 800)
                self.text(223, y + 76, detail, 46, 786, INK)
                if j < 2:
                    self.line(112, y + 130, 130, y + 150)
                    self.line(148, y + 130, 130, y + 150)
        elif kind in ("判别", "清单"):
            for j, (label, detail) in enumerate(rows):
                y = 380 + j * 244
                self.rect(70, y, 940, 211, WHITE)
                if kind == "清单":
                    self.rect(104, y + 66, 78, 78, PALE, 16)
                    self.line(121, y + 105, 138, y + 122, TEXT, 8)
                    self.line(138, y + 122, 165, y + 89, TEXT, 8)
                    self.text(222, y + 83, label, 50, 747, TEXT, 800)
                    self.text(222, y + 159, detail, 45, 749, INK)
                else:
                    self.rect(70, y, 287, 211, PALE)
                    self.text(214, y + 122, label, 49, 252, TEXT, 800, "middle")
                    self.text(390, y + 122, detail, 46, 590, INK, 600)
        elif kind == "纠错":
            for j, (label, detail) in enumerate(rows):
                y = 374 + j * 243
                self.rect(70, y, 940, 213, [PINK, WHITE, PALE][j])
                self.text(115, y + 79, label, 42, 835, [RUST, MUTED, TEXT][j], 700)
                self.text(115, y + 161, detail, 51, 835, INK, 700)
        else:
            raise ValueError(kind)
        self.rect(70, 1177, 940, 177, INK, 27)
        self.text(540, 1282, self.card.note, 46, 861, WHITE, 700, "middle")

    def render(self, n, i, topic):
        self.header(n, i, topic)
        if len(self.card.lines) != {"对照": 2, "表格": 4, "双刻度": 6}.get(self.card.kind, 3):
            raise ValueError(self.card.path)
        if i == 1:
            self.cover(n)
        else:
            self.diagram()
        return "\n".join([*self.parts, "</svg>", ""])


def pages(numbers):
    posts = sorted(ROOT.glob("[0-9][0-9]-*.md"))
    if [int(p.name[:2]) for p in posts] != list(range(1, 25)):
        raise ValueError("检查 01 至 24 篇的编号")
    for n, path in enumerate(posts, 1):
        if not numbers or n in numbers:
            yield n, path, *read_post(path)


def main(first=1):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="*", type=int, choices=range(1, 25))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    targets = {}
    for n, _, post, cards in pages(args.numbers or list(range(first, 25))):
        for i, card in enumerate(cards, 1):
            svg = Art(card).render(n, i, post["栏目"])
            ET.fromstring(svg)
            targets[card.path] = svg.encode()
    if not args.numbers and first == 1 and (extra := set(IMG.glob("*.svg")) - targets.keys()):
        raise ValueError(f"未引用 SVG {extra}")
    for path, data in targets.items():
        if path.exists() and path.read_bytes() == data:
            continue
        if args.check:
            raise ValueError(f"图片缺失或与稿件不符 {path}")
        path.write_bytes(data)
    print(f"SVG {len(targets)} 张。读法：已核对稿件图序、字号下限与 XML，版面另看缩图。")


if __name__ == "__main__":
    main()
