# Xuất toàn bộ chữ Đóm nói / chữ kiến thức của bộ 20 màn (19/12) ra một file Word cho nhóm duyệt:
#   tai_lieu/LOI_THOAI_DOM_20-man.docx
# Nguồn: tools/noidung/man_moi.py, tools/noidung/cot_truyen.py và vài câu viết thẳng trong event của Đóm.json.
# Mỗi dòng có Mã cố định. Cột "Claude góp ý" là câu Claude đề xuất (trống = thấy ổn).
# Nhóm ghi câu chốt vào cột "Nhóm sửa" (trống = giữ câu hiện tại), không đổi cột Mã, rồi gửi lại để đưa vào game.
# Không có lời cốt truyện (scene CotTruyen) vì phần đó đã thay bằng video của nhóm.
# Chạy: python -I -X utf8 tools/da_chay/xuat_loi_thoai_20man.py
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI, SO_TAY, CAU_CHUNG
from cot_truyen import TEN_NHA, LOI_DOM

# Câu Claude đề xuất sửa, theo Mã. Lí do ghi sau dấu "||".
GOP_Y = {
    'L6.QuaMan': 'Bật công tắc là mạch kín rồi!||Màn 6 là công tắc thật, nhóm quy ước nói bật/tắt (đóng/mở chỉ dùng cho kí hiệu màn 11-15)',
    'L11.MoDau': 'Thợ điện vẽ pin bằng kí hiệu, thả thử!||Cả game viết "kí hiệu", chỉ câu này viết "ký"',
    'L14.QuaMan': 'Mũi tam giác chỉ chiều dòng điện!||SAI KIẾN THỨC: hai mũi tên nhỏ của LED là ánh sáng phát ra, không chỉ chiều dòng điện',
    'L18.MoDau': 'Nhiều điốt, xem kĩ chiều dòng điện!||Thống nhất cách viết kĩ/kí với cả game (không bắt buộc)',
    'L10.SoTayNoiDung': 'Dòng điện đi ra từ cực + của pin, qua mạch rồi về cực −||Chỗ khác đều viết cực +, cực −; câu này viết cực dương, cực âm',
    'SOTAY.diot.GhiChu10': 'Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −||Câu cũ hơi khó hiểu "xoay theo chiều đó"',
    'LOI.TRONG': 'Bảng còn trống, cậu kéo đồ từ khay lên trước nhé||Rút ngắn (71 → 48 kí tự)',
    'LOI.E1': 'Mạch còn hở ở ô viền đỏ, cậu nối dây cho khớp nhé||Rút ngắn (82 → 50)',
    'LOI.E3': 'Chập mạch rồi, điện chạy về pin mà không qua đèn, cậu nối đèn vào nhé||Rút ngắn (94 → 70), câu dài nhất game',
    'LOI.E4': 'Đèn LED đang ngược chiều nên không sáng, cậu xoay lại nhé||Rút ngắn (88 → 57)',
    'LOI.DIOT_NGUOC': 'Điốt đang ngược chiều nên điện không qua được, cậu xoay lại nhé||Rút ngắn (85 → 63)',
    'LOI.E8': 'Chưa có pin thì đèn không có điện, cậu lắp pin vào trước nhé||Rút ngắn (70 → 59)',
    'LOI.SAI_SO_DO': 'Đèn sáng rồi nhưng chưa giống sơ đồ, cậu lắp lại theo bản vẽ nhé||Rút ngắn (83 → 64)',
    'LOI.DEN_NGOAI': 'Đèn ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé||Rút ngắn (85 → 55)',
    'LOI.CT_NGOAI': 'Công tắc ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé||Rút ngắn (87 → 60)',
    'GOIY.den.Xoay': 'hai đầu đèn phải chạm dây bên cạnh, cậu xoay lại nhé||Đang nói "hai đầu dây" dù món là bóng đèn',
    'GOIY.congtac.Xoay': 'hai đầu công tắc phải chạm dây bên cạnh, cậu xoay lại nhé||Đang nói "hai đầu dây" dù món là công tắc',
}

