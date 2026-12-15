# Giai đoạn 2 - phần engine: thêm loại Manh mới, mở rộng "Kiểm tra mạch", "Biến thành kí hiệu", "Số đo", yêu cầu bật tắt dùng chung.
# Chỉ ghi event Điều kiện - Hành động chuẩn. Chạy: python tools/gd2_engine.py (đọc _x/Dom.gd1-done.json, ghi _x/Dom.gd2-engine.json)
import json, copy, sys
sys.path.insert(0, 'tools')
from gd2_common import *

p = json.load(open(SRC, encoding='utf8'))
X = [e for e in p['externalEvents'] if e['name'] == 'Sự kiện chung các màn'][0]
EV = X['events']
GR = {g['name']: g for g in EV if g.get('name')}


# ============================================================ Khởi tạo
KHO_NEW = ['nguon_kh', 'den', 'den_kh', 'congtac_kh', 'ampe', 'ampe_kh', 'von', 'von_kh']
TXT_KHAY = {'nguon_kh': 'Nguồn (kí hiệu)', 'den': 'Bóng đèn', 'den_kh': 'Đèn (kí hiệu)', 'congtac_kh': 'Công tắc (kh)',
            'ampe': 'Ampe kế', 'ampe_kh': 'Ampe (kí hiệu)', 'von': 'Vôn kế', 'von_kh': 'Vôn (kí hiệu)'}
