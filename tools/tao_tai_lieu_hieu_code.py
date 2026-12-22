# Tạo tài liệu "Đọc hiểu code Điện Đóm": tai_lieu/HIEU_CODE_DIEN_DOM.html (có phụ lục dịch từng event) và bản in HIEU_CODE_DIEN_DOM.pdf.
# Chữ giảng viết tay ở đây; mọi event trích dẫn, số event, bảng 20 màn, bảng chạy tay đều lấy từ Đóm.json nên không bị lệch với code.
# Chạy lại khi sửa code: python -I -X utf8 tools/tao_tai_lieu_hieu_code.py   (từ thư mục dự án)
import base64, os, subprocess, sys

sys.path.insert(0, 'tools')
from doc_event import *
from man_moi import MAN

OUT = 'tai_lieu/HIEU_CODE_DIEN_DOM.html'
LOAI = {}
for x in d['layouts'] + d['externalEvents']: dem_loai(x['events'], LOAI)
TONG = sum(LOAI[k] for k in ('Standard', 'ForEach', 'Repeat', 'While'))


def gt(v):  # biến của Đóm.json -> giá trị Python
    if 'children' in v: return [gt(c) for c in v['children']] if v.get('type') == 'array' else {c['name']: gt(c) for c in v['children']}
    return v.get('value')


BIEN = {v['name']: gt(v) for v in d['variables']}
DL, DC = BIEN['DuLieuLevel'], BIEN['DungCu']
b64 = lambda f, k: 'data:%s;base64,%s' % (k, base64.b64encode(open(f, 'rb').read()).decode())

# ---------- khối dựng sẵn ----------
IC = {
    'sach': '<path d="M12 7v14M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    'noi': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    'y': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5A5.5 5.5 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5M9 18h6M10 22h4"/>',
    'canh': '<path d="m21.7 18-8-14a2 2 0 0 0-3.5 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.7-3M12 9v4M12 17h.01"/>',
    'hoi': '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
    'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3zM19 10v2a7 7 0 0 1-14 0v-2M12 19v3"/>',
}
icon = lambda k: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % IC[k]
hop = lambda lop, ten, k: lambda s: '<div class="hop %s"><b class="ten">%s%s</b><div>%s</div></div>' % (lop, icon(k), ten, s)
CHUY, VIDU, NOI, TUHOI = hop('chuy', 'Chú ý', 'canh'), hop('vidu', 'Ví dụ', 'y'), hop('thay', 'Nói với thầy', 'mic'), hop('tuhoi', 'Tự hỏi', 'hoi')


def R(ten, so, co=''):  # nhắc tới một event; co = chữ phải có trong event đó (để chắc chắn trích đúng số)
    e = tim(ten, so)
    if co and co not in json.dumps({k: v for k, v in e.items() if k != 'events'}, ensure_ascii=False): raise SystemExit('sai số event: %s %s không có "%s"' % (ten, so, co))
    return '<a class="ref" href="#pl-%s">%s&nbsp;· %s</a>' % (slug(ten), e_(ten.replace('scene ', '')).replace(' ', '&nbsp;') if len(ten) < 26 else e_(ten), so)


def RS(ten, so, co=''): return re.sub(r'>[^<]*</a>', '>%s</a>' % so, R(ten, so, co))  # nhãn ngắn, dùng khi đang nói về đúng trang đó


def EV(ten, so, doc='', co='', chon=None, dkc=None, con=()):  # trích một event thật; doc = câu đọc thành lời; con = các event con muốn hiện
    e = tim(ten, so); R(ten, so, co); l = dau_lap(e)
    t = '<figure class="ev"><figcaption><span class="so">%s</span><span>%s</span>%s</figcaption>%s' % (so, e_(ten.replace('scene ', 'Scene ')), '<em>%s</em>' % l if l else '', hai_cot(e, chon, dkc))
    for c in con:
        s2 = so + '.' + c[0]; e2 = tim(ten, s2); l2 = dau_lap(e2)
        t += '<div class="con"><div class="dau"><span class="so">%s</span>%s</div>%s</div>' % (s2, l2, hai_cot(e2, *(c[1:] or ())))
    return t + ('<p class="doc">%s<span><b>Đọc thành lời:</b> %s</span></p>' % (icon('noi'), doc) if doc else '') + '</figure>'


def BANG(dau, dong, lop=''): return '<div class="cuon"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (lop, ''.join('<th>%s</th>' % x for x in dau), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in r) for r in dong))
def ANH(f, chu, so=(), lop=''):  # hình chụp màn hình; so = các chấm số (x%, y%)
    return '<figure class="anh %s"><div><img src="%s" alt="%s">%s</div><figcaption>%s</figcaption></figure>' % (lop, b64('tai_lieu/hinh_hieu_code/%s.jpg' % f, 'image/jpeg'), e_(re.sub('<.*?>|[*`]', '', chu)), ''.join('<i style="left:%g%%;top:%g%%">%d</i>' % (x, y, n) for n, (x, y) in enumerate(so, 1)), chu)
