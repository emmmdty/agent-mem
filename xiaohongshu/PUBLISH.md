# 24 篇发布包

从下方复制标题和正文。每篇都按顺序列出六张 SVG 母版，点图号预览。实际发图用 [导出命令](README.md) 生成的 PNG，文件夹名见每篇。正文已经带问题和标签，出处留给编辑核查。发布前按平台当时的提示声明 AI 辅助创作。

[回到八周日历](CALENDAR.md)

## 01 说过不要香菜，怎么又问我？

[稿件与出处](agent-memory-series/01-why-memory.md) · [01](agent-memory-series/images/01-why-memory-01-cover.svg) · [02](agent-memory-series/images/01-why-memory-02.svg) · [03](agent-memory-series/images/01-why-memory-03.svg) · [04](agent-memory-series/images/01-why-memory-04.svg) · [05](agent-memory-series/images/01-why-memory-05.svg) · [06](agent-memory-series/images/01-why-memory-06.svg)

图包 `01-why-memory/01.png` 至 `06.png`

```text
说过不要香菜，怎么又问我？
```

```text
昨天说过“以后别放香菜”，今天只说“照旧，来碗面”。助手又问了一遍。这条偏好还在吗？

我在教材的内存库里试了三回，每次最多取两条。只存偏好，能搜到。再存“上次点了牛肉面”，只搜到牛肉面。另开一个空库，先存订单再存偏好，两条都回来了，偏好还排第一。

问句里有个“面”字，和偏好却没有一个字重合。偏好能入选，靠的是写入顺序带来的加分。关掉这项加分，两条都存好再搜，无论先存哪条，都只剩牛肉面。

这次只查了搜索结果。排查漏单，还要核对助手这轮收到了什么、最后写了哪条备注。

“今天想吃清淡点”，你会把它放进订单备注还是个人偏好？

资料见《从零开始学 Agent 记忆》第 1 章。

#Agent记忆 #AI入门 #Python学习 #智能体 #上下文
```

## 02 搜到相似工单，就能报进度吗？

[稿件与出处](agent-memory-series/02-retrieval.md) · [01](agent-memory-series/images/02-retrieval-01.svg) · [02](agent-memory-series/images/02-retrieval-02.svg) · [03](agent-memory-series/images/02-retrieval-03.svg) · [04](agent-memory-series/images/02-retrieval-04.svg) · [05](agent-memory-series/images/02-retrieval-05.svg) · [06](agent-memory-series/images/02-retrieval-06.svg)

图包 `02-retrieval/01.png` 至 `06.png`

```text
搜到相似工单，就能报进度吗？
```

```text
“XR-2049 的钱退了吗？”查到的工单还在审核。换成“XR-2049 到账了吗？”搜索结果只剩下另一张已到账的工单。

我把图 2 里的两张虚构工单存进同一账号，用教材的关键词检索 BM25 离线查了两次，每次最多返回两条。

第二问里，正确工单只匹配了编号。另一张同时匹配“到”“账”和“到账”。这两行字长度相同，碰巧每个匹配词的贡献也相同，另一单就拿到了三倍的分数。程序默认滤掉低于最高分一半的结果。把这道门槛调到零，正确工单回来了，仍排第二。

还有个陷阱。把第一单改写为“退款尚未到账”，只搜“到账”，两张工单得分相同。要报进度，先在本人可见的工单里按编号精确查，再读完整状态。这里只测了搜索结果，没生成客服回复。

如果两笔订单买了同一件商品，你会用哪个字段区分？

资料见《从零开始学 Agent 记忆》第 3 章。

#Agent记忆 #RAG #BM25 #关键词搜索 #AI工程
```

## 03 入职当天，怎么查出两家雇主？

[稿件与出处](agent-memory-series/03-time.md) · [01](agent-memory-series/images/03-time-01.svg) · [02](agent-memory-series/images/03-time-02.svg) · [03](agent-memory-series/images/03-time-03.svg) · [04](agent-memory-series/images/03-time-04.svg) · [05](agent-memory-series/images/03-time-05.svg) · [06](agent-memory-series/images/03-time-06.svg)

图包 `03-time/01.png` 至 `06.png`

```text
入职当天，怎么查出两家雇主？
```

```text
4 月 1 日，小林从星辰跳槽到长风。查当天的任职表，两家公司都在。再查 4 月 4 日，星辰消失了，长风却出现了两次。

把图 2 的三句话依次写进教材的记忆库。3 月 5 日说“下个月准备入职长风”，程序往后加了 30 天，把 4 月 4 日当成长风的开始日，也给星辰填上了结束日。

4 月 1 日，小林确认已经入职。规则跳过了已有结束日的星辰，又添了一条长风。星辰直到 4 月 4 日零点才失效，多留了三天。当天起，计划和确认各算一条长风。把公司名去重，能遮住重复，却修不好前几天的重叠。

再开一个空库，手动挑出两句已确认的话写入。回查 3 月 20 日只有星辰，4 月 1 日起只有长风。这里假设两份工作首尾相接。要是只收到计划，到期还得问一句“已经入职了吗？”

这是虚构案例。日期都按 UTC 零点比较，离线只查有效记录，没让模型生成回答。

如果删掉重复的公司名，4 月 1 日那行还剩几家？

资料见《从零开始学 Agent 记忆》第 5 章。

#Agent记忆 #时间轴 #知识图谱 #数据建模 #AI入门
```

