# Điền "Worksheet 4 - 21.11.docx" của nhóm (giữ nguyên định dạng, bố cục của form; chỉ thay dòng chấm bằng nội dung và chèn ảnh).
# Ảnh Scene game: ảnh chụp lúc vào màn (bot, bản game mới nhất), đặt nổi đúng trong khung chữ nhật có sẵn của form.
# Level 16-20 để trống. Khung "Ảnh Storyboard" để trống (chưa có storyboard).
# Kết quả: "Worksheet 4 - 21.11 (đã điền).docx" (file gốc của nhóm giữ nguyên).
# Chạy: python -I -X utf8 tools/dien_worksheet4.py
import re
from docx import Document
from docx.oxml import parse_xml

GOC = 'Worksheet 4 - 21.11.docx'
RA = 'Worksheet 4 - 21.11 (đã điền).docx'
d = Document(GOC)
P = d.paragraphs

def dien(p, chu):
    """Thay chữ của một dòng chấm, giữ định dạng run đầu tiên."""
    rs = p.runs
    rs[0].text = chu
    for r in rs[1:]: r.text = ''
def them(p, chu):
    """Viết tiếp sau dấu hai chấm của dòng (b., c.), giữ định dạng run cuối, bỏ in đậm."""
    r = p.add_run(' ' + chu)
    src = p.runs[-2]._r.rPr if len(p.runs) > 1 else None
    if src is not None:
        r._r.insert(0, parse_xml(src.xml))
    r.bold = False
def cham(p): return bool(re.fullmatch(r'\s*[….]{10,}\s*', p.text))

# ---------- A. Tổng quan ----------
# Mỗi dòng chấm của form = 1 dòng in (khoảng 100 kí tự): viết vừa 1 dòng để mỗi level vẫn nằm gọn 1 trang như mẫu.
TONG_QUAN = [
    'Đóm nhờ người chơi sửa điện cho các nhà trong làng: kéo linh kiện vào bảng, xoay, gỡ, bấm KIỂM TRA.',
    '3 chặng: mạch kín, nguồn (màn 1-5); công tắc, LED, điốt (6-10); kí hiệu, sơ đồ mạch điện (11-15).',
    'Level 16-20 dự kiến: lắp theo sơ đồ kí hiệu, mạch nhiều nhánh, đo bằng ampe kế, vôn kế, ôn tập.',
]
i = next(k for k, p in enumerate(P) if p.text.startswith('(Mô tả cách trò chơi'))
dong = [p for p in P[i + 1:i + 6] if cham(p)]
for p, chu in zip(dong, TONG_QUAN): dien(p, chu)

