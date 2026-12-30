# W4 小红书图解与调研

## 最新交接

- 2026-12-30 07:13 +0800（台北），W4 lead，swarm/xhs，接 d6e5bfe。research/2026-12-agent-memory-landscape.md 五条复算命令统一从仓库根目录执行。19 和 20 只跑对应篇号，第 15 篇补独立命令和图 03 链接，第 22 篇补相同条数、不同剩余原句的图 05 对照。未改稿件、图卡或发布包。
- 验收 从笔记提取五条命令，用 PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py 逐组运行。19 20、20、15、13 至 18、01 04 05 21 22 24 各输出 9、4、5、23、14 行，输出篇号与命令一致。python3 -B tools/check_content.py 为 69 篇、670 引用、154 SVG 无错。main 仍为 72225f1，89 处引用、42 个目标、24 篇复算 65 行一致。上一批 505 项测试见下条。
- 下次教材更新后，在根目录运行 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py --since 72225f1，按输出核读稿件和调研的引用位置。未测真实模型、平台裁切和读者反馈。无遗留本席实验或定时任务，未合并、发布或 push。仅写 xiaohongshu、research 和本文件，08:30 收尾、09:00 前停，监督指令优先。

## 教材版本对照

- 2026-12-30 07:12 +0800（台北），W4 lead，swarm/xhs，接 e87e434。接棒时工作树干净。系列 scripts/check_main.py 新增可选 --since，附 test_check_main.py 和 xiaohongshu/README.md 说明。下次从根目录运行 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py --since 72225f1。比较本地已提交的教材版本，列出直接引用文件有变化的稿件与行号，仍需核读正文。无参数用法不变。
- 实测 1125f16 到 72225f1 命中三份教材、六篇稿件。第 6 章改过渡句、附录 B 改节号，第 7 章的归档与摘要实验与 14、15 一致，六篇无需改稿。传 72225f1 无变化，传 db1ba41 能定位到调研笔记第 90 行，传全零提交号退出 2。系列 Ruff 两项、reader.py --check、publish.py --check 通过。根目录按上条 PYTHONPATH 跑 python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 505 passed。tools/check_content.py 69 篇、668 引用、154 SVG 无错。89 处引用、42 个目标，24 篇复算 65 行一致。
- 未决与下一步 调研笔记第 99 行“用上文同一条复算命令”最近的命令只跑 20，不能复算 15。补可单独执行的命令，对齐 22 的误删对照并重跑文中各组命令。仅写 xiaohongshu、research 和本文件，未合并、发布或 push。08:30 收尾、09:00 前停，监督指令优先。

## 封面手势

- 2026-12-30 07:08 +0800（台北），W4 lead，swarm/xhs，接 faa966d。修改系列 scripts/make_cards.py 和 24 张封面 SVG，右下提示统一为“← 向左滑动”。逐张核对发布 PNG 的手势区，另按 git show HEAD 对比了改前的 SVG，24 张封面只改这一行，120 张内页逐字节不变。
- 验收 系列目录 Ruff 两项、python3 -B scripts/make_cards.py 及 --check、TMPDIR=outputs python3 -B scripts/check_layout.py（144 图、1663 文本）、reader.py --check、publish.py --png 及 --png --check（216 项）、unzip -tq outputs/agent-memory-series.zip 全部通过。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 499 passed。tools/check_content.py 为 69 篇、668 引用、154 SVG 无错。check_main.py 对 main 72225f1 核查 89 处跨目录引用和 42 个目标，24 篇复算 65 行一致。
- 发布包与大字版试读页分别在系列 outputs/agent-memory-series.zip 和 outputs/reader.html，按约定不提交。未验平台实际裁切或读者反馈。main 更新后重跑系列 scripts/check_main.py 并核读变化的章节。无遗留本席实验或定时任务，未合并、发布或 push。仅写 xiaohongshu、research 和本文件。08:30 收尾、09:00 前停，监督指令优先。

## 离线试读大字版

- 2026-12-30 07:08 +0800（台北），W4 lead，swarm/xhs，接 6c8c2b9。接棒时工作树干净，main 仍为 72225f1。按 320 像素视口和图宽估算，第 16、20、22 题图中部分字只有约 10 像素。已改系列 scripts/reader.html、reader.py、test_reader.py 和 xiaohongshu/README.md，提供可切换的大字版图文。逐行复用图卡读屏文案，表格保留列名，翻题保留大字模式并收起答案。不记录作答，不改发布压缩包。
- 验收 系列目录 python3 -B scripts/reader.py 及 --check、Ruff 两项通过。Playwright 用 Chrome 在 320、390、768、1200 四种宽度逐题验收大字版，96 次都满足行文与原图说明一致、正文字号至少 19 像素、翻题收起理由和无横向溢出。另验空格切换、展开理由后切回原图，复看 22 手机和 15 桌面截图。临时预览和浏览器均关闭。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 499 passed。tools/check_content.py 为 69 篇、668 引用、154 SVG 无错。check_main.py 89 处引用、42 个目标、65 行输出一致。
- 未决与下一步 复看 24 张封面缩图，发现所有封面右下角的“向左滑动”旁是向右箭头。统一手势提示与箭头方向，重验发布包。只写 xiaohongshu、research 和本文件，未发布、合并或 push。08:30 收尾、09:00 前停，监督指令优先。

## 第二十二篇误删对照

- 2026-12-30 07:03 +0800（台北），W4 lead，swarm/xhs，接 8f8a3eb。第 22 篇稿件、图 05、发布稿、试读题表、README、scripts/check_examples.py 和 test_tables.py 已同步。区分第 10 章检索前五名的副本占比与配送例子的按来源清理。两次都从三条“加急”记录开始，先删商家原话，只改第二次删除的编号。按来源删掉错误摘要后留下“仅这单加急”，误删单次要求后留下“我每次都要加急”。均剩一条，另存的南门均保留。未调用生成模型、下单或采集反馈。
- 系列目录 PYTHONPATH=../.. python3 -B scripts/check_examples.py 15 22 通过。系列 Ruff 两项、make_cards.py 22 和全量 --check、TMPDIR=outputs python3 -B scripts/check_layout.py（144 图 1663 文本）、reader.py 及 --check（24 题）、publish.py --png 和 --png --check（216 项）、unzip -tq 通过，复看图 05 缩图。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 499 passed。tools/check_content.py 为 69 篇、668 引用、154 SVG 无错。check_main.py 对本地 main 72225f1 核查 89 处跨目录引用和 42 个目标，24 篇复算 65 行一致。
- 两处外部配图引用已核读。第 15 篇已去掉旧曲线，旧图及本分支教材脚本中的模型比较未动。下次 main 变化时，从根目录重跑 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py，按差异核读教材。发布包和试读页在系列 outputs 下，按约定不入库。无遗留本席验证或定时任务，未操作远端、合并、发布或 push。仅写 xiaohongshu、research 和本文件。08:30 收尾、09:00 前停，监督指令优先。

