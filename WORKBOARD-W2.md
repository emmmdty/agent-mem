# W2 微信公众号 / GitHub 长文系列

## 最新交接

- 时间：2026-12-30 00:56（Asia/Taipei）
- 正在做什么：系列已扩充到 16 篇，新增专题和发布清单已验证并提交，工作树准备收尾核对。
- 已完成+证据：`wechat/01`–`wechat/16` 共 16 篇正文，新增 6 篇专题长文。`wechat/images/` 新增 6 张 1600×900 PNG 和源 SVG，并完成目视检查。新增 `wechat/PUBLISH_CHECKLIST.md`。README 已补齐 16 篇发布顺序、图片复用、HTML 预览和清单入口。链接扫描 0 个缺失目标，16 篇正文均 3000–6000 字符。提交 `d278643`、`8ea9012`、`c22a4e4`。
- 未决项：公众号编辑器仍需人工上传图片和确认手机排版。未运行在线 API、GPU 编辑实验，也未把外部论文数字当作本机复现结果。
- 下一步：保持工作树干净，后续发布时按 `wechat/PUBLISH_CHECKLIST.md` 做编辑器人工确认。

## 系列规划

1. 入门与生命周期：`01-agent-memory-basics.md`、`04-lifecycle.md`
2. 检索与时间：`02-retrieval.md`、`03-temporal.md`
3. 结构化与图：`05-graph-multihop.md`
4. 自组织与调度：`06-agentic-memory.md`、`07-memory-tiers.md`
5. 经验与参数：`08-skill-memory.md`、`09-parametric-memory.md`
6. 评测与安全：`10-evaluation-security.md`
7. 生态与审计：`11-framework-ecosystem.md`、`12-benchmark-audit.md`
8. 安全与工程：`13-memory-poisoning.md`、`14-engineering-cost.md`
9. 学习与发布：`15-learning-path.md`、`16-publishing-checklist.md`

## 质量边界

- 中文为主，面向会基本 Python 但未做过记忆系统的读者。
- 每篇包含标题、导语、目录、机制解释、代码或表格、误区/失败边界、练习和延伸阅读。
- 真实引用保留论文或官方 URL 与访问日期。仓库离线实验和外部论文分开表述。
- 图卡复用小红书系列 SVG，并把新增专题的 6 张关键图落地为 `wechat/images/*.png`。正文不引用不存在的本地资源。
- 只修改 `wechat/` 与本交接文件，未改教材、练习、图卡和其他 worktree。

## 验收记录

补充：`uv run pytest -q` 默认环境因未安装可选 `networkx` 无法收集图相关测试，改用项目声明的 `graph` 与 `dev` extras 后通过。`uv run ruff check .` 通过。新增 PNG 均为 1600×900，源 SVG 与 PNG 同目录保存。

| 检查 | 命令 | 结果 |
| --- | --- | --- |
| 本地链接 | 自定义 `urllib.parse.unquote` 扫描 `wechat/*.md` | 通过，0 个缺失目标（16 篇） |
| 字数 | `python - <<'PY' ...` | 通过，16 篇均 3000–6000 字符 |
| Markdown 结构 | `grep '^#' wechat/*.md` | 通过，10 篇均有标题、目录/小节和练习阅读段落 |
| 仓库测试 | `PYTHONPATH=. uv run --extra graph --extra dev pytest -q` | 通过，全部测试通过 |
