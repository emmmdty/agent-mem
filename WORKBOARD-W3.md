# WORKBOARD-W3

## 最新交接

- 本次轮换确认时间：2026-12-30 02:11（CST）
- 时间：2026-12-30 02:11（CST）
- 正在做什么：补齐测试脚本模块说明并增加离线文档字段回归。
- 已完成 + 关键证据：12 个 `test_ex*.py` 均包含运行命令、问题和预计耗时的模块 docstring，同时保留 `# offline-ok` 和独立 `__main__` 入口。`python3 exercises/run_all.py` 实测 12/12 通过，练习回归实测 56 passed。`uv run ruff check exercises tests/test_exercises_library.py`、`uv run ruff format --check exercises tests/test_exercises_library.py` 和 `git diff --check` 通过。提交后工作树应保持干净。
- 未决项：练习范围内无功能未决项。直接执行 `uv run pytest` 仍会命中全局 pytest 入口，仓库根目录未自动进入导入路径，交接中固定使用显式 `PYTHONPATH` 和 `python -m pytest` 命令。未创建 schedule/定时任务，也未启动远端实验。
- 明确下一步：继续只在 `exercises/`、`WORKBOARD-W3.md` 和 `tests/test_exercises_*.py` 范围内增量修改，优先审计题目文档与统一入口的一致性。每个增量复跑练习测试并小步提交。

## 练习清单

| 编号 | 练习 | 难度 | 覆盖章节 |
|---|---|---:|---|
| 01 | 最小记忆库 | 🟢 | 1、10 |
| 02 | 时间衰减 | 🟢 | 5、7 |
| 03 | 关系图检索 | 🟡 | 4 |
| 04 | 评测指标 | 🟡 | 10 |
| 05 | 窗口淘汰 | 🟢 | 2 |
| 06 | BM25 + RRF | 🟡 | 3 |
| 07 | 图 PPR | 🟡 | 4 |
| 08 | 双时间轴事实 | 🟡 | 5 |
| 09 | Agentic 更新 | 🟡 | 6 |
| 10 | 分层换页 | 🟡 | 7 |
| 11 | 技能与反思 | 🟡 | 8 |
| 12 | 安全回归与成本统计 | 🔴 | 10 |

## 范围与取舍

新练习全部是标准库离线小实现，刻意没有复制 `minimem/` 的完整依赖和接口。每题的 `ANSWER.md` 指向对应模块，并说明教学简化会遗漏什么。安全题同时保留投毒占比和成本统计，避免把总数扩到 13 题。
