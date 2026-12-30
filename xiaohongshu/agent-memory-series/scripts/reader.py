# offline-ok
"""python3 scripts/reader.py [--check]

在系列目录把试读题和对应图卡合成一份可离线打开的 HTML。只用标准库，约一秒。
"""

import argparse
import re
from base64 import b64encode
from html import escape
from pathlib import Path

from make_cards import ROOT, Art, pages
from publish import PLAN

SOURCE = ROOT.parents[1] / "research/2026-12-xhs-science-writing.md"
TEMPLATE = Path(__file__).with_suffix(".html")
OUTPUT = ROOT / "outputs/reader.html"


def questions(source):
    section = source.partition("## 怎么知道读者读懂了\n")[2].split("\n## ", 1)[0]
    rows = [s for s in section.splitlines() if s.startswith("|")][2:]
    series = list(pages([]))
    if len(rows) != len(series):
        raise ValueError(f"试读题应有 {len(series)} 道，实有 {len(rows)} 道")
    for (n, _, post, cards), row in zip(series, rows, strict=True):
        fields = [s.strip() for s in row.strip("|").split("|")]
        if len(fields) != 4 or not all(fields) or not fields[1].endswith("？"):
            raise ValueError(f"第 {n:02} 篇缺少题目、理由或追问")
        link, question, answer, prompt = fields
        match = re.fullmatch(rf"\[{n:02} 篇图 (0[1-6])\]\(([^)]+)\)", link)
        if not match:
            raise ValueError(f"第 {n:02} 篇的篇号或图号有误")
        index, target = match.groups()
        card = cards[int(index) - 1]
        if (SOURCE.parent / target).resolve() != card.path:
            raise ValueError(f"第 {n:02} 篇图 {index} 应链接 {card.path.name}")
        svg = Art(card).render(n, int(index), post["栏目"])
        if card.path.read_bytes() != svg.encode():
            raise ValueError(f"{card.path.name} 与稿件不同，请先运行 make_cards.py")
        yield n, index, post["栏目"], question, answer, prompt, svg, card


def render(source):
    weeks = []
    articles = []
    for n, index, topic, question, answer, prompt, svg, card in questions(source):
        week = (n - 1) // 3 + 1
        if n % 3 == 1:
            weeks.append(
                f'<a href="#q{n:02}" aria-label="第 {week} 周"><span>第 </span>{week}周</a>'
            )
        previous = f'<a href="#q{n - 1:02}">← 上一题</a>' if n > 1 else ""
        following = (
            f'<a href="#q{n + 1:02}">下一题 →</a>' if n < 24 else '<a href="#q01">回到首题</a>'
        )
        image = b64encode(svg.encode()).decode("ascii")
        title = card.title.replace("<br>", "")
        lines = card.reading_lines()
        description = "\n".join([title, *lines, card.note])
        items = "".join(f"<li>{escape(line)}</li>" for line in lines)
        articles.append(f"""
<article id="q{n:02}" data-week="{week}" aria-labelledby="title{n}">
  <header><span>第 {week} 周　{escape(PLAN[week - 1][0])}</span>第 {n:02} 题 / 24</header>
  <h2 id="title{n}" tabindex="-1">{escape(question)}</h2>
  <figure>
    <img src="data:image/svg+xml;base64,{image}" alt="{escape(description)}" width="1080" height="1440">
    <div class="transcript" hidden>
      <h3>{escape(title)}</h3>
      <ul>{items}</ul>
      <p>{escape(card.note)}</p>
    </div>
    <figcaption>第 {n:02} 篇　{escape(topic)}　·　图 {index}</figcaption>
  </figure>
  <section aria-label="自查">
    <details>
      <summary>核对理由</summary>
      <p>{escape(answer)}</p>
      <aside><strong>再看一眼</strong>{escape(prompt)}</aside>
    </details>
    <footer>{previous}{following}</footer>
  </section>
</article>""")
    return (
        TEMPLATE.read_text(encoding="utf-8")
        .replace("<!--weeks-->", "".join(weeks))
        .replace("<!--questions-->", "\n".join(articles))
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = render(SOURCE.read_text(encoding="utf-8")).encode()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_bytes() != data:
            raise SystemExit("试读页缺失或有更新，请运行 python3 scripts/reader.py")
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_bytes(data)
    print("outputs/reader.html，24 道试读题。读法：先看图说出依据，再展开核对理由。")


if __name__ == "__main__":
    main()
