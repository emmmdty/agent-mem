# W4 小红书图解与调研

## 最新交接

- 时间 2026-12-30 01:22 +08，swarm/xhs。
- 正在做与已完成 14–18 以周报、截断编号、导表和办公地点讲分层、技能与权重边界，补充摘要的两个变量。
- 验证 108 张 SVG 两遍核对、Ruff 和本地链接通过。check_examples.py 验证 8/5/5/5/3/2 和 3+5+2 触发，模型编辑仅纸上示例。
- 未决与下一步 19–24 接入统一生成器，补发布包、调研与全量版面检查。

## 前次记录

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
