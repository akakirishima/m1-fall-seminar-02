"""Extract the original report's editable text, tables, pictures and chart data.

Run with the project's bundled Python. No statistical values are estimated.
"""
from pathlib import Path
import csv
import hashlib
import json
import posixpath
import shutil
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r'D:\研究室関係\20261019_研究報告1_松本浩輝.pptx')
ASSETS = ROOT / 'public/images/reused-research-report'
DATA = ROOT / 'data/reused-research-report'
OLD_ASSETS = Path(r'D:\研究M1\後期研究発表1回目\発表資料作成\web_slides\assets')
NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'c': 'http://schemas.openxmlformats.org/drawingml/2006/chart',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
SCALE = 1200 / 9144000


def node(e, p):
    return e.find(p, NS) if e is not None else None


def color(e, default=None):
    if e is None:
        return default
    s = e.find('.//a:srgbClr', NS)
    if s is not None:
        return '#' + s.get('val')
    scheme = e.find('.//a:schemeClr', NS)
    if scheme is not None:
        return {'bg1': '#FFFFFF', 'lt1': '#FFFFFF', 'tx1': '#000000', 'dk1': '#000000',
                'accent1': '#4472C4', 'accent2': '#ED7D31', 'accent6': '#F07800'}.get(scheme.get('val'), default)
    return default


def text_body(body, default_size=30, default_bold=False):
    if body is None:
        return []
    paragraphs = []
    for p in body.findall('a:p', NS):
        pp = node(p, 'a:pPr')
        dp = node(pp, 'a:defRPr')
        end = node(p, 'a:endParaRPr')
        base_size = int(dp.get('sz', '1800')) / 100 * 5 / 3 if dp is not None else default_size
        base_bold = dp.get('b', '0') == '1' if dp is not None else default_bold
        base_color = color(dp, '#151515')
        runs = []
        for r in p:
            kind = r.tag.split('}')[-1]
            if kind == 'br':
                runs.append({'text': '\n'})
                continue
            if kind not in ('r', 'fld'):
                continue
            t = node(r, 'a:t')
            rp = node(r, 'a:rPr')
            if t is None:
                continue
            size = float(rp.get('sz')) / 100 * 5 / 3 if rp is not None and rp.get('sz') else base_size
            runs.append({'text': (t.text or '').replace('。', ''),
                         'size': size,
                         'bold': rp.get('b', '1' if base_bold else '0') == '1' if rp is not None else base_bold,
                         'color': color(rp, base_color)})
        if not runs and end is not None:
            runs = [{'text': ''}]
        paragraphs.append({'align': pp.get('algn', 'l') if pp is not None else 'l',
                           'bullet': node(pp, 'a:buChar').get('char') if node(pp, 'a:buChar') is not None else None,
                           'runs': runs})
    return paragraphs


