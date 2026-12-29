# offline-ok
"""PYTHONPATH=../.. python3 -B -m pytest -q scripts/test_scales.py

在系列目录检查刻度越界、错标和误填。需教材 graph 依赖，CPU 约两秒。
"""

from dataclasses import replace
from xml.etree import ElementTree as ET

import check_examples
import pytest
from make_cards import BLUE, Art, pages


def render(value):
    n, _, post, cards = next(pages([5]))
    card = replace(cards[3], lines=[f"只留最近 → {value}", *cards[3].lines[1:]])
    return Art(card).render(n, 4, post["栏目"])


@pytest.mark.parametrize("value", ["3/2", "-1/2", "1/0", "0/-1", "1/85", "1/100", "1", "1/2/3"])
def test_invalid_scale(value):
    with pytest.raises(ValueError, match="05-long-context-04.svg 刻度第 1 行"):
        render(value)


@pytest.mark.parametrize("count,total", [(0, 1), (1, 1), (1, 2), (84, 84)])
def test_scale_blocks(count, total):
    svg = ET.fromstring(render(f"{count}/{total}"))
    blocks = svg.findall(".//{*}rect[@y='498']")
    assert len(blocks) == total
    assert all(int(block.get("width")) > 0 for block in blocks)
    assert sum(block.get("fill") == BLUE for block in blocks) == count


@pytest.mark.parametrize(
    "number,old,new",
    [(5, "0/2", "1/2"), (10, "执行 delete 后", "执行前"), (15, "2/8", "1/4"), (17, "8/10", "7/10")],
)
def test_valid_but_wrong_scale(monkeypatch, number, old, new):
    n, path, post, cards = next(pages([number]))
    index = next(i for i, card in enumerate(cards) if card.kind == "刻度")
    card = cards[index]
    lines = [line.replace(old, new) for line in card.lines]
    assert lines != card.lines
    cards[index] = replace(card, lines=lines)
    Art(cards[index]).render(n, index + 1, post["栏目"])
    monkeypatch.setattr(check_examples, "pages", lambda _: iter([(n, path, post, cards)]))
    with pytest.raises(ValueError, match="稿件.*实测"):
        check_examples.CHECKS[n]()
