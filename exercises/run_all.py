"""离线运行全部练习的参考答案。用法：python exercises/run_all.py"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def main() -> None:
    for path in sorted(ROOT.glob("*/test_ex*.py")):
        subprocess.run([sys.executable, path.name], cwd=path.parent, check=True)
        print(f"PASS {path.parent.name}")
    print("all exercises passed")


if __name__ == "__main__":
    main()
