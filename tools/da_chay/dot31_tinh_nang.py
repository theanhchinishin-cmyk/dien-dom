# Đợt 31, tính năng mới (đóng GDevelop trước; chạy sau 4 phần dọn code):
#   python -I -X utf8 tools/da_chay/dot31_tinh_nang.py
# 1. Bản đồ chọn màn (ChonLevel) có nút CÀI ĐẶT như Menu.
# 2. Nút SỔ TAY trong màn chơi, cùng hàng Gợi ý, Làm lại: màn tạm dừng, xem Sổ tay xong bấm QUAY LẠI là về đúng màn đó.
# 3. Câu hỏi trắc nghiệm sau lần thắng đầu tiên ở màn có đồ / kiến thức mới (9 màn). Chọn sai: Đóm nói vì sao sai, chọn lại.
#    Chọn đúng: Đóm nói vì sao đúng, bấm HIỂU RỒI thì hiện bảng thắng. Không tính sao.
# 4. Câu báo lỗi nói cả vì sao (câu ở tools/noidung/man_moi.py áp bằng tools/ap_loi_thoai.py; ba câu ghép tên món đặt ở đây).
# 5. Bỏ khoá dữ liệu màn không còn event nào đọc (GoiY1, NhiemVu, BaiHoc, TrangSoTay).
import copy, re, shutil, sys, uuid
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter

