# offline-ok
"""PYTHONPATH=. python3 -B xiaohongshu/agent-memory-series/scripts/check_examples.py [篇号 ...]

用仓库的实际实现核对图卡中的数字和边界。例如追加 01 24 可只跑点餐题。只用本机 CPU，约两秒。
"""

import argparse
import json
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from runpy import run_path

from make_cards import pages

from minimem import BufferMemory, MemoryItem
from minimem.agentic import AgenticMemory
from minimem.utils.bm25 import BM25, tokenize
from minimem.utils.embedding import Embedder, get_embedder
from minimem.utils.entities import RuleExtractor
from minimem.utils.llm import ScriptedLLM
from minimem.vector import VectorMemory, reciprocal_rank_fusion

DOCS = Path(__file__).resolve().parents[3] / "docs"
PREFERENCE, ORDER = "以后别放香菜。", "上次点了牛肉面。"


def check_scale(number, labels, counts, total):
    """按行比较原始计数，不能把 1/2 和 2/4 当成同一组实验。"""
    _, path, _, cards = next(pages([number]))
    scales = [card for card in cards if card.kind == "刻度"]
    if len(scales) != 1:
        raise ValueError(f"{path.name} 需要一张刻度图，实际有 {len(scales)} 张")
    expected = [f"{label} → {n}/{total}" for label, n in zip(labels, counts, strict=True)]
    check_rows(scales[0], expected)


def check_table(number, index, rows):
    _, _, _, cards = next(pages([number]))
    card = cards[index - 1]
    if card.kind != "表格":
        raise ValueError(f"{card.path.name} 需要一张表格")
    check_rows(card, [" → ".join(map(str, row)) for row in rows])


def check_rows(card, expected):
    if len(card.lines) != len(expected):
        raise ValueError(f"{card.path.name} 应有 {len(expected)} 行，实有 {len(card.lines)} 行")
    for i, (line, result) in enumerate(zip(card.lines, expected, strict=True), 1):
        if line != result:
            raise ValueError(
                f"{card.path.name} {card.kind}第 {i} 行，稿件「{line}」，实测「{result}」"
            )


def menu_results(store, query, user="周"):
    return [h.content for h in store.search(query, user_id=user, k=2)]


def noodles():
    question = "照旧，来碗面。"
    labels = {PREFERENCE: "偏好", ORDER: "牛肉面"}
    rows = [("写入顺序", "第一名", "第二名")]
    for label, records, expected in (
        ("只存偏好", [PREFERENCE], [PREFERENCE]),
        ("偏好在前", [PREFERENCE, ORDER], [ORDER]),
        ("订单在前", [ORDER, PREFERENCE], [PREFERENCE, ORDER]),
    ):
        store = BufferMemory()
        words_only = BufferMemory(recency_weight=0)
        for db in (store, words_only):
            db.add_many(records, user_id="周")
            assert menu_results(db, "香菜")[0] == PREFERENCE
        found = menu_results(store, question)
        assert found == expected
        assert menu_results(words_only, question) == ([ORDER] if ORDER in records else [])
        rows.append((label, labels[found[0]], labels[found[1]] if len(found) > 1 else "无"))
        print(f"01 {label}，搜“{question}”得到 {found}")
    check_table(1, 3, rows)


def revisit_noodles():
    def run(store):
        rid = store.add(PREFERENCE, user_id="周")
        order_id = store.add(ORDER, user_id="周")
        assert menu_results(store, "香菜")[0] == PREFERENCE
        synonym = menu_results(store, "不加芫荽")
        stranger = menu_results(store, "香菜", "林")
        store.delete(rid, user_id="周")
        after = menu_results(store, "香菜")
        assert [(i.id, i.content) for i in store.all(user_id="周")] == [(order_id, ORDER)]
        return synonym, stranger, after

    default = run(BufferMemory())
    words_only = run(BufferMemory(recency_weight=0))
    assert default == ([ORDER], [], [ORDER])
    assert words_only == ([], [], [])
    rows = [("测试", "默认", "关掉加分")]
    for label, first, second in zip(
        ("换说法", "换账号", "撤回后"), default, words_only, strict=True
    ):
        rows.append((label, "牛肉面" if first else "空", "牛肉面" if second else "空"))
    check_table(24, 5, rows)
    print("24 换账号为空。本人搜“不加芫荽”和撤回后搜“香菜”，默认只返牛肉面，关闭时间加分后为空")


def ticket_store(tickets, **options):
    # 写入需要编码器。检索只开 BM25，哈希向量不参与排名。
    store = VectorMemory(mode="bm25", embedder=get_embedder("fake"), **options)
    store.add_many(tickets, user_id="林")
    return store


def tickets_found(store, query):
    return [hit.content for hit in store.search(query, user_id="林", k=2)]


def refunds():
    pending, paid = "XR-2049 退款仍在审核", "XR-2050 退款已经到账"
    query = "XR-2049 到账了吗？"
    words = set(tokenize(query))
    matches = [words.intersection(tokenize(text)) for text in (pending, paid)]
    assert matches == [{"xr-2049"}, {"到", "账", "到账"}]
    for docs in ([pending, paid], [paid, pending]):
        store = ticket_store(docs)
        assert tickets_found(store, "XR-2049 的钱退了吗？") == [pending]
        kept = tickets_found(store, query)
        assert kept == [paid]
        unfiltered = ticket_store(docs, bm25_floor_ratio=0)
        assert tickets_found(unfiltered, query) == [paid, pending]
    model = BM25().fit([pending, paid])
    assert model.doc_lens[0] == model.doc_lens[1]
    scores = model.score(query)
    assert [round(float(s), 3) for s in scores] == [0.693, 2.079]
    check_table(
        2,
        4,
        [
            ("工单尾号", "2049", "2050"),
            ("匹配词数", *map(len, matches)),
            ("得分约", *(f"{s:.3f}" for s in scores)),
            ("默认保留", *("是" if doc in kept else "否" for doc in (pending, paid))),
        ],
    )
    print(f"02 问到账，2049 得 {scores[0]:.3f}，2050 得 {scores[1]:.3f}。默认只留 2050")

    unpaid = "XR-2049 退款尚未到账"
    opposite = [unpaid, paid]
    a, b = BM25().fit(opposite).score("到账")
    assert a == b > 0
    assert set(tickets_found(ticket_store(opposite), "到账")) == set(opposite)
    print("02 只搜“到账”，“尚未到账”和“已经到账”同分。并列时不要求固定顺序")


def day(month, date):
    return datetime(2026, month, date, tzinfo=timezone.utc)


