# W2 微信公众号 / GitHub 长文系列

## 最新交接

- 本次轮换确认时间：2026-12-30 06:00（Asia/Taipei）
- 当前进展：完成最终交接同步，发布候选内容和 manifest 结果保持不变。
- 关键证据：分支 `swarm/wechat`，工作树干净；最新提交以 `git log -1 --oneline` 为准；manifest 33 项校验为 `hash_errors=0`；`git diff --check` 通过。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录、评论反馈、第 9 章 GPU 编辑实验和在线 API 都依赖外部环境。
- 明确下一步：人工发布时使用当前 manifest 和 `wechat/PUBLISH_CHECKLIST.md`；仓库侧不再改动发布候选内容。

- 本次轮换确认时间：2026-12-30 05:56（Asia/Taipei）
- 当前进展：修正交接元数据中的 HEAD 记录，当前发布候选和 manifest 校验结果没有变化。
- 关键证据：当前 HEAD 为 `89058aa`，分支 `swarm/wechat`，工作树干净；manifest 33 项校验为 `hash_errors=0`；`git diff --check` 通过。上一条记录中的 `1399f79` 是前一提交，已在本条纠正。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录、评论反馈、第 9 章 GPU 编辑实验和在线 API 都依赖外部环境。
- 明确下一步：人工发布时使用当前 `wechat/PUBLISH_MANIFEST.md` 和 `wechat/PUBLISH_CHECKLIST.md`；仓库侧保持冻结，等待外部反馈。

- 本次轮换确认时间：2026-12-30 05:53（Asia/Taipei）
- 当前进展：完成收尾状态核对，当前发布候选与 manifest 快照一致，仓库侧没有新的可独立完成事项。
- 关键证据：当前 HEAD 为 `1399f79`，分支 `swarm/wechat`，工作树干净；`git diff --check` 通过；相对内容快照的唯一变更仍是 `wechat/PUBLISH_MANIFEST.md` 自身。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录、评论反馈、第 9 章 GPU 编辑实验和在线 API 都依赖外部环境。
- 明确下一步：进入人工发布流程时使用 `wechat/PUBLISH_CHECKLIST.md` 和当前 `wechat/PUBLISH_MANIFEST.md`；收到外部反馈后再开内容修订批次。

- 本次轮换确认时间：2026-12-30 05:49（Asia/Taipei）
- 当前进展：核对发布 manifest 的内容快照与当前分支，确认正文和图片资源没有漂移，当前 manifest 无需重锁。
- 关键证据：`git diff --name-only 1bc41af..HEAD -- wechat xiaohongshu` 只列出 `wechat/PUBLISH_MANIFEST.md` 自身，排除 manifest 后 `content_drift_after_snapshot=0`；当前 manifest 33 项仍为 `hash_errors=0`，工作树干净。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：人工上传时直接使用当前 manifest 和 `wechat/PUBLISH_CHECKLIST.md`，若后台或读者反馈没有新问题，仓库侧保持冻结。

