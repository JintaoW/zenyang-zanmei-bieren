"""可复现校验：从 OCR 重新结构化 12 章，与 docs/ 逐字节比对。

用法：.venv/Scripts/python.exe tools/check_repro.py

docs/chNN.md 是脚本产物，不是手稿。凡改正文，只能走两条路：
  1. OCR 错字 → 写进 work/fixes.json，由 apply_fixes() 应用；
  2. 结构化规则错 → 改 build_md.py（章表、节标题表在 book.py）。
直接手改 docs/ 会让成品与脚本脱钩，下次重生成就丢，本脚本就是用来拦住这种漂移的。

依赖 work/（原图与 OCR，不在版本库内），干净克隆上跑不了。
"""
import difflib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import book  # noqa: E402
import build_md as B  # noqa: E402


def build_chapter(start: int, end: int, title: str, sections) -> str:
    blocks = B.build(range(start, end + 1), sections)
    return B.apply_fixes(B.render(blocks, title), quiet=True)


def main() -> int:
    bad = 0
    for slug, start, end, title, sections in book.CHAPTERS:
        path = B.ROOT / "docs" / f"{slug}.md"
        want = path.read_text(encoding="utf-8")
        got = build_chapter(start, end, title, sections)
        if got == want:
            print(f"{slug}  一致")
            continue
        bad += 1
        print(f"{slug}  不一致：")
        diff = list(
            difflib.unified_diff(
                want.split("\n"), got.split("\n"), fromfile="docs", tofile="脚本", lineterm="", n=0
            )
        )
        for line in [x for x in diff if x[:1] in "+-" and not x.startswith(("+++", "---"))][:8]:
            print(f"    {line[:120]}")
    print(f"\n{len(book.CHAPTERS) - bad}/{len(book.CHAPTERS)} 章可复现")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
