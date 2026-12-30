# offline-ok
"""python3 xiaohongshu/agent-memory-series/scripts/make_remaining.py

沿用旧入口，按稿件重绘 04 至 24 篇，约一秒。正文只在 Markdown 中维护。
"""

from make_cards import main

if __name__ == "__main__":
    main(first=4)
