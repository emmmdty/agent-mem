# 从零开始学 Agent 记忆

![对话存进抽屉，检索时取出一张卡片](agent-memory-series/images/index-drawer.png)

昨天说了“以后别放香菜”，今天点餐还得再说一遍。要排查这件事，先看助手有没有存下这句话，再看新订单里有没有带上它。每篇用六张图拆开一个具体问题，最后一张可以留作检查清单。

## 从这三篇开始

1. [01 说过不要香菜，怎么又问我？](agent-memory-series/01-why-memory.md)　把偏好和订单换个顺序写入，看看同一句“照旧”能搜回什么。
2. [02 搜到相似工单，就能报进度吗？](agent-memory-series/02-retrieval.md)　两张工单编号相邻，核对哪一笔退款真的到账。
3. [03 入职当天，怎么查出两家雇主？](agent-memory-series/03-time.md)　两个库都写入确认句，其中一个还写入了入职计划。对照两边的任职表。

## 按问题找图

| 遇到的现象 | 先看哪篇 | 动手试一次 |
|---|---|---|
| 换了取件点，怎么知道旧值还在不在 | [04 新增和更新](agent-memory-series/04-lifecycle.md) | 先只看首条，再取两条，最后删掉最初的编号 |
| 对话变长，先前的要求消失了 | [05 窗口换位](agent-memory-series/05-long-context.md) · [15 摘要截断](agent-memory-series/15-paging.md) | 换两句的顺序，再查原句和编号 |
| 两次搜索合起来，正确工单反而落榜 | [06 编号分词](agent-memory-series/06-dense-bm25.md) · [07 双榜合并](agent-memory-series/07-rrf-trap.md) | 给两个榜单中的同一条记录分别算分 |
| 建了图，项目却连不上，或同名同事的职责混在一起 | [08 项目号和角色](agent-memory-series/08-multihop-graph.md) · [09 姓名和工号](agent-memory-series/09-entity-resolution.md) | 去掉项目号后的空格，再看验收单连上了哪个点 |
| 查不到原话，旧信息还在冒出来 | [10 清理派生事实](agent-memory-series/10-invalidation.md) · [11 回查来源](agent-memory-series/11-provenance.md) | 按消息编号找出从中提取的事实 |
| 改完一页笔记，只能从旧页点过去 | [12 双向链接](agent-memory-series/12-agentic.md) | 从试用页点回评审页，再删掉试用页复查 |
| 改成无糖，检索原话还在说少糖 | [13 写入动作](agent-memory-series/13-extract-update.md) · [14 归档摘要](agent-memory-series/14-memory-tiers.md) | 核对返回编号、原消息和摘要各自记了什么 |
| 导入件数也触发了保留工号的步骤 | [16 技能匹配](agent-memory-series/16-skill-memory.md) · [17 复盘窗口](agent-memory-series/17-reflection-trigger.md) | 给旧技能记一次成功，重试“导出本月件数” |
| 搬家后两栋楼都能查到同一团队 | [18 反查旧名单](agent-memory-series/18-parametric-vs-external.md) | 分别查办公楼、办公地点、办公地址，再反查两栋楼 |
| 搜到了关键词，答案却缺依据 | [19 手算指标](agent-memory-series/19-metrics.md) · [20 缺少返程](agent-memory-series/20-abstention.md) | 分别记录找到的证据和最后的回复 |
| 同名用户或第三方建议混进了偏好 | [21 账号隔离](agent-memory-series/21-user-isolation.md) · [22 来源核对](agent-memory-series/22-memory-poisoning.md) | 两人各存一个取件点。清理商家建议后，核对本人的单次要求 |
| 想给读书笔记加搜索 | [23 书架查找](agent-memory-series/23-no-vector-db.md) | 用两个账号分别搜同一书号，比较读回的摘录 |
| 想跟着教材继续做 | [24 十章排错索引](agent-memory-series/24-book-summary.md) | 选一条错例，改一个条件再测 |

## 看图试读

从仓库根目录运行 `python3 -B xiaohongshu/agent-memory-series/scripts/reader.py`，用浏览器打开生成的 `xiaohongshu/agent-memory-series/outputs/reader.html`。24 道题用到的图卡都嵌在这份文件里，可单独复制到离线设备。每周三题，选周后逐题看图，先说出依据再展开“核对理由”。切换题目会收起答案。页面不记录作答。

手机上看不清时，勾选“大字版图文”。页面会按行展示原图文字，表格每一行都带列名。翻题时保留显示方式，取消勾选可以对照原图。切换显示方式不会自动展开理由。

题目、理由和追问只改[试读题表](../research/2026-12-xhs-science-writing.md)。改图后先重建 SVG，再生成试读页。给上面的命令追加 `--check` 可检查文件是否同步。试读页单独生成，不放进发布压缩包。

## 按篇复算

