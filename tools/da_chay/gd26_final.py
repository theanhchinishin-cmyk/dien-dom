# Đợt 26 (13/12): áp file "Final_20_Level_Điện_Đóm.xlsx" của nhóm (bản demo Điện-Đóm_Demo.html chỉ để tham khảo luật).
# Dữ liệu: tools/excel_15_level.py -> tools/noidung/man_moi.py. Người dùng chốt (13/12): giữ điều khiển của game (kéo thả, chuột phải
# xoay, chỉ gỡ bằng kìm); băng chuyền dùng khung khay có sẵn; gợi ý kiểu demo; bỏ màn hướng dẫn; thêm thẻ giới thiệu đồ mới, âm thanh to hơn.
#  1. Dữ liệu 20 màn (đề mới màn 1, 2, 3, 5) + trường mới: ThoiGian (số giây ★2), KhongXoay (câu Đóm nói, màn 1 và 5), CoKim (từ màn 3),
#     BangChuyen / BangVoTan / DoBang (màn 5, 10, 15), DemNguoc (màn 8), DungHet (luật dùng khay), TheGioiThieu (thẻ đồ mới).
#  2. Bỏ màn hướng dẫn: nút CHƠI vào thẳng bản đồ, bỏ nút HƯỚNG DẪN trên bản đồ (scene HuongDan vẫn giữ trong file, không còn đường vào).
#  3. Sao: ★1 qua màn, ★2 qua màn trong ThoiGian giây (đồng hồ chạy ngầm khi đang chơi), ★3 không dùng Gợi ý.
#  4. Màn 8: đồng hồ đếm ngược hiện trên màn hình (TxtDongHo); hết giờ vẫn chơi tiếp, chỉ mất ★2.
#  5. Gợi ý (mọi màn 1 lần): tìm ô đầu tiên khác đáp án (đọc hàng trên xuống, trái sang), khung VienGoiY nháy ở ô đó,
#     hiện mờ mảnh đúng (BongGoiY) 2,2 giây, Đóm nói ô đó cần gì. Phần dò ô viết bằng một khối JavaScript cho gọn.
#  6. Màn 1, 5 không xoay được (Đóm nói lý do); kìm chỉ có từ màn 3.
#  7. Luật dùng khay khi bấm Kiểm tra: DungHet = tat_ca (màn 1-4, 6, 17-20) phải lắp hết đồ của khay gốc;
#     linh_kien (màn 7-16) phải lắp hết nguồn, công tắc, điốt, LED của khay. Mảnh gỡ ra từ bảng không bắt buộc lắp lại.
#  8. Băng chuyền (màn 5, 10, 15): khay thành một cột dọc, đồ chạy vòng xuống dưới; kìm đứng yên bên cạnh. Màn 5 chở dây quay sẵn
#     hướng, chạy mãi không hết; màn 10, 15 chở đúng đồ của khay, lấy món nào món đó rời băng, gỡ về thì món đó lên lại băng.
#  9. Thẻ giới thiệu đồ mới (kìm 3, công tắc 6, LED 7, điốt 9; hình assets/kyhieu/gt_*.png do tools/gd26_the_gioi_thieu.py dựng),
#     mỗi lần mở game chỉ hiện một lần.
# 10. Âm thanh to hơn: tiếng hiệu ứng 60-70 -> 100, nhạc nền 35 -> 60.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd26_final.py   rồi   python -I -X utf8 tools/ap_loi_thoai.py
import json, uuid, copy, shutil, sys
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, SO_TAY

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(x['name'] == 'Băng chuyền' for x in d['externalEvents']), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot26.json')
CAC_MAN = ['Level%d' % i for i in range(1, 21)]

def C(t, *p, inv=False):
    c = {'type': {'value': t}, 'parameters': list(p)}
    if inv: c['type']['inverted'] = True
    return c
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def OR(*s): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(s)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def REP(expr, a=(), s=()): return {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': expr, 'conditions': [], 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def JS(code): return {'type': 'BuiltinCommonInstructions::JsCode', 'inlineCode': code, 'parameterObjects': '', 'useStrict': True, 'eventsSheetExpanded': False}
def LINK(t): return {'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': t, 'actions': []}
def SO(a, op, b): return C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
def CHU(a, op, b): return C('BuiltinCommonInstructions::CompareStrings', a, op, b)
def NV(n, op, v): return C('NumberVariable', n, op, v)
def SV(n, op, v): return C('StringVariable', n, op, v)
def setN(n, v, op='='): return A('SetNumberVariable', n, op, v)
def setS(n, v): return A('SetStringVariable', n, '=', v)
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)
def duyet(evs):
    for e in evs: yield e; yield from duyet(e.get('events', []))