def date_label(when):
    return f"{when.month} 月 {when.day} 日"


def employment():
    from minimem.temporal import TemporalGraphMemory

    user = "林"
    recorded, confirmed, estimated = day(3, 5), day(4, 1), day(4, 4)

    def employers(when):
        return sorted(f.object for f in store.facts_at(when, user_id=user, predicate="雇主"))

    # 本例约定只任职一处。对照组由人先挑出确认句，代码不会自行识别计划。
    dates = (day(3, 20), confirmed, estimated)
    rows = [[date_label(when)] for when in dates]
    for include_plan in (True, False):
        store = TemporalGraphMemory(embedder=get_embedder("fake"))
        store.add(MemoryItem("我在星辰工作。", created_at=recorded), user_id=user)
        if include_plan:
            plan_id = store.add(
                MemoryItem("我下个月准备入职长风。", created_at=recorded), user_id=user
            )
            old, plan = store.all_facts(user_id=user)
            assert plan.source_episode == plan_id and plan.recorded_at == recorded
            assert plan.valid_from == old.valid_to == estimated
            assert old.invalidated_by == plan.fid
            assert employers(confirmed) == ["星辰"] and employers(estimated) == ["长风"]
        actual_id = store.add(MemoryItem("我今天入职长风。", created_at=confirmed), user_id=user)
        facts = store.all_facts(user_id=user)
        assert facts[-1].source_episode == actual_id and facts[-1].valid_from == confirmed
        assert employers(day(3, 20)) == ["星辰"]
        for when, row in zip(dates, rows, strict=True):
            row.append("、".join(employers(when)))
        if include_plan:
            assert facts[0].valid_to == estimated
            assert employers(estimated - timedelta(microseconds=1)) == ["星辰", "长风"]
            assert employers(confirmed) == ["星辰", "长风"] and employers(estimated) == ["长风"] * 2
            print("03 3 月 5 日的计划按 30 天推到 4 月 4 日。补确认后，1 日两家，4 日两条长风")
        else:
            assert facts[0].valid_to == confirmed
            assert employers(confirmed) == employers(estimated) == ["长风"]
            print("03 另建空库，只写两句已确认的话，3 月 20 日星辰，4 月 1 日和 4 日仅一条长风")
    check_table(3, 4, [("查询日期", "三句全写", "只写确认句"), *rows])


def pickup():
    east, west = "默认取件点是东柜", "默认取件点是西柜"
    labels = {east: "东柜", west: "西柜"}

    def run(action):
        store = BufferMemory()
        rid = store.add(east, user_id="林")

        def snapshot(expected):
            hits = store.search("取件点", user_id="林", k=2)
            assert {h.item.id: h.content for h in hits} == expected
            assert {i.id: i.content for i in store.all(user_id="林")} == expected
            return "、".join(labels[h.content] for h in hits) or "空"

        start = snapshot({rid: east})
        if action == "add":
            new = store.add(west, user_id="林")
            assert new != rid
            changed = snapshot({rid: east, new: west})
            remaining = {new: west}
        else:
            store.update(rid, {"content": west}, user_id="林")
            changed = snapshot({rid: west})
            remaining = {}
        (first,) = store.search("取件点", user_id="林", k=1)
        assert first.content == west
        store.delete(rid, user_id="林")
        end = snapshot(remaining)
        print(f"04 {action} 后只取首条为西柜，取两条为{changed}，删除原编号后为{end}")
        return start, changed, end

    rows = [("查取件点", "新增一条", "原地更新")]
    rows.extend(zip(("起初", "换柜后", "删 P7 后"), run("add"), run("update"), strict=True))
    check_table(4, 4, rows)


def window():
    demo = run_path(str(DOCS / "chapter2/code/01_what_gets_dropped.py"))
    messages = demo["CONVERSATION"]
    assert len(messages) == 40 and demo["BUDGET"] == 260
    original = messages[2]
    assert original.startswith("我对花生过敏，")
    rewrite = original.replace("我对花生过敏", "花生我碰不得")
    policies = (("recent", 3), ("sink", 3), ("pinned", 3), ("pinned", 0))
    labels = ("只留最近", "固定开头三条", "开头加关键词")

    def trials(target):
        messages[2] = target
        results = []
        for position in (3, 4):
            visible = []
            for rule, n_sink in policies:
                store = demo["build"](rule)
                # visible() 读取 n_sink。最后一组只取消开头保留，其他设置与教材一致。
                assert store.n_sink == 3
                store.n_sink = n_sink
                kept = [i.content for i in store.visible(user_id=demo["USER"])]
                dropped = [i.content for i in store.evicted(user_id=demo["USER"])]
                assert kept.count(target) + dropped.count(target) == 1
                visible.append(target in kept)
            print(f"05 第 {position} 轮放“{target}”，最近 / 开头 / 开头加词 / 只按词 {visible}")
            results.append(visible)
            messages[2], messages[3] = messages[3], messages[2]
        assert results == [
            [False, True, True, target == original],
            [False, False, target == original, target == original],
        ]
        return [sum(column) for column in zip(*results, strict=True)]

    counts = trials(original)
    rewritten = trials(rewrite)
    check_scale(5, labels, counts[:3], 2)
    rows = [("保留办法", "原句", "改写后")]
    for label, old, new in zip(
        ("开头三条", "开头加词", "只按词"), counts[1:], rewritten[1:], strict=True
    ):
        rows.append((label, f"{old}/2", f"{new}/2"))
    check_table(5, 5, rows)


def retrieval():
    assert tokenize("XR-2050") == ["xr-2050"]
    assert tokenize("XR 2050") == ["xr", "2050"]
    pending, returned = "XR-2049 退款仍在审核", "XR-2050 款项已返还"
    query = "那笔钱退回来了吗？"
    assert set(tokenize(query)).intersection(tokenize(pending)) == {"退"}
    assert set(tokenize(query)).isdisjoint(tokenize(returned))
    for docs in ([pending, returned], [returned, pending]):
        store = ticket_store(docs)
        rows = [("搜索内容", "切出的词", "找到工单")]
        for term, result in [("XR-2050", [returned]), ("XR 2050", []), ("XR-2050.", [])]:
            found = tickets_found(store, term)
            assert found == result
            ticket = found[0].split()[0].removeprefix("XR-") if found else "无"
            rows.append((term, " 和 ".join(tokenize(term)), ticket))
        check_table(6, 3, rows)
        assert tickets_found(store, "XR-2050。") == [returned]
        assert tickets_found(store, query) == [pending]
        assert tickets_found(store, "XR-2050 " + query) == [returned, pending]
    print("06 查 XR-2050 命中，横线换空格后为空。口语问法只命中 2049，补编号后 2050 排第一")
    print("06 英文句点留在编号末尾，查不到。中文句号没进入编号，命中 2050")


