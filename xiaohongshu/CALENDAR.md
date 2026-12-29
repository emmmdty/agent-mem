# 八周连载日历

每周三篇，顺序按周一、周三、周五排。这里是编辑建议，没有设定时发送。停更后从下一篇接续即可。

[复制全部发布稿](PUBLISH.md) · [按问题找入口](README.md)

| 周次 | 本周问题 | 周一 | 周三 | 周五 |
|---|---|---|---|---|
| 1 | 先找到证据 | [01 说过不要香菜，怎么又问我？](agent-memory-series/01-why-memory.md) | [02 搜到相似工单，就能报进度吗？](agent-memory-series/02-retrieval.md) | [03 入职当天，怎么查出两家雇主？](agent-memory-series/03-time.md) |
| 2 | 追一条记录 | [04 改了取件点，为何还去旧柜？](agent-memory-series/04-lifecycle.md) | [05 同一句晚说一轮，怎么就忘了？](agent-memory-series/05-long-context.md) | [06 工单号少一横，为什么搜不到？](agent-memory-series/06-dense-bm25.md) |
| 3 | 排查搜索错误 | [07 两榜都排第二，合并却第一？](agent-memory-series/07-rrf-trap.md) | [08 只知道负责人，怎么查项目成果？](agent-memory-series/08-multihop-graph.md) | [09 两位林青，怎么共用一个姓名节点？](agent-memory-series/09-entity-resolution.md) |
| 4 | 追查旧信息 | [10 查不到了，数据还在吗？](agent-memory-series/10-invalidation.md) | [11 “可能搬家”怎么变成了“已搬”？](agent-memory-series/11-provenance.md) | [12 新来一条笔记，旧笔记也要改？](agent-memory-series/12-agentic.md) |
| 5 | 给记忆留位置 | [13 又说一次“少糖”，要再记一条吗？](agent-memory-series/13-extract-update.md) | [14 翻出去年周报，验收单号去哪了？](agent-memory-series/14-memory-tiers.md) | [15 越总结越短，项目号去哪了？](agent-memory-series/15-paging.md) |
| 6 | 复用与撤回 | [16 导入工号的步骤，怎么用到了件数上？](agent-memory-series/16-skill-memory.md) | [17 助手何时该复盘？先算一笔分数](agent-memory-series/17-reflection-trigger.md) | [18 白鹭组搬家后，怎么两栋楼都有它？](agent-memory-series/18-parametric-vs-external.md) |
| 7 | 检验回答 | [19 命中答案关键词，为何还答不出？](agent-memory-series/19-metrics.md) | [20 只记了去程，回程几点起飞？](agent-memory-series/20-abstention.md) | [21 两个人都叫小林，助手会串单吗？](agent-memory-series/21-user-isolation.md) |
| 8 | 选型与复盘 | [22 供应商的推荐，成了我的偏好？](agent-memory-series/22-memory-poisoning.md) | [23 做个读书助手，需要向量库吗？](agent-memory-series/23-no-vector-db.md) | [24 助手又答错了，该翻哪一章？](agent-memory-series/24-book-summary.md) |

## 每周复盘

1. **先找到证据**　交换点餐记录的写入顺序，核对工单编号和入职时间。
2. **追一条记录**　多看一条取件点，再把同一句话换位置、换说法，最后查工单分词。
3. **排查搜索错误**　手算两榜，再查缺失的关系和同名节点。
4. **追查旧信息**　分清失效和清理，沿来源回查，最后检查旧笔记的改动。
5. **给记忆留位置**　用糖度测试写入范围，用周报和项目号测试换页。
6. **复用与撤回**　用导表反例查技能边界，判断什么时候复盘、什么时候查目录。
7. **检验回答**　先核对回答依据，再让两个账号各存一条记录，分开查、改、删。
8. **选型与复盘**　清理商家建议时保留单次要求，比较检索开销，最后回面馆验撤回。

复盘时固定观察时长，记录实际可见的阅读量、收藏数和读者具体卡住的图号。样本少时先收集错例。平台曝光和题材会变，单篇数据不足以证明某个标题带来涨粉。整理留言时用虚构例子替换私密内容。
