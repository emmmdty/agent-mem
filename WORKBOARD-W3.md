# WORKBOARD-W3

## 最新交接

- 本次轮换确认时间：2026-12-30 01:57（CST）
- 时间：2026-12-30 01:57（CST）
- 正在做什么：用临时图依赖完成全仓测试验收并刷新可复现命令。
- 已完成 + 关键证据：`MemoryStore.delete`、`LayeredStore.promote` 和 `SkillBook.record_use` 均按对象身份校验，避免外部同值对象被误接受。`python3 exercises/run_all.py` 实测 12/12 通过，练习回归实测 53 passed。`PYTHONPATH=. uv run --with pytest --with 'networkx>=3.2' --with 'scipy>=1.11' python -m pytest --maxfail=1 -ra` 实测 415 passed。仓库级 `uv run ruff check .`、`uv run ruff format --check .`、`python3 tools/check_content.py` 和 `git diff --check` 均通过，内容检查报告 Markdown=86、本地引用=153、SVG=154、错误=0。最终工作树干净。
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
