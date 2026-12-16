# Đợt 31, dọn code phần 2: gộp event gần giống nhau, thay 2 khối JavaScript bằng event thường (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot31_don_2_gop.py
# Chạy sau dot31_don_1_nhanh_chet.py.
import copy, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
assert any(e['type'].endswith('JsCode') for _, evs in moi_danh_sach(d) for e in duyet(evs)), 'script này đã chạy rồi'
assert not any(x['name'] == 'Kiểm tra mạch - Nhánh đo' for x in d['externalEvents']), 'chạy phần 1 trước'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31-phan2.json')

LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
assert len(LEVELS) == 20


def them_bien(layouts, ten, kieu, gt):
    for l in layouts:
        if not any(v['name'] == ten for v in l['variables']):
            l['variables'].append({'name': ten, 'type': kieu, 'value': gt})


def them_bien_doi_tuong(ten, kieu, gt):
    for l in LEVELS:
        o = next(o for o in l['objects'] if o['name'] == 'LinhKien')
        if not any(v['name'] == ten for v in o['variables']):
            o['variables'].append({'name': ten, 'type': kieu, 'value': gt})


def doi_ten_bien(cu, moi):
    """Đổi tên biến scene trong khai báo 20 màn và trong mọi tham số event."""
    import re
    for l in LEVELS:
        for v in l['variables']:
            if v['name'] == cu:
                v['name'] = moi
    mau = re.compile(r'\b%s\b' % cu)
    for _, evs in moi_danh_sach(d):
        for e in duyet(evs):
            for k in ('conditions', 'actions', 'whileConditions'):
                for c in e.get(k, []):
                    for x in [c] + c.get('subInstructions', []):
                        x['parameters'] = [mau.sub(moi, p) for p in x['parameters']]
            if 'repeatExpression' in e:
                e['repeatExpression'] = mau.sub(moi, e['repeatExpression'])


def dat(bien, gt, kieu='Number'):
    return A('Set%sVariable' % kieu, bien, '=', gt)


def dat_dt(bien, gt, kieu='Number', obj='LinhKien'):
    return A('Set%sObjectVariable' % kieu, obj, bien, '=', gt)


def huong(k, op='='):
    return C('NumberObjectVariable', 'LinhKien', 'Huong', op, str(k))


def canh(*ten):
    return [dat_dt('CanhHo.' + t, '1') for t in ten]


def hinh(expr):
    return A('SetAnimationName', 'LinhKien', expr)


def hoac_loai(*ds):
    return HOAC(*[loai(x) for x in ds]) if len(ds) > 1 else loai(ds[0])


