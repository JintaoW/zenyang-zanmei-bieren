"""按关键字定位 OCR 行，裁出该行附近的书页原图并放大。

用法：
  python tools/find_crop.py <页> <关键字> [行数] [倍率]
页参数同 crop.py：p271 表示印刷页，pdf290 表示 PDF 页。
输出 work/scan/f_<pdf页>_<关键字>.png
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
    raw = sys.argv[1]
    if raw.startswith("pdf"):
        pno = int(raw[3:])
    else:
        pno = int(raw.lstrip("p")) + OFFSET
    key = sys.argv[2]
    span = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    scale = float(sys.argv[4]) if len(sys.argv) > 4 else 2.4

    data = json.loads((OCR / f"p-{pno:03d}.json").read_text(encoding="utf-8"))
    lines = [d for d in data["lines"] if key in d["text"]]
    if not lines:
        print("[miss]", key)
        return
    for d in lines:
        print(f"y={d['y0']}-{d['y1']}  {d['text'][:40]}")
    top = min(d["y0"] for d in lines) - 18 * span
    bot = max(d["y1"] for d in lines) + 18 * span
    top, bot = max(0, int(top)), int(bot)

    im = Image.open(PAGES / f"p-{pno:03d}.png")
    box = im.crop((130, top, 975, bot))
    box = box.resize((int(box.width * scale), int(box.height * scale)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^\w\u4e00-\u9fff]", "", key)[:12]
    dst = OUT / f"f_{pno}_{safe}.png"
    box.save(dst)
    print(dst, box.size)


if __name__ == "__main__":
    main()
