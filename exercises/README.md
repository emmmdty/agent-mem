# MiniMem 动手练习

这些题目只用 Python 标准库，离线可跑，不需要 API Key、网络或 GPU。每题目录都有 `README.md`、带 TODO 的 `starter.py`、完整的 `solution.py`、解析和自动断言。先打开 starter 自己写，再看 solution。

## 一次跑完

```bash
python3 exercises/run_all.py
python3 -m pytest exercises tests/test_exercises_library.py tests/test_exercises_invariants.py -q
```

`run_all.py` 只执行每题自己的 `test_ex*.py`，不会偷偷调用网络服务。测试输出里的 `PASS` 是本机脚本断言通过，不代表生产系统已经具备同样的性能或安全性。

第二条命令还会运行跨题不变式回归，检查用户隔离、预算、时间轴、分层容量和安全指标等边界。

## 学习顺序与难度地图

| 顺序 | 练习 | 难度 | 解决的问题 | 教材章节 |
|---|---|---:|---|---|
| 01 | 最小记忆库 | 🟢 | CRUD 与用户隔离 | 第 1、10 章 |
| 02 | 时间衰减 | 🟢 | “最近”如何评分 | 第 5、7 章 |
| 03 | 关系图检索 | 🟡 | BFS 多跳 | 第 4 章 |
| 04 | 评测指标 | 🟡 | recall@k、MRR、拒答 | 第 10 章 |
| 05 | 窗口淘汰 | 🟢 | recent、sink、pinned | 第 2 章 |
| 06 | BM25 + RRF | 🟡 | 专有名词与混合检索 | 第 3 章 |
| 07 | 图 PPR | 🟡 | 分数沿关系传播 | 第 4 章 |
| 08 | 双时间轴事实 | 🟡 | 生效、失效和历史查询 | 第 5 章 |
| 09 | Agentic 更新 | 🟡 | ADD、UPDATE、NOOP、反思 | 第 6 章 |
| 10 | 分层换页 | 🟡 | core、recall、archival | 第 7 章 |
| 11 | 技能与反思 | 🟡 | trigger、成功率、阈值 | 第 8 章 |
| 12 | 安全回归 | 🔴 | 投毒占比与成本统计 | 第 10 章 |

## 分层读法

- **刚开始学**：做 01、02、05，熟悉数据结构、预算和可解释公式。
- **会写 Python**：做 03、06、07、08，把队列、排名和时间条件补全。
- **想做工程设计**：做 09、10、11、12，重点看 `ANSWER.md` 里的失败边界、成本和审计。

## 配套内容

练习和发布稿件使用同一组例子，先做代码再读卡片会更容易发现取舍。

| 练习 | 小红书卡片 | 公众号长文 |
|---|---|---|
| 01 最小记忆库 | [01 为什么需要记忆](../xiaohongshu/agent-memory-series/01-why-memory.md) | [Agent memory basics](../wechat/01-agent-memory-basics.md) |
| 02 时间衰减 | [03 时间感知](../xiaohongshu/agent-memory-series/03-time.md) | — |
| 03、07 图检索 | [08 多跳图](../xiaohongshu/agent-memory-series/08-multihop-graph.md) | — |
| 04 评测指标 | [19 指标](../xiaohongshu/agent-memory-series/19-metrics.md) | — |
| 05、10 窗口与换页 | [05 长上下文](../xiaohongshu/agent-memory-series/05-long-context.md)、[15 分页](../xiaohongshu/agent-memory-series/15-paging.md) | — |
| 06 BM25 + RRF | [06 dense/BM25](../xiaohongshu/agent-memory-series/06-dense-bm25.md)、[07 RRF 陷阱](../xiaohongshu/agent-memory-series/07-rrf-trap.md) | — |
| 08 双时间轴 | [10 失效](../xiaohongshu/agent-memory-series/10-invalidation.md)、[11 provenance](../xiaohongshu/agent-memory-series/11-provenance.md) | — |
| 09 Agentic 更新 | [12 agentic](../xiaohongshu/agent-memory-series/12-agentic.md)、[13 extract-update](../xiaohongshu/agent-memory-series/13-extract-update.md) | — |
| 11 技能与反思 | [16 技能记忆](../xiaohongshu/agent-memory-series/16-skill-memory.md)、[17 反思触发](../xiaohongshu/agent-memory-series/17-reflection-trigger.md) | — |
| 12 安全回归 | [22 记忆投毒](../xiaohongshu/agent-memory-series/22-memory-poisoning.md) | — |

公众号 / GitHub 长文现已有 16 篇（见 [wechat/README.md](../wechat/README.md)），覆盖全书主题与发布清单；后续新增长文时再把对应链接补到这一表。

每题 README 先用一个小问题说明动机，starter 只留必要接口，答案末尾指向 `minimem/` 的完整实现。
