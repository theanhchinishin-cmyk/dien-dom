# Xuất lời TẠM của bộ 15 màn theo file Excel 15-Level-Điện-Đóm (đợt 19) ra 2 file Word cho nhóm sửa:
#   LOI_THOAI_DOM_15-level.docx (Đóm nói khi chơi) và SO_TAY_DOM_15-level.docx (nội dung Sổ tay + dòng kiến thức trên bảng thắng).
# Nguồn: tools/noidung/man_moi.py (15 màn, hướng dẫn, báo lỗi, sổ tay, câu chung).
# Mỗi dòng có Mã cố định (L5.MoDau, LOI.E3, SOTAY.pin.MoTa...). Nhóm chỉ ghi vào cột "Nhóm sửa" (để trống = giữ nguyên),
# không đổi cột Mã, để sau này đọc file này đưa bản đã sửa ngược vào game.
# Chạy: python -I -X utf8 tools/xuat_loi_thoai_15lv.py
import json, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI, SO_TAY, HUONG_DAN, CAU_CHUNG

TEN_LOI = {'TRONG': 'Bấm Kiểm tra khi chưa lắp gì', 'E1': 'Mạch hở (dây đứt, đặt sai chỗ, xoay sai)', 'E3': 'Chập mạch (dòng điện không qua đèn)',
           'DIOT_NGUOC': 'Điốt ngược chiều', 'E8': 'Chưa có nguồn điện', 'SW_OFF': 'Công tắc chưa bật', 'THUA_NGUON': 'Thừa pin',
           'E4': 'Đèn LED ngược chiều', 'DAY_THUA': 'Màn hướng dẫn: còn dây thừa', 'SAI_SO_DO': 'Màn 12: đèn sáng nhưng chưa giống sơ đồ'}
TEN_CHUNG = {'THANG': 'Khi đèn sáng (thắng màn)', 'KHAY_HET': 'Kéo món đã hết trong khay', 'CHUA_KEO': 'Chạm vào khay mà chưa kéo',
             'CO_SAN': 'Gỡ vật có sẵn', 'CAM_KIM': 'Cầm kìm', 'KHONG_GOI_Y': 'Bấm Gợi ý ở màn không có gợi ý (màn 15)'}
TRUONG = [('Ten', 'Tên màn (tiêu đề góc trên)'), ('MoDau', 'Đóm nói khi vào màn (nhiệm vụ)'), ('GoiY1', 'Gợi ý (mỗi màn 1 câu)'),
          ('GiaiThich', 'Đóm nói khi vật biến thành kí hiệu')]
TRUONG_ST = [('SoTayTieuDe', 'Bảng thắng: tiêu đề sau "Đã cập nhật Sổ tay:"'), ('SoTayNoiDung', 'Bảng thắng: dòng kiến thức bên dưới')]
GHI_CHU = 'Đừng đổi cột Mã. Gửi lại file này là đưa vào game được.'

def tao(tieu_de, gioi_thieu, luu_y):
    global doc
    doc = Document()
    st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
    doc.add_heading(tieu_de, 0)
    doc.add_paragraph(gioi_thieu + ' Câu nào muốn đổi thì ghi câu mới vào cột "Nhóm sửa" (để trống là giữ nguyên). ' + GHI_CHU)
    doc.add_paragraph(luu_y)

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

# ---------- File 1: lời thoại Đóm khi chơi ----------
tao('Lời thoại Đóm khi chơi: 15 màn (bản tạm)',
    'Những câu Đóm nói trong khung thoại lúc chơi. Claude viết tạm theo giọng nhóm cho 15 màn trong file 15-Level-Điện-Đóm.',
    'Lưu ý khi viết: Đóm xưng "tớ", gọi người chơi là "cậu"; mỗi câu khoảng 1 dòng (dưới 65 kí tự), tối đa 2 dòng; không có dấu chấm cuối câu; '
    'công tắc thật nói bật/tắt, công tắc trên bản vẽ (màn 11-15) nói đóng/mở.')
doc.add_heading('1. Màn hướng dẫn (lần đầu bấm Chơi)', 1)
bang([('HD.B%d' % (i + 1), ten, c) for i, (ten, c) in enumerate(zip(('Bước 1: kéo pin', 'Bước 2: xoay pin', 'Bước 3: gỡ dây thừa bằng kìm',
                                                                   'Bước 4: bấm Kiểm tra', 'Khi đèn sáng'), HUONG_DAN))])
doc.add_heading('2. Mười lăm màn chơi', 1)
for n, m in MAN.items():
    doc.add_heading('Màn %d: %s' % (n, m['Ten']), 2)
    dong = [('L%d.%s' % (n, k), ten, m[k]) for k, ten in TRUONG if m.get(k)]
    if not m.get('GoiY1'): dong.append(('L%d.GoiY1' % n, 'Gợi ý', '(màn này không có gợi ý)'))
    bang(dong)
doc.add_heading('3. Đóm báo lỗi khi bấm Kiểm tra', 1)
bang([('LOI.' + k, TEN_LOI.get(k, k), v) for k, v in BAO_LOI.items()])
doc.add_heading('4. Câu chung khi chơi', 1)
bang([('CHUNG.' + k, TEN_CHUNG.get(k, k), v) for k, v in CAU_CHUNG.items()])
doc.save('LOI_THOAI_DOM_15-level.docx')

# ---------- File 2: nội dung Sổ tay ----------
tao('Nội dung Sổ tay của Đóm: 15 màn (bản tạm)',
    'Kiến thức ghi vào Sổ tay. Phần 1 là dòng hiện trên bảng thắng mỗi màn ("Đã cập nhật Sổ tay: …"). Phần 2 là 6 trang Sổ tay: '
    'trang của đồ nào chỉ hiện khi người chơi đã nhận đồ đó; dòng "Em đã học" hiện dần khi thắng màn ghi bên cạnh.',
    'Lưu ý khi viết: câu ngắn, rõ kiến thức, đúng sách giáo khoa; không có dấu chấm cuối câu.')
doc.add_heading('1. Bảng thắng mỗi màn', 1)
for n, m in MAN.items():
    doc.add_heading('Màn %d: %s' % (n, m['Ten']), 2)
    bang([('L%d.%s' % (n, k), ten, m[k]) for k, ten in TRUONG_ST])
doc.add_heading('2. Sáu trang Sổ tay', 1)
NHAN = {0: 'có ngay sau màn hướng dẫn'}
for t in SO_TAY:
    doc.add_heading('%s (%s)' % (t['Ten'], NHAN.get(t['MoKhoa'], 'nhận khi thắng màn %d' % t['MoKhoa'])), 2)
    dong = [('SOTAY.%s.Ten' % t['Ma'], 'Tên trang', t['Ten']), ('SOTAY.%s.MoTa' % t['Ma'], 'Mô tả dưới hình', t['MoTa'])]
    dong += [('SOTAY.%s.GhiChu%d' % (t['Ma'], m), 'Em đã học (hiện sau khi thắng màn %d)' % m, c) for m, c in t['GhiChu']]
    bang(dong)
doc.save('SO_TAY_DOM_15-level.docx')
print('đã ghi LOI_THOAI_DOM_15-level.docx và SO_TAY_DOM_15-level.docx')
