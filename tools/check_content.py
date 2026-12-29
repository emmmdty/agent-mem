# offline-ok
"""python tools/check_content.py 在数秒内检查仓库内文稿的本地文件引用和 SVG 结构。

跳过外链、页内锚点和围栏代码。Markdown 链接按文件目录解析，Docsify 页面中
手写的 HTML 图片由浏览器相对站点根目录解析。此检查不测排版和网站可用性。
"""

from __future__ import annotations

import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LINK = re.compile(
    r"\[[^\]\n]*\]\(([^)\n]+)\)"
    r"""|<(?:img|a)\b[^>]*?\b(?:src|href)=["']([^"']+)"""
    r"|^ {0,3}\[[^\]\n]+\]:\s*(\S+)"
)
FENCE = re.compile(r"^ {0,3}(```+|~~~+)")


def references(page: Path):
    fence = ""
    for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = ""
            continue
        if marker:
            fence = marker[1]
            continue
        for match in LINK.finditer(line):
            raw = match[1] or match[2] or match[3]
            url = urlsplit(re.split(r"""\s+["']""", raw, maxsplit=1)[0].strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            base = page.parent
            if DOCS in page.parents and (match[2] or url.path.startswith("/")):
                base = DOCS
            yield number, base / unquote(url.path).lstrip("/")


def main() -> int:
    names = (
        subprocess.check_output(
            [
                "git",
                "ls-files",
                "-z",
                "--cached",
                "--others",
                "--exclude-standard",
                "--",
                "*.md",
                "*.svg",
            ],
            cwd=ROOT,
        )
        .decode()
        .split("\0")
    )
    pages = links = images = 0
    errors = []
    for name in filter(None, names):
        path = ROOT / name
        if any(
            part in {"legacy", "archive", "deprecated", "old"}
            or "_backup" in part
            or part.endswith(".bak")
            for part in Path(name).parts
        ):
            continue
        if not path.is_file():
            errors.append(f"{name} 文件缺失")
        elif path.suffix == ".md":
            pages += 1
            for line, target in references(path):
                links += 1
                if not target.resolve().is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{name}:{line} → {target.relative_to(ROOT)}")
        else:
            images += 1
            try:
                root = ET.parse(path).getroot()
                if root.tag != "{http://www.w3.org/2000/svg}svg":
                    errors.append(f"{name} SVG 根元素异常")
            except ET.ParseError as exc:
                errors.append(f"{name} {exc}")
    for error in errors:
        print(error)
    print(f"Markdown={pages} 本地引用={links} SVG={images} 错误={len(errors)}")
    print("读法：错误为 0 表示所查路径存在、SVG 结构可解析。外链、锚点与视觉效果需另验。")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
