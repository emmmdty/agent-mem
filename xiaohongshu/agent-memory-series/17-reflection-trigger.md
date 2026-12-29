# 17｜reflection 触发条件为什么难？

## 标题候选

1. Agent 什么时候该反思？三个触发信号和一个代价
2. Reflection 不是每轮总结：触发条件怎么设计
3. 让 Agent 从经验学习，先解决“何时反思”

## 封面文案

**reflection 触发条件为什么难？**
副标题：反思太少没收益，太多又贵又容易自嗨

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `17-reflection-trigger-01.svg` | reflection 触发条件为什么难？ | 反思太少没收益，太多又贵又容易自嗨 |
| 2 | `17-reflection-trigger-02.svg` | 每轮反思会怎样？ | 调用次数变多；延迟和成本上升；重复总结制造噪声 |
| 3 | `17-reflection-trigger-03.svg` | 可以观察哪些信号？ | 任务成功且可复用；连续失败或重试；用户明确纠正 |
| 4 | `17-reflection-trigger-04.svg` | 反思要产出什么？ | 可复用规则；技能草稿；失败原因和边界；不要只写摘要 |
| 5 | `17-reflection-trigger-05.svg` | 触发器要可调试 | 记录为什么触发；记录生成了什么；用新任务验证收益 |
| 6 | `17-reflection-trigger-06.svg` | 反思是写入策略 | 不是人格设定；用收益/成本决定频率 |

落地图片：
- `images/17-reflection-trigger-01.svg`
- `images/17-reflection-trigger-02.svg`
- `images/17-reflection-trigger-03.svg`
- `images/17-reflection-trigger-04.svg`
- `images/17-reflection-trigger-05.svg`
- `images/17-reflection-trigger-06.svg`

## 正文

reflection 的价值不在于让 Agent 说一段漂亮总结，而在于把经验转成下次可用的规则或技能。触发太频繁会增加调用和噪声，触发太稀疏又抓不住失败教训。

可以从成功可复用、连续失败、用户纠正等信号开始，并记录每次触发的理由和产物。

## 标签

#Reflection #AgenticMemory #LLM成本 #Agent工程 #技能学习 #AI产品

## 发布顺序

第 17 篇，排在基础三篇之后，承接 第八章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你会用成功、失败还是用户纠正来触发反思？

## 出处与延伸

- 教材：[第八章](../../docs/chapter8/第八章%20经验与技能记忆.md)、[LangMem Reflection Executor](https://langchain-ai.github.io/langmem/reference/)