## 第十五篇对照图

- 2026-12-30 07:01 +0800（台北），W4 lead，swarm/xhs，接 7ef3f17。工作树起初干净，无遗留本席验证。第 15 篇已改引本系列图 03，保留第 7 章、摘要实验和换页代码入口。新增双刻度排版、图文对照和复算测试。原文 8 个关键词，首轮摘要长 54 字符，固定 78 组命中 5、5、5、5、5，递减组命中 5、5、5、3、2。第四轮截在“下”，第五轮截在 XR-2。未测生成模型。
- 系列目录用 PYTHONPATH=outputs/libs:../.. TMPDIR=outputs。Ruff 两项、python3 -B scripts/check_examples.py 15、make_cards.py 15、check_layout.py（144 图 1663 个文本）、publish.py --png 和 --png --check（216 项）、unzip -tq 通过，复看图 03 缩图和图文对照。根目录用 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:.，python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 498 passed。tools/check_content.py 69 篇、666 引用、154 SVG 无错，reader.py --check 24 题通过。check_main.py 对 main 72225f1 核对 89 处引用和 42 个目标，24 篇复算 64 行一致。
- 下一步 第 22 篇“安全图示”展示第 10 章前五名的副本占比，图卡讲按来源删除。标清两个实验的区别，核对第 22 篇样例及链接。仅写 xiaohongshu、research 和本文件，未合并、发布或 push。08:30 收尾、09:00 前停，监督指令优先。

## 轮换记录

- 本次轮换二次确认时间 2026-12-30 06:58:33 +0800（台北）。
- 监督轮换，台北时间 2026-12-30 06:57 +0800。W4 lead，swarm/xhs，接 b26f553。已暂停新任务。交接前工作树干净，本次只读核对，无其他改稿或代码待提交。本席未创建 schedule 或定时任务，无待取消项。无在跑的本席本地验证，未操作远端实验，未合并、发布或 push。
- 本次复跑 `PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py`，main 72225f1，90 处跨目录引用的 43 个目标都在，24 篇复算 64 行一致。前次 491 项测试、试读页和发布包验收见下条。
- 未决 15-paging.md 的“教材曲线”仍指向 docs/images/fig-7-2-summary-decay-light.svg。旧图第 3121 行声称 LLM 退化更慢，离线规则实验没有验证该结论。main 第 7 章 7.4.1 已改引 chapter7/images/summary-limits.svg，本支没有该文件。只查路径存在无法发现此问题。两组五轮实际命中数分别为 5、5、5、5、5 和 5、5、5、3、2。尚未改图和稿件。
- 下一步 先核对 git 和 main，再将第 15 篇旧曲线引用换为本系列可复算的固定与递减上限对照图，保留章节和摘要实验入口。核对图文说明、复算测试、发布包与 main 兼容性。仅写 xiaohongshu、research 和本文件，不动 docs。08:30 收尾、09:00 前停，监督指令优先。

## 前次复核

- 2026-12-30 06:54 +0800（台北），W4 lead，swarm/xhs，接 c19d2ee。新增系列 scripts/check_main.py 和 test_check_main.py，xiaohongshu/README.md 补复核命令。接棒或主分支变化时从仓库根目录运行 `PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B xiaohongshu/agent-memory-series/scripts/check_main.py`。它固定本地 main 提交号，检查外部目录文件路径，再将同一套 24 篇分别对工作树和临时教材副本复算，报告字节差异。无需切分支，不读别的工作树未提交修改。
- 实测 main 72225f1，90 处跨目录引用，43 个目标均存在，64 行复算输出一致。系列目录相对 PYTHONPATH=outputs/libs:../.. 也通过。系列 Ruff 两项通过。根目录使用上述 PYTHONPATH，python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 491 passed。tools/check_content.py 为 69 篇、666 引用、154 SVG 无错。reader.py --check 24 题、publish.py --png --check 144 图及 216 项发布包通过。
- 本轮另完成 5efb793 试读题表和 c19d2ee 离线试读页，浏览器验收见下条。无在跑进程、远端实验或定时任务。下一步 主分支若有变更，用新命令先定位差异。它只查文件存在和本机输出，涉及正文含义仍要按图核读。仅写 xiaohongshu、research 和本文件，未合并、发布或 push。08:30 收尾、09:00 前停，监督指令优先。

## 试读页与前次验收

- 2026-12-30 06:52 +0800，W4 lead，swarm/xhs，接 5efb793。已用 research/2026-12-xhs-science-writing.md 的同一张题表生成离线试读页。代码在 xiaohongshu/agent-memory-series/scripts/reader.py、reader.html、test_reader.py，命令见 xiaohongshu/README.md。成品是系列 outputs/reader.html，可单独复制，按约定忽略。与 216 项发布 ZIP 分开，未收集反馈或发布。
- 验收 python3 -B xiaohongshu/agent-memory-series/scripts/reader.py 及 --check、publish.py --check、系列 Ruff 两项通过。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 487 passed。tools/check_content.py 检查 69 篇、666 引用、154 SVG 无错。用 Playwright 在 320、390、768、1200 宽度分别逐题核图、展开理由、翻页及查横向溢出，共 96 次通过。另验八周跳转、键盘、上一题与后退。Chrome 禁用域名解析后打开本地文件第 22 题。复看手机与桌面截图。临时预览和浏览器已关。
- 下一步 main 仍为 72225f1，变动后需重跑两边的 24 篇输出和跨目录链接核对。试读题只改原调研表，换图先重建 SVG。Playwright CLI 不接受 file 协议，回环预览时 TMPDIR 用短路径。仅写 W4 范围，未合并、发布或 push。08:30 收尾、09:00 前停，监督指令优先。

- 2026-12-30 06:49 +0800，W4 lead，swarm/xhs，接 b15a06e，main 仍为 72225f1。核对发现索引写三题，实际只有七题。现已在 research/2026-12-xhs-science-writing.md 补齐 24 篇看图试读题、理由和追问，每题直连一张图，更新 xiaohongshu/README.md。
- 验收 用 make_cards.pages 对照 24 道题与对应篇号、图号和 SVG 文件名，逐题核对图意，系列 check_examples.py 复算通过。python3 -B tools/check_content.py 检查 69 篇、665 引用、154 SVG 无错。没有真实试读数据。下一步 从同一张题表生成本地离线看图页，分开题目和理由，保留发布包原结构。只写 W4 范围，不发布、不 push，08:30 收尾、09:00 前停。

