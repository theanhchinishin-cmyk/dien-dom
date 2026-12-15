# Chèn ảnh vào "Worksheet_4_-_21_11.docx" (bản nhóm đã điền chữ): giữ nguyên chữ, định dạng, bố cục; chỉ thêm ảnh vào 2 khung có sẵn của mỗi level.
#  - Khung trái "Ảnh Storyboard" (level 1-20): bảng BAN ĐẦU + ĐÁP ÁN của level đó trong 20-Level-Điện-Đóm.xlsx, Excel xuất ra PDF rồi cắt;
#    xếp BAN ĐẦU ở trên, ĐÁP ÁN ở dưới cho vừa khung (_x/sb/sb<n>.png, tạo bằng _x/sb/xuat.ps1).
#  - Khung phải "Ảnh Scene game" (level 1-15): ảnh chụp lúc vào màn của game hiện tại (_x/ws4_anh/L<n>.jpg). Level 16-20 chưa có màn trong game nên để trống.
# Ra file mới "Worksheet_4_-_21_11 (đã thêm ảnh).docx"; file gốc giữ nguyên. Chạy: python -I -X utf8 tools/chen_anh_worksheet4.py
import re
from docx import Document
from docx.oxml import parse_xml
from PIL import Image

GOC = 'Worksheet_4_-_21_11.docx'
RA = 'Worksheet_4_-_21_11 (đã thêm ảnh).docx'
E = 12700
d = Document(GOC)
P = d.paragraphs

def xep_doc(n):
    """Cắt ảnh bảng của level n làm hai nửa (BAN ĐẦU / ĐÁP ÁN) rồi xếp dọc."""
    im = Image.open('_x/sb/sb%d.png' % n).convert('RGB')
    w, h = im.size
    px = im.load()
    cot_trang = [all(px[x, y] == (255, 255, 255) for y in range(0, h, 3)) for x in range(w)]
    # khoảng trắng dài nhất ở vùng giữa ảnh = chỗ ngăn giữa hai bảng
    best = (0, w // 2); x = int(w * 0.3)
    while x < int(w * 0.7):
        if cot_trang[x]:
            s = x
            while x < int(w * 0.7) and cot_trang[x]: x += 1
            if x - s > best[0]: best = (x - s, (s + x) // 2)
        else: x += 1
    m = best[1]
    a, b = im.crop((0, 0, m, h)), im.crop((m, 0, w, h))
    rong = max(a.width, b.width)
    out = Image.new('RGB', (rong, a.height + b.height + 30), (255, 255, 255))
    out.paste(a, (0, 0)); out.paste(b, (0, a.height + 30))
    f = '_x/sb/sbd%d.png' % n; out.save(f); return f, out.size

def chen(p, f, size, rect, ten, id_):
    trai, rong, cao = rect
    rid, _ = d.part.get_or_add_image(f)
    le = 3.0
    w = rong - 2 * le; h = w * size[1] / size[0]
    if h > cao - 2 * le: h = cao - 2 * le; w = h * size[0] / size[1]
    x = int((trai + (rong - w) / 2) * E); y = int((2.4 + (cao - h) / 2) * E); cx, cy = int(w * E), int(h * E)
    xml = ('<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
           'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
           'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
           'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing>'
           f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{262000000 + id_}" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1">'
           '<wp:simplePos x="0" y="0"/>'
           f'<wp:positionH relativeFrom="column"><wp:posOffset>{x}</wp:posOffset></wp:positionH>'
           f'<wp:positionV relativeFrom="paragraph"><wp:posOffset>{y}</wp:posOffset></wp:positionV>'
           f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
           f'<wp:docPr id="{9000 + id_}" name="{ten}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
           '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>'
           f'<pic:nvPicPr><pic:cNvPr id="{9000 + id_}" name="{ten}"/><pic:cNvPicPr/></pic:nvPicPr>'
           f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
           f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
           '</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>')
    p._p.append(parse_xml(xml))

bao = []
for n in range(1, 21):
    h = next(k for k, p in enumerate(P) if p.text.strip() == 'Level %d' % n)
    khung = next(P[k] for k in range(h + 1, h + 4) if 'v:rect' in P[k]._p.xml)
    rects = sorted((tuple(map(float, r)) for r in re.findall(r'margin-left:([\d.]+)pt;margin-top:[\d.]+pt;width:([\d.]+)pt;height:([\d.]+)pt', khung._p.xml)))
    f, size = xep_doc(n)
    chen(khung, f, size, rects[0], 'Storyboard Level %d' % n, n)
    if n <= 15 and len(rects) > 1:
        im = Image.open('_x/ws4_anh/L%d.jpg' % n); chen(khung, '_x/ws4_anh/L%d.jpg' % n, im.size, rects[1], 'Scene game Level %d' % n, 100 + n)
    bao.append((n, len(rects)))
d.save(RA)
print('đã ghi', RA, bao)