g0 = GR['Khởi tạo']
init = [e for e in g0['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'SceneJustBegins')][0]
acts = init['actions']
idx = max(i for i, a in enumerate(acts) if a['parameters'][:1] == ['Kho.dinh'])
new_acts = [SETN('Kho.' + k, f'DuLieuLevel[K].Khay.{k}') for k in KHO_NEW]
new_acts += [SETN(v, f'DuLieuLevel[K].{f}') for v, f in [
    ('CoYeuCau', 'CoYeuCau'), ('ChiONetDut', 'ChiONetDut'), ('GoiYVien', 'GoiYVien'), ('CanAmpe', 'CanAmpe'), ('CanVon', 'CanVon'),
    ('CanCongTac', 'CanCongTac'), ('SoSai', 'SoSai')]]
new_acts += [SETS('KhiDat', 'DuLieuLevel[K].KhiDat'), SETS('KhiThang', 'DuLieuLevel[K].KhiThang'), SETS('LoiKH', 'DuLieuLevel[K].LoiKH')]
acts[idx + 1:idx + 1] = new_acts
# ô khay mới, đặt trước event tạo bảng mạch từ External Layout
kids = init['events']
pos = [i for i, e in enumerate(kids) if has_act(e, 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout')][0]
tray = []
for k in KHO_NEW:
    tray.append(E([NV(f'Kho.{k}', '>', '0')], [
        A('Create', '', 'KhayO', 'KhayX', '576', ''),
        A('SetStringObjectVariable', 'KhayO', 'Loai', '=', f'"{k}"'),
        A('SetStringObjectVariable', 'KhayO', 'LoaiManh', '=', f'"{k}"'),
        A('SetAnimationName', 'KhayO', f'"{k}"'),
        A('Create', '', 'TxtKhay', 'KhayX - 8', '662', ''),
        A('SetStringObjectVariable', 'TxtKhay', 'Loai', '=', f'"{k}"'),
        SETN('KhayX', '130', '+')]))
kids[pos:pos] = tray

# ============================================================ Cập nhật cạnh hở: loại mới
g1 = GR['Cập nhật cạnh hở']
fe = [e for e in g1['events'] if e.get('type', '').endswith('ForEach')][0]
fk = fe['events']
# bóng đèn có thể nằm trong khay: cho KhoKey = "den"
for e in find(fk, lambda e: has_act(e, 'SetStringObjectVariable', 'Manh', 'KhoKey', '=', '""')):
    if has_cond(e, 'StringObjectVariable', 'Manh', 'Loai', '=', '"den"'):
        for a in e['actions']:
            if a['parameters'][:3] == ['Manh', 'KhoKey', '=']:
                a['parameters'][3] = '"den"'

POLE_HO = lambda: [
    E([MN('Huong', '=', '0')], [A('SetNumberObjectVariable', 'Manh', 'Ho.tren', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.duoi', '=', '1'),
                                A('SetStringObjectVariable', 'Manh', 'CucCong', '=', '"tren"')]),
    E([MN('Huong', '=', '1')], [A('SetNumberObjectVariable', 'Manh', 'Ho.trai', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.phai', '=', '1'),
                                A('SetStringObjectVariable', 'Manh', 'CucCong', '=', '"phai"')]),
    E([MN('Huong', '=', '2')], [A('SetNumberObjectVariable', 'Manh', 'Ho.tren', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.duoi', '=', '1'),
                                A('SetStringObjectVariable', 'Manh', 'CucCong', '=', '"duoi"')]),
    E([MN('Huong', '=', '3')], [A('SetNumberObjectVariable', 'Manh', 'Ho.trai', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.phai', '=', '1'),
                                A('SetStringObjectVariable', 'Manh', 'CucCong', '=', '"trai"')])]
TWO_HO = lambda a, b: [
    E([MN('Huong', '=', '0')], [A('SetNumberObjectVariable', 'Manh', 'Ho.' + a[0], '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.' + a[1], '=', '1')]),
    E([MN('Huong', '=', '1')], [A('SetNumberObjectVariable', 'Manh', 'Ho.' + b[0], '=', '1'), A('SetNumberObjectVariable', 'Manh', 'Ho.' + b[1], '=', '1')])]
Z = lambda loai, ten, key: [SETS_O('Ten', f'"{ten}"'), SETS_O('KhoKey', f'"{key}"'), A('SetNumberObjectVariable', 'Manh', 'DanDien', '=', '1')]


def SETS_O(v, val): return A('SetStringObjectVariable', 'Manh', v, '=', val)


newtypes = []
for loai, ten in [('nguon_kh', 'Nguồn điện (kí hiệu)'), ('ampe', 'Ampe kế'), ('ampe_kh', 'Ampe kế (kí hiệu)'), ('von', 'Vôn kế'), ('von_kh', 'Vôn kế (kí hiệu)')]:
    newtypes.append(E([LOAI(loai)], Z(loai, ten, loai), POLE_HO()))
newtypes.append(E([LOAI('den_kh')], Z('den_kh', 'Bóng đèn (kí hiệu)', 'den_kh'), TWO_HO(('tren', 'duoi'), ('trai', 'phai'))))
newtypes.append(E([LOAI('congtac_kh')], Z('congtac_kh', 'Công tắc (kí hiệu)', 'congtac_kh'), TWO_HO(('trai', 'phai'), ('tren', 'duoi'))))
newtypes.append(E([LOAI('re_nhanh')], [SETS_O('Ten', '"Điểm rẽ nhánh"'), SETS_O('KhoKey', '""'), A('SetNumberObjectVariable', 'Manh', 'DanDien', '=', '1')], [
    E([MN('Huong', '=', '0')], [A('SetNumberObjectVariable', 'Manh', f'Ho.{e}', '=', '1') for e in ('tren', 'trai', 'phai')]),
    E([MN('Huong', '=', '1')], [A('SetNumberObjectVariable', 'Manh', f'Ho.{e}', '=', '1') for e in ('tren', 'duoi', 'trai')]),
    E([MN('Huong', '=', '2')], [A('SetNumberObjectVariable', 'Manh', f'Ho.{e}', '=', '1') for e in ('tren', 'duoi', 'phai')]),
    E([MN('Huong', '=', '3')], [A('SetNumberObjectVariable', 'Manh', f'Ho.{e}', '=', '1') for e in ('duoi', 'trai', 'phai')])]))
newtypes.append(E([LOAI('o_khoa')], [SETS_O('Ten', '"Ô khóa"'), SETS_O('KhoKey', '""'), A('SetNumberObjectVariable', 'Manh', 'DanDien', '=', '0')]))
fk.extend(newtypes)
# hình theo Loai + Huong
fk.append(CM('Loại mới đổi hình theo tên Loai_Huong; vật đã "biến thành kí hiệu" (KH = 1) dùng hình kí hiệu.'))
fk.append(E([OR(*[LOAI(x) for x in ('nguon_kh', 'ampe', 'ampe_kh', 'von', 'von_kh', 'den_kh', 're_nhanh')])],
            [A('SetAnimationName', 'Manh', 'Manh.Loai + "_" + ToString(Manh.Huong)')]))
fk.append(E([LOAI('o_khoa')], [A('SetAnimationName', 'Manh', '"o_khoa"')]))
fk.append(E([LOAI('congtac_kh'), MN('Bat', '=', '1')], [A('SetAnimationName', 'Manh', '"congtac_kh_" + ToString(Manh.Huong) + "_bat"')]))
fk.append(E([LOAI('congtac_kh'), MN('Bat', '=', '0')], [A('SetAnimationName', 'Manh', '"congtac_kh_" + ToString(Manh.Huong) + "_tat"')]))
fk.append(E([LOAI('den'), MN('KH', '=', '1')], [A('SetAnimationName', 'Manh', '"den_kh_" + ToString(Manh.Huong)')]))
fk.append(E([LOAI('ampe'), MN('KH', '=', '1')], [A('SetAnimationName', 'Manh', '"ampe_kh_" + ToString(Manh.Huong)')]))
fk.append(E([LOAI('von'), MN('KH', '=', '1')], [A('SetAnimationName', 'Manh', '"von_kh_" + ToString(Manh.Huong)')]))
fk.append(E([LOAI('congtac'), MN('KH', '=', '1'), MN('Bat', '=', '1')], [A('SetAnimationName', 'Manh', '"congtac_kh_" + ToString(Manh.Huong) + "_bat"')]))
fk.append(E([LOAI('congtac'), MN('KH', '=', '1'), MN('Bat', '=', '0')], [A('SetAnimationName', 'Manh', '"congtac_kh_" + ToString(Manh.Huong) + "_tat"')]))

# ============================================================ Khay: chữ cho ô mới
g2 = GR['Khay']
fe2 = [e for e in g2['events'] if e.get('type', '').endswith('ForEach') and e.get('object') == 'TxtKhay'][0]
for k, t in TXT_KHAY.items():
    fe2['events'].append(E([C('StringObjectVariable', 'TxtKhay', 'Loai', '=', f'"{k}"')],
                           [A('TextObject::String', 'TxtKhay', '=', f'"{t} ×" + ToString(Kho[KhoaKho])')]))

# ============================================================ Kéo thả
g4 = GR['Kéo thả']
# chỉ thả vào ô nét đứt: theo dữ liệu level (L1-L3 và L11)
for e in find(g4['events'], lambda e: True):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'NumberVariable' and c['parameters'][:3] == ['LevelHienTai', '<=', '3']:
            c['parameters'] = ['ChiONetDut', '=', '1']
        if c['type']['value'] == 'NumberVariable' and c['parameters'][:3] == ['LevelHienTai', '>=', '4']:
            c['parameters'] = ['ChiONetDut', '=', '0']
# công tắc bấm được cả khi có sẵn (khóa), và công tắc kí hiệu
tog = [e for e in g4['events'] if e.get('type', '').endswith('Standard') and has_act(e, 'SetNumberObjectVariable', 'Manh', 'Bat', '=', '1 - Manh.Bat')][0]
tog['conditions'] = [c for c in tog['conditions'] if not (c['type']['value'] in ('NumberObjectVariable', 'StringObjectVariable') and c['parameters'][1] in ('Khoa', 'Loai'))]
tog['conditions'].append(LOAI_OR('congtac', 'congtac_kh'))
# vật khóa lắc khi bấm, trừ công tắc
shake = [e for e in g4['events'] if e.get('type', '').endswith('Standard') and has_act(e, 'ResetObjectTimer', 'Manh', '"lac"')
         and has_cond(e, 'MouseButtonPressed')][0]
shake['conditions'] += [MS('Loai', '!=', '"congtac"'), MS('Loai', '!=', '"congtac_kh"')]
# kí hiệu công tắc đúng hình ngay khi vừa nhấc ra khỏi khay
sd = [e for e in g4['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberVariable', 'ChoKeo', '=', '1')
      and has_act(e, 'Create', '', 'Manh')][0]
sd['events'].append(E([LOAI('congtac_kh')], [A('SetAnimationName', 'Manh', '"congtac_kh_" + ToString(Manh.Huong) + "_tat"')]))
# biến thành kí hiệu "khi đặt"
drop = [e for e in find(g4['events'], lambda e: has_act(e, 'SetXY', 'Manh', '=', '40 + 96 * OX', '=', '60 + 96 * OY'))][0]
drop['events'].append(E([SV('KhiDat', '!=', '""'), MS('Loai', '=', 'KhiDat'), MN('KH', '=', '0'), MN('BienKH', '=', '0')], [
    A('SetNumberObjectVariable', 'Manh', 'BienKH', '=', '1'),
    A('Tween::TweenBehavior::AddObjectScaleTween3', 'Manh', 'Tween', '"thu"', '0.01', '"easeInQuad"', '0.25', 'no', 'yes'),
    A('TextObject::String', 'TxtThoai', '=', 'LoiKH')]))

# ============================================================ Xoay
g5 = GR['Xoay']
rot = [e for e in g5['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'IsCursorOnObject', 'Manh')][0]
rot['events'] += [
    E([MN('Khoa', '=', '0'), LOAI_OR('den_kh', 'congtac_kh')],
      [A('SetNumberObjectVariable', 'Manh', 'Huong', '=', 'mod(Manh.Huong + 1, 2)'), A('SetNumberObjectVariable', 'Manh', 'CanCapNhat', '=', '1'), SETN('TatDen', '1')]),
    E([MN('Khoa', '=', '0'), LOAI_OR('nguon_kh', 'ampe', 'ampe_kh', 'von', 'von_kh')],
      [A('SetNumberObjectVariable', 'Manh', 'Huong', '=', 'mod(Manh.Huong + 1, 4)'), A('SetNumberObjectVariable', 'Manh', 'CanCapNhat', '=', '1'), SETN('TatDen', '1')]),
]

# ============================================================ Gợi ý
g6 = GR['Gợi ý và nút bấm']
for e in find(g6['events'], lambda e: True):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'NumberVariable' and c['parameters'][:3] == ['LevelHienTai', '>=', '4']:
            c['parameters'] = ['GoiYVien', '=', '1']

# ============================================================ Phím test
g7 = GR['Phím test']
f3 = [e for e in g7['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'KeyReleased', '', 'F3')][0]
f3['conditions'] = [c for c in f3['conditions'] if not (c['type']['value'] == 'NumberVariable' and c['parameters'][0] == 'LevelHienTai')]
f3['conditions'].append(NV('SoSai', '>', '0'))
for e in find(f3['events'], lambda e: has_act(e, 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout')):
    e['actions'] = [A('BuiltinExternalLayouts::CreateObjectsFromExternalLayout', '', 'K + "_Sai" + ToString(1 + mod(LanSai, SoSai))', '0', '0', '0')
                    if a['type']['value'] == 'BuiltinExternalLayouts::CreateObjectsFromExternalLayout' else a for a in e['actions']]
    e['actions'].append(SETN('LanSai', '1', '+'))
    for a in e['actions']:
        if a['type']['value'] == 'TextObject::String':
            a['parameters'][2] = '"[Phím test F3] Đã lắp lời giải sai số " + ToString(LanSai) + " / " + ToString(SoSai) + ". Bấm Kiểm tra."'
f2 = [e for e in g7['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'KeyReleased', '', 'F2')][0]
f2['events'].append(E([OR(LOAI('congtac'), LOAI('congtac_kh')), MN('Khoa', '=', '1')],
                      [A('SetNumberObjectVariable', 'Manh', 'Bat', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'CanCapNhat', '=', '1')]))

# ============================================================ Đèn
g8 = GR['Đèn']
for e in g8['events']:
    if e.get('type', '').endswith('Standard') and has_act(e, 'Delete', 'Quang'):
        e['actions'].append(A('Delete', 'TxtSoDo', ''))

# ============================================================ Kiểm tra mạch
g9 = GR['Kiểm tra mạch']
big = [e for e in g9['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberVariable', 'YeuCauKiemTra', '=', '1')][0]
big['actions'] += [SETN(v, '0') for v in ['NguonX', 'NguonY', 'VonChinh', 'CoAmpe', 'CoVon', 'AmpeNguoc', 'VonNguoc', 'NhanhHo', 'NhanhE5', 'NhanhE3',
                                          'NSoRe', 'NhX0', 'NhY0', 'NhX1', 'NhY1']] + [SETS(v, '""') for v in ['NhC0', 'NhC1', 'TT2']]
walk_ev = [e for e in big['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'StringVariable', 'KetQua', '=', '""')
           and any(k.get('type', '').endswith('While') for k in e['events'])][0]
wk = walk_ev['events']

# --- nguồn xuất phát: ưu tiên vật nguồn có sẵn (khóa); nếu không có thì vật nguồn đặt vào
start = [e for e in wk if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberVariable', 'CoHop', '=', '0') and has_cond(e, 'StringObjectVariable', 'Manh', 'Loai', '=', '"pin"')][0]
si = wk.index(start)
start['conditions'] = [c for c in start['conditions'] if c['type']['value'] != 'StringObjectVariable']
start['conditions'] += [LOAI_OR('pin', 'nguon_kh'), MN('Khoa', '=', '1')]
start['actions'] += [SETN('NguonX', 'Manh.Cot'), SETN('NguonY', 'Manh.Hang')]
start2 = copy.deepcopy(start)
start2['conditions'] = [c for c in start2['conditions'] if not (c['type']['value'] == 'NumberObjectVariable' and c['parameters'][1] == 'Khoa')]
start2['conditions'].append(NV('TimThay', '=', '0'))
wk.insert(si + 1, start2)

wh = [e for e in wk if e.get('type', '').endswith('While')][0]
wi = wk.index(wh)
wl = wh['events']
pick = [e for e in wl if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberObjectVariable', 'Manh', 'Cot', '=', 'X')][0]
pk = pick['events']
src = [e for e in pk if has_cond(e, 'StringObjectVariable', 'Manh', 'Loai', '=', '"pin"') and has_cond(e, 'StringVariable', 'TrangThai', '=', '"di"')][0]
src['conditions'] = [c for c in src['conditions'] if c['type']['value'] != 'StringObjectVariable'] + [LOAI_OR('pin', 'nguon_kh')]
# các event 'vào đúng cạnh cực của nguồn xuất phát' chỉ chạy khi chưa bị đánh dấu THUA_NGUON
for k in src['events']:
    if k.get('type', '').endswith('Standard') and has_cond(k, 'NumberVariable', 'CoHop', '=', '0') and has_cond(k, 'StringObjectVariable', 'Manh', 'CucCong'):
        k['conditions'].append(SV('TrangThai', '=', '"di"'))
# nguồn thứ hai trên mạch (khi nguồn xuất phát không phải là chính nó)
src['events'].insert(0, E([SV('TrangThai', '=', '"di"'), NV('CoHop', '=', '0'), OR(NV('X', '!=', 'NguonX'), NV('Y', '!=', 'NguonY'))],
                          [SETS('TrangThai', '"THUA_NGUON"')] + LOI()))
# --- loại mới gặp trên mạch chính, đặt trước "Tìm cạnh đi ra"
ci = [i for i, e in enumerate(pk) if 'comment' in e and 'cạnh đi ra' in e['comment']][0]
DI = SV('TrangThai', '=', '"di"')
main_new = [
    CM('Ampe kế trên mạch chính: vào đúng cạnh CucCong thì đo được (CoAmpe), sai thì kim quay ngược (E9).'),
    E([DI, LOAI_OR('ampe', 'ampe_kh'), MS('CucCong', '=', 'VaoTu')], [SETN('CoAmpe', '1')]),
    E([DI, LOAI_OR('ampe', 'ampe_kh'), MS('CucCong', '!=', 'VaoTu')], [SETN('AmpeNguoc', '1')] + LOI()),
    CM('Vôn kế mắc nối tiếp trên mạch chính: coi như không cho dòng điện chạy qua (E7).'),
    E([DI, LOAI_OR('von', 'von_kh')], [SETN('VonChinh', '1')] + LOI()),
    E([DI, LOAI('re_nhanh'), MS('CanhNhanh', '=', 'VaoTu')], [SETS('TrangThai', '"E1"')] + LOI()),
    CM('Điểm rẽ nhánh: ghi lại điểm rẽ gặp trước (NhX0) và gặp sau (NhX1) cùng cạnh dẫn vào nhánh đo.'),
    E([DI, LOAI('re_nhanh')], [SETN('NSoRe', '1', '+')], [
        E([NV('NSoRe', '=', '1')], [SETN('NhX0', 'X'), SETN('NhY0', 'Y'), SETS('NhC0', 'Manh.CanhNhanh')]),
        E([NV('NSoRe', '=', '2')], [SETN('NhX1', 'X'), SETN('NhY1', 'Y'), SETS('NhC1', 'Manh.CanhNhanh')])]),
]
pk[ci:ci] = main_new
# --- đèn kí hiệu tính là đèn; công tắc kí hiệu tính là công tắc
for e in pk:
    if not e.get('type', '').endswith('Standard'): continue
    if has_act(e, 'SetNumberVariable', 'CoDen', '=', '1') and has_cond(e, 'StringObjectVariable', 'Manh', 'Loai', '=', '"den"'):
        e['conditions'] = [c for c in e['conditions'] if c['type']['value'] != 'StringObjectVariable'] + [LOAI_OR('den', 'den_kh')]
    if has_act(e, 'SetNumberVariable', 'CoCongTac', '=', '1') and has_cond(e, 'StringObjectVariable', 'Manh', 'Loai', '=', '"congtac"'):
        e['conditions'] = [c for c in e['conditions'] if c['type']['value'] != 'StringObjectVariable'] + [LOAI_OR('congtac', 'congtac_kh')]
# --- chọn cạnh đi ra: bỏ qua CanhNhanh của điểm rẽ
for e in pk:
    for c in e.get('conditions', []):
        pass
for edge in ('tren', 'duoi', 'trai', 'phai'):
    for e in pk:
        if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberObjectVariable', 'Manh', f'Ho.{edge}', '=', '1') and has_cond(e, 'StringVariable', 'VaoTu', '!=', f'"{edge}"') \
                and has_act(e, 'SetStringVariable', 'RaTu', '=', f'"{edge}"'):
            e['conditions'].append(MS('CanhNhanh', '!=', f'"{edge}"'))

# --- đi nhánh đo
def cell_step(var, edge_src='NhC0'):
    return [E([SV(var, '=', '"tren"')], [SETN('Y', '1', '-'), SETS('VaoTu', '"duoi"')]),
            E([SV(var, '=', '"duoi"')], [SETN('Y', '1', '+'), SETS('VaoTu', '"tren"')]),
            E([SV(var, '=', '"trai"')], [SETN('X', '1', '-'), SETS('VaoTu', '"phai"')]),
            E([SV(var, '=', '"phai"')], [SETN('X', '1', '+'), SETS('VaoTu', '"trai"')])]


TT = SV('TT2', '=', '"di"')
nh_pick = []
for edge in ('tren', 'duoi', 'trai', 'phai'):
    nh_pick.append(E([TT, C('NumberObjectVariable', 'Manh', f'Ho.{edge}', '=', '0'), SV('VaoTu', '=', f'"{edge}"')], [SETN('NhanhHo', '1'), SETS('TT2', '"ho"')]))
nh_pick += [
    E([TT, MN('DanDien', '=', '0')], [SETN('NhanhHo', '1'), SETS('TT2', '"ho"')]),
    E([TT, LOAI_OR('von', 'von_kh'), MS('CucCong', '=', 'VaoTu')], [SETN('CoVon', '1')]),
    E([TT, LOAI_OR('von', 'von_kh'), MS('CucCong', '!=', 'VaoTu')], [SETN('VonNguoc', '1')] + LOI()),
    E([TT, LOAI_OR('ampe', 'ampe_kh')], [SETN('NhanhE5', '1')] + LOI()),
]
for edge in ('tren', 'duoi', 'trai', 'phai'):
    nh_pick.append(E([TT, C('NumberObjectVariable', 'Manh', f'Ho.{edge}', '=', '1'), SV('VaoTu', '!=', f'"{edge}"'), MS('CanhNhanh', '!=', f'"{edge}"')],
                     [SETS('RaTu', f'"{edge}"')]))
nh_loop = [
    E([], [SETN('Buoc', '1', '+'), SETN('TimThay', '0'), SETS('RaTu', '""')]),
    CM('Tới điểm rẽ sau: đạt khi vào đúng cạnh CanhNhanh của nó.'),
    E([TT, NV('X', '=', 'NhX1'), NV('Y', '=', 'NhY1')], [SETN('TimThay', '1')], [
        E([SV('VaoTu', '=', 'NhC1')], [SETS('TT2', '"xong"')]),
        E([TT], [SETN('NhanhHo', '1'), SETS('TT2', '"ho"')])]),
    E([TT, NV('TimThay', '=', '0'), MN('Cot', '=', 'X'), MN('Hang', '=', 'Y')], [SETN('TimThay', '1')], nh_pick),
    E([TT, NV('TimThay', '=', '0')], [SETN('NhanhHo', '1'), SETS('TT2', '"ho"')]),
]
for edge, (dx, vao) in {'tren': ('Y', 'duoi'), 'duoi': ('Y', 'tren'), 'trai': ('X', 'phai'), 'phai': ('X', 'trai')}.items():
    op = '-' if edge in ('tren', 'trai') else '+'
    nh_loop.append(E([TT, SV('RaTu', '=', f'"{edge}"')], [SETN(dx, '1', op), SETS('VaoTu', f'"{vao}"')]))
nh_loop.append(E([TT, SV('RaTu', '=', '""')], [SETN('NhanhHo', '1'), SETS('TT2', '"ho"')]))
nhanh = E([SV('TrangThai', '=', '"kin"'), NV('NSoRe', '>=', '2')], [SETS('TT2', '"di"'), SETN('Buoc', '0'), SETN('X', 'NhX0'), SETN('Y', 'NhY0')],
          cell_step('NhC0') + [WHILE([TT, NV('Buoc', '<', '60')], nh_loop),
                               E([SV('TT2', '!=', '"xong"')], [SETN('CoVon', '0'), SETN('NhanhHo', '1')]),
               E([SV('TT2', '=', '"xong"'), NV('CoVon', '=', '0'), NV('VonNguoc', '=', '0')], [SETN('NhanhE3', '1')])])
wk.insert(wi + 1, CM('Đi nhánh đo (chỉ khi mạch chính đã kín và có hai điểm rẽ): từ cạnh CanhNhanh của điểm rẽ đầu tới điểm rẽ sau.'))
wk.insert(wi + 2, nhanh)

# --- xét kết quả
kin = [e for e in wk if e.get('type', '').endswith('Standard') and has_cond(e, 'StringVariable', 'TrangThai', '=', '"kin"')
       and any(has_act(k, 'SetStringVariable', 'KetQua', '=', '"E3"') for k in e.get('events', []))][0]
ki = kin['events']
e3_old = [e for e in ki if has_act(e, 'SetStringVariable', 'KetQua', '=', '"E3"')][0]
ki.remove(e3_old)
ki.insert(0, E([SV('KetQua', '=', '""'), NV('VonChinh', '=', '1')], [SETS('KetQua', '"E7"')]))
ki.insert(1, E([SV('KetQua', '=', '""'), NV('NhanhE5', '=', '1')], [SETS('KetQua', '"E5"')]))
ki.insert(2, E([SV('KetQua', '=', '""'), NV('CoDen', '=', '0'), NV('LedNguoc', '=', '0')], [SETS('KetQua', '"E3"')]))
ki.insert(3, E([SV('KetQua', '=', '""'), NV('NhanhE3', '=', '1')], [SETS('KetQua', '"E3"')]))
oki = [i for i, e in enumerate(ki) if has_act(e, 'SetStringVariable', 'KetQua', '=', '"OK"')][0]
ki[oki:oki] = [
    E([SV('KetQua', '=', '""'), OR(NV('AmpeNguoc', '=', '1'), NV('VonNguoc', '=', '1'))], [SETS('KetQua', '"E9"')]),
]
sw = [i for i, e in enumerate(ki) if has_act(e, 'SetStringVariable', 'KetQua', '=', '"SW_OFF"')][0]
oki = [i for i, e in enumerate(ki) if has_act(e, 'SetStringVariable', 'KetQua', '=', '"OK"')][0]
ki[oki:oki] = [
    E([SV('KetQua', '=', '""'), NV('CanAmpe', '=', '1'), NV('CoAmpe', '=', '0')], [SETS('KetQua', '"CAN_AMPE"')]),
    E([SV('KetQua', '=', '""'), NV('CanVon', '=', '1'), NV('CoVon', '=', '0')], [SETS('KetQua', '"CAN_VON"')]),
    E([SV('KetQua', '=', '""'), NV('CanCongTac', '=', '1'), NV('CoCongTac', '=', '0')], [SETS('KetQua', '"CAN_CONGTAC"')]),
]
# thứ tự đúng: E9 phải đứng sau E4 và trước SW_OFF
e9 = [e for e in ki if has_act(e, 'SetStringVariable', 'KetQua', '=', '"E9"')][0]
ki.remove(e9)
swi = [i for i, e in enumerate(ki) if has_act(e, 'SetStringVariable', 'KetQua', '=', '"SW_OFF"')][0]
ki.insert(swi, e9)
# THUA_NGUON
tn = [e for e in walk_ev['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'StringVariable', 'TrangThai', '=', '"PIN_THUA"')][0]
ti = walk_ev['events'].index(tn)
walk_ev['events'].insert(ti + 1, E([SV('TrangThai', '=', '"THUA_NGUON"')], [SETS('KetQua', '"THUA_NGUON"')]))

# ============================================================ Thông báo kết quả
g10 = GR['Thông báo kết quả']
hk = [e for e in g10['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'NumberVariable', 'HienKetQua', '=', '1')][0]
hs = hk['events']
OKC = [NV('ChayNgam', '=', '0')]
MSG = {'THUA_NGUON': 'Mạch đã có nguồn rồi, không cần thêm nguồn nữa.',
       'E5': 'Ampe kế không được mắc song song với đèn. Ampe kế phải nằm nối tiếp trên đường dây chính.',
       'E7': 'Vôn kế đang mắc nối tiếp nên đèn không sáng. Vôn kế phải mắc song song với bóng đèn.',
       'E9': 'Đồng hồ bị mắc ngược, kim quay ngược rồi. Chốt + phải nối về phía cực + của nguồn.',
       'CAN_AMPE': 'Đèn sáng rồi, nhưng nhiệm vụ là đo cường độ dòng điện. Lắp ampe kế vào mạch nhé.',
       'CAN_VON': 'Vôn kế chưa nối vào hai đầu bóng đèn.',
       'CAN_CONGTAC': 'Mạch chạy rồi, nhưng chưa có công tắc để bật tắt.'}
ins = [i for i, e in enumerate(hs) if 'comment' in e and 'viền đỏ' in e['comment']][0]
hs[ins:ins] = [E(OKC + [SV('KetQua', '=', f'"{k}"')], [A('TextObject::String', 'TxtThoai', '=', f'"{v}"')]) for k, v in MSG.items()]
# yêu cầu bật tắt dùng chung (L5, L8, L15) theo dữ liệu CoYeuCau
for e in find(hs, lambda e: True):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'NumberVariable' and c['parameters'][:3] == ['LevelHienTai', '=', '5']:
            c['parameters'] = ['CoYeuCau', '=', '1']
        if c['type']['value'] == 'NumberVariable' and c['parameters'][:3] == ['LevelHienTai', '<', '5']:
            c['parameters'] = ['CoYeuCau', '=', '0']
    for a in e.get('actions', []):
        if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai':
            s = a['parameters'][2]
            if s.startswith('"Sáng quá, tớ chói mắt'): a['parameters'][2] = 'DuLieuLevel[K].YcTat'
            if s.startswith('"Giờ bật lại để tớ đọc'): a['parameters'][2] = 'DuLieuLevel[K].YcBat'
            if s.startswith('"Tuyệt! Giờ tớ tự bật'): a['parameters'][2] = 'DuLieuLevel[K].YcXong'
# Quầng sáng cũng cho đèn kí hiệu
for e in find(hs, lambda e: has_act(e, 'Create', '', 'Quang')):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'BuiltinCommonInstructions::Or':
            c['subInstructions'].append(LOAI('den_kh'))
# số đo, biến thành kí hiệu khi thắng
hs.append(CM('Số đo: mạch đúng thì ampe kế hiện 0,3 A và vôn kế hiện 3 V; công tắc mở thì hiện 0 A và 0 V.'))
for ketqua, a_txt, v_txt in [('OK', '0,3 A', '3 V'), ('SW_OFF', '0 A', '0 V')]:
    hs.append({'type': 'BuiltinCommonInstructions::ForEach', 'object': 'Manh', 'conditions': [SV('KetQua', '=', f'"{ketqua}"'), LOAI_OR('ampe', 'ampe_kh')],
               'actions': [A('Create', '', 'TxtSoDo', 'Manh.X() + 48', 'Manh.Y() + 4 + 62 * max(0, 1 - Manh.Hang)', ''), A('TextObject::String', 'TxtSoDo', '=', f'"{a_txt}"'),
                           A('SetZOrder', 'TxtSoDo', '=', '6')], 'events': []})
    hs.append({'type': 'BuiltinCommonInstructions::ForEach', 'object': 'Manh', 'conditions': [SV('KetQua', '=', f'"{ketqua}"'), LOAI_OR('von', 'von_kh')],
               'actions': [A('Create', '', 'TxtSoDo', 'Manh.X() + 48', 'Manh.Y() + 4 + 62 * max(0, 1 - Manh.Hang)', ''), A('TextObject::String', 'TxtSoDo', '=', f'"{v_txt}"'),
                           A('SetZOrder', 'TxtSoDo', '=', '6')], 'events': []})
hs.append(CM('Biến thành kí hiệu "khi thắng": Tween thu nhỏ, đổi hình, phóng lại (xem group Biến thành kí hiệu).'))
hs.append(E([SV('KetQua', '=', '"OK"'), SV('KhiThang', '=', '"hoppin"')], [
    A('SetNumberObjectVariable', 'HopPin', 'BienKH', '=', '1'),
    A('Tween::TweenBehavior::AddObjectScaleTween3', 'HopPin', 'Tween', '"thu"', '0.01', '"easeInQuad"', '0.25', 'no', 'yes'),
    A('TextObject::String', 'TxtThoai', '=', 'LoiKH')]))
for loai in ('ampe', 'von'):
    hs.append({'type': 'BuiltinCommonInstructions::ForEach', 'object': 'Manh',
               'conditions': [SV('KetQua', '=', '"OK"'), SV('KhiThang', '=', f'"{loai}"'), LOAI(loai), MN('KH', '=', '0')],
               'actions': [A('SetNumberObjectVariable', 'Manh', 'BienKH', '=', '1'),
                           A('Tween::TweenBehavior::AddObjectScaleTween3', 'Manh', 'Tween', '"thu"', '0.01', '"easeInQuad"', '0.25', 'no', 'yes'),
                           A('TextObject::String', 'TxtThoai', '=', 'LoiKH')], 'events': []})

# ============================================================ Thắng: 15 màn
g11 = GR['Thắng']
# nút Chọn màn trên bảng thắng: thả chuột trên nút thì về màn chọn level
if not any(e.get('type', '').endswith('Standard') and has_cond(e, 'IsCursorOnObject', 'NutChonManBang') for e in g11['events']):
    g11['events'].append(E([SV('TrangThaiGame', '=', '"thang"'), C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutChonManBang', '', 'yes', '')],
                           [A('Scene', '', '"ChonLevel"', '')]))
for e in find(g11['events'], lambda e: True):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'NumberVariable' and c['parameters'][0] == 'LevelHienTai' and c['parameters'][2] == '5':
            c['parameters'][2] = '15'

# ============================================================ Biến thành kí hiệu (Tween)
bien = G('Biến thành kí hiệu', [
    CM('Dùng behavior Tween: thu nhỏ về gần 0 trong 0,25 giây, đổi sang hình kí hiệu, phóng lại 1 trong 0,25 giây. '
       'BienKH: 1 đang thu nhỏ, 2 đang phóng, 3 xong. KH = 1 nghĩa là vật đã thành kí hiệu (hình do group Cập nhật cạnh hở chọn).'),
    E([MN('BienKH', '=', '1'), C('Tween::HasFinished', 'Manh', 'Tween', '"thu"')],
      [A('SetNumberObjectVariable', 'Manh', 'KH', '=', '1'), A('SetNumberObjectVariable', 'Manh', 'CanCapNhat', '=', '1'),
       A('SetNumberObjectVariable', 'Manh', 'BienKH', '=', '2'),
       A('Tween::TweenBehavior::AddObjectScaleTween3', 'Manh', 'Tween', '"phong"', '1', '"easeOutBack"', '0.25', 'no', 'yes')]),
    E([MN('BienKH', '=', '2'), C('Tween::HasFinished', 'Manh', 'Tween', '"phong"')], [A('SetNumberObjectVariable', 'Manh', 'BienKH', '=', '3')]),
    CM('Hộp pin (màn 6): thu nhỏ, đổi sang kí hiệu nguồn phủ 3 ô, xoá ba viên pin, phóng lại.'),
    E([C('NumberObjectVariable', 'HopPin', 'BienKH', '=', '1'), C('Tween::HasFinished', 'HopPin', 'Tween', '"thu"')],
      [A('SetAnimationName', 'HopPin', '"kh"'), A('SetNumberObjectVariable', 'HopPin', 'BienKH', '=', '2'),
       A('Tween::TweenBehavior::AddObjectScaleTween3', 'HopPin', 'Tween', '"phong"', '1', '"easeOutBack"', '0.25', 'no', 'yes')]),
    CM('Ba viên pin trong hộp biến mất cùng lúc hộp đổi hình (chỉ xóa pin ở cột 1).'),
    E([C('NumberObjectVariable', 'HopPin', 'BienKH', '=', '2'), LOAI('pin'), MN('Cot', '=', '1')], [A('Delete', 'Manh', '')]),
    E([C('NumberObjectVariable', 'HopPin', 'BienKH', '=', '2'), C('Tween::HasFinished', 'HopPin', 'Tween', '"phong"')],
      [A('SetNumberObjectVariable', 'HopPin', 'BienKH', '=', '3')]),
])
EV[:] = [g for g in EV if g.get('name') != 'Biến thành kí hiệu']
EV.append(bien)

json.dump(p, open('_x/Dom.gd2-engine.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('engine ok')
