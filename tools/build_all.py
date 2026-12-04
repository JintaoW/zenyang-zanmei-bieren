"""按章节批量生成 docs/*.md。

章节范围见 tools/book.py，已按实际章首页核准（PDF 页 = 印刷页 + 19）。

护栏：重生成只允许改分段，不允许改文字。判断办法是去掉空白与页码注释后比较；
若文字有变（通常是 work/fixes.json 没写全，或订正被段落边界切断），本章不写入，
打印差异后跳过。确认要强写，加 --force。

用法：
  .venv/Scripts/python.exe tools/build_all.py            # 全部
  .venv/Scripts/python.exe tools/build_all.py ch05       # 只做一章
  .venv/Scripts/python.exe tools/build_all.py --force    # 无视护栏
"""
import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book  # noqa: E402
import build_md as B  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def plain(text: str) -> str:
    """去掉空白与页码注释，只留文字，用于判断「是否只改了分段」。"""
    return re.sub(r"\s|<!-- ?p\d+ ?-->", "", text)


def main(only: str | None = None, force: bool = False) -> int:
    refused = []
    for slug, start, end, title, sections in book.CHAPTERS:
        if only and slug != only:
            continue
        blocks = B.build(range(start, end + 1), sections)
        text = B.apply_fixes(B.render(blocks, title), quiet=True)
        dst = ROOT / "docs" / f"{slug}.md"
        old = dst.read_text(encoding="utf-8") if dst.exists() else ""

        if old and not force and plain(old) != plain(text):
            refused.append(slug)
            print(f"{slug}: 文字会变（不只是分段），未写入。差异：")
            a, b = plain(old), plain(text)
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
                if tag == "equal":
                    continue
                print(f"    docs: {a[max(0, i1 - 16):i2 + 16]!r}")
                print(f"    新稿: {b[max(0, j1 - 16):j2 + 16]!r}")
            print("    改 fixes.json 或 build_md.py 后重跑；确认无误可加 --force。")
            continue

        dst.write_text(text, encoding="utf-8")
        h2 = sum(1 for x in blocks if x["kind"] == "h2")
        h3 = sum(1 for x in blocks if x["kind"] == "h3")
        bq = sum(1 for x in blocks if x["kind"] == "bq")
        pages = len([x for x in blocks if x.get("page_start")])
        print(f"{slug:5s} {start:3d}-{end:3d}  {len(text):6d} 字  h2={h2:2d} h3={h3:2d} 引文={bq:2d} 页块={pages:3d}")

    if refused:
        print(f"\n{len(refused)} 章未写入：{','.join(refused)}")
        return 1
    return 0


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("-")]
    sys.exit(main(args[0] if args else None, "--force" in sys.argv))