TEN_LOI = {'TRONG': 'Bấm KIỂM TRA khi bảng trống', 'E1': 'Mạch hở', 'E3': 'Chập mạch', 'E4': 'Đèn LED ngược chiều',
           'DIOT_NGUOC': 'Điốt ngược chiều', 'E8': 'Chưa có pin', 'SW_OFF': 'Công tắc thật chưa bật',
           'THUA_NGUON': 'Thừa pin', 'SAI_SO_DO': 'Màn có sơ đồ: đèn sáng nhưng lắp khác sơ đồ',
           'DEN_NGOAI': 'Đèn nằm ngoài vòng mạch', 'CT_NGOAI': 'Công tắc nằm ngoài vòng mạch', 'DEN_KHAY': 'Còn đèn trong khay chưa lắp'}
# Câu viết thẳng trong event (chỗ <...> là phần game tự điền)
BAO_LOI_THEM = [
    ('LOI.CT_MO', 'Công tắc kí hiệu đang mở (màn 11-15)', 'Công tắc đang mở nên mạch bị ngắt, cậu chạm vào để đóng nhé'),
    ('LOI.PIN_NGUOC', 'Pin ngược làm LED/điốt ngược', 'Pin đang quay ngược nên dòng điện vào ngược <tên món>, cậu xoay pin lại nhé'),
    ('LOI.DAY_NGUOC', 'Đường dây đi sai chiều qua LED/điốt', 'Dòng điện đang vào ngược <tên món> vì đường dây đi sai chiều, cậu nối lại đường dây nhé'),
    ('LOI.CON_KHAY', 'Màn phải dùng hết khay', '<tên món> chưa lắp, màn này phải dùng hết đồ trong khay mới xong nhé'),
    ('LOI.LAI_KIEM_TRA', 'Sửa mạch sau khi đã KIỂM TRA', 'Sửa xong rồi thì cậu bấm KIỂM TRA lại nhé'),
    ('LOI.HET_GIO', 'Hết thanh thời gian', 'Hết giờ rồi, cậu vẫn sửa tiếp được nhé'),
]
TEN_CHUNG = {'KHAY_HET': 'Kéo món đã hết trong khay', 'CHUA_KEO': 'Chạm vào khay mà chưa kéo',
             'CO_SAN': 'Gỡ vật có sẵn', 'CO_SAN_XOAY': 'Xoay vật có sẵn', 'CAM_KIM': 'Cầm kìm lên'}
CHUNG_THEM = [
    ('CHUNG.SO_DO', 'Đặt đồ lên chỗ có sơ đồ', 'Chỗ đó có sơ đồ rồi, cậu đặt ở ô khác nhé'),
    ('CHUNG.DUNG_KIM', 'Kéo vật đã lắp ra khỏi bảng', 'Muốn gỡ thì cậu dùng kìm nhé'),
    ('CHUNG.SANG_O', 'Kéo vật đã lắp', 'Cậu kéo món này sang ô đúng nhé, chưa cần trả về khay'),
    ('CHUNG.VE_KHAY', 'Gỡ bằng kìm xong', '<tên món> về khay rồi'),
    ('CHUNG.GOIY_HOI', 'Bấm GỢI Ý lần đầu', 'Xem gợi ý sẽ mất 1 sao, cậu bấm lần nữa để xem nhé'),
    ('CHUNG.GOIY_HET', 'Bấm GỢI Ý lần thứ hai', 'Cậu dùng gợi ý của màn này rồi, mỗi màn chỉ có một lần'),
    ('CHUNG.GOIY_KHOP', 'Bấm GỢI Ý khi bảng đã đúng', 'Bảng đã khớp rồi, cậu bấm KIỂM TRA nhé'),
    ('CHUNG.TRANG_SO_TAY', 'Bảng thắng, Đóm cầm Sổ tay', 'Tớ vừa nhặt được một trang Sổ tay, cậu chạm vào tớ để xem nhé'),
    ('CHUNG.SO_TAY_TRONG', 'Mở Sổ tay khi chưa thắng màn nào', 'Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé'),
]
TEN_MON = {'day_thang': 'dây thẳng', 'day_goc': 'dây cong', 'pin': 'pin', 'den': 'bóng đèn', 'congtac': 'công tắc',
           'led': 'đèn LED', 'diot': 'điốt'}
