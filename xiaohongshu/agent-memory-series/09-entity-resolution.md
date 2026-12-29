# 09｜实体消歧：同名节点会怎样？

## 标题候选

1. 知识图谱最脏的活：同一个人为什么变成三个节点？
2. 实体消歧没做好，图越大答案越乱
3. 先修实体，再调图算法

## 封面文案

**实体消歧：同名节点会怎样？**
副标题：图断掉，往往不是 PageRank 的错

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `09-entity-resolution-01.svg` | 实体消歧：同名节点会怎样？ | 图断掉，往往不是 PageRank 的错 |
| 2 | `09-entity-resolution-02.svg` | 三个写法，三个节点 | OpenAI、Open AI、openai；规则抽取可能把它们分开；关系自然断裂 |
| 3 | `09-entity-resolution-03.svg` | 断图会怎样？ | 一跳查询还能碰巧命中；多跳路径会被切断；PPR 传播不到答案 |
| 4 | `09-entity-resolution-04.svg` | 消歧需要证据 | 别只靠字符串相等；结合类型、上下文、来源；不确定时保留候选 |
| 5 | `09-entity-resolution-05.svg` | 合并也有风险 | 误把两个同名人合成一个；会造成跨项目污染；合并操作要可审计 |
| 6 | `09-entity-resolution-06.svg` | 图质量先于图算法 | 记录 canonical ID 和别名；把消歧错误纳入评测 |

落地图片：
- `images/09-entity-resolution-01.svg`
- `images/09-entity-resolution-02.svg`
- `images/09-entity-resolution-03.svg`
- `images/09-entity-resolution-04.svg`
- `images/09-entity-resolution-05.svg`
- `images/09-entity-resolution-06.svg`

## 正文

图检索失败时，很多人第一反应是换 PageRank 参数。实际更常见的根因是实体消歧：同一个实体的不同写法被建成不同节点，或者两个同名实体被错误合并。

教学和原型阶段可以维护小词表，生产系统要保留来源、类型和合并记录，并把消歧错误作为可回归测试。

## 标签

#实体消歧 #知识图谱 #GraphRAG #数据工程 #Agent #AI安全

## 发布顺序

第 09 篇，排在基础三篇之后，承接 第四章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你会怎样判断两个同名实体是不是同一个？

## 出处与延伸

- 教材：[第四章](../../docs/chapter4/第四章%20结构化与图记忆.md)、[Graphiti](https://help.getzep.com/graphiti/getting-started/welcome)