- 2026-12-30 06:45 +0800（台北），W4 lead，swarm/xhs，接 50809d6。接棒时工作树干净，main 为 72225f1，无遗留本地验证。c3750d7 完成 01、04、05、21、22、24 审校，更新 6 篇、17 张 SVG、日历、发布稿、系列索引、调研笔记和 3 个脚本。四批共 24 篇均已复审。发布包在 xiaohongshu/agent-memory-series/outputs/agent-memory-series.zip，按约定忽略。
- 实测 01 两条记录对调，偏好从落选变成第一名。04 只取首条都得到西柜，取两条才看见新增那组的东柜。05 教材 pinned 同时保留开头三条，改说“花生我碰不得”仍能留在第 3 轮。把 n_sink 设为 0 后，改写句两次都丢，原句两次都在。21 B 的清单从空到西柜再到空，A 一直是东柜。22 清理商家原话和一层摘要，仍保留本人确认的“仅这单加急”。24 撤回后只剩订单，关掉写入顺序加分再搜“香菜”才为空。仅离线模拟，未测真实登录、模型、缓存或下单。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. TMPDIR=outputs，python3 -B scripts/make_cards.py 01 04 05 21 22 24 和全量 --check、check_layout.py（144 图 1641 个文本元素）、publish.py --png 与 --png --check（216 项）、unzip -tq 通过，复看 36 张缩图。系列 Ruff 两项通过。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 481 passed。测试从稿件枚举并核对 24 张表格和 4 张刻度图均有复算。tools/check_content.py 69 篇、647 引用、154 SVG 无错。main 72225f1 的教材代码隔离快照和本支 24 篇复算 64 行逐字节一致。90 处跨目录引用的 43 个本地目标均在 main。
- 下一步 如主分支教材代码或章节路径更新，先复核 05 的开头保留、08 和 09 的图结构、10 和 18 的章节接口，再全量复算与查链接。无在跑实验，未建定时任务，未合并、发布或 push。仅写 xiaohongshu、research、WORKBOARD-W4.md，08:30 收尾、09:00 前停，监督指令优先。

## 前次记录

- 本次轮换二次确认时间 2026-12-30 06:40:06 +0800（台北）。
- 监督轮换，台北时间 2026-12-30 06:38:52 +0800。W4 lead，swarm/xhs，接 eaa2fc1。已暂停新任务，90ad15e 提交后工作树干净。本席未创建 schedule 或定时任务，无待取消项。无在跑本地验证，未触碰远端实验，未合并、发布或 push。
- 已完成 13–18 批量审校。6 篇、18 张 SVG，含 6 张新实测表。同步日历、发布稿、索引、research/2026-12-agent-memory-landscape.md 和系列 scripts/check_examples.py、test_tables.py。24 篇均纳入系列 pytest。发布包在 xiaohongshu/agent-memory-series/outputs/agent-memory-series.zip，按约定忽略。
- 实测 13 跳过 B 返回 B 但未写入，更新后 A 的摘要来源指向 C，原消息表只有 A。14 归档前交换逗号两侧，留下 P7，丢了去年复盘。15 字符上限 32 得 XR-204，33 才有完整编号。16 手动记一次成功后，导出本月件数从 0.0625 升至 0.125，误命中保留编号。17 复盘归零后只加一条 10 分记录，两轮仍共用 B、C。18 删除东楼旧名单后反查答不知道，没登记的办公地址也答不知道。仅离线模拟，未改模型权重、未操作真实表格。
- 验收 系列目录 PYTHONPATH=outputs/libs:../.. TMPDIR=outputs，make_cards.py 及 --check、check_layout.py（144 图 1611 个文字元素）、publish.py --png 及 --png --check（216 项）、unzip -tq 均通过，复看 36 张缩图。系列 Ruff 两项通过。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 475 passed。tools/check_content.py 69 篇、636 引用、154 SVG 无错。main 72225f1 隔离快照和本支 24 篇复算 61 行一致，88 处跨目录引用的 43 个本地目标均在 main。
- 未决及下一步 接棒先核对 main 和工作树，再整批复审余下 01、04、05、21、22、24 的偏好撤回、账号隔离和来源边界。未启动此批。注意 16 的使用成功为人工注入，17 两轮来源重合。仅写 xiaohongshu、research、WORKBOARD-W4.md，08:30 收尾、09:00 前停，监督指令优先。

- 台北时间 2026-12-30 06:31 +0800，W4 lead，swarm/xhs。接 849d5f1 时工作树干净，无遗留实验。f39770c 已审校 03、08、09、10、11、12，改 6 篇、15 张 SVG、发布稿、日历、索引、调研笔记与 3 个系列脚本。新增 5 张表、1 张称呼与工号连线图和 17 项测试。发布包在 xiaohongshu/agent-memory-series/outputs/agent-memory-series.zip，按约定忽略。
- 实测 4 月 4 日零点前一微秒仍有两家雇主，零点变成两条长风。P7 后接空格或中文逗号都能连上项目号，紧贴汉字时验收单没有实体边。按 GraphMemory._graphs 中的实体边逐条核对林青和小林的工号，排除原文节点。7 月 30 日删原话后按 29、30 日查有效事实为 1、0，清派生事实后为 0、0。搬家记录 3 月 5 日已入表，4 月 4 日才生效。P7 试用页改写后，只有评审页能点过去。仅离线规则和模拟，未请求真实模型。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. TMPDIR=outputs，python3 -B scripts/make_cards.py 03 08 09 10 11 12 及全量 --check、check_layout.py（144 图 1575 个文本）、publish.py --png 及 --png --check（216 项）、unzip -tq 通过，已看 36 张缩图及调整后的 3 张。系列 Ruff 两项通过。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 得 451 passed。tools/check_content.py 69 篇、623 引用、154 SVG 无错。main 72225f1 隔离快照与本支 24 篇复算 56 行逐字节一致，87 处跨目录引用的 43 个本地目标均在 main。
- 下一步 已单独复跑 13–18，尚未改这批。建议整批核对原文与摘要、归档提回、技能误触、复盘窗口和搬家旧名单。第 16 篇“导入本月件数”会误命中，换成“统计本月件数”才落空。08、09 复算要读取教材内部图结构，主分支接口变化时重测。仅写 xiaohongshu、research、WORKBOARD-W4.md。无在跑实验，未合并、发布或 push。08:30 收尾，09:00 前停，监督指令优先。

- 本次轮换二次确认时间 2026-12-30 06:25:08 +0800（台北）。
- 监督轮换 2026-12-30 06:23 +0800，W4 的 lead，分支 swarm/xhs。已暂停新任务，核对 7056b80 后工作树干净。本席没有创建 schedule 或定时任务，无待取消项，无在跑本地实验。未触碰远端任务，未合并、未发布、未 push。
- 本轮提交 6c86060 增加四篇刻度复算和越界测试，bdcd672 修复 10、18 与主分支章节脚本的兼容性，7056b80 完成六篇检索与评测审校、七张实测表和三幅无字插画。最近一次全套验收 434 passed，24 篇对 main 72225f1 复算输出 56 行一致，144 图 1545 个文字元素通过版面检查，发布包 216 项通过，详见下条。发布包位于 xiaohongshu/agent-memory-series/outputs/agent-memory-series.zip，按约定忽略。
- 未决与下一步 03、08、09、10、11、12 的稿件与脚本已读，尚未启动本批改稿或生图。接棒先核对 git 与 main，再整批审校有效时间、同名节点、项目号空格、来源和双向链接。系列目录使用 PYTHONPATH=outputs/libs:../..，Chrome 使用 TMPDIR=outputs 避免套接字路径超长。仅写 xiaohongshu、research、WORKBOARD-W4.md，08:30 收尾、09:00 前停，监督指令优先。

