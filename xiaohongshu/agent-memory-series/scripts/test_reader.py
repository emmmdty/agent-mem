# offline-ok
"""python3 -B -m pytest -q scripts/test_reader.py

在系列目录检查离线试读页的题序、图片、跳转和错链提示。CPU 约一秒。
"""

import re
from base64 import b64decode
from html import unescape

import pytest
import reader

SOURCE = reader.SOURCE.read_text(encoding="utf-8")


def test_reader_card_and_answer_order():
    html = reader.render(SOURCE)
    articles = re.findall(r'<article id="q(\d+)".*?</article>', html, re.S)
    assert articles == [f"{n:02}" for n in range(1, 25)]
    assert re.findall(r'href="#q(\d+)"', html.split("</nav>")[0]) == articles[::3]
    sections = re.findall(r"<article .*?</article>", html, re.S)
    for block, (n, _, _, question, answer, prompt, svg, card) in zip(
        sections, reader.questions(SOURCE), strict=True
    ):
        image, alt = re.search(
            r'<img src="data:image/svg\+xml;base64,([^"]+)" alt="([^"]+)"', block
        ).groups()
        assert b64decode(image, validate=True) == svg.encode()
        title = card.title.replace("<br>", "")
        assert unescape(alt).splitlines() == [title, *card.reading_lines(), card.note]
        transcript = block.split('<div class="transcript" hidden>')[1].split("</div>")[0]
        assert unescape(re.search(r"<h3>(.*?)</h3>", transcript)[1]) == title
        assert [
            unescape(s) for s in re.findall(r"<li>(.*?)</li>", transcript)
        ] == card.reading_lines()
        assert unescape(re.search(r"<p>(.*?)</p>", transcript)[1]) == card.note
        front, back = unescape(block).split("<details>")
        assert question in front and answer not in front
        assert answer in back and prompt in back
        assert re.findall(r'href="#q(\d+)"', block) == (
            ([f"{n - 1:02}"] if n > 1 else []) + [f"{n % 24 + 1:02}"]
        )


@pytest.mark.parametrize(
    "old,new,message",
    [
        ("[01 篇图 03]", "[02 篇图 03]", "篇号或图号"),
        ("01-why-memory-03.svg", "01-why-memory-04.svg", "应链接"),
        ("| [01 篇图 03]", "[01 篇图 03]", "应有 24 道"),
        ("| 订单先写，偏好后写。", "| | 订单先写，偏好后写。", "缺少题目"),
    ],
)
def test_reject_broken_question(old, new, message):
    with pytest.raises(ValueError, match=message):
        reader.render(SOURCE.replace(old, new, 1))


def test_check_does_not_overwrite_stale_output(tmp_path, monkeypatch):
    target = tmp_path / "reader.html"
    target.write_text("旧版")
    monkeypatch.setattr(reader, "OUTPUT", target)
    monkeypatch.setattr("sys.argv", ["reader.py", "--check"])
    with pytest.raises(SystemExit, match="缺失或有更新"):
        reader.main()
    assert target.read_text() == "旧版"
