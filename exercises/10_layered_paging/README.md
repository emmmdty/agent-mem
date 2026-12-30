# 10 分层记忆：把热点放进 core

所有记忆都塞进上下文会超预算，全部丢掉又会失去历史。本题用三个层级模拟分页：`core` 每次都能看到，`recall` 可检索，`archival` 默认隐藏。热度由重要性和访问次数组成，低热度条目先下沉。

- 难度：🟡，预计 25 分钟
- 你会学到：硬预算、换页、显式回捞，以及“降级不是删除”
- 运行：`python exercises/10_layered_paging/test_ex10.py`
- 提示：先处理 core 超预算，再限制 recall 条数。搜索冷层必须显式传 `include_archival=True`。
