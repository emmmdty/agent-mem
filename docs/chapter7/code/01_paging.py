# offline-ok
"""第 7 章实验一。找回同一条记录，能读到原来那句话吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter7/code/01_paging.py

默认用哈希向量，CPU 离线预计几秒。分别改变写入期间的访问次数和归档摘要开关。
"""

from __future__ import annotations

import os

from minimem.layered import LayeredMemory
from minimem.utils.embedding import Embedder, get_embedder
from minimem.utils.metering import Meter
from minimem.utils.tokens import count_tokens

USER = "u_demo"
BUDGET = 160
KEY = "我对花生过敏，点餐要特别注意。"
FILLER = [f"今天第 {i} 件事：例行的项目沟通与文档整理。" for i in range(1, 16)]


def scenario(
    embedder: Embedder, *, touch_key: int, summarize: bool = True
) -> tuple[LayeredMemory, str]:
    store = LayeredMemory(
        core_budget=BUDGET,
        recall_capacity=6,
        archival_summarize=summarize,
        embedder=embedder,
        meter=Meter(),
    )
    key_id = store.core_memory_append(KEY, user_id=USER)
    for _ in range(touch_key):
        # 此时只有一条候选。返回结果会增加访问次数，无需生成答案。
        store.search("过敏", user_id=USER, k=1)
    store.add_many(FILLER, user_id=USER)
    return store, key_id


def show_budget(store: LayeredMemory) -> str:
    stats = store.stats(user_id=USER)
    formatted = count_tokens(store.core_context(user_id=USER))
    return f"正文合计 {stats['core token']}，排成列表 {formatted} token"


def inspect_archive(embedder: Embedder, *, summarize: bool) -> None:
    print(f"\n归档摘要{'开启' if summarize else '关闭'}，写入期间未访问目标")
    # search 会改变每条返回记录的热度，两种搜索分别从同一初始条件开始。
    for include in (False, True):
        store, key_id = scenario(embedder, touch_key=0, summarize=summarize)
        hits = store.search("过敏", user_id=USER, k=len(FILLER) + 1, include_archival=include)
        target = next((h for h in hits if h.item.id == key_id), None)
        print(f"  include_archival={include}，返回 {len(hits)} 条，", end="")
        if target is None:
            print("没有目标 ID")
            continue
        layer = store.layer_of(key_id, user_id=USER)
        print(f"目标仍在 {layer}，正文「{target.content}」")
        if include:
            store.promote(key_id, user_id=USER)
            layer = store.layer_of(key_id, user_id=USER)
            text = next(i.content for i in store.all(user_id=USER) if i.id == key_id)
            print(f"  promote 后在 {layer}，正文「{text}」")
            print(f"  core {show_budget(store)}")


def main() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    print(f"第 7 章实验一 · 热度换页，编码器 {embedder.name}")
    print(f"原文「{KEY}」")
    print(f"core 预算 {BUDGET} token，recall 最多 6 条，目标之后再写入 {len(FILLER)} 条")
    for touch in (0, 1, 3):
        store, key_id = scenario(embedder, touch_key=touch)
        stats = store.stats(user_id=USER)
        path = ["core"] + [dst for mid, _, dst, _ in store.evictions if mid == key_id]
        print(f"\n提前访问 {touch} 次，目标路径 {' → '.join(path)}")
        print(
            f"  core / recall / archival 条数 {stats['core']} / {stats['recall']} / {stats['archival']}，换页 {stats['换页次数']} 次"
        )
        print(f"  core {show_budget(store)}")
    for summarize in (True, False):
        inspect_archive(embedder, summarize=summarize)

    print("""
读法
  先按目标 ID 看路径。访问一次和三次的差别有多大？这里没有模型判断回答对错。
  再看同一 ID 的正文。扩大搜索范围能找到归档记录，提升层级不会补回被删的字。
  为了排除排名干扰，搜索上限设成记录总数。fake 只能验证流程，不能验证语义召回。
  换用其他分词器或调整预算后，可能没有发生归档。请先检查目标路径。
""")


if __name__ == "__main__":
    main()