- 本次轮换确认时间：2026-12-30 05:47（Asia/Taipei）
- 当前进展：完成发布候选最终闭合检查，仓库侧质量门槛全部通过，未发现需要修改的内容或资源。
- 关键证据：`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过；`uv run python exercises/run_all.py` 的 4 个练习全部 PASS；章节 6 离线实验再次得到 30 次调用、4,744 个写入 token、约 1,105 次检索打平；章节 9 概念演示成功；manifest 33 项校验为 `hash_errors=0`；`git diff --check` 通过。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：保持当前发布候选，进入人工上传流程时按 `wechat/PUBLISH_CHECKLIST.md` 做手机预览并用 manifest 核对版本；仓库侧等待外部反馈。

- 本次轮换确认时间：2026-12-30 05:45（Asia/Taipei）
- 当前进展：完成来源类型标记、图片文件和 README 配图模式的独立回归，发布候选资源状态稳定。
- 关键证据：16 篇正文检测到 35 条实际 `http(s)` URL 行，未标记数为 0；`wechat/images/` 下 6 个 PNG 与 6 个 SVG 均可读，尺寸均为 1600×900；README 的 24 个配图模式匹配到 120 个文件，缺失模式数为 0。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：仓库侧保持当前发布候选，人工上传时继续按 `wechat/PUBLISH_CHECKLIST.md` 和 `wechat/PUBLISH_MANIFEST.md` 核对。

- 本次轮换确认时间：2026-12-30 05:41（Asia/Taipei）
- 当前进展：完成逐篇浏览器预览回归，覆盖 16 篇正文和手机、桌面两个视口，发布候选的仓库内排版验收继续通过。
- 关键证据：Pandoc 生成临时 HTML 后用 Playwright 打开 32 页，390px 与 1280px 均通过。每页 1 个 H1、坏图 0、页面横向溢出 0、表格溢出 0、控制台错误 0；代码块按需保留横向滚动。临时预览目录已清理运行中的本地 HTTP 服务，未写入仓库产物。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：人工上传前按 `wechat/PUBLISH_CHECKLIST.md` 做真实手机预览，并使用当前 manifest 核对版本。

- 本次轮换确认时间：2026-12-30 05:36（Asia/Taipei）
- 当前进展：完成正文全量外部 URL 可达性复核，发布候选仍可直接进入人工上传阶段。
- 关键证据：从 16 篇正文提取 25 个去重 `http(s)` URL，剥离中文访问日期后逐个请求，25 个均返回 HTTP 200，失败数为 0。当前工作树在复核前后保持干净。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：人工上传前继续使用 `wechat/PUBLISH_CHECKLIST.md` 和 `wechat/PUBLISH_MANIFEST.md`，不再重复生成仓库产物。

- 本次轮换确认时间：2026-12-30 05:35（Asia/Taipei）
- 当前进展：继续完成发布入口独立回归，当前发布候选未发现仓库内可修复问题。
- 关键证据：对 16 篇正文扫描 Markdown 正文内可解析链接、图片 alt、标题层级和 fenced code 中的仓库 Python 路径，结果为 `errors=0`；扫描到 32 个本地链接、2 个图片链接和 28 个代码路径。4 个去重外部 URL 请求均成功。按 `wechat/PUBLISH_MANIFEST.md` 的原样 `sha256sum` 命令得到 33 行，格式错误数为 0；`git diff --check` 通过。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验和在线 API 仍未运行。
- 明确下一步：继续保持当前发布候选，人工上传时按 `wechat/PUBLISH_CHECKLIST.md` 做手机预览，并用 manifest 核对文件版本。

- 本次轮换确认时间：2026-12-30 05:30（Asia/Taipei）
- 当前进展：接棒后重新核对当前 HEAD 与发布候选，仓库内可执行验收仍全部通过，未发现需要修改的正文、图片或代码问题。
- 关键证据：当前分支 `swarm/wechat`，工作树干净。实际运行 `uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q`、`uv run python docs/chapter6/code/02_cost_and_failure.py`、`uv run python docs/chapter9/code/02_why_editing_is_hard.py` 和 `uv run python exercises/run_all.py`，均成功；章节 6 输出为 30 次调用、4,744 个写入 token、约 1,105 次检索打平，4 个练习均 PASS。`wechat/PUBLISH_MANIFEST.md` 逐项校验 33 个文件，`hash_errors=0`。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 编辑实验本窗口未重跑，在线 API 也未运行。
- 明确下一步：若无新的内容反馈，按 `wechat/PUBLISH_CHECKLIST.md` 做人工上传和手机预览，并用当前 manifest 核对版本；仓库侧保持当前发布候选。

- 本次轮换确认时间：2026-12-30 05:29（Asia/Taipei）
- 当前进展：W2 公众号/GitHub 长文已锁定发布候选，仓库内可执行验收已完成。本轮未开启新任务。
- 关键证据：当前分支 `swarm/wechat`，交接前工作树干净。16 篇正文通过本地链接、Python 代码路径、H1/标题层级和图片 alt 审计；9 条图卡范围覆盖 90 个 SVG，README 16 行配图表全部匹配资源；25 个去重外部 URL 最近一次检查均返回 2xx；manifest 33 项 SHA-256 全部匹配；`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过。最近已验证的内容改动包括 `1bc41af` 的 OWASP 外链修复和 `499973d` 的来源标记补齐，manifest 分别在 `202eff7`、`c3fec4c` 重锁。
- 定时任务与远端实验：`automations_peek` 返回 0 个 schedule，无需取消任务；未擅自终止任何远端长跑实验，当前也没有待处理的远端实验。
- 未决项：公众号后台上传、真实手机编辑器预览、发布日期记录和评论反馈仍需人工环境；第 9 章 GPU 实验本窗口未重跑。
- 明确下一步：人工按 `wechat/PUBLISH_CHECKLIST.md` 上传并做手机预览，使用 `wechat/PUBLISH_MANIFEST.md` 核对版本；若外部反馈指出事实或排版问题，再回仓库开新修订批次。


