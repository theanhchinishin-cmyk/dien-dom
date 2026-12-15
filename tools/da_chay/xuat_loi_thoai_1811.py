# Xuất lời thoại hiện tại (đã nhập câu nhóm sửa ngày 18/11 + câu viết lại theo giọng nhóm) ra Word: LOI_THOAI_DIEN_DOM_18-11.docx
# Nguồn: tools/noidung/man_moi.py (15 màn, báo lỗi, sổ tay) + câu hướng dẫn trong Đóm.json.
# Mỗi dòng có Mã cố định (L5.MoDau, LOI.E3, SOTAY.pin.MoTa...). Nhóm chỉ ghi vào cột "Nhóm sửa" (để trống = giữ nguyên),
# không đổi cột Mã, để sau này đọc file này đưa bản đã sửa ngược vào game.
# Chạy: python -I -X utf8 tools/xuat_loi_thoai_dot10.py
import json, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI, SO_TAY

d = json.load(open('Đóm.json', encoding='utf8'))
HD = next(x for x in d['externalEvents'] if x['name'] == 'Màn hướng dẫn')
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
cau_hd = [a['parameters'][2].strip('"') for e in duyet(HD['events']) for a in e.get('actions', [])
          if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai']

TEN_LOI = {'TRONG': 'Bấm Kiểm tra khi chưa lắp gì', 'E1': 'Mạch hở (dây đứt, đặt sai chỗ, xoay sai)', 'E3': 'Chập mạch (dòng điện không qua đèn)',
           'DIOT_NGUOC': 'Điốt ngược chiều', 'E8': 'Chưa có nguồn điện', 'SW_OFF': 'Công tắc đang mở', 'THUA_NGUON': 'Thừa pin'}
TRUONG = [('Ten', 'Tên màn (tiêu đề góc trên)'), ('MoDau', 'Đóm nói khi vào màn (nhiệm vụ)'), ('GoiY1', 'Gợi ý 1'), ('GoiY2', 'Gợi ý 2'),
          ('GoiY3', 'Gợi ý 3'), ('GiaiThich', 'Đóm nói khi vật biến thành kí hiệu'), ('YeuCauTat', 'Đóm nhờ tắt đèn'),
          ('YeuCauBat', 'Đóm nhờ bật lại'), ('YeuCauXong', 'Đóm cảm ơn (thắng)'), ('SoTayTieuDe', 'Bảng thắng: tiêu đề "Đóm ghi vào sổ tay"'),
          ('SoTayNoiDung', 'Bảng thắng: nội dung ghi vào sổ tay')]

doc = Document()
st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
doc.add_heading('Lời thoại Điện Đóm: bộ 15 màn mới (bản tạm)', 0)
doc.add_paragraph('Lời trong file này do Claude viết tạm theo file 15_LV_đầu_Game_II. Nhóm đọc, câu nào muốn đổi thì ghi câu mới vào cột '
                  '"Nhóm sửa" (để trống là giữ nguyên). Đừng đổi cột Mã. Gửi lại file này là đưa vào game được.')
doc.add_paragraph('Lưu ý khi viết: Đóm xưng "tớ", gọi người chơi là "cậu"; câu ngắn; mỗi câu trong khung thoại chỉ khoảng 1 dòng (dưới 65 kí tự), tối đa 2 dòng, không có dấu chấm cuối câu; công tắc thật nói bật/tắt, công tắc trên bản vẽ nói đóng/mở.')

def bang(dong):
    t = doc.add_table(rows=1, cols=4); t.style = 'Table Grid'
    for i, (c, w) in enumerate(zip(('Mã', 'Hiện ở đâu', 'Lời hiện tại', 'Nhóm sửa'), (3.2, 4.0, 7.5, 6.0))):
        t.rows[0].cells[i].text = c; t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    for ma, cho, loi in dong:
        r = t.add_row().cells; r[0].text, r[1].text, r[2].text = ma, cho, loi
        sh = OxmlElement('w:shd'); sh.set(qn('w:fill'), 'FFF8DC'); r[3]._tc.get_or_add_tcPr().append(sh)
    for row in t.rows:
        for i, w in enumerate((3.2, 4.0, 7.5, 6.0)): row.cells[i].width = Cm(w)
        for p in row.cells[0].paragraphs:
            for run in p.runs: run.font.size = Pt(9); run.font.color.rgb = RGBColor(90, 90, 90)

doc.add_heading('1. Màn hướng dẫn (lần đầu bấm Chơi)', 1)
bang([('HD.B%d' % (i + 1), 'Bước %d' % (i + 1) if i < 5 else 'Khi đèn sáng', c) for i, c in enumerate(cau_hd)])

doc.add_heading('2. Mười lăm màn chơi', 1)
for n, m in MAN.items():
    doc.add_heading('Màn %d: %s' % (n, m['Ten']), 2)
    bang([('L%d.%s' % (n, k), ten, m[k]) for k, ten in TRUONG if m.get(k)])

doc.add_heading('3. Đóm báo lỗi khi bấm Kiểm tra', 1)
bang([('LOI.' + k, TEN_LOI.get(k, k), v) for k, v in BAO_LOI.items()])

doc.add_heading('4. Sổ tay của Đóm (5 trang)', 1)
for t in SO_TAY:
    doc.add_heading(t['Ten'], 2)
    dong = [('SOTAY.%s.Ten' % t['Ma'], 'Tên trang', t['Ten']), ('SOTAY.%s.MoTa' % t['Ma'], 'Mô tả dưới hình', t['MoTa'])]
    dong += [('SOTAY.%s.GhiChu%d' % (t['Ma'], m), 'Em đã học (hiện sau khi thắng màn %d)' % m, c) for m, c in t['GhiChu']]
    bang(dong)

doc.save('LOI_THOAI_DIEN_DOM_18-11.docx')
print('đã ghi LOI_THOAI_DIEN_DOM_18-11.docx')