def paragraphs_text(paras):
    return '\n'.join(''.join(r['text'] for r in p['runs']) for p in paras)


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SOURCE) as z:
        image_members = set()
        relations = {}
        for page in range(4, 8):
            rels = ET.fromstring(z.read(f'ppt/slides/_rels/slide{page}.xml.rels'))
            relations[page] = {r.get('Id'): posixpath.normpath('ppt/slides/' + r.get('Target'))
                               for r in rels if not r.get('TargetMode') == 'External'}
            image_members.update(v for v in relations[page].values() if v.startswith('ppt/media/'))
        target_sizes = {len(z.read(n)) for n in image_members}
        existing = {}
        for folder in [OLD_ASSETS, ROOT / 'public/images']:
            for p in folder.rglob('*'):
                if p.is_file() and p.stat().st_size in target_sizes and ASSETS not in p.parents:
                    existing.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(), p)
        image_map = {}
        image_log = []
        for member in sorted(image_members):
            raw = z.read(member)
            digest = hashlib.sha256(raw).hexdigest()
            original = existing.get(digest)
            dest = ASSETS / Path(member).name
            if original:
                shutil.copy2(original, dest)
            else:
                dest.write_bytes(raw)
            image_map[member] = '/images/reused-research-report/' + dest.name
            image_log.append({'pptx_member': member, 'source_asset': str(original) if original else None,
                              'source_kind': 'existing_asset' if original else 'original_embedded_picture',
                              'web_path': image_map[member], 'sha256': digest})

        slides = {}
        for page in range(4, 8):
            objects = []

            def walk(parent, transform=(SCALE, SCALE, 0, 0)):
                sx, sy, tx, ty = transform
                for e in parent:
                    kind = e.tag.split('}')[-1]
                    xf = node(e, 'p:grpSpPr/a:xfrm') if kind == 'grpSp' else node(e, 'p:spPr/a:xfrm')
                    if xf is None:
                        xf = node(e, 'p:xfrm')
                    if xf is None:
                        continue
                    off, ext = node(xf, 'a:off'), node(xf, 'a:ext')
                    if off is None or ext is None:
                        continue
                    x, y = int(off.get('x')), int(off.get('y'))
                    w, h = int(ext.get('cx')), int(ext.get('cy'))
                    if kind == 'grpSp':
                        co, ce = node(xf, 'a:chOff'), node(xf, 'a:chExt')
                        if co is not None and ce is not None:
                            kx = w / max(1, int(ce.get('cx')))
                            ky = h / max(1, int(ce.get('cy')))
                            walk(e, (sx * kx, sy * ky, tx + sx * (x - int(co.get('x')) * kx),
                                     ty + sy * (y - int(co.get('y')) * ky)))
                        continue
                    item = {'kind': kind, 'x': x * sx + tx, 'y': y * sy + ty,
                            'width': w * sx, 'height': h * sy,
                            'rotation': int(xf.get('rot', '0')) / 60000}
                    if kind == 'pic':
                        blip = node(e, './/a:blip')
                        rid = blip.get('{' + NS['r'] + '}embed') if blip is not None else None
                        if not rid:
                            svg = e.find('.//{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip')
                            rid = svg.get('{' + NS['r'] + '}embed') if svg is not None else None
                        src = image_map.get(relations[page].get(rid))
                        if not src:
                            continue
                        crop = node(e, 'p:blipFill/a:srcRect')
                        item.update(src=src, crop={k: int(crop.get(k, '0')) / 100000 for k in ['l', 't', 'r', 'b']} if crop is not None else {},
                                    flipH=xf.get('flipH') == '1', flipV=xf.get('flipV') == '1')
                        geom = node(e, 'p:spPr/a:prstGeom')
                        item['geometry'] = geom.get('prst') if geom is not None else 'rect'
                    elif kind == 'sp':
                        body = node(e, 'p:txBody')
                        paras = text_body(body)
                        text = paragraphs_text(paras)
                        if item['y'] < 85 or item['y'] > 865:
                            continue
                        if page == 4 and '出生数減少の中で' in text:
                            paras = [{'align': 'ctr', 'runs': [{'text': '低出生体重児の割合は近年約1割', 'size': 40, 'bold': True, 'color': '#0070c0'}]}]
                            item.update(y=742, height=60)
                        if page == 5 and '医療者が新生児一人一人' in text:
                            item.update(y=751, height=60)
                        if page == 4 and text == '出生数と低出生体重児割合':
                            paras[0]['runs'] = [{'text': '低出生体重児数とその割合', 'size': 33.333333, 'bold': True, 'color': '#151515'}]
                        bp = node(body, 'a:bodyPr')
                        sp = node(e, 'p:spPr')
                        geom = node(sp, 'a:prstGeom')
                        item.update(paragraphs=paras, text=text,
                                    anchor=bp.get('anchor', 't') if bp is not None else 't',
                                    insets={k: int(bp.get(k, d)) * SCALE for k, d in [('lIns', '91440'), ('rIns', '91440'), ('tIns', '45720'), ('bIns', '45720')]} if bp is not None else {},
                                    fill=color(node(sp, 'a:solidFill'), 'transparent'),
                                    stroke=color(node(sp, 'a:ln'), 'transparent'),
                                    strokeWidth=int(node(sp, 'a:ln').get('w', '12700')) * SCALE if node(sp, 'a:ln') is not None else 0,
                                    geometry=geom.get('prst') if geom is not None else 'rect')
                        if text.startswith('[1]') or text.startswith('[2]'):
                            item.update(y=813, height=35, anchor='t', insets={'lIns': 0, 'rIns': 0, 'tIns': 0, 'bIns': 0})
                            for p in paras:
                                for r in p['runs']:
                                    r['size'] = 15
                    elif kind == 'graphicFrame':
                        tbl = node(e, './/a:tbl')
                        chart = node(e, './/c:chart')
                        if tbl is not None:
                            item['kind'] = 'table'
                            widths = [int(c.get('w')) * sx for c in tbl.findall('a:tblGrid/a:gridCol', NS)]
                            rows = []
                            for row in tbl.findall('a:tr', NS):
                                cells = []
                                for cell in row.findall('a:tc', NS):
                                    props = node(cell, 'a:tcPr')
                                    cells.append({'paragraphs': text_body(node(cell, 'a:txBody')),
                                                  'fill': color(node(props, 'a:solidFill'), None),
                                                  'anchor': props.get('anchor', 't') if props is not None else 't',
                                                  'rowSpan': int(cell.get('rowSpan', '1')),
                                                  'gridSpan': int(cell.get('gridSpan', '1')),
                                                  'merged': cell.get('hMerge') == '1' or cell.get('vMerge') == '1'})
                                rows.append({'height': int(row.get('h')) * sy, 'cells': cells})
                            item.update(columns=widths, rows=rows)
                        elif chart is not None:
                            item['kind'] = 'chart'
                        else:
                            continue
                    else:
                        continue
                    objects.append(item)

            tree = node(ET.fromstring(z.read(f'ppt/slides/slide{page}.xml')), 'p:cSld/p:spTree')
            walk(tree)
            slides[str(page)] = {'source_page': page, 'title': '研究目的' if page == 7 else '研究背景', 'objects': objects}

        chart = ET.fromstring(z.read('ppt/charts/chart1.xml'))
        series = chart.findall('.//c:ser', NS)
        years = [int(v.text) for v in series[0].findall('c:cat/c:numRef/c:numCache/c:pt/c:v', NS)]
        counts = [int(v.text) for v in series[0].findall('c:val/c:numRef/c:numCache/c:pt/c:v', NS)]
        ratios = [float(v.text) for v in series[1].findall('c:val/c:numRef/c:numCache/c:pt/c:v', NS)]
        rows = [{'year': y, 'low_birth_weight_count': c, 'low_birth_weight_share': r} for y, c, r in zip(years, counts, ratios)]
        (DATA / 'background-slides.json').write_text(json.dumps(slides, ensure_ascii=False, indent=2), encoding='utf-8')
        (DATA / 'low-birth-weight.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
        with (DATA / 'low-birth-weight.csv').open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        provenance = {'source_pptx': str(SOURCE), 'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                      'reused_source_pages': [4, 5, 6, 7], 'images': image_log,
                      'chart_source': 'ppt/charts/chart1.xml numeric cache; external Book2 workbook not embedded',
                      'chart_changes': ['Legend corrected from total births to low birth weight infant count; original counts preserved',
                                        'Count axis starts at zero', 'Takeaway describes recent share rather than a monotonic increase'],
                      'official_crosscheck': 'https://www.mhlw.go.jp/content/10900000/001591353.pdf',
                      'staffing_note': '3 infants per nurse refers to NICU; do not generalize to GCU'}
        (DATA / 'sources.json').write_text(json.dumps(provenance, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps({'slides': list(slides), 'pictures': len(image_log), 'matched_existing_assets': sum(bool(x['source_asset']) for x in image_log), 'chart_rows': len(rows)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
