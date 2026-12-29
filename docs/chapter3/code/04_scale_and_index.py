# offline-ok
"""第 3 章实验四：写入五万条消息后，第一次查询和后续查询各要等多久？

    python docs/chapter3/code/04_scale_and_index.py

离线 CPU 约一分钟。用哈希向量测本地全表检索，不加载模型，不测试 ANN。
"""

from __future__ import annotations

import random
import time

from minimem import BufferMemory
from minimem.base import MemoryItem
from minimem.utils.embedding import FakeEmbedder
from minimem.utils.metering import Meter
from minimem.vector import VectorMemory

USER = "u1"
SIZES = [1_000, 5_000, 20_000, 50_000]
N_QUERIES = 20

TOPICS = ["项目进展", "客户拜访", "风控模型", "周末计划", "读书笔记", "系统告警", "面试安排"]


def make_corpus(n: int) -> list[MemoryItem]:
    rng = random.Random(42)
    return [
        MemoryItem(f"{rng.choice(TOPICS)}：第 {i} 条记录，涉及若干细节与后续安排。")
        for i in range(n)
    ]


def bench(store, corpus: list[MemoryItem], meter: Meter) -> tuple[float, float, float]:
    """整批写入用墙钟计时，查询耗时从公开 search 调用的计量记录读取。"""
    t0 = time.perf_counter()
    store.add_many(corpus, user_id=USER)
    write_s = time.perf_counter() - t0

    meter.reset()
    store.search(f"{TOPICS[0]}的进展如何", user_id=USER, k=5)
    first_ms = meter.summary(op="search")["latency_ms_mean"]
    meter.reset()
    for i in range(N_QUERIES):
        store.search(f"{TOPICS[i % len(TOPICS)]}的进展如何", user_id=USER, k=5)
    return write_s, first_ms, meter.summary(op="search")["latency_ms_mean"]


def main() -> None:
    print("\n第 3 章实验四：同一批合成消息，比较 Buffer 和 dense（fake）")
    print(f"  每次取前五条。写入后先查一次，再取随后 {N_QUERIES} 次的平均耗时。\n")
    print("  消息数    模式       批量写入(s)     首次(ms)     后续均值(ms)")
    for n in SIZES:
        corpus = make_corpus(n)
        for label in ("Buffer", "dense"):
            meter = Meter()
            if label == "Buffer":
                store = BufferMemory(meter=meter)
            else:
                store = VectorMemory(embedder=FakeEmbedder(), mode="dense", meter=meter)
            write, first, warm = bench(store, corpus, meter)
            print(f"  {n:>6,}    {label:<8} {write:>11.3f}   {first:>10.3f}   {warm:>14.3f}")

    print("\n  读法")
    print("  dense 写入时算向量，第一次查询时才把它们拼成矩阵。两种检索都会扫描该用户的全部消息。")
    print("  Buffer 逐条调用 add，dense 成批编码。写入时间包含接口和计量开销。")
    print("  先看同一规模的首次和后续耗时，再沿同一模式看增长。单次计时受机器负载影响。")
    print("  这里没有测检索质量、真实模型推理或近似索引，无法据此推算切换索引的条数。")


if __name__ == "__main__":
    main()
