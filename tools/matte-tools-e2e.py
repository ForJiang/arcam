#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 ForJiang
# SPDX-License-Identifier: GPL-3.0
"""matte_tools 真图冒烟：装图自动修图链五步全跑（FEATURE-SPEC §1 门禁 4）。

用原版仓库自带的素材（黑底/白底 JPG、带透明 PNG）过整条链，打印每步结论。
用法：.venv/bin/python tools/matte-tools-e2e.py [素材目录]
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from arcam.matte_tools import (          # noqa: E402
    auto_prepare_char,
    content_bounds,
    cut_solid_bg,
)

def main() -> int:
    raw = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ARCAM_E2E_CHAR")
    if not raw:
        print("用法：tools/matte-tools-e2e.py <素材目录>（或设置环境变量 ARCAM_E2E_CHAR）")
        return 2
    src = Path(raw)
    if not src.is_dir():
        print(f"素材目录不存在：{src}")
        return 2
    files = sorted(p for p in src.iterdir()
                   if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
    if not files:
        print(f"{src} 里没有 jpg/png 素材")
        return 1
    for p in files:
        run(p)
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
