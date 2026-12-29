# offline-ok
"""python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py

核对本地 main 的教材能否复现当前图卡、跨目录引用是否仍有效。
需要 Git 和教材 graph 依赖。CPU 数秒，不切换工作树，不访问远端。
"""

import os
import subprocess
import sys
from difflib import unified_diff
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

from make_cards import ROOT

REPO = ROOT.parents[1]
SERIES = ROOT.relative_to(REPO)
EXCLUDED = {"legacy", "archive", "deprecated", "old"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)


def active(path):
    return not any(
        part in EXCLUDED or "_backup" in part or part.endswith(".bak") for part in path.parts
    )


def check_links(files):
    references = run_path(str(REPO / "tools/check_content.py"))["references"]
    links = []
    missing = []
    for folder in (ROOT.parent, ROOT, REPO / "research"):
        for page in sorted(folder.glob("*.md")):
            if not active(page.relative_to(REPO)):
                continue
            for line, target in references(page):
                path = target.resolve().relative_to(REPO)
                if not path.parts or path.parts[0] in {"xiaohongshu", "research"}:
                    continue
                links.append(path)
                if path not in files:
                    missing.append(f"{page.relative_to(REPO)}:{line} → {path}")
    if missing:
        raise ValueError("main 缺少以下引用目标\n" + "\n".join(missing))
    return len(links), len(set(links))


def snapshot(folder, revision, files):
    # 只取教材 Python 源码。稿件和实验脚本始终取自当前工作树。
    for path in sorted(files):
        if path.suffix != ".py" or not active(path):
            continue
        if path.parts[0] == "minimem" or (
            path.parts[0] == "docs" and path.match("docs/chapter*/code/*.py")
        ):
            target = folder / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(git("show", f"{revision}:{path.as_posix()}"))
    destination = folder / SERIES
    (destination / "scripts").mkdir(parents=True)
    for path in [
        *ROOT.glob("[0-9][0-9]-*.md"),
        ROOT / "scripts/check_examples.py",
        ROOT / "scripts/make_cards.py",
    ]:
        if active(path.relative_to(REPO)):
            (destination / path.relative_to(ROOT)).write_bytes(path.read_bytes())


def examples(folder):
    if not (folder / "minimem/__init__.py").is_file():
        raise ValueError(f"{folder} 缺少教材源码")
    # 先将相对依赖路径转换为绝对路径，进入快照后不再从原工作树加载教材。
    dependencies = (Path(p).resolve() for p in os.getenv("PYTHONPATH", "").split(os.pathsep) if p)
    paths = [folder, *(p for p in dependencies if p != REPO)]
    return subprocess.check_output(
        [sys.executable, "-B", str(SERIES / "scripts/check_examples.py")],
        cwd=folder,
        env={**os.environ, "PYTHONPATH": os.pathsep.join(map(str, paths))},
    )


def compare(local, other, revision):
    if local != other:
        diff = unified_diff(
            local.decode().splitlines(keepends=True),
            other.decode().splitlines(keepends=True),
            fromfile="当前工作树",
            tofile=f"main {revision[:7]}",
        )
        raise ValueError("复算输出有差异\n" + "".join(diff))
    return len(local.splitlines())


def main():
    revision = git("rev-parse", "--verify", "refs/heads/main^{commit}").decode().strip()
    files = {
        Path(p) for p in git("ls-tree", "-rz", "--name-only", revision).decode().split("\0") if p
    }
    links, targets = check_links(files)
    print(f"本地 main {revision[:7]}，{links} 处跨目录引用，{targets} 个目标均存在。", flush=True)
    output = ROOT / "outputs"
    output.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output) as tmp:
        folder = Path(tmp)
        snapshot(folder, revision, files)
        count = compare(examples(REPO), examples(folder), revision)
    print(
        f"24 篇复算输出 {count} 行一致。读法：同一批稿件分别用工作树和本地 main 的教材运行，未测试远端或真实模型。"
    )


if __name__ == "__main__":
    main()