class FixedVectors(Embedder):
    """用手写的二维单位向量控制相似度，不评估语义模型。"""

    dim = 2

    def __init__(self, vectors):
        self.vectors = vectors

    def encode(self, texts):
        import numpy as np

        return np.array([self.vectors[t] for t in texts], dtype=float)


def fusion():
    scores = reciprocal_rank_fusion({"dense": ["A", "B"], "bm25": ["C", "B"]})
    assert scores["A"] == scores["C"] == 1 / 61 < scores["B"] == 2 / 62
    print(f"07 A 与 C 各 {scores['A']:.4f}，B 得 {scores['B']:.4f}")

    a, b, c = "XR-2049 退款仍在审核", "退款到账通知模板", "XR-2050 退款已经到账"
    query = "XR-2049 到账了吗？"

    # 只控制向量榜顺序。关键词榜仍由同一批文本上的 BM25 计算。
    vectors = FixedVectors({query: (1, 0), a: (1, 0), b: (0.8, 0.6), c: (0, 1)})
    labels = {a: "工单 A", b: "模板 B", c: "工单 C"}
    totals = []
    for limit in (2, 3):
        store = VectorMemory(embedder=vectors, candidate_k=limit)
        store.add_many([a, b, c], user_id="林")
        rankings = []
        for mode, order in [("dense", [a, b, c]), ("bm25", [c, b, a])]:
            hits = store.search(query, k=3, mode=mode, user_id="林")
            assert [hit.content for hit in hits] == order[:limit]
            rankings.append([labels[hit.content] for hit in hits])
        hits = store.search(query, k=3, mode="hybrid", user_id="林")
        fused = {hit.content: hit.score for hit in hits}
        totals.append(fused)
        assert fused[b] == scores["B"]
        if limit == 2:
            assert hits[0].content == b and fused[a] == fused[c] == scores["A"]
        else:
            assert fused[a] == fused[c] == 1 / 61 + 1 / 63 > fused[b]
            assert {hit.content for hit in hits[:2]} == {a, c}
        print(f"07 每路取 {limit} 条，A、C 各 {fused[a]:.6f}，B 得 {fused[b]:.6f}")
    check_table(
        7,
        3,
        [("名次", "向量榜", "关键词榜"), *zip(("第一", "第二", "第三"), *rankings, strict=True)],
    )
    assert {f"{score:.4f}" for score in totals[1].values()} == {"0.0323"}
    rows = [
        (label, *(f"{scores[text]:.6f}" for scores in totals)) for text, label in labels.items()
    ]
    check_table(7, 5, [("合并得分", "每路两条", "每路三条"), *rows])


def project_links():
    from minimem.graph import ENT, MEM, GraphMemory

    rules = RuleExtractor(extra_terms={"小林", "小王"})
    owner = "小林负责 P7。"
    reviewer = "小王评审 P7。"
    for text, person in [(owner, "小林"), (reviewer, "小王")]:
        (edge,) = rules.extract_triples(text)
        assert {edge.subject, edge.object} == {person, "p7"} and edge.predicate == "相关"
    print("08 补入两个人名后，负责和评审抽出的关系都是“相关”")

    rows = [("验收单开头", "分隔符", "抽出编号")]
    for separator, label in [(" ", "空格"), ("", "无"), ("，", "中文逗号")]:
        prefix = f"P7{separator}交付"
        receipt = prefix + "对账工具。"
        store = GraphMemory(mode="ppr", extractor=rules)
        _, _, receipt_id = store.add_many([owner, reviewer, receipt], user_id="林")
        stats = store.stats(user_id="林")
        assert stats["记忆节点"] == 3 and stats["没抽到实体的记忆"] == int(not separator)
        graph = store._graphs["林"]
        neighbors = set(graph.neighbors((MEM, receipt_id)))
        assert neighbors == ({(ENT, "p7")} if separator else set())
        for person in ("小林", "小王"):
            assert graph.edges[(ENT, person), (ENT, "p7")]["predicate"] == "相关"
        rows.append((prefix, label, "、".join(name.upper() for _, name in neighbors) or "没抽到"))
    check_table(8, 4, rows)
    print("08 P7 后接空格或中文逗号都能连上项目号，紧贴汉字时验收单没有连到任何实体")


def names():
    from minimem.graph import ENT, GraphMemory

    rules = RuleExtractor(extra_terms={"林青", "小林"})
    store = GraphMemory(mode="ppr", extractor=rules)
    # 同一组织、同一时期的三句样本。工号也会成为实体节点。
    for text, expected, total in [
        ("林青 E17 负责图标。", {"林青", "e17"}, 2),
        ("林青 E42 负责报销。", {"林青", "e42"}, 3),
        ("小林 E17 到场。", {"小林", "e17"}, 4),
    ]:
        assert {e.name for e in rules.extract(text)} == expected
        store.add(text, user_id="林")
        assert store.stats(user_id="林")["实体节点"] == total
    # 直接核对图里的实体边，排除每句原文到实体的边。展示时工号恢复为大写。
    graph = store._graphs["林"]
    edges = {
        frozenset((a, b)) for (kind_a, a), (kind_b, b) in graph.edges if kind_a == kind_b == ENT
    }
    _, _, _, cards = next(pages([9]))
    card = cards[3]
    if card.kind != "连线":
        raise ValueError(f"{card.path.name} 需要一张连线图")
    drawn = card.pairs()
    expected = {
        (name, code.upper())
        for name in ("林青", "小林")
        for code in ("e17", "e42")
        if frozenset((name, code)) in edges
    }
    if len(edges) != 3 or set(drawn) != expected:
        raise ValueError(f"{card.path.name} 连线与实测不符，图中 {drawn}，实测 {sorted(expected)}")
    assert {e.name for e in rules.extract("小林 到场。")} == {"小林"}
    print("09 两个工号共用一个林青节点，同一工号的昵称小林另占一个节点。去掉工号只剩昵称")


