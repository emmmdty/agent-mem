# offline-ok
"""PYTHONPATH=../.. python3 -B -m pytest -q scripts/test_tables.py

在系列目录核对表格、图文对照和插画封面。CPU 约一秒。
"""

from base64 import b64decode
from dataclasses import replace
from xml.etree import ElementTree as ET

import check_examples
import pytest
from make_cards import IMG, Art, pages


@pytest.mark.parametrize("number", [number for number, *_ in pages([])])
def test_post_against_example(monkeypatch, number):
    """从稿件枚举篇号和图表，避免新增图表后漏掉复算。"""
    _, _, _, cards = next(pages([number]))
    checked = set()
    check_rows = check_examples.check_rows

    def record_rows(card, expected):
        check_rows(card, expected)
        checked.add(card.path)

    monkeypatch.setattr(check_examples, "check_rows", record_rows)
    check_examples.CHECKS[number]()
    expected = {card.path for card in cards if card.kind in {"表格", "刻度", "双刻度"}}
    if number == 22:
        expected.add(cards[4].path)
    assert checked == expected


@pytest.mark.parametrize(
    "number,index,old,new",
    [
        (1, 3, "订单在前 → 偏好 → 牛肉面", "订单在前 → 牛肉面 → 偏好"),
        (2, 4, "2.079", "2.097"),
        (3, 4, "长风、长风", "长风"),
        (4, 4, "西柜、东柜", "西柜"),
        (5, 5, "只按词 → 2/2 → 0/2", "只按词 → 2/2 → 1/2"),
        (6, 3, "xr-2050.", "xr-2050"),
        (7, 3, "工单 C", "模板 B"),
        (7, 5, "0.032266", "0.032258"),
        (8, 4, "P7 交付", "P7交付"),
        (10, 5, "7 月 29 日", "7 月 30 日"),
        (11, 3, "1 → 0", "0 → 0"),
        (12, 5, "能 → 不能", "不能 → 能"),
        (13, 4, "跳过 B → B → A", "跳过 B → B → B"),
        (14, 4, "没有 P7", "有 P7"),
        (15, 4, "XR-204 →", "XR-2049 →"),
        (16, 4, "1/16", "1/15"),
        (17, 5, "D、B、C", "B、C、D"),
        (18, 5, "白鹭组 → 白鹭组", "不知道 → 白鹭组"),
        (19, 3, "1/2", "1"),
        (20, 5, "1/2", "0"),
        (21, 4, "B 删西柜 → 东柜 → 空", "B 删西柜 → 空 → 空"),
        (22, 4, "再删摘要 → 0 条 → 1 条", "再删摘要 → 0 条 → 0 条"),
        (22, 5, "我每次都要加急。", "仅这单加急。"),
        (23, 2, "无结果", "找到原句"),
        (24, 5, "撤回后 → 牛肉面", "撤回后 → 空"),
    ],
)
def test_table_matches_experiment(monkeypatch, number, index, old, new):
    n, path, post, cards = next(pages([number]))
    card = cards[index - 1]
    lines = [line.replace(old, new) for line in card.lines]
    assert lines != card.lines
    cards[index - 1] = replace(card, lines=lines)
    monkeypatch.setattr(check_examples, "pages", lambda _: iter([(n, path, post, cards)]))
    with pytest.raises(ValueError, match=f"{card.path.name} {card.kind}第 .*实测"):
        check_examples.CHECKS[n]()


@pytest.mark.parametrize("bad", ["X → 1", "X →  → 1", "X → 1 → 2 → 3"])
def test_table_requires_three_cells(bad):
    _, _, _, cards = next(pages([19]))
    card = cards[2]
    with pytest.raises(ValueError, match="表格第 2 行"):
        replace(card, lines=[card.lines[0], bad, *card.lines[2:]]).reading_lines()


def test_table_reading_order():
    n, _, post, cards = next(pages([7]))
    card = cards[2]
    svg = ET.fromstring(Art(card).render(n, 3, post["栏目"]))
    expected = "名次 第二，向量榜 模板 B，关键词榜 模板 B"
    assert card.reading_lines()[1] == expected
    assert expected in svg.findtext("{*}desc")


def test_scenes_embedded():
    sources = set()
    for n, _, post, cards in pages([]):
        cover = cards[0]
        if cover.kind != "插画封面":
            continue
        svg = ET.fromstring(Art(cover).render(n, 1, post["栏目"]))
        (scene,) = svg.findall("{*}image")
        href = scene.attrib["{http://www.w3.org/1999/xlink}href"]
        source = IMG / "scenes" / f"{n:02}.jpg"
        assert (
            b64decode(href.removeprefix("data:image/jpeg;base64,"), validate=True)
            == source.read_bytes()
        )
        sources.add(source)
    assert sources == set((IMG / "scenes").glob("*.jpg"))


@pytest.mark.parametrize("last", ["小林 → E17", "林青 ↔ E17", "小林 ↔ E18", " ↔ E17"])
def test_invalid_connections(last):
    _, _, _, cards = next(pages([9]))
    card = cards[3]
    with pytest.raises(ValueError, match="连线图"):
        replace(card, lines=[*card.lines[:2], last]).reading_lines()


def test_wrong_person_with_same_edge_count(monkeypatch):
    n, path, post, cards = next(pages([9]))
    card = cards[3]
    cards[3] = replace(card, lines=[*card.lines[:2], "小林 ↔ E42"])
    monkeypatch.setattr(check_examples, "pages", lambda _: iter([(n, path, post, cards)]))
    with pytest.raises(ValueError, match="连线与实测不符"):
        check_examples.names()


def test_connection_endpoints_and_description():
    n, _, post, cards = next(pages([9]))
    svg = ET.fromstring(Art(cards[3]).render(n, 4, post["栏目"]))
    assert "称呼“小林”与工号 E17 同句出现" in svg.findtext("{*}desc")
    assert {edge.get("d") for edge in svg.findall("{*}path")} == {
        "M383 584 L697 584",
        "M383 584 L697 920",
        "M383 920 L697 920",
    }