# ---------- B. 15 level ----------
MAN = {
    1: (['Mạch 3×3, pin và đèn có sẵn, ô giữa là ô cấm. Kéo 4 dây cong, 2 dây thẳng nối thành vòng kín.',
         'Dây thả đúng ô tự xoay đúng hướng, học sinh chỉ cần hiểu: mạch phải là một vòng kín.',
         'Bấm KIỂM TRA: kín thì đèn sáng; còn hở thì ô hở nháy đỏ, Đóm nhắc. Sổ tay ghi "Mạch kín".'],
        1, 'Chơi được trọn màn; lời thoại là bản tạm, chờ nhóm duyệt.'),
    2: (['Bắt đầu tự xoay: dây cong ở góc dưới phải đặt sẵn nhưng sai hướng, bên trái trống 4 ô.',
         'Lắp dây vào chỗ trống, chạm vào dây để xoay 90 độ cho các đầu dây khớp nhau.',
         'Sổ tay: dây phải xoay đúng hướng thì dòng điện mới truyền được.'],
        2, 'Chơi được trọn màn; lời thoại bản tạm.'),
    3: (['Mạch chưa có nguồn nên đèn không sáng. Dụng cụ mới: pin (khay có chữ MỚI).',
         'Pin chỉ vừa ô thẳng còn trống ở hàng trên, phải xoay nằm ngang theo đường dây.',
         'Sổ tay: pin là nguồn điện, phải có nguồn thì đèn mới sáng.'],
        2, 'Chơi được trọn màn; lời thoại bản tạm.'),
    4: (['Lần đầu có mảnh lắp sai đặt sẵn: dây thẳng nằm ở góc và một dây thừa giữa mạch.',
         'Dùng kìm kéo tới mảnh sai để tháo về khay, rồi lắp dây cong vào góc và lắp pin.',
         'Sổ tay: chỉ cần một dây chưa khớp là mạch hở, đèn không sáng.'],
        3, 'Chơi được trọn màn; lời thoại bản tạm.'),
    5: (['Chốt chặng 1: pin bị đặt nhầm vào góc, thêm một dây thẳng ở góc và một dây cong thừa.',
         'Phải tháo 3 mảnh sai, đặt pin vào đoạn thẳng, nối kín mạch: ôn kéo, xoay, tháo.',
         'Nối tắt không qua đèn thì Đóm báo chập mạch và có vẻ mặt hoảng.'],
        4, 'Chơi được trọn màn; lời thoại bản tạm.'),
    6: (['Mở chặng 2: mạch 5×4 có 2 ô cấm. Dụng cụ mới: công tắc.',
         'Chỉ có sẵn đèn; tự lắp pin, công tắc, 6 dây cong, 1 dây thẳng thành vòng kín.',
         'Công tắc phải bật mới sáng. Sổ tay: bật công tắc thì đèn sáng, tắt thì đèn tắt.'],
        3, 'Chơi được trọn màn; lời thoại bản tạm.'),
    7: (['Dụng cụ mới: đèn LED đặt sẵn, có đầu + và −. Mạch 5×4 có 3 ô cấm.',
         'LED chỉ sáng khi dòng điện đi vào đầu +, nên pin phải lắp đúng chiều theo vòng mạch.',
         'Lắp pin ngược thì Đóm báo "Đèn LED đang ngược chiều".'],
        4, 'Chơi được trọn màn; hình LED của nhóm; lời thoại bản tạm.'),
    8: (['Màn sửa lỗi: 3 lỗi cùng lúc: pin ngược, công tắc đang tắt, góc lắp nhầm dây thẳng.',
         'Phải tìm đủ 3 chỗ sai mới thắng. Khay chỉ có 1 dây cong và 1 dây thẳng làm bẫy.',
         'Ôn lại công tắc và chiều dòng điện của chặng 2.'],
        5, 'Chơi được trọn màn; chưa có đồng hồ đếm giờ (nhóm đã bỏ); lời thoại bản tạm.'),
    9: (['Dụng cụ mới: điốt. Mạch 5×4, dãy 3 ô cấm sát mép dưới; lắp gần như cả mạch.',
         'Điốt chỉ cho dòng điện vào ở đầu trơn, ra ở đầu có vạch. Lắp ngược thì Đóm báo.',
         'Sổ tay: điốt cho dòng điện đi qua theo một chiều.'],
        4, 'Chơi được trọn màn; lời thoại bản tạm.'),
    10: (['Chốt chặng 2: 2 điốt, một điốt ngược, một góc lắp nhầm dây thẳng, khay có dây thừa.',
          'Có hai cách nối đúng (vòng 9 dây và vòng 11 dây), cả hai đều làm đèn sáng.',
          'Sổ tay: dòng điện đi từ cực + qua mạch về cực −, điốt phải xoay theo chiều đó.'],
         6, 'Chơi được trọn màn; lời thoại bản tạm.'),
    11: (['Mở chặng 3: thả pin xuống bảng thì pin biến thành kí hiệu nguồn và hiện thẻ giải thích.',
          'Lắp pin, công tắc, điốt và dây, sửa một góc lắp nhầm dây thẳng.',
          'Sổ tay: trên sơ đồ, nguồn điện là hai vạch, vạch dài là cực +, vạch ngắn là cực −.'],
         5, 'Chơi được trọn màn; lời thoại bản tạm.'),
    12: (['Lắp theo sơ đồ kí hiệu luôn hiện bên phải. Công tắc đặt sẵn tự đổi thành kí hiệu.',
          'Nguồn, công tắc, điốt phải đúng chỗ như sơ đồ; sai chỗ thì Đóm nhắc, ô sai nháy đỏ.',
          'Sổ tay: kí hiệu công tắc có đoạn gập lên là đang mở, nằm thẳng là đóng.'],
         6, 'Chơi được trọn màn; khung sơ đồ, nút SƠ ĐỒ của nhóm; lời thoại bản tạm.'),
    13: (['Mạch 5×5. Sơ đồ hiện 3 giây rồi ẩn, bấm nút SƠ ĐỒ để xem lại được 1 lần.',
          'Điốt đặt sẵn đổi thành kí hiệu. Có 3 lỗi: điốt ngược, dây thừa, góc lắp nhầm.',
          'Học sinh phải nhớ sơ đồ và đọc được chiều của kí hiệu điốt.'],
         7, 'Chơi được trọn màn; kí hiệu điốt vẽ theo hình tham khảo của nhóm; lời thoại bản tạm.'),
    14: (['Sơ đồ nhòe 2 ô (nguồn, LED); suy ra từ hai điốt chỉ xuống: dòng điện chạy theo chiều kim đồng hồ.',
          'Đèn LED đổi thành kí hiệu LED (như điốt, thêm hai mũi tên). Mạch còn 4 lỗi cần sửa.',
          'Sổ tay: kí hiệu đèn LED và cách suy ra chiều dòng điện từ kí hiệu.'],
         8, 'Chơi được trọn màn; kí hiệu LED vẽ theo hình tham khảo của nhóm; lời thoại bản tạm.'),
    15: (['Màn tổng hợp: không sơ đồ, không gợi ý. Mạch 5×5 toàn kí hiệu có 5 lỗi cần sửa.',
          'Lỗi: điốt ngược, nguồn ngược, công tắc mở, góc lắp nhầm dây thẳng, một dây thừa.',
          'Khay có mảnh thừa; dùng nhầm thì vòng không kín. Ôn toàn bộ 3 chặng.'],
         9, 'Chơi được trọn màn; lời thoại bản tạm.'),
}
HOAN_THIEN = 90