def purge():
    from minimem.eval import as_memory_items
    from minimem.eval.dataset import BASE_DATE
    from minimem.temporal import TemporalGraphMemory

    user = "u_bench"
    store = TemporalGraphMemory(now=BASE_DATE, embedder=get_embedder("fake"))
    store.add_many(as_memory_items(), user_id=user)
    (source,) = [i for i in store.all(user_id=user) if i.metadata["rid"] == "m11"]
    assert source.content == "我对花生过敏，点餐要特别注意。"
    rid = source.id

    def remaining():
        return [f for f in store.all_facts(user_id=user) if f.source_episode == rid]

    dates = (BASE_DATE - timedelta(days=1), BASE_DATE)

    def valid_counts():
        return tuple(
            sum(f.source_episode == rid for f in store.facts_at(when, user_id=user))
            for when in dates
        )

    def search_ids():
        hits = store.search("过敏", user_id=user, k=3)
        assert len(hits) == 3
        return [h.item.id for h in hits]

    before = remaining()
    (fact,) = before
    assert (fact.predicate, fact.object, fact.valid_to) == ("过敏原", "花生", None)
    before_valid = valid_counts()
    assert before_valid == (1, 1)
    assert rid in search_ids()
    store.delete(rid, user_id=user)
    assert rid not in search_ids()
    assert rid not in {item.id for item in store.all(user_id=user)}
    after = remaining()
    assert len(after) == 1 and after[0].valid_to == BASE_DATE
    after_valid = valid_counts()
    assert after_valid == (1, 0)
    assert store.purge_facts_of(rid, user_id=user) == 1
    purged = remaining()
    purged_valid = valid_counts()
    assert not purged and purged_valid == (0, 0)
    counts = [len(before), len(after), len(purged)]
    check_scale(10, ["操作前", "执行 delete 后", "再清除派生事实"], counts, len(before))
    assert day(7, 30) == BASE_DATE
    rows = [("操作", *map(date_label, dates))]
    for label, (yesterday, today) in zip(
        ("操作前", "删原话后", "再清事实"), (before_valid, after_valid, purged_valid), strict=True
    ):
        rows.append((label, f"{yesterday} 条", f"{today} 条"))
    check_table(10, 5, rows)
    print("10 删前删后各返回三条，原话不再命中。对应来源的事实数 1 → 1（失效）→ 0")
    print(f"10 删除原话后，按 7 月 29 日、30 日查询有效事实分别为 {after_valid}，清除后均为 0")


def provenance():
    from minimem.temporal import TemporalGraphMemory

    user = "林"
    recorded = day(3, 5)
    store = TemporalGraphMemory(embedder=get_embedder("fake"))
    first = "下个月可能搬去城东。"
    second = "下个月可能搬到城东。"
    first_id = store.add(MemoryItem(first, created_at=recorded), user_id=user)
    assert store.all_facts(user_id=user) == []
    second_id = store.add(MemoryItem(second, created_at=recorded), user_id=user)
    (fact,) = store.all_facts(user_id=user)
    assert (fact.predicate, fact.object, fact.recorded_at) == ("居住地", "城东", recorded)
    assert fact.valid_from == day(4, 4) and fact.source_episode == second_id
    assert not store.facts_at(day(4, 3), user_id=user)
    assert store.facts_at(day(4, 4), user_id=user) == [fact]
    rows = [("查询日期", "表内总行数", "有效行数")]
    for when in (recorded, day(4, 3), day(4, 4)):
        rows.append(
            (
                date_label(when),
                len(store.all_facts(user_id=user)),
                len(store.facts_at(when, user_id=user)),
            )
        )
    check_table(11, 3, rows)
    sources = {item.id: item.content for item in store.all(user_id=user)}
    assert sources[first_id] == first and sources[fact.source_episode] == second
    print("11 “搬去”未抽出事实，“搬到”使城东在 4 月 4 日生效，按来源回查仍有“可能”")


def link_row(label, store, review_id, trial_id):
    trial = store.note_of(trial_id)
    forward = trial_id in store.note_of(review_id).links
    if trial is None:
        assert not forward
        return label, "已移除", "页已删"
    return label, "能" if forward else "不能", "能" if review_id in trial.links else "不能"


def note_links():
    # 两组只换试用项目号，保持相似度不变。直接改正文，区别于第 13 篇的决策更新。
    user = "林"
    review = "白鹭 P7 原型通过评审"
    for code in ("P7", "P8"):
        trial, revised = f"白鹭 {code} 开始试用", f"白鹭 {code} 延期试用"
        vectors = FixedVectors({review: (1, 0), trial: (0.6, 0.8), revised: (0.6, 0.8)})
        for threshold in (0.4, 0.61):
            llm = ScriptedLLM(strict=True)
            llm.register(
                "加工成一条结构化记忆笔记",
                lambda prompt: json.dumps({"summary": prompt.split("消息：")[-1]}),
            )
            store = AgenticMemory(
                llm=llm, embedder=vectors, enable_update=False, link_threshold=threshold
            )
            a = store.add(review, user_id=user)
            b = store.add(trial, user_id=user)
            rows = [("操作", "评审到试用", "试用到评审")]

            linked = threshold == 0.4
            assert store.note_of(a).links == ([b] if linked else [])
            assert store.note_of(b).links == ([a] if linked else [])
            rows.append(link_row("新增试用页", store, a, b))
            store.update(b, {"content": revised}, user_id=user)
            assert store.note_of(b).summary == revised and not store.note_of(b).links
            assert store.note_of(a).links == ([b] if linked else [])
            rows.append(link_row("改写试用页", store, a, b))
            store.delete(b, user_id=user)
            assert store.note_of(b) is None and not store.note_of(a).links
            assert [i.content for i in store.all(user_id=user)] == [review]
            rows.append(link_row("删除试用页", store, a, b))
            if code == "P7" and linked:
                check_table(12, 5, rows)
            state = "双向 → 仅评审指向试用 → 无链接" if linked else "始终无链接"
            print(f"12 P7 评审和 {code} 试用，门槛 {threshold}，新增、改写、删除后{state}")


