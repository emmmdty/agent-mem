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


@pytest.mark.parametrize(
    "number,index,old,new",
    [
        (2, 4, "2.079", "2.097"),
        (6, 3, "xr-2050.", "xr-2050"),
        (7, 3, "工单 C", "模板 B"),
        (7, 5, "0.032266", "0.032258"),
        (19, 3, "1/2", "1"),
        (20, 5, "1/2", "0"),
        (23, 2, "无结果", "找到原句"),
    ],
)
def test_table_matches_experiment(monkeypatch, number, index, old, new):
    n, path, post, cards = next(pages([number]))
    card = cards[index - 1]
    lines = [line.replace(old, new) for line in card.lines]
    assert lines != card.lines
    cards[index - 1] = replace(card, lines=lines)
    monkeypatch.setattr(check_examples, "pages", lambda _: iter([(n, path, post, cards)]))
    with pytest.raises(ValueError, match=f"{card.path.name} 表格第 .*实测"):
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