- 时间 2026-12-30 06:23 +0800，swarm/xhs，接 bdcd672。整批复核 02、06、07、19、20、23，改 6 篇和 19 张 SVG、发布稿、日历、README、VISUAL、调研笔记与系列脚本。内置 ImageGen 的 02 退款工单、20 去程票、23 书架无字插画转存 images/scenes/，嵌入封面。七张表格逐行对照实验，SVG 说明和图文对照逐行补表头。
- 实验 XR-2050 后加英文句点搜空，换中文句号可命中。两路都取三条时，融合分数显示四位小数会掩盖名次差异。手排 XB、BX、BA 对照召回率与倒数排名。空库多加一道无证据的座位题，平均召回率从 1/2 升至 0.6667，注意 harness._mean 取四位小数。两个账号的 B7 各自返回不同摘录，未测试语义模型或近似索引。
- 验证 复看六篇原图和 10 张新版缩图。系列目录 python3 -B scripts/make_cards.py 及 --check、TMPDIR=outputs python3 -B scripts/check_layout.py（144 图 1545 文本）、publish.py --png 和 --png --check（216 项）、unzip -tq 通过。根 PYTHONPATH 加载系列 outputs/libs 和根目录，python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts 434 passed，系列 Ruff 两项通过。tools/check_content.py 69 篇 616 引用 154 SVG 无错。main 72225f1 隔离快照与当前 24 篇复算 56 行一致，85 处指向外部目录的 43 个本地目标都在。
- 下一步 整批复核 03、08、09、10、11、12 的时间线、关系和来源。视觉优先讲清日期、指向与缺边，保留本地实测边界。仅写 xiaohongshu、research、WORKBOARD-W4.md。无遗留实验，未发布、未 push，08:30 收尾、09:00 前停，监督指令优先。

- 时间 2026-12-30 06:15 +0800，swarm/xhs，接 6c86060。修复第 10、18 篇与 main 的接口冲突，修改复算脚本、两篇稿件、第 5 图各一张、PUBLISH.md 和 research 科普笔记。10 改为从教材数据集建时序库，按 m11 追来源。删原话后查当天与前一天分别为 0 和 1，清派生事实后均为 0。18 用 ToyModel.facts 手动改行，补西楼名单仍有东楼旧记录，另删旧行后东楼答不知道。未动模型权重。
- 验证 通过 git archive 提取 main 72225f1 的 minimem 和章节脚本至本席 outputs 临时目录，两棵树的 check_examples.py 全 24 篇输出 52 行逐字节一致，83 处跨目录链接的 43 个目标均在 main。临时目录已清退。根 python3 -B -m pytest -p no:cacheprovider tests xiaohongshu/agent-memory-series/scripts/test_scales.py 为 422 passed。ruff check 和 format --check 通过，tools/check_content.py 69 篇 610 引用 154 SVG 0 错。
- 导出 系列目录 make_cards.py 10 18、全量 --check、TMPDIR=outputs python3 -B scripts/check_layout.py 144 图 1497 文本、publish.py --png 和 --png --check 216 项均通过，已复看两张缩图。离线验证，未发布、未合并或 push，无遗留实验。
- 下一步 按最新提醒整批推进。优先审校搜索与评测相关稿件的例子、术语、图文对照及版面，结合实际离线案例改图并整批验收。W4 限 xiaohongshu、research、WORKBOARD-W4.md，08:30 收尾、09:00 前停，监督指令优先。

- 时间 2026-12-30 06:14 +0800，swarm/xhs，接 c7327ee。接棒时工作树干净，无遗留实验。系列 scripts/make_cards.py 拦截分数越界、格式错误和宽度不足，scripts/check_examples.py 对照 05、10、15、17 的 12 行标签和实测计数。补 scripts/test_scales.py 与 xiaohongshu/README.md。未改图稿。
- 验证 系列目录用 PYTHONPATH=outputs/libs:../.. 跑 python3 -B scripts/check_examples.py，24 篇 50 行。python3 -B -m pytest -p no:cacheprovider scripts/test_scales.py 通过 16 项，含 1/85 零宽、1/100 负宽、等比例错填、错标签。ruff check scripts、ruff format --check scripts、make_cards.py --check、publish.py --png --check 通过，144 张 SVG、216 个包内文件。TMPDIR 绝对路径太长导致 Chrome 套接字失败，改用 TMPDIR=outputs python3 -B scripts/check_layout.py 后 144 图 1497 文本通过。根 python3 -B tools/check_content.py 得 69 篇 610 引用 154 SVG 无错。
- 未决与下一步 在 outputs 临时目录用 main 72225f1 的 minimem 与四个章节脚本复测，10 因第 5 章取消 build 抛 KeyError，18 因第 9 章 ToyModel 不再接受 inverse 抛 TypeError。改用教材数据集直接建库、事实表手工改行，复核旧分支与 main 的完整输出，再核正文与发布包。未合并、未 push，无在跑实验。W4 限 xiaohongshu、research、WORKBOARD-W4.md，08:30 收尾、09:00 前停，监督指令优先。

- 时间 2026-12-30 02:16 +0800，swarm/xhs，接 48e9852。收到监督轮换指令，已暂停新任务。仅补本交接，无未提交的代码或图稿改动。
- 已核证据 接棒时 git 工作树干净。读取 main 的 db1ba41 快照，将 minimem 与 4 个直接调用的章节脚本复制到本席 outputs 下临时目录，搭配 W4 脚本和稿件离线复跑 24 篇。与当前分支的 50 行输出逐字节一致，83 处指向 W4 以外的本地引用均能在 main 树中找到。第 12 篇改写后单向链接、第 17 篇复盘窗口 2 条无产出和 3 条归零均未变。未合并其他分支，临时目录已清退。
- 未决项 在内存里用 dataclasses.replace 替换第 05 篇第 4 图第一行的 0/2，Art.render 对 3/2、-1/2、1/0 均未报错，1/100 输出负宽度。未修改源文件。当前 05、10、15、17 四张刻度图尚未直接对照实验结果，现有复算只核代码。
- 下一步 在系列 scripts/make_cards.py 的刻度分支检查分母为正、分子在 0 至分母之间、色块宽度为正。scripts/check_examples.py 将四组实测计数和稿件刻度逐行对照。复测前述反例及合法范围内误填，重跑全系列和发布校验。未创建 schedule 或定时任务，无待取消项，本席无在跑实验，未启动或终止任何远端任务，未 push。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停，监督指令优先。

