# offline-ok
"""PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py

用仓库的实际实现核对图卡中的数字和边界。只用本机 CPU，约两秒。
"""

from pathlib import Path
from runpy import run_path

from minimem import BufferMemory
from minimem.utils.bm25 import tokenize
from minimem.vector import reciprocal_rank_fusion

DOCS = Path(__file__).resolve().parents[3] / "docs"


def pickup():
    store = BufferMemory()
    rid = store.add("东柜", user_id="林")
    store.update(rid, {"content": "西柜"}, user_id="林")
    assert [i.content for i in store.all(user_id="林")] == ["西柜"]
    store.delete(rid, user_id="林")
    assert not store.all(user_id="林")
    print("04 默认点从东柜改为西柜，删除后本人列表为空")


def window():
    demo = run_path(str(DOCS / "chapter2/code/01_what_gets_dropped.py"))
    messages = demo["CONVERSATION"]
    assert len(messages) == 40 and demo["BUDGET"] == 260
    target = messages[2]
    assert "过敏" in target
    for position, expected in [(3, [False, True, True]), (4, [False, False, True])]:
        if position == 4:
            messages[2], messages[3] = messages[3], messages[2]
        found = [
            any(item.content == target for item in demo["build"](p).visible(user_id=demo["USER"]))
            for p in ("recent", "sink", "pinned")
        ]
        assert found == expected, found
        print(f"05 第 {position} 轮，最近 / 开头 / 固定 {found}")


def retrieval():
    assert tokenize("XR-2049") == ["xr-2049"]
    assert tokenize("XR 2049") == ["xr", "2049"]
    print("06 连字符保留为一个词，空格切成两个")
    scores = reciprocal_rank_fusion({"dense": ["A", "B"], "bm25": ["C", "B"]})
    assert scores["A"] == scores["C"] == 1 / 61 < scores["B"] == 2 / 62
    print(f"07 A 与 C 各 {scores['A']:.4f}，B 得 {scores['B']:.4f}")


def purge():
    from minimem.utils.embedding import get_embedder

    demo = run_path(str(DOCS / "chapter5/code/02_provenance.py"))
    user = demo["USER"]
    store = demo["build"](get_embedder("fake"))
    rid = next(i.id for i in store.all(user_id=user) if "过敏" in i.content)

    def remaining():
        return [f for f in store.all_facts(user_id=user) if f.source_episode == rid]

    assert len(remaining()) == 1 and remaining()[0].valid_to is None
    store.delete(rid, user_id=user)
    assert rid not in {item.id for item in store.all(user_id=user)}
    assert len(remaining()) == 1 and remaining()[0].valid_to is not None
    assert store.purge_facts_of(rid, user_id=user) == 1 and not remaining()
    print("10 对应来源的事实数 1 → 1（失效）→ 0")


def summary():
    demo = run_path(str(DOCS / "chapter7/code/02_summary_decay.py"))
    current = demo["ORIGINAL"]
    counts = [demo["coverage"]("\n".join(current))[0]]
    for round_no in range(1, 6):
        result = demo["summarize_by_rule"](current, max_chars=max(20, 90 - round_no * 12))
        current = [result]
        counts.append(demo["coverage"](result)[0])
    assert counts == [8, 5, 5, 5, 3, 2] and current[0].endswith("XR-2")
    print("15 关键词命中", counts, "末尾 XR-2")


def reflection():
    from minimem import MemoryItem
    from minimem.skill import SkillMemory
    from minimem.utils.embedding import get_embedder

    store = SkillMemory(reflect_threshold=10, embedder=get_embedder("fake"))
    for score, kind, expected in [
        (3, "event", False),
        (5, "event", False),
        (9, "reflection", False),
        (2, "event", True),
    ]:
        store.add(MemoryItem("手填示例", kind=kind, metadata={"importance": score}), user_id="周")
        assert store.should_reflect(user_id="周") == expected
    assert not store.should_reflect(user_id="林")
    print("17 重要性 3 + 5 + 2 达到 10，反思产物分数不累加")


if __name__ == "__main__":
    pickup()
    window()
    retrieval()
    purge()
    summary()
    reflection()
    print("读法：只验证列出的原句可见性、排序和存储行为，未请求真实模型。")
