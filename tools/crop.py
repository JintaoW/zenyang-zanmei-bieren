"""裁原图并放大，便于逐字核对。
用法：
  python tools/crop.py <印刷页或PDF页标记> <上> <下> [左] [右] [放大倍数] [输出名]
页面标记：p271 表示印刷页 271（自动加偏移）；pdf290 表示 PDF 第 290 页。
"""
import sys
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "work" / "pages"
OUT = ROOT / "work" / "scan"
OFFSET = 19


def main() -> None:
    raw = sys.argv[1]
    if raw.startswith("pdf"):
        pno = int(raw[3:])
    else:
        pno = int(raw.lstrip("p")) + OFFSET
    top, bot = int(sys.argv[2]), int(sys.argv[3])
    left = int(sys.argv[4]) if len(sys.argv) > 4 else 120
    right = int(sys.argv[5]) if len(sys.argv) > 5 else 980
    scale = float(sys.argv[6]) if len(sys.argv) > 6 else 2.0
    name = sys.argv[7] if len(sys.argv) > 7 else f"crop_{pno}_{top}_{bot}"
    src = PAGES / f"p-{pno:03d}.png"
    im = Image.open(src)
    box = im.crop((left, top, right, bot))
    if scale != 1:
        box = box.resize(
            (int(box.width * scale), int(box.height * scale)), Image.LANCZOS
        )
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / f"{name}.png"
    box.save(dst)
    print(dst, box.size)


if __name__ == "__main__":
    main()