- 时间 2026-12-30 02:09 +0800，swarm/xhs，接 22deb52。更新 xiaohongshu/README.md 与系列 scripts/check_examples.py，支持指定一篇或多篇，原命令仍跑全套。01 和 24、19 和 20 已拆开，按需导入图模块。接棒后四批合计改 9 篇和 32 张图，24 篇均有可独立运行的离线样例。
- 验证 系列目录 PYTHONPATH=../.. python3 -B scripts/check_examples.py 01 24 通过。逐篇用子进程核对，19 篇在无 networkx 环境通过，03、08、09、10、11 加载 outputs/libs 后通过，缺依赖时提示篇号。逐篇结果与全量一致，测试乱序、重复、错误篇号、-O。ruff check scripts、ruff format --check scripts、python3 -B scripts/publish.py --check 通过。根 python3 -B tools/check_content.py 为 69 篇 610 引用 154 SVG 0 错。
- 产物 最近一次导出在 22deb52，后续只改复算入口和 README。outputs/agent-memory-series.zip 共 216 项，含 144 张 PNG，本地忽略未入库。全仓 406 测试及版面结果见下条。未跑真实 API、权重编辑、GPU 或远端任务，未发布、未 push，无在跑实验或定时任务。
- 下一步 W4 图稿与离线样例已齐。合并教材改动后先在系列目录用 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py 重核，特别留意 12 的单向链接和 17 的复盘最少条数。若实现变动，先核实再改稿。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停，监督指令优先。

- 时间 2026-12-30 02:08 +0800，swarm/xhs，接 a056a55。更新第 18、22、23 篇与 13 张 SVG、发布稿、scripts/check_examples.py。全系列 24 篇均有离线样例。
- 实验 18 只用第 9 章 ToyModel 的事实表，两组都保留白鹭组在东楼的旧名单，未编辑模型权重。22 WriteFilter 放行商家原话和手填错误摘要，删原话后按来源另删摘要，保留本人确认的南门。23 BM25 搜“拖延”无结果，手设相似度 0.8 的干扰段排在 0.6 的目标段前面。未测语义模型、近似索引或外部服务。
- 验证 根 TMPDIR 指向系列 outputs，PYTHONPATH 加载 outputs/libs 与根目录，python3 -B -m pytest -p no:cacheprovider tests 通过 406 项。系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1497 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，复看 18、22、23 缩图。根 python3 -B tools/check_content.py 为 69 篇 609 引用 154 SVG 0 错。优化模式会跳过断言，已复测 -O 明确退出。
- 下一步 第 01 篇只需 BufferMemory，但脚本顶层导入了 GraphMemory，未加载 outputs/libs 时报缺 networkx。支持按篇运行，延迟导入图依赖，改 README 后用基础环境与含图依赖环境复测。不动教材库。无遗留实验。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停，监督指令优先。

- 时间 2026-12-30 02:05 +0800，swarm/xhs，接 d35d8b3。更新第 01、04、20、24 篇稿件与 8 张 SVG、发布稿、scripts/check_examples.py。
- 实验 BufferMemory 存偏好后再存牛肉面，搜“照旧，来碗面。”只返牛肉面。换账号为空，换“不加芫荽”和撤回偏好后搜“香菜”仅返牛肉面，取消时间加分后为空。新增或更新西柜后同删原编号，分别剩西柜或空。去返程调换两地，关闭时间加分均得 6/11，评测脚本在空库下两题均为空，未生成回答。
- 验证 根 python3 -B -m pytest -p no:cacheprovider tests/test_buffer.py tests/test_eval.py 通过 37 项。系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，复看 8 张缩图。根 python3 -B tools/check_content.py 为 69 篇 603 引用 154 SVG 0 错。
- 下一步 已试第 9 章 ToyModel 的 ripple 开关，旧东楼仍指向白鹭组。第 22 篇虚构的商家建议与误写摘要通过 WriteFilter，删原句仍有摘要。第 23 篇“拖延”搜不到“迟迟不肯开始”。补齐这三篇离线对照。无遗留实验。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停，监督指令优先。

- 时间 2026-12-30 02:04 +0800，swarm/xhs，接 d63a660。第 12、17 篇稿件、11 张 SVG、发布稿和 scripts/check_examples.py 已更新。
- 实验 白鹭 P7 评审搭配 P7 或 P8 试用，向量相似度均固定为 0.6。门槛 0.4 都双向链接，直接 update 试用内容后仅评审指向试用，删除试用后链接清空。门槛 0.61 都没连。关闭决策，未测论文模型。第 17 篇累计 10 分，窗口 2 条时无产出且仍为 10，窗口 3 条时生成按分数排序的摘录并归零。未改 minimem。
- 验证 根 python3 -B -m pytest -p no:cacheprovider tests/test_agentic.py tests/test_skill.py 通过 45 项。系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，复看 12、17 缩图。根 python3 -B tools/check_content.py 为 69 篇 600 引用 154 SVG 0 错。
- 下一步 已试 01、24 两条点餐记录，默认搜“不加芫荽”只返牛肉面，关闭时间加分后为空。20 去返程只交换两地，字集合相同。补入脚本和图卡。无遗留实验或远端操作。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停，监督指令优先。

