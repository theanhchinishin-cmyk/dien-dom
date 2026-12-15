# Xuất toàn bộ lời thoại / chữ trong game ra file Word để nhóm đọc và chỉnh sửa.
# Chạy: python -I -X utf8 tools/xuat_loi_thoai_word.py   -> LOI_THOAI_DIEN_DOM.docx
# Mỗi dòng có "Mã" cố định (L5.GoiY1, LOI.E4, ...) để sau này đưa bản đã sửa ngược vào game. Không đổi cột Mã.
import json, re, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, 'tools/noidung')
d = json.load(open('Đóm.json', encoding='utf8'))
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
LV = {c['name']: {x['name']: x.get('value') for x in c['children'] if x['type'] != 'structure'} for c in DL['children']}
EV = {x['name']: x for x in d['externalEvents']}

# ---- chuyển biểu thức GDevelop thành chữ có chỗ trống {…} ----
PH = {'NganPinNguoc': '{số ngăn}', 'TenVat': '{tên vật}', 'LinhKien.Ten': '{tên vật}', 'LevelHienTai': '{số màn}',
      '3 - SoPinTrongHop': '{số ngăn còn trống}', 'LanBamF3': '{lần}', 'SoBayF3': '{tổng}', 'SoMuc': '{số mục}', 'ManDangChon': '{số màn}',
      'SoLuongKhay[LoaiKhayDangXet]': '{số lượng}'}


def chu(expr):
    """'"a" + ToString(X) + "b"' -> 'a{X}b'."""
    parts, cur, q, depth = [], '', False, 0
    for ch in expr:
        if ch == '"': q = not q
        if not q and ch == '(': depth += 1
        if not q and ch == ')': depth -= 1
        if ch == '+' and not q and depth == 0: parts.append(cur.strip()); cur = ''
        else: cur += ch
    parts.append(cur.strip())
    out = ''
    for p in parts:
        if p.startswith('"') and p.endswith('"') and len(p) >= 2: out += p[1:-1]
        else:
            m = re.fullmatch(r'ToString\((.*)\)', p)
            e = m.group(1).strip() if m else p
            out += PH.get(e, '{' + e + '}')
    return out


# ---- thu thập ----
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))


def chuoi(ext):
    """Các hành động TextObject::String trong một external event: [(object, văn bản)]."""
    r = []
    for e in duyet(EV[ext]['events']):
        for a in e.get('actions', []):
            if a['type']['value'] == 'TextObject::String': r.append((a['parameters'][0], chu(a['parameters'][2])))
    return r


from loi_bao_loi import BAO_LOI

CODE_MO_TA = {
    'TRONG': 'Bấm KIỂM TRA khi bảng mạch còn trống', 'E1': 'Mạch còn chỗ hở (có ô viền đỏ chỉ chỗ đứt)', 'PIN_NGANG': 'Pin đặt nằm ngang nên hai đầu không chạm dây',
    'E2': 'Dùng vật cách điện (thìa, thước, dây cao su...) để nối mạch', 'E3': 'Có đoạn dây nối tắt qua đèn (chập mạch)', 'E4': 'Đèn LED bị lắp ngược cực',
    'E6': 'Một viên pin trong hộp bị lắp ngược', 'E8': 'Mạch chưa có nguồn điện', 'SW_OFF': 'Công tắc đang mở', 'DIENTHOAI': 'Lắp điện thoại vào chỗ của nguồn điện',
    'THIEU_PIN': 'Hộp pin chưa đủ 3 viên', 'THIEU_CONGTAC': 'Mạch kín nhưng nhiệm vụ cần công tắc mà chưa có', 'PIN_THUA_3': 'Thêm pin thừa vào chỗ đứt (màn có hộp pin)',
    'PIN_THUA_4': 'Thêm pin thừa trên mạch (màn có hộp pin)', 'THUA_NGUON': 'Thêm nguồn thừa khi mạch đã có nguồn', 'E5': 'Ampe kế đặt trên đường vòng bên cạnh đèn',
    'E7': 'Vôn kế đặt trên đường chính (đúng ra phải ở đường vòng, song song với đèn)', 'E9': 'Ampe kế / vôn kế mắc ngược chiều (đầu + sai phía)',
    'CAN_AMPE': 'Mạch kín nhưng nhiệm vụ cần ampe kế mà chưa có', 'CAN_VON': 'Mạch kín nhưng nhiệm vụ cần vôn kế mà chưa nối vào hai đầu đèn',
    'CAN_CONGTAC': 'Mạch kín nhưng nhiệm vụ cần công tắc mà chưa có',
}

