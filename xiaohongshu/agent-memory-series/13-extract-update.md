# 13｜extract-update 的四种决策

## 标题候选

1. 用户改了偏好，Agent 该 ADD 还是 UPDATE？
2. 记忆写入的四种决策：ADD / UPDATE / DELETE / NOOP
3. 别让每句话都变成记忆：先做写入决策

## 封面文案

**extract-update 的四种决策**
副标题：新信息来了，旧记忆到底怎么办？

## 图解脚本

| 图 | 文件 | 画面文字 | 图注 |
|---|---|---|---|
| 1 | `13-extract-update-01.svg` | extract-update 的四种决策 | 新信息来了，旧记忆到底怎么办？ |
| 2 | `13-extract-update-02.svg` | ADD：真的出现新事实 | 原库没有同类记忆；未来可能复用；保存来源和时间 |
| 3 | `13-extract-update-03.svg` | UPDATE：旧值发生变化 | 用户改了偏好；职位或住址变化；保留版本和冲突依据 |
| 4 | `13-extract-update-04.svg` | DELETE：明确要求忘记 | 用户撤回同意；隐私删除请求；清理派生索引和缓存 |
| 5 | `13-extract-update-05.svg` | NOOP：不值得长期保存 | 寒暄、一次性噪声；短期任务上下文；避免记忆库膨胀 |
| 6 | `13-extract-update-06.svg` | 先做决策再写入 | 四种决策都要可解释；错误决策要能回滚和重放 |

落地图片：
- `images/13-extract-update-01.svg`
- `images/13-extract-update-02.svg`
- `images/13-extract-update-03.svg`
- `images/13-extract-update-04.svg`
- `images/13-extract-update-05.svg`
- `images/13-extract-update-06.svg`

## 正文

如果每轮对话都写入，记忆库会充满寒暄、重复和过期内容。一个更清楚的写入流水线先做决策：这是新增事实、旧事实更新、明确删除，还是不值得保存？

四种分支要有日志，尤其是 UPDATE 和 DELETE。它们直接影响历史一致性、隐私要求和后续检索。

## 标签

#记忆更新 #AgenticMemory #隐私计算 #LLM工程 #AI产品 #Agent

## 发布顺序

第 13 篇，排在基础三篇之后，承接 第六章。建议先发封面，再按 02–06 顺序发布。

## 评论区问题

你会把“我今天有点累”保存成长期记忆吗？

## 出处与延伸

- 教材：[第六章](../../docs/chapter6/第六章%20agentic%20memory%20与自组织.md)、[Mem0 工作原理](https://github.com/mem0ai/mem0/blob/main/docs/core-concepts/how-it-works.mdx)