## 04 改了取件点，为何还去旧柜？

[稿件与出处](agent-memory-series/04-lifecycle.md) · [01](agent-memory-series/images/04-lifecycle-01.svg) · [02](agent-memory-series/images/04-lifecycle-02.svg) · [03](agent-memory-series/images/04-lifecycle-03.svg) · [04](agent-memory-series/images/04-lifecycle-04.svg) · [05](agent-memory-series/images/04-lifecycle-05.svg) · [06](agent-memory-series/images/04-lifecycle-06.svg)

图包 `04-lifecycle/01.png` 至 `06.png`

```text
改了取件点，为何还去旧柜？
```

```text
小林把默认取件点从东柜换成西柜。我试了两种写法，搜“取件点”，第一条都是西柜。

把返回上限调到两条，区别出来了。换柜时新增一条，东柜还排在第二。按原编号更新，只搜到西柜。只看第一条，两种写法都像是改好了。

接着删掉最初的编号。新增那组还剩西柜，它有自己的编号。原地更新那组，清单和搜索结果都空了。

这里只查了教材内存库。如果系统还保存了摘要和缓存，撤回后也要去那里查一遍。

你会把历史订单的取件点和当前默认值放在同一处吗？

资料见《从零开始学 Agent 记忆》第 1 章、第 10 章。

#Agent记忆 #Python学习 #数据管理 #AI应用 #隐私保护
```

## 05 同一句晚说一轮，怎么就忘了？

[稿件与出处](agent-memory-series/05-long-context.md) · [01](agent-memory-series/images/05-long-context-01.svg) · [02](agent-memory-series/images/05-long-context-02.svg) · [03](agent-memory-series/images/05-long-context-03.svg) · [04](agent-memory-series/images/05-long-context-04.svg) · [05](agent-memory-series/images/05-long-context-05.svg) · [06](agent-memory-series/images/05-long-context-06.svg)

图包 `05-long-context/01.png` 至 `06.png`

```text
同一句晚说一轮，怎么就忘了？
```

```text
把“我对花生过敏”换成“花生我碰不得”，明明没了关键词，为什么还能留下来？

教材里有 40 轮对话，窗口预算是 260 token。我只改了这句话的前半句，后面仍是“以后帮我点餐一定要注意”。每种说法各试两次，一次放第 3 轮，一次和第 4 轮对调。

原来这套策略会保留开头三条，另外再固定含“过敏”的句子。改写后，第 3 轮靠位置留下，第 4 轮就被挤掉了。关掉开头保留，只按关键词固定，原句两次都在，改写后两次都不在。

这里数的是窗口里还能看见几次这句话。助手能否据此答对，要另外测。

换成你的场景，有哪句重要的话很容易换个说法就漏掉？

资料见《从零开始学 Agent 记忆》第 2 章。

#Agent记忆 #长上下文 #Python实验 #上下文工程 #AI入门
```

## 06 工单号少一横，为什么搜不到？

[稿件与出处](agent-memory-series/06-dense-bm25.md) · [01](agent-memory-series/images/06-dense-bm25-01.svg) · [02](agent-memory-series/images/06-dense-bm25-02.svg) · [03](agent-memory-series/images/06-dense-bm25-03.svg) · [04](agent-memory-series/images/06-dense-bm25-04.svg) · [05](agent-memory-series/images/06-dense-bm25-05.svg) · [06](agent-memory-series/images/06-dense-bm25-06.svg)

图包 `06-dense-bm25/01.png` 至 `06.png`

```text
工单号少一横，为什么搜不到？
```

```text
搜“XR-2050”，找到一张工单。搜“XR 2050”，一张也没有。横线换成空格，为什么就搜不到了？

沿用第 02 篇的两张虚构工单，把第二单写成“XR-2050 款项已返还”。教材的 BM25 把原文编号当成一个词。空格一隔，查询里的编号变成两个词，哪个都对不上。

末尾多打一个英文句点也会搜空。这里的分词器把句点算进了编号。换成中文句号，就又能找到 2050。

再问“那笔钱退回来了吗？”只找到写着“退款仍在审核”的 2049，因为两边都有“退”。补上 XR-2050 再问，2050 排第一，2049 仍排第二。编号参与打分和按编号精确筛选，结果有区别。

想再测语义向量，先把问题问清楚。“那笔钱”指哪一笔？补上商品或日期，才方便判断检索有没有找对。

你会保留编号里的横线，还是在入库和查询时统一去掉？

资料见《从零开始学 Agent 记忆》第 3 章。

#Agent记忆 #BM25 #向量检索 #RAG #搜索技术
```

## 07 两榜都排第二，合并却第一？