- 本次轮换确认时间 2026-12-30 02:00:23 +0800。
- 时间 2026-12-30 01:58 +0800，swarm/xhs，接 c37cbc0。更新 16-skill-memory 稿件与图卡、PUBLISH.md 和 scripts/check_examples.py。
- 实验 监督交接，已暂停新任务。前批 3c6f8ec 完成 02、06 退款 BM25，a26a22f 完成 07 双榜，c37cbc0 完成 14 周报归档。本批 16 预设 ScriptedLLM 技能“导入固定宽度的员工编号”。导入位数不固定的员工编号、导入本月件数都误命中，统计本月件数未命中。漏填位数时原样保留占位符，未实际导表或调用真实模型。python3 -B -m pytest -p no:cacheprovider tests/test_skill.py 通过 24 项。本席未创建 schedule 或定时任务，无待取消项。浏览器和本地验证均已结束，未发起或终止远端实验，未 push。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，复看该篇六张缩图。根 python3 -B tools/check_content.py 为 69 篇 599 引用 154 SVG 0 错。
- 下一步 接棒后先核 git 和本记录，再看 12 白鹭项目。已读 minimem/agentic.py，尚未实测。建议固定两条笔记，核对同名不同编号时的双向链接、改写后是否对称和删除后有无残留。区分教材模拟与论文机制，不改 minimem。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:57 +0800，swarm/xhs，接 a26a22f。更新 14-memory-tiers 稿件与图卡、PUBLISH.md 和 scripts/check_examples.py。
- 实验 近期容量 1 条，k=3，默认搜两条，含归档搜三条。开启归档摘要后提回常驻层仍缺 P7，空库关闭摘要重测才读回原件。假向量只用来跑接口，不看排名。python3 -B -m pytest -p no:cacheprovider tests/test_layered.py 通过 24 项。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，复看该篇六张缩图。根 python3 -B tools/check_content.py 为 69 篇 598 引用 154 SVG 0 错。
- 下一步 第 16 篇预设技能触发词“导入固定宽度的员工编号”。已试导入本月件数也命中，统计本月件数未命中，漏填位数会留下占位符。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:56 +0800，swarm/xhs，接 3c6f8ec。第 07 篇沿用 02 的两张单，加退款到账通知模板。更新 6 张图、PUBLISH.md 和 scripts/check_examples.py。
- 实验 手工单位向量限定顺序 ABC，教材 BM25 算出 CBA。用 VectorMemory 取每路前两条，RRF 合并后模板 B 为 0.032258，A、C 各 0.016393。每路取三条，A、C 同分 0.032266 超过 B，未假设并列顺序。未测真实语义模型。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过。已看 07 六张缩图。根 python3 -B tools/check_content.py 为 69 篇 597 引用 154 SVG 0 错。
- 下一步 14 周报分层例。已试近期容量一条，去年复盘归档后默认搜索找不到，打开 include_archival 后只剩“去年复盘”，promote 也不恢复 P7。关掉归档摘要重建可取原件。随后核 16 技能条件。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:54 +0800，swarm/xhs，接 7e7556c。已更新 02、06 篇、11 张 SVG、PUBLISH.md 和 scripts/check_examples.py。接棒时无未提交改动。
- 实验 同一账号两张退款单，VectorMemory 仅开 BM25，k=2，交换写入顺序结果一致。“XR-2049 的钱退了吗？”只返 2049；“XR-2049 到账了吗？”原分 0.693 对 2.079，默认只返 2050，取消相对门槛后 2049 排第二。只搜到账，尚未和已经同分。第 06 篇把 2050 改写成款项已返还，查询里去掉横线换空格后为空，口语问法只命中 2049 的“退”。未测语义向量或模型回答。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1500 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，12 张缩图复看。根 python3 -B tools/check_content.py 为 69 篇 597 引用 154 SVG 0 错，python3 -B -m pytest -p no:cacheprovider tests/test_vector.py tests/test_utils.py 通过 52 项。
- 下一步 第 07 篇用第 02 篇的工单加退款到账通知模板，手设向量，实跑混合检索。已试每路 2 条时模板第一，3 条时两张工单同分领先。 仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:49 +08，swarm/xhs，接 cd23535。已更新 08、09 两篇、7 张 SVG、PUBLISH.md、README.md 和 scripts/check_examples.py。第 02 篇索引改成编号相邻，2049 和 2050 有两位不同。03、11 实验见下条。
- 实验 教材 RuleExtractor 补入人名，GraphMemory 用 ppr 建图。去掉 P7 和汉字之间的空格后，验收单没有连上任何实体。负责和评审都抽成“相关”。两位林青共用姓名节点，E17 的别名小林另占一个节点。只测建图，未测搜索排名或真实回答。初探默认模式提示回退到假向量，最终脚本用纯图模式。无在跑实验、浏览器或定时任务，未 push。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1503 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过，已复看 08、09 共 12 张缩图。根目录 PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -p no:cacheprovider -m 'not slow and not needs_gpu and not needs_api' 通过 406 项。git ls-files 选出 99 份 Python 文件，ruff check 与 format --check 通过。python3 -B tools/check_content.py 为 69 篇 596 引用 154 SVG 0 错。
- 未决与下一步 第 02、06 篇核对退款问句和编号的实际 BM25 排名，注意区分虚构的错误榜单与程序输出、分词命中与否定词理解。仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:47 +08，swarm/xhs，接 d5d2bf2。接棒时工作树干净，无遗留实验，旧样本与 216 项发布包复核通过。
- 已完成 第 03、11 篇换成可复算的离线实验，更新 11 张图、PUBLISH.md 和 scripts/check_examples.py。3 月 5 日的计划被按 30 天推到 4 月 4 日。补入 4 月 1 日的确认，1 日同时有两家、4 日出现两条长风。另建空库手动只写确认句，两个日期都只有一条长风。“可能搬去”未抽出居住地，“可能搬到”生成城东，按 source_episode 读回第二句，原话仍有“可能”。未改 minimem，未测真实模型。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 -B scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图 1503 文本）、python3 -B scripts/publish.py --png 和 --png --check（216 项）通过。已看两篇 12 张缩图并复看调整后的 4 张。根 python3 -B tools/check_content.py 得 69 篇 592 引用 154 SVG 0 错；PYTHONPATH=xiaohongshu/agent-memory-series/outputs/libs:. python3 -B -m pytest -q -p no:cacheprovider tests/test_temporal.py 通过 30 项。
- 下一步 第 08、09 篇核对项目号空格和同名消歧。已试 RuleExtractor，P7 紧贴中文时漏掉，词表补人名也只得“相关”。仅写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 本次轮换确认时间 2026-12-30 01:44:27 +08。
- 时间 2026-12-30 01:43 +08，swarm/xhs。
- 监督交接 已暂停新任务。本席 swarm-xhs 的 lead，分支 swarm/xhs，接 0fbd3f2。第 13 篇改用四句糖度偏好演示真实存储行为，更新稿件、03/05/06 图、PUBLISH.md 与 scripts/check_examples.py。放宽候选阈值至 -1 并用 ScriptedLLM 预设动作，NOOP 未增行，UPDATE 后原话少糖而摘要无糖，DELETE 后旧编号移除、新编号保留撤回请求。未测真实模型。仅改 W4，不改 minimem。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 scripts/make_cards.py、python3 -B scripts/check_layout.py（144 图、1503 文本）、python3 scripts/publish.py --png 和 --png --check（216 项）均通过。复看第 13 篇三张缩图。根 python3 tools/check_content.py 为 69 篇 590 引用 154 SVG 0 错。未创建 schedule 或定时任务，无待取消项，浏览器和本地验证均结束，无远端实验，未 push。
- 未决与下一步 先看第 03、11 篇日期与来源例子，对照 minimem/temporal.py 用离线样本核对有效时间和记录时间、原消息追溯。已有 README、调研、全量缩图、图文导出与 05/10/13/15/19 复测记录见下方。W4 只写 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，监督指令优先。