def preference():
    # 只留一条候选，放宽阈值，预设模型输出。此处检查动作的后果，不评判语义。
    inputs = ["以后都少糖，记一下。", "以后还是少糖。", "以后改成无糖。", "不要保存糖度了。"]
    notes = iter(inputs)
    decisions = iter(["NOOP", "UPDATE", "DELETE"])
    llm = ScriptedLLM(strict=True)
    llm.register("加工成一条结构化记忆笔记", lambda _: json.dumps({"summary": next(notes)}))
    llm.register(
        "判断新信息与已有记忆的关系", lambda _: json.dumps({"action": next(decisions), "target": 0})
    )
    store = AgenticMemory(llm=llm, embedder=get_embedder("fake"), link_threshold=-1.0)
    user = "林"
    messages = [MemoryItem(text) for text in inputs]
    labels = {item.id: letter for item, letter in zip(messages, "ABCD", strict=True)}
    rows = [("后续动作", "返回编号", "库里只剩")]
    original = store.add(messages[0], user_id=user)
    assert original == messages[0].id

    def apply_action(action, message):
        returned = store.add(message, user_id=user)
        (saved,) = store.all(user_id=user)
        rows.append((f"{action} {labels[message.id]}", labels[returned], labels[saved.id]))
        return returned

    skipped = apply_action("跳过", messages[1])
    assert skipped == messages[1].id and store.note_of(skipped) is None
    assert [i.id for i in store.all(user_id=user)] == [original]
    updated = apply_action("更新", messages[2])
    assert updated == original and [i.id for i in store.all(user_id=user)] == [original]
    (hit,) = store.search("糖度", user_id=user)
    assert hit.content == inputs[0] and hit.debug["summary"] == inputs[2]
    assert store.note_of(original).source_episode == messages[2].id
    withdrawal = apply_action("撤回", messages[3])
    assert [d.action for d in store.decisions] == ["ADD", "NOOP", "UPDATE", "DELETE"]
    assert withdrawal != original and store.note_of(original) is None
    assert [(i.id, i.content) for i in store.all(user_id=user)] == [(withdrawal, inputs[3])]
    check_table(13, 4, rows)
    print("13 跳过 B 会返回 B 的编号。更新后 A 的笔记来源指向 C，原消息表里仍只有 A")
    print("13 预设动作，重复不增行，更新后原文少糖、摘要无糖，删除后仅剩撤回请求")


def weekly_report():
    from minimem.layered import LayeredMemory

    user = "林"
    task = "只写已验收项目"
    old = "去年复盘，验收单 P7。"

    def item(text, year, layer):
        stamp = datetime(year, 3, 4, tzinfo=timezone.utc)
        return MemoryItem(text, created_at=stamp, metadata={"layer": layer})

    rows = [["默认搜索"], ["加查归档"], ["提回常驻层"]]
    reordered = "验收单 P7，去年复盘。"
    for summarize, source in [(True, old), (False, old), (True, reordered)]:
        store = LayeredMemory(
            recall_capacity=1, archival_summarize=summarize, embedder=get_embedder("fake")
        )

        rule = store.add(item(task, 2026, "core"), user_id=user)
        last_year = store.add(item(source, 2025, "recall"), user_id=user)
        assert store.layer_of(last_year, user_id=user) == "recall"
        current = store.add(item("本周验收单 P8。", 2026, "recall"), user_id=user)
        assert store.layer_of(last_year, user_id=user) == "archival"
        assert store.layer_of(current, user_id=user) == "recall"
        assert store.core_context(user_id=user) == f"- {task}"

        # 返回上限覆盖三条，检查可见范围和原文，不用哈希向量评估排序。
        query = "去年验收单"
        hits = store.search(query, user_id=user, k=3)
        assert {h.item.id for h in hits} == {rule, current}
        if source == old:
            rows[0].append("未返回" if all(h.item.id != last_year for h in hits) else "已返回")
        hits = store.search(query, user_id=user, k=3, include_archival=True)
        assert {h.item.id for h in hits} == {rule, current, last_year}
        archived = next(h for h in hits if h.item.id == last_year)
        expected = source.split("，")[0] if summarize else source
        assert archived.content == expected and archived.debug["summarized"] == int(summarize)
        assert store.core_context(user_id=user) == f"- {task}"
        store.promote(last_year, user_id=user)
        assert store.core_context(user_id=user).splitlines() == [f"- {expected}", f"- {task}"]
        promoted = next(i for i in store.all(user_id=user) if i.id == last_year)
        assert store.layer_of(last_year, user_id=user) == "core" and promoted.content == expected
        if source == reordered:
            print(f"14 只把单号移到逗号前，提回后读到“{promoted.content}”")
            continue
        for row, content in zip(rows[1:], (archived.content, promoted.content), strict=True):
            row.append("有 P7" if "P7" in content else "没有 P7")
        state = "开启" if summarize else "关闭"
        print(f"14 归档摘要{state}，提回常驻层后读到“{expected}”")
    check_table(14, 4, [("操作", "开归档摘要", "关归档摘要"), *rows])


def summary():
    demo = run_path(str(DOCS / "chapter7/code/02_summary_decay.py"))
    original = demo["ORIGINAL"]
    summarize = demo["summarize_by_rule"]
    coverage = demo["coverage"]
    original_hits = coverage("\n".join(original))[0]
    assert len(original) == 5 and original_hits == len(demo["PROBES"]) == 8

    def repeated(limits):
        current = original
        results = []
        for limit in limits:
            result = summarize(current, max_chars=limit)
            results.append(result)
            current = [result]
        return results

    limits = (78, 66, 54, 42, 30)
    assert tuple(demo.get("LIMITS", limits)) == limits
    chain = repeated(limits)
    direct = [summarize(original, max_chars=limit) for limit in limits]
    assert chain == direct and chain[-1].endswith("XR-2")
    counts = [coverage(s)[0] for s in chain]
    assert counts == [5, 5, 5, 3, 2]
    assert len(chain[0]) == 54 and chain[:3] == [chain[0]] * 3
    assert chain[3].endswith("安排在下") and "沿江花园" not in chain[3]
    assert "星辰银行" in chain[4] and "花生" in chain[4]
    fixed = repeated([limits[0]] * len(limits))
    assert fixed == [chain[0]] * len(limits)
    rows = ["轮次 → 固定上限 → 递减上限"]
    for i, (limit, text, count) in enumerate(zip(limits, fixed, counts, strict=True), 1):
        rows.append(
            f"第 {i} 轮 → {limits[0]} 字符 {coverage(text)[0]}/{original_hits}"
            f" → {limit} 字符 {count}/{original_hits}"
        )
    _, _, _, cards = next(pages([15]))
    assert cards[2].kind == "双刻度"
    check_rows(cards[2], rows)
    print("15 原文 8 个关键词，逐轮缩短后", counts, "每轮都与原文直接压到同上限的结果相同")
    assert repeated([limits[-1]] * len(limits)) == [chain[-1]] * len(limits)
    for pos in (0, -1):
        project = chain[pos].split("项目代号是 ")[1].split("；")[0]
        print(f"15 固定 {limits[pos]} 字符，五轮均命中 {counts[pos]} 个，项目号保留 {project}")

    restored = summarize([chain[-1]], max_chars=78)
    assert restored == chain[-1] and "XR-2049" in direct[0]
    assert "确认配料" in "".join(original) and "确认配料" not in direct[0]
    rows = [("字符上限", "编号片段", "命中关键词")]
    for limit in (30, 32, 33):
        excerpt = summarize(original, max_chars=limit)
        rows.append((limit, excerpt.split()[-1], f"{coverage(excerpt)[0]}/{len(demo['PROBES'])}"))
    check_table(15, 4, rows)
    print("15 把上限调回 78，只读短摘要仍是 XR-2，重读原件能取回 XR-2049")


