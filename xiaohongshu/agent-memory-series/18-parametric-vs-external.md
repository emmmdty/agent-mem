# 18｜参数化记忆和外部记忆的边界

## 标题候选

1. 知识写进模型权重后，还能像数据库一样删除吗？
2. 参数化记忆 vs 外部记忆：先看可撤回性
3. ROME/MEMIT 适合做 Agent 记忆吗？

## 封面文案

**参数化记忆和外部记忆的边界**
副标题：把知识写进权重，改变的是模型本身

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `18-parametric-vs-external-01.svg` | 参数化记忆和外部记忆的边界 | 把知识写进权重，改变的是模型本身 |
| 2 | `18-parametric-vs-external-02.svg` | 外部记忆像数据库 | 可增删改查；能记录来源和版本；更新路径清楚 |
| 3 | `18-parametric-vs-external-03.svg` | 参数化记忆改权重 | 知识融进模型参数；推理时无需检索；边界更难观察 |
| 4 | `18-parametric-vs-external-04.svg` | 持续学习的风险 | 新知识可能覆盖旧能力；出现副作用和遗忘；需要专门测量 |
| 5 | `18-parametric-vs-external-05.svg` | 什么时候考虑它？ | 知识稳定、访问频繁；有训练和回滚能力；能接受 GPU 成本 |
| 6 | `18-parametric-vs-external-06.svg` | 先用外部记忆 | 可审计、可撤回、可分层；参数化实验保持清晰前置条件 |

落地图片：
- `images/18-parametric-vs-external-01.svg`
- `images/18-parametric-vs-external-02.svg`
- `images/18-parametric-vs-external-03.svg`
- `images/18-parametric-vs-external-04.svg`
- `images/18-parametric-vs-external-05.svg`
- `images/18-parametric-vs-external-06.svg`

## 正文

参数化记忆把知识写进模型权重，推理时可以直接使用，但它不像数据库那样天然支持逐条删除、来源追踪和版本回滚。模型编辑还可能影响无关知识，因此必须测副作用和遗忘。

对初学者来说，外部记忆更适合先建立可观察的工程闭环。参数化记忆适合作为独立的研究实验。

## 标签

#持续学习 #模型编辑 #ROME #MEMIT #AgentMemory #AI研究

## 发布顺序

第 18 篇，排在基础三篇之后，承接 第九章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你的知识更新需要逐条撤回吗？如果需要，权重编辑是否合适？

## 出处与延伸

- 教材：[第九章](../../docs/chapter9/第九章%20参数化记忆与持续学习.md)、[Memit](https://arxiv.org/abs/2210.07229)