def anh(p, f, trai_pt, rong_pt, cao_khung_pt, id_):
    """Chèn ảnh nổi (đặt lên trên khung chữ nhật có sẵn), giữ tỉ lệ 16:9, căn giữa theo chiều dọc khung."""
    rid, _ = d.part.get_or_add_image(f)
    E = 12700
    w = rong_pt - 4; h = w * 9 / 16
    x = int((trai_pt + 2) * E); y = int((2.4 + (cao_khung_pt - h) / 2) * E); cx, cy = int(w * E), int(h * E)
    xml = ('<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
           'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
           'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
           'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing>'
           f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{251700000 + id_}" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1">'
           '<wp:simplePos x="0" y="0"/>'
           f'<wp:positionH relativeFrom="column"><wp:posOffset>{x}</wp:posOffset></wp:positionH>'
           f'<wp:positionV relativeFrom="paragraph"><wp:posOffset>{y}</wp:posOffset></wp:positionV>'
           f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
           f'<wp:docPr id="{9000 + id_}" name="Anh scene {id_}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
           '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>'
           f'<pic:nvPicPr><pic:cNvPr id="{9000 + id_}" name="L{id_}.jpg"/><pic:cNvPicPr/></pic:nvPicPr>'
           f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
           f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
           '</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>')
    p._p.append(parse_xml(xml))

for n, (mota, kho, ht) in MAN.items():
    h = next(k for k, p in enumerate(P) if p.text.strip() == 'Level %d' % n)
    # khung ảnh: đoạn ngay sau tiêu đề, có 2 hình chữ nhật; khung bên phải (margin-left lớn) là "Ảnh Scene game"
    khung = P[h + 1]
    rects = re.findall(r'margin-left:([\d.]+)pt;margin-top:[\d.]+pt;width:([\d.]+)pt;height:([\d.]+)pt', khung._p.xml)
    assert len(rects) == 2, (n, rects)
    trai, rong, cao = max((tuple(map(float, r)) for r in rects), key=lambda r: r[0])
    anh(khung, '_x/ws4_anh/L%d.jpg' % n, trai, rong, cao, n)
    a = next(k for k in range(h, h + 20) if P[k].text.strip().startswith('a.'))
    cham_a = [P[k] for k in range(a + 1, a + 6) if cham(P[k])]
    assert len(cham_a) == 4, n
    for p, chu in zip(cham_a, mota + [''] * 4): dien(p, chu) if chu else None
    for p in cham_a[len(mota):]: dien(p, '')
    b = next(k for k in range(a, a + 10) if P[k].text.startswith('b. Mức độ khó'))
    them(P[b], str(kho))
    c = next(k for k in range(b, b + 3) if P[k].text.startswith('c. Tự báo cáo'))
    them(P[c], '%d%%' % HOAN_THIEN)
    cham_c = [P[k] for k in range(c + 1, c + 4) if cham(P[k])]
    dien(cham_c[0], ht)
    dien(cham_c[1], 'Đã chạy thử: đề ban đầu báo lỗi đúng, lắp đúng thì thắng.')

d.save(RA)
print('đã ghi', RA)