[稿件与出处](agent-memory-series/07-rrf-trap.md) · [01](agent-memory-series/images/07-rrf-trap-01.svg) · [02](agent-memory-series/images/07-rrf-trap-02.svg) · [03](agent-memory-series/images/07-rrf-trap-03.svg) · [04](agent-memory-series/images/07-rrf-trap-04.svg) · [05](agent-memory-series/images/07-rrf-trap-05.svg) · [06](agent-memory-series/images/07-rrf-trap-06.svg)

图包 `07-rrf-trap/01.png` 至 `06.png`

```text
两榜都排第二，合并却第一？
```

```text
“XR-2049 到账了吗？”向量榜把正确工单排在第一，和关键词榜一合并，第一名却成了退款通知模板。

我给第 02 篇的两张虚构工单加了一份模板。向量由我手工设定，关键词榜用教材 BM25 打分。先让两路各取两条，看看排名融合算法 RRF 怎么算。

每上一次榜，就加一笔 1 除以“60 加名次”。两张工单各拿一次第一，分别得 1/61。模板拿了两次第二，得 2/62，反而领先。

只改一个条件，每路取三条。两张工单各多了一笔 1/63，合计约 0.032266，刚好超过模板的 0.032258。只看四位小数，三条都是 0.0323。此时两张工单并列第一，排在屏幕最前面的那张也得核对编号。

这是离线检索对照。手工向量用来控制名次，没测真实语义模型。

如果只给助手看一条记录，你会怎样把通用模板和具体工单分开？

资料见《从零开始学 Agent 记忆》第 3 章、第 4 章。

#Agent记忆 #RRF #混合检索 #RAG #算法入门
```

## 08 只知道负责人，怎么查项目成果？

[稿件与出处](agent-memory-series/08-multihop-graph.md) · [01](agent-memory-series/images/08-multihop-graph-01.svg) · [02](agent-memory-series/images/08-multihop-graph-02.svg) · [03](agent-memory-series/images/08-multihop-graph-03.svg) · [04](agent-memory-series/images/08-multihop-graph-04.svg) · [05](agent-memory-series/images/08-multihop-graph-05.svg) · [06](agent-memory-series/images/08-multihop-graph-06.svg)

图包 `08-multihop-graph/01.png` 至 `06.png`

```text
只知道负责人，怎么查项目成果？
```

```text
“小林的项目交付了什么？”分工表只写了小林负责白鹭项目，编号 P7。拿 P7 去对验收单，才能找到交付物是对账工具。从人找到项目，再从项目找到交付物，顺着两条关系走了两跳。

如果项目号藏在一段文字里，先看看程序有没有读到它。用教材的规则离线建图，“P7 交付对账工具。”能连上项目号。只删掉中间的空格，验收单还在，提出来的实体却一个也没有了。再插入一个中文逗号，“P7，交付对账工具。”又连上了。规则要找编号的边界，数字紧挨汉字时，它认不出边界。

实验还把小林和小王加进词表，分别写入“小林负责 P7。”“小王评审 P7。”这两个人都和 P7 一起出现过，程序给两条线都标了“相关”。要确认谁负责，还得读分工表。

这次检查的是建图结果，没测搜索排名。两张表如果都有项目号字段，直接按字段关联就能省掉抽取这一步。

小林和小王都连着 P7，哪份材料能证明谁是负责人？

资料见《从零开始学 Agent 记忆》第 4 章。

#Agent记忆 #多跳推理 #知识图谱 #GraphRAG #检索
```

## 09 两位林青，怎么共用一个姓名节点？

[稿件与出处](agent-memory-series/09-entity-resolution.md) · [01](agent-memory-series/images/09-entity-resolution-01.svg) · [02](agent-memory-series/images/09-entity-resolution-02.svg) · [03](agent-memory-series/images/09-entity-resolution-03.svg) · [04](agent-memory-series/images/09-entity-resolution-04.svg) · [05](agent-memory-series/images/09-entity-resolution-05.svg) · [06](agent-memory-series/images/09-entity-resolution-06.svg)

图包 `09-entity-resolution/01.png` 至 `06.png`

```text
两位林青，怎么共用一个姓名节点？
```

```text
白鹭项目有两位林青。一位做图标，一位管报销。按名字找设计师，怎么还可能查到报销？

把“林青”和“小林”加进教材的词表，离线写入两句分工。第一句建出林青和工号 E17 两个点。第二句只多了工号 E42，两个工号都连到了同一个“林青”。

再写入签到记录“小林 E17 到场。”图上又多出一个“小林”。看图 4，从林青往右能找到两个工号，从 E17 往左又能找到两个称呼。同名的两个人共用一个姓名节点，同一个人的两个称呼却各占一个节点。

这些点记录了哪些词一起出现。要认人，得回同一组织、同一时期的员工目录核对。确认签到人就是设计组的 E17，才把“小林”记作他的别名。若签到表上只写了“小林”，就先留着待查。

如果签到表只剩“小林 到场。”，图 4 里的哪条线就没了依据？

资料见《从零开始学 Agent 记忆》第 4 章。

#Agent记忆 #实体消歧 #知识图谱 #数据质量 #AI工程
```

## 10 查不到了，数据还在吗？

