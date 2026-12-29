# 题目 02 解析

指数衰减 `base × 0.5 ** (age / half_life)` 让参数有直观含义。它适合“越新越重要”的排序，却不能单独表达事实是否已经失效。时间感知记忆仍需要 `valid_from`、`valid_to` 和 provenance。

对应实现：`minimem/layered.py` 的热度衰减，以及 `minimem/temporal.py` 的事实有效期。
