"""Slidevの編集可能PowerPoint出力で画像になった工程図の記号を、PowerPointの図形へ置き換える

FlowChart.vue は平行四辺形と矢印を、alt が「pptx:」で始まる画像として描く
Slidevの出力ではそれが画像（descr属性に alt が入る）になるため、同じ位置・大きさで
・pptx:parallelogram → 平行四辺形の図形（塗り・線・傾きを指定）
・pptx:arrow → 直線コネクター（終点に三角の矢じり）
へ置き換える。重なり順を保つため、元の画像があった位置へ図形を挿入して画像を削除する

使い方：python native_flow_shapes.py 入力.pptx 出力.pptx [検査結果.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.util import Pt

PREFIX = "pptx:"
PX_TO_PT = 0.75  # 制作座標1200×900pxを25.4×19.05cmへ出力するときの換算


def parse_marker(descr: str) -> tuple[str, dict[str, str]]:
    body = descr[len(PREFIX):]
    kind, *pairs = body.split(";")
    params = dict(p.split("=", 1) for p in pairs if "=" in p)
    return kind, params


def strip_theme_style(shape) -> None:
    # 既定の p:style はテーマの影や線を参照し得るため外し、色と線を直接指定する
    style = shape._element.find(qn("p:style"))
    if style is not None:
        shape._element.remove(style)


def px_width(params: dict[str, str], key: str, default: float) -> Pt:
    return Pt(float(params.get(key, default)) * PX_TO_PT)


def add_parallelogram(slide, pic, params):
    shape = slide.shapes.add_shape(MSO_SHAPE.PARALLELOGRAM, pic.left, pic.top, pic.width, pic.height)
    strip_theme_style(shape)
    # 傾きの量は高さに対する比で受け取り、PowerPointの調整値（短辺に対する比）へ直す
    offset = float(params.get("slant", "0.2")) * pic.height
    shape.adjustments[0] = offset / min(pic.width, pic.height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(params.get("fill", "f2f2f2"))
    shape.line.color.rgb = RGBColor.from_string(params.get("line", "777777"))
    shape.line.width = px_width(params, "lw", 2)
    shape.name = "工程図_入出力"
    shape.text_frame.text = ""
    return shape


def add_arrow(slide, pic, params):
    y = pic.top + pic.height // 2
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, pic.left, y, pic.left + pic.width, y)
    strip_theme_style(conn)
    conn.line.color.rgb = RGBColor.from_string(params.get("color", "555555"))
    conn.line.width = px_width(params, "lw", 3)
    ln = conn.line._get_or_add_ln()
    for old in ln.findall(qn("a:tailEnd")):
        ln.remove(old)
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    conn.name = "工程図_矢印"
    return conn


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    report_path = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    prs = Presentation(str(src))
    report: dict = {"source": str(src), "output": str(dst), "slides": {}, "unknown": []}

    for number, slide in enumerate(prs.slides, start=1):
        replaced = {"parallelogram": 0, "arrow": 0}
        for pic in list(slide.shapes):
            if pic.shape_type is None or not hasattr(pic, "image"):
                continue
            descr = pic._element.find(".//" + qn("p:cNvPr")).get("descr", "")
            if not descr.startswith(PREFIX):
                continue
            kind, params = parse_marker(descr)
            if kind == "parallelogram":
                new = add_parallelogram(slide, pic, params)
            elif kind == "arrow":
                new = add_arrow(slide, pic, params)
            else:
                report["unknown"].append({"slide": number, "descr": descr})
                continue
            # 追加した図形を元の画像の位置へ移し、画像を削除して重なり順を保つ
            new_el = new._element
            new_el.getparent().remove(new_el)
            pic._element.addprevious(new_el)
            pic._element.getparent().remove(pic._element)
            replaced[kind] += 1
        if any(replaced.values()):
            report["slides"][number] = replaced

    remaining = [
        n for n, slide in enumerate(prs.slides, start=1)
        for shp in slide.shapes
        if (el := shp._element.find(".//" + qn("p:cNvPr"))) is not None and el.get("descr", "").startswith(PREFIX)
    ]
    report["remaining_markers"] = remaining
    dst.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(dst))
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if report_path:
        report_path.write_text(text, encoding="utf-8")
    print(text)
    return 0 if not remaining and not report["unknown"] else 1


if __name__ == "__main__":
    sys.exit(main())