def BUOC(*b): return '<ol class="buoc">' + ''.join('<li>%s</li>' % x for x in b) + '</ol>'
def TRUOCSAU(r): return BANG(['Biến', 'Trước', 'Sau'], [['`%s`' % a, b, '<b>%s</b>' % c] for a, b, c in r], 'ts')


def md(s):  # `code` và **đậm**
    s = re.sub(r'`([^`]+)`', lambda m: '<code>%s</code>' % e_(m.group(1), quote=False), s)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)


CH = []
def CHUONG(ma_, ten, y, s): CH.append((ma_, ten, y, md(s)))


exec(open('tools/noidung/doc_hieu_code.py', encoding='utf8').read())  # nội dung các chương

# ---------- phụ lục ----------
PL = ''
for n in ['scene Menu', 'scene ChonLevel', 'scene Level1', 'scene SoTay', 'scene CotTruyen', 'Sự kiện chung các màn'] + THU_TU:
    PL += '<details class="trang" id="pl-%s"><summary>%s</summary>%s</details>' % (slug(n), e_(n.replace('scene ', 'Scene ')), ve(trang(n)))
PL = '<p>Toàn bộ event của game, dịch từng dòng. Bấm tên trang để mở. Level2 đến Level20 giống hệt Level1, chỉ khác số màn nên không lặp lại.</p>' + PL

CSS = open('tools/noidung/doc_hieu_code.css', encoding='utf8').read().replace('LEXEND', b64('assets/fonts/Lexend.ttf', 'font/ttf'))
SO_TRANG = {}


def trang_html(in_ra):
    ds = CH + ([] if in_ra else [('phuluc', 'Phụ lục: dịch từng dòng code', 'Tra khi cần, không phải đọc hết.', PL)])
    muc = ''; than = ''
    for i, (m, t, y, s) in enumerate(ds):
        n = str(i) if m != 'phuluc' else 'PL'
        h3 = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', s)
        muc += '<li><a class="c" href="#%s"><b>%s</b><span>%s</span><i>%s</i></a>%s</li>' % (m, n, t, SO_TRANG.get(m, ''), '<ul>%s</ul>' % ''.join('<li><a href="#%s"><span>%s</span><i>%s</i></a></li>' % (a, re.sub('<.*?>', '', b), SO_TRANG.get(a, '')) for a, b in h3) if h3 else '')
        than += '<section id="%s" class="chuong"><header><span class="cs">%s</span><div><h2>%s</h2><p>%s</p></div></header>%s</section>' % (m, n, t, y, s)
    if in_ra: than = re.sub(r'<a class="ref" href="#pl-[^"]*">(.*?)</a>', r'<span class="ref">\1</span>', than).replace('<details', '<div').replace('</details>', '</div>').replace('<summary>', '<b class="sum">').replace('</summary>', '</b>')
    nav = ''.join('<a href="#%s"><b>%s</b>%s</a>' % (m, str(i) if m != 'phuluc' else 'PL', t) for i, (m, t, _, _) in enumerate(ds))
    bia = '''<div class="bia"><img class="nen" src="%s" alt=""><div class="chu"><img class="logo" src="%s" alt="Điện Đóm"><h1>Đọc hiểu code<br>từ con số 0</h1>
<p>Giải thích từng trang event trong GDevelop bằng tiếng Việt thường ngày, có hình, có ví dụ chạy tay từng bước.</p><p class="ng">Theo code ngày 22/12/2026 · 20 màn · %d event</p></div></div>''' % (b64('tai_lieu/hinh_hieu_code/nen.jpg', 'image/jpeg'), b64('tai_lieu/hinh_hieu_code/logo.png', 'image/png'), TONG)
    return '''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Đọc hiểu code Điện Đóm</title><style>%s</style></head><body class="%s">
<a class="bo" href="#c0">Tới nội dung chính</a><nav aria-label="Các chương"><strong>Đọc hiểu code</strong>%s</nav><main>%s<div class="mucluc"><h2>Mục lục</h2><ol>%s</ol></div>%s</main></body></html>''' % (CSS, 'in' if in_ra else 'web', nav, bia, muc, than)


open(OUT, 'w', encoding='utf8').write(trang_html(False))
print('đã ghi', OUT, os.path.getsize(OUT) // 1024, 'KB |', TONG, 'event | dòng chưa dịch:', PL.count('class="la"'))

# ---------- bản in: in 2 lượt, lượt đầu để biết số trang của từng mục ----------
if '--khong-in' not in sys.argv:
    import fitz
    TAM = os.path.join(os.environ['TEMP'], 'hieu_code_in.html'); PDF = 'tai_lieu/HIEU_CODE_DIEN_DOM.pdf'
    for luot in (1, 2):
        open(TAM, 'w', encoding='utf8').write(trang_html(True))
        subprocess.run(['node', 'tools/in_pdf.mjs', TAM, PDF], check=True, timeout=60)
        doc = fitz.open(PDF); ten = doc.resolve_names()
        moi = {k: v['page'] + 1 for k, v in ten.items()}
        if moi == SO_TRANG: break
        SO_TRANG.update(moi)
    print('đã in', PDF, len(doc), 'trang |', os.path.getsize(PDF) // 1024, 'KB | mục có số trang:', len(SO_TRANG))
