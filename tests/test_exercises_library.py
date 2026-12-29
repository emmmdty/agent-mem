"""练习库的结构回归，防止新题缺文件或总入口漏题。"""

import re
from pathlib import Path

ROOT = Path(__file__).parents[1] / "exercises"
REQUIRED = {"README.md", "starter.py", "solution.py", "ANSWER.md"}


def test_every_exercise_has_required_files():
    directories = sorted(path for path in ROOT.iterdir() if path.is_dir())
    assert len(directories) == 12
    for directory in directories:
        assert {path.name for path in directory.iterdir()} >= REQUIRED
        assert list(directory.glob("test_ex*.py"))


def test_run_all_discovers_every_exercise():
    tests = sorted(ROOT.glob("*/test_ex*.py"))
    assert len(tests) == 12
    assert [path.parent.name for path in tests] == [
        f"{number:02d}_" + name
        for number, name in [
            (1, "minimal_store"),
            (2, "time_decay"),
            (3, "graph_retrieval"),
            (4, "metrics"),
            (5, "window_eviction"),
            (6, "hybrid_rrf"),
            (7, "graph_ppr"),
            (8, "temporal_facts"),
            (9, "agentic_update"),
            (10, "layered_paging"),
            (11, "skill_reflection"),
            (12, "security_regression"),
        ]
    ]


def test_readmes_and_starters_keep_course_contract():
    for directory in sorted(path for path in ROOT.iterdir() if path.is_dir()):
        readme = (directory / "README.md").read_text()
        starter = (directory / "starter.py").read_text()
        for marker in ("难度", "预计", "运行", "提示"):
            assert marker in readme, f"{directory.name} README 缺少 {marker}"
        assert "TODO" in starter, f"{directory.name} starter 缺少 TODO"


def test_new_scripts_declare_offline_mode():
    for number in range(5, 13):
        starter = ROOT / f"{number:02d}_"
        directory = next(path for path in ROOT.iterdir() if path.name.startswith(starter.name))
        for filename in ("starter.py", "solution.py"):
            assert (directory / filename).read_text().splitlines()[0] == "# offline-ok"


def test_exercises_readme_relative_links_exist():
    readme = (ROOT / "README.md").read_text()
    links = re.findall(r"\]\((\.\./[^)]+)\)", readme)
    assert links
    assert all((ROOT / link).resolve().exists() for link in links)