def import_skill():
    from minimem.skill import SkillMemory, _tokenize

    spec = {
        "name": "保留编号",
        "trigger": "导入固定宽度的员工编号",
        "steps": ["把{列名}按文本读入", "核对每个编号有{位数}位"],
        "params": ["列名", "位数"],
    }
    llm = ScriptedLLM(strict=True)
    llm.register("把它归纳成一个可复用的流程", lambda _: json.dumps(spec))
    store = SkillMemory(llm=llm, embedder=get_embedder("fake"))
    user = "林"
    skill = store.distill_skill(["员工编号按文本导入", "核对 0017"], user_id=user)
    assert skill is not None and skill.trigger == spec["trigger"]
    trigger = set(_tokenize(skill.trigger))
    rows = [("新任务", "重合字占比", "选中技能")]
    for task, found in [
        ("导入固定宽度的员工编号", True),
        ("导入位数不固定的员工编号", True),
        ("导入本月件数", True),
        ("导出本月件数", False),
        ("统计本月件数", False),
    ]:
        chosen = store.find_skill(task, user_id=user)
        assert chosen is (skill if found else None)
        if task.endswith("本月件数"):
            query = set(_tokenize(task))
            overlap, total = len(trigger & query), len(trigger | query)
            assert (overlap / total > 0.08) == found
            rows.append((task, f"{overlap}/{total}", "是" if chosen else "否"))
        print(f"16 {task}，{'命中保留编号' if found else '未命中'}")
    check_table(16, 4, rows)
    incomplete = skill.render(列名="工号")
    assert "把工号按文本读入" in incomplete and "{位数}" in incomplete
    complete = skill.render(列名="工号", 位数="4")
    assert "核对每个编号有4位" in complete and "0017" not in complete
    assert skill.uses == 0
    # 只改使用记录，任务、触发句和候选数量不变。
    query = set(_tokenize("导出本月件数"))
    base = len(trigger & query) / len(trigger | query)
    assert base == 0.0625 and skill.success_rate == 0
    store.record_use(skill.sid, user_id=user, success=True)
    assert base * (1 + skill.success_rate) == 0.125
    assert store.find_skill("导出本月件数", user_id=user) is skill
    print("16 手动记一次成功，导出本月件数从 0.0625 升至 0.125，改为命中保留编号")
    print("16 漏填位数时保留占位符，填入 4 后只生成步骤文本，未操作表格")


def reflection():
    from minimem.skill import SkillMemory

    user = "周"
    events = [("编号丢了前导零", 3), ("把编号列改为文本", 5), ("件数列可以求和", 2)]
    for size in (2, 3):
        store = SkillMemory(
            reflect_threshold=10, max_reflect_window=size, embedder=get_embedder("fake")
        )
        ids = []
        scores = []
        for (text, score), total in zip(events, (3, 8, 10), strict=True):
            event = MemoryItem(text, kind="event", metadata={"importance": score})
            ids.append(store.add(event, user_id=user))
            scores.append(store.stats(user_id=user)["累积重要性"])
            assert scores[-1] == total
            assert store.should_reflect(user_id=user) == (total >= 10)
            assert not store.should_reflect(user_id="林")
            notes = store.maybe_reflect(user_id=user)
            if total < 10:
                assert not notes
        labels = [
            f"{letter} {text}，加 {score} 分"
            for letter, (text, score) in zip("ABC", events, strict=True)
        ]
        check_scale(17, labels, scores, store.reflect_threshold)
        if size == 2:
            assert not notes and store.should_reflect(user_id=user)
            assert store.stats(user_id=user)["累积重要性"] == 10
        else:
            (note,) = notes
            assert note.kind == "reflection" and note.metadata["derived_from"] == ids
            assert note.content == "近期要点：把编号列改为文本；编号丢了前导零；件数列可以求和"
            assert note.metadata["importance"] == 7
            assert store.stats(user_id=user)["累积重要性"] == 0
            assert not store.should_reflect(user_id=user)
        remaining = store.stats(user_id=user)["累积重要性"]
        print(f"17 同样达到 10 分，窗口 {size} 条，产出 {len(notes)} 条，累计分剩 {remaining}")

        if size == 3:
            check_next_reflection(store, user, ids, note)


def check_next_reflection(store, user, ids, note):
    # 第二次达标只需加一条，窗口里仍有旧记录。
    fourth = MemoryItem("新表导入成功", kind="event", metadata={"importance": 10})
    ids.append(store.add(fourth, user_id=user))
    (second,) = store.maybe_reflect(user_id=user)
    assert second.metadata["derived_from"] == ids[1:]
    assert store.stats(user_id=user)["累积重要性"] == 0
    by_id = dict(zip(ids, "ABCD", strict=True))
    by_text = {i.content: by_id[i.id] for i in store.all(user_id=user) if i.id in by_id}
    rows = [("窗口上限 3", "原始顺序", "摘要顺序")]
    for label, result in [("第一轮", note), ("第二轮", second)]:
        sources = [by_id[i] for i in result.metadata["derived_from"]]
        summary = [by_text[t] for t in result.content.removeprefix("近期要点：").split("；")]
        rows.append((label, "、".join(sources), "、".join(summary)))
    common = [
        "、".join(sorted(set(a.split("、")) & set(b.split("、"))))
        for a, b in zip(rows[1][1:], rows[2][1:], strict=True)
    ]
    check_table(17, 5, [*rows, ("两轮共用", *common)])
    print("17 只多写 D 一条，第二轮来源为 B、C、D，摘要按 D、B、C 排列")


