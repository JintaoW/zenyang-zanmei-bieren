"""在全书 OCR 结果里搜关键字，裁出命中页原图。

用法：python tools/find_any.py <关键字> [行数] [倍率]
输出 work/scan/a_<页>_<关键字>.png，并把「PDF页 / 印刷页 / 原行」打到屏幕。
"""
import json
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "work" / "pages"
OCR = ROOT / "work" / "ocr"
OUT = ROOT / "work" / "scan"
OFFSET = 19


def main() -> None:
    key = sys.argv[1]
    span = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    scale = float(sys.argv[3]) if len(sys.argv) > 3 else 2.4

    hits = []
    for f in sorted(OCR.glob("p-*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for d in data["lines"]:
            if key in d["text"]:
                hits.append((data["page"], d))
    if not hits:
        print("[miss]", key)
        return
    for pno, d in hits:
        print(f"pdf{pno} 印刷{pno - OFFSET}  y={d['y0']}-{d['y1']}  {d['text'][:50]}")

    pno, d = hits[0]
    top = max(0, int(d["y0"]) - 18 * span)
    bot = int(d["y1"]) + 18 * span
    im = Image.open(PAGES / f"p-{pno:03d}.png")
    box = im.crop((130, top, 975, bot))
    box = box.resize((int(box.width * scale), int(box.height * scale)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^\w\u4e00-\u9fff]", "", key)[:10]
    dst = OUT / f"a_{pno}_{safe}.png"
    box.save(dst)
    print(dst, box.size)


if __name__ == "__main__":
    main()
