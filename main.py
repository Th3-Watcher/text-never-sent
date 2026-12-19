"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """I made a mistake and I think about it every single day since. Also your dog likes me better."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