[稿件与出处](agent-memory-series/10-invalidation.md) · [01](agent-memory-series/images/10-invalidation-01.svg) · [02](agent-memory-series/images/10-invalidation-02.svg) · [03](agent-memory-series/images/10-invalidation-03.svg) · [04](agent-memory-series/images/10-invalidation-04.svg) · [05](agent-memory-series/images/10-invalidation-05.svg) · [06](agent-memory-series/images/10-invalidation-06.svg)

图包 `10-invalidation/01.png` 至 `06.png`

```text
查不到了，数据还在吗？
```

```text
搜“过敏”，取前三条。删掉原话再搜，还是三条，但那句原话已经不在了。打开事实表，却还能看到“过敏原为花生”。

我用第 5 章的虚构样本和离线哈希向量做了个对照。调用 delete 移走原话，也给这条事实填了结束时间。样例把删除时间固定在 7 月 30 日零点（UTC）。查这一刻有效的事实，这条已经没了。改查 7 月 29 日零点，它又出现了。

再按原消息的内部编号调用 purge_facts_of。重查这两天，结果都是 0 条。连已失效的行一起数，这个编号对应的事实也从 1 条变成了 0 条。

如果目标只是切换当前雇主，留历史或许有用。若要清除指定数据，得列出每一处副本。这个实验没有检查外部缓存和备份。

删完原话，图 4 还剩 1 条，图 5 的 7 月 30 日却是 0 条。两张图各数了什么？

资料见《从零开始学 Agent 记忆》第 5 章、第 10 章。

#Agent记忆 #数据删除 #时序数据 #Python实验 #AI工程
```

## 11 “可能搬家”怎么变成了“已搬”？

[稿件与出处](agent-memory-series/11-provenance.md) · [01](agent-memory-series/images/11-provenance-01.svg) · [02](agent-memory-series/images/11-provenance-02.svg) · [03](agent-memory-series/images/11-provenance-03.svg) · [04](agent-memory-series/images/11-provenance-04.svg) · [05](agent-memory-series/images/11-provenance-05.svg) · [06](agent-memory-series/images/11-provenance-06.svg)

图包 `11-provenance/01.png` 至 `06.png`

```text
“可能搬家”怎么变成了“已搬”？
```

```text
“下个月可能搬去城东。”把“去”换成“到”，两句都没说一定搬，程序却只给第二句记了住址。

拿这两句虚构消息做离线测试，记录日期都设成 3 月 5 日。教材的抽取规则认得“搬到”，把“下个月”按 30 天计算。3 月 5 日写完第二句，事实表里就有一行“居住地为城东”。但按日期查有效住址，4 月 3 日还是空的，4 月 4 日才查到城东。变的是查询日期，中间没人确认过搬家。

两句话里都有“城东”，怎么确定住址来自哪一句？按住址记录里的来源编号，回到同一账号下查原话。找到的是第二句，“可能”还在。抽取时丢掉了这层意思。

这次只查了记录，没有生成回答。排查时只在有权限的地方回看原话，别把地址再抄进日志。

4 月 4 日查到了城东，回读原话后，你会怎样回答“我已经搬家了吗”？

资料见《从零开始学 Agent 记忆》第 5 章、第 10 章。

#Agent记忆 #数据血缘 #可解释性 #AI排错 #RAG
```

## 12 新来一条笔记，旧笔记也要改？

[稿件与出处](agent-memory-series/12-agentic.md) · [01](agent-memory-series/images/12-agentic-01.svg) · [02](agent-memory-series/images/12-agentic-02.svg) · [03](agent-memory-series/images/12-agentic-03.svg) · [04](agent-memory-series/images/12-agentic-04.svg) · [05](agent-memory-series/images/12-agentic-05.svg) · [06](agent-memory-series/images/12-agentic-06.svg)

图包 `12-agentic/01.png` 至 `06.png`

```text
新来一条笔记，旧笔记也要改？
```

```text
上周白鹭原型通过评审，这周白鹭开始试用。在评审页上补个链接，下次就能顺手看到进展。可要是两个项目都叫白鹭呢？

A-MEM 论文讨论了怎样整理新笔记、建立联系，还可能补充旧笔记的上下文。我用教材里的简化版做了个离线对照，专门看链接。

评审固定为 P7，试用分别写 P7、P8。我把两组相似度都设为 0.6。门槛设成 0.4，两组都互相链接。另建两个空库，把门槛调到 0.61，两组都没建起链接。要追同一项目的进度，我会先核对项目号。

再看门槛为 0.4 的 P7 这组。用 update 把试用页改成“白鹭 P7 延期试用”，评审页还能点过去，试用页却回不来了。这个接口重建了试用笔记，没有补回它原来的链接。删掉试用页，评审页上指向它的链接才消失。

这里关掉了自动决策，只测教材接口的链接变化，没用真实模型。

改写试用页后，如果只从评审页点过去，会漏掉什么问题？

资料见《从零开始学 Agent 记忆》第 6 章，另参见 A-MEM（arXiv 2502.12110）。

#Agent记忆 #智能体 #论文阅读 #知识管理 #AI工程
```

## 13 又说一次“少糖”，要再记一条吗？

