# agent-mem 项目协作规范

本仓库的目标是把 Agent 记忆讲成一本零基础读者能跟着做、工程读者能核验的中文教材，并把同一套知识整理成小红书图卡、公众号长文和可运行练习。读者从会基本 Python、但没有做过记忆系统开始，逐步走到能比较方案、实现最小组件、设计评测集。

## 工作边界

- 主要内容在 `docs/`、`minimem/`、`tests/`、`tools/`、`exercises/`、`xiaohongshu/`、`wechat/`、`research/`。
- `legacy/`、`archive/`、`deprecated/`、`old/`、`*_backup*`、`*.bak` 是禁区。未确认前不从这些目录复用内容。
- 只在本仓库内编辑、测试和生成产物。不跑 GPU，不 SSH，不 push 远端，不修改全局配置。
- 没有 API Key 时可做静态检查和离线/mock 实验，不把未运行的 API 实验写成已验证结果。

## 写作与事实规范

- 每章遵循 [CHAPTER_GUIDE.md](CHAPTER_GUIDE.md) 的模板，至少交代问题、学习目标、前置知识、白话解释、严格定义、最小例子、误区、检查点、练习、代价与延伸阅读。
- 讲机制，不复述营销口号。每个方案说明写入、检索、更新、删除、隔离和失败边界。
- 第三方数字必须带 `📄`、`🏢`、`⚠️` 或 `🕐` 标记与可追溯来源。论文、官方文档、仓库和本机实验分开表述。
- 不确定或有冲突的内容标记为未核实/存在争议，并写访问日期。框架状态、模型名和价格按时间敏感信息处理。
- 图卡和长文与教材共用事实，不写夸张标题，不把厂商自述当独立结论。

## 目录与配图约定

- 章节正文为 `docs/chapterN/第N章*.md`，代码放同章 `code/`，插图放同章 `images/`；全站公共图放 `docs/images/`。
- 新增离线脚本首行写 `# offline-ok`，模块 docstring 写运行命令、问题和预计耗时，输出末尾写“读法”。
- 生图先产出无字或少字视觉，再用 SVG/HTML/绘图脚本叠加中文。正文必须引用实际落地的文件，检查文件存在和可读性。
- 小红书稿件放 `xiaohongshu/`，每篇包含标题、封面文案、4–9 张图卡脚本、正文、标签、互动问题、出处和发布顺序。公众号/GitHub 长文放 `wechat/` 或 `articles/`，复用同源图和引用。

## 运行与验收

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest -q
python tools/make_figures.py
```

章节脚本和练习需用仓库环境逐个运行。docsify 站点至少做静态链接检查，能用时再启动本地预览。验收只报告实际执行过的命令和结果。

## 交接与提交

- 详细章节标准见 [CHAPTER_GUIDE.md](CHAPTER_GUIDE.md)，阶段目标和 DoD 见 [ROADMAP.md](ROADMAP.md)。
- `WORKBOARD.md` 顶部固定为最新交接区。每完成一块可验证增量，写入证据、未决项、下一步、关键路径和踩坑。
- 小步提交，使用 Conventional Commits，例如 `docs(ch03): ...`、`feat(xhs): ...`、`test(exercises): ...`。保留已有工作树改动，不执行 `git reset --hard`，不提交缓存和临时文件。