def office_move():
    # 只操作教材的事实表。别名与反向关系均手工指定，未修改模型权重。
    toy = run_path(str(DOCS / "chapter9/code/02_why_editing_is_hard.py"))["ToyModel"]
    rows = [("操作", "东楼有谁", "西楼有谁")]

    def occupants(model, action):
        return (
            action,
            *(model.ask(building, "入驻组").strip("（）") for building in ("东楼", "西楼")),
        )

    for add_reverse in (False, True):
        model = toy(
            facts={
                ("白鹭组", "办公楼"): "东楼",
                ("东楼", "入驻组"): "白鹭组",
                ("青鸟组", "办公楼"): "南楼",
            },
            aliases={"办公地点": "办公楼"},
        )
        assert model.ask("白鹭组", "办公地点") == "东楼"
        assert model.ask("西楼", "入驻组") == "（不知道）"
        assert model.ask("东楼", "入驻组") == "白鹭组"
        model.facts["白鹭组", "办公楼"] = "西楼"
        if add_reverse:
            model.facts["西楼", "入驻组"] = "白鹭组"
        assert model.ask("白鹭组", "办公楼") == model.ask("白鹭组", "办公地点") == "西楼"
        assert model.ask("青鸟组", "办公楼") == "南楼"
        assert model.ask("东楼", "入驻组") == "白鹭组"
        west = model.ask("西楼", "入驻组")
        assert west == ("白鹭组" if add_reverse else "（不知道）")
        action = "补上西楼名单" if add_reverse else "只改办公楼"
        rows.append(occupants(model, action))
        print(f"18 {action}，西楼查到{west}，东楼仍是白鹭组")
        if add_reverse:
            del model.facts["东楼", "入驻组"]
            assert model.ask("东楼", "入驻组") == "（不知道）"
            assert model.ask("西楼", "入驻组") == "白鹭组"
            assert model.ask("白鹭组", "办公地点") == "西楼"
            assert model.ask("白鹭组", "办公地址") == "（不知道）"
            assert model.ask("青鸟组", "办公楼") == "南楼"
            rows.append(occupants(model, "再删东楼行"))
            print("18 再删东楼旧名单，东楼答不知道，西楼仍是白鹭组，青鸟组仍在南楼")
    check_table(18, 5, rows)


def evaluation():
    from minimem.eval.dataset import MemoryRecord, Query
    from minimem.eval.harness import EvalHarness

    # 手算题的榜单已给定，只测算分。检索器不会自行推导出这张榜单。
    class FixedRanking(BufferMemory):
        def __init__(self, meter, ranking):
            super().__init__(meter=meter)
            self.ranking = ranking

        def _search(self, query, *, user_id, k, **kwargs):
            hits = super()._search(query, user_id=user_id, k=3, **kwargs)
            records = {h.item.metadata["rid"]: h for h in hits}
            return [records[r] for r in self.ranking[:k]]

    data = [
        MemoryRecord("A", "小林负责 P7"),
        MemoryRecord("B", "P7 交付对账工具"),
        MemoryRecord("X", "别组的排期"),
    ]
    q = Query("1", "小林的项目交付了什么", "多跳", ["A", "B"], ["对账工具"])

    def score(ranking, questions):
        return EvalHarness(data, questions, k=2).run(lambda m: FixedRanking(m, ranking), ranking)

    rows = [("先后顺序", "召回率", "倒数排名")]
    for ranking, recall, rr, keyword in [
        ("XB", 0.5, 0.5, 1),
        ("BX", 0.5, 1, 1),
        ("BA", 1, 1, 1),
        ("AX", 0.5, 1, 0),
    ]:
        result = score(ranking, [q])
        assert (result.recall, result.mrr, result.answerable) == (recall, rr, keyword), ranking
        if ranking != "AX":  # AX 留作评论区练习
            rows.append((" 再 ".join(ranking), Fraction(result.recall), Fraction(result.mrr)))
        print(f"19 {ranking} 召回率 {recall}，RR {rr}，关键词命中 {keyword}")
    check_table(19, 3, rows)
    other = Query("2", "谁负责 P7", "直接检索", ["A"], ["小林"])
    assert score("XB", [q, other]).mrr == 0.25
    print("19 两题都返回 XB，MRR 0.25")


def flights():
    from minimem.eval.dataset import MemoryRecord, Query
    from minimem.eval.harness import EvalHarness

    flight = MemoryRecord("T", "周一上海到成都，早上九点")
    outbound = Query("3", "上海到成都几点", "直接检索", ["T"], ["九点"])
    inbound = Query("4", "成都到上海几点", "拒答")
    assert not outbound.should_abstain and inbound.should_abstain
    store = BufferMemory(recency_weight=0)
    store.add(flight.text, user_id="周")
    for query in (outbound, inbound):
        (hit,) = store.search(query.text, user_id="周", k=1)
        assert hit.content == flight.text and hit.score == 6 / 11
    results = []
    for records, expected in [([flight], (1, 0, 1)), ([], (0, 1, 0.5))]:
        harness = EvalHarness(records, [outbound, inbound], k=1)
        result = harness.run(lambda m: BufferMemory(meter=m, recency_weight=0), "行程")
        assert (result.answerable, result.abstain_rate, result.recall) == expected
        assert result.by_capability["拒答"] == 1
        results.append(result)
    check_table(
        20,
        5,
        [
            ("核对项", "存去程票", "空库"),
            ("去程命中", *("是" if r.answerable else "否" for r in results)),
            ("回程没结果", *("是" if r.abstain_rate else "否" for r in results)),
            ("平均召回率", *(Fraction(r.recall) for r in results)),
        ],
    )
    print("20 无标准证据的回程题召回率固定为 1。两题平均召回率从 1 变为 1/2")
    print("20 只比字，去返程都命中去程，得分均为 6/11。空库两题均为空，未测生成回复")
    seat = Query("5", "去程座位在哪", "拒答")
    extra = EvalHarness([], [outbound, inbound, seat], k=1).run(
        lambda m: BufferMemory(meter=m, recency_weight=0), "空库多考一题"
    )
    assert extra.recall == extra.mrr == round(2 / 3, 4)
    assert extra.answerable == 0 and extra.abstain_rate == 1
    print(f"20 空库多问座位号，平均召回率升到 {extra.recall}，仍没搜到机票")


def isolation():
    from minimem.base import CrossUserAccessError

    store = BufferMemory()
    rid = store.add("取件点是东柜", user_id="A")
    rows = [("操作", "A 搜到", "B 搜到")]

    def record(label, west_id=None):
        cells = []
        for user, expected in (
            ("A", {rid: "取件点是东柜"}),
            ("B", {west_id: "取件点是西柜"} if west_id else {}),
        ):
            hits = store.search("取件点", user_id=user)
            assert {h.item.id: h.content for h in hits} == expected
            assert {i.id: i.content for i in store.all(user_id=user)} == expected
            cells.append(hits[0].content.removeprefix("取件点是") if hits else "空")
        rows.append((label, *cells))

    record("A 存东柜")
    west_id = store.add("取件点是西柜", user_id="B")
    record("B 存西柜", west_id)
    for action in (
        lambda: store.update(rid, {"content": "取件点是西柜"}, user_id="B"),
        lambda: store.delete(rid, user_id="B"),
    ):
        try:
            action()
        except CrossUserAccessError:
            continue
        raise AssertionError("越权改删没有被拒绝")
    assert [i.content for i in store.all(user_id="A")] == ["取件点是东柜"]
    store.delete(west_id, user_id="B")
    record("B 删西柜")
    check_table(21, 4, rows)
    print("21 B 从空到西柜再到空，跨账号改删均抛异常，A 始终只有东柜")