- 本次轮换确认时间：2026-12-30 05:28（Asia/Taipei）
- 正在做什么：补做发布入口的图片无障碍和标题层级审计。
- 已完成+证据：正文与发布清单中的 3 个图片语法均有非空 alt 文本；16 篇正文标题结构检查通过，每篇恰有 1 个 H1，无标题跳级，最高为 H3。检查期间发现一次审计脚本自身的元组解包错误，已修正后重跑，正文和文件均未受影响。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：保持当前发布候选，上传前按手机预览清单检查标题换行、图片裁切和代码块滚动。


- 本次轮换确认时间：2026-12-30 05:25（Asia/Taipei）
- 正在做什么：核对 `wechat/README.md` 发布表中的配图前缀和实际文件。
- 已完成+证据：README 的 16 行配图表全部有匹配资源，缺失模式数为 0。小红书图卡前缀均匹配 6 个 SVG；`wechat/images/11–16-*` 的 6 组各有 PNG 与 SVG 两个文件。当前工作树干净，未改文章或图片。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：保持当前发布候选，上传前继续按 manifest 和手机预览清单核对文件版本。


- 本次轮换确认时间：2026-12-30 05:23（Asia/Taipei）
- 正在做什么：修正图卡范围审计的统计口径，覆盖跨多个图卡组的引用。
- 已完成+证据：完整解析 9 条“图卡”范围，实际覆盖 90 个 SVG，逐项检查缺失数为 0。上一条交接中的“5 组、30 个 SVG”是旧脚本漏计跨组范围后的低估，已在本条纠正。当前工作树干净，未改文章或图片。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：保持当前发布候选，上传前使用 manifest 和手机预览清单核对文件版本。


- 本次轮换确认时间：2026-12-30 05:19（Asia/Taipei）
- 正在做什么：继续核对正文中以反引号列出的图卡范围，避免遗漏未被 Markdown 链接扫描覆盖的资源。
- 已完成+证据：5 组“01 至 06”图卡范围共覆盖 30 个 SVG，逐项检查均存在，缺失数为 0。当前工作树干净，未改文章或图片。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：保持当前发布候选，上传前使用 manifest 和手机预览清单核对文件版本。


- 本次轮换确认时间：2026-12-30 05:16（Asia/Taipei）
- 正在做什么：对外链修复后的发布候选做最终引用可达性复核。
- 已完成+证据：当前 16 篇正文提取出 25 个去重外部 URL，逐个请求均返回 2xx，失败数为 0；`wechat/PUBLISH_MANIFEST.md` 原样校验 33 项哈希，错误数为 0。当前工作树干净，未新增内容修改。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：上传前按 `wechat/PUBLISH_CHECKLIST.md` 做人工手机预览，若文件未变更可直接使用当前 manifest。


- 本次轮换确认时间：2026-12-30 05:13（Asia/Taipei）
- 正在做什么：修复一个失效的 OWASP 外链，并完成发布候选回归。
- 已完成+证据：`wechat/13-memory-poisoning.md` 的 OWASP Agentic AI Threats and Mitigations 链接已从旧 404 地址更新为官方迁移地址，内容提交为 `1bc41af`；manifest 提交为 `202eff7`。新 URL 返回 HTTP 200，manifest 33 项哈希全部匹配；16 篇正文本地链接、Python 代码路径和一级标题均为 0 个错误。`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：上传前继续按 `wechat/PUBLISH_CHECKLIST.md` 和 `wechat/PUBLISH_MANIFEST.md` 操作。仓库侧暂无新的内容缺口。


- 本次轮换确认时间：2026-12-30 05:09（Asia/Taipei）
- 正在做什么：修补公众号正文延伸阅读的事实类型标记，并完成发布候选回归。
- 已完成+证据：`wechat/01-agent-memory-basics.md` 的 4 条论文或官方文档延伸阅读已补 `📄` 标记，内容提交为 `499973d`；`wechat/PUBLISH_MANIFEST.md` 已重生成，manifest 提交为 `c3fec4c`。原样 `sha256sum` 命令 33 项全部匹配。来源标记审计为 0 条 URL 列表缺标记；16 篇正文本地链接、Python 代码路径和一级标题扫描均为 0 个错误。`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍需要外部环境。
- 下一步：后续上传前继续按 `wechat/PUBLISH_CHECKLIST.md` 和 `wechat/PUBLISH_MANIFEST.md` 操作。仓库侧暂无新的内容缺口。


