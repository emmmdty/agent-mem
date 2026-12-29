# offline-ok
"""python3 xiaohongshu/agent-memory-series/scripts/check_layout.py

用本机 Chrome 或 Chromium 实测 SVG 文字是否超出排版宽度、画布或相互遮挡。
需要中文字体，约两秒。仅检查当前机器字体，不模拟平台的图片裁切。
"""

from __future__ import annotations

import json
import shutil
import subprocess
from html import escape, unescape
from pathlib import Path
from tempfile import TemporaryDirectory

from make_cards import ROOT, Art, pages


class MeasuredArt(Art):
    """复用生成器的宽度预算，不改变发布用的 SVG。"""

    def text(self, x, y, s, size, limit, *args, **kwargs):
        super().text(x, y, s, size, limit, *args, **kwargs)
        self.parts[-1] = self.parts[-1].replace("<text ", f'<text data-limit="{limit}" ', 1)


# SVG 的行框包含字形上下的留白。横向检查整行，纵向只比较实际着墨的范围。
PROBE = """
<script>
const ctx = document.createElement('canvas').getContext('2d');
const results = {cards: 0, texts: 0, errors: []};
for (const svg of document.querySelectorAll('svg')) {
    results.cards++;
    const prior = [];
    const file = svg.parentElement.id;
    for (const t of svg.querySelectorAll('text')) {
        results.texts++;
        const label = t.textContent;
        const report = error => results.errors.push([file, label, error]);
        const css = getComputedStyle(t);
        ctx.font = css.fontWeight + ' ' + css.fontSize + ' ' + css.fontFamily;
        const ink = ctx.measureText(label);
        const y = Number(t.getAttribute('y'));
        const top = y - ink.actualBoundingBoxAscent, bottom = y + ink.actualBoundingBoxDescent;
        const box = t.getBBox(), left = box.x, right = box.x + box.width;
        const limit = Number(t.dataset.limit);
        if (!(limit > 0 && box.width > 0 && top < bottom)) report('无法测量');
        if (box.width > limit + 0.5) report('超过预留宽度 ' + limit);
        if (left < 0 || right > svg.viewBox.baseVal.width ||
            top < 0 || bottom > svg.viewBox.baseVal.height) report('超出画布');
        for (const other of prior) {
            if (left < other.right && right > other.left && top < other.bottom && bottom > other.top)
                report('与「' + other.label + '」重叠');
        }
        prior.push({left, right, top, bottom, label});
    }
}
const output = document.createElement('pre');
output.textContent = JSON.stringify(results);
document.body.replaceChildren(output);
</script>
"""


def measure(browser, content):
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=out) as tmp:
        page = Path(tmp) / "cards.html"
        page.write_text(
            '<!doctype html><meta charset="utf-8"><body>' + content + PROBE, encoding="utf-8"
        )
        proc = subprocess.run(
            [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--disable-background-networking",
                f"--user-data-dir={tmp}/profile",
                "--dump-dom",
                page.as_uri(),
            ],
            capture_output=True,
            text=True,
            timeout=45,
        )
        if proc.returncode or "<pre>" not in proc.stdout:
            raise RuntimeError(f"浏览器未返回测量结果。{proc.stderr[-500:]}")
        return json.loads(unescape(proc.stdout.split("<pre>", 1)[1].split("</pre>", 1)[0]))


def main():
    browser = shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        raise SystemExit("需在 PATH 中提供 google-chrome 或 chromium")
    cards = []
    for n, _, post, series in pages([]):
        for i, card in enumerate(series, 1):
            svg = MeasuredArt(card).render(n, i, post["栏目"])
            cards.append(f'<div id="{escape(card.path.name)}">{svg}</div>')
    result = measure(browser, "".join(cards))
    if result["cards"] != len(cards) or result["texts"] != sum(s.count("<text ") for s in cards):
        raise RuntimeError("浏览器未测量全部图卡文字")
    if result["errors"]:
        raise SystemExit("\n".join(" ".join(row) for row in result["errors"]))
    print(f"检查 {result['cards']} 张图、{result['texts']} 个文本元素。")
    print("读法：本机浏览器未见文字越界或互相遮挡。图形遮挡和平台裁切需另看成图。")


if __name__ == "__main__":
    main()