d = load()
assert not any(v['name'] == 'TracNghiem' for v in d['variables']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-tinhnang.json')
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
q = lambda s: '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def inst_sao(i, **kw):
    j = copy.deepcopy(i)
    j.update(kw)
    j['persistentUuid'] = str(uuid.uuid4())
    return j


def them_anh(file):
    if not any(r['name'] == file for r in d['resources']['resources']):
        d['resources']['resources'].append({'alwaysLoaded': False, 'file': file, 'kind': 'image', 'metadata': '', 'name': file,
                                            'smoothed': True, 'userAdded': True})


def nhan_ban_obj(l, goc, ten, anh=None, bien=(), co_chu=None, giu_bien=False):
    o = copy.deepcopy(next(o for o in l['objects'] if o['name'] == goc))
    o['name'] = ten
    if not giu_bien:
        o['variables'] = [{'name': n, 'type': 'number', 'value': 0} for n in bien]
        o['behaviors'] = []
        o['effects'] = []
    if anh:
        o['animations'][0]['directions'][0]['sprites'][0]['image'] = anh
    if co_chu:
        o['content']['characterSize'] = co_chu
        o['content']['text'] = ''
    l['objects'].append(o)
    return o


def doi_ten_bien_toan_cuc(cu, moi):
    next(v for v in d['variables'] if v['name'] == cu)['name'] = moi
    mau = re.compile(r'\b%s\b' % cu)
    for _, evs in moi_danh_sach(d):
        for e in duyet(evs):
            for k in ('conditions', 'actions', 'whileConditions'):
                for c in e.get(k, []):
                    for x in [c] + c.get('subInstructions', []):
                        x['parameters'] = [mau.sub(moi, p) for p in x['parameters']]


# ---------------------------------------------------------------- hình nút (ghép từ hình nhóm, chữ font Grian)
def viet_chu(im, chu, co, mau_bong):
    dr = ImageDraw.Draw(im)
    f = ImageFont.truetype('assets/fonts/Font_Grian_sua.otf', co)
    x = (im.width - dr.textlength(chu, font=f)) / 2
    bb = dr.textbbox((0, 0), chu, font=f)
    y = im.height / 2 - (bb[1] + bb[3]) / 2
    bong = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(bong).text((x, y + co // 10), chu, font=f, fill=mau_bong)
    im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(co // 12)))
    dr.text((x, y), chu, font=f, fill=(255, 255, 255, 255))


def xoa_chu(im, cot, x0, x1):
    c = im.crop((cot, 0, cot + 1, im.height))
    im.paste(c.resize((x1 - x0, im.height)), (x0, 0))


# Nút QUAY LẠI của Sổ tay (khi mở từ màn chơi): thân nút Menu của nhóm, xoá hình nhà + chữ, viết chữ mới
K = 4
im = Image.open('assets/nhom_2211/nut_menu.png').convert('RGBA')
im = im.resize((im.width * K, im.height * K), Image.LANCZOS)
xoa_chu(im, (180 - 14) * K, 10 * K, (180 - 12) * K)
viet_chu(im, 'QUAY LẠI', 30 * K, (10, 10, 60, 120))
im.resize((180, 72), Image.LANCZOS).save('assets/nut/d31_nut_quaylai.png')
# Nút SỔ TAY trong màn: tools/da_chay/dot31_nut_sotay.py (thân nút Gợi ý)
import runpy
runpy.run_path('tools/da_chay/dot31_nut_sotay.py')
for f in ('assets/nut/d31_nut_sotay.png', 'assets/nut/d31_nut_quaylai.png'):
    them_anh(f)

# ---------------------------------------------------------------- 1. Cài đặt ở bản đồ chọn màn
M = scene(d, 'Menu')
CL = scene(d, 'ChonLevel')
cd = next(i for i in M['instances'] if i['name'] == 'NutCaiDat')
CL['instances'].append(inst_sao(cd, x=1041, y=35.5, zOrder=10, layer=''))
bam = next(e for e in CL['events'] if e.get('name') == 'Bấm')
for e in bam['events']:
    if 'MouseButtonReleased' in ren(e):
        e['conditions'].append(C('NumberVariable', 'CDMo', '=', '0'))
bam['events'].append(E([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutCaiDat', '', 'yes', ''), C('NumberVariable', 'CDMo', '=', '0')],
                       [A('SetNumberVariable', 'CDMo', '=', '1')]))
for c in duyet(bam['events']):
    if c.get('comment', '').startswith('Bấm nhà đã mở'):
        c['comment'] += ' Nút CÀI ĐẶT mở bảng chỉnh âm lượng; lúc bảng mở (CDMo = 1) thì các nút khác không bấm được.'
CL['events'] += copy.deepcopy(M['events'][-2:])
assert CL['events'][-1].get('target') == 'Cài đặt'

# ---------------------------------------------------------------- 2. Nút SỔ TAY trong màn
doi_ten_bien_toan_cuc('TuBangThang', 'SoTayTuMan')
for l in LEVELS:
    nhan_ban_obj(l, 'NutGoiY', 'NutSoTay', anh='assets/nut/d31_nut_sotay.png', giu_bien=True)
    next(g for g in l['objectsGroups'] if g['name'] == 'NhomNutPhai')['objects'].append({'name': 'NutSoTay'})
    ins_ = {i['name']: i for i in l['instances']}
    assert ins_['NutGoiY']['x'] == 904 and ins_['NutLamLai']['x'] == 1044 and ins_['TxtThoai']['width'] == 700
    l['instances'].append(inst_sao(ins_['NutGoiY'], name='NutSoTay', x=846))
    ins_['NutGoiY']['x'] = 978
    ins_['NutLamLai']['x'] = 1110
    # (bố cục chỉnh lại ở dot31_sua_bo_cuc.py)
NB = ext(d, 'Nút bấm')
lam_lai = tim(NB, 'IsCursorOnObject(NutLamLai')
cha = next(e for e in duyet(NB) if lam_lai in e.get('events', []))
i = cha['events'].index(lam_lai)
mo = copy.deepcopy(lam_lai)
for c in mo['conditions']:
    c['parameters'] = [p.replace('NutLamLai', 'NutSoTay') for p in c['parameters']]
mo['actions'] = [A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1'), A('SetNumberVariable', 'SoTayTuMan', '=', '1'),
                 A('SetNumberVariable', 'TrangSoTayMo', '=', '-1'), A('PushScene', '', '"SoTay"')]
cha['events'][i + 1:i + 1] = [CM('Nút SỔ TAY: màn tạm dừng (đồng hồ ★2 cũng dừng) và mở Sổ tay; trong Sổ tay bấm QUAY LẠI thì về đúng màn này, mạch đang lắp còn nguyên.'), mo]
for c in duyet(NB):
    if c.get('comment', '').startswith('Nút KIỂM TRA, Gợi ý'):
        c['comment'] = 'Nút KIỂM TRA, Gợi ý (mỗi màn 1 lần, dùng thì mất ★3), Làm lại, Sổ tay, Chọn màn.'
ST = scene(d, 'SoTay')
ve = next(o for o in ST['objects'] if o['name'] == 'NutVeMenu')
a2 = copy.deepcopy(ve['animations'][0])
a2['name'] = 'quaylai'
a2['directions'][0]['sprites'][0]['image'] = 'assets/nut/d31_nut_quaylai.png'
ve['animations'].append(a2)
e = tim(ST['events'], 'IsCursorOnObject(NutVeMenu', 'SoTayTuMan, =, 1')
e['actions'] = [A('SetNumberVariable', 'SoTayTuMan', '=', '0'), A('PopScene', '')]
nhac = tim(ST['events'], 'nhac_menu.mp3')
nhac['conditions'].append(C('NumberVariable', 'SoTayTuMan', '=', '0'))
vao = tim(ST['events'], 'SceneJustBegins()', 'Video::Play')
vao['events'].insert(0, E([C('NumberVariable', 'SoTayTuMan', '=', '1')], [A('SetAnimationName', 'NutVeMenu', '"quaylai"')]))
for c in duyet(ST['events']):
    if c.get('comment', '').startswith('Vào Sổ tay từ bảng thắng'):
        c['comment'] = ('Mở Sổ tay từ nút SỔ TAY trong màn chơi (SoTayTuMan = 1): nút đổi thành QUAY LẠI, bấm thì về đúng màn đang chơi '
                        '(màn chỉ tạm dừng nên mạch đang lắp còn nguyên), nhạc của màn vẫn chạy. Mở từ Menu thì nút Menu về Menu.')

# ---------------------------------------------------------------- 3. Câu hỏi trắc nghiệm sau khi thắng
# (màn, câu hỏi, 3 lựa chọn, số thứ tự câu đúng 0..2, 3 lời Đóm giải thích cho từng lựa chọn)
CAU = [
    (1, 'Khi nào đèn trong mạch sáng?',
     ['Khi pin, dây và đèn nối thành một vòng kín', 'Khi chỉ nối dây vào một đầu pin', 'Khi đặt đèn thật gần pin'], 0,
     ['Đúng rồi, dòng điện phải chạy được một vòng từ cực + về cực − của pin',
      'Chưa đúng, nối một đầu thì dòng điện không có đường quay về pin, cậu chọn lại nhé',
      'Chưa đúng, gần hay xa không quan trọng, mạch có kín không mới quan trọng, cậu chọn lại nhé']),
    (6, 'Công tắc trong mạch dùng để làm gì?',
     ['Làm cho pin mạnh hơn', 'Nối hoặc ngắt mạch để bật, tắt đèn', 'Đổi chiều dòng điện'], 1,
     ['Chưa đúng, công tắc không thêm điện cho pin, cậu chọn lại nhé',
      'Đúng rồi, bật công tắc thì mạch kín, tắt công tắc thì mạch hở nên đèn tắt',
      'Chưa đúng, công tắc chỉ nối hoặc ngắt mạch, không đổi chiều dòng điện, cậu chọn lại nhé']),
    (7, 'Vì sao đèn LED lắp ngược thì không sáng?',
     ['Vì đèn LED lắp ngược bị cháy ngay', 'Vì dây nối với đèn LED quá ngắn', 'Vì dòng điện phải đi vào đầu + của đèn LED'], 2,
     ['Chưa đúng, lắp ngược thì đèn LED chỉ không sáng, xoay lại là sáng, cậu chọn lại nhé',
      'Chưa đúng, dây dài hay ngắn không làm đèn LED tắt, cậu chọn lại nhé',
      'Đúng rồi, đèn LED chỉ sáng khi dòng điện đi vào đầu + của nó']),
    (9, 'Điốt trong mạch có tác dụng gì?',
     ['Làm đèn sáng hơn', 'Chỉ cho dòng điện đi qua theo một chiều', 'Tự bật tắt mạch như công tắc'], 1,
     ['Chưa đúng, điốt không làm đèn sáng hơn, cậu chọn lại nhé',
      'Đúng rồi, điốt lắp ngược thì chặn dòng điện nên đèn không sáng',
      'Chưa đúng, điốt không bật tắt được, nó chỉ cho dòng điện đi một chiều, cậu chọn lại nhé']),
    (10, 'Trong mạch, dòng điện đi theo chiều nào?',
     ['Từ cực + của pin, qua mạch, về cực −', 'Từ cực − của pin, qua mạch, về cực +', 'Đi theo chiều nào cũng được'], 0,
     ['Đúng rồi, vì thế điốt và đèn LED phải lắp xuôi theo chiều đó',
      'Chưa đúng, dòng điện ra từ cực + của pin, cậu chọn lại nhé',
      'Chưa đúng, nếu chiều nào cũng được thì điốt đã không chặn dòng điện, cậu chọn lại nhé']),
    (11, 'Kí hiệu nguồn điện có hai vạch, vạch dài là gì?',
     ['Cực −', 'Dây nối', 'Cực +'], 2,
     ['Chưa đúng, vạch ngắn mới là cực −, cậu chọn lại nhé',
      'Chưa đúng, hai vạch là hai cực của nguồn điện, cậu chọn lại nhé',
      'Đúng rồi, vạch dài là cực +, vạch ngắn là cực −']),
    (12, 'Trên bản vẽ, công tắc có chỗ gập lên nghĩa là gì?',
     ['Công tắc đang đóng, đèn sáng', 'Công tắc đang mở, mạch hở', 'Công tắc bị hỏng'], 1,
     ['Chưa đúng, nằm thẳng mới là đóng, cậu chọn lại nhé',
      'Đúng rồi, gập lên là mở nên dòng điện không đi qua được',
      'Chưa đúng, gập lên chỉ là công tắc đang mở, cậu chọn lại nhé']),
    (13, 'Trong kí hiệu điốt, mũi tam giác chỉ gì?',
     ['Chiều dòng điện đi qua được', 'Chỗ nối với pin', 'Hướng ánh sáng phát ra'], 0,
     ['Đúng rồi, dòng điện đi xuôi theo mũi tam giác, đi ngược thì bị chặn',
      'Chưa đúng, điốt nối ở đâu trong mạch cũng được, mũi tam giác chỉ chiều dòng điện, cậu chọn lại nhé',
      'Chưa đúng, hai mũi tên nhỏ của đèn LED mới chỉ ánh sáng, cậu chọn lại nhé']),
    (14, 'Kí hiệu đèn LED khác kí hiệu điốt ở chỗ nào?',
     ['Tam giác quay ngược lại', 'Không có vạch', 'Có thêm hai mũi tên nhỏ chỉ ra ngoài'], 2,
     ['Chưa đúng, tam giác vẫn chỉ chiều dòng điện như điốt, cậu chọn lại nhé',
      'Chưa đúng, đèn LED vẫn có vạch như điốt, cậu chọn lại nhé',
      'Đúng rồi, hai mũi tên nhỏ là ánh sáng đèn LED phát ra']),
]
for m, hoi, lc, dung, gt in CAU:
    assert len(lc) == 3 and len(gt) == 3 and gt[dung].startswith('Đúng rồi') and all(g.startswith('Chưa đúng') for k, g in enumerate(gt) if k != dung)
    assert all(not g.endswith('.') for g in gt + lc + [hoi[:-1]])
arr = lambda ds: {'name': '', 'type': 'array', 'children': [{'name': '', 'type': 'string', 'value': s} for s in ds]}
TN = {'name': 'TracNghiem', 'type': 'structure', 'children': []}
for m, hoi, lc, dung, gt in CAU:
    TN['children'].append({'name': 'L%d' % m, 'type': 'structure', 'children': [
        {'name': 'Hoi', 'type': 'string', 'value': hoi}, dict(arr(lc), name='LuaChon'), {'name': 'Dung', 'type': 'number', 'value': dung},
        dict(arr(gt), name='GiaiThich')]})
d['variables'].append(TN)
for l in LEVELS:
    nhan_ban_obj(l, 'BangThang', 'BangCauHoi')
    nhan_ban_obj(l, 'BangThang', 'NenLuaChon', anh='assets/ui/Khay_nen.png', bien=('So', 'DaChon'))
    nhan_ban_obj(l, 'TxtThang', 'TxtCauHoi', co_chu=26)
    nhan_ban_obj(l, 'TxtSoTay', 'TxtLuaChon', bien=('So',), co_chu=19)
    nhan_ban_obj(l, 'TxtLyDo', 'TxtGiaiThich', co_chu=18)
    for t in ('TracNghiemXong', 'DaTraLoiDung'):
        l['variables'].append({'name': t, 'type': 'number', 'value': 0})

TT = 'StringVariable', 'TrangThaiGame', '='
TN_ = 'TracNghiem[MaMan]'


def tao(obj, x, y, z):
    return [A('Create', '', obj, str(x), str(y), ''), A('SetZOrder', obj, '=', str(z))]


def lua_chon(k):
    y = 262 + 54 * k
    return E([], tao('NenLuaChon', 400, y, 202) + [
        A('ChangeScaleWidth', 'NenLuaChon', '=', '0.4'), A('ChangeScaleHeight', 'NenLuaChon', '=', '0.34'),
        A('SetNumberObjectVariable', 'NenLuaChon', 'So', '=', str(k))] + tao('TxtLuaChon', 410, y, 203) + [
        A('TextObject::SetWrapping', 'TxtLuaChon', 'yes'), A('TextObject::WrappingWidth', 'TxtLuaChon', '=', '460'),
        A('TextObject::String', 'TxtLuaChon', '=', '"%s. " + %s.LuaChon[%d]' % ('ABC'[k], TN_, k)),
        A('SetNumberObjectVariable', 'TxtLuaChon', 'So', '=', str(k)),
        A('SetY', 'TxtLuaChon', '=', 'NenLuaChon.Y() + NenLuaChon.Height() / 2 - TxtLuaChon.Height() / 2')])


h_nut = Image.open('assets/kyhieu/nut_dahieu.png').height
CHON = [C('NumberVariable', 'VuaThaVat', '=', '0'), C(*TT, '"cauhoi"'), C('NumberVariable', 'DaTraLoiDung', '=', '0'),
        C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NenLuaChon', '', 'yes', '')]
CAU_EV = [
    CM('CÂU HỎI TRẮC NGHIỆM sau lần thắng đầu tiên (Sao[MaMan] = 0) của màn có câu hỏi trong biến toàn cục TracNghiem (màn 1, 6, 7, 9 đến 14). '
       'Mỗi câu: Hoi (câu hỏi), LuaChon (3 lựa chọn), Dung (số thứ tự lựa chọn đúng, 0 = A), GiaiThich (lời Đóm cho từng lựa chọn). '
       'Chọn sai: Đóm nói vì sao sai, lựa chọn đó mờ đi, chọn lại. Chọn đúng: Đóm nói vì sao đúng, bấm HIỂU RỒI thì hiện bảng thắng. '
       'Câu hỏi không làm mất sao. TracNghiemXong = 1 khi đã xong (hoặc màn không có câu hỏi) thì bảng thắng mới hiện.'),
    E([C(*TT, '"thang_cho"'), C('NumberVariable', 'TracNghiemXong', '=', '0'),
       HOAC(C('VariableChildExists2', 'TracNghiem', 'MaMan', inv=True), C('NumberVariable', 'Sao[MaMan]', '>', '0'))],
      [A('SetNumberVariable', 'TracNghiemXong', '=', '1')]),
    E([C(*TT, '"thang_cho"'), C('NumberVariable', 'TracNghiemXong', '=', '0'), C('CompareTimer', '', '"thang"', '>', '1.2')],
      [A('SetStringVariable', 'TrangThaiGame', '=', '"cauhoi"'), A('SetNumberVariable', 'DaTraLoiDung', '=', '0')]
      + tao('NenToi', 0, 0, 200) + [A('ChangeScale', 'NenToi', '=', '20')] + tao('BangCauHoi', 360, 160, 201)
      + tao('TxtCauHoi', 380, 180, 202) + [A('TextObject::SetWrapping', 'TxtCauHoi', 'yes'), A('TextObject::WrappingWidth', 'TxtCauHoi', '=', '520'),
                                           A('TextObject::String', 'TxtCauHoi', '=', TN_ + '.Hoi')]
      + tao('TxtGiaiThich', 390, 426, 202) + [A('TextObject::SetWrapping', 'TxtGiaiThich', 'yes'), A('TextObject::WrappingWidth', 'TxtGiaiThich', '=', '500'),
                                              A('TextObject::String', 'TxtGiaiThich', '=', '"Đóm hỏi nhanh một câu, cậu chọn đáp án đúng nhé"')],
      [lua_chon(0), lua_chon(1), lua_chon(2)]),
    CM('Chọn sai: lựa chọn đó mờ đi (DaChon = 1), Đóm nói vì sao sai.'),
    E(CHON + [C('NumberObjectVariable', 'NenLuaChon', 'DaChon', '=', '0'), C('NumberObjectVariable', 'NenLuaChon', 'So', '!=', TN_ + '.Dung')],
      [A('SetNumberObjectVariable', 'NenLuaChon', 'DaChon', '=', '1'), A('Opacity', 'NenLuaChon', '=', '110'),
       A('TextObject::String', 'TxtGiaiThich', '=', TN_ + '.GiaiThich[NenLuaChon.So]'), A('TextObject::ChangeColor', 'TxtGiaiThich', '"255;150;130"'),
       A('PlaySound', '', 'assets/amthanh/sai.mp3', 'no', 'AmLuongHieuUng', '1')],
      [E([C('NumberObjectVariable', 'TxtLuaChon', 'So', '=', 'NenLuaChon.So')], [A('TextObject::ChangeColor', 'TxtLuaChon', '"140;140;165"')])]),
    CM('Chọn đúng: Đóm nói vì sao đúng, hiện nút HIỂU RỒI.'),
    E(CHON + [C('NumberObjectVariable', 'NenLuaChon', 'So', '=', TN_ + '.Dung')],
      [A('SetNumberVariable', 'DaTraLoiDung', '=', '1'), A('TextObject::String', 'TxtGiaiThich', '=', TN_ + '.GiaiThich[NenLuaChon.So]'),
       A('TextObject::ChangeColor', 'TxtGiaiThich', '"160;235;130"'), A('PlaySound', '', 'assets/amthanh/dung.mp3', 'no', 'AmLuongHieuUng', '1')]
      + tao('NutDaHieu', 571, 516 - h_nut, 203),
      [E([C('NumberObjectVariable', 'TxtLuaChon', 'So', '=', 'NenLuaChon.So')], [A('TextObject::ChangeColor', 'TxtLuaChon', '"160;235;130"')])]),
    CM('Bấm HIỂU RỒI: dọn câu hỏi, quay lại chờ bảng thắng (TrangThaiGame = "thang_cho").'),
    E([C('NumberVariable', 'VuaThaVat', '=', '0'), C(*TT, '"cauhoi"'), C('NumberVariable', 'DaTraLoiDung', '=', '1'),
       C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutDaHieu', '', 'yes', '')],
      [A('Delete', o, '') for o in ('NenToi', 'BangCauHoi', 'TxtCauHoi', 'NenLuaChon', 'TxtLuaChon', 'TxtGiaiThich', 'NutDaHieu')]
      + [A('SetNumberVariable', 'TracNghiemXong', '=', '1'), A('SetStringVariable', 'TrangThaiGame', '=', '"thang_cho"'),
         A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1')]),
]
TM = ext(d, 'Thắng màn')
nhom = TM[0]
thang = tim(nhom['events'], 'TrangThaiGame, =, "thang_cho"', 'CompareTimer(, "thang", >, 1.2)')
thang['conditions'].append(C('NumberVariable', 'TracNghiemXong', '=', '1'))
i = nhom['events'].index(thang)
nhom['events'][i:i] = CAU_EV

# ---------------------------------------------------------------- 4. Câu báo lỗi ghép tên món (các câu khác: man_moi.py BAO_LOI)
TB = ext(d, 'Đóm thông báo')
CAU_LOI = {'NGUOC_PIN': '"Pin đang quay ngược nên dòng điện vào ngược " + TenNguoc + ", cậu xoay pin lại nhé"',
           'NGUOC_DAY': '"Dòng điện đang vào ngược " + TenNguoc + " vì đường dây đi sai chiều, cậu nối lại đường dây nhé"',
           'KHAY_CON': '"Khay còn " + TenConLai + " chưa lắp, màn này phải dùng hết đồ trong khay mới xong nhé"'}
for ma, cau in CAU_LOI.items():
    e = tim(TB, 'StringVariable(KetQua, =, "%s")' % ma, 'TextObject::String(TxtThoai')
    a = next(a for a in e['actions'] if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai')
    a['parameters'][2] = cau
e = tim(TB, 'StringVariable(KetQua, =, "SW_OFF")', 'TextObject::String(TxtThoai')
e.setdefault('events', []).insert(0, E([C('NumberVariable', 'LevelHienTai', '>=', '12')],
                                      [A('TextObject::String', 'TxtThoai', '=', '"Công tắc đang mở nên mạch bị ngắt, cậu chạm vào để đóng nhé"')]))

# ---------------------------------------------------------------- 5. khoá dữ liệu màn không còn ai đọc
import json
chu = json.dumps([evs for _, evs in moi_danh_sach(d)], ensure_ascii=False)
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
bo = sorted({c['name'] for st in DL['children'] for c in st['children']
             if not re.search(r'(\.%s\b|\[\\"%s\\"\])' % (c['name'], c['name']), chu)})
assert set(bo) <= {'GoiY1', 'NhiemVu', 'BaiHoc', 'TrangSoTay'}, bo   # TrangSoTay: nút Sổ tay cũ trên bảng thắng đã bỏ
for st in DL['children']:
    st['children'] = [c for c in st['children'] if c['name'] not in bo]

# ---------------------------------------------------------------- bảng biến
CHUNG = ext(d, 'Sự kiện chung các màn')
for c in CHUNG:
    if c.get('comment', '').startswith('BẢNG BIẾN – Biến toàn cục'):
        c['comment'] = c['comment'].replace('• TuBangThang: không còn dùng (đợt sau sẽ dùng lại cho nút Sổ tay trong màn)',
                                            '• SoTayTuMan: 1 = Sổ tay đang mở từ nút SỔ TAY trong màn (nút QUAY LẠI về màn)\n'
                                            '• TracNghiem: câu hỏi trắc nghiệm sau khi thắng, theo màn (TracNghiem.L1 …)')
        assert 'SoTayTuMan' in c['comment']
    if c.get('comment', '').startswith('BẢNG BIẾN – Biến của màn chơi: Đóm'):
        c['comment'] += '\n• TracNghiemXong: 1 = đã xong câu hỏi trắc nghiệm (bảng thắng mới hiện)\n• DaTraLoiDung: 1 = đã chọn đúng câu hỏi trắc nghiệm'
    if c.get('comment', '').startswith('BẢNG BIẾN – Biến của mỗi ô khay'):
        c['comment'] += ('\n\nObject của câu hỏi trắc nghiệm: BangCauHoi (bảng), TxtCauHoi (câu hỏi), NenLuaChon + TxtLuaChon (3 lựa chọn, biến So = 0..2, '
                         'NenLuaChon.DaChon = 1 khi đã chọn sai), TxtGiaiThich (lời Đóm), NutDaHieu (HIỂU RỒI).')
md = open('tai_lieu/BANG_BIEN.md', encoding='utf8').read()
md = md.replace('| TuBangThang | không còn dùng (đợt sau sẽ dùng lại cho nút Sổ tay trong màn) |',
                '| SoTayTuMan | 1 = Sổ tay đang mở từ nút SỔ TAY trong màn (nút QUAY LẠI về màn) |\n| TracNghiem | câu hỏi trắc nghiệm sau khi thắng, theo màn (TracNghiem.L1 …) |')
md = md.replace('| DemO | biến đếm khi vẽ lưới |', '| DemO | biến đếm khi vẽ lưới |\n| TracNghiemXong | 1 = đã xong câu hỏi trắc nghiệm (bảng thắng mới hiện) |\n'
                '| DaTraLoiDung | 1 = đã chọn đúng câu hỏi trắc nghiệm |')
assert md.count('SoTayTuMan') == 1 and md.count('TracNghiemXong') == 1
open('tai_lieu/BANG_BIEN.md', 'w', encoding='utf8').write(md)

save(d)
print('xong: Cài đặt ở bản đồ, nút Sổ tay trong màn, %d câu trắc nghiệm, câu báo lỗi; bỏ khoá dữ liệu %s' % (len(CAU), bo))
