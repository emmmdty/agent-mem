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


if __name__ == "__main__":
    pickup()
    window()
    retrieval()
    print("读法：只验证列出的原句可见性、排序和存储行为，未请求真实模型。")
