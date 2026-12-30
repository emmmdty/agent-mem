# offline-ok
"""离线运行全部练习的参考答案。

运行：python3 exercises/run_all.py
问题：确认 12 组练习能在没有 API、网络或 GPU 的环境中跑通。
预计耗时：通常少于 1 秒。
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def main() -> None:
    tests = sorted(ROOT.glob("*/test_ex*.py"))
    if not tests:
        raise SystemExit("没有找到练习测试")
    passed = 0
    for path in tests:
        subprocess.run([sys.executable, path.name], cwd=path.parent, check=True)
        print(f"PASS {path.parent.name}")
        passed += 1
    print(f"all exercises passed ({passed}/{len(tests)})")
    print("读法：每个 PASS 表示对应题目的离线断言通过，末行给出总数。")


if __name__ == "__main__":
    main()
