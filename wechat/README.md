# 公众号 / GitHub 长文系列

这组文章把教材和小红书图卡整理成适合公众号编辑器与 GitHub 阅读的长文。正文以 Markdown 为主，代码示例优先使用仓库内离线脚本，不把未运行的 API、GPU 或厂商数字写成已验证结果。

## 推荐发布顺序

先发布生命周期和检索基础，再按“关系 → 自组织 → 调度 → 技能 → 参数 → 评测 → 生态 → 审计 → 安全 → 工程 → 学习 → 发布”推进。每篇可以独立阅读，文末链接回教材章节和练习。

| 顺序 | 文件 | 主题 | 教材对应 | 配图 |
| ---: | --- | --- | --- | --- |
| 01 | [Agent 记忆到底是什么？](01-agent-memory-basics.md) | 记忆生命周期 | 第 1、3、5、10 章 | `01-*`、`03-*` |
| 02 | [检索到了，就等于记住了吗？](02-retrieval.md) | dense、BM25、混合检索 | 第 3 章 | `02-*` |
| 03 | [“我现在在哪工作？”](03-temporal.md) | 两条时间轴 | 第 5 章 | `03-*` |
| 04 | [一条记忆的完整生命周期](04-lifecycle.md) | add/search/update/delete | 第 1、10 章 | `04-*` |
| 05 | [多跳问题为什么需要关系图](05-graph-multihop.md) | 图记忆与实体消歧 | 第 4 章 | `08-*`、`09-*` |
| 06 | [Agentic memory 到底自动了什么](06-agentic-memory.md) | extract-update 与成本 | 第 6 章 | `12-*`、`13-*` |
| 07 | [分层记忆不是删除](07-memory-tiers.md) | core / recall / archival | 第 7 章 | `14-*`、`15-*` |
| 08 | [一次成功经验怎样变成技能](08-skill-memory.md) | 技能记忆与反思 | 第 8 章 | `16-*`、`17-*` |
| 09 | [参数化记忆和外部记忆的边界](09-parametric-memory.md) | 权重编辑与持续学习 | 第 9 章 | `18-*` |
| 10 | [记忆系统怎样验收](10-evaluation-security.md) | 指标、拒答与安全 | 第 10 章 | `19-*`、`20-*`、`21-*`、`22-*` |
| 11 | [记忆框架怎么选](11-framework-ecosystem.md) | 框架生态与能力矩阵 | 附录 B | `wechat/images/11-*` |
| 12 | [记忆基准怎么审](12-benchmark-audit.md) | 基准协议与复现 | 第 10 章 | `wechat/images/12-*` |
| 13 | [记忆投毒为什么难防](13-memory-poisoning.md) | 安全、隔离与删除 | 第 10 章 | `wechat/images/13-*` |
| 14 | [记忆系统的账单](14-engineering-cost.md) | 成本、延迟与回滚 | 第 10 章 | `wechat/images/14-*` |
| 15 | [从会 Python 到能做记忆系统](15-learning-path.md) | 学习路径与面试自测 | 全书 | `wechat/images/15-*` |
| 16 | [公众号发布操作清单](16-publishing-checklist.md) | HTML 预览与排版 | 全系列 | `wechat/images/16-*` |

## 图文发布说明

- 文章中的图片优先复用 `../xiaohongshu/agent-memory-series/images/`。新专题的 1600×900 PNG 落在 `wechat/images/`，正文引用相对路径，发布到公众号时直接上传对应文件。
- SVG 和 PNG 以无字或少字概念图为主，正文承担完整解释，避免图片与文章出现两套事实。
- 复制到公众号编辑器时，先粘贴标题和正文，再按图片引用顺序插入对应图卡。代码块建议使用等宽字体，表格过宽时改成项目符号。完整操作清单见 [16-publishing-checklist.md](16-publishing-checklist.md) 和可直接复制的 [PUBLISH_CHECKLIST.md](PUBLISH_CHECKLIST.md)。
- GitHub 阅读入口是本目录的 Markdown 文件。仓库主页可从 [README.md](../README.md) 进入教材、练习与研究资料。

## 发布前检查

```bash
# 仓库级静态检查
uv run ruff check .
PYTHONPATH=. uv run --extra graph --extra dev pytest -q
```

仓库当前没有统一的 Markdown 链接命令。若只检查本系列，可用下面的离线脚本扫描本文引用的本地路径：

```bash
python - <<'PY'
from pathlib import Path
import re
root = Path('.')
for path in sorted(Path('wechat').glob('*.md')):
    text = path.read_text()
    for target in re.findall(r'!?\[[^]]*\]\(([^)]+)\)', text):
        if target.startswith(('http://', 'https://', '#')):
            continue
        target = target.split('#', 1)[0]
        if target and not (path.parent / target).exists():
            print(f'{path}: missing {target}')
PY
```

所有第三方数字都应在发布前核对原文和访问日期。文章里的离线实验只代表仓库当前配置，不能直接比较不同论文、厂商或模型的结果。新文章统一使用一级标题、二级正文小节、三级小节，代码内的 `#` 注释不作为文档标题。