- 本次轮换确认时间：2026-12-30 05:05（Asia/Taipei）
- 正在做什么：继续做发布候选的仓库内审计，确认交接元数据和清单命令没有漂移。
- 已完成+证据：本轮审计基线为 `6e418f6`，提交后工作树干净。按 `wechat/PUBLISH_MANIFEST.md` 原样执行 `sha256sum`，33 项全部匹配；16 篇正文的本地 Markdown 锚点扫描为 0 个断链，正文共 26 个本地链接、8 个图片链接和 5 个外部链接。根 `WORKBOARD.md` 仍是全项目旧看板，W2 的发布候选记录已在本文件维护，本轮未改其他工作流文件。
- 未决项：公众号后台上传、真实手机编辑器预览、评论反馈和 GPU 重跑仍受外部环境限制。
- 下一步：若没有新的内容或版本变更，直接按 `wechat/PUBLISH_CHECKLIST.md` 做人工上传和手机预览；仓库侧不再重复生成产物。


- 本次轮换确认时间：2026-12-30 05:01（Asia/Taipei）
- 正在做什么：接棒后复核发布候选、离线实验和可发布资源状态。
- 已完成+证据：当前分支 `swarm/wechat`，HEAD 为 `d63d7ea`，复核前后工作树均干净。重新运行 `docs/chapter6/code/02_cost_and_failure.py`，得到 30 次调用、4,744 个写入 token、约 1,105 次检索打平；`docs/chapter9/code/02_why_editing_is_hard.py` 和 `exercises/run_all.py` 均通过。`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过。16 篇正文的本地链接、Python 代码路径和一级标题扫描均为 0 个错误；6 个 PNG 和 6 个 SVG 均可读，PNG 与 SVG 尺寸为 1600×900；manifest 33 项哈希复核通过。
- 实验边界：第 9 章 `03_minimal_edit.py` 的 RTX 4090 数据有历史提交 `e7024e8` 和正文 9.6 节作为仓库证据，本窗口未重跑 GPU；`01_model_edit.py` 仍未验证。未运行在线 API、远端长跑或公众号后台上传。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需人工环境。若要求当前窗口重新验证 GPU 编辑，需要 GPU 和模型环境。
- 下一步：人工上传前继续使用 `wechat/PUBLISH_MANIFEST.md` 和 `wechat/PUBLISH_CHECKLIST.md`，完成手机预览后记录文章版本、图片和反馈。仓库侧暂无新的明确修改项。


- 本次轮换确认时间：2026-12-30 04:59（Asia/Taipei）
- 本次轮换确认时间：2026-12-30 04:57（Asia/Taipei）
- 正在做什么：核对离线实验数字与当前脚本输出，完成交接前的事实修订和发布版本同步。
- 已完成+证据：`docs/chapter6/code/02_cost_and_failure.py` 实测输出为 30 次调用、4,744 个写入 token、约 1,105 次检索打平。`wechat/06-agentic-memory.md` 已将原先不一致的“约 1.1 万”改为当前脚本配置的实测值，提交 `3dc482a`；manifest 已在 `683b9e4` 更新，33 项哈希复核通过。`automations_peek` 返回 0 个 schedule，未创建或修改定时任务，也没有远端长跑实验需要处理。
- 未决项：GPU 编辑实验、公众号后台上传、真实手机编辑器预览和评论区反馈仍需要相应环境或外部人工操作。
- 下一步：暂停开启新任务，交接给下一席位时以当前提交和 manifest 为发布候选基线。

- 本次轮换确认时间：2026-12-30 04:54（Asia/Taipei）
- 正在做什么：完成脚本路径修订后的最终发布前回归。
- 已完成+证据：16 篇正文的文件链接、目录锚点、一级标题和 fenced code 内脚本路径扫描均通过，`errors=0`。随后运行 `uv run ruff check .`、`uv run ruff format --check .` 和 `PYTHONPATH=. uv run --extra graph --extra dev pytest -q`，全部通过。当前工作树干净。
- 未决项：GPU 编辑实验、公众号后台上传、真实手机编辑器预览和评论区反馈仍需要相应环境或外部人工操作。
- 下一步：以当前提交作为发布候选，人工上传前使用 manifest 校验文件版本。

- 本次轮换确认时间：2026-12-30 04:53（Asia/Taipei）
- 正在做什么：完成章节脚本批量运行，并明确 GPU-only 示例的运行边界。
- 已完成+证据：文章引用的 17 个非 GPU Python 入口均实际运行成功，2 个 GPU-only 脚本（第 9 章 `01_model_edit.py`、`03_minimal_edit.py`）按项目规则跳过。第 9 章正文已补充独立环境、模型下载和 GPU 注释，并加入无依赖的 `02_why_editing_is_hard.py` 离线入口。正文修复提交为 `838ac40`，manifest 已在 `f016b7f` 更新，33 项哈希复核通过。
- 未决项：GPU 编辑实验、公众号后台上传、真实手机编辑器预览和评论区反馈仍需要相应环境或外部人工操作。
- 下一步：保持 GPU 脚本只作可选实验，不把未运行结果写成已验证，继续做最终链接和发布候选复核。

- 本次轮换确认时间：2026-12-30 04:51（Asia/Taipei）
- 正在做什么：修复正文中 3 个不可运行的章节脚本路径，并重锁发布 manifest。
- 已完成+证据：`07-memory-tiers.md` 改为 `01_paging.py`，`08-skill-memory.md` 改为 `02_reflection_and_skills.py`，`10-evaluation-security.md` 改为 `02_memory_poisoning.py`。6 个相关脚本均实际运行成功，命令路径审计从 3 个缺失变为 0 个缺失。正文修复提交为 `e8b940c`，manifest 已在 `d0a6426` 重生成，33 项哈希校验通过。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。
- 下一步：继续保持当前版本作为发布候选，上传前再运行 manifest 复核命令。

- 本次轮换确认时间：2026-12-30 04:48（Asia/Taipei）
- 正在做什么：完成配图文件的可读性和配对验收。
- 已完成+证据：逐个解码 `wechat/images/` 下 6 个 PNG，均为有效 RGB PNG 且尺寸为 1600×900；6 个 SVG 均能被 XML 解析，`viewBox`、宽高均为 1600×900，SVG/PNG 一一配对，错误数 0。正文中的本地图像链接均指向存在的文件。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。
- 下一步：人工上传时按文章出现顺序准备 PNG 或复用 SVG，并在手机编辑器确认裁切和字号。

- 本次轮换确认时间：2026-12-30 04:47（Asia/Taipei）
- 正在做什么：完成逐篇 HTML 预览验收，覆盖 16 篇文章和 2 个视口。
- 已完成+证据：Pandoc 分别生成 16 个 HTML，Playwright 在 390px、1280px 共打开 32 页。最终检查结果为控制台错误 0、坏图 0、页面溢出 0、正文 H1 计数错误 0、表格溢出 0；代码块在窄视口保留横向滚动。首次脚本因显式 `--metadata title` 多生成一个 H1，已去掉该参数重跑，确认是检查脚本误报而非正文问题。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。
- 下一步：继续保留当前发布候选版本，人工上传时按清单执行真实手机预览。

- 本次轮换确认时间：2026-12-30 04:46（Asia/Taipei）
- 正在做什么：完成第一批可运行性验收，覆盖离线练习、代码风格和全量测试。
- 已完成+证据：实际运行 `uv run python exercises/run_all.py`，4 个练习全部 PASS；`uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q` 均通过。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。
- 下一步：继续做合并 HTML 的双视口验收和图片资源复核。

- 本次轮换确认时间：2026-12-30 04:42（Asia/Taipei）
- 正在做什么：复核发布清单中的可复制命令，修正一个换行转义问题。
- 已完成+证据：`wechat/PUBLISH_MANIFEST.md` 的 `sha256sum` 命令已改为单反斜杠续行。实际执行后输出 33 行，逐项哈希复核结果为 `manifest_entries=33 hash_errors=0`。修复提交为 `191b381`，工作树保持干净。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。未运行在线 API 或 GPU 实验。
- 下一步：人工上传前直接复制清单中的复核命令，哈希变化时停止上传并重新做本地预览。

- 本次轮换确认时间：2026-12-30 04:40（Asia/Taipei）
- 正在做什么：锁定发布候选版本，补齐可交接的正文与图片校验清单。
- 已完成+证据：新增 `wechat/PUBLISH_MANIFEST.md`，记录 16 篇正文、发布清单、README、12 个本地图文件和 2 个复用 SVG 的 SHA-256。脚本逐项校验 33 个条目，缺失文件 0 个、哈希不一致 0 个。清单已提交为 `d56a259`，复用图片使用仓库相对路径，没有写入本机绝对路径。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作。未运行在线 API 或 GPU 实验。
- 下一步：人工上传时以 `wechat/PUBLISH_MANIFEST.md` 对照文件版本，完成手机预览后记录发布日期、版本、图片和评论反馈。

- 本次轮换确认时间：2026-12-30 04:36（Asia/Taipei）
- 正在做什么：补做正文标题层级验收，确认上一轮预览结论没有被 Markdown 结构误判影响。
- 已完成+证据：逐篇解析 16 个 `wechat/[0-9][0-9]-*.md`，忽略 fenced code 后每篇恰有 1 个 H1，正文以 H2 为主，最高只到 H3，未发现标题跳级或代码注释误判。
- 未决项：公众号后台上传、真实手机编辑器预览和评论区反馈仍需要外部人工操作，仓库规则不允许代替执行。在线 API、GPU 实验也未运行。
- 下一步：保留当前提交作为发布候选版本，人工完成 `wechat/PUBLISH_CHECKLIST.md` 中的上传与手机预览后记录反馈。

- 本次轮换确认时间：2026-12-30 04:32（Asia/Taipei）
- 正在做什么：完成本地合并 HTML 的双视口预览和链接锚点复核，仓库侧可执行的发布前验收已完成。
- 已完成+证据：用 Pandoc 合并 16 篇正文，并用 Playwright 在 390px、1280px 视口打开。两种视口控制台错误均为 0，图片自然宽度正常，文档宽度未超出视口；代码块横向滚动计数分别为 15、7，表格横向滚动计数为 0。重新扫描本地文件链接和 Markdown 目录锚点，缺失目标 0 个。
- 未决项：真正的公众号后台上传、手机编辑器预览和评论区反馈仍需人工完成。未运行在线 API 或 GPU 实验，未把外部论文数字写成本机复现结果。
- 下一步：按 `wechat/PUBLISH_CHECKLIST.md` 完成真实后台上传与手机预览，并记录发布日期、版本、图片和读者反馈。

- 本次轮换确认时间：2026-12-30 01:22（Asia/Taipei）
- 正在做什么：完成接棒后的仓库状态与发布前静态验收，未发现需要继续修改的正文或图片问题。
- 已完成+证据：当前分支为 `swarm/wechat`，工作树干净，最新提交为 `755fb59`。已实际运行 `uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q`，均通过。对 16 篇 `wechat/*.md` 重新扫描本地链接和 fenced code 外的一级标题，缺失目标 0 个且每篇只有 1 个一级标题；6 张 PNG 均为 1600×900。
- 未决项：真正的公众号后台上传、手机编辑器预览和评论区反馈仍需人工完成。未运行在线 API 或 GPU 实验，未把外部论文数字写成本机复现结果。
- 下一步：按 `wechat/PUBLISH_CHECKLIST.md` 完成真实后台上传与手机预览，并记录发布日期、版本、图片和读者反馈。

- 本次轮换确认时间：2026-12-30 01:21（Asia/Taipei）
- 时间：2026-12-30 01:19（Asia/Taipei）
- 本次轮换确认时间：2026-12-30 01:18（Asia/Taipei）
- 正在做什么：完成本地发布预览验收并暂停新任务。16 篇正文已完成可读性首轮改写，发布清单已加入分层阅读和去空话门槛。
- 已完成+证据：`f150c44` 已提交正文与清单改动。使用 Pandoc 生成 16 篇合并 HTML，在 390px 和 1280px 视口用 Playwright 检查。手机视口下正文宽度等于视口宽度，0 个坏图，表格保持横向滚动，代码块保持横向滚动，控制台 0 个错误。此前 `uv run ruff check .`、`uv run ruff format --check .`、`PYTHONPATH=. uv run --extra graph --extra dev pytest -q`、本地链接和目录锚点检查均通过。`automations_peek` 返回 0 个 schedule，未创建或修改定时任务。
- 未决项：真正的公众号后台上传、手机编辑器预览和评论区反馈仍需人工完成。未运行在线 API 或 GPU 实验，未把外部论文数字写成本机复现结果。没有远端长跑实验需要处理。
- 下一步：交接后只按 `wechat/PUBLISH_CHECKLIST.md` 完成真实后台上传与手机预览，记录发布日期、版本、图片和读者反馈。仓库侧暂无新的明确任务。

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
