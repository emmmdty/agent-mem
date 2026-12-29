# 21｜多用户隔离不能靠 prompt

## 标题候选

1. Agent 记忆的隐私底线：多用户隔离要在存储层做
2. 只在 system prompt 写“别泄露”够吗？
3. user_id 不是一个字段，而是一条访问边界

## 封面文案

**多用户隔离不能靠 prompt**
副标题：user_id 是存储契约，不是提醒词

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `21-user-isolation-01.svg` | 多用户隔离不能靠 prompt | user_id 是存储契约，不是提醒词 |
| 2 | `21-user-isolation-02.svg` | 每次读写都带 user_id | add、search、update、delete；都必须知道归属；不能默认当前用户 |
| 3 | `21-user-isolation-03.svg` | 先过滤，再排序 | 检索前限制数据范围；不能搜完再靠模型筛；越权应该抛异常 |
| 4 | `21-user-isolation-04.svg` | 隔离要覆盖派生数据 | 向量缓存；图节点和边；摘要、日志和导出文件 |
| 5 | `21-user-isolation-05.svg` | 用反例测试边界 | 用户 A 写秘密；用户 B 搜同词；必须看不到且不能删除 |
| 6 | `21-user-isolation-06.svg` | 隐私不是提示词 | 把隔离写进 API 契约；用自动测试守住 |

落地图片：
- `images/21-user-isolation-01.svg`
- `images/21-user-isolation-02.svg`
- `images/21-user-isolation-03.svg`
- `images/21-user-isolation-04.svg`
- `images/21-user-isolation-05.svg`
- `images/21-user-isolation-06.svg`

## 正文

多用户记忆不能靠 system prompt 提醒模型“不要泄露”。如果存储层允许跨用户检索，模型只是最后一道不可靠的过滤器。

每个公开方法都带 user_id，派生索引也按用户隔离，并用跨用户访问测试验证“抛异常而不是静默返回空”。

## 标签

#AI安全 #隐私 #多租户 #AgentMemory #软件工程 #RAG

## 发布顺序

第 21 篇，排在基础三篇之后，承接 第十章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你的向量库和图索引如何做租户隔离？

## 出处与延伸

- 教材：[第十章](../../docs/chapter10/第十章%20评测、安全与工程落地.md)、[MiniMem 契约](../../ROADMAP.md)
