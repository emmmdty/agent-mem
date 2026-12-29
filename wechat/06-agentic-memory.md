# Agentic memory 到底自动了什么：写入时先做一次判断

> **导语**：把每句话原样塞进记忆库很容易，结果是重复、冲突和过期事实一起回来。Agentic memory 把一部分判断移到写入阶段，让系统决定新增、更新、忽略还是删除。代价也从检索时转移到了每次写入。

## 目录

- [1. 从“原样保存”开始出问题](#1-从原样保存开始出问题)
- [2. extract-update 的四种动作](#2-extract-update-的四种动作)
- [3. 失败时为什么默认 ADD](#3-失败时为什么默认-add)
- [4. 自动组织不是免费](#4-自动组织不是免费)
- [5. 历史与当前视图要分开](#5-历史与当前视图要分开)
- [6. 最小可观察实现](#6-最小可观察实现)
- [7. 练习与延伸阅读](#7-练习与延伸阅读)

## 1. 从“原样保存”开始出问题

用户连续说了六句话：

```text
我在星辰银行做信贷风控。
对了，我是在星辰银行做风控的。
我住在城西的枫林小区。
我对花生过敏，点餐要特别注意。
我下周就要从星辰银行离职了。
上周搬家了，现在住城东的沿江花园。
```

原样保存会得到六条记录。搜索“我在哪里工作”时，系统可能同时返回“在星辰银行”和“下周离职”。搜索“我住哪里”时，两个小区都可能出现。回答模型被迫在冲突中猜测，且没有明确的更新规则。

Agentic memory 的想法是，在写入时先抽取候选事实，再拿候选和已有记忆比较。它把一部分“这句话与旧事实是什么关系”的工作显式化。

## 2. extract-update 的四种动作

一个可审计的决策协议可以只保留四个动作：

| 动作 | 适用情况 | 需要的字段 |
| --- | --- | --- |
| `ADD` | 没有相关旧事实 | 新记忆、来源、时间 |
| `UPDATE` | 同一事实发生变化 | 目标 ID、补丁、原因 |
| `NOOP` | 重复或无可保存信息 | 原因 |
| `DELETE` | 用户明确要求忘记 | 目标 ID、授权信息 |

流程可以画成：

```text
新消息 → 抽取候选 → 检索相关旧记忆 → 决策 ADD/UPDATE/NOOP/DELETE
                                      ↓
                              保存决策、证据和版本
```

模型输出必须经过模式校验。`UPDATE` 没有有效目标 ID 时，不能随便覆盖第一条相似结果。`DELETE` 必须验证用户和权限。所有动作都应写入审计日志，记录输入摘要、模型版本、决策、置信度和降级原因。

## 3. 失败时为什么默认 ADD

让模型返回 JSON 并不意味着 JSON 一定有效。解析失败、动作拼写错误、目标 ID 不存在都很常见。写入路径的默认值应选择可逆的动作：

```python
VALID = {"ADD", "UPDATE", "NOOP", "DELETE"}


def safe_decision(payload, new_text):
    if not isinstance(payload, dict):
        return {"action": "ADD", "content": new_text, "degraded": True}
    action = payload.get("action")
    if action not in VALID:
        return {"action": "ADD", "content": new_text, "degraded": True}
    if action == "UPDATE" and not payload.get("target_id"):
        return {"action": "ADD", "content": new_text, "degraded": True}
    return payload
```

默认 `NOOP` 会让用户刚说过的信息悄悄消失。默认 `UPDATE` 可能覆盖一条正确事实。`ADD` 会产生重复，却可以在后续清理和合并。这个选择不适合所有业务，但它把不可逆损失降到了更低。

注意 `ADD` 也不能绕过权限、敏感字段和提示注入检测。降级只意味着保留原始候选，并标记为 `degraded`，不意味着直接信任这句话。

## 4. 自动组织不是免费

写入侧增加一次或多次模型调用，可能生成摘要、标签、链接和冲突判断。本机运行 `docs/chapter6/code/02_cost_and_failure.py` 时，30 条记忆产生 30 次调用和 4,744 个写入 token，检索时每条结果平均只省下约 4 个 token。这个数字只属于当前脚本配置，不能当作通用价格。

可以先算打平点：

```text
打平检索次数 = 写入侧额外 token ÷ 每次检索节省 token
```

如果额外写入 10,000 token，每次检索少 5 token，需要约 2,000 次检索才能抵消。读写比低的客服会话可能不值得，高频个人助理才有机会回本。评估时至少同时看召回、回答质量、写入延迟、模型调用次数、token 和失败重试。

自动摘要还会删掉细节。产品编号、否定词、时间和来源不能只存在摘要里。建议保存原始文本、结构化字段和摘要的关联 ID，不要让摘要成为唯一事实来源。

## 5. 历史与当前视图要分开

`UPDATE` 就地覆盖很适合维护“当前住址”视图，却无法回答“我三个月前住在哪里”。如果产品需要历史问答，应采用双层结构：

```text
当前视图：user=u1, predicate=住址, value=沿江花园
历史事实：枫林小区, valid_to=2026-12-20
历史事实：沿江花园, valid_from=2026-12-20
```

Agentic 决策负责识别“这是同一属性的变化”，时间模块负责保留有效区间。两者可以同时存在。删除请求则另走删除流程，清理原始消息、当前视图、历史事实、向量、图边、缓存和导出快照。

## 6. 最小可观察实现

没有 API Key 时，可以用脚本化决策器模拟模型，让管线先跑通：

```python
class ScriptedDecider:
    def decide(self, old_items, new_text):
        if not old_items:
            return {"action": "ADD"}
        if "搬家" in new_text:
            return {"action": "UPDATE", "target_id": old_items[0].id}
        return {"action": "NOOP"}
```

测试不应只覆盖 happy path，还要覆盖：重复输入、目标 ID 不存在、模型返回乱码、跨用户更新、删除后再次搜索、未来生效的计划。每条自动决策都要能回到原消息，才能解释“为什么库里多了这一条”。

```bash
python docs/chapter6/code/01_extract_update.py
python docs/chapter6/code/02_cost_and_failure.py
python -m pytest -q
```

## 7. 练习与延伸阅读

练习一，给 `safe_decision` 加上 `confidence` 字段，低于阈值时保留 `ADD` 并进入人工复核队列。练习二，把当前视图和历史事实分开保存，验证过去时点查询。练习三，统计每次写入的 token、延迟和降级次数，计算自己的打平点。

- 📄 A-MEM，https://arxiv.org/abs/2502.12110（访问日期：2026-12-30）
- 📄 Mem0，https://arxiv.org/abs/2504.19413（访问日期：2026-12-30）
- 教材：[第六章 agentic memory 与自组织](../docs/chapter6/第六章%20agentic%20memory%20与自组织.md)
- 图卡：`../xiaohongshu/agent-memory-series/images/12-agentic-01.svg` 至 `13-extract-update-06.svg`

本文没有调用在线模型 API。示例用于说明协议和失败边界，不能据此声称某个框架效果更好。
