# WORKBOARD-W3

## 最新交接

- 时间：2026-12-30 01:09（CST）
- 正在做什么：12 题练习库已完成，正在做提交前的限定路径复核。
- 已完成 + 证据命令：新增 05–12 八题，补齐 01–04 的 README，更新总入口和结构回归。`python3 exercises/run_all.py` 实测输出 `all exercises passed (12/12)`。`python3 -m pytest exercises tests/test_exercises_library.py -q` 实测 38 个测试通过。`uv run ruff check exercises tests/test_exercises_library.py` 与 `uv run ruff format --check exercises tests/test_exercises_library.py` 均通过。全仓 `uv run pytest -q` 在收集阶段因当前环境缺少源码路径/可选依赖 `networkx` 失败，未改动其他目录。加上 `PYTHONPATH=.` 后仍只有既有 graph/temporal/base 测试因 `networkx` 缺失失败，练习相关测试不受影响。
- 未决项：提交前检查 diff 是否只落在 exercises、WORKBOARD-W3.md 和新增 tests/test_exercises_library.py。
- 下一步：完成限定路径 diff 审查，提交 `feat(exercises): expand beginner practice library`。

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