def bien(ten, gt):
    if isinstance(gt, dict): return {'name': ten, 'type': 'structure', 'children': [bien(k, v) for k, v in gt.items()]}
    if isinstance(gt, (list, tuple)): return {'name': ten, 'type': 'array', 'children': [bien('', v) for v in gt]}
    if isinstance(gt, bool): return {'name': ten, 'type': 'number', 'value': int(gt)}
    if isinstance(gt, str): return {'name': ten, 'type': 'string', 'value': gt}
    return {'name': ten, 'type': 'number', 'value': gt}
def dat_bien(ds, ten, gt):
    for i, v in enumerate(ds):
        if v['name'] == ten: ds[i] = bien(ten, gt); return
    ds.append(bien(ten, gt))
def inst(ten, x, y, z, bien_dau=()):
    return {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'width': 0,
            'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': list(bien_dau)}
R = d['resources']['resources']
def tai_nguyen(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def them_anim(obj, ten, f):
    mau = copy.deepcopy(obj['animations'][0]); mau['name'] = ten
    mau['directions'][0]['sprites'] = [dict(copy.deepcopy(mau['directions'][0]['sprites'][0]), image=tai_nguyen(f))]
    obj['animations'] = [a for a in obj['animations'] if a['name'] != ten] + [mau]

# ---------- 1. biến toàn cục, dữ liệu 20 màn ----------
G = {v['name']: v for v in d['variables']}
if not any(c['name'] == 'kim' for c in G['DungCu']['children']):
    G['DungCu']['children'].append(bien('kim', {'Ten': 'Kìm', 'LoaiVat': 'kim', 'IconKiHieu': '', 'MoKiHieu': 99}))
dat_bien(d['variables'], 'TheGTDaXem', {})
dat_bien(d['variables'], 'SoTayTrang', [{'Ma': t['Ma'], 'Ten': t['Ten'], 'MoKhoa': t['MoKhoa'], 'KiHieu': t['KiHieu'], 'MoTa': t['MoTa'],
                                          'GhiChu': [{'Man': m, 'Cau': c} for m, c in t['GhiChu']]} for t in SO_TAY])
TRANG = {t['Ma']: i for i, t in enumerate(SO_TAY)}
def trang_so_tay(n):
    sau = MAN.get(n + 1, {}).get('Moi')
    if sau in TRANG: return TRANG[sau]
    for t in SO_TAY:
        if any(m == n for m, _ in t['GhiChu']): return TRANG[t['Ma']]
    return -1
DL = G['DuLieuLevel']
KHAY_RONG = {c['name']: 0 for c in G['DungCu']['children']}
mau = next(c for c in DL['children'] if c['name'] == 'L15')
THU_TU = [c['name'] for c in mau['children']]
MOI_TRUONG = ['ThoiGian', 'KhongXoay', 'CoKim', 'BangChuyen', 'BangVoTan', 'DoBang', 'DemNguoc', 'DungHet', 'TheGioiThieu']
for n, m in MAN.items():
    L = {'BaiHoc': m['Ten'], 'BienKiHieuKhiDat': '', 'BienKiHieuKhiThang': '', 'CanAmpe': 0, 'CanCongTac': 0, 'CanVon': 0,
         'ChiThaONetDut': 0, 'CoHopPin': 0, 'CoYeuCauBatTat': 0, 'GoiY1': m['GoiY1'], 'GoiY2': '', 'GoiY3': '', 'GoiYCoVien': 0,
         'Khay': dict(KHAY_RONG, **m['Khay']), 'KhayThem': ','.join(m.get('KhayThem', [])), 'Moi': m.get('Moi', ''),
         'LoiGiaiThichKiHieu': m.get('GiaiThich', ''), 'MoDau': m['MoDau'], 'NhiemVu': m['MoDau'], 'SoBayF3': 0, 'SoKiHieuDaHoc': 0,
         'SoTayNoiDung': m['SoTayNoiDung'], 'SoTayTieuDe': m['SoTayTieuDe'], 'Ten': m['Ten'], 'TheKiHieu': m.get('The', ''),
         'YeuCauBat': '', 'YeuCauTat': '', 'YeuCauXong': '',
         'TuXoay': 1 if m.get('TuXoay') else 0, 'SoDo': m.get('SoDo', ''), 'SoDoHang': int(m['Luoi'].split('×')[1]), 'TrangSoTay': trang_so_tay(n),
         'DapAn': [{'Loai': v[0], 'Cot': v[1], 'Hang': v[2], 'Huong': v[3]} for v in m['DapAn']],
         'DungCho': [{'Loai': v[0], 'Cot': v[1], 'Hang': v[2]} for v in m.get('DungCho', [])],
         'ThoiGian': m['ThoiGian'], 'KhongXoay': m.get('KhongXoay', ''), 'CoKim': 1 if m.get('CoKim') else 0,
         'BangChuyen': 1 if m.get('BangChuyen') else 0, 'BangVoTan': 1 if m.get('DoBang') else 0,
         'DoBang': [{'Loai': l, 'Huong': h} for l, h in m.get('DoBang', [])], 'DemNguoc': 1 if m.get('DemNguoc') else 0,
         'DungHet': m.get('DungHet', ''), 'TheGioiThieu': m.get('TheGioiThieu', '')}
    assert set(THU_TU) | set(MOI_TRUONG) == set(L), set(THU_TU) ^ set(L)
    dat_bien(DL['children'], 'L%d' % n, {k: L[k] for k in THU_TU + MOI_TRUONG})
L0 = next(c for c in DL['children'] if c['name'] == 'L0')
for k, v in (('ThoiGian', 999), ('KhongXoay', ''), ('CoKim', 1), ('BangChuyen', 0), ('BangVoTan', 0), ('DoBang', []), ('DemNguoc', 0),
             ('DungHet', ''), ('TheGioiThieu', '')):
    dat_bien(L0['children'], k, v)
DL['children'].sort(key=lambda c: c['name'])

def vat(v, co_san):
    loai, c, h, huong = v[:4]
    bd = [bien('Loai', loai), bien('Huong', huong), bien('CoDinh', 0 if (not co_san or 'sua' in v[4:]) else 1)]
    if loai == 'congtac': bd.append(bien('Bat', 0 if 'mo' in v[4:] else 1))
    if co_san: bd.append(bien('CoSan', 1))
    return inst('LinhKien', 40 + 96 * c, 60 + 96 * h, 5, bd)
TEN_LAY = {'L%d%s' % (n, s) for n in MAN for s in ('', '_Dung', '_GoiY')}
d['externalLayouts'] = [e for e in d['externalLayouts'] if e['name'] not in TEN_LAY]
for n, m in MAN.items():
    d['externalLayouts'] += [
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d' % n, 'instances': [vat(v, True) for v in m['CoSan']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_Dung' % n, 'instances': [vat(v, False) for v in m['LoiGiai']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_GoiY' % n, 'instances': []}]

# ---------- 1b. object mới trong các scene chơi ----------
for ten in CAC_MAN + ['HuongDan']:
    L = lay(ten); ob = {o['name']: o for o in L['objects']}
    them_anim(ob['IconDoMoi'], 'kim', 'assets/icon/go.png')
    for k in ('gt_kim', 'gt_congtac', 'gt_led', 'gt_diot'): them_anim(ob['TheKiHieu'], k, 'assets/kyhieu/%s.png' % k)
    # đồng hồ đếm ngược (chữ cùng kiểu tên màn, màu cam)
    dh = copy.deepcopy(ob['TxtTenMan']); dh['name'] = 'TxtDongHo'; dh['variables'] = []
    dh['color'] = {'r': 255, 'g': 138, 'b': 76}; dh['content']['color'] = '255;138;76'
    dh['characterSize'] = dh['content']['characterSize'] = 28
    # bóng mảnh đúng khi gợi ý (cùng bộ hình với ManhSoDo / LinhKien)
    bg = copy.deepcopy(ob['ManhSoDo']); bg['name'] = 'BongGoiY'; bg['variables'] = []; bg['behaviors'] = []; bg['effects'] = []
    L['objects'] += [dh, bg]
    L['objectsFolderStructure']['children'] += [{'objectName': 'TxtDongHo'}, {'objectName': 'BongGoiY'}]
    L['instances'].append(dict(inst('TxtDongHo', 600, 14, 10), layer=next(i for i in L['instances'] if i['name'] == 'TxtTenMan')['layer']))

# ---------- 2. bỏ màn hướng dẫn ----------
for e in duyet(lay('Menu')['events']):
    for a in e.get('actions', []):
        if a['type']['value'] == 'Scene' and a['parameters'][1] == '"HuongDan"': a['parameters'][1] = '"ChonLevel"'
for e in duyet(lay('Menu')['events']):
    if 'comment' in e and e['comment'].startswith('Nút Chơi: lần đầu'):
        e['comment'] = 'Nút Chơi: vào thẳng bản đồ chọn màn (đợt 26 bỏ màn Hướng dẫn, màn 1-3 dạy lắp, xoay, kìm). Nút Sổ tay mở các mục kiến thức. Chỉ chạy khi thả chuột.'
CL = lay('ChonLevel')
for e in duyet(CL['events']):
    if any(c['parameters'][:1] == ['NutHuongDan'] for c in e.get('conditions', [])): e['disabled'] = True
CL['instances'] = [i for i in CL['instances'] if i['name'] != 'NutHuongDan']

# ---------- 3. Khởi tạo ----------
KT = ext('Khởi tạo')[0]['events'][1]
KT['actions'] += [setN('ThoiGianChoi', '0'), setN('HetGio', '0'), setN('BangOff', '0'), setN('SoViTri', '0'),
                  setN('ThoiGianMuc', 'DuLieuLevel[MaMan].ThoiGian'), setS('KhongXoay', 'DuLieuLevel[MaMan].KhongXoay'),
                  setN('CoKim', 'DuLieuLevel[MaMan].CoKim'), setN('BangChuyen', 'DuLieuLevel[MaMan].BangChuyen'),
                  setN('BangVoTan', 'DuLieuLevel[MaMan].BangVoTan'), setN('DemNguoc', 'DuLieuLevel[MaMan].DemNguoc'),
                  setS('DungHet', 'DuLieuLevel[MaMan].DungHet'), setS('TheGioiThieu', 'DuLieuLevel[MaMan].TheGioiThieu')]
tao_khay = KT['events'][7]['events'][0]
assert tao_khay['actions'][0]['parameters'][1] == 'OKhay', tao_khay['actions'][0]
tao_khay['conditions'].insert(0, NV('BangChuyen', '=', '0'))
vt_kim = next(i for i, e in enumerate(KT['events']) if any(a['parameters'][:1] == ['NutKim'] for a in e.get('actions', [])))
def tao_mon(loai, huong):
    """Thêm một món lên băng chuyền ở chỗ trống phía trên (SoViTri tăng dần)."""
    return [A('Create', '', 'OKhay', '896', '-200', ''), A('SetStringObjectVariable', 'OKhay', 'LoaiKhay', '=', loai),
            A('SetStringObjectVariable', 'OKhay', 'LoaiVat', '=', 'DungCu[%s].LoaiVat' % loai),
            A('SetNumberObjectVariable', 'OKhay', 'Huong', '=', huong), A('SetNumberObjectVariable', 'OKhay', 'ViTri', '=', 'SoViTri'),
            A('SetNumberObjectVariable', 'OKhay', 'GocX', '=', '896'), A('SetNumberObjectVariable', 'OKhay', 'GocY', '=', '-200'),
            A('SetNumberObjectVariable', 'OKhay', 'TiLe', '=', '1'), A('SetNumberObjectVariable', 'OKhay', 'TiLeMucTieu', '=', '1'),
            A('SetAnimationName', 'OKhay', loai), A('SetAngle', 'OKhay', '=', '90 * OKhay.Huong'), A('Hide', 'OKhay'), setN('SoViTri', '1', '+')]
def icon_kh(loai):
    return EV([SO('DungCu[%s].MoKiHieu' % loai, '<', 'LevelHienTai')], [A('SetAnimationName', 'OKhay', 'DungCu[%s].IconKiHieu' % loai)])
KT['events'][vt_kim + 1:vt_kim + 1] = [
    GHI('Đợt 26: màn băng chuyền (5, 10, 15) để kìm cố định ở cột phải; màn 1, 2 chưa có kìm (CoKim = 0) thì cất kìm ra ngoài màn hình.'),
    EV([NV('BangChuyen', '=', '1')], [A('MettreXY', 'NutKim', '=', '1096', '=', '112'), A('MettreXY', 'VienKim', '=', 'NutKim.X() - 14', '=', 'NutKim.Y() - 14'),
                                       A('MettreXY', 'TxtKim', '=', 'NutKim.X() - 45', '=', 'NutKim.Y() + 84'),
                                       A('TextObject::String', 'TxtTieuDeKhay', '=', '"Băng chuyền"')]),
    EV([NV('CoKim', '=', '0')], [A('MettreXY', 'NutKim', '=', '-1000', '=', '-1000'), A('MettreXY', 'VienKim', '=', '-1000', '=', '-1000'), A('Hide', 'TxtKim')]),
    GHI('Đợt 26: tạo băng chuyền. Màn 5 (BangVoTan = 1): chở các dây quay sẵn hướng trong DuLieuLevel.DoBang, chạy mãi. '
        'Màn 10, 15: mỗi món của khay là một ô trên băng; SoTrenBang[loại] đếm số món loại đó đang ở trên băng.'),
    EV([NV('BangChuyen', '=', '1'), NV('BangVoTan', '=', '1')], [setN('DemBang', '0')], [
        REP('VariableChildCount(DuLieuLevel[MaMan].DoBang)', [setS('LoaiKhayDangXet', 'DuLieuLevel[MaMan].DoBang[DemBang].Loai')] +
            tao_mon('LoaiKhayDangXet', 'DuLieuLevel[MaMan].DoBang[DemBang].Huong') + [setN('DemBang', '1', '+')])]),
    EV([NV('BangChuyen', '=', '1'), NV('BangVoTan', '=', '0')], [setN('DemKhay', '0')], [
        REP('VariableChildCount(ThuTuKhay)', [setS('LoaiKhayDangXet', 'ThuTuKhay[DemKhay]'), setN('DemKhay', '1', '+'),
                                               setN('SoTrenBang[LoaiKhayDangXet]', '0')], [
            REP('SoLuongKhay[LoaiKhayDangXet]', tao_mon('LoaiKhayDangXet', '0') + [setN('SoTrenBang[LoaiKhayDangXet]', '1', '+')],
                [icon_kh('LoaiKhayDangXet')])])]),
    EV([NV('BangChuyen', '=', '1')], [setN('DaiBang', 'max(460, SoViTri * 100 + 200)')]),
]

# ---------- 4. Băng chuyền chạy (external events mới) ----------
d['externalEvents'].append({'associatedLayout': 'Level1', 'lastChangeTimeStamp': 0, 'name': 'Băng chuyền', 'events': [
    GHI('Băng chuyền (màn 5, 10, 15, đợt 26): các ô OKhay xếp thành một cột ở x = 896, chạy xuống 34 px mỗi giây, hết cột thì quay lại trên. '
        'Vị trí của mỗi món = 105 + (BangOff + ViTri × 100) chia lấy dư cho DaiBang − 100; chỉ hiện trong khung (GocY từ 95 đến 450). '
        'Khối "Chuyển động giao diện" đặt X, Y của ô theo GocX, GocY nên ở đây chỉ đổi GocY.'),
    EV([NV('BangChuyen', '=', '1'), SV('TrangThaiGame', '=', '"choi"')], [setN('BangOff', 'TimeDelta() * 34', '+')]),
    EV([NV('BangChuyen', '=', '1')], [A('SetNumberObjectVariable', 'OKhay', 'GocY', '=', '105 + mod(BangOff + OKhay.ViTri * 100, DaiBang) - 100'),
                                       A('Show', 'OKhay')], [
        EV([C('NumberObjectVariable', 'OKhay', 'GocY', '<', '95')], [A('Hide', 'OKhay')]),
        EV([C('NumberObjectVariable', 'OKhay', 'GocY', '>', '450')], [A('Hide', 'OKhay')])]),
    GHI('Món gỡ về (bằng kìm) hoặc thả hỏng thì SoLuongKhay tăng: thêm lại một ô lên băng, ở chỗ vừa khuất phía trên.'),
    EV([NV('BangChuyen', '=', '1'), NV('BangVoTan', '=', '0'), NV('DangKeo', '=', '0')], [setN('DemKhay', '0')], [
        REP('VariableChildCount(ThuTuKhay)', [setS('LoaiKhayDangXet', 'ThuTuKhay[DemKhay]'), setN('DemKhay', '1', '+')], [
            EV([SO('SoLuongKhay[LoaiKhayDangXet]', '>', 'SoTrenBang[LoaiKhayDangXet]')],
               tao_mon('LoaiKhayDangXet', '0') + [setN('SoTrenBang[LoaiKhayDangXet]', '1', '+'),
                                                    A('SetNumberObjectVariable', 'OKhay', 'ViTri', '=', '(DaiBang - mod(BangOff, DaiBang)) / 100')],
               [icon_kh('LoaiKhayDangXet')])])]),
]})

# ---------- 5. Kéo thả: lấy món từ băng chuyền ----------
KE = ext('Kéo thả')[0]['events']
bam = KE[2]
assert bam['conditions'][-1]['type']['value'] == 'IsCursorOnObject'
bam['conditions'].append(C('Visible', 'OKhay'))
bam['events'][0]['actions'] += [A('SetNumberObjectVariable', 'OKhay', 'DangChon', '=', '1'), setN('HuongDangKeo', 'OKhay.Huong')]
keo = KE[4]
assert keo['actions'][1]['parameters'][1] == 'LinhKien'
keo['events'].insert(1, EV([NV('BangVoTan', '=', '1')], [A('SetNumberObjectVariable', 'LinhKien', 'Huong', '=', 'HuongDangKeo')]))
keo['events'] += [EV([NV('BangChuyen', '=', '1'), NV('BangVoTan', '=', '0'), C('NumberObjectVariable', 'OKhay', 'DangChon', '=', '1')],
                     [setN('SoTrenBang[LoaiKhayDangKeo]', '1', '-'), A('Delete', 'OKhay', '')]),
                  EV([], [A('SetNumberObjectVariable', 'OKhay', 'DangChon', '=', '0')])]
tha = KE[6]
assert tha['actions'][0]['parameters'][0] == 'ChoNhacKhoiKhay'
tha['actions'].append(A('SetNumberObjectVariable', 'OKhay', 'DangChon', '=', '0'))

# ---------- 6. Xoay, kìm ----------
XV = ext('Xoay vật')[0]['events']
xoay = XV[1]
assert any(c.get('subInstructions') and c['subInstructions'][0]['parameters'][1] == 'Right' for c in xoay['conditions'])
khong = copy.deepcopy(xoay); khong['events'] = []
khong['conditions'].append(SV('KhongXoay', '!=', '""')); khong['actions'] = [A('TextObject::String', 'TxtThoai', '=', 'KhongXoay')]
xoay['conditions'].append(SV('KhongXoay', '=', '""'))
XV[2:2] = [GHI('Đợt 26: màn 1 (dây tự xoay đúng khi thả) và màn 5 (băng chuyền) không xoay được; Đóm nói lý do (KhongXoay).'), khong]
for e in duyet(XV):
    for a in e.get('actions', []):
        if a['parameters'][:3] == ['TxtThoai', '=', '"Cái này có sẵn, không gỡ được đâu"']: a['parameters'][2] = '"Cái này có sẵn, không xoay được đâu"'
KIM = ext('Kìm gỡ vật')[0]['events']
assert any(c['parameters'][:1] == ['NutKim'] for c in KIM[1]['conditions'])
KIM[1]['conditions'].append(NV('CoKim', '=', '1'))

# ---------- 7. Đồng hồ, sao ----------
d['externalEvents'].append({'associatedLayout': 'Level1', 'lastChangeTimeStamp': 0, 'name': 'Đồng hồ', 'events': [
    GHI('Đồng hồ (đợt 26): ThoiGianChoi đếm giây khi đang chơi (dừng khi xem thẻ, khi thắng). Thắng trong ThoiGianMuc giây thì được ★2. '
        'Màn có DemNguoc = 1 (màn 8) hiện đồng hồ đếm ngược; hết giờ vẫn chơi tiếp, chỉ mất ★2.'),
    EV([SV('TrangThaiGame', '=', '"choi"')], [setN('ThoiGianChoi', 'TimeDelta()', '+')]),
    EV([NV('DemNguoc', '=', '0')], [A('Hide', 'TxtDongHo')]),
    EV([NV('DemNguoc', '=', '1')], [A('Show', 'TxtDongHo'),
                                     A('TextObject::String', 'TxtDongHo', '=', '"Còn " + ToString(max(0, ceil(ThoiGianMuc - ThoiGianChoi))) + " giây"')]),
    EV([NV('DemNguoc', '=', '1'), NV('HetGio', '=', '0'), SV('TrangThaiGame', '=', '"choi"'), SO('ThoiGianChoi', '>', 'ThoiGianMuc')],
       [setN('HetGio', '1'), A('TextObject::String', 'TxtThoai', '=', '"Hết giờ rồi, cậu vẫn sửa tiếp được nhé"'),
        A('TextObject::ChangeColor', 'TxtDongHo', '"255;90;110"')]),
    GHI('Bóng mảnh đúng của Gợi ý tự tắt sau 2,2 giây.'),
    EV([C('CompareObjectTimer', 'BongGoiY', '"song"', '>', '2.2')], [A('Delete', 'BongGoiY', '')]),
]})
TM = ext('Thắng màn')[0]['events'][1]['events']
assert TM[1]['actions'] == [setN('SoSao', '2')] and TM[2]['actions'] == [setN('SoSao', '3')], (TM[1], TM[2])
TM[0]['comment'] = 'Sao (Excel Final, đợt 26): ★1 qua màn; thêm ★ nếu qua màn trong ThoiGianMuc giây (★2); thêm ★ nếu không dùng Gợi ý (★3). Hai sao sau tính riêng.'
TM[1]['conditions'] = [SO('ThoiGianChoi', '<=', 'ThoiGianMuc')]; TM[1]['actions'] = [setN('SoSao', '1', '+')]
TM[2]['conditions'] = [NV('SoGoiYDaDung', '=', '0')]; TM[2]['actions'] = [setN('SoSao', '1', '+')]

# ---------- 8. Gợi ý kiểu demo ----------
JS_GOI_Y = r"""// Tìm ô đầu tiên (hàng trên xuống, trái sang phải) mà bảng khác đáp án DuLieuLevel[MaMan].DapAn.
const sv = runtimeScene.getVariables(), gv = runtimeScene.getGame().getVariables();
const ma = sv.get('MaMan').getAsString(), lv = gv.get('LevelHienTai').getAsNumber(), dc = gv.get('DungCu');
const ans = {}, bd = {};
for (const a of gv.get('DuLieuLevel').getChild(ma).getChild('DapAn').getAllChildrenArray())
  ans[a.getChild('Cot').getAsNumber() + ',' + a.getChild('Hang').getAsNumber()] = { l: a.getChild('Loai').getAsString(), h: a.getChild('Huong').getAsNumber() };
for (const o of runtimeScene.getObjects('LinhKien')) {
  const v = o.getVariables();
  if (v.get('DangBiKeo').getAsNumber() === 1) continue;
  bd[v.get('Cot').getAsNumber() + ',' + v.get('Hang').getAsNumber()] = { l: v.get('Loai').getAsString(), h: v.get('Huong').getAsNumber(), bat: v.has('Bat') ? v.get('Bat').getAsNumber() : 1 };
}
const goc = l => l === 'nguon_kh' ? 'pin' : l.replace(/_kh$/, '');
const hai = { day_thang: 1, den: 1, congtac: 1 };
const ten = l => dc.hasChild(l) ? dc.getChild(l).getChild('Ten').getAsString().toLowerCase() : l;
const hinh = a => {
  const kh = dc.hasChild(a.l) && dc.getChild(a.l).getChild('MoKiHieu').getAsNumber() <= lv && dc.getChild(a.l).getChild('IconKiHieu').getAsString() !== '';
  let n = (kh ? dc.getChild(a.l).getChild('IconKiHieu').getAsString() : a.l) + '_' + a.h;
  if (a.l === 'congtac') n += '_bat';
  return n;
};
let kq = null;
for (let h = 0; h < 5 && !kq; h++) for (let c = 0; c < 8 && !kq; c++) {
  const a = ans[c + ',' + h], p = bd[c + ',' + h];
  if (p && p.l === 'o_khoa') continue;
  if (!a && !p) continue;
  if (a && !p) kq = { c, h, cau: 'Gợi ý: ô đang nháy còn trống, ở đây cần ' + ten(a.l), anh: hinh(a) };
  else if (!a) kq = { c, h, cau: 'Gợi ý: món ở ô đang nháy bị thừa, cậu dùng kìm gỡ ra nhé', anh: '' };
  else if (goc(p.l) !== a.l) kq = { c, h, cau: 'Gợi ý: ô đang nháy đặt nhầm món, ở đây cần ' + ten(a.l), anh: hinh(a) };
  else if ((hai[a.l] ? p.h % 2 : p.h) !== (hai[a.l] ? a.h % 2 : a.h)) kq = { c, h, cau: 'Gợi ý: món ở ô đang nháy cần xoay lại cho đúng', anh: hinh(a) };
  else if (a.l === 'congtac' && p.bat === 0) kq = { c, h, cau: 'Gợi ý: công tắc ở ô đang nháy chưa bật', anh: '' };
}
sv.get('GoiYTimThay').setNumber(kq ? 1 : 0);
if (kq) { sv.get('GoiYCot').setNumber(kq.c); sv.get('GoiYHang').setNumber(kq.h); sv.get('GoiYCau').setString(kq.cau); sv.get('GoiYAnh').setString(kq.anh); }
"""
NB = ext('Nút bấm')[0]['events'][2]
assert any(c['parameters'][:1] == ['NutGoiY'] for c in NB['conditions'])
NB['events'] = [
    GHI('Gợi ý (Excel Final, đợt 26): mỗi màn 1 lần (dùng rồi thì mất ★3, bấm Làm lại không lấy lại được). Khối JavaScript tìm ô đầu tiên khác đáp án; '
        'khung VienGoiY nháy ở ô đó, BongGoiY hiện mờ mảnh đúng 2,2 giây, Đóm nói ô đó cần gì.'),
    EV([NV('SoGoiYDaDung', '>=', '1')], [A('TextObject::String', 'TxtThoai', '=', '"Cậu dùng gợi ý của màn này rồi, mỗi màn chỉ có một lần"')]),
    EV([NV('SoGoiYDaDung', '=', '0')], [], [
        JS(JS_GOI_Y),
        EV([NV('GoiYTimThay', '=', '0')], [A('TextObject::String', 'TxtThoai', '=', '"Bảng đã khớp rồi, cậu bấm KIỂM TRA nhé"')]),
        EV([NV('GoiYTimThay', '=', '1')], [
            setN('SoGoiYDaDung', '1'), setN('SoGoiYDaMo', '1'), setN('GoiYTichLuy', '1'),
            A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '100', '1'),
            A('TextObject::String', 'TxtThoai', '=', 'GoiYCau'), A('SetAnimationName', 'Dom', '"binhthuong"'), A('ResetTimer', '', '"matdom"'),
            A('Delete', 'VienGoiY', ''), A('Create', '', 'VienGoiY', '40 + 96 * GoiYCot', '60 + 96 * GoiYHang', ''),
            A('SetZOrder', 'VienGoiY', '=', '70'), A('ResetObjectTimer', 'VienGoiY', '"song"')], [
            EV([SV('GoiYAnh', '!=', '""')], [
                A('Delete', 'BongGoiY', ''), A('Create', '', 'BongGoiY', '40 + 96 * GoiYCot', '60 + 96 * GoiYHang', ''),
                A('SetAnimationName', 'BongGoiY', 'GoiYAnh'), A('Opacity', 'BongGoiY', '=', '150'), A('SetZOrder', 'BongGoiY', '=', '75'),
                A('ResetObjectTimer', 'BongGoiY', '"song"')])])]),
]

# ---------- 9. Luật dùng khay (Kiểm tra) ----------
kin = ext('Kiểm tra mạch - Kết luận')[0]['events'][1]['events'][0]['events'][6]['events']
vt = next(k for k, e in enumerate(kin) if 'comment' in e and 'SAI_SO_DO' in e['comment'])
LINH = ['pin', 'congtac', 'diot', 'led']
def luat(t):
    dk = [SV('KetQua', '=', '""'), SO('DemDat', '<', 'DuLieuLevel[MaMan].Khay["%s"]' % t)]
    if t not in LINH: dk.append(SV('DungHet', '=', '"tat_ca"'))
    return [EV([], [setN('DemDat', '0')]),
            EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"%s"' % t), C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '0')],
               [setN('DemDat', 'Count(LinhKien)')]),
            EV(dk, [setS('KetQua', '"KHAY_CON"'), setS('TenConLai', 'DungCu["%s"].Ten' % t)])]
kin[vt:vt] = [
    GHI('Đợt 26, luật dùng khay (Excel Final): DungHet = "tat_ca" (màn 1-4, 6, 17-20) phải lắp hết đồ của khay gốc; "linh_kien" (màn 7-16) '
        'phải lắp hết nguồn, công tắc, điốt, LED. Đếm món người chơi đã lắp (CoSan = 0) của từng loại, ít hơn số trong khay gốc thì KetQua = "KHAY_CON".'),
    EV([SV('KetQua', '=', '""'), SV('DungHet', '!=', '""'), NV('CheDoTest', '=', '0')], [],
       sum((luat(t) for t in ['day_goc', 'day_thang', 'den'] + LINH), [])),
]
TB = ext('Đóm thông báo')[0]['events'][1]['events']
mau = next(e for e in TB if any(c['parameters'] == ['KetQua', '=', '"DIOT_NGUOC"'] for c in e.get('conditions', [])))
e = copy.deepcopy(mau); e['conditions'][1]['parameters'][2] = '"KHAY_CON"'
e['actions'][0]['parameters'][2] = '"Khay còn " + ToLowerCase(TenConLai) + " chưa lắp, màn này phải dùng hết nhé"'
TB.insert(TB.index(mau) + 1, e)

# ---------- 10. Thẻ giới thiệu đồ mới ----------
THE = ext('Thẻ kí hiệu')[0]['events']
mo = THE[1]
gt = EV([SV('TrangThaiGame', '=', '"choi"'), SV('TheGioiThieu', '!=', '""'), NV('TheGTDaXem[TheGioiThieu]', '=', '0'), SO('ThoiGianChoi', '>', '0.4')],
        [setN('TheGTDaXem[TheGioiThieu]', '1')] + [copy.deepcopy(a) for a in mo['actions']
                                                   if a['parameters'][:1] not in (['TheDaMo'], ['SoKiHieuDaHoc'])])
for a in gt['actions']:
    if a['type']['value'] == 'SetAnimationName' and a['parameters'][0] == 'TheKiHieu': a['parameters'][1] = 'TheGioiThieu'
assert any(a['parameters'][:2] == ['TheKiHieu', 'TheGioiThieu'] for a in gt['actions'])
THE[2:2] = [GHI('Đợt 26 (góp ý các nhóm): vào màn có đồ mới (kìm 3, công tắc 6, LED 7, điốt 9) thì hiện thẻ giới thiệu đồ đó; mỗi lần mở game chỉ hiện một lần (TheGTDaXem).'), gt]

# ---------- 11. Âm thanh to hơn ----------
for x in d['externalEvents'] + d['layouts']:
    for e in duyet(x['events']):
        for a in e.get('actions', []):
            if a['type']['value'] == 'PlaySound' and a['parameters'][3] in ('60', '70'): a['parameters'][3] = '100'
            if a['type']['value'] == 'PlayMusicOnChannel' and a['parameters'][4] == '35': a['parameters'][4] = '60'

# ---------- 12. nối các khối mới vào Sự kiện chung ----------
SK = ext('Sự kiện chung các màn')
i = next(k for k, e in enumerate(SK) if e.get('target') == 'Kéo thả')
SK[i + 1:i + 1] = [GHI('Băng chuyền: màn 5, 10, 15, khay thành cột đồ chạy vòng (đợt 26).'), LINK('Băng chuyền')]
i = next(k for k, e in enumerate(SK) if e.get('target') == 'Cuối khung hình')
SK[i - 1:i - 1] = [GHI('Đồng hồ: đếm giờ cho ★2, đồng hồ đếm ngược màn 8, tắt bóng gợi ý (đợt 26).'), LINK('Đồng hồ')]

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 26')
