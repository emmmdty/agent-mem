# agent-mem 本轮交付报告

> 交付日期：2026-12-29

## 交付目标

本轮把已有的十章 Agent 记忆教程补成一个更适合初学者接续的学习入口，并新增可运行练习、小红书首批连载稿件、公众号/GitHub 长文和可追溯调研笔记。保留了用户开始前已经存在的五个未提交改动，并在基线提交中纳入，没有执行回滚或覆盖。

## 已完成

### 项目协作与交接

- `AGENTS.md`：项目目标、读者定位、事实/引用/配图规范、目录约定、运行命令和提交规则。
- `WORKBOARD.md`：固定的最新交接区、阶段计划、章节状态、连载进度、调研任务和成果清单。
- 基线提交 `c932282` 保留并提交原有 `.gitignore`、`CONTRIBUTING.md`、`README.md`、`README_en.md`、`docs/学习与环境准备.md` 改动。

### 调研与教材入口

- `research/2026-12-agent-memory-landscape.md`：记录截至 2026-12-29 查到的 LongMemEval、LoCoMo、A-MEM、Mem0、Graphiti/Zep、Letta、LangMem、MemoryOS、MemOS、Cognee 资料和教学启示，附论文/官方文档 URL 与访问日期。
- `docs/入门路线.md`：无 API Key 的 30 分钟路线，从失忆对话到最小接口、检索边界和时序记忆。
- `docs/README.md`、根 `README.md`、`docs/_sidebar.md`：接入入门路线、练习、调研笔记、图卡和长文入口。

### 离线代码练习

- `exercises/01_minimal_store`：最小存储、多用户隔离、关键词检索和删除。
- `exercises/02_time_decay`：半衰期时间衰减。
- `exercises/03_graph_retrieval`：两跳关系图检索。
- `exercises/04_metrics`：recall@k、MRR、拒答准确率。
- 每题都有 `starter.py`、`solution.py`、自动断言和 `ANSWER.md`。

运行入口：

```bash
python exercises/run_all.py
uv run python -m pytest exercises -q
```

### 小红书与长文

- `xiaohongshu/README.md`：系列定位、视觉规范和发布规则。
- `xiaohongshu/CALENDAR.md`：24 篇发布日历和章节映射。
- 前 3 篇已完成标题候选、封面文案、6 张图的脚本、正文、标签、评论区问题和出处。
- `xiaohongshu/agent-memory-series/images/`：18 张 SVG 卡片和 1 张 ImageGen 生成的 PNG 底图。文字由 SVG 叠加，便于检查中文可读性和后续修改。
- `wechat/01-agent-memory-basics.md`：一篇可直接放到公众号或 GitHub 的长文，复用图卡并包含代码、练习和延伸阅读。

## 实际验收证据

以下命令均已在仓库根目录执行：

```text
uv run ruff check .                 → All checks passed!
uv run ruff format --check .        → 138 files already formatted
uv run python -m pytest -q          → 404 passed
python exercises/run_all.py        → 4/4 exercises passed
SVG XML 解析                        → svg_bad 0
Markdown 相对链接检查              → missing 0
git diff --check                    → 通过
git status --short                  → 空
```

## 尚未完成与限制

- 24 篇日历中只有前 3 篇完成全文和图卡，其余是按章节排好的题目与发布顺序，后续应按同一模板补齐。
- 本轮做的是静态 docsify 链接检查，没有启动 Node 的 `docsify serve` 预览。
- 没有 API Key，因此没有声称跑过真实 LLM 调用。第 6–8、10 章的 API 示例仍需读者按环境配置后运行。
- 第 9 章 GPU 实验没有在本机执行，保持原有前置条件说明。
- `.gitignore` 继续忽略 `uv.lock`，但该文件已被 Git 跟踪。本轮没有改变这项既有策略，后续可单独决定是否调整。

## 提交记录

```text
7da1722 chore(xhs): 清理重复封面卡片
8bec417 feat(content): 交付入门路线与首批图文连载
d9f3d2d feat(exercises): 增加零依赖记忆系统动手练习
17bdde7 docs: 记录 agent memory 最新资料与差距诊断
c932282 chore: 建立项目协作规范与工作看板
```

## 建议的下一步

1. 按 `CALENDAR.md` 每次补 3 篇图卡，并用同一份教材出处核对事实。
2. 把第 1、3、5、10 章的练习链接嵌入章节末尾，形成“读一节、跑一题”的节奏。
3. 启动 docsify 本地预览，检查中文文件名、夜间图和侧边栏交互。
4. 下一轮调研只更新具体变化的官方文档和附录 C，不把价格或 star 数写进稳定教材。
