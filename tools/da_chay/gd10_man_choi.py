# Đợt 10 (phần 1): màn chơi theo khung Canva slide 2 + bộ 15 màn mới (file Excel 15_LV_đầu_Game_II).
#  - Bố cục: lưới giữ nguyên ở (40, 60); khay đồ thành cột dọc bên phải (dùng lại khung KhungNhiemVu 400×480);
#    Đóm + lời thoại + nút KIỂM TRA / GỢI Ý / LÀM LẠI ở dải dưới. Bỏ khung nhiệm vụ, bài học, chú thích ô, nút bảng kí hiệu.
#  - Engine: thêm điốt (diot), khay dựng theo bảng toàn cục DungCu + ThuTuKhay, kí hiệu mở theo DungCu.<loại>.MoKiHieu,
#    bỏ các luật riêng của màn cũ (màn 1, 2, 5, 10), vật lỗi đặt sẵn không lộ ô nền, hình thật hiện khi rê chuột lên kí hiệu.
#  - Dữ liệu 15 màn đọc từ tools/noidung/man_moi.py.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd10_man_choi.py
import json, uuid, copy, shutil, sys, re
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(v['name'] == 'DungCu' for v in d['variables']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-dot10.json')

CAC_MAN = ['Level%d' % i for i in range(1, 16)] + ['HuongDan']


# ---------- công cụ ----------
def C(t, *p, inv=False):
    r = {'type': {'value': t}, 'parameters': list(p)}
    if inv: r['type']['inverted'] = True
    return r
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def OR(*cs): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(cs)}
def EV(conds=(), acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(conds), 'actions': list(acts), 'events': list(sub)}
def REP(expr, acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': expr, 'conditions': [], 'actions': list(acts), 'events': list(sub)}
def GHI(text): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': text, 'comment2': ''}
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def LOAI(*ds): return OR(*[C('StringObjectVariable', 'LinhKien', 'Loai', '=', q(x)) for x in ds])


def ins(c):
    s = ('NOT ' if c['type'].get('inverted') else '') + c['type']['value'] + '(' + ', '.join(c['parameters']) + ')'
    if c.get('subInstructions'): s += '{' + ';'.join(ins(x) for x in c['subInstructions']) + '}'
    return s
def ren(e):
    if 'comment' in e: return '#' + e['comment']
    return ' & '.join(ins(c) for c in e.get('conditions', [])) + ' -> ' + ' ; '.join(ins(a) for a in e.get('actions', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def tat_ca(evs):
    for e in evs:
        yield e, evs
        yield from tat_ca(e.get('events', []))
def tim(evs, *chuoi, so=1):
    kq = [(e, ds) for e, ds in tat_ca(evs) if all(c in ren(e) for c in chuoi)]
    assert len(kq) == so, (chuoi, len(kq), [ren(e)[:120] for e, _ in kq])
    return kq if so != 1 else kq[0]
def xoa(evs, *chuoi, so=1):
    for e, ds in (tim(evs, *chuoi, so=so) if so != 1 else [tim(evs, *chuoi)]):
        ds.remove(e)
def bo_hanh_dong(e, *chuoi):
    n = len(e['actions']); e['actions'] = [a for a in e['actions'] if not any(c in ins(a) for c in chuoi)]
    assert len(e['actions']) == n - len(chuoi), chuoi


# ---------- 1. biến toàn cục: bảng dụng cụ + thứ tự khay ----------
def bien(ten, gt):
    if isinstance(gt, dict): return {'name': ten, 'type': 'structure', 'children': [bien(k, v) for k, v in gt.items()]}
    if isinstance(gt, list): return {'name': ten, 'type': 'array', 'children': [bien('', v) for v in gt]}
    if isinstance(gt, str): return {'name': ten, 'type': 'string', 'value': gt}
    return {'name': ten, 'type': 'number', 'value': gt}

DUNG_CU = {  # Ten = chữ dưới ô khay; LoaiVat = loại vật tạo trên bảng; IconKiHieu = hình ô khay khi đã mở kí hiệu; MoKiHieu = màn mở kí hiệu (99 = không có)
    'pin': ('Pin', 'pin', 'nguon_kh', 11), 'den': ('Bóng đèn', 'den', 'den_kh', 13), 'congtac': ('Công tắc', 'congtac', 'congtac_kh', 12),
    'diot': ('Điốt', 'diot', 'diot_kh', 14), 'day_goc': ('Dây cong', 'day_goc', 'day_goc', 99), 'day_thang': ('Dây thẳng', 'day_thang', 'day_thang', 99),
    'dienthoai': ('Điện thoại', 'vat_dienthoai', 'dienthoai', 99), 'thia': ('Thìa inox', 'vat_thia', 'thia', 99), 'caosu': ('Dây cao su', 'vat_caosu', 'caosu', 99),
    'thuoc': ('Thước nhựa', 'vat_thuoc', 'thuoc', 99), 'dinh': ('Đinh sắt', 'vat_dinh', 'dinh', 99), 'nguon_kh': ('Nguồn (kí hiệu)', 'nguon_kh', 'nguon_kh', 99),
    'den_kh': ('Đèn (kí hiệu)', 'den_kh', 'den_kh', 99), 'congtac_kh': ('Công tắc (kí hiệu)', 'congtac_kh', 'congtac_kh', 99), 'ampe': ('Ampe kế', 'ampe', 'ampe', 99),
    'ampe_kh': ('Ampe kế (kí hiệu)', 'ampe_kh', 'ampe_kh', 99), 'von': ('Vôn kế', 'von', 'von', 99), 'von_kh': ('Vôn kế (kí hiệu)', 'von_kh', 'von_kh', 99)}
d['variables'].append(bien('DungCu', {k: {'Ten': v[0], 'LoaiVat': v[1], 'IconKiHieu': v[2], 'MoKiHieu': v[3]} for k, v in DUNG_CU.items()}))
d['variables'].append(bien('ThuTuKhay', list(DUNG_CU)))


# ---------- 2. dữ liệu 15 màn + External Layout ----------
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
def gan(st, ten, gt):
    for c in st['children']:
        if c['name'] == ten:
            st['children'][st['children'].index(c)] = bien(ten, gt); return
    st['children'].append(bien(ten, gt))

KHAY_RONG = {k: 0 for k in DUNG_CU}
for n, m in MAN.items():
    L = {'BaiHoc': m['Ten'], 'BienKiHieuKhiDat': '', 'BienKiHieuKhiThang': '', 'CanAmpe': 0, 'CanCongTac': 0, 'CanVon': 0,
         'ChiThaONetDut': 1 if m.get('ONetDut') else 0, 'CoHopPin': 0, 'CoYeuCauBatTat': 1 if m.get('BatTat') else 0,
         'GoiY1': m['GoiY1'], 'GoiY2': m['GoiY2'], 'GoiY3': m['GoiY3'], 'GoiYCoVien': 1,
         'Khay': dict(KHAY_RONG, **m['Khay']), 'KhayThem': ','.join(m.get('KhayThem', [])), 'Moi': m.get('Moi', ''),
         'LoiGiaiThichKiHieu': m.get('GiaiThich', ''), 'MoDau': m['MoDau'], 'NhiemVu': m['MoDau'], 'SoBayF3': 0, 'SoKiHieuDaHoc': 0,
         'SoTayNoiDung': m['SoTayNoiDung'], 'SoTayTieuDe': m['SoTayTieuDe'], 'Ten': m['Ten'], 'TheKiHieu': m.get('The', ''),
         'YeuCauBat': m.get('YeuCauBat', ''), 'YeuCauTat': m.get('YeuCauTat', ''), 'YeuCauXong': m.get('YeuCauXong', '')}
    gan(DL, 'L%d' % n, L)
L0 = next(c for c in DL['children'] if c['name'] == 'L0')
gan(L0, 'Khay', dict(KHAY_RONG, pin=1)); gan(L0, 'KhayThem', 'day_goc'); gan(L0, 'Moi', '')
gan(L0, 'MoDau', 'Chào cậu! Tớ là Đóm. Giữ chuột vào viên pin trong khay đồ bên phải, rồi kéo nó vào ô nét đứt đang nhấp nháy.')
gan(L0, 'GoiY3', 'Chạm nhanh = xoay. Kéo kìm thả lên vật = gỡ. Chạm vào công tắc = đóng hoặc mở.')
DL['children'].sort(key=lambda c: c['name'])


def inst(ten, x, y, z, bien_dau=(), **them):
    r = {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'width': 0,
         'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': list(bien_dau)}
    r.update(them); return r
def vat(v, co_san):
    loai, c, h, huong = v[:4]
    bd = [bien('Loai', loai), bien('Huong', huong), bien('CoDinh', 0 if (not co_san or 'sua' in v[4:]) else 1)]
    if loai == 'congtac': bd.append(bien('Bat', 0 if 'mo' in v[4:] else 1))
    if co_san: bd.append(bien('CoSan', 1))
    return inst('LinhKien', 40 + 96 * c, 60 + 96 * h, 5, bd)

d['externalLayouts'] = [e for e in d['externalLayouts'] if not re.fullmatch(r'L([1-9]|1[0-5])(_.*)?', e['name'])]
for n, m in MAN.items():
    giai = m['LoiGiai'] + [v for v in m['CoSan'] if 'mo' in v[4:]]
    ds = [vat(v, True) for v in m['CoSan']]
    if m.get('ONetDut'): ds += [inst('OCanLap', 40 + 96 * v[1], 60 + 96 * v[2], -1) for v in m['LoiGiai']]
    d['externalLayouts'] += [
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d' % n, 'instances': ds},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_Dung' % n, 'instances': [vat(v, False) for v in m['LoiGiai']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_GoiY' % n, 'instances': [inst('VienGoiY', 40 + 96 * v[1], 60 + 96 * v[2], 40) for v in giai]}]
# Hướng dẫn: cái thước nhựa (vật cách điện, không còn trong bộ màn mới) thành một dây cong thừa cần gỡ bằng kìm.
L0L = next(e for e in d['externalLayouts'] if e['name'] == 'L0')
for i in L0L['instances']:
    if any(v['name'] == 'Loai' and v['value'] == 'vat_thuoc' for v in i['initialVariables']):
        i['initialVariables'] = [bien('Loai', 'day_goc'), bien('Huong', 0), bien('CoDinh', 0), bien('CoSan', 1)]
    elif i['name'] == 'LinhKien':
        i['initialVariables'].append(bien('CoSan', 1))


# ---------- 3. engine ----------
# 3a. Khởi tạo
K = ext('Khởi tạo')
dau, _ = tim(K, 'SceneJustBegins', 'MaMan')
for a in dau['actions']:
    if a['parameters'][0] == 'TxtTenMan': a['parameters'][2] = '"Màn " + ToString(LevelHienTai) + ": " + DuLieuLevel[MaMan].Ten'
    if a['parameters'][0] == 'TxtKim': a['parameters'][2] = '"Kìm (gỡ vật)"'
bo_hanh_dong(dau, 'TxtBaiHoc', 'TxtNhiemVu', 'BienKiHieuKhiDat')
i = next(k for k, a in enumerate(dau['actions']) if a['parameters'][0] == 'SoLuongKhay.von_kh')
dau['actions'][i + 1:i + 1] = [A('SetNumberVariable', 'SoLuongKhay.diot', '=', 'DuLieuLevel[MaMan].Khay.diot'),
                               A('SetStringVariable', 'KhayThem', '=', 'DuLieuLevel[MaMan].KhayThem')]
con = dau['events']
cu = [e for e in con if 'Create(, OKhay' in ren(e) or ren(e).startswith('#Tạo khay') or ren(e).startswith('#Màn 10:')]
assert len(cu) == 17 + 2 + 2 + 1, len(cu)
vi_tri = con.index(cu[0])
for e in cu: con.remove(e)
X, Y = '896 + 200 * mod(SoOKhay, 2)', '112 + 134 * floor(SoOKhay / 2)'
con[vi_tri:vi_tri] = [
    GHI('Tạo khay đồ (cột bên phải, mỗi hàng 2 ô): đi lần lượt các loại trong danh sách toàn cục ThuTuKhay. Loại nào còn số lượng > 0, '
        'hoặc có tên trong KhayThem của màn (vật lỗi đặt sẵn mà người chơi có thể gỡ về khay), thì thành một ô khay. Chữ dưới ô và loại vật '
        'tạo ra lấy từ bảng toàn cục DungCu. Loại đã mở kí hiệu ở màn trước (DungCu.<loại>.MoKiHieu < màn đang chơi) thì ô khay vẽ bằng kí hiệu. '
        'Dụng cụ mới của màn (DuLieuLevel.Moi) có chữ MỚI. Cái kìm nằm ở ô kế tiếp.'),
    EV([], [A('SetNumberVariable', 'DemKhay', '=', '0'), A('SetNumberVariable', 'SoOKhay', '=', '0')]),
    REP('VariableChildCount(ThuTuKhay)', [A('SetStringVariable', 'LoaiKhayDangXet', '=', 'ThuTuKhay[DemKhay]'), A('SetNumberVariable', 'DemKhay', '+', '1')], [
        EV([OR(C('BuiltinCommonInstructions::CompareNumbers', 'SoLuongKhay[LoaiKhayDangXet]', '>', '0'),
               C('BuiltinCommonInstructions::CompareNumbers', 'StrFind("," + KhayThem + ",", "," + LoaiKhayDangXet + ",")', '>=', '0'))],
           [A('Create', '', 'OKhay', X, Y, ''), A('SetStringObjectVariable', 'OKhay', 'LoaiKhay', '=', 'LoaiKhayDangXet'),
            A('SetStringObjectVariable', 'OKhay', 'LoaiVat', '=', 'DungCu[LoaiKhayDangXet].LoaiVat'), A('SetAnimationName', 'OKhay', 'LoaiKhayDangXet'),
            A('Create', '', 'TxtKhay', X + ' - 45', Y + ' + 84', ''), A('TextObject::SetWrapping', 'TxtKhay', 'yes'),
            A('TextObject::WrappingWidth', 'TxtKhay', '=', '170'), A('SetStringObjectVariable', 'TxtKhay', 'LoaiKhay', '=', 'LoaiKhayDangXet')], [
            EV([C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[LoaiKhayDangXet].MoKiHieu', '<', 'LevelHienTai')],
               [A('SetAnimationName', 'OKhay', 'DungCu[LoaiKhayDangXet].IconKiHieu')]),
            EV([C('BuiltinCommonInstructions::CompareStrings', 'DuLieuLevel[MaMan].Moi', '=', 'LoaiKhayDangXet')],
               [A('Create', '', 'TxtMoi', X + ' + 46', Y + ' - 16', ''), A('SetZOrder', 'TxtMoi', '=', '6')]),
            EV([], [A('SetNumberVariable', 'SoOKhay', '+', '1')])])]),
    EV([], [A('MettreXY', 'NutKim', '=', X, '=', Y), A('MettreXY', 'VienKim', '=', 'NutKim.X() - 14', '=', 'NutKim.Y() - 14'),
            A('MettreXY', 'TxtKim', '=', 'NutKim.X() - 45', '=', 'NutKim.Y() + 84'), A('TextObject::SetWrapping', 'TxtKim', 'yes'),
            A('TextObject::WrappingWidth', 'TxtKim', '=', '170')])]
xoa(K, 'Delete(NutKiHieu')
xoa(K, '#Tên màn dài'); xoa(K, 'SetFontSize(TxtTenMan')

# 3b. Hình và cạnh nối
H = ext('Hình và cạnh nối')
fe, _ = tim(H, 'NumberObjectVariable(LinhKien, CanCapNhat, =, 1)', 'CanhHo.tren')
fe['events'].insert(0, EV([LOAI('pin', 'den', 'congtac', 'diot'), C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '0'),
                           C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[LinhKien.Loai].MoKiHieu', '<', 'LevelHienTai')],
                          [A('SetNumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1')]))
fe['events'].insert(0, GHI('Pin, bóng đèn, công tắc, điốt đã mở kí hiệu ở màn trước (DungCu.<loại>.MoKiHieu < màn đang chơi) thì vẽ bằng kí hiệu (LaKiHieu = 1).'))
pin_ev, _ = tim(H, 'StringObjectVariable(LinhKien, Loai, =, "pin")', '"Pin"')
diot_ev = copy.deepcopy(pin_ev)
diot_ev['conditions'][0]['parameters'][3] = '"diot"'
for a in diot_ev['actions']:
    if a['parameters'][1] == 'Ten': a['parameters'][3] = '"Điốt"'
    if a['parameters'][1] == 'LoaiKhay': a['parameters'][3] = '"diot"'
fe['events'].insert(fe['events'].index(pin_ev) + 1, diot_ev)
fe['events'].insert(fe['events'].index(diot_ev), GHI('Điốt: giống pin, cạnh có dấu + (CanhCucCong) là phía dòng điện phải đi VÀO thì mới qua được. 0 = + ở trên, 1 = + bên phải, 2 = + ở dưới, 3 = + bên trái.'))
an, _ = tim(H, '"led"', 'SetAnimationName(LinhKien, LinhKien.Loai + "_" + ToString(LinhKien.Huong))')
an['conditions'][0]['subInstructions'].append(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"diot"'))
fe['events'] += [
    EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"pin"'), C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1')],
       [A('SetAnimationName', 'LinhKien', '"nguon_kh_" + ToString(LinhKien.Huong)')]),
    EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"diot"'), C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1')],
       [A('SetAnimationName', 'LinhKien', '"diot_kh_" + ToString(LinhKien.Huong)')])]

# 3c. Kéo thả
KT = ext('Kéo thả')
xoa(KT, 'NumberVariable(LevelHienTai, =, 2)', 'SetNumberObjectVariable(LinhKien, Huong, =, 1)', so=2)
tao, _ = tim(KT, 'ChoNhacKhoiKhay, =, 1', 'Create(, LinhKien')
tao['events'].insert(0, EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"pin"')], [A('SetNumberObjectVariable', 'LinhKien', 'Huong', '=', '1')]))
tao['events'].append(EV([LOAI('pin', 'den', 'congtac', 'diot'), C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[LinhKien.Loai].MoKiHieu', '<', 'LevelHienTai')],
                        [A('SetNumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1'),
                         A('SetAnimationName', 'LinhKien', 'DungCu[LinhKien.LoaiKhay].IconKiHieu + "_" + ToString(LinhKien.Huong)')], [
                         EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac"')], [A('SetAnimationName', 'LinhKien', '"congtac_kh_" + ToString(LinhKien.Huong) + "_tat"')])]))
tao['events'].insert(len(tao['events']) - 1, GHI('Dụng cụ đã mở kí hiệu ở màn trước thì lấy ra là kí hiệu ngay (không nháy hình thật). Pin lấy ra nằm ngang, người chơi tự xoay.'))
bk, _ = tim(KT, 'BienKiHieuKhiDat', 'AddObjectScaleTween3')
bk['conditions'] = [LOAI('pin', 'den', 'congtac', 'diot'), C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[LinhKien.Loai].MoKiHieu', '=', 'LevelHienTai'),
                    C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '0'), C('NumberObjectVariable', 'LinhKien', 'BuocBienKiHieu', '=', '0')]
xoa(KT, '#Màn 2: pin trong hộp')
for e, _ in tat_ca(KT):
    for c in e.get('conditions', []):
        if c['parameters'][:1] == ['CursorY()']: c['parameters'][0] = 'CursorX()'; c['parameters'][2] = '820'
    if 'comment' in e and '568' in e['comment']:
        e['comment'] = ('Trả về khay khi thả vào vùng khay đồ (cột bên phải, x ≥ 820), hoặc khi vật vừa lấy từ khay mà thả chỗ không hợp lệ. '
                        'Ba nhánh dưới loại trừ nhau để không cộng trả khay 2 lần.')
assert '568' not in json.dumps(KT, ensure_ascii=False)

# 3d. Xoay vật: bỏ luật hộp pin màn 2, điốt xoay 4 hướng như pin
XV = ext('Xoay vật')
xoa(XV, 'NumberVariable(LevelHienTai, =, 2)', so=2)
xoa(XV, '#Pin ngoài hộp xoay', so=2)
for e, _ in tim(XV, 'NumberVariable(LevelHienTai, !=, 2)', so=2):
    e['conditions'] = [c for c in e['conditions'] if c['type']['value'] != 'NumberVariable']
    e['conditions'][1] = LOAI('pin', 'diot')

# 3e. Kiểm tra mạch
BD = ext('Kiểm tra mạch - Bắt đầu')
d1, _ = tim(BD, 'YeuCauKiemTra, =, 1', 'SetNumberVariable(LedNguoc')
d1['actions'].insert(5, A('SetNumberVariable', 'DiotNguoc', '=', '0'))
xoa(BD, 'NumberVariable(LevelHienTai, =, 1)'); xoa(BD, 'NumberVariable(LevelHienTai, =, 2)')
xoa(BD, '#Màn 1:'); xoa(BD, '#Màn 2:')
for e, _ in tat_ca(BD):
    if 'comment' in e and 'Màn 1 và màn 2' in e['comment']:
        e['comment'] = e['comment'].replace(' Màn 1 và màn 2 có cách kiểm tra riêng nên làm luôn ở đây.', '')
    if 'comment' in e: e['comment'] = e['comment'].replace('Kiểm tra riêng màn 1, 2 trước; sau đó đi', 'Đi')

DC = ext('Kiểm tra mạch - Đi dây chính')
led, ds = tim(DC, '"led"', 'CanhCucCong, !=, CanhVao', 'LedNguoc')
k = ds.index(led) + 1
ds[k:k] = [GHI('Điốt: dòng điện đi vào đúng cạnh có dấu + thì qua được; đi vào ngược thì DiotNguoc = 1 (điốt chặn dòng điện), ô lỗi là ô điốt.'),
           EV([C('StringVariable', 'TrangThaiDi', '=', '"di"'), C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"diot"'),
               C('StringObjectVariable', 'LinhKien', 'CanhCucCong', '!=', 'CanhVao')],
              [A('SetNumberVariable', 'DiotNguoc', '=', '1'), A('SetNumberVariable', 'OLoiCot', '=', 'DiCot'), A('SetNumberVariable', 'OLoiHang', '=', 'DiHang')])]

KL = ext('Kiểm tra mạch - Kết luận')
e3, ds = tim(KL, 'CoDen, =, 0', 'LedNguoc, =, 0', '"E3"')
ds.insert(ds.index(e3), EV([C('StringVariable', 'KetQua', '=', '""'), C('NumberVariable', 'DiotNguoc', '=', '1')], [A('SetStringVariable', 'KetQua', '=', '"DIOT_NGUOC"')]))
xoa(KL, '"THIEU_CONGTAC"'); xoa(KL, '#Màn 5:')
tr, _ = tim(KL, '"TRONG"')
tr['conditions'] = [c for c in tr['conditions'] if c['parameters'][0] != 'LevelHienTai']
for e, _ in tat_ca(KL):
    if 'comment' in e: e['comment'] = e['comment'].replace('nếu mạch kín: E7, E5, E3', 'nếu mạch kín: E7, E5, DIOT_NGUOC (điốt ngược, chặn dòng nên xét trước chập mạch), E3')

# 3f. Đóm thông báo: câu mới, mã DIOT_NGUOC, sửa câu bước "bật lại" (trước đây lặp câu công tắc mở)
TB = ext('Đóm thông báo')
for ma, cau in BAO_LOI.items():
    if ma == 'DIOT_NGUOC': continue
    e, _ = tim(TB, 'KiemTraNgam, =, 0', 'KetQua, =, "%s")' % ma, 'TextObject::String(TxtThoai')
    e['actions'][0]['parameters'][2] = q(cau)
e4, ds = tim(TB, 'KiemTraNgam, =, 0', 'KetQua, =, "E4")')
moi = copy.deepcopy(e4); moi['conditions'][1]['parameters'][2] = '"DIOT_NGUOC"'; moi['actions'][0]['parameters'][2] = q(BAO_LOI['DIOT_NGUOC'])
ds.insert(ds.index(e4) + 1, moi)
bt, _ = tim(TB, 'BuocBatTat, =, 1', '"SW_OFF"', 'TuCongTac')
bt['actions'][1]['parameters'][2] = 'DuLieuLevel[MaMan].YeuCauBat'

# 3g. Khay dụng cụ: một dòng chữ thay cho 17 dòng
KH = ext('Khay dụng cụ')
fk, _ = tim(KH, 'TxtKhay.LoaiKhay')
fk['events'] = [EV([], [A('TextObject::String', 'TxtKhay', '=', 'DungCu[LoaiKhayDangXet].Ten + " ×" + ToString(SoLuongKhay[LoaiKhayDangXet])')])]

# 3h. Thẻ kí hiệu: bỏ nút bảng kí hiệu
TK = ext('Thẻ kí hiệu')
xoa(TK, 'IsCursorOnObject(NutKiHieu'); xoa(TK, '#Nút "Kí hiệu"')

# 3i. Chuyển động giao diện: khay trượt từ phải vào, dải dưới (Đóm, lời thoại, nút) trượt từ dưới lên
CD = ext('Chuyển động giao diện')
for e, _ in tat_ca(CD):
    if 'actions' not in e:
        if 'comment' in e and e['comment'].startswith('Hiệu ứng giao diện'):
            e['comment'] = ('Hiệu ứng giao diện (chỉ trang trí, không đổi luật chơi): cột khay đồ bên phải trượt vào từ bên phải (DoLechKhungPhai), '
                            'dải dưới gồm Đóm, lời thoại và các nút trượt lên (DoLechKhay), nút phóng to khi rê chuột, Đóm bay lơ lửng, chữ lời thoại nảy khi đổi câu, '
                            'bảng thắng hiện dần. Vị trí gốc của object lưu ở GocX/GocY lúc vào màn: muốn dời object thì cứ kéo trong editor.')
        continue
    e['actions'] = [a for a in e['actions'] if not (a['parameters'] and a['parameters'][0] == 'NhomKhay')]
    for a in e['actions']:
        p = a['parameters']
        if a['type']['value'] == 'MettreXY' and p[0] == 'Dom':
            p[2], p[4] = 'Dom.GocX', 'Dom.GocY + DoLechKhay + 7 * sin(TimeFromStart() * 2.2)'
        if a['type']['value'] == 'MettreXY' and p[0] == 'NhomBongThoai':
            p[2], p[4] = 'NhomBongThoai.GocX', 'NhomBongThoai.GocY + DoLechThoai + DoLechKhay'
        if a['type']['value'] == 'MettreXY' and p[0] == 'NhomNutPhai':
            p[2], p[4] = p[2].replace(' + DoLechKhungPhai', ''), p[4].replace('NhomNutPhai.GocY + 0', 'NhomNutPhai.GocY + DoLechKhay')
        if a['type']['value'] == 'MettreXY' and p[0] == 'NhomOKhay':
            p[2], p[4] = p[2].replace('NhomOKhay.GocX + 0', 'NhomOKhay.GocX + DoLechKhungPhai'), p[4].replace(' + DoLechKhay', '')
s = json.dumps(CD, ensure_ascii=False)
assert 'NhomKhay.' not in s and 'GocX + DoLechKhungPhai -' in s and 'GocY + DoLechKhay -' in s

# 3j. Nền ô: từ màn 4, vật đặt sẵn (CoSan = 1) không có ô nền, để không lộ vật nào là lỗi
NO = ext('Nền ô')
fn, _ = tim(NO, 'DangBiKeo, =, 0', 'Cot, >=, 0')
# Không dùng điều kiện HOẶC trộn vật + số màn: khi vế số màn đúng, GDevelop bỏ chọn hết LinhKien và mọi ô nền dồn về ô (0, 0).
# Tách thành 2 vòng: vật người chơi lắp (CoSan = 0) và vật đặt sẵn (CoSan = 1) chỉ ở màn 0-3.
fn2 = copy.deepcopy(fn)
fn['conditions'].append(C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '0'))
fn2['conditions'] = [C('NumberVariable', 'LevelHienTai', '<=', '3')] + fn2['conditions'] + [C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '1')]
_, dsn = tim(NO, 'DangBiKeo, =, 0', 'CoSan, =, 0'); dsn.insert(dsn.index(fn) + 1, fn2)
for e, _ in tat_ca(NO):
    if 'comment' in e and e['comment'].startswith('Mỗi vật trên bảng'):
        e['comment'] += (' Hai vòng "For each" dưới: vòng 1 cho vật người chơi lắp (CoSan = 0), vòng 2 cho vật đặt sẵn (CoSan = 1) nhưng chỉ ở màn 0-3. Từ màn 4 trở đi, vật đặt sẵn của màn (CoSan = 1, kể cả vật lỗi người chơi phải sửa) không có ô nền, '
                         'để không nhìn ô nền mà biết vật nào là lỗi.')

# 3k. Hiệu ứng: rê chuột lên kí hiệu thì hiện hình thật nhỏ (2 màn sau màn mở kí hiệu)
HU = ext('Hiệu ứng')
HU[0]['events'] += [
    GHI('Rê chuột lên một kí hiệu (pin, công tắc, đèn, điốt) trong 2 màn ngay sau màn mở kí hiệu đó: hiện hình thật nhỏ ở góc trên bên phải của ô để nhớ kí hiệu là vật gì.'),
    EV([], [A('Delete', 'HinhThat', '')]),
    EV([C('StringVariable', 'TrangThaiGame', '=', '"choi"'), C('NumberVariable', 'DangKeo', '=', '0'), C('IsCursorOnObject', 'LinhKien', '', 'yes', ''),
        C('PickNearest', 'LinhKien', 'CursorX()', 'CursorY()', ''), C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1'),
        LOAI('pin', 'den', 'congtac', 'diot'),
        C('BuiltinCommonInstructions::CompareNumbers', 'LevelHienTai - DungCu[LinhKien.Loai].MoKiHieu', '>=', '1'),
        C('BuiltinCommonInstructions::CompareNumbers', 'LevelHienTai - DungCu[LinhKien.Loai].MoKiHieu', '<=', '2')],
       [A('Create', '', 'HinhThat', 'LinhKien.X() + 58', 'LinhKien.Y() - 50', ''), A('SetAnimationName', 'HinhThat', 'LinhKien.Loai'),
        A('SetZOrder', 'HinhThat', '=', '95')])]

# 3l. Màn hướng dẫn: vị trí mới, dây cong thừa thay cho thước nhựa
HD = ext('Màn hướng dẫn')
e, _ = tim(HD, 'TxtBaiHoc'); bo_hanh_dong(e, 'TxtBaiHoc')
e, _ = tim(HD, '"vat_thuoc"', 'SoThuocTrenBang')
e['conditions'] = [C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"day_goc"'), C('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')]
for e, _ in tat_ca(HD):
    for a in e.get('actions', []) + e.get('conditions', []):
        a['parameters'] = [p.replace('SoThuocTrenBang', 'SoDayThuaTrenBang') for p in a['parameters']]
    if 'comment' in e: e['comment'] = e['comment'].replace('còn cái thước nhựa', 'còn dây cong thừa').replace('Đếm thước nhựa', 'Đếm dây cong thừa')
CAU_HD = {'Chào cậu! Tớ là Đóm.': 'Chào cậu! Tớ là Đóm. Giữ chuột vào viên pin trong khay đồ bên phải, rồi kéo nó vào ô nét đứt đang nhấp nháy.',
          'Có cái thước nhựa': 'Đúng rồi! Có một dây cong thừa nằm giữa bảng. Giữ chuột vào cái kìm trong khay đồ, kéo tới dây đó rồi thả ra để gỡ.',
          'Gọn rồi!': 'Gọn rồi! Công tắc đang mở. Chạm vào công tắc để đóng lại.'}
for e, _ in tat_ca(HD):
    for a in e.get('actions', []):
        if a['type']['value'] == 'TextObject::String':
            for dau_cau, cau in CAU_HD.items():
                if dau_cau in a['parameters'][2]: a['parameters'][2] = q(cau)
        if a['type']['value'] == 'Create' and a['parameters'][2:4] == ['846', '480']: a['parameters'][2:4] = ['1036', '562']
        if a['type']['value'] == 'ChangeScaleWidth' and a['parameters'][2] == '1.38': a['parameters'][2] = '2.1'
        if a['type']['value'] == 'ChangeScaleHeight' and a['parameters'][2] == '0.54': a['parameters'][2] = '0.78'


# ---------- 4. scene màn chơi: object, nhóm, biến, vị trí ----------
R = d['resources']['resources']
def tai_nguyen(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def anim(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
        {'hasCustomCollisionMask': False, 'image': tai_nguyen(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
         'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}

BO = ['TxtBaiHoc', 'TxtNhiemVu', 'ChuThichO', 'NutKiHieu', 'KhayNen', 'BongThoai']
NHOM = {'NhomKhungPhai': ['KhungNhiemVu', 'TxtTieuDeKhay', 'TxtKhay', 'TxtKim', 'VienKim', 'TxtMoi'], 'NhomBongThoai': ['TxtThoai'],
        'NhomNutPhai': ['NutKiemTra', 'NutGoiY', 'NutLamLai'], 'NhomOKhay': ['OKhay', 'NutKim']}
VI_TRI = {'TxtTenMan': (40, 14, dict(customSize=True, width=760, height=36)), 'NutChonMan': (1110, 12, {}), 'KhungNhiemVu': (836, 60, {}),
          'TxtTieuDeKhay': (856, 70, dict(customSize=True, width=360, height=30)), 'Dom': (14, 560, dict(customSize=True, width=150, height=135)),
          'TxtThoai': (180, 574, dict(customSize=True, width=830, height=124)), 'NutKiemTra': (1050, 566, {}), 'NutGoiY': (1028, 642, {}),
          'NutLamLai': (1150, 642, {})}
NUT = {'NutKiemTra': 'assets/nut/d10_nut_kiemtra.png', 'NutGoiY': 'assets/nut/d10_nut_goiy.png', 'NutLamLai': 'assets/nut/d10_nut_lamlai.png', 'NutChonMan': 'assets/nut/d10_nut_chonman.png'}

def bo_khoi_cay(nut, ten):
    nut['children'] = [c for c in nut.get('children', []) if c.get('objectName') not in ten]
    for c in nut['children']:
        if 'children' in c: bo_khoi_cay(c, ten)

for L in (l for l in d['layouts'] if l['name'] in CAC_MAN):
    ob = {o['name']: o for o in L['objects']}
    L['objects'] = [o for o in L['objects'] if o['name'] not in BO]
    L['instances'] = [i for i in L['instances'] if i['name'] not in BO]
    bo_khoi_cay(L['objectsFolderStructure'], BO)
    # object mới: chữ "Khay đồ", chữ "MỚI", hình thật nhỏ
    t = copy.deepcopy(ob['TxtKhay']); t['name'] = 'TxtTieuDeKhay'; t['variables'] = [bien('GocX', 0), bien('GocY', 0)]
    t['string'] = t['content']['text'] = 'Khay đồ'; t['characterSize'] = t['content']['characterSize'] = 22
    t['color'] = {'r': 242, 'g': 178, 'b': 51}; t['content']['color'] = '242;178;51'; t['textAlignment'] = t['content']['textAlignment'] = 'left'
    m = copy.deepcopy(ob['TxtKhay']); m['name'] = 'TxtMoi'; m['variables'] = [bien('GocX', 0), bien('GocY', 0)]
    m['string'] = m['content']['text'] = 'MỚI'; m['characterSize'] = m['content']['characterSize'] = 15
    m['color'] = {'r': 255, 'g': 140, 'b': 40}; m['content']['color'] = '255;140;40'; m['textAlignment'] = m['content']['textAlignment'] = 'left'
    m['content']['isOutlineEnabled'] = True; m['content']['outlineColor'] = '40;20;10'
    ht = copy.deepcopy(ob['Dom']); ht['name'] = 'HinhThat'; ht['variables'] = []; ht['behaviors'] = []
    ht['animations'] = [anim('pin', 'assets/manh/pin_1.png'), anim('congtac', 'assets/manh/congtac_0_bat.png'), anim('den', 'assets/manh/den_1.png'),
                        anim('diot', 'assets/o_tam/diot_1.png')]
    L['objects'] += [t, m, ht]
    L['objectsFolderStructure']['children'] += [{'objectName': 'TxtTieuDeKhay'}, {'objectName': 'TxtMoi'}, {'objectName': 'HinhThat'}]
    lk = ob['LinhKien']
    lk['animations'] += [anim('diot_%d' % h, 'assets/o_tam/diot_%d.png' % h) for h in range(4)] + [anim('diot_kh_%d' % h, 'assets/o_tam/diot_kh_%d.png' % h) for h in range(4)]
    lk['variables'].append(bien('CoSan', 0))
    ob['OKhay']['animations'] += [anim('diot', 'assets/o_tam/icon_diot.png'), anim('diot_kh', 'assets/o_tam/icon_diot_kh.png')]
    ob['TheKiHieu']['animations'].append(anim('diot', 'assets/o_tam/the_diot.png'))
    for ten, f in NUT.items():
        ob[ten]['animations'][0]['directions'][0]['sprites'][0]['image'] = tai_nguyen(f)
    th = ob['TxtThoai']; th['characterSize'] = th['content']['characterSize'] = 17
    th['color'] = {'r': 250, 'g': 248, 'b': 255}; th['content']['color'] = '250;248;255'
    th['content']['isShadowEnabled'] = True; th['content']['shadowDistance'] = 2; th['content']['shadowOpacity'] = 200
    tm = ob['TxtTenMan']; tm['characterSize'] = tm['content']['characterSize'] = 26
    ob['TxtKim']['textAlignment'] = ob['TxtKim']['content']['textAlignment'] = 'center'
    # nhóm
    L['objectsGroups'] = [g for g in L['objectsGroups'] if g['name'] != 'NhomKhay']
    for g in L['objectsGroups']:
        if g['name'] in NHOM: g['objects'] = [{'name': x} for x in NHOM[g['name']]]
    # biến scene
    V = {v['name']: v for v in L['variables']}
    for ten, gt in (('DemKhay', 0), ('SoOKhay', 0), ('KhayThem', ''), ('DiotNguoc', 0)) + ((('SoDayThuaTrenBang', 0),) if L['name'] == 'HuongDan' else ()):
        if ten not in V: L['variables'].append(bien(ten, gt))
    V['SoLuongKhay']['children'].append(bien('diot', 0))
    # vị trí
    co = {i['name'] for i in L['instances']}
    for ten in ('TxtTieuDeKhay',):
        if ten not in co: L['instances'].append(inst(ten, 0, 0, 2))
    for i in L['instances']:
        if i['name'] in VI_TRI:
            x, y, them = VI_TRI[i['name']]; i['x'], i['y'] = x, y; i.update(them)
        if i['name'] == 'KhungNhiemVu': i['customSize'] = False; i['zOrder'] = -6

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 10 phần 1')