# ---- dựng tài liệu ----
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = sec.bottom_margin = Cm(1.8)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
NAVY = RGBColor(0x1F, 0x2A, 0x6B)
for n, sz in (('Heading 1', 18), ('Heading 2', 14), ('Heading 3', 12)):
    s = doc.styles[n]; s.font.name = 'Calibri'; s.font.size = Pt(sz); s.font.bold = True; s.font.color.rgb = NAVY
    s.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri'); s.element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); s.element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')


def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcol); tcPr.append(sh)


def lap_dau(row):
    trPr = row._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)


def khong_cat(row):
    trPr = row._tr.get_or_add_trPr(); c = OxmlElement('w:cantSplit'); c.set(qn('w:val'), 'true'); trPr.append(c)


W = (Cm(2.4), Cm(4.9), Cm(9.9))


def bang(rows, tieude=('Mã', 'Khi nào hiện', 'Lời thoại (sửa ở cột này)')):
    t = doc.add_table(rows=1, cols=3); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    for i, h in enumerate(tieude):
        c = t.rows[0].cells[i]; c.width = W[i]; c.text = ''
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = RGBColor(255, 255, 255); shade(c, '2D3A85')
    lap_dau(t.rows[0])
    for k, (ma, khi, loi) in enumerate(rows):
        row = t.add_row(); khong_cat(row)
        for i, v in enumerate((ma, khi, loi)):
            c = row.cells[i]; c.width = W[i]; c.text = ''
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
            r = p.add_run(v)
            if i == 0: r.font.size = Pt(8.5); r.font.name = 'Consolas'; r.font.color.rgb = RGBColor(0x55, 0x5B, 0x80)
            elif i == 1: r.font.size = Pt(9.5); r.font.color.rgb = RGBColor(0x40, 0x44, 0x60)
            else: r.font.size = Pt(11)
            if i == 2: shade(c, 'FFFBEA' if k % 2 == 0 else 'FFF6D6')
            elif k % 2: shade(c, 'F3F4FA')
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def ghi_chu(text, mau='EEF1FF'):
    t = doc.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.rows[0].cells[0]; c.width = Cm(17.4); shade(c, mau); c.text = ''
    first = True
    for line in text.split('\n'):
        p = c.paragraphs[0] if first else c.add_paragraph(); first = False
        p.paragraph_format.space_after = Pt(2)
        for i, seg in enumerate(line.split('**')):
            r = p.add_run(seg); r.bold = (i % 2 == 1); r.font.size = Pt(10.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# ===== trang đầu =====
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = t.add_run('Lời thoại trong game "Điện Đóm"'); r.bold = True; r.font.size = Pt(26); r.font.color.rgb = NAVY
p = doc.add_paragraph(); r = p.add_run('Toàn bộ chữ người chơi đọc được trong game, để cả nhóm xem và chỉnh sửa. Cập nhật 23/10/2026.'); r.font.size = Pt(11.5); r.font.color.rgb = RGBColor(0x55, 0x5B, 0x80)
ghi_chu('**Cách chỉnh sửa**\n'
        '1. Chỉ sửa chữ ở **cột phải (nền vàng nhạt, "Lời thoại")**. Đừng sửa cột **Mã** (dùng để đưa bản sửa vào game).\n'
        '2. Giữ nguyên các phần trong dấu **{ }** (ví dụ {tên vật}, {số ngăn}). Đó là chỗ game tự điền số / tên, xoá đi thì lời sẽ thiếu. Có thể chuyển chỗ của chúng trong câu.\n'
        '3. Muốn đánh dấu chỗ đã sửa: bôi vàng hoặc bật Review > Theo dõi thay đổi (Track Changes) để dễ nhận biết.\n'
        '4. Xong thì gửi lại file cho người giữ dự án để đưa vào game. Đừng thêm / xoá dòng, đừng gộp hai dòng thành một.\n'
        '5. Mỗi lời Đóm nói hiện trong **bóng thoại rộng khoảng 370 px, tối đa khoảng 4 dòng (≈ 170 ký tự)**. Lời gợi ý còn bị trừ thêm tiền tố "Gợi ý 1: ". Câu dài hơn sẽ tràn khỏi bóng thoại.')
ghi_chu('**Quy ước viết hiện tại:** Đóm xưng "tớ", gọi người chơi là "cậu"; câu ngắn, dùng ví dụ đời thường. Nhân vật "bác Tư / bác trưởng trạm" xuất hiện trong lời mở đầu một số màn.\n'
        '**Chữ in sẵn trong ảnh** (nút CHƠI, KIỂM TRA…, thẻ "…trên bản vẽ", bảng kí hiệu) **không nằm trong bảng dưới**: xem mục 7. Muốn sửa phải vẽ lại ảnh.', 'FFF3E0')

doc.add_heading('Mục lục', level=2)
for m in ('1. Màn Hướng dẫn (lần đầu bấm CHƠI)', '2. Mười lăm màn chơi: tên, nhiệm vụ, lời mở đầu, 3 gợi ý, Sổ tay', '3. Lời báo lỗi khi bấm KIỂM TRA',
          '4. Lời Đóm nói khi chơi (kìm, kéo thả, thắng, bật / tắt)', '5. Tên dụng cụ', '6. Chữ cố định trên màn hình', '7. Chữ in sẵn trong ảnh (không sửa trong Word)'):
    doc.add_paragraph(m, style='List Bullet').paragraph_format.space_after = Pt(0)
doc.add_page_break()

# ===== 1. hướng dẫn =====
doc.add_heading('1. Màn Hướng dẫn', level=1)
doc.add_paragraph('Hiện ra khi người chơi bấm CHƠI lần đầu (và khi bấm nút HƯỚNG DẪN trên bản đồ). Đóm dẫn từng bước; khung vàng nháy chỉ chỗ cần làm.')
hd = [x[1] for x in chuoi('Màn hướng dẫn') if x[0] == 'TxtThoai']
KHI_HD = ['Bước 1: lúc vào, chưa lắp gì', 'Bước 2: sau khi kéo pin vào ô (pin đang nằm ngang)', 'Bước 3: sau khi xoay pin đứng',
          'Bước 4: sau khi gỡ cái thước bằng kìm (công tắc đang mở)', 'Bước 5: sau khi bật công tắc', 'Khi bấm KIỂM TRA đúng (xong hướng dẫn)']
rows = [('HD.Ten', 'Tên màn (tiêu đề bên phải)', LV['L0']['Ten']), ('HD.BaiHoc', 'Dòng "Bài học"', LV['L0']['BaiHoc']), ('HD.NhiemVu', 'Dòng "Nhiệm vụ"', LV['L0']['NhiemVu'])]
rows += [('HD.B%d' % (i + 1), KHI_HD[i], hd[i]) for i in range(6)]
rows += [('HD.GoiY%d' % i, 'Gợi ý lần %d (bấm GỢI Ý)' % i, LV['L0']['GoiY%d' % i]) for i in (1, 2, 3)]
bang(rows)

# ===== 2. các màn =====
doc.add_heading('2. Mười lăm màn chơi', level=1)
doc.add_paragraph('Mỗi màn có: tên, bài học, nhiệm vụ, lời Đóm nói lúc vào màn, 3 gợi ý (bấm GỢI Ý lần 1, 2, 3), và mục Sổ tay hiện khi thắng. Một số màn có thêm lời giải thích kí hiệu hoặc yêu cầu bật / tắt đèn.')
for n in range(1, 16):
    v = LV['L%d' % n]; k = 'L%d' % n
    doc.add_heading('Màn %d. %s' % (n, v['Ten']), level=2)
    rows = [(k + '.Ten', 'Tên màn (tiêu đề bên phải, bản đồ)', v['Ten']), (k + '.BaiHoc', 'Dòng "Bài học:"', v['BaiHoc']), (k + '.NhiemVu', 'Dòng "Nhiệm vụ:"', v['NhiemVu']),
            (k + '.MoDau', 'Đóm nói lúc vào màn', v['MoDau'])]
    for i in (1, 2, 3): rows.append(('%s.GoiY%d' % (k, i), 'Gợi ý lần %d (hiện sau "Gợi ý %d: ")' % (i, i), v['GoiY%d' % i]))
    if v.get('LoiGiaiThichKiHieu'): rows.append((k + '.LoiGiaiThichKiHieu', 'Đóm nói khi vật thật biến thành kí hiệu', v['LoiGiaiThichKiHieu']))
    if v.get('CoYeuCauBatTat') == 1:
        rows += [(k + '.YeuCauTat', 'Đóm nhờ tắt đèn', v['YeuCauTat']), (k + '.YeuCauBat', 'Đóm nhờ bật lại đèn', v['YeuCauBat']), (k + '.YeuCauXong', 'Sau khi tắt rồi bật đúng', v['YeuCauXong'])]
    rows += [(k + '.SoTayTieuDe', 'Sổ tay: tiêu đề mục', v['SoTayTieuDe']), (k + '.SoTayNoiDung', 'Sổ tay: nội dung (hiện khi thắng và trong Sổ tay)', v['SoTayNoiDung'])]
    bang(rows)

# ===== 3. lời báo lỗi =====
doc.add_heading('3. Lời báo lỗi khi bấm KIỂM TRA', level=1)
doc.add_paragraph('Mỗi lời có 3 ý: chuyện gì xảy ra, vì sao, sửa thế nào. Mã lỗi do game tự chọn theo cách người chơi lắp mạch.')
rows = [('LOI.' + c, CODE_MO_TA[c], chu(BAO_LOI[c])) for c in BAO_LOI]
ghi_chu('Lời này xuất hiện cả ở **mọi màn**, không riêng một màn. {tên vật}, {số ngăn}, {số ngăn còn trống} do game điền.', 'FFF3E0')
bang(rows)
KQ_OK = [x[1] for x in chuoi('Đóm thông báo') if x[1].startswith('Đèn sáng rồi')]
bang([('LOI.OK', 'Kiểm tra đúng (đèn sáng) ở các màn thường', KQ_OK[0])])

# ===== 4. thao tác =====
doc.add_heading('4. Lời Đóm nói khi chơi', level=1)
doc.add_paragraph('Hiện trong bóng thoại khi người chơi thao tác với cái kìm, khay dụng cụ, hoặc khi thắng.')
m4 = chuoi('Kìm gỡ vật'); m5 = chuoi('Kéo thả'); m6 = chuoi('Xoay vật')
rows = [('TT.KimChua', 'Bấm vào cái kìm (chưa kéo)', m4[0][1]), ('TT.CoSan', 'Gỡ vào vật có sẵn (ô khoá), bằng kìm, kéo hoặc xoay', m4[1][1]),
        ('TT.DaGo', 'Gỡ được vật bằng kìm', m4[2][1]), ('TT.HetDungCu', 'Kéo dụng cụ đã dùng hết khỏi khay', m5[0][1]), ('TT.HuongDanKeo', 'Bấm vào dụng cụ mà chưa kéo', m5[1][1])]
bang(rows)
doc.add_paragraph('Lưu ý: câu "Phần này có sẵn rồi, không gỡ được." được dùng chung cho 3 chỗ (kìm, kéo, xoay). Sửa ở dòng TT.CoSan là đủ, tôi sẽ cập nhật cho cả ba.')
bang([('TT.Thang', 'Bảng thắng: tiêu đề ({số màn} do game điền)', chu('"Hoàn thành màn " + ToString(LevelHienTai) + "!"')),
      ('TT.SoTay', 'Bảng thắng: dòng giới thiệu Sổ tay', 'Đóm ghi vào sổ tay: {tiêu đề mục} + xuống dòng + {nội dung mục}'),
      ('TT.GoiYTien', 'Tiền tố trước gợi ý (bấm GỢI Ý lần 1, 2, 3)', 'Gợi ý 1: …  /  Gợi ý 2: …  /  Gợi ý 3: …')])

# ===== 5. tên dụng cụ =====
doc.add_heading('5. Tên dụng cụ', level=1)
doc.add_paragraph('Hai bảng: tên dùng trong lời Đóm nói (ví dụ "Đã gỡ Thìa inox về khay."), và nhãn nhỏ ghi dưới ô trong khay (kèm "× số lượng"). Hiện hai bảng đang **không giống nhau** ở vài dụng cụ (ví dụ "Nguồn điện (kí hiệu)" và "Nguồn (kí hiệu)"). Nhóm nên thống nhất.')
TEN = []
for e in duyet(EV['Hình và cạnh nối']['events']):
    cond = [c['parameters'] for c in e.get('conditions', []) if c['type']['value'] == 'StringObjectVariable' and c['parameters'][1] == 'Loai']
    for a in e.get('actions', []):
        if a['type']['value'] == 'SetStringObjectVariable' and a['parameters'][1] == 'Ten' and cond: TEN.append((cond[0][3].strip('"'), a['parameters'][3].strip('"')))
bang([('TEN.' + k, 'Tên trong lời Đóm nói', v) for k, v in TEN], ('Mã', 'Dụng cụ (mã trong game)', 'Tên (sửa ở cột này)'))
khay = [x[1] for x in chuoi('Khay dụng cụ') if x[0] == 'TxtKhay']
KHAY_KEY = ['pin', 'day_thang', 'day_goc', 'congtac', 'dienthoai', 'vat_thia', 'vat_caosu', 'vat_thuoc', 'vat_dinh', 'nguon_kh', 'den', 'den_kh', 'congtac_kh', 'ampe', 'ampe_kh', 'von', 'von_kh']
bang([('KHAY.' + KHAY_KEY[i], 'Nhãn dưới ô khay', khay[i]) for i in range(len(khay))], ('Mã', 'Dụng cụ', 'Nhãn (sửa ở cột này, giữ "×{số lượng}")'))

# ===== 6. chữ cố định =====
doc.add_heading('6. Chữ cố định trên màn hình', level=1)
tc = [x for x in chuoi('Khởi tạo')]
bang([
    ('UI.TenMan', 'Tiêu đề màn chơi', 'Màn {số màn}. {tên màn}'), ('UI.BaiHoc', 'Dòng nhỏ dưới tiêu đề', 'Bài học: {bài học}'), ('UI.NhiemVu', 'Dòng nhiệm vụ', 'Nhiệm vụ: {nhiệm vụ}'),
    ('UI.Kim', 'Nhãn cạnh cái kìm trong khay', 'Kìm (kéo để gỡ)'),
    ('UI.BanDo', 'Tiêu đề bản đồ chọn màn', 'Bản đồ làng'), ('UI.Chang', 'Tên chặng trên bản đồ', 'Chặng {số chặng}'),
    ('UI.TenChang1', 'Tên chặng 1 (bản đồ, Sổ tay)', 'Nguồn điện'), ('UI.TenChang2', 'Tên chặng 2', 'Kí hiệu'), ('UI.TenChang3', 'Tên chặng 3', 'Đồng hồ đo'),
    ('UI.SaoChang', 'Số sao của chặng', '{số sao}/15 sao'), ('UI.ChuaMo', 'Chặng chưa mở', 'Chưa mở'), ('UI.SapCo', 'Chặng 4', 'Sắp có'),
    ('UI.BangChang', 'Bảng thông tin màn (góc dưới phải bản đồ)', 'Màn {số màn} - Chặng {số chặng}: {tên chặng}'),
    ('UI.SoTay', 'Tiêu đề Sổ tay', 'Sổ tay của Đóm'), ('UI.SoTayTab', 'Tab chặng trong Sổ tay', 'Chặng {số chặng}: {tên chặng}'),
    ('UI.SoTayMuc', 'Tên mục trong Sổ tay', '{số mục}. {tiêu đề mục}'), ('UI.SoTayKhoa', 'Mục Sổ tay chưa mở (tên)', '{số mục}. Chưa mở'),
    ('UI.SoTayKhoaND', 'Mục Sổ tay chưa mở (nội dung)', 'Thắng màn {số mục} để mở mục này.'),
    ('UI.SoDo1', 'Số hiện trên ampe kế khi mạch chạy', '0,3 A'), ('UI.SoDo2', 'Số hiện trên vôn kế khi mạch chạy', '4,5 V'),
    ('UI.SoDo3', 'Số hiện trên ampe kế khi công tắc mở', '0 A'), ('UI.SoDo4', 'Số hiện trên vôn kế khi công tắc mở', '0 V'),
])

# ===== 7. chữ trong ảnh =====
doc.add_heading('7. Chữ in sẵn trong ảnh (không sửa trong Word)', level=1)
ghi_chu('Những chữ này **nằm trong ảnh PNG**. Muốn đổi, nhóm cần vẽ lại ảnh (hoặc nhờ AI dựng lại). Ghi ở đây để nhóm biết còn chỗ nào có chữ.', 'FFF3E0')
bang([
    ('IMG.Nut', 'Nút trong menu / màn chơi / bản đồ', 'CHƠI · SỔ TAY · KIỂM TRA · GỢI Ý · LÀM LẠI · CHỌN MÀN · MÀN TIẾP · CHƠI LẠI · VỀ MENU · HIỂU RỒI · KÍ HIỆU · HƯỚNG DẪN'),
    ('IMG.ChuThich', 'Dòng chú thích dưới bảng mạch', 'Có sẵn · Chỗ cần lắp · Ô đã lắp · Chạm vật: xoay | Công tắc: chạm để bật/tắt, chuột phải để xoay'),
    ('IMG.TheNguon', 'Thẻ "Nguồn điện trên bản vẽ"', 'Vật thật / Kí hiệu. Hai vạch song song: vạch dài là cực +, vạch ngắn là cực −.'),
    ('IMG.TheDen', 'Thẻ "Bóng đèn trên bản vẽ"', 'Vòng tròn có dấu chéo bên trong.'),
    ('IMG.TheCongTac', 'Thẻ "Công tắc trên bản vẽ"', 'Thanh gạch hở ra: công tắc mở, đèn tắt. Thanh nằm sát: công tắc đóng, đèn sáng.'),
    ('IMG.TheAmpe', 'Thẻ "Ampe kế trên bản vẽ"', 'Vòng tròn có chữ A. Mắc nối tiếp trên đường dây chính.'),
    ('IMG.TheVon', 'Thẻ "Vôn kế trên bản vẽ"', 'Vòng tròn có chữ V. Mắc song song với bóng đèn.'),
    ('IMG.BangKiHieu', 'Bảng "Các kí hiệu đã học"', 'Nguồn điện · Bóng đèn · Công tắc · Ampe kế · Vôn kế (mỗi tên một dòng, kèm hình thật → kí hiệu)'),
    ('IMG.Logo', 'Logo trên menu', 'Logo "Điện Đóm" của nhóm'),
], ('Mã', 'Ở đâu', 'Chữ trong ảnh'))
doc.core_properties.title = 'Lời thoại game Điện Đóm'
doc.save('LOI_THOAI_DIEN_DOM.docx')
n = sum(len(t.rows) - 1 for t in doc.tables if len(t.columns) == 3)
print('xong, số dòng lời thoại:', n)
