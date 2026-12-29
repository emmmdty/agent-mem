# offline-ok
"""python3 -B -m pytest -q scripts/test_check_main.py

从系列目录验证跨目录引用、快照取材和输出差异提示。CPU 约一秒，无需切换分支。
"""

from pathlib import Path

import check_main
import pytest


def test_missing_target_points_to_source_line():
    with pytest.raises(ValueError, match=r"01-why-memory.md:\d+ → minimem/buffer.py"):
        check_main.check_links(set())


def test_review_lists_each_source_once_for_changed_chapter(monkeypatch, capsys):
    chapter = Path("docs/chapter7/第七章 OS 式分层记忆与调度.md")
    other = Path("minimem/layered.py")
    links = {
        chapter: ["14-memory-tiers.md:44", "15-paging.md:48", "15-paging.md:48"],
        other: ["14-memory-tiers.md:44"],
        Path("docs/old/unused.md"): ["unused.md:2"],
    }

    def git(*args):
        assert args[args.index("--") - 2 :] == ("before", "after", "--", str(chapter), str(other))
        assert "--literal-pathspecs" in args and "-z" in args
        return f"{chapter}\0".encode()

    monkeypatch.setattr(check_main, "git", git)
    check_main.review_changes(links, "before", "after")
    output = capsys.readouterr().out
    assert str(chapter) in output and str(other) not in output
    assert output.count("14-memory-tiers.md:44") == output.count("15-paging.md:48") == 1


def test_no_direct_change(monkeypatch, capsys):
    monkeypatch.setattr(check_main, "git", lambda *args: b"")
    check_main.review_changes({Path("docs/README.md"): ["24-book-summary.md:42"]}, "abc1234", "def")
    assert "直接引用的文件均未变化" in capsys.readouterr().out


@pytest.mark.parametrize("bad", ["main", "--help", "aaa", "abc1..2345"])
def test_since_requires_commit_number(bad):
    with pytest.raises(check_main.argparse.ArgumentTypeError, match="本地提交号"):
        check_main.commit_id(bad)


def test_snapshot_uses_current_posts_and_only_active_python(monkeypatch, tmp_path):
    def git(*args):
        assert args[0] == "show"
        return args[1].encode()

    monkeypatch.setattr(check_main, "git", git)
    files = {
        Path("minimem/__init__.py"),
        Path("docs/chapter2/code/demo.py"),
        Path("docs/chapter2/code/demo_backup_v1.py"),
        Path("minimem/legacy/demo.py"),
        Path("minimem/demo.py.bak"),
        Path("other/docs/chapter2/code/demo.py"),
        Path("tools/demo.py"),
    }
    check_main.snapshot(tmp_path, "abc", files)
    for path in files:
        output = tmp_path / path
        if str(path) in {"minimem/__init__.py", "docs/chapter2/code/demo.py"}:
            assert output.read_text() == f"abc:{path}"
        else:
            assert not output.exists()
    copy = tmp_path / check_main.SERIES
    assert len(list(copy.glob("*.md"))) == 24
    assert (copy / "scripts/check_examples.py").read_bytes() == (
        check_main.ROOT / "scripts/check_examples.py"
    ).read_bytes()


def test_examples_load_snapshot_even_with_worktree_on_path(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHONPATH", str(check_main.REPO))
    with pytest.raises(ValueError, match="缺少教材源码"):
        check_main.examples(tmp_path)
    package = tmp_path / "minimem"
    package.mkdir()
    (package / "__init__.py").write_text("label = 'snapshot'")
    scripts = tmp_path / check_main.SERIES / "scripts"
    scripts.mkdir(parents=True)
    (scripts / "check_examples.py").write_text("import minimem; print(minimem.label)")
    assert check_main.examples(tmp_path).strip() == b"snapshot"


def test_compare_reports_changed_post_and_revision():
    result = b"01 same\n05 before\n"
    assert check_main.compare(result, result, "abc") == 2
    with pytest.raises(ValueError, match=r"(?s)main abc.*-05 before.*\+05 after"):
        check_main.compare(result, result.replace(b"before", b"after"), "abc")
