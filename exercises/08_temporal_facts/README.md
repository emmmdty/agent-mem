# 08 双时间轴：一句话什么时候才算生效

“我下个月入职长风科技”今天已经被记录，但今天还不能回答“我现在的雇主是谁”。本题把 `recorded_at`（什么时候说的）和 `valid_from/valid_to`（事实什么时候有效）分开，并保留失效历史。

- 难度：🟡，预计 25 分钟
- 你会学到：时点查询、事实失效和“失效不等于删除”
- 运行：`python exercises/08_temporal_facts/test_ex08.py`
- 提示：查询时检查 `valid_from <= as_of < valid_to`。新事实生效时再给旧事实写 `valid_to`。
