"""练习库的结构回归，防止新题缺文件或总入口漏题。"""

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
