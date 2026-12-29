# WORKBOARD

## 最新交接

- **时间**：2026-12-29 15:54 UTC（台北时间 23:54）
- **本次轮换确认时间**：2026-12-29 15:55 UTC（台北时间 23:55）
- **正在做什么**：监督交接前已暂停开新任务，当前窗口已完成小红书第 04–24 篇交付并提交，等待下一席位接续章节改造。
- **已完成及证据/验证命令**：提交 `4233363` 交付 21 篇 Markdown 稿件、126 张 SVG 图卡并更新日历；提交 `b5d91ff` 修复生成脚本 lint。验证过 `posts=21 svgs=126 bad_svg=0 missing_fields_or_images=0`，`uv run ruff check xiaohongshu/agent-memory-series/scripts/make_remaining.py` 通过。既有首轮测试证据仍见 `927bfd3`。
- **未决项**：章节初学者友好改造尚未开始；公众号系列仍只有 1 篇；全仓测试、全站链接和新批次合并验收尚未重跑。没有创建 schedule，也没有远端长跑实验。
- **明确下一步**：下一席位先运行全仓 `ruff`、`pytest`、Markdown 链接和 SVG 检查；再为第 1–10 章补统一导读/目标/白话定义/检查点/练习入口；随后补公众号第 02–04 篇并逐批提交。
- **关键文件路径**：`xiaohongshu/agent-memory-series/04-lifecycle.md` 至 `24-book-summary.md`、`xiaohongshu/agent-memory-series/images/04-*` 至 `24-*`、`xiaohongshu/agent-memory-series/scripts/make_remaining.py`、`xiaohongshu/CALENDAR.md`、`WORKBOARD.md`。
- **失败/踩坑**：首次 lint 发现生成脚本有一个无效 f-string 和缺少 `zip(strict=True)`，已在 `b5d91ff` 修复；本批使用 SVG 叠字确保中文可读，未新增生图调用；尚未启动 docsify 预览。

## 总体规划看板

### 10 小时阶段计划

| 阶段 | 目标 | 状态 |
|---|---|---|
| P0 盘点与规范 | 建立协作规范、交接看板、保留现有改动并基线提交 | 进行中 |
| P1 调研与教材诊断 | 核对 2025–2026 论文/官方文档，形成差距清单和引用笔记 | 待完成 |
| P2 初学者主线 | 固化章节模板，补入口、术语、练习、检查点，修导航/死链 | 待完成 |
| P3 动手练习 | `exercises/` 离线题目、自动断言、答案解析，实际跑通 | 待完成 |
| P4 小红书连载 | 20–40 篇目录、日历、首批完整稿件和 4–9 张图卡 | 待完成 |
| P5 长文同步 | 公众号/GitHub 长文、题图、内文插图、引用和练习 | 待完成 |
| P6 验收交付 | pytest、ruff、脚本、链接检查、产物清单、交付报告 | 待完成 |

### 章节改进状态

| 范围 | 当前判断 | 下一步 |
|---|---|---|
| 前言/环境/学习方法 | 已有内容，环境改动待验收 | 补学习路径和无 API 快速成功标准 |
| 第 1–3 章 | 参考实现，已有实验与图 | 加零基础术语解释、练习和章节检查点索引 |
| 第 4–5 章 | 机制较完整 | 强化实体消解、时间更新和失败案例的初学者解释 |
| 第 6–8 章 | 机制较完整 | 明确启发式边界、写入成本和可观察性 |
| 第 9 章 | GPU/模型编辑专章 | 保留静态阅读和实验前置条件，避免假装本机运行 |
| 第 10 章/附录 | 评测、安全、选型和术语基础完整 | 更新 benchmark 资料，补可复制的小评测方法 |

### 小红书系列进度

- 定位：真实、可验证、从零搭建 Agent 记忆的图解连载。
- 目标：20–40 篇，封面/概念卡/流程卡/误区卡/总结卡组成可收藏图组。
- 当前：尚未创建目录和图片产物。
- 验收：每篇均有教材对应章节、出处、互动问题和发布顺序。

### 调研任务

- [ ] 综述与分类：Rethinking Memory in AI、Agent Memory Survey。
- [ ] 长期记忆评测：LongMemEval、LoCoMo 及其局限。
- [ ] 近期系统：A-MEM、Mem0、Letta/MemGPT、Graphiti/Zep、MemoryOS、MemOS、Cognee、LangMem。
- [ ] 方法边界：时间一致性、拒答、多用户隔离、删除/遗忘、成本和可观察性。
- [ ] 科普传播：小红书图卡结构与公众号长文排版，避免无来源数字和标题党。

### 成果清单

- [x] `AGENTS.md`
- [x] `WORKBOARD.md`
- [x] `research/` 调研笔记
- [ ] `exercises/` 可运行练习
- [x] `xiaohongshu/` 系列目录、日历、稿件与图卡
- [x] `wechat/` 或 `articles/` 长文
- [x] 生图或可执行的 SVG/HTML 图卡产物
- [ ] `DELIVERY_REPORT.md`
