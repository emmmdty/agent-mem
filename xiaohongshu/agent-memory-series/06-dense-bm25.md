# 06｜dense、BM25、hybrid 怎么选？

## 标题候选

1. 向量检索和 BM25 怎么选？先看你要找哪类记忆
2. dense 不会包打天下：3 种查询的检索分工
3. Agent 记忆检索入门：语义、词面与混合

## 封面文案

**dense、BM25、hybrid 怎么选？**
副标题：先按查询类型分工，再谈哪个更强

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `06-dense-bm25-01.svg` | dense、BM25、hybrid 怎么选？ | 先按查询类型分工，再谈哪个更强 |
| 2 | `06-dense-bm25-02.svg` | dense 擅长语义改写 | 喜欢拿铁 ≈ 爱喝咖啡；适合表达变化；不保证精确编号 |
| 3 | `06-dense-bm25-03.svg` | BM25 擅长词面命中 | 项目编号、专有名词；错误代码、精确短语；词出现的位置和频率都重要 |
| 4 | `06-dense-bm25-04.svg` | hybrid 是两路并跑 | dense 找“意思像”；BM25 找“字面像”；最后再融合候选 |
| 5 | `06-dense-bm25-05.svg` | 按数据决定方案 | 偏好问答：dense 常够用；编号查询：BM25 更稳；混合会增加写入和查询成本 |
| 6 | `06-dense-bm25-06.svg` | 先画查询分布 | 不要从框架名开始；用自己的小评测集测每类失败 |

落地图片：
- `images/06-dense-bm25-01.svg`
- `images/06-dense-bm25-02.svg`
- `images/06-dense-bm25-03.svg`
- `images/06-dense-bm25-04.svg`
- `images/06-dense-bm25-05.svg`
- `images/06-dense-bm25-06.svg`

## 正文

检索方案没有脱离数据的冠军。dense 对同义改写友好，BM25 对专有名词、编号和精确词面友好。记忆系统常把两路并跑，再在融合阶段处理候选。

选型时先统计真实查询类型，再用本地小评测集测 recall、MRR 和可答率。把写入 embedding、查询延迟和上下文 token 一起记下来。

## 标签

#向量检索 #BM25 #RAG #AgentMemory #AI工程 #Python

## 发布顺序

第 06 篇，排在基础三篇之后，承接 第三章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你的业务查询里，精确编号多还是自然语言改写多？

## 出处与延伸

- 教材：[第三章](../../docs/chapter3/第三章%20检索增强记忆基础.md)、[BM25 综述](https://nlp.stanford.edu/IR-book/html/htmledition/okapi-bm25-a-non-binary-model-1.html)