- 时间 2026-12-30 01:41 +08，swarm/xhs。
- 正在做与已完成 在 a67213f 上补第 15 篇固定上限的反例。改第 3、5 张卡片和正文，刷新 PUBLISH.md，research/2026-12-agent-memory-landscape.md 记录对照和恢复步骤。确定性规则下连续截取和每轮从原文重做逐轮文本一致，固定 78/30 字符时每轮命中 5/2 个关键词。上限放回 78，读短摘要仍是 XR-2，重读原文则是 XR-2049。未测生成式摘要。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 scripts/make_cards.py、python3 -B scripts/check_layout.py、python3 scripts/publish.py --png 和 --png --check 均通过。已看新版 15 缩图。根 python3 tools/check_content.py 为 69 篇、589 引用、154 SVG、0 错。无在跑浏览器、实验或定时任务。
- 下一步 第 03、11 篇的日期和来源例子还停在手工推演，可在系列目录补成隔离的离线对照，勿改教材。另核对第 13 篇模拟器与四种动作，留意图文复核的负例。W4 仅允许改 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停止，以监督消息为准。

- 时间 2026-12-30 01:40 +08，swarm/xhs。
- 正在做与已完成 基于 ba3c2c8 分离封面图标和文案，更新 24 份 SVG 的 desc 和 ZIP 内图文对照，避免把“问·”“纸·”读成正文。发布图未改。
- 验证 系列目录 ruff check scripts、ruff format --check scripts、python3 scripts/make_cards.py、python3 scripts/check_layout.py、python3 scripts/publish.py --png 和 --png --check 均通过。sha256sum --quiet -c outputs/png-prev.sha256 核对 144 PNG 未变。逐篇对比封面三标签、SVG 描述和文本，24 份相符；截掉图标、分隔符或标签均拒绝，正文间隔号保留。根 python3 tools/check_content.py 为 69 篇 586 引用 154 SVG 0 错。无在跑任务。
- 下一步 已在系列目录用 run_path 载入第 7 章 02_summary_decay.py。逐轮缩到 30 字符与每轮从原文按同上限处理均得 5/5/5/3/2，固定 78 字符连压五次均 5，固定 30 均 2。将此纳入 scripts/check_examples.py 与第 15 篇。W4 限 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停。

- 时间 2026-12-30 01:39 +08，swarm/xhs。
- 正在做与已完成 接 fe008e2。Chrome 实测第 11 篇封面超画布 20 px，第 17 篇第 5 图、第 24 篇第 2 图超预留行宽。中文引号在本机占满一格，已按全宽估算引号和间隔号并更新 4 张 SVG（含 24 第 6 图）。新增 scripts/check_layout.py 和 README 复测命令。
- 验证 系列目录 python3 -B scripts/check_layout.py 通过，144 图 1506 个文字元素。用上一版 width 复现 3 行超宽、1 处出界，构造重叠文字亦能检出。Playwright 另测最窄水平边距约 70 px。改动图 PNG 缩图已复看。python3 scripts/make_cards.py、python3 scripts/publish.py --png 和 --png --check、ruff check scripts 和 ruff format --check scripts 通过。根 python3 tools/check_content.py 为 69 篇 586 引用 154 SVG 0 错。临时本地预览、浏览器已关，无在跑实验或定时任务。
- 下一步 去掉图文对照和 SVG 说明内的“问·”“纸·”等制图指令，防止发布包暴露脚本标记。复核导出一致性并测试反例，再查第 15 篇的两种变量能否分离。W4 限 xiaohongshu、research、WORKBOARD-W4.md，08:30 开始收尾，09:00 前停。

- 时间 2026-12-30 01:37 +08，swarm/xhs。
- 正在做与已完成 在 4ff06dd 上补 research/2026-12-xhs-science-writing.md，从第 10 篇的删后搜索错例逐张说明编辑取舍，附三道试读题。README 链接两份调研。已核对 2021 旧规范、2026 年媒体转述、果壳交流观察、CDC 和 W3C 指南。未实际发布或采集读者数据。
- 验证 检查两份 research 笔记 25+6 条外链均带访问日期。python3 tools/check_content.py 为 69 篇 586 本地引用 154 SVG 0 错。python3 xiaohongshu/agent-memory-series/scripts/publish.py --check 通过。无在跑实验、定时或远端任务。
- 下一步 测量 144 张图内文字边界；审查图文对照中的封面符号和实际内容，再复核事实和离线例子。W4 限 xiaohongshu、research、WORKBOARD-W4.md。08:30 开始收尾，09:00 前停。

- 时间 2026-12-30 01:36 +08，swarm/xhs。
- 正在做与已完成 基于 7890ba2 复测第 05、10 篇。修复“搜索框空了”一处实测错误。用第 5 章样本搜“过敏”，k=3 删前删后都有三条，原记录编号退出结果，失效事实仍保留。新增语句改写实测，第 4 轮换成“花生我碰不得”，pinned 漏掉。复看第 10 篇第 2、6 图。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py、ruff check scripts、ruff format --check scripts、python3 scripts/make_cards.py、python3 scripts/publish.py --png 和 --png --check 均通过，ZIP 216 项。根 python3 tools/check_content.py 68 篇、577 引用、154 SVG、0 错。浏览器 w4read 已关，无在跑实验、定时任务或远端操作。
- 下一步 撰写小红书科普调研。浏览器实读 https://www.xiaohongshu.com/crown/community/rules 显示 2021 年旧版，见 outputs/community.txt。已读 2026 澎湃、经济参考网转述和 W3C、CDC 图文指南，需明确区分平台和其他来源。做图内文字实际边界检测。W4 限 xiaohongshu、research、WORKBOARD-W4.md，08:30 开始收尾，09:00 前停。

- 时间 2026-12-30 01:33 +08，swarm/xhs。
- 已完成 接 76a1b82。改写 research/2026-12-agent-memory-landscape.md，校正 LongMemEval 署名、区分聊天基准修订和网页基准 V2、Du 综述初版和改题版、Mem0 论文的四动作与新版开源及托管差异；增补 RealMem 和 2026 评测审计。25 个外链均查阅原文并对照 URL、日期。check_examples.py 给第 19 篇增加四组固定榜单。
- 验证 系列目录 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py 实测 XB、BX、BA、AX 的（召回，RR，关键词）分别为 (0.5,0.5,1)、(0.5,1,1)、(1,1,1)、(0.5,1,0)。两题 MRR 0.25。ruff check scripts 和 ruff format --check scripts 通过，publish.py --check 通过，根 python3 tools/check_content.py 为 68 篇 577 本地引用 154 SVG 0 错。无真实 API、GPU 或远端实验。
- 下一步 核实小红书科普写法一手资料；官方社区页本次网页工具直开报错，不引用营销文章。补版面边界检查、审查原稿和离线复算一致性。W4 仅限 xiaohongshu、research、WORKBOARD-W4.md；08:30 收尾，09:00 前停，监督交接优先。

