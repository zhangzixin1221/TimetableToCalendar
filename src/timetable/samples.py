# -*- coding: utf-8 -*-
"""自检 / 冒烟测试共用：找一份可用的课表 PDF。

查找顺序：命令行参数 → 环境变量 TIMETABLE_PDF → 项目根目录的 sample-timetable.pdf / 课表.pdf
→ 仓库自带的合成样例 fixtures/sample-timetable-standard.pdf（开箱即跑，无需真实课表）。
"""
from __future__ import annotations

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))           # .../src/timetable
_SRC = os.path.dirname(_HERE)                                 # .../src
_ROOT = os.path.dirname(_SRC)                                 # 项目根

# 合成样例：由 tools/make_fixture.py 生成，断言参数与之匹配
FALLBACK_FIXTURE = os.path.join(_ROOT, "fixtures", "sample-timetable-standard.pdf")


def find_pdf(argv=None):
    """返回一个存在的 PDF 路径，找不到返回 None。"""
    argv = sys.argv if argv is None else argv
    cands = [argv[1] if len(argv) > 1 else "", os.environ.get("TIMETABLE_PDF", "")]
    for up in (_SRC, _ROOT, os.path.dirname(_ROOT)):
        cands += [os.path.join(up, "sample-timetable.pdf"), os.path.join(up, "课表.pdf")]
    cands.append(FALLBACK_FIXTURE)
    for c in cands:
        if c and os.path.isfile(c):
            return c
    return None
