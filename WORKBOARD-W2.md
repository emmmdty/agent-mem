# W2 微信公众号 / GitHub 长文系列

## 最新交接

- 时间：2026-12-30 00:45（Asia/Taipei）
- 正在做什么：10 篇长文系列已完成，已通过本地链接、图片路径、字数和仓库测试检查，准备提交。
- 已完成+证据：`wechat/01`–`wechat/04` 已存在，新增 `wechat/05`–`wechat/10`。README 已补齐发布顺序、图片复用说明和 GitHub 阅读入口。`find` 可见 10 个 Markdown 正文，引用的图卡文件均来自 `xiaohongshu/agent-memory-series/images/`。
- 未决项：公众号编辑器需要人工上传图片和确认排版。未运行在线 API、GPU 编辑实验，也未把外部论文数字当作本机复现结果。
- 下一步：提交本次 `docs(wechat)` 增量。后续发布前只需在公众号编辑器上传 SVG/PNG 并人工确认排版。

## 系列规划

1. 入门与生命周期：`01-agent-memory-basics.md`、`04-lifecycle.md`
2. 检索与时间：`02-retrieval.md`、`03-temporal.md`
3. 结构化与图：`05-graph-multihop.md`
4. 自组织与调度：`06-agentic-memory.md`、`07-memory-tiers.md`
5. 经验与参数：`08-skill-memory.md`、`09-parametric-memory.md`
6. 评测与安全：`10-evaluation-security.md`

## 质量边界

- 中文为主，面向会基本 Python 但未做过记忆系统的读者。
- 每篇包含标题、导语、目录、机制解释、代码或表格、误区/失败边界、练习和延伸阅读。
- 真实引用保留论文或官方 URL 与访问日期。仓库离线实验和外部论文分开表述。
- 图卡复用小红书系列 SVG，正文不引用不存在的本地资源。
- 只修改 `wechat/` 与本交接文件，未改教材、练习、图卡和其他 worktree。

## 验收记录

补充：`uv run pytest -q` 默认环境因未安装可选 `networkx` 无法收集图相关测试，改用项目声明的 `graph` 与 `dev` extras 后通过。`uv run ruff check .` 通过。

| 检查 | 命令 | 结果 |
| --- | --- | --- |
| 本地链接 | 自定义 `urllib.parse.unquote` 扫描 `wechat/*.md` | 通过，0 个缺失目标 |
| 字数 | `python - <<'PY' ...` | 通过，10 篇均 3000–6000 字符 |
| Markdown 结构 | `grep '^#' wechat/*.md` | 通过，10 篇均有标题、目录/小节和练习阅读段落 |
| 仓库测试 | `PYTHONPATH=. uv run --extra graph --extra dev pytest -q` | 通过，全部测试通过 |