- 时间 2026-12-30 01:30 +08，swarm/xhs。
- 正在做与已完成 从 e974020 接棒。核实本席为 swarm-xhs 的 lead，08:30 开始收尾，09:00 前停。仅写 xiaohongshu、research、WORKBOARD-W4.md。补齐 README 的三篇实题、按问题找图、导出与复算入口，封面为纯 SVG。已看完 outputs/sheet-0.jpg 至 sheet-5.jpg 的 144 张缩图（228×304），未见明显压字和裁切。
- 验证 系列目录 python3 scripts/make_cards.py、python3 scripts/publish.py --check、python3 scripts/publish.py --png --check 通过，压缩包 216 项。identify 确认 144 张 1080×1440。PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py 通过。根目录 python3 tools/check_content.py 得 68 篇、565 本地引用、154 SVG、0 错。无本席遗留实验、远端或定时任务。
- 未决与下一步 已用 agentctl search 找到线索。核对 research 里的 LongMemEval 作者、Mem0 文档版本与图功能，补 2026 评测审计、小红书写法原文；不以搜索摘要作结论。

- 本次轮换确认时间 2026-12-30 01:28:17 +08。
- 时间 2026-12-30 01:26 +08，swarm/xhs。
- 正在做与已完成 收到监督交接，W4 已暂停。基于 3d7a246，24 篇正文与 144 张 SVG 已重写，图片由稿件生成。已提交索引 PNG、VISUAL.md 提示词、离线复算和全系列迁移（7f1413f）。本批新增 PUBLISH.md、八周 CALENDAR.md 和 scripts/publish.py。未设 schedule 或定时任务，无远端或本地在跑实验，未 push。
- 验证 在 xiaohongshu/agent-memory-series 下运行 python3 scripts/publish.py --png 和 python3 scripts/publish.py --png --check，都通过。outputs/agent-memory-series.zip 约 15 MB，216 文件，含 144 张 1080×1440 PNG 和每篇三份文本。outputs 被忽略，重新执行命令即可导出。ruff check scripts、ruff format --check scripts 通过，根目录 python3 tools/check_content.py 得 68 篇、553 本地引用、154 SVG、0 错。复算用 PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py，已通过。
- 未决与下一步 先改 xiaohongshu/README.md，补 PUBLISH.md 入口和导出命令，更新前三篇旧标题及封面底图说明（新封面为纯 SVG）。全量缩图查版，已抽看 01/03/05/10/19/24。research 尚未改，继续 agentctl search 和原文复核 2025–2026 论文、框架、评测审计及小红书写法，逐条记 URL 和访问日。已核对 A-MEM 原文，其他搜索结果不能直接当证据。仅允许修改 xiaohongshu、research、根 WORKBOARD-W4.md。

- 时间 2026-12-30 01:25 +08，swarm/xhs。
- 正在做与已完成 19–24 已迁移，24 篇 144 图现在全部从稿件读取。新增关键词命中但漏一条证据、去程与返程、跨用户改删的离线复算。
- 验证 make_cards.py、make_remaining.py、make_cards.py --check 依次为 144、126、144 图。check_examples.py 全部通过，链接检查 357 项、154 SVG、0 错，已复看 19、24 手机缩图。
- 未决与下一步 导出发布包与日历，实测渲染边界；补 2025–2026 研究及外链复核。


- 时间 2026-12-30 01:22 +08，swarm/xhs。
- 正在做与已完成 14–18 以周报、截断编号、导表和办公地点讲分层、技能与权重边界，补充摘要的两个变量。
- 验证 108 张 SVG 两遍核对、Ruff 和本地链接通过。check_examples.py 验证 8/5/5/5/3/2 和 3+5+2 触发，模型编辑仅纸上示例。
- 未决与下一步 19–24 接入统一生成器，补发布包、调研与全量版面检查。


- 时间 2026-12-30 01:21 +08，swarm/xhs。
- 正在做与已完成 08–13 新增项目两跳、同名歧义、清除事实、溯源排错、笔记关联和糖度决策。
- 验证 78 张图重绘和 --check、本地链接与 Ruff 通过。PYTHONPATH=outputs/libs:../.. python3 -B scripts/check_examples.py 验证时序图原文移除及事实数 1→1→0。系统缺 networkx，仅装在忽略目录 outputs/libs。
- 未决与下一步 迁移 14–24，核对摘要、反思、拒答与越权口径。


- 时间 2026-12-30 01:18 +08，swarm/xhs。
- 正在做与已完成 04–07 改为默认柜撤回、窗口换位、编号分词和双榜手算，迁移后旧脚本只保留 08 起。
- 验证 check_examples.py 实跑 BufferMemory、窗口、tokenize、RRF，得 0/2、1/2、2/2 和 0.0164 对 0.0323。制图及 --check 42 张、ruff 和本地链接通过。
- 未决与下一步 迁移 08–13。注意时间图 delete 与 purge_facts_of 分工。


- 时间 2026-12-30 01:16 +08，swarm/xhs。
- 正在做与已完成 01–03 改用点餐、退款、提前入职三个例子，保留 01 旧封面路径。稿件是图解唯一来源。
- 验证 python3 scripts/make_cards.py 与 --check 核对 18 图，ruff check scripts 和仓库链接检查通过，缩图复看 01、03。
- 未决与下一步 04–24 尚在旧脚本，迁移后替换 make_remaining.py。


- 时间 2026-12-30 01:14 +08，swarm/xhs。
- 正在做与已完成 内置 ImageGen 生成索引图，README 引用，VISUAL.md 记录完整提示词。
- 验证 identify 检查两张 PNG，python3 tools/check_content.py 通过。第 2 章 260 token 下交换第 3、4 条，sink 从保留变为漏掉，pinned 两次保留。第 7 章规则摘要第 1、5 轮命中 5/8、2/8。
- 未决与下一步 将两组离线结果写入 05、15 篇并增加复现脚本。


- 时间 2026-12-30 01:12 +08，分支 swarm/xhs，起点 3d7a246。只写本文件、xiaohongshu 和 research。按后段指令以 08:30 为收尾目标，监督信号优先，09:00 前停。
- 正在做 24 篇改稿与移动端图解。已读仓库规范、主看板、日历、稿件和生成器，查过教材各章表格、制图数据、接口与评测代码。
- 证据 `git ls-files 'xiaohongshu/**.svg' | wc -l` 得 144，`python3 tools/check_content.py` 得 65 篇、137 条本地引用、154 个 SVG、0 错误。rsvg-convert 缩至 300 像素发现第 19 篇标题压图。
- 未决 01 的生成器会多生成一个封面，03 的预告跳篇，06 误写 BM25 使用词位置，19 把关键词命中当证据充分，21 需要区分按用户搜索和跨用户按 ID 修改。外链待核验。
- 下一步 保留已跟踪文件名，统一从 Markdown 生成图卡，重写场景、核对原始代码、导出 PNG 与发布说明。所有预览和运行产物放 xiaohongshu/agent-memory-series/outputs/。
