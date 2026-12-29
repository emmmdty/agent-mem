# WORKBOARD-W3

## 最新交接

- 时间：2026-12-30 01:21（CST）
- 正在做什么：统一 12 题离线脚本声明，完成第十二轮验证。
- 已完成 + 证据命令：新增 05–12 八题，补齐 01–04 的 README，更新总入口和结构回归。`python3 exercises/run_all.py` 实测输出 `all exercises passed (12/12)`。`python3 -m pytest exercises tests/test_exercises_library.py -q` 实测 38 个测试通过。`uv run ruff check exercises tests/test_exercises_library.py` 与 `uv run ruff format --check exercises tests/test_exercises_library.py` 均通过。第二轮补链后 `python3 exercises/run_all.py` 仍为 12/12，`python3 -m pytest exercises tests/test_exercises_library.py -q` 仍为 38 个通过。第三轮为 `python3 exercises/06_hybrid_rrf/test_ex06.py` 通过，完整入口仍为 12/12，练习 pytest 为 41 个通过。额外用 importlib 导入 12 个 starter/solution，12 组均 `IMPORT PASS`。新增结构断言检查 README 的难度/预计/运行/提示字段、starter 的 TODO、05–12 的 `# offline-ok` 首行和总入口的 16 个相对链接。当前练习 pytest 为 47 个通过（`python3 -m pytest exercises tests/test_exercises_library.py -o addopts='' -q` 实测）。新增 AST 接口检查，确保每个 starter 的公开 API 都存在于 solution。11 题 starter 现已显式包含 distill 和 record_use TODO，08 题补上 history TODO，12 题 starter/solution 均声明 `# offline-ok`。全仓 `uv run pytest -q` 在收集阶段因当前环境缺少源码路径/可选依赖 `networkx` 失败，未改动其他目录。加上 `PYTHONPATH=.` 后仍只有既有 graph/temporal/base 测试因 `networkx` 缺失失败，练习相关测试不受影响。
- 未决项：无功能未决项。公众号目前只有一篇基础长文，README 明确标成待补，不虚构不存在的链接。06 题对双通道零命中返回空列表，并排除零分候选。04 题对空评测集和负 k 给出明确行为。08 题处理乱序事实，09 题避免同一批 note 重复反思。
- 下一步：保持工作树干净，等待集成或监督收尾。最终命令再次确认 12/12、47 个 pytest、ruff 全部通过。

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