# ---------------------------------------------------------------- 1. Hình và cạnh nối
H = ext(d, 'Hình và cạnh nối')
nhom = H[0]
moi = next(e for e in nhom['events'] if e['type'].endswith('ForEach'))
kh = tim(moi['events'], 'SetNumberObjectVariable(LinhKien, LaKiHieu, =, 1)', 'MoKiHieu, <, LevelHienTai')
toado = tim(moi['events'], 'NumberObjectVariable(LinhKien, Cot, =, -1)')
moi['actions'].append(dat_dt('LoaiKhay', 'LinhKien.Loai', 'String'))
moi['events'] = [
    CM('Món đã mở kí hiệu ở màn trước (DungCu.<món>.MoKiHieu nhỏ hơn số màn) thì vẽ bằng kí hiệu.'), kh,
    CM('Món đặt sẵn trong bố cục màn: tính ô (Cot, Hang) từ vị trí.'), toado,
    CM('Hai đầu dây của món (CanhHo = 1 ở cạnh có đầu dây). Hướng xem BẢNG HƯỚNG XOAY ở trang "Sự kiện chung các màn".'),
    E([hoac_loai('day_thang', 'congtac'), huong(0)], canh('trai', 'phai')),
    E([hoac_loai('day_thang', 'congtac'), huong(1)], canh('tren', 'duoi')),
    E([hoac_loai('den', 'pin', 'diot', 'led'), C('BuiltinCommonInstructions::CompareNumbers', 'mod(LinhKien.Huong, 2)', '=', '0')], canh('tren', 'duoi')),
    E([hoac_loai('den', 'pin', 'diot', 'led'), C('BuiltinCommonInstructions::CompareNumbers', 'mod(LinhKien.Huong, 2)', '=', '1')], canh('trai', 'phai')),
    E([loai('day_goc'), huong(0)], canh('duoi', 'phai')),
    E([loai('day_goc'), huong(1)], canh('duoi', 'trai')),
    E([loai('day_goc'), huong(2)], canh('tren', 'trai')),
    E([loai('day_goc'), huong(3)], canh('tren', 'phai')),
    CM('Pin, điốt, LED có đầu + (CanhCucCong): dòng điện ra khỏi pin ở đầu +, và phải đi vào điốt, LED ở đầu +.'),
    E([hoac_loai('pin', 'diot', 'led'), huong(0)], [dat_dt('CanhCucCong', '"tren"', 'String')]),
    E([hoac_loai('pin', 'diot', 'led'), huong(1)], [dat_dt('CanhCucCong', '"phai"', 'String')]),
    E([hoac_loai('pin', 'diot', 'led'), huong(2)], [dat_dt('CanhCucCong', '"duoi"', 'String')]),
    E([hoac_loai('pin', 'diot', 'led'), huong(3)], [dat_dt('CanhCucCong', '"trai"', 'String')]),
    CM('Hình của món: tên hình = loại + "_" + hướng (công tắc thêm "_bat" hoặc "_tat").'),
    E([hoac_loai('day_thang', 'day_goc', 'pin', 'den', 'diot', 'led')], [hinh('LinhKien.Loai + "_" + ToString(LinhKien.Huong)')]),
    E([loai('congtac'), C('NumberObjectVariable', 'LinhKien', 'Bat', '=', '1')], [hinh('"congtac_" + ToString(LinhKien.Huong) + "_bat"')]),
    E([loai('congtac'), C('NumberObjectVariable', 'LinhKien', 'Bat', '=', '0')], [hinh('"congtac_" + ToString(LinhKien.Huong) + "_tat"')]),
    E([loai('o_khoa')], [hinh('"o_khoa"')]),
    CM('Món đã thành kí hiệu (LaKiHieu = 1) dùng hình kí hiệu (DungCu.<món>.IconKiHieu).'),
    E([C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1'), hoac_loai('pin', 'den', 'diot', 'led')],
      [hinh('DungCu[LinhKien.Loai].IconKiHieu + "_" + ToString(LinhKien.Huong)')]),
    E([C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1'), loai('congtac'), C('NumberObjectVariable', 'LinhKien', 'Bat', '=', '1')],
      [hinh('"congtac_kh_" + ToString(LinhKien.Huong) + "_bat"')]),
    E([C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1'), loai('congtac'), C('NumberObjectVariable', 'LinhKien', 'Bat', '=', '0')],
      [hinh('"congtac_kh_" + ToString(LinhKien.Huong) + "_tat"')]),
    CM('Đèn còn tối cho tới khi bấm KIỂM TRA và mạch đúng.'),
    E([loai('den'), C('StringVariable', 'KetQua', '!=', '"OK"')], [A('ChangeColor', 'LinhKien', '"115;115;115"')]),
    E([loai('led'), C('StringVariable', 'KetQua', '!=', '"OK"')], [A('ChangeColor', 'LinhKien', '"175;175;190"')]),
]
# Kìm không cần tên riêng của từng món nữa: lấy tên thường trong bảng dụng cụ
KIM = ext(d, 'Kìm gỡ vật')
e = tim(KIM, '"Đã gỡ " + LinhKien.Ten')
a = next(a for a in e['actions'] if 'LinhKien.Ten' in a['parameters'][2])
a['parameters'][2] = '"Đã gỡ " + DungCu[LinhKien.Loai].TenThuong + " về khay rồi"'

# ---------------------------------------------------------------- 2. Xoay vật
XV = ext(d, 'Xoay vật')
xoay = tim(XV, 'MouseButtonReleased(, Right)', 'KhongXoay, =, ""')
co_dinh = tim(xoay['events'], 'CoDinh, =, 1')
hai = tim(xoay['events'], 'mod(LinhKien.Huong + 1, 2)')
bon = tim(xoay['events'], '"pin"', 'mod(LinhKien.Huong + 1, 4)')
assert ren(hai).count('"day_thang"') == 1 and '"den"' in ren(hai) and '"congtac"' in ren(hai)
next(c for c in bon['conditions'] if c['type']['value'].endswith('Or'))['subInstructions'].insert(0, loai('day_goc'))
xoay['events'] = [co_dinh, CM('Dây thẳng, bóng đèn, công tắc có 2 hướng (ngang, dọc).'), hai,
                  CM('Dây cong, pin, điốt, LED có 4 hướng.'), bon]
# Chạm nhanh vào công tắc tự lắp: bật/tắt ngay trong Kéo thả (bỏ biến trung gian XoayVat)
n = xoa_event(XV, lambda e: 'XoayVat' in ren(e) or 'XoayVat' in e.get('comment', '') or 'Chạm nhanh vào công tắc' in e.get('comment', ''))
assert n >= 3, n
KT = ext(d, 'Kéo thả')
e = tim(KT, 'SetNumberObjectVariable(LinhKien, XoayVat, =, 1)')
e['actions'] = [A('SetNumberObjectVariable', 'LinhKien', 'Bat', '=', '1 - LinhKien.Bat'),
                dat_dt('CanCapNhat', '1'), dat('TatDen', '1'),
                A('PlaySound', '', 'assets/amthanh/congtac.mp3', 'no', 'AmLuongHieuUng', '1')]
for c in duyet(KT):
    if 'XoayVat' in c.get('comment', ''):
        c['comment'] = 'Chạm nhanh vào công tắc người chơi đã lắp (bấm rồi thả, chuột đi chưa tới 12 px) thì bật/tắt nó.'
# Hai event "trả món về khay" giống nhau, chỉ khác chỗ thả (CursorX >= 820 hay < 820): gộp làm một
tra = tim(KT, 'CursorX(), >=, 820', 'LayTuKhay, =, 1')
tra2 = tim(KT, 'CursorX(), <, 820', 'LayTuKhay, =, 1')
assert ren(tra).split(' -> ')[1] == ren(tra2).split(' -> ')[1]
tra['conditions'] = [c for c in tra['conditions'] if 'CursorX' not in ins(c)]
xoa_event(KT, lambda e: e is tra2)
# Màn 1 tự xoay dây: điều kiện "LevelHienTai >= 1" luôn đúng
e = tim(KT, 'LevelHienTai, >=, 1', 'TuXoay')
e['conditions'] = [c for c in e['conditions'] if 'LevelHienTai' not in ins(c)]
doi_ten_bien('DemXoay', 'DemDapAn')

# ---------------------------------------------------------------- 3. Đi dây chính: chọn pin xuất phát
DD = ext(d, 'Kiểm tra mạch - Đi dây chính')
goc = DD[0]['events'][1]
p1 = tim(goc['events'], 'Loai, =, "pin"', 'CoDinh, =, 1')
p2 = tim(goc['events'], 'Loai, =, "pin"', 'TimThay, =, 0')
assert len(p1['events']) == 4 and len(p2['events']) == 4
buoc = p1['events']
p1['events'] = []
p2['events'] = []
i = goc['events'].index(p2)
goc['events'][i + 1:i + 1] = [
    CM('Ô đầu tiên của vòng đi là ô nằm sát đầu + của pin xuất phát.'),
    E([loai('pin'), C('NumberObjectVariable', 'LinhKien', 'Cot', '=', 'NguonCot'), C('NumberObjectVariable', 'LinhKien', 'Hang', '=', 'NguonHang'),
       C('NumberVariable', 'TimThay', '=', '1')], [], buoc)]

# ---------------------------------------------------------------- 4. Kết luận: khay còn đồ (KHAY_CON) bằng một vòng lặp
KL = ext(d, 'Kiểm tra mạch - Kết luận')
kc = tim(KL, 'StringVariable(DungHet, !=, "")', 'CheDoTest, =, 0')
assert len(kc['events']) == 21
DK_LK = HOAC(*[C('StringVariable', 'LoaiKhayDangXet', '=', '"%s"' % x) for x in ('pin', 'congtac', 'diot', 'led')])
kc['actions'] = [dat('DemKhay', '0')]
kc['events'] = [LAP('VariableChildCount(ThuTuKhay)',
                    [dat('LoaiKhayDangXet', 'ThuTuKhay[DemKhay]', 'String'), dat('DemKhay', 'DemKhay + 1'), dat('DemDat', '0')],
                    [E([C('StringObjectVariable', 'LinhKien', 'Loai', '=', 'LoaiKhayDangXet'), C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '0')],
                       [dat('DemDat', 'Count(LinhKien)')]),
                     E([C('StringVariable', 'KetQua', '=', '""'),
                        C('BuiltinCommonInstructions::CompareNumbers', 'DemDat', '<', 'DuLieuLevel[MaMan].Khay[LoaiKhayDangXet]'),
                        HOAC(C('StringVariable', 'DungHet', '=', '"tat_ca"'), *DK_LK['subInstructions'])],
                       [dat('KetQua', '"KHAY_CON"', 'String'), dat('TenConLai', 'DungCu[LoaiKhayDangXet].TenThuong', 'String')])])]

# ---------------------------------------------------------------- 5. Menu: đọc sao 20 màn bằng một vòng lặp
M = scene(d, 'Menu')
kt = tim(M['events'], 'SceneJustBegins()', 'Video::Play')
sao = [e for e in kt['events'] if 'SaoL' in ren(e)]
assert len(sao) == 20
khac = [e for e in kt['events'] if 'SaoL' not in ren(e)]
kt['events'] = khac[:1] + [
    CM('Sao của màn 1 đến 20 (lưu dưới tên SaoL1 ... SaoL20).'),
    E([], [dat('Dem', '1')], [LAP('ManCuoi', [], [
        E([C('GroupExists', '"DienDom"', '"SaoL" + ToString(Dem)')],
          [A('LireFichierExp', '"DienDom"', '"SaoL" + ToString(Dem)', '', 'GiaTriDoc'), dat('Sao["L" + ToString(Dem)]', 'GiaTriDoc')]),
        E([], [dat('Dem', 'Dem + 1')])])])] + khac[1:]
assert 'MoKhoa' in ren(khac[0])
them_bien([M], 'Dem', 'number', 0)

# ---------------------------------------------------------------- 6. Khởi tạo: xáo trộn băng chuyền bằng event (thay JavaScript)
KTAO = ext(d, 'Khởi tạo')
vao = KTAO[0]['events'][1]
js = next(e for e in vao['events'] if e['type'].endswith('JsCode'))
i = vao['events'].index(js)
assert 'comment' in vao['events'][i - 1]
OKV = lambda op, gt: C('NumberObjectVariable', 'OKhay', 'ViTri', op, gt)
vao['events'][i - 1] = CM('Xáo trộn băng chuyền (màn 5, 10, 15): đi từ chỗ cuối về chỗ đầu, mỗi chỗ đổi món với một chỗ chọn ngẫu nhiên ở phía trước nó. '
                          'Mỗi lần vào màn các món nằm một thứ tự khác. (Đổi chỗ qua ViTri = -1 để hai món không lẫn nhau.)')
vao['events'][i] = E([C('NumberVariable', 'BangChuyen', '=', '1')], [dat('DemBang', 'SoViTri - 1')], [
    LAP('SoViTri - 1', [dat('ChoDoi', 'RandomInRange(0, DemBang)')], [
        E([OKV('=', 'DemBang')], [dat_dt('ViTri', '-1', obj='OKhay')]),
        E([OKV('=', 'ChoDoi')], [dat_dt('ViTri', 'DemBang', obj='OKhay')]),
        E([OKV('=', '-1')], [dat_dt('ViTri', 'ChoDoi', obj='OKhay')]),
        E([], [dat('DemBang', 'DemBang - 1')])])])
them_bien(LEVELS, 'ChoDoi', 'number', 0)

# ---------------------------------------------------------------- 7. Nút bấm: Gợi ý bằng event (thay JavaScript)
NB = ext(d, 'Nút bấm')
gy = tim(NB, 'NumberVariable(SoGoiYDaDung, =, 0)')
DA = 'DuLieuLevel[MaMan].DapAn[DemDapAn]'
DT = 'DuLieuLevel[MaMan].DapAn[GoiYDA]'
SO = '%s.Hang * 8 + %s.Cot' % (DA, DA)
som_hon = C('BuiltinCommonInstructions::CompareNumbers', SO, '<', 'GoiYSo')


def ghi(kieu):
    return [dat('GoiYSo', SO), dat('GoiYCot', DA + '.Cot'), dat('GoiYHang', DA + '.Hang'), dat('GoiYDA', 'DemDapAn'), dat('GoiYKieu', '"%s"' % kieu, 'String')]


def kieu(k):
    return C('StringVariable', 'GoiYKieu', '=', '"%s"' % k)


lk_o = [C('NumberObjectVariable', 'LinhKien', 'Cot', '=', DA + '.Cot'), C('NumberObjectVariable', 'LinhKien', 'Hang', '=', DA + '.Hang'),
        C('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '0')]
tim_o_sai = [
    CM('Gợi ý: tìm ô sai đầu tiên, đọc từ hàng trên xuống, từ trái sang phải (GoiYSo = hàng × 8 + cột của ô sai sớm nhất đã thấy). '
       'Đi qua từng ô của đáp án (DuLieuLevel.<màn>.DapAn), rồi tới các món nằm ngoài đáp án.'),
    E([], [dat('GoiYSo', '99'), dat('GoiYKieu', '""', 'String'), dat('DemDapAn', '0'), dat_dt('CoTrongDapAn', '0')]),
    LAP('VariableChildCount(DuLieuLevel[MaMan].DapAn)', [dat('DemDat', '0')], [
        E(lk_o, [dat('DemDat', 'Count(LinhKien)'), dat_dt('CoTrongDapAn', '1')], [
            E([loai('o_khoa', '!='), som_hon], [], [
                CM('Món khác loại với đáp án'),
                E([C('StringObjectVariable', 'LinhKien', 'Loai', '!=', DA + '.Loai')], ghi('sai_mon')),
                CM('Đúng loại nhưng sai hướng (dây thẳng, đèn, công tắc chỉ cần đúng ngang/dọc)'),
                E([C('StringObjectVariable', 'LinhKien', 'Loai', '=', DA + '.Loai'), hoac_loai('day_thang', 'den', 'congtac'),
                   C('BuiltinCommonInstructions::CompareNumbers', 'mod(LinhKien.Huong, 2)', '!=', 'mod(%s.Huong, 2)' % DA), som_hon], ghi('sai_huong')),
                E([C('StringObjectVariable', 'LinhKien', 'Loai', '=', DA + '.Loai'), hoac_loai('day_goc', 'pin', 'diot', 'led'),
                   C('NumberObjectVariable', 'LinhKien', 'Huong', '!=', DA + '.Huong'), som_hon], ghi('sai_huong')),
                CM('Công tắc đúng chỗ, đúng hướng nhưng chưa bật'),
                E([loai('congtac'), C('StringObjectVariable', 'LinhKien', 'Loai', '=', DA + '.Loai'), C('NumberObjectVariable', 'LinhKien', 'Bat', '=', '0'), som_hon],
                  ghi('chua_bat'))])]),
        CM('Ô của đáp án còn trống'),
        E([C('NumberVariable', 'DemDat', '=', '0'), som_hon], ghi('thieu')),
        E([], [dat('DemDapAn', 'DemDapAn + 1')])]),
    CM('Món nằm ở ô không có trong đáp án: thừa'),
    MOI('LinhKien', [C('NumberObjectVariable', 'LinhKien', 'CoTrongDapAn', '=', '0'), C('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '0'),
                     C('NumberObjectVariable', 'LinhKien', 'Cot', '>=', '0'), loai('o_khoa', '!='),
                     C('BuiltinCommonInstructions::CompareNumbers', 'LinhKien.Hang * 8 + LinhKien.Cot', '<', 'GoiYSo')],
        [dat('GoiYSo', 'LinhKien.Hang * 8 + LinhKien.Cot'), dat('GoiYCot', 'LinhKien.Cot'), dat('GoiYHang', 'LinhKien.Hang'), dat('GoiYKieu', '"thua"', 'String')]),
    CM('Câu Đóm nói và hình mờ của mảnh đúng (GoiYAnh, để trống thì không hiện hình) theo kiểu sai. Lời giải thích của từng món nằm trong '
       'biến toàn cục DungCu: GoiYCan (vì sao ô này cần món đó), GoiYXoay (vì sao phải xoay).'),
    E([HOAC(kieu('thieu'), kieu('sai_mon'), kieu('sai_huong'))], [dat('GoiYAnh', DT + '.Loai + "_" + ToString(%s.Huong)' % DT, 'String')], [
        E([C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[%s.Loai].MoKiHieu' % DT, '<=', 'LevelHienTai')],
          [dat('GoiYAnh', 'DungCu[%s.Loai].IconKiHieu + "_" + ToString(%s.Huong)' % (DT, DT), 'String')]),
        E([C('BuiltinCommonInstructions::CompareStrings', DT + '.Loai', '=', '"congtac"')], [dat('GoiYAnh', 'GoiYAnh + "_bat"', 'String')])]),
    E([kieu('thieu')], [dat('GoiYCau', '"Gợi ý: " + DungCu[%s.Loai].GoiYCan' % DT, 'String')]),
    E([kieu('sai_mon')], [dat('GoiYCau', '"Gợi ý: món ở đây chưa đúng, " + DungCu[%s.Loai].GoiYCan' % DT, 'String')]),
    E([kieu('sai_huong')], [dat('GoiYCau', '"Gợi ý: " + DungCu[%s.Loai].GoiYXoay' % DT, 'String')], [
        E([C('StringVariable', 'KhongXoay', '!=', '""')], [dat('GoiYCau', '"Gợi ý: dây này sai hướng, cậu gỡ ra lấy dây khác nhé"', 'String')])]),
    E([kieu('chua_bat')], [dat('GoiYAnh', '""', 'String'), dat('GoiYCau', '"Gợi ý: công tắc chưa bật thì mạch còn hở, cậu bấm để bật nhé"', 'String')], [
        E([C('NumberVariable', 'LevelHienTai', '>=', '12')], [dat('GoiYCau', '"Gợi ý: công tắc đang mở thì mạch còn hở, cậu bấm để đóng nhé"', 'String')])]),
    E([kieu('thua')], [dat('GoiYAnh', '""', 'String'), dat('GoiYCau', '"Gợi ý: món này nằm ngoài vòng mạch, cậu dùng kìm gỡ ra nhé"', 'String')]),
]
cu = gy['events']
assert cu[0]['actions'][0]['parameters'][0] == 'GoiYBuoc' and cu[1]['type'].endswith('JsCode')
khop = tim(cu, 'GoiYTimThay, =, 0')
xem = tim(cu, 'GoiYTimThay, =, 1', 'GoiYBuoc, =, 1')
hoi = tim(cu, 'GoiYTimThay, =, 1', 'GoiYBuoc, =, 0')
CHUA_THAY = C('NumberVariable', 'GoiYSo', '=', '99')
DA_THAY = C('NumberVariable', 'GoiYSo', '<', '99')
khop['conditions'] = [CHUA_THAY]
xem['conditions'] = [DA_THAY, C('NumberVariable', 'ChoGoiY', '=', '1')]
hoi['conditions'] = [DA_THAY, C('NumberVariable', 'ChoGoiY', '=', '0')]
CM_HOI = CM('Bấm lần đầu (ChoGoiY = 0): Đóm báo trước sẽ mất 1 sao. Bấm lần nữa trong 8 giây (ChoGoiY = 1): hiện gợi ý (viền vàng ô sai + hình mờ mảnh đúng).')
gy['events'] = tim_o_sai + [CM_HOI, khop, xem, hoi]
# Lời giải thích từng món (trước nằm trong JavaScript)
LOI = {'day_goc': ('mạch rẽ hướng ở ô này nên cần dây cong', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
       'day_thang': ('mạch đi thẳng qua ô này nên cần dây thẳng', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
       'pin': ('mạch phải có nguồn điện, ô này cần pin', 'dòng điện ra từ cực +, cậu xoay pin lại cho đúng chiều nhé'),
       'den': ('ô này cần bóng đèn', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
       'congtac': ('ô này cần công tắc để nối hoặc ngắt mạch điện', 'hai đầu dây phải chạm dây bên cạnh, cậu xoay lại nhé'),
       'diot': ('ô này cần điốt để dòng điện đi một chiều', 'điốt đang ngược chiều dòng điện, cậu xoay lại nhé'),
       'led': ('ô này cần đèn LED, dòng điện vào đầu +', 'dòng điện phải vào đầu + của đèn LED, cậu xoay lại nhé')}
DC = next(v for v in d['variables'] if v['name'] == 'DungCu')
for c in DC['children']:
    if c['name'] in LOI:
        c['children'] += [{'name': 'GoiYCan', 'type': 'string', 'value': LOI[c['name']][0]},
                          {'name': 'GoiYXoay', 'type': 'string', 'value': LOI[c['name']][1]}]
for t, k, g in (('GoiYSo', 'number', 99), ('GoiYKieu', 'string', ''), ('GoiYDA', 'number', 0)):
    them_bien(LEVELS, t, k, g)
them_bien_doi_tuong('CoTrongDapAn', 'number', 0)

# ---------------------------------------------------------------- 8. Tắt đèn khi mạch đổi: điều kiện thừa
TD = ext(d, 'Tắt đèn khi mạch đổi')
e = tim(TD, 'Loai, =, "led")', '"175;175;190"')
e['conditions'] = [loai('led')]
e = tim(TD, '"115;115;115"')
e['conditions'] = [hoac_loai('den', 'led')]

assert not any(e['type'].endswith('JsCode') for _, evs in moi_danh_sach(d) for e in duyet(evs))
save(d)
print('xong phần 2: gộp event, thay 2 khối JavaScript bằng event')
