"""由 work/errata.json 生成根目录 errata.md（唯一底稿）。

用法：.venv/Scripts/python.exe tools/gen_errata.py
改完再跑 tools/sync_errata.py 同步站点页。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "work" / "errata.json"
DST = ROOT / "errata.md"

HEAD = """# 原书疑误记录

本页为整理者所加。表中所列均为**原书排印疑误**，正文一律照原样保留，未按本表改动；「建议写法」仅供读者参考。

"""

TAIL = """
## 处理原则

- 判定依据是整句语义，不是词形，也不是今天的固定搭配。旧书用词从旧、句式偏文，读得通即视为异写，不列入本表。
- 扫描识别的字形错误另有订正表（`work/fixes.json`），逐条比对原书扫描图后改正文，不在本表重复。
- 原书「的／地／得」时有混用，属当年排印习惯，一律照原样保留，不逐条列出。
- 文前署名（封面、扉页、版权页）以原书影像为准，原书前后不一者两存，并在本表说明。
- 标为「存疑」者，整理者亦不能定其正误，仅提示读者留意。
"""


def cell(s: str) -> str:
    return str(s).replace("|", "\\|").strip() or "—"


def table(rows: list[dict]) -> str:
    out = ["| 印刷页码 | 原文 | 说明 | 建议写法 |", "| --- | --- | --- | --- |"]
    for r in rows:
        out.append(
            f"| {r['page']} | {cell(r['text'])} | {cell(r['note'])} | {cell(r['fix'])} |"
        )
    return "\n".join(out)


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))

    def order(r):
        g = 0 if r["group"] == "疑误" else 1
        p = r["page"]
        # 文前（封面、扉页、版权页）无印刷页码，排在最前
        return (1, p, g) if isinstance(p, int) else (0, 0, g)

    data.sort(key=order)

    wrong = [r for r in data if r["group"] == "疑误"]
    vari = [r for r in data if r["group"] != "疑误"]

    parts = [HEAD.rstrip("\n")]
    parts.append(f"## 原书疑误\n\n共 {len(wrong)} 处。\n\n" + table(wrong))
    parts.append(f"\n## 用字差异\n\n共 {len(vari)} 处，可读但与现代规范不同。\n\n" + table(vari))
    parts.append(TAIL)
    DST.write_text("\n\n".join(parts), encoding="utf-8")
    print(DST, f"{len(wrong)}+{len(vari)} 条")


if __name__ == "__main__":
    main()