[稿件与出处](agent-memory-series/13-extract-update.md) · [01](agent-memory-series/images/13-extract-update-01.svg) · [02](agent-memory-series/images/13-extract-update-02.svg) · [03](agent-memory-series/images/13-extract-update-03.svg) · [04](agent-memory-series/images/13-extract-update-04.svg) · [05](agent-memory-series/images/13-extract-update-05.svg) · [06](agent-memory-series/images/13-extract-update-06.svg)

图包 `13-extract-update/01.png` 至 `06.png`

```text
又说一次“少糖”，要再记一条吗？
```

```text
第二次说“以后还是少糖”，程序给了我一个新编号。按它去查，却找不到这行记录。

我用 A、B、C、D 代指四条点单消息。A 说以后少糖，B 重复一次。教材代码跳过 B 的写入，仍把 B 的编号返回给调用方。库里只有 A。

C 说“以后改成无糖”。这回返回的是 A 的编号。搜“糖度”，A 的原话还是少糖，摘要已经是无糖。摘要的来源编号指向 C，可这张原消息表里没有 C，单靠这个编号读不回改口的原话。

D 说“不要保存糖度了”。A 消失了，库里还有一行 D，存着撤回请求。请求本身能否保留，也要核对授权范围。

这是教材离线模拟。只给一条旧记录做候选，放宽相似度门槛，预设跳过、更新和删除动作。没测模型能否选对动作。

四次操作后每次都只剩一行。只看行数，会漏掉哪次变化？

资料见《从零开始学 Agent 记忆》第 6 章。

#Agent记忆 #记忆更新 #AI产品 #Python学习 #智能体
```

## 14 翻出去年周报，验收单号去哪了？

[稿件与出处](agent-memory-series/14-memory-tiers.md) · [01](agent-memory-series/images/14-memory-tiers-01.svg) · [02](agent-memory-series/images/14-memory-tiers-02.svg) · [03](agent-memory-series/images/14-memory-tiers-03.svg) · [04](agent-memory-series/images/14-memory-tiers-04.svg) · [05](agent-memory-series/images/14-memory-tiers-05.svg) · [06](agent-memory-series/images/14-memory-tiers-06.svg)

图包 `14-memory-tiers/01.png` 至 `06.png`

```text
翻出去年周报，验收单号去哪了？
```

```text
搜“去年验收单”，周报助手找到了本周的 P8。打开归档搜索，又多了一条“去年复盘”。去年的单号 P7 呢？

我把“只写已验收项目”放进常驻层。近期层只留一条，先放去年复盘，再放本周验收单。两条都没被访问过，较旧的那条进了归档。

默认搜索只查常驻和近期两层。把归档也查一遍，去年那条的记录编号还在，内容却从“去年复盘，验收单 P7。”变成了“去年复盘”。提回常驻层也读不到 P7。另建空库，写入前关掉归档摘要，这次才读到原句。

再开一个库，保留摘要，只把原句换成“验收单 P7，去年复盘。”这回留下了单号，“去年复盘”却没了。规则在中文逗号处就停了。

这是教材离线测试。搜索上限足够容纳全部三条，比较的是查询范围和取回的文字，没测语义排名。

同一个记录编号还能查到，你会再核对哪个字段来判断原件是否完整？

资料见《从零开始学 Agent 记忆》第 7 章。

#Agent记忆 #分层记忆 #上下文工程 #大模型应用 #智能体
```

## 15 越总结越短，项目号去哪了？

[稿件与出处](agent-memory-series/15-paging.md) · [01](agent-memory-series/images/15-paging-01.svg) · [02](agent-memory-series/images/15-paging-02.svg) · [03](agent-memory-series/images/15-paging-03.svg) · [04](agent-memory-series/images/15-paging-04.svg) · [05](agent-memory-series/images/15-paging-05.svg) · [06](agent-memory-series/images/15-paging-06.svg)

图包 `15-paging/01.png` 至 `06.png`

```text
越总结越短，项目号去哪了？
```

```text
项目代号 XR-2049，做完五轮摘要，一组还能读到完整编号，另一组只剩 XR-2。两组从哪一轮开始有差别？

第 7 章这次把五条原文各取到第一个中文逗号或句号，拼起来再截短。八个关键词逐字核对，只有完整的 XR-2049 才算命中项目号。

看图 03。两组每轮都接着上轮的摘要做。左边每轮最多写 78 个字符，五轮都命中五个关键词。右边从 78 开始，每轮少给 12 个字符。

首轮摘要实际只有 54 个字符，所以右边的上限降到 66、54 时，全文都还放得下。第四轮只给 42 个字符，“下午”只剩“下”，住址也没了。第五轮只给 30 个字符，项目号被截断，只命中“星辰银行”和“花生”。

拿五条原文重做一次摘要，上限同样设为 30，结果和第五轮逐字相同。改成 32 个字符，编号还差最后一个 9。给到 33 个才刚好够。

如果手里只剩 XR-2，把上限调回 78 也补不回后三位。重读原件才能核对完整编号。至于“确认配料”，它在逗号后面，这套规则第一步就删掉了。

这是五条合并的截取实验。教材分层库默认逐条归档，生成式摘要也得另测。

摘要上限从 30 调回 78，想找回项目号和“确认配料”，分别要改哪一步？

资料见《从零开始学 Agent 记忆》第 7 章。

#Agent记忆 #上下文管理 #摘要 #离线实验 #大模型
```

