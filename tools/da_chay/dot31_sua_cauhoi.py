# Đợt 31, sửa câu hỏi trắc nghiệm sau khi bot thử (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_sua_cauhoi.py   rồi   python -I -X utf8 tools/ap_loi_thoai.py
# 1. Bấm HIỂU RỒI xong thì bảng thắng hiện ngay trong cùng khung hình, cú bấm ấy bấm luôn nút CHỌN MÀN của bảng thắng
#    (nút nằm đúng chỗ đó). Giờ event "Bấm HIỂU RỒI" đặt sau event hiện bảng thắng: bảng thắng hiện ở khung hình sau.
# 2. Bố cục bảng câu hỏi thoáng hơn: nút HIỂU RỒI không đè viền bảng.
# 3. Nội dung câu hỏi chuyển vào tools/noidung/man_moi.py (TRAC_NGHIEM), áp bằng tools/ap_loi_thoai.py như lời thoại;
#    câu hỏi rút ngắn cho vừa một dòng. Báo lỗi mới và bỏ HUONG_DAN cũng ghi vào tools/excel_15_level.py để chạy lại không mất.
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

TRAC_NGHIEM = '''
# Câu hỏi trắc nghiệm sau lần thắng đầu tiên ở màn có đồ hoặc kiến thức mới (đợt 31). Không tính sao.
# Màn: Hoi = câu hỏi (ngắn, vừa một dòng), LuaChon = 3 lựa chọn A B C, Dung = lựa chọn đúng (0 = A, 1 = B, 2 = C),
# GiaiThich = lời Đóm cho từng lựa chọn (tối đa 2 dòng): câu đúng mở đầu "Đúng rồi", câu sai "Chưa đúng ... cậu chọn lại nhé".
TRAC_NGHIEM = {
    1: dict(Hoi='Khi nào đèn trong mạch sáng?',
            LuaChon=['Khi pin, dây và đèn nối thành một vòng kín', 'Khi chỉ nối dây vào một đầu pin', 'Khi đặt đèn thật gần pin'], Dung=0,
            GiaiThich=['Đúng rồi, dòng điện phải chạy được một vòng từ cực + về cực − của pin',
                       'Chưa đúng, nối một đầu thì dòng điện không có đường quay về pin, cậu chọn lại nhé',
                       'Chưa đúng, gần hay xa không quan trọng, mạch có kín không mới quan trọng, cậu chọn lại nhé']),
    6: dict(Hoi='Công tắc trong mạch dùng để làm gì?',
            LuaChon=['Làm cho pin mạnh hơn', 'Nối hoặc ngắt mạch để bật, tắt đèn', 'Đổi chiều dòng điện'], Dung=1,
            GiaiThich=['Chưa đúng, công tắc không thêm điện cho pin, cậu chọn lại nhé',
                       'Đúng rồi, bật công tắc thì mạch kín, tắt công tắc thì mạch hở nên đèn tắt',
                       'Chưa đúng, công tắc chỉ nối hoặc ngắt mạch, không đổi chiều dòng điện, cậu chọn lại nhé']),
    7: dict(Hoi='Vì sao đèn LED lắp ngược không sáng?',
            LuaChon=['Vì đèn LED lắp ngược bị cháy ngay', 'Vì dây nối với đèn LED quá ngắn', 'Vì dòng điện phải đi vào đầu + của đèn LED'], Dung=2,
            GiaiThich=['Chưa đúng, lắp ngược thì đèn LED chỉ không sáng, xoay lại là sáng, cậu chọn lại nhé',
                       'Chưa đúng, dây dài hay ngắn không làm đèn LED tắt, cậu chọn lại nhé',
                       'Đúng rồi, đèn LED chỉ sáng khi dòng điện đi vào đầu + của nó']),
    9: dict(Hoi='Điốt trong mạch có tác dụng gì?',
            LuaChon=['Làm đèn sáng hơn', 'Chỉ cho dòng điện đi qua theo một chiều', 'Tự bật tắt mạch như công tắc'], Dung=1,
            GiaiThich=['Chưa đúng, điốt không làm đèn sáng hơn, cậu chọn lại nhé',
                       'Đúng rồi, điốt lắp ngược thì chặn dòng điện nên đèn không sáng',
                       'Chưa đúng, điốt không bật tắt được, nó chỉ cho dòng điện đi một chiều, cậu chọn lại nhé']),
    10: dict(Hoi='Dòng điện trong mạch đi theo chiều nào?',
             LuaChon=['Từ cực + của pin, qua mạch, về cực −', 'Từ cực − của pin, qua mạch, về cực +', 'Đi theo chiều nào cũng được'], Dung=0,
             GiaiThich=['Đúng rồi, vì thế điốt và đèn LED phải lắp xuôi theo chiều đó',
                        'Chưa đúng, dòng điện ra từ cực + của pin, cậu chọn lại nhé',
                        'Chưa đúng, nếu chiều nào cũng được thì điốt đã không chặn dòng điện, cậu chọn lại nhé']),
    11: dict(Hoi='Trong kí hiệu nguồn điện, vạch dài là gì?',
             LuaChon=['Cực −', 'Dây nối', 'Cực +'], Dung=2,
             GiaiThich=['Chưa đúng, vạch ngắn mới là cực −, cậu chọn lại nhé',
                        'Chưa đúng, hai vạch là hai cực của nguồn điện, cậu chọn lại nhé',
                        'Đúng rồi, vạch dài là cực +, vạch ngắn là cực −']),
    12: dict(Hoi='Kí hiệu công tắc gập lên nghĩa là gì?',
             LuaChon=['Công tắc đang đóng, đèn sáng', 'Công tắc đang mở, mạch hở', 'Công tắc bị hỏng'], Dung=1,
             GiaiThich=['Chưa đúng, nằm thẳng mới là đóng, cậu chọn lại nhé',
                        'Đúng rồi, gập lên là mở nên dòng điện không đi qua được',
                        'Chưa đúng, gập lên chỉ là công tắc đang mở, cậu chọn lại nhé']),
    13: dict(Hoi='Trong kí hiệu điốt, mũi tam giác chỉ gì?',
             LuaChon=['Chiều dòng điện đi qua được', 'Chỗ nối với pin', 'Hướng ánh sáng phát ra'], Dung=0,
             GiaiThich=['Đúng rồi, dòng điện đi xuôi theo mũi tam giác, đi ngược thì bị chặn',
                        'Chưa đúng, điốt nối ở đâu trong mạch cũng được, mũi tam giác chỉ chiều dòng điện, cậu chọn lại nhé',
                        'Chưa đúng, hai mũi tên nhỏ của đèn LED mới chỉ ánh sáng, cậu chọn lại nhé']),
    14: dict(Hoi='Kí hiệu đèn LED khác điốt ở chỗ nào?',
             LuaChon=['Tam giác quay ngược lại', 'Không có vạch', 'Có thêm hai mũi tên nhỏ chỉ ra ngoài'], Dung=2,
             GiaiThich=['Chưa đúng, tam giác vẫn chỉ chiều dòng điện như điốt, cậu chọn lại nhé',
                        'Chưa đúng, đèn LED vẫn có vạch như điốt, cậu chọn lại nhé',
                        'Đúng rồi, hai mũi tên nhỏ là ánh sáng đèn LED phát ra']),
}
'''

