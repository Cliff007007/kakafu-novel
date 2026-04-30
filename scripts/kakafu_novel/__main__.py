#!/usr/bin/env python3
"""Package entry point — allows `python -m kakafu_novel`.

Author: 卡卡夫的 AI 探险
"""

import sys
from pathlib import Path

# Allow importing sibling module kakafu_novel_cli.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from kakafu_novel_cli import main

main()
