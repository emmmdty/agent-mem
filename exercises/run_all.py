# offline-ok
"""离线运行全部练习的参考答案。用法：python3 exercises/run_all.py"""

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


if __name__ == "__main__":
    main()