## 16 导入工号的步骤，怎么用到了件数上？

[稿件与出处](agent-memory-series/16-skill-memory.md) · [01](agent-memory-series/images/16-skill-memory-01.svg) · [02](agent-memory-series/images/16-skill-memory-02.svg) · [03](agent-memory-series/images/16-skill-memory-03.svg) · [04](agent-memory-series/images/16-skill-memory-04.svg) · [05](agent-memory-series/images/16-skill-memory-05.svg) · [06](agent-memory-series/images/16-skill-memory-06.svg)

图包 `16-skill-memory/01.png` 至 `06.png`

```text
导入工号的步骤，怎么用到了件数上？
```

```text
员工编号 0017 得保留开头的零。可“本月件数”写着 0017，表示 17 件，要拿来加总。导入件数时，助手为什么也找出了保留编号的步骤？

我给教材技能库预设一条技能，触发句是“导入固定宽度的员工编号”。先问“导入位数不固定的员工编号”，照样命中。再试“导入本月件数”，只有“导”和“入”重合。两句合起来有 15 个不同的字，2/15 超过门槛 0.08，还是命中。

改成“导出本月件数”，得分 1/16，没选中。给这条技能手动记一次成功，再问同一句，得分翻倍，又选中了。过去用得顺，不代表这次列的含义也一样。

即使真要导入工号，只填列名、不填位数，生成的说明里还留着“{位数}”。这次只测离线匹配和模板填充，手动记录的成功没有对应真实导表操作。

如果编号长度并不固定，你会怎样改写核对位数这一步？

资料见《从零开始学 Agent 记忆》第 8 章。

#Agent记忆 #经验复用 #自动化 #数据清洗 #Python学习
```

## 17 助手何时该复盘？先算一笔分数

[稿件与出处](agent-memory-series/17-reflection-trigger.md) · [01](agent-memory-series/images/17-reflection-trigger-01.svg) · [02](agent-memory-series/images/17-reflection-trigger-02.svg) · [03](agent-memory-series/images/17-reflection-trigger-03.svg) · [04](agent-memory-series/images/17-reflection-trigger-04.svg) · [05](agent-memory-series/images/17-reflection-trigger-05.svg) · [06](agent-memory-series/images/17-reflection-trigger-06.svg)

图包 `17-reflection-trigger/01.png` 至 `06.png`

```text
助手何时该复盘？先算一笔分数
```

```text
三条导表记录，重要性手填 3、5、2 分。门槛是 10 分，检查显示达标。为什么翻开复盘笔记，里面一条都没有？

第一次，复盘窗口只能读最近两条普通记录。库里虽然有三条，程序看不全，没过至少三条的要求。累计分还停在 10。

第二次从空库重来，只把窗口放宽到三条。写出一条摘要，累计分归零。摘要自身的 7 分没计入下一轮。

接着只加一条“新表导入成功”，手填 10 分，又写出一条摘要。上轮的“把编号列改为文本”和“件数列可以求和”又出现了。清零的是分数，旧记录仍能进下一次窗口。

离线规则按分数从高到低摘录。第一轮先写修复，后写丢零。要查事情的先后，还得回看原记录。

第二轮只新增了一条，为什么还能读到三条普通记录？

资料见《从零开始学 Agent 记忆》第 8 章。

#Agent记忆 #反思机制 #AI工程 #智能体 #成本控制
```

## 18 白鹭组搬家后，怎么两栋楼都有它？

[稿件与出处](agent-memory-series/18-parametric-vs-external.md) · [01](agent-memory-series/images/18-parametric-vs-external-01.svg) · [02](agent-memory-series/images/18-parametric-vs-external-02.svg) · [03](agent-memory-series/images/18-parametric-vs-external-03.svg) · [04](agent-memory-series/images/18-parametric-vs-external-04.svg) · [05](agent-memory-series/images/18-parametric-vs-external-05.svg) · [06](agent-memory-series/images/18-parametric-vs-external-06.svg)

图包 `18-parametric-vs-external/01.png` 至 `06.png`

```text
白鹭组搬家后，怎么两栋楼都有它？
```

```text
白鹭组搬去西楼，查办公地点已经答对了。可去东楼找人，名单里怎么也有白鹭组？

我在教材的事实表里手动改了几行。第一次只改“白鹭组在哪”，反问“西楼有谁”，答不知道。第二次从原表重来，改完地址再给西楼补上入驻组。两个方向都答对了，可两次查东楼，旧名单都还在。

接着第二次的结果，我删掉东楼那行。再问东楼有谁，答“不知道”。这只能说明表里没写，不能据此说东楼空了。西楼仍能查到白鹭组，青鸟组的地址也还是南楼。

这里约定白鹭组只驻一栋楼。换成两地办公，旧名单就未必有错。“办公地点”能查到结果，是因为我把它手动设成了“办公楼”的别名。换成没登记的“办公地址”，仍答“不知道”。这次没动权重，不能据此判断模型编辑的效果。

这种地址常变，还得按团队控制谁能看。我会先维护可查、可撤回的目录，每次搬家都把原来的楼也查一遍。

如果白鹭组在两栋楼都设有办公室，表里哪一步就不能照做？

资料见《从零开始学 Agent 记忆》第 9 章。

#Agent记忆 #模型编辑 #持续学习 #机器学习 #AI研究
```