GOIY = {  # DungCu.<món>.GoiYCan / GoiYXoay trong Đóm.json (đứng sau "Gợi ý: món ở đây chưa đúng, ")
    'day_thang': ('mạch đi thẳng qua ô này nên cần dây thẳng', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
    'day_goc': ('mạch rẽ hướng ở ô này nên cần dây cong', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
    'pin': ('mạch phải có nguồn điện, ô này cần pin', 'dòng điện ra từ cực +, cậu xoay pin lại cho đúng chiều nhé'),
    'den': ('ô này cần bóng đèn', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
    'congtac': ('ô này cần công tắc để bật, tắt đèn', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
    'led': ('ô này cần đèn LED, dòng điện vào đầu +', 'dòng điện phải vào đầu + của đèn LED, cậu xoay lại nhé'),
    'diot': ('ô này cần điốt để dòng điện đi một chiều', 'điốt đang ngược chiều dòng điện, cậu xoay lại nhé'),
}
GOIY_THEM = [
    ('GOIY.CT_KIHIEU', 'Ô cần công tắc (màn 11-15)', 'Gợi ý: ô này cần công tắc để đóng, mở mạch'),
    ('GOIY.SAI_HUONG', 'Dây sai hướng ở màn không xoay được', 'Gợi ý: dây này sai hướng, cậu gỡ ra lấy dây khác nhé'),
    ('GOIY.CT_TAT', 'Công tắc thật chưa bật', 'Gợi ý: công tắc chưa bật thì mạch còn hở, cậu bấm để bật nhé'),
    ('GOIY.CT_MO', 'Công tắc kí hiệu đang mở', 'Gợi ý: công tắc đang mở thì mạch còn hở, cậu bấm để đóng nhé'),
    ('GOIY.NGOAI', 'Món nằm ngoài vòng mạch', 'Gợi ý: món này nằm ngoài vòng mạch, cậu dùng kìm gỡ ra nhé'),
]
COT = ('Mã', 'Hiện ở đâu', 'Lời hiện tại', 'Claude góp ý', 'Nhóm sửa')
RONG = (2.6, 3.6, 6.4, 7.0, 6.4)

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
for k in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, k, Cm(1.5))
st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10)

def to_mau(o, mau):
    sh = OxmlElement('w:shd'); sh.set(qn('w:fill'), mau); o._tc.get_or_add_tcPr().append(sh)

def bang(dong):
    t = doc.add_table(rows=1, cols=5); t.style = 'Table Grid'
    for i, c in enumerate(COT):
        t.rows[0].cells[i].text = c; t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    for ma, cho, loi in dong:
        r = t.add_row().cells
        r[0].text, r[1].text, r[2].text = ma, cho, loi
        if ma in GOP_Y:
            moi, li_do = GOP_Y[ma].split('||')
            r[3].text = moi
            p = r[3].add_paragraph(); run = p.add_run('Lí do: ' + li_do)
            run.italic = True; run.font.size = Pt(8.5); run.font.color.rgb = RGBColor(120, 80, 0)
            to_mau(r[3], 'FDE9D9' if 'SAI KIẾN THỨC' in li_do else 'EAF1DD')
        to_mau(r[4], 'FFF8DC')
    for row in t.rows:
        for i, w in enumerate(RONG): row.cells[i].width = Cm(w)
        for p in row.cells[0].paragraphs:
            for run in p.runs: run.font.size = Pt(8); run.font.color.rgb = RGBColor(90, 90, 90)

doc.add_heading('Lời thoại và Sổ tay của Đóm: 20 màn (bản đang chạy trong game, 19/12)', 0)
doc.add_paragraph('File gồm mọi câu Đóm nói khi chơi và mọi chữ kiến thức (bảng thắng, Sổ tay). Không có lời cốt truyện vì phần đó đã là video của nhóm.')
doc.add_paragraph('Cách dùng: đọc cột "Lời hiện tại" và "Claude góp ý". Đồng ý góp ý thì chép nó (hoặc câu của nhóm) vào cột "Nhóm sửa". '
                  'Để trống "Nhóm sửa" là giữ nguyên câu hiện tại. Đừng đổi cột Mã. Gửi lại file này là đưa vào game được.')
doc.add_paragraph('Ô góp ý màu đỏ là câu sai kiến thức, nên sửa. Ô màu xanh là góp ý cho gọn hoặc cho thống nhất, nhóm tự quyết. '
                  'Chỗ <...> là phần game tự điền (ví dụ <tên món> = đèn LED, điốt).')
doc.add_paragraph('Quy ước nhóm đã chốt: Đóm xưng "tớ", gọi "cậu"; câu ngắn, khoảng một dòng (dưới 65 kí tự), tối đa 2 dòng; '
                  'không có dấu chấm cuối câu; công tắc thật nói bật/tắt, công tắc vẽ bằng kí hiệu (màn 11-15) nói đóng/mở. '
                  'Câu vào màn / qua màn lấy từ PDF cốt truyện của nhóm nên giữ dấu "!" như bản gốc.')

doc.add_heading('1. Tên màn và câu Đóm nói khi vào / qua màn', 1)
for n in range(1, 21):
    doc.add_heading('Màn %d: %s' % (n, TEN_NHA[n]), 2)
    m = MAN[n]
    dong = [('L%d.Ten' % n, 'Tên màn (tên nhà trên bản đồ)', TEN_NHA[n]),
            ('L%d.MoDau' % n, 'Đóm nói khi vào màn', LOI_DOM[n][0]),
            ('L%d.QuaMan' % n, 'Đóm nói khi qua màn', LOI_DOM[n][1])]
    if m.get('KhongXoay'): dong.append(('L%d.KhongXoay' % n, 'Bấm xoay ở màn không xoay', m['KhongXoay']))
    if m.get('GiaiThich'): dong.append(('L%d.GiaiThich' % n, 'Khi vật biến thành kí hiệu', m['GiaiThich']))
    bang(dong)

doc.add_heading('2. Đóm báo lỗi khi bấm KIỂM TRA', 1)
bang([('LOI.' + k, TEN_LOI.get(k, k), v) for k, v in BAO_LOI.items()] + BAO_LOI_THEM)

doc.add_heading('3. Gợi ý (bấm GỢI Ý)', 1)
doc.add_paragraph('Khi món ở một ô chưa đúng, Đóm nói "Gợi ý: món ở đây chưa đúng, " rồi nối thêm câu dưới đây tùy món cần ở ô đó.')
dong = []
for mon, (can, xoay) in GOIY.items():
    dong.append(('GOIY.%s.Can' % mon, 'Ô cần %s mà đang đặt món khác' % TEN_MON[mon], can))
    dong.append(('GOIY.%s.Xoay' % mon, '%s đặt đúng ô nhưng sai hướng' % TEN_MON[mon].capitalize(), xoay))
bang(dong + GOIY_THEM)

doc.add_heading('4. Câu chung khi chơi', 1)
bang([('CHUNG.' + k, TEN_CHUNG[k], v) for k, v in CAU_CHUNG.items() if k in TEN_CHUNG] + CHUNG_THEM)

doc.add_heading('5. Bảng thắng mỗi màn ("Đã cập nhật Sổ tay: …")', 1)
for n in range(1, 21):
    m = MAN[n]
    doc.add_heading('Màn %d: %s' % (n, TEN_NHA[n]), 2)
    bang([('L%d.SoTayTieuDe' % n, 'Tiêu đề sau "Đã cập nhật Sổ tay:"', m['SoTayTieuDe']),
          ('L%d.SoTayNoiDung' % n, 'Dòng kiến thức bên dưới', m['SoTayNoiDung'])])

doc.add_heading('6. Các trang Sổ tay', 1)
doc.add_paragraph('Trang của món nào chỉ hiện khi người chơi đã có món đó; dòng "Em đã học" hiện thêm sau mỗi màn ghi bên cạnh.')
for t in SO_TAY:
    doc.add_heading(t['Ten'], 2)
    dong = [('SOTAY.%s.Ten' % t['Ma'], 'Tên trang', t['Ten']), ('SOTAY.%s.MoTa' % t['Ma'], 'Mô tả dưới hình', t['MoTa'])]
    dong += [('SOTAY.%s.GhiChu%d' % (t['Ma'], man), 'Em đã học (sau màn %d)' % man, c) for man, c in t['GhiChu']]
    bang(dong)

ra = 'tai_lieu/LOI_THOAI_DOM_20-man.docx'
doc.save(ra)
print('đã ghi', ra, '| số góp ý:', len(GOP_Y))
