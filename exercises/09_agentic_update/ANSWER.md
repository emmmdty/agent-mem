# 题目 09 解析

写入侧判断的价值在于减少重复和矛盾，而不是让系统凭空获得“理解”。本题用标签重叠代替 LLM 的语义判断，保留旧记录并标记 inactive，再把旧下标写入 `source_ids`，这样可以审计“新值从哪来”。反思产物使用 `kind=reflection`，不会被下一轮当作原始 note 继续反思。同一批 note 已经反思过时应返回空，避免重复花费调用成本。

常见错误是把所有同标签内容都覆盖，导致多值事实（例如同时喜欢咖啡和茶）被误删；或者把反思结果重新计入输入，形成自激循环。真实 `AgenticMemory` 用注入的 LLM，并记录 degraded 状态和调用成本。

对应教材：第 6 章 agentic memory 与自组织。`minimem/agentic.py` 展示了 note 生成和 extract-update 的离线注入方式。