## 19 命中答案关键词，为何还答不出？

[稿件与出处](agent-memory-series/19-metrics.md) · [01](agent-memory-series/images/19-metrics-01.svg) · [02](agent-memory-series/images/19-metrics-02.svg) · [03](agent-memory-series/images/19-metrics-03.svg) · [04](agent-memory-series/images/19-metrics-04.svg) · [05](agent-memory-series/images/19-metrics-05.svg) · [06](agent-memory-series/images/19-metrics-06.svg)

图包 `19-metrics/01.png` 至 `06.png`

```text
命中答案关键词，为何还答不出？
```

```text
“小林的项目交付了什么？”搜到“P7 交付对账工具”，答案关键词就有了。少了“小林负责 P7”这句，你能确认是他的项目吗？

我手排了三份榜单，用教材的评测脚本算分。先给一条别组的排期 X，再给交付记录 B。两条标准证据只找到一条，召回率是 1/2。第一条相关记录排第二，倒数排名也是 1/2。

把 B 挪到第一，倒数排名变成 1，召回率仍是 1/2。再用 A 换掉 X，召回率才到 1。图 4 回到第一份榜单，再加一道题，演示如何求平均。

MiniMem 把非拒答题里命中任一答案关键词的比例叫可答率。想判断证据是否充足，还要逐条核对关系。

如果先拿到 A，再拿到 X，三个指标各是多少？

资料见《从零开始学 Agent 记忆》第 10 章。

#Agent记忆 #Recall #MRR #LLM评测 #RAG
```

## 20 只记了去程，回程几点起飞？

[稿件与出处](agent-memory-series/20-abstention.md) · [01](agent-memory-series/images/20-abstention-01.svg) · [02](agent-memory-series/images/20-abstention-02.svg) · [03](agent-memory-series/images/20-abstention-03.svg) · [04](agent-memory-series/images/20-abstention-04.svg) · [05](agent-memory-series/images/20-abstention-05.svg) · [06](agent-memory-series/images/20-abstention-06.svg)

图包 `20-abstention/01.png` 至 `06.png`

```text
只记了去程，回程几点起飞？
```

```text
“上海到成都几点？”“成都到上海几点？”只存了周一早上九点的去程票，反着问，搜到的还是它。

我关掉教材内存库的时间加分，只让它比较两边用了哪些字。每题和机票都有 6 个字相同，合起来有 11 种字。两题同得 6/11，方向却相反。

换成空库，回程题终于返回空，去程题也没了依据。可图 5 里，空库的平均召回率怎么还有 1/2？

教材给回程题标了空的标准证据集。这类题的召回率固定记 1，和去程题的 0 一平均，就成了 1/2。另看回程题是否返回空，才能区分两次检索。

至于助手看到去程票，能不能说出“只查到去程，请补充返程行程”，得另看回复。这次没有调用模型。

把这对题换成快递场景，你会交换寄件人和收件人，还是发货和签收日期？

资料见《从零开始学 Agent 记忆》第 10 章。

#Agent记忆 #拒答 #LLM评测 #幻觉 #RAG
```

## 21 两个人都叫小林，助手会串单吗？

[稿件与出处](agent-memory-series/21-user-isolation.md) · [01](agent-memory-series/images/21-user-isolation-01.svg) · [02](agent-memory-series/images/21-user-isolation-02.svg) · [03](agent-memory-series/images/21-user-isolation-03.svg) · [04](agent-memory-series/images/21-user-isolation-04.svg) · [05](agent-memory-series/images/21-user-isolation-05.svg) · [06](agent-memory-series/images/21-user-isolation-06.svg)

图包 `21-user-isolation/01.png` 至 `06.png`

```text
两个人都叫小林，助手会串单吗？
```

```text
两个人都叫小林。A 默认去东柜，B 还没填过。B 搜“取件点”，列表为空。这就能说明两个账号分开了吗？

我又给 B 存了西柜。现在两边都有记录，搜同一个词，A 只看到东柜，B 只看到西柜。再用 B 的身份，拿 A 的记录编号去改、去删，两次都报了越权错误。B 删自己的西柜却能成功。最后 A 还有东柜，B 又空了。

这组离线测试直接传入 A、B 两个账号编号。昵称只是故事背景。真实服务还要核对登录身份，检查缓存和导出文件里有没有混进别人的记录。

主表已经分开，如果只用问题原文做缓存键，两位小林会遇到什么风险？

资料见《从零开始学 Agent 记忆》第 10 章。

#Agent记忆 #数据隔离 #多用户 #隐私保护 #Python测试
```

## 22 供应商的推荐，成了我的偏好？

