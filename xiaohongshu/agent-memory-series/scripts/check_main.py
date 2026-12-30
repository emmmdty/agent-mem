# offline-ok
"""python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py [--since 上次提交号]

核对本地 main 的教材能否复现当前图卡、跨目录引用是否仍有效。
需要 Git 和教材 graph 依赖。CPU 数秒，不切换工作树，不访问远端。
"""

import argparse
import os
import re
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
    links = {}
    missing = []
    for folder in (ROOT.parent, ROOT, REPO / "research"):
        for page in sorted(folder.glob("*.md")):
            if not active(page.relative_to(REPO)):
                continue
            for line, target in references(page):
                path = target.resolve().relative_to(REPO)
                if not path.parts or path.parts[0] in {"xiaohongshu", "research"}:
                    continue
                source = f"{page.relative_to(REPO)}:{line}"
                links.setdefault(path, []).append(source)
                if path not in files:
                    missing.append(f"{source} → {path}")
    if missing:
        raise ValueError("main 缺少以下引用目标\n" + "\n".join(missing))
    return links


def commit_id(value):
    if not re.fullmatch(r"[0-9a-fA-F]{4,64}", value):
        raise argparse.ArgumentTypeError("请输入上次复核时打印的本地提交号")
    try:
        return git("rev-parse", "--verify", "--quiet", f"{value}^{{commit}}").decode().strip()
    except subprocess.CalledProcessError as exc:
        raise argparse.ArgumentTypeError(f"无法唯一定位本地提交 {value}") from exc


def review_changes(links, base, revision):
    targets = sorted(path for path in links if active(path))
    if not targets:
        return
    changed = git(
        "--literal-pathspecs",
        "diff",
        "--name-only",
        "--no-renames",
        "-z",
        base,
        revision,
        "--",
        *map(str, targets),
    )
    paths = {Path(s) for s in changed.decode().split("\0") if s}
    if not paths:
        print(f"相较 {base[:7]}，直接引用的文件均未变化。")
        return
    print(f"相较 {base[:7]}，有 {len(paths)} 个直接引用的文件变化，请按下列位置核读。")
    for path in sorted(paths):
        print(f"  {path}")
        for source in dict.fromkeys(links[path]):
            print(f"    {source}")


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", type=commit_id, metavar="提交号", help="对比上次复核的教材版本")
    args = parser.parse_args()
    revision = git("rev-parse", "--verify", "refs/heads/main^{commit}").decode().strip()
    files = {
        Path(p) for p in git("ls-tree", "-rz", "--name-only", revision).decode().split("\0") if p
    }
    links = check_links(files)
    count = sum(map(len, links.values()))
    print(
        f"本地 main {revision[:7]}，{count} 处跨目录引用，{len(links)} 个目标均存在。", flush=True
    )
    if args.since:
        review_changes(links, args.since, revision)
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
