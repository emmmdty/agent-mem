# 14｜core / recall / archival 的区别

## 标题候选

1. Letta 的分层记忆怎么理解？三层存储各自负责什么
2. Core、Recall、Archival 不是三个营销词
3. Agent 记忆分层：什么该一直看见，什么按需取回

## 封面文案

**core / recall / archival 的区别**
副标题：分层记忆是可观察的读写协议

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `14-memory-tiers-01.svg` | core / recall / archival 的区别 | 分层记忆是可观察的读写协议 |
| 2 | `14-memory-tiers-02.svg` | Core：始终可见 | 少量 persona、当前目标；每轮都放进上下文；容量最小，优先级最高 |
| 3 | `14-memory-tiers-03.svg` | Recall：回看历史 | 完整事件或会话记录；按时间、关键词或向量查；不必每轮都塞进 prompt |
| 4 | `14-memory-tiers-04.svg` | Archival：长期资料 | 大量文档和稳定知识；通过工具按需检索；适合更大规模 |
| 5 | `14-memory-tiers-05.svg` | 分层不是复制三份 | 要有换入换出规则；说明谁写入、谁读取；记录 token 和延迟代价 |
| 6 | `14-memory-tiers-06.svg` | 先问访问频率 | 常驻信息放 core；偶尔用的信息留在外部存储；分层服务于预算 |

落地图片：
- `images/14-memory-tiers-01.svg`
- `images/14-memory-tiers-02.svg`
- `images/14-memory-tiers-03.svg`
- `images/14-memory-tiers-04.svg`
- `images/14-memory-tiers-05.svg`
- `images/14-memory-tiers-06.svg`

## 正文

分层记忆的价值在于把“始终可见”和“需要时查询”拆开。Letta 文档里的 memory blocks 可以常驻上下文，archival memory 需要工具检索。这个区别可以直接画成读写协议，而不是停留在操作系统比喻。

每一层都要说明容量、访问方式、更新权限和成本。

## 标签

#Letta #MemGPT #分层记忆 #上下文工程 #Agent #LLM

## 发布顺序

第 14 篇，排在基础三篇之后，承接 第七章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

哪些信息值得常驻上下文？

## 出处与延伸

- 教材：[第七章](../../docs/chapter7/第七章%20OS%20式分层记忆与调度.md)、[Letta Memory Blocks](https://docs.letta.com/v1-sdk/memory/memory-blocks)、[Archival Memory](https://docs.letta.com/v1-sdk/memory/archival-memory)