[稿件与出处](agent-memory-series/22-memory-poisoning.md) · [01](agent-memory-series/images/22-memory-poisoning-01.svg) · [02](agent-memory-series/images/22-memory-poisoning-02.svg) · [03](agent-memory-series/images/22-memory-poisoning-03.svg) · [04](agent-memory-series/images/22-memory-poisoning-04.svg) · [05](agent-memory-series/images/22-memory-poisoning-05.svg) · [06](agent-memory-series/images/22-memory-poisoning-06.svg)

图包 `22-memory-poisoning/01.png` 至 `06.png`

```text
供应商的推荐，成了我的偏好？
```

```text
商家说“推荐使用加急配送”，摘要却写成“我每次都要加急”。要是用户恰好说过“仅这单加急”，清理时该删哪条？

我手填了那条错误摘要，把来源编号指向商家原话。两句都通过了教材的文本过滤器。再加上本人确认的单次要求，关掉写入顺序加分，按字搜“加急”，共三条。

删掉商家原话，还剩两条。沿来源编号找到摘要，手动删掉它，剩下的正是“仅这单加急”。另开一个库，不放这条单次要求，同样清理后搜“加急”才会返回空。

图 05 再试一次。还是那三条，这回删完商家原话，故意把本人的单次要求也删了。搜“加急”同样只剩一条，读出来却是“我每次都要加急”。只核对条数，两次都会过关。

这次只在内存里手动清理一层摘要，另存的“送到南门”始终还在。没有下单。一次抽取失误也可能把建议写成偏好，单看错句无法判断有没有人故意投毒。

哪些默认设置一旦会多花钱，你希望助手每次都重新确认？

资料见《从零开始学 Agent 记忆》第 10 章。

#Agent记忆 #记忆安全 #数据治理 #RAG #AI产品
```

## 23 做个读书助手，需要向量库吗？

[稿件与出处](agent-memory-series/23-no-vector-db.md) · [01](agent-memory-series/images/23-no-vector-db-01.svg) · [02](agent-memory-series/images/23-no-vector-db-02.svg) · [03](agent-memory-series/images/23-no-vector-db-03.svg) · [04](agent-memory-series/images/23-no-vector-db-04.svg) · [05](agent-memory-series/images/23-no-vector-db-05.svg) · [06](agent-memory-series/images/23-no-vector-db-06.svg)

图包 `23-no-vector-db/01.png` 至 `06.png`

```text
做个读书助手，需要向量库吗？
```

```text
我想翻回一段讲写作拖延的文字。我的书架只收了两段摘录，B7 写着“迟迟不肯开始”，B8 写着“火车晚点”。

知道书号，查本人书架的 B7 就找到了。记得原句，用教材的关键词检索 BM25 也能找到。只记得“拖延”这个主题词，就搜不到了。

加上向量就行吗？我故意把“火车晚点”和“拖延”的相似度设为 0.8，目标段落设为 0.6。逐条算的排名完全符合设定，只拿第一条却找错了。

选型时我会把两道题分开。向量给出的近邻，读者觉得相关吗？换成近似索引，原来那些近邻还能找到吗？查书号可以直接比字段，找摘句先试原文搜索。

这次只在本机内存里做对照，没测真实语义模型、近似索引或并发速度。

你的书架里，按原句搜不到时，通常还能想起作者、主题还是阅读日期？

资料见《从零开始学 Agent 记忆》第 3 章。

#Agent记忆 #向量数据库 #技术选型 #搜索技术 #AI工程
```

## 24 助手又答错了，该翻哪一章？

[稿件与出处](agent-memory-series/24-book-summary.md) · [01](agent-memory-series/images/24-book-summary-01.svg) · [02](agent-memory-series/images/24-book-summary-02.svg) · [03](agent-memory-series/images/24-book-summary-03.svg) · [04](agent-memory-series/images/24-book-summary-04.svg) · [05](agent-memory-series/images/24-book-summary-05.svg) · [06](agent-memory-series/images/24-book-summary-06.svg)

图包 `24-book-summary/01.png` 至 `06.png`

```text
助手又答错了，该翻哪一章？
```

```text
回到第一篇。小周先存“以后别放香菜”，再存“上次点了牛肉面”。搜“香菜”，偏好排第一。换成“不加芫荽”，只剩牛肉面。

翻第 1–3 章，先查写入、窗口和检索。关掉写入顺序加分，再搜“不加芫荽”，这回什么都没找到。刚才入选的牛肉面，只是因为写得晚。

第 4–6 章帮你核对人、时间和适用范围。第 7–9 章再看原件放哪、哪些步骤可以复用、哪些偏好需要随时撤回。

按第 10 章再测两次。空账号搜“香菜”，结果为空。小周撤回偏好后，自己搜“香菜”还能看到牛肉面。按编号查清单，偏好确实删掉了。关掉加分再搜，结果也空了。

如果只能保留一条自动测试，你会选换说法、换账号，还是撤回后再问？

资料见《从零开始学 Agent 记忆》全书导读。

#Agent记忆 #学习路线 #开源教材 #Python学习 #智能体
```
