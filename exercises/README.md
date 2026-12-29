# MiniMem 动手练习

这些题目只用 Python 标准库，**不需要 API Key、网络或 GPU**。每题都先给一个可以阅读的 `starter.py`，再给可运行的 `solution.py` 和自动断言。

## 运行

```bash
python exercises/run_all.py
python -m pytest exercises -q
```

## 题目地图

| 题目 | 难度 | 目标 | 对应教材 |
|---|---:|---|---|
| 01 最小记忆库 | 🟢 | 实现 add/search/delete 与 user_id 隔离 | 第 1 章、第 10 章 |
| 02 时间衰减 | 🟢 | 把“最近”变成可解释的评分函数 | 第 5、7 章 |
| 03 关系图检索 | 🟡 | 沿实体关系做两跳传播 | 第 4 章 |
| 04 评测指标 | 🟡 | 计算 recall@k、MRR 和拒答准确率 | 第 10 章 |

## 建议顺序

先读题目目标和 starter，再自己补 TODO。卡住时只看该题的提示，最后再对照 `solution.py`。参考答案刻意保持短小，真实项目还要补持久化、并发、索引、审计和删除派生数据。
