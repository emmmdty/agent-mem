# offline-ok
"""python3 xiaohongshu/agent-memory-series/scripts/publish.py [--png] [--check]

从同一份稿件生成日历和可复制的发布稿。--png 另需 rsvg-convert 和思源黑体，
导出完整图包、逐篇纯文本与 ZIP，约半分钟。--check 只核对，不写文件。
"""

from __future__ import annotations

import argparse
import re
import struct
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from make_cards import ROOT, pages

OUT = ROOT / "outputs"
PLAN = [
    ("先找到证据", "交换点餐记录的写入顺序，核对工单编号和入职时间。"),
    ("追一条记录", "多看一条取件点，再把同一句话换位置、换说法，最后查工单分词。"),
    ("排查搜索错误", "手算两榜，再查缺失的关系和同名节点。"),
    ("追查旧信息", "分清失效和清理，沿来源回查，最后检查旧笔记的改动。"),
    ("给记忆留位置", "用糖度测试写入范围，用周报和项目号测试换页。"),
    ("复用与撤回", "用导表反例查技能边界，判断什么时候复盘、什么时候查目录。"),
    ("检验回答", "先核对回答依据，再让两个账号各存一条记录，分开查、改、删。"),
    ("选型与复盘", "清理商家建议时保留单次要求，比较检索开销，最后回面馆验撤回。"),
]
CALENDAR = """# 八周连载日历

每周三篇，顺序按周一、周三、周五排。这里是编辑建议，没有设定时发送。停更后从下一篇接续即可。

[复制全部发布稿](PUBLISH.md) · [按问题找入口](README.md)

| 周次 | 本周问题 | 周一 | 周三 | 周五 |
|---|---|---|---|---|
"""
PACK = """# 24 篇发布包

从下方复制标题和正文。每篇都按顺序列出六张 SVG 母版，点图号预览。实际发图用 [导出命令](README.md) 生成的 PNG，文件夹名见每篇。正文已经带问题和标签，出处留给编辑核查。发布前按平台当时的提示声明 AI 辅助创作。

[回到八周日历](CALENDAR.md)
"""


def caption(post):
    note = "资料见《从零开始学 Agent 记忆》" + "、".join(
        re.findall(r"\[(第 \d+ 章)\]", post["出处与延伸"]) or ["全书导读"]
    )
    if "A-MEM" in post["标题"] + post["正文"]:
        note += "，另参见 A-MEM（arXiv 2502.12110）"
    return "\n\n".join([post["正文"], post["评论区问题"], note + "。", post["标签"]])


def documents(series):
    calendar = CALENDAR
    pack = PACK
    links = []
    for n, path, post, cards in series:
        title = post["标题"]
        folder = path.stem
        page = f"agent-memory-series/{path.name}"
        links.append(f"[{n:02} {title}]({page})")
        if len(links) == 3:
            week = n // 3
            calendar += f"| {week} | {PLAN[week - 1][0]} | " + " | ".join(links) + " |\n"
            links = []
        previews = " · ".join(
            f"[{i:02}](agent-memory-series/images/{c.path.name})" for i, c in enumerate(cards, 1)
        )
        pack += f"""
## {n:02} {title}

[稿件与出处]({page}) · {previews}

图包 `{folder}/01.png` 至 `06.png`

```text
{title}
```

```text
{caption(post)}
```
"""
    calendar += "\n## 每周复盘\n\n" + "\n".join(
        f"{w}. **{heading}**　{note}" for w, (heading, note) in enumerate(PLAN, 1)
    )
    calendar += """

复盘时固定观察时长，记录实际可见的阅读量、收藏数和读者具体卡住的图号。样本少时先收集错例。平台曝光和题材会变，单篇数据不足以证明某个标题带来涨粉。整理留言时用虚构例子替换私密内容。
"""
    return {"PUBLISH.md": pack, "CALENDAR.md": calendar}


def validate_png(data: bytes):
    if (
        data[:8] != b"\x89PNG\r\n\x1a\n"
        or data[16:24] != struct.pack(">II", 1080, 1440)
        or data[-8:-4] != b"IEND"
    ):
        raise ValueError("要求完整的 1080 × 1440 PNG")


def export(series, check):
    folder = OUT / "publish"
    archive = OUT / "agent-memory-series.zip"
    if not check:
        families = subprocess.check_output(["fc-list", ":lang=zh", "family"], text=True)
        if not any(
            x in families for x in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei"]
        ):
            raise RuntimeError("需安装 Noto Sans CJK SC 等中文字体")
        folder.mkdir(parents=True, exist_ok=True)
    entries = []
    for _, path, post, cards in series:
        directory = folder / path.stem
        if not check:
            directory.mkdir(exist_ok=True)
        files = {
            "标题.txt": post["标题"],
            "正文.txt": caption(post),
            "图文对照.txt": "\n\n".join(
                f"{i:02} {c.title.replace('<br>', '')}\n"
                + "\n".join(c.reading_lines())
                + f"\n{c.note}"
                for i, c in enumerate(cards, 1)
            ),
        }
        for name, body in files.items():
            p = directory / name
            data = (body + "\n").encode()
            if check:
                if p.read_bytes() != data:
                    raise ValueError(p)
            else:
                p.write_bytes(data)
            entries.append(p)
        for i, c in enumerate(cards, 1):
            p = directory / f"{i:02}.png"
            data = subprocess.check_output(["rsvg-convert", str(c.path)])
            validate_png(data)
            if check:
                if p.read_bytes() != data:
                    raise ValueError(f"需重新出图 {p}")
            else:
                p.write_bytes(data)
            entries.append(p)
    if not check:
        with ZipFile(archive.with_suffix(".part"), "w") as z:
            for p in entries:
                z.writestr(
                    ZipInfo(p.relative_to(folder).as_posix()),
                    p.read_bytes(),
                    compress_type=ZIP_DEFLATED,
                )
        archive.with_suffix(".part").replace(archive)
    with ZipFile(archive) as z:
        if z.namelist() != [p.relative_to(folder).as_posix() for p in entries]:
            raise ValueError("压缩包目录有误")
        for p in entries:
            if z.read(p.relative_to(folder).as_posix()) != p.read_bytes():
                raise ValueError(p)
    print(f"{archive.name} 共 {len(entries)} 个文件，含 {len(series) * 6} 张 PNG。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--png", action="store_true")
    args = parser.parse_args()
    subprocess.run([sys.executable, str(ROOT / "scripts/make_cards.py"), "--check"], check=True)
    series = list(pages([]))
    for name, content in documents(series).items():
        path = ROOT.parent / name
        if args.check:
            if path.read_bytes() != content.encode():
                raise ValueError(f"稿件有更新，请重建 {name}")
        else:
            path.write_bytes(content.encode())
    if args.png:
        export(series, args.check)
    print("读法：日历、发布稿与 24 篇源文件一致。PNG 和 ZIP 只在 --png 时处理。")


if __name__ == "__main__":
    main()