每篇末尾都能找到[离线复算脚本](agent-memory-series/scripts/check_examples.py)。先在仓库根目录打开教材的 Python 环境。第一次建议连跑第 01 和 24 篇，两题都从空库开始。

```bash
cd xiaohongshu/agent-memory-series
PYTHONPATH=../.. python3 -B scripts/check_examples.py 01 24
```

第 01 篇先只写偏好，再用两种顺序写入偏好与牛肉面订单。第 24 篇把搜索词从“香菜”换成“不加芫荽”，再换账号、撤回偏好。读结果时看返回了哪条记录，列表非空也可能只剩上次点的面。

换成其他篇号可单独运行。第 03、08、09、10、11 篇需要教材的 `graph` 依赖。装好这些依赖的环境可运行 `PYTHONPATH=../.. python3 -B scripts/check_examples.py` 复算全部 24 篇。脚本只核对指定输入下的本机结果。手设向量、预设决策和事实表的模拟结果不能用来估计真实模型的表现。

改动数字后，先复算对应篇号。脚本会逐行核对第 05、10、15、17 篇的刻度，以及第 01–08、10–24 篇的全部 24 张表格。第 09 篇另按图里的实体关系核对三条连线。例如第 05 篇每种说法只试了两种顺序，写成 2/4 即使比例相同也会报错。

运行 `PYTHONPATH=../.. python3 -B scripts/check_examples.py 15 22` 可以看两组对照。第 15 篇图 03 逐轮核对两列字符上限和命中数。第 22 篇图 05 两次搜索都剩一条，脚本还核对了留下的记录编号、来源和原句。

制图命令另查刻度范围和色块宽度，不会重跑实验。装有 pytest 和 `graph` 依赖时，运行 `PYTHONPATH=../.. python3 -B -m pytest -q scripts` 会复跑全部 24 篇，并检查错填数字、列数和插画嵌入等情况。

### 教材改动后怎么复核

从仓库根目录运行 `python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py`。需要本地 Git 分支 `main` 和教材的 `graph` 依赖。脚本先列出跨目录引用缺失的文件，再用当前工作树和本地 `main` 已提交的教材代码各跑一次同一批稿件。输出不一致时会列出差异，样例断言失败时看对应的篇号和函数。

命令会打印本次使用的提交号。下次复核时，给命令加上 `--since 上次提交号`，例如 `--since 1125f16`。脚本比较两次教材版本，列出内容有变化的直接引用文件，以及当前稿件和调研笔记的引用行号。即使复算结果相同，也要读一遍这些位置，确认图文仍能得到教材支持。文件变化本身不会让检查失败。间接引用和外链不在这份清单里。

临时副本放在系列的 `outputs/` 下，运行结束自动清理，不切换分支。它不读取其他工作树未提交的改动，也不拉取远端。

## 导出发布包

[八周日历](CALENDAR.md) 列出全部 24 篇。[发布稿](PUBLISH.md) 可逐篇复制标题、正文、互动问题和标签，点图号预览。日历只建议顺序，不会自动发布。

另开终端，从仓库根目录运行以下命令。生成图卡和发布稿需要 Python 3.10 或更新版本。导出 PNG 还需要 `rsvg-convert`、`fc-list` 和中文字体，建议用 Noto Sans CJK SC。

```bash
cd xiaohongshu/agent-memory-series
python3 scripts/make_cards.py
python3 scripts/publish.py --png
python3 scripts/publish.py --png --check
```

- 改稿只改对应的编号 Markdown 文件，再运行上面三条 Python 命令。只核对 SVG、日历和发布稿时可用 `python3 scripts/publish.py --check`。
- 本机有 Chrome 或 Chromium 时，可另跑 `python3 scripts/check_layout.py`。它按稿件重新排版，测量各行宽度、画布边界和文字重叠。换字体后请重测，发布前仍需查看 PNG 缩图。
- 解压 `outputs/agent-memory-series.zip`，按篇名打开文件夹。按 01 到 06 顺序发六张 1080 × 1440 PNG，复制 `标题.txt` 和 `正文.txt`。`图文对照.txt` 用于校对。导出目录和压缩包均不入库。
- [图卡母版](agent-memory-series/images/) 共 144 张。文字、表格和图标由 SVG 绘制，场景插画嵌入封面。表格的逐行说明会补上列名，可在包内的 `图文对照.txt` 校读。[插画来源与提示词](agent-memory-series/VISUAL.md) 单列，旧底图 `cover-bg.png` 不参与导出。

## 编辑核对

[用第 10 篇逐图审稿](../research/2026-12-xhs-science-writing.md)附 24 道看图试读题、参考理由和平台资料出处。[教材调研笔记](../research/2026-12-agent-memory-landscape.md)列出论文、产品版本与可复算的错例。发布时请主动说明 AI 参与创作，保留正文里对虚构场景、手算和离线实验的说明。
