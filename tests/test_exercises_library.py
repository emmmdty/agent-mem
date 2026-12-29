"""练习库的结构回归，防止新题缺文件或总入口漏题。"""

import ast
import importlib.util
import re
import subprocess
import sys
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
    for number in range(1, 13):
        starter = ROOT / f"{number:02d}_"
        directory = next(path for path in ROOT.iterdir() if path.name.startswith(starter.name))
        for filename in ("starter.py", "solution.py"):
            assert (directory / filename).read_text().splitlines()[0] == "# offline-ok"


def test_solution_scripts_keep_run_problem_and_duration_metadata():
    for solution in sorted(ROOT.glob("*/solution.py")):
        tree = ast.parse(solution.read_text())
        docstring = ast.get_docstring(tree) or ""
        for marker in ("运行：", "问题：", "预计耗时："):
            assert marker in docstring, f"{solution.parent.name} solution 缺少模块说明字段 {marker}"


def test_starter_scripts_keep_run_problem_and_duration_metadata():
    for starter in sorted(ROOT.glob("*/starter.py")):
        tree = ast.parse(starter.read_text())
        docstring = ast.get_docstring(tree) or ""
        for marker in ("运行：", "问题：", "预计耗时："):
            assert marker in docstring, f"{starter.parent.name} starter 缺少模块说明字段 {marker}"


def test_run_all_keeps_offline_runner_contract():
    runner = ROOT / "run_all.py"
    source = runner.read_text()
    assert source.splitlines()[0] == "# offline-ok"
    for marker in ("运行", "问题", "预计耗时", "读法"):
        assert marker in source


def test_run_all_executes_all_exercises():
    result = subprocess.run(
        [sys.executable, "exercises/run_all.py"],
        cwd=ROOT.parent,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "all exercises passed (12/12)" in result.stdout


def test_answers_reference_existing_minimem_modules():
    for answer in sorted(ROOT.glob("*/ANSWER.md")):
        references = re.findall(r"`(minimem/[A-Za-z0-9_./-]+\.py)`", answer.read_text())
        assert references, f"{answer.parent.name} ANSWER 缺少 minimem 实现对照"
        for reference in references:
            assert (ROOT.parent / reference).is_file(), f"{answer}: {reference} 不存在"


def test_exercises_readme_relative_links_exist():
    readme = (ROOT / "README.md").read_text()
    links = re.findall(r"\]\((\.\./[^)]+)\)", readme)
    assert links
    assert all((ROOT / link).resolve().exists() for link in links)


def test_exercises_readme_runs_cross_exercise_regression():
    readme = (ROOT / "README.md").read_text()
    assert "tests/test_exercises_invariants.py" in readme


def test_each_readme_run_command_targets_its_local_test():
    for readme in sorted(ROOT.glob("*/README.md")):
        match = re.search(r"运行：`python(?:3)? ([^`]+)`", readme.read_text())
        assert match, f"{readme.parent.name} README 缺少可执行的运行命令"
        target = ROOT.parent / match.group(1)
        assert target.is_file(), f"{readme.parent.name} 运行目标不存在：{target}"
        assert target.parent == readme.parent


def test_each_readme_run_command_executes():
    for readme in sorted(ROOT.glob("*/README.md")):
        match = re.search(r"运行：`python(?:3)? ([^`]+)`", readme.read_text())
        assert match
        target = ROOT.parent / match.group(1)
        result = subprocess.run(
            [sys.executable, target.name],
            cwd=readme.parent,
            check=False,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, (
            f"{readme.parent.name} README 命令失败\nstdout={result.stdout}\nstderr={result.stderr}"
        )


def test_all_starters_import_in_standard_library_environment():
    for starter in sorted(ROOT.glob("*/starter.py")):
        name = f"_exercise_starter_{starter.parent.name}"
        spec = importlib.util.spec_from_file_location(name, starter)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)


def test_each_exercise_test_has_standalone_main_guard():
    for test_file in sorted(ROOT.glob("*/test_ex*.py")):
        tree = ast.parse(test_file.read_text())
        has_main_guard = any(
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Compare)
            and isinstance(node.test.left, ast.Name)
            and node.test.left.id == "__name__"
            and any(
                isinstance(comparator, ast.Constant) and comparator.value == "__main__"
                for comparator in node.test.comparators
            )
            for node in tree.body
        )
        assert has_main_guard, f"{test_file} 缺少可独立运行的 __main__ 入口"


def test_exercise_test_scripts_declare_offline_mode():
    for test_file in sorted(ROOT.glob("*/test_ex*.py")):
        source = test_file.read_text()
        assert source.splitlines()[0] == "# offline-ok"
        for marker in ("运行：", "问题：", "预计耗时："):
            assert marker in source, f"{test_file} 缺少模块说明字段 {marker}"


def test_exercise_scripts_use_standard_library_only():
    stdlib = sys.stdlib_module_names
    for script in sorted(ROOT.glob("*/*.py")):
        tree = ast.parse(script.read_text())
        imported = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.extend(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.append(node.module.split(".")[0])
        unexpected = sorted({name for name in imported if name not in stdlib})
        assert not unexpected, f"{script} 引入了非标准库模块：{unexpected}"


def _public_api(source: str) -> dict[str, set[str]]:
    tree = ast.parse(source)
    api: dict[str, set[str]] = {
        node.name: set()
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        and not node.name.startswith("_")
    }
    for node in tree.body:
        if not isinstance(node, ast.ClassDef) or node.name.startswith("_"):
            continue
        api[node.name] = {
            child.name
            for child in node.body
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef))
            and not child.name.startswith("_")
        }
    return api


def _public_signatures(source: str) -> dict[str, str]:
    tree = ast.parse(source)
    signatures: dict[str, str] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith(
            "_"
        ):
            signatures[node.name] = ast.unparse(node.args)
        if not isinstance(node, ast.ClassDef) or node.name.startswith("_"):
            continue
        for child in node.body:
            if isinstance(
                child, (ast.FunctionDef, ast.AsyncFunctionDef)
            ) and not child.name.startswith("_"):
                signatures[f"{node.name}.{child.name}"] = ast.unparse(child.args)
    return signatures


def test_starter_public_api_is_present_in_solution():
    for directory in sorted(path for path in ROOT.iterdir() if path.is_dir()):
        starter_api = _public_api((directory / "starter.py").read_text())
        solution_api = _public_api((directory / "solution.py").read_text())
        assert set(starter_api) <= set(solution_api), directory.name
        for name, methods in starter_api.items():
            if methods:
                assert methods <= solution_api[name], f"{directory.name}: {name}"


def test_starter_public_signatures_match_solution():
    for directory in sorted(path for path in ROOT.iterdir() if path.is_dir()):
        starter = _public_signatures((directory / "starter.py").read_text())
        solution = _public_signatures((directory / "solution.py").read_text())
        assert starter == {name: solution[name] for name in starter}, directory.name