# ---------------------------------------------------------------- nội dung: man_moi.py và excel_15_level.py (nơi viết ra man_moi.py)
mm = open('tools/noidung/man_moi.py', encoding='utf8').read()
assert 'TRAC_NGHIEM' not in mm, 'script này đã chạy rồi'
a = mm.index('BAO_LOI = {'); BAO_LOI_MOI = mm[a:mm.index('}\n', a) + 2]
HD = '# Lời Đóm ở màn hướng dẫn'


def bo_huong_dan(s):
    a = s.index(HD); b = s.index(']\n', a) + 3
    return s[:a] + s[b:]


mm = bo_huong_dan(mm).rstrip('\n') + '\n' + TRAC_NGHIEM
open('tools/noidung/man_moi.py', 'w', encoding='utf8').write(mm)
ex = open('tools/excel_15_level.py', encoding='utf8').read()
a = ex.index('BAO_LOI = {'); b = ex.index('}\n', a) + 2
ex = ex[:a] + BAO_LOI_MOI + ex[b:]
ex = bo_huong_dan(ex)
ex = ex.replace("# Phần sau MAN (báo lỗi, Sổ tay, hướng dẫn, câu chung)", "# Phần sau MAN (báo lỗi, Sổ tay, câu chung, câu hỏi trắc nghiệm)")
i = ex.index("}\n'''\n\nwith open(OUT")
ex = ex[:i + 2] + TRAC_NGHIEM + ex[i + 2:]
open('tools/excel_15_level.py', 'w', encoding='utf8').write(ex)
assert 'HUONG_DAN' not in ex and 'DAY_THUA' not in ex and ex.count('TRAC_NGHIEM = {') == 1

# ---------------------------------------------------------------- game: thứ tự event và bố cục bảng câu hỏi
d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-cauhoi.json')
nhom = ext(d, 'Thắng màn')[0]['events']
bam = tim(nhom, 'IsCursorOnObject(NutDaHieu', 'TracNghiemXong, =, 1')
cm = next(e for e in nhom if e.get('comment', '').startswith('Bấm HIỂU RỒI'))
thang = tim(nhom, 'TrangThaiGame, =, "thang_cho"', 'TracNghiemXong, =, 1)', 'SetStringVariable(TrangThaiGame, =, "thang")')
nhom.remove(cm); nhom.remove(bam)
i = nhom.index(thang)
cm['comment'] = ('Bấm HIỂU RỒI: dọn câu hỏi, quay lại chờ bảng thắng (TrangThaiGame = "thang_cho"). Event này đặt SAU event hiện bảng thắng '
                 'để bảng thắng hiện ở khung hình sau; nếu không, cú bấm này bấm luôn nút CHỌN MÀN nằm đúng chỗ đó trên bảng thắng.')
nhom[i + 1:i + 1] = [cm, bam]
# Bố cục (y): câu hỏi 180, ba lựa chọn 232 / 284 / 336, lời Đóm 392, nút HIỂU RỒI 450
DOI_Y = {('TxtGiaiThich', '426'): '392', ('NutDaHieu', '472'): '450',
         ('NenLuaChon', '262'): '232', ('TxtLuaChon', '262'): '232', ('NenLuaChon', '316'): '284', ('TxtLuaChon', '316'): '284',
         ('NenLuaChon', '370'): '336', ('TxtLuaChon', '370'): '336'}
doi = 0
for e in duyet(nhom):
    for a in e.get('actions', []):
        if a['type']['value'] == 'Create' and (a['parameters'][1], a['parameters'][3]) in DOI_Y:
            a['parameters'][3] = DOI_Y[(a['parameters'][1], a['parameters'][3])]
            doi += 1
assert doi == len(DOI_Y), doi
save(d)
print('xong: HIỂU RỒI đặt sau bảng thắng, bố cục mới; câu hỏi ở man_moi.py TRAC_NGHIEM (chạy tiếp tools/ap_loi_thoai.py)')