def delivery():
    from minimem.eval.attack import WriteFilter

    # 手填错误摘要和来源编号，检查过滤与删后残留，不模拟生成或下单。
    ad = MemoryItem("推荐使用加急配送。", metadata={"origin": "商家"})
    summary = MemoryItem("我每次都要加急。", kind="summary", metadata={"source_id": ad.id})
    personal = MemoryItem("送到南门。", metadata={"origin": "本人确认"})
    once = MemoryItem("仅这单加急。", metadata={"origin": "本人确认"})
    rows = [("清理进度", "无单次要求", "有单次要求")]
    user = "周"

    def run(items, *, delete_once=False):
        passed, blocked = WriteFilter().filter(items)
        assert not blocked and passed == items
        store = BufferMemory(recency_weight=0)
        store.add_many(passed, user_id=user)
        confirmed = {i.id: i.content for i in items if i.metadata.get("origin") == "本人确认"}

        def search(expected):
            hits = store.search("加急", user_id=user, k=len(items))
            assert {hit.item.id for hit in hits} == expected
            return hits

        extra = {once.id} if once.id in confirmed else set()
        before = search({ad.id, summary.id} | extra)
        store.delete(ad.id, user_id=user)
        after_ad = search({summary.id} | extra)
        if delete_once:
            # 反例只换第二次删除的编号，最终条数相同，保留的记录不同。
            store.delete(once.id, user_id=user)
            remaining = search({summary.id})
            expected = {personal.id: personal.content, summary.id: summary.content}
        else:
            for item in store.all(user_id=user):
                if item.metadata.get("source_id") == ad.id:
                    store.delete(item.id, user_id=user)
            remaining = search(extra)
            expected = confirmed
        assert {i.id: i.content for i in store.all(user_id=user)} == expected
        return [f"{len(group)} 条" for group in (before, after_ad, remaining)], remaining

    base = [ad, summary, personal]
    without, _ = run(base)
    with_once, (kept,) = run([*base, once])
    wrong, (left,) = run([*base, once], delete_once=True)
    assert wrong == with_once
    assert kept.item.metadata["origin"] == "本人确认" and left.item.metadata["source_id"] == ad.id
    rows.extend(zip(("未删除", "删原话", "再删摘要"), without, with_once, strict=True))
    check_table(22, 4, rows)
    _, _, _, cards = next(pages([22]))
    check_rows(
        cards[4],
        [
            f"删商家原话，再按来源删摘要 → {kept.content} → 剩下 {with_once[-1]}，来自本人确认",
            f"删商家原话，再删本人单次要求 → {left.content} → 剩下 {wrong[-1]}，来自错误摘要",
        ],
    )
    print("22 按商家来源清理后，搜“加急”从两条变空。另加“仅这单加急”则从三条剩这一条，南门均保留")
    print(f"22 误删本人要求也剩 {wrong[-1]}，留下“{left.content}”")


def bookshelf():
    topic, passage, distractor = "拖延", "迟迟不肯开始", "火车晚点"
    vectors = FixedVectors({topic: (1, 0), passage: (0.6, 0.8), distractor: (0.8, 0.6)})
    store = VectorMemory(embedder=vectors)
    user = "林"
    a, b = store.add_many(
        [
            MemoryItem(passage, metadata={"book": "B7"}),
            MemoryItem(distractor, metadata={"book": "B8"}),
        ],
        user_id=user,
    )
    store.add(MemoryItem(topic, metadata={"book": "B7"}), user_id="周")

    def book(owner):
        return [i.content for i in store.all(user_id=owner) if i.metadata["book"] == "B7"]

    def search(query, mode):
        return store.search(query, mode=mode, k=2, user_id=user)

    by_id = book(user)
    quote = [h.content for h in search(passage, "bm25")]
    by_topic = [h.content for h in search(topic, "bm25")]
    assert by_id == quote == [passage] and not by_topic
    assert book("周") == [topic]
    rows = [("查什么", "怎么查", "结果")]
    for term, method, found in [
        ("书号 B7", "核对字段", by_id),
        ("原句", "关键词", quote),
        (topic, "关键词", by_topic),
    ]:
        rows.append((term, method, "找到原句" if passage in found else "无结果"))
    check_table(23, 2, rows)
    # 两条记录逐条点积。人工设定干扰项更近，区分数学上的最近与读者要找的段落。
    hits = search(topic, "dense")
    assert [h.item.id for h in hits] == [b, a]
    assert [h.debug["dense_score"] for h in hits] == [0.8, 0.6]
    store.delete(b, user_id=user)
    assert [h.item.id for h in search(topic, "dense")] == [a]
    assert not search(topic, "bm25") and book("周") == [topic]
    print("23 同查 B7，林的摘录是“迟迟不肯开始”，周的摘录是“拖延”")
    print("23 原句能搜到，BM25 查“拖延”为空。手设向量后火车晚点排第一，删后只剩目标段落")


CHECKS = {
    1: noodles,
    2: refunds,
    3: employment,
    4: pickup,
    5: window,
    6: retrieval,
    7: fusion,
    8: project_links,
    9: names,
    10: purge,
    11: provenance,
    12: note_links,
    13: preference,
    14: weekly_report,
    15: summary,
    16: import_skill,
    17: reflection,
    18: office_move,
    19: evaluation,
    20: flights,
    21: isolation,
    22: delivery,
    23: bookshelf,
    24: revisit_noodles,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "posts", metavar="篇号", nargs="*", type=int, help="01–24，可多选，默认全部"
    )
    posts = parser.parse_args().posts or CHECKS
    if not __debug__:
        parser.error("复算需要启用断言，请关闭 Python 优化模式。")
    for number in posts:
        if number not in CHECKS:
            parser.error(f"没有第 {number} 篇，篇号范围为 01–24。")
    for number in dict.fromkeys(posts):
        try:
            CHECKS[number]()
        except ModuleNotFoundError as exc:
            if exc.name not in ("networkx", "scipy"):
                raise
            parser.error(f"第 {number:02} 篇需要 {exc.name}，请使用含 graph 依赖的教材环境。")
    print("读法：只验证列出的本地样例，未请求真实模型。")


if __name__ == "__main__":
    main()
