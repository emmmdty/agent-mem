# WORKBOARD-W3

## 最新交接

- 本次轮换确认时间：2026-12-30 01:42（CST）
- 时间：2026-12-30 01:22（CST）
- 正在做什么：W3 练习库已完成，当前暂停开启新任务，等待席位轮换。
- 已完成 + 关键证据：练习从 4 组扩展到 12 组。新增 05–12，补齐 01–04 的 README、统一入口、结构回归和小红书/公众号链接。`python3 exercises/run_all.py` 实测 12/12 通过。`python3 -m pytest exercises tests/test_exercises_library.py -o addopts='' -q` 实测 47 passed。`uv run ruff check exercises tests/test_exercises_library.py` 与 `uv run ruff format --check exercises tests/test_exercises_library.py` 通过。starter/solution 公开 API AST 契约、README 字段、TODO、`# offline-ok` 和 Markdown 相对链接均有回归断言。最新提交为 `b4e24c9`、`b0c0069`、`bc2ea72`。
- 未决项：练习范围内无功能未决项。全仓 `uv run pytest -q` 仍受当前环境缺少 `networkx` 影响，既有 graph/temporal/base 测试收集失败。未创建 schedule/定时任务，也未启动远端实验。
- 明确下一步：席位轮换后先读取本文件和 `git status`。如需继续，只在 `exercises/`、`WORKBOARD-W3.md` 和 `tests/test_exercises_*.py` 范围内增量修改，复跑上述三类验证并小步提交。当前工作树应保持干净。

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
