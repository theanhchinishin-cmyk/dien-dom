# Đợt 19: thay bộ 15 màn bằng 15 màn trong file Excel "15-Level-Điện-Đóm.xlsx" của nhóm (dữ liệu: tools/noidung/man_moi.py,
# do tools/excel_15_level.py viết ra). Theo ý nhóm (18/11):
#  - Bảng tổng vẫn 8×5; mỗi màn có mạch to nhỏ khác nhau (3×3 → 5×4 → 5×5). Ô cấm = vật "o_khoa" đặt sẵn (không gỡ, không đặt đè).
#  - Màn hướng dẫn thu về mạch 3×3: kéo pin, xoay pin, gỡ dây thừa bằng kìm, bấm KIỂM TRA (bỏ bước công tắc).
#  - Không hạt sáng, giữ nút KIỂM TRA, giữ cách xoay, giữ cách tính sao. Gợi ý chỉ 1 câu của Đóm (màn 15 không có gợi ý).
#  - Đèn LED xoay đủ 4 hướng (hình LED cũ của nhóm xoay đi), kí hiệu LED mở ở màn 14 (hình còn là ô tạm).
#  - Vật đặt sẵn của dụng cụ mở kí hiệu ở chính màn đó (công tắc màn 12, điốt màn 13) tự đổi thành kí hiệu sau 2,5 giây.
#  - Màn 1: dây tự xoay đúng hướng khi thả vào đúng ô (TuXoay). Màn 12: phải đặt nguồn, công tắc, điốt đúng ô như sơ đồ.
#  - Sơ đồ kí hiệu bên phải bảng ở màn 12 (luôn hiện), 13 (hiện 3 giây rồi ẩn, xem lại được 1 lần), 14 (hai ô nhòe).
#  - Thắng màn: bảng thắng ghi "Đã cập nhật Sổ tay", có nút SỔ TAY (mở đúng trang vừa cập nhật) và báo "Đồ mới cho màn sau".
#  - Sổ tay 6 trang (thêm Đèn LED), chỉ hiện trang của đồ đã nhận (nhận đồ khi thắng màn ngay trước màn có đồ đó).
#  - Màn 14, 15 tạm khóa (ManCuoi = 13) cho tới khi nhóm gửi hình kí hiệu đèn LED.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd19_15_level.py
import json, uuid, copy, shutil, sys, re
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, SO_TAY, CAU_CHUNG

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'   # đối số: chạy thử trên bản sao
d = json.load(open(P, encoding='utf8'))
assert not any(e['name'] == 'Sơ đồ' for e in d['externalEvents']), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot19.json')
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
def FE(obj, conds=(), acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::ForEach', 'object': obj, 'conditions': list(conds), 'actions': list(acts), 'events': list(sub)}
def GHI(text): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': text, 'comment2': ''}
def SO(a, op, b): return C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
def CHU(a, op, b): return C('BuiltinCommonInstructions::CompareStrings', a, op, b)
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
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)
def tat_ca(evs):
    for e in evs:
        yield e, evs
        yield from tat_ca(e.get('events', []))
def tim(evs, *chuoi, so=1):
    kq = [(e, ds) for e, ds in tat_ca(evs) if all(c in ren(e) for c in chuoi)]
    assert len(kq) == so, (chuoi, len(kq), [ren(e)[:160] for e, _ in kq])
    return kq if so != 1 else kq[0]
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
def inst(ten, x, y, z, bien_dau=(), **them):
    r = {'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'width': 0,
         'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': list(bien_dau)}
    r.update(them); return r
R = d['resources']['resources']
def tai_nguyen(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def anim(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
        {'hasCustomCollisionMask': False, 'image': tai_nguyen(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
         'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}
def dat_anim(obj, ten, f):
    obj['animations'] = [a for a in obj['animations'] if a['name'] != ten] + [anim(ten, f)]


# ---------- 1. biến toàn cục ----------
G = {v['name']: v for v in d['variables']}
DC = G['DungCu']
def dc(loai): return next(c for c in DC['children'] if c['name'] == loai)
for loai, mo in (('pin', 11), ('congtac', 12), ('diot', 13), ('den', 99)):
    next(c for c in dc(loai)['children'] if c['name'] == 'MoKiHieu')['value'] = mo
DC['children'].append(bien('led', {'Ten': 'Đèn LED', 'LoaiVat': 'led', 'IconKiHieu': 'led_kh', 'MoKiHieu': 14}))
TT = G['ThuTuKhay']['children']
TT.insert([c['value'] for c in TT].index('diot') + 1, bien('', 'led'))
G['ManCuoi']['value'] = 13
dat_bien(d['variables'], 'TrangSoTayMo', -1)
dat_bien(d['variables'], 'TuBangThang', 0)
dat_bien(d['variables'], 'SoTayTrang', [{'Ma': t['Ma'], 'Ten': t['Ten'], 'MoKhoa': t['MoKhoa'], 'KiHieu': t['KiHieu'], 'MoTa': t['MoTa'],
                                          'GhiChu': [{'Man': m, 'Cau': c} for m, c in t['GhiChu']]} for t in SO_TAY])
TRANG = {t['Ma']: i for i, t in enumerate(SO_TAY)}

# ---------- 2. dữ liệu 15 màn ----------
DL = G['DuLieuLevel']
KHAY_RONG = {c['name']: 0 for c in DC['children']}
DAU_HUONG = {'pin': 'pin', 'den': 'den', 'day_thang': 'day_thang', 'day_goc': 'day_goc'}
def trang_so_tay(n):
    sau = MAN.get(n + 1, {}).get('Moi')
    if sau: return TRANG[sau]
    for t in SO_TAY:
        if any(m == n for m, _ in t['GhiChu']): return TRANG[t['Ma']]
    return -1
for n, m in MAN.items():
    L = {'BaiHoc': m['Ten'], 'BienKiHieuKhiDat': '', 'BienKiHieuKhiThang': '', 'CanAmpe': 0, 'CanCongTac': 0, 'CanVon': 0,
         'ChiThaONetDut': 0, 'CoHopPin': 0, 'CoYeuCauBatTat': 0, 'GoiY1': m['GoiY1'], 'GoiY2': '', 'GoiY3': '', 'GoiYCoVien': 0,
         'Khay': dict(KHAY_RONG, **m['Khay']), 'KhayThem': ','.join(m.get('KhayThem', [])), 'Moi': m.get('Moi', ''),
         'LoiGiaiThichKiHieu': m.get('GiaiThich', ''), 'MoDau': m['MoDau'], 'NhiemVu': m['MoDau'], 'SoBayF3': 0, 'SoKiHieuDaHoc': 0,
         'SoTayNoiDung': m['SoTayNoiDung'], 'SoTayTieuDe': m['SoTayTieuDe'], 'Ten': m['Ten'], 'TheKiHieu': m.get('The', ''),
         'YeuCauBat': '', 'YeuCauTat': '', 'YeuCauXong': '',
         'TuXoay': 1 if m.get('TuXoay') else 0, 'SoDo': m.get('SoDo', ''), 'TrangSoTay': trang_so_tay(n),
         'DapAn': [{'Loai': v[0], 'Cot': v[1], 'Hang': v[2], 'Huong': v[3]} for v in m['DapAn']],
         'DungCho': [{'Loai': v[0], 'Cot': v[1], 'Hang': v[2]} for v in m.get('DungCho', [])]}
    dat_bien(DL['children'], 'L%d' % n, L)
L0 = next(c for c in DL['children'] if c['name'] == 'L0')
dat_bien(L0['children'], 'Khay', dict(KHAY_RONG, pin=1)); dat_bien(L0['children'], 'ChiThaONetDut', 1)
for k, v in (('TuXoay', 0), ('SoDo', ''), ('TrangSoTay', -1), ('DapAn', []), ('DungCho', [])): dat_bien(L0['children'], k, v)
DL['children'].sort(key=lambda c: c['name'])

def vat(v, co_san):
    loai, c, h, huong = v[:4]
    bd = [bien('Loai', loai), bien('Huong', huong), bien('CoDinh', 0 if (not co_san or 'sua' in v[4:]) else 1)]
    if loai == 'congtac': bd.append(bien('Bat', 0 if 'mo' in v[4:] else 1))
    if co_san: bd.append(bien('CoSan', 1))
    return inst('LinhKien', 40 + 96 * c, 60 + 96 * h, 5, bd)

# Sơ đồ: mỗi mảnh của mạch đúng, ô 34 px, đặt ở cột 6-7 của bảng (bên phải mạch)
O_SD, X_SD, Y_SD = 34, 632, 104
def anh_so_do(n, loai, h):
    if loai in ('day_thang', 'day_goc', 'den'): return '%s_%d' % (loai, h)
    if loai == 'pin': return ('nguon_kh_%d' if n >= 11 else 'pin_%d') % h
    if loai == 'congtac': return ('congtac_kh_%d_bat' if n >= 12 else 'congtac_%d_bat') % h
    if loai == 'diot': return ('diot_kh_%d' if n >= 13 else 'diot_%d') % h
    if loai == 'led': return ('led_kh_%d' if n >= 14 else 'led_%d') % h
    raise ValueError(loai)

d['externalLayouts'] = [e for e in d['externalLayouts'] if not re.fullmatch(r'L([1-9]|1[0-5])(_.*)?', e['name'])]
for n, m in MAN.items():
    ds = [vat(v, True) for v in m['CoSan']]
    d['externalLayouts'] += [
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d' % n, 'instances': ds},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_Dung' % n, 'instances': [vat(v, False) for v in m['LoiGiai']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_GoiY' % n, 'instances': []}]
    if m.get('SoDo'):
        nhoe = set(m.get('Nhoe', []))
        d['externalLayouts'].append({'associatedLayout': 'Level%d' % n, 'name': 'L%d_SoDo' % n, 'instances': [
            inst('ManhSoDo', X_SD + O_SD * (v[1] - 1), Y_SD + O_SD * v[2], 60,
                 [bien('Anim', anh_so_do(n, v[0], v[3])), bien('Nhoe', 1 if (v[1], v[2]) in nhoe else 0)], customSize=True, width=O_SD, height=O_SD)
            for v in m['DapAn']]})

# Màn hướng dẫn: mạch 3×3 ở cột 2-4, hàng 1-3; pin lắp vào ô (2,2); dây cong thừa ở giữa (3,2)
HDL = next(e for e in d['externalLayouts'] if e['name'] == 'L0')
HDL['instances'] = [vat(v, True) for v in [('day_goc', 2, 1, 0), ('day_thang', 3, 1, 0), ('day_goc', 4, 1, 1), ('den', 4, 2, 0),
                                           ('day_goc', 2, 3, 3), ('day_thang', 3, 3, 0), ('day_goc', 4, 3, 2), ('day_goc', 3, 2, 0, 'sua')]]
HDL['instances'].append(inst('OCanLap', 40 + 96 * 2, 60 + 96 * 2, -1))


# ---------- 3. engine ----------
# 3a. Khởi tạo: số lượng LED trong khay
K = ext('Khởi tạo')
dau, _ = tim(K, 'SceneJustBegins', 'MaMan')
i = next(k for k, a in enumerate(dau['actions']) if a['parameters'][0] == 'SoLuongKhay.diot')
dau['actions'].insert(i + 1, A('SetNumberVariable', 'SoLuongKhay.led', '=', 'DuLieuLevel[MaMan].Khay.led'))

# 3b. Hình và cạnh nối: LED 4 hướng như điốt; LED cũng có kí hiệu
H = ext('Hình và cạnh nối')
led, _ = tim(H, 'StringObjectVariable(LinhKien, Loai, =, "led")', '"Đèn LED"')
diot, _ = tim(H, 'StringObjectVariable(LinhKien, Loai, =, "diot")', '"Điốt"')
led['actions'] = [a for a in copy.deepcopy(diot['actions'])]
for a in led['actions']:
    if a['parameters'][1] == 'Ten': a['parameters'][3] = '"Đèn LED"'
    if a['parameters'][1] == 'LoaiKhay': a['parameters'][3] = '"led"'
led['events'] = copy.deepcopy(diot['events'])
for e, ds in tat_ca(H):
    if 'comment' in e and e['comment'].startswith('Điốt: giống pin'):
        e['comment'] += ' Đèn LED (đợt 19) cũng vậy: 4 hướng, dòng điện vào ở phía cực + thì sáng.'
lk, _ = tim(H, 'LaKiHieu, =, 0', 'DungCu[LinhKien.Loai].MoKiHieu, <, LevelHienTai')
lk['conditions'][0]['subInstructions'].append(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))
fe, _ = tim(H, 'NumberObjectVariable(LinhKien, CanCapNhat, =, 1)', 'CanhHo.tren')
fe['events'].append(EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'), C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '1')],
                       [A('SetAnimationName', 'LinhKien', '"led_kh_" + ToString(LinhKien.Huong)')]))

# 3c. Xoay vật: LED xoay 4 hướng
XV = ext('Xoay vật')
for e, _ in tat_ca(XV):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'BuiltinCommonInstructions::Or':
            loai = [s['parameters'][3] for s in c['subInstructions'] if s['parameters'][:2] == ['LinhKien', 'Loai']]
            if loai == ['"pin"', '"diot"']: c['subInstructions'].append(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))
assert json.dumps(XV).count('\\"led\\"') == 2, json.dumps(XV).count('\\"led\\"')   # nhóm chạm nhanh + nhóm chuột phải / phím R

# 3d. Kéo thả: LED có kí hiệu; màn 1 dây tự xoay đúng khi thả vào đúng ô
KT = ext('Kéo thả')
tao, _ = tim(KT, 'ChoNhacKhoiKhay, =, 1', 'Create(, LinhKien')
kh, _ = tim(tao['events'], 'DungCu[LinhKien.Loai].MoKiHieu, <, LevelHienTai', 'IconKiHieu')
kh['conditions'][0]['subInstructions'].append(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))
bk, _ = tim(KT, 'DungCu[LinhKien.Loai].MoKiHieu, =, LevelHienTai', 'AddObjectScaleTween3')
bk['conditions'][0]['subInstructions'].append(C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))
tha, _ = tim(KT, 'SetNumberObjectVariable(LinhKien, Cot, =, OThaCot)', 'CanCapNhat')
tha['events'] += [
    GHI('Màn có TuXoay = 1 (màn 1): dây thả vào ô thuộc mạch đúng thì tự xoay đúng hướng của ô đó (DuLieuLevel.DapAn).'),
    EV([C('NumberVariable', 'LevelHienTai', '>=', '1'), SO('DuLieuLevel[MaMan].TuXoay', '=', '1')], [A('SetNumberVariable', 'DemXoay', '=', '0')], [
        REP('VariableChildCount(DuLieuLevel[MaMan].DapAn)', [], [
            EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', 'DuLieuLevel[MaMan].DapAn[DemXoay].Loai'),
                C('NumberObjectVariable', 'LinhKien', 'Cot', '=', 'DuLieuLevel[MaMan].DapAn[DemXoay].Cot'),
                C('NumberObjectVariable', 'LinhKien', 'Hang', '=', 'DuLieuLevel[MaMan].DapAn[DemXoay].Hang')],
               [A('SetNumberObjectVariable', 'LinhKien', 'Huong', '=', 'DuLieuLevel[MaMan].DapAn[DemXoay].Huong')]),
            EV([], [A('SetNumberVariable', 'DemXoay', '+', '1')])])])]

# 3e. Biến thành kí hiệu: vật đặt sẵn của dụng cụ mở kí hiệu ở màn này tự đổi sau 2,5 giây (có thẻ giải thích như khi thả từ khay)
BTK = ext('Biến thành kí hiệu')
BTK[0]['events'] += [
    GHI('Vật đặt sẵn (CoSan = 1) của dụng cụ mở kí hiệu ở chính màn này (công tắc màn 12, điốt màn 13): vào màn 2,5 giây thì tự thu nhỏ rồi '
        'đổi thành kí hiệu, Đóm giải thích và hiện thẻ "… trên bản vẽ" như khi thả vật đó từ khay.'),
    EV([C('StringVariable', 'TrangThaiGame', '=', '"choi"'), SO('TimeFromStart()', '>', '2.5')], [], [
        FE('LinhKien', [LOAI('pin', 'congtac', 'diot', 'led'), C('NumberObjectVariable', 'LinhKien', 'CoSan', '=', '1'),
                        C('NumberObjectVariable', 'LinhKien', 'LaKiHieu', '=', '0'), C('NumberObjectVariable', 'LinhKien', 'BuocBienKiHieu', '=', '0'),
                        SO('DungCu[LinhKien.Loai].MoKiHieu', '=', 'LevelHienTai')],   # For each: xét MoKiHieu riêng từng vật
           copy.deepcopy(bk['actions']))])]

# 3f. Kết luận: màn có DungCho (màn 12) phải đặt linh kiện đúng ô như sơ đồ
KL = ext('Kiểm tra mạch - Kết luận')
ok, dsok = tim(KL, 'StringVariable(KetQua, =, "")', 'SetStringVariable(KetQua, =, "OK")')
dsok.insert(dsok.index(ok), EV(
    [C('StringVariable', 'KetQua', '=', '""'), SO('VariableChildCount(DuLieuLevel[MaMan].DungCho)', '>', '0')], [A('SetNumberVariable', 'DemDC', '=', '0')], [
        REP('VariableChildCount(DuLieuLevel[MaMan].DungCho)', [A('SetNumberVariable', 'KhopDC', '=', '0')], [
            EV([C('StringObjectVariable', 'LinhKien', 'Loai', '=', 'DuLieuLevel[MaMan].DungCho[DemDC].Loai'),
                C('NumberObjectVariable', 'LinhKien', 'Cot', '=', 'DuLieuLevel[MaMan].DungCho[DemDC].Cot'),
                C('NumberObjectVariable', 'LinhKien', 'Hang', '=', 'DuLieuLevel[MaMan].DungCho[DemDC].Hang')], [A('SetNumberVariable', 'KhopDC', '=', '1')]),
            EV([C('NumberVariable', 'KhopDC', '=', '0'), C('StringVariable', 'KetQua', '=', '""')],
               [A('SetStringVariable', 'KetQua', '=', '"SAI_SO_DO"'), A('SetNumberVariable', 'OLoiCot', '=', 'DuLieuLevel[MaMan].DungCho[DemDC].Cot'),
                A('SetNumberVariable', 'OLoiHang', '=', 'DuLieuLevel[MaMan].DungCho[DemDC].Hang')]),
            EV([], [A('SetNumberVariable', 'DemDC', '+', '1')])])]))
dsok.insert(dsok.index(ok) - 1, GHI('Mạch sáng nhưng màn có sơ đồ bắt buộc (DuLieuLevel.DungCho, màn 12): linh kiện nào chưa nằm đúng ô như sơ đồ thì KetQua = SAI_SO_DO, ô đó nháy viền đỏ.'))
TB = ext('Đóm thông báo')
dt, dsdt = tim(TB, 'KiemTraNgam, =, 0', 'KetQua, =, "DAY_THUA")')
moi = copy.deepcopy(dt); moi['conditions'][1]['parameters'][2] = '"SAI_SO_DO"'
dsdt.insert(dsdt.index(dt) + 1, moi)

# 3g. Gợi ý: chỉ 1 câu; màn không có gợi ý (GoiY1 rỗng) thì Đóm nói một câu và không tính là đã dùng gợi ý
NB = ext('Nút bấm')
for e, _ in tat_ca(NB):
    if 'comment' in e and e['comment'].startswith('Nút Kiểm tra, Gợi ý (3 mức'):
        e['comment'] = ('Nút Kiểm tra, Gợi ý (mỗi màn 1 câu của Đóm; bấm lại thì Đóm nhắc lại câu đó; SoGoiYDaDung dùng để tính sao), Làm lại, Chọn màn. '
                        'Màn không có gợi ý (GoiY1 rỗng, màn 15) thì Đóm nói một câu và không tính sao.')
dem, dsdem = tim(NB, 'SoGoiYDaMo, <, 3', 'SoGoiYDaDung')
dem['conditions'] = [C('NumberVariable', 'SoGoiYDaMo', '<', '1'), CHU('DuLieuLevel[MaMan].GoiY1', '!=', '""')]
g1, _ = tim(NB, 'SoGoiYDaMo, =, 1', 'GoiY1')
g1['actions'][0]['parameters'][2] = '"Gợi ý: " + DuLieuLevel[MaMan].GoiY1'
for chuoi in ('GoiY2', 'GoiY3'):
    e, ds = tim(NB, 'TxtThoai', 'DuLieuLevel[MaMan].' + chuoi); ds.remove(e)
dsdem.insert(dsdem.index(dem) + 1, EV([CHU('DuLieuLevel[MaMan].GoiY1', '=', '""')], [A('TextObject::String', 'TxtThoai', '=', q(CAU_CHUNG['KHONG_GOI_Y']))]))

# 3h. Thắng màn: "Đã cập nhật Sổ tay", đồ mới cho màn sau, nút SỔ TAY
TM = ext('Thắng màn')
bang, dsb = tim(TM, 'Create(, NenToi')
for a in bang['actions']:
    if a['parameters'][0] == 'TxtSoTay' and a['type']['value'] == 'TextObject::String':
        a['parameters'][2] = '"Đã cập nhật Sổ tay: " + DuLieuLevel[MaMan].SoTayTieuDe + NewLine() + DuLieuLevel[MaMan].SoTayNoiDung'
    if a['type']['value'] == 'Create' and a['parameters'][1] == 'TxtSoTay': a['parameters'][2:4] = ['396', '296']
bang['actions'] += [A('Create', '', 'NutSoTayBang', '740', '374', ''), A('ChangeScale', 'NutSoTayBang', '=', '0.55'), A('SetZOrder', 'NutSoTayBang', '=', '202')]
dsb.insert(dsb.index(bang) + 1, EV(
    [C('NumberVariable', 'LevelHienTai', '<', '15'), CHU('DuLieuLevel["L" + ToString(LevelHienTai + 1)].Moi', '!=', '""')],
    [A('Create', '', 'IconDoMoi', '396', '372', ''), A('ChangeScale', 'IconDoMoi', '=', '0.7'), A('SetZOrder', 'IconDoMoi', '=', '202'),
     A('SetAnimationName', 'IconDoMoi', 'DuLieuLevel["L" + ToString(LevelHienTai + 1)].Moi'),
     A('Create', '', 'TxtDoMoi', '458', '384', ''), A('SetZOrder', 'TxtDoMoi', '=', '202'),
     A('TextObject::String', 'TxtDoMoi', '=', '"Đồ mới cho màn sau: " + DungCu[DuLieuLevel["L" + ToString(LevelHienTai + 1)].Moi].Ten')]))
dsb.insert(dsb.index(bang) + 1, GHI('Màn sau có dụng cụ mới (DuLieuLevel.L<màn sau>.Moi): bảng thắng báo "Đồ mới cho màn sau" kèm hình (như nhận cây mới trong game). '
                                    'Đồ đó cũng vừa được thêm vào Sổ tay (trang của đồ mở khi thắng màn này).'))
TM[0]['events'] += [
    GHI('Bấm SỔ TAY trên bảng thắng: mở Sổ tay ở đúng trang vừa cập nhật (DuLieuLevel.TrangSoTay); trong Sổ tay bấm nút quay lại thì về bản đồ.'),
    EV([C('StringVariable', 'TrangThaiGame', '=', '"thang"'), C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutSoTayBang', '', 'yes', '')],
       [A('SetNumberVariable', 'TrangSoTayMo', '=', 'DuLieuLevel[MaMan].TrangSoTay'), A('SetNumberVariable', 'TuBangThang', '=', '1'),
        A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '70', '1'), A('Scene', '', '"SoTay"', '')])]

# 3i. Sơ đồ kí hiệu (màn 12-14)
d['externalEvents'].append({'associatedLayout': 'Level12', 'name': 'Sơ đồ', 'events': [{
    'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': 'Sơ đồ', 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': [
    GHI('SƠ ĐỒ KÍ HIỆU (màn có DuLieuLevel.SoDo): khung nhỏ bên phải bảng vẽ mạch đúng bằng kí hiệu (External Layout "L<màn>_SoDo", mỗi mảnh '
        'ManhSoDo mang tên hình ở biến Anim). SoDo = "hien": luôn hiện (màn 12); "nho": hiện 3 giây rồi ẩn, bấm "Xem lại sơ đồ" được 1 lần (màn 13); '
        '"nhoe": hai ô có Nhoe = 1 bị che bằng dấu ? (màn 14).'),
    EV([C('DepartScene', ''), CHU('DuLieuLevel[MaMan].SoDo', '!=', '""')],
       [A('SetStringVariable', 'SoDoKieu', '=', 'DuLieuLevel[MaMan].SoDo'), A('SetNumberVariable', 'SoLanXemLai', '=', '0'), A('SetNumberVariable', 'DangHienSoDo', '=', '1'),
        A('Create', '', 'NenSoDo', '622', '62', ''), A('SetZOrder', 'NenSoDo', '=', '55'), A('ChangeScaleWidth', 'NenSoDo', '=', '0.48'),
        A('ChangeScaleHeight', 'NenSoDo', '=', '(48 + 34 * (1 + max(3, VariableChildCount(DuLieuLevel[MaMan].DapAn) / 3))) / 480'),
        A('Create', '', 'TxtSoDo', '640', '70', ''), A('SetZOrder', 'TxtSoDo', '=', '61'),
        A('BuiltinExternalLayouts::CreateObjectsFromExternalLayout', '', 'MaMan + "_SoDo"', '0', '0', '0'), A('ResetTimer', '', '"sodo"')], [
        FE('ManhSoDo', [], [A('SetAnimationName', 'ManhSoDo', 'ManhSoDo.Anim')]),
        FE('ManhSoDo', [C('NumberObjectVariable', 'ManhSoDo', 'Nhoe', '=', '1')],
           [A('ChangeColor', 'ManhSoDo', '"60;60;90"'), A('Opacity', 'ManhSoDo', '=', '90'),
            A('Create', '', 'TxtNhoe', 'ManhSoDo.X() + 9', 'ManhSoDo.Y() + 1', ''), A('SetZOrder', 'TxtNhoe', '=', '62')]),
        EV([C('StringVariable', 'SoDoKieu', '=', '"nho"')],
           [A('Create', '', 'NutXemLai', '636', '0', ''), A('SetY', 'NutXemLai', '=', 'NenSoDo.Y() + NenSoDo.Height() - 30'),
            A('SetZOrder', 'NutXemLai', '=', '61'), A('Hide', 'NutXemLai')])]),
    EV([C('StringVariable', 'SoDoKieu', '=', '"nho"'), C('NumberVariable', 'DangHienSoDo', '=', '1'), C('CompareTimer', '', '"sodo"', '>', '3')],
       [A('Hide', 'ManhSoDo'), A('SetNumberVariable', 'DangHienSoDo', '=', '0')], [
        EV([C('NumberVariable', 'SoLanXemLai', '=', '0')], [A('Show', 'NutXemLai', '')])]),
    EV([C('StringVariable', 'SoDoKieu', '=', '"nho"'), C('StringVariable', 'TrangThaiGame', '=', '"choi"'), C('NumberVariable', 'SoLanXemLai', '=', '0'),
        C('NumberVariable', 'DangHienSoDo', '=', '0'), C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutXemLai', '', 'yes', '')],
       [A('Show', 'ManhSoDo', ''), A('Hide', 'NutXemLai'), A('SetNumberVariable', 'SoLanXemLai', '=', '1'), A('SetNumberVariable', 'DangHienSoDo', '=', '1'),
        A('ResetTimer', '', '"sodo"'), A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '70', '1')])]}]})
CHUNG = ext('Sự kiện chung các màn')
cuoi = next(i for i, e in enumerate(CHUNG) if e.get('target') == 'Cuối khung hình')
CHUNG[cuoi - 1:cuoi - 1] = [GHI('Sơ đồ: Khung sơ đồ kí hiệu bên phải bảng (màn 12, 13, 14).'),
                           {'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': 'Sơ đồ', 'actions': []}]

# 3j. Màn hướng dẫn 3×3: ô lắp pin (2,2); bỏ bước công tắc (gỡ xong dây thừa là sang bước bấm KIỂM TRA)
HD = ext('Màn hướng dẫn')
for e, _ in tat_ca(HD):
    for c in e.get('conditions', []):
        if c['parameters'] == ['LinhKien', 'Cot', '=', '1']: c['parameters'][3] = '2'
    for a in e.get('actions', []):
        if a['type']['value'] == 'Create' and a['parameters'][1:4] == ['VienHuongDan', '136', '252']: a['parameters'][2] = '232'
b3, _ = tim(HD, 'BuocHD, =, 3', 'SoDayThuaTrenBang, =, 0', 'SetNumberVariable(BuocHD, =, 4)')
b3['actions'][0]['parameters'][2] = '5'; b3['events'] = []
e4, ds4 = tim(HD, 'NumberVariable(BuocHD, =, 4)', 'BuocHDCu, !=, 4'); ds4.remove(e4)
xong, _ = tim(HD, 'TrangThaiGame, =, "thang_cho"', 'DaXemHuongDan')
xong['actions'].append(A('SetNumberVariable', 'Sao.L0', '=', '1'))
for e, _ in tat_ca(HD):
    if 'comment' in e and e['comment'].startswith('Tính bước hiện tại'):
        e['comment'] = ('Tính bước hiện tại từ trạng thái bảng mạch (làm sai thứ tự vẫn được): 1 chưa có pin trong ô nét đứt (2,2); 2 pin còn nằm ngang; '
                        '3 còn dây cong thừa ở giữa; 5 bấm KIỂM TRA (đợt 19: mạch hướng dẫn thu về 3×3, bỏ bước công tắc nên không còn bước 4).')

# 3k. Hiệu ứng: rê chuột lên kí hiệu LED cũng hiện hình thật nhỏ
HU = ext('Hiệu ứng')
hv, _ = tim(HU, 'IsCursorOnObject(LinhKien', 'Create(, HinhThat')
next(c for c in hv['conditions'] if c['type']['value'] == 'BuiltinCommonInstructions::Or')['subInstructions'].append(
    C('StringObjectVariable', 'LinhKien', 'Loai', '=', '"led"'))


# ---------- 4. object, biến scene ở các màn chơi ----------
for L in (l for l in d['layouts'] if l['name'] in CAC_MAN):
    ob = {o['name']: o for o in L['objects']}
    lkn = ob['LinhKien']
    for h in range(4):
        dat_anim(lkn, 'led_%d' % h, 'assets/nhom_1811/led_%d.png' % h)
        dat_anim(lkn, 'led_kh_%d' % h, 'assets/o_tam/led_kh_%d.png' % h)
    dat_anim(ob['OKhay'], 'led', 'assets/nhom_1811/icon_led.png'); dat_anim(ob['OKhay'], 'led_kh', 'assets/o_tam/icon_led_kh.png')
    dat_anim(ob['HinhThat'], 'led', 'assets/nhom_1811/led_1.png')
    dat_anim(ob['TheKiHieu'], 'led', 'assets/o_tam/the_led.png')
    # object mới
    nst = copy.deepcopy(ob['NutManTiep']); nst['name'] = 'NutSoTayBang'; nst['animations'] = [anim('n', 'assets/Nut_sotay.png')]
    icm = copy.deepcopy(ob['OKhay']); icm['name'] = 'IconDoMoi'; icm['variables'] = []; icm['behaviors'] = []; icm['effects'] = []
    tdm = copy.deepcopy(ob['TxtSoTay']); tdm['name'] = 'TxtDoMoi'; tdm['variables'] = []
    tdm['color'] = {'r': 255, 'g': 214, 'b': 90}; tdm['content']['color'] = '255;214;90'
    msd = copy.deepcopy(lkn); msd['name'] = 'ManhSoDo'; msd['variables'] = [bien('Anim', ''), bien('Nhoe', 0)]; msd['behaviors'] = []; msd['effects'] = []
    nsd = copy.deepcopy(ob['KhungNhiemVu']); nsd['name'] = 'NenSoDo'; nsd['variables'] = []; nsd['behaviors'] = []
    def chu(ten, s, co, mau):
        t = copy.deepcopy(ob['TxtTieuDeKhay']); t['name'] = ten; t['variables'] = []; t['behaviors'] = []
        t['string'] = t['content']['text'] = s; t['characterSize'] = t['content']['characterSize'] = co
        t['color'] = {'r': mau[0], 'g': mau[1], 'b': mau[2]}; t['content']['color'] = '%d;%d;%d' % mau
        return t
    moi_ob = [nst, icm, tdm, msd, nsd, chu('TxtSoDo', 'Sơ đồ', 20, (242, 178, 51)), chu('NutXemLai', 'Xem lại sơ đồ', 16, (255, 255, 255)),
              chu('TxtNhoe', '?', 26, (255, 255, 255))]
    L['objects'] += moi_ob
    L['objectsFolderStructure']['children'] += [{'objectName': o['name']} for o in moi_ob]
    V = {v['name']: v for v in L['variables']}
    for ten, gt in (('DemXoay', 0), ('DemDC', 0), ('KhopDC', 0), ('SoDoKieu', ''), ('SoLanXemLai', 0), ('DangHienSoDo', 0)):
        if ten not in V: L['variables'].append(bien(ten, gt))
    V['SoLuongKhay']['children'].append(bien('led', 0))


# ---------- 5. Sổ tay: 6 trang, chỉ hiện trang đã nhận đồ ----------
ST = lay('SoTay')
ob = {o['name']: o for o in ST['objects']}
dat_anim(ob['IconST'], 'led', 'assets/nhom_1811/icon_led.png'); dat_anim(ob['HinhThatST'], 'led', 'assets/nhom_1811/led_1.png')
dat_anim(ob['HinhKiHieuST'], 'led', 'assets/o_tam/led_kh_1.png')
ob['HinhKiHieuST']['animations'] = [a for a in ob['HinhKiHieuST']['animations'] if a['name'] != 'den']
for ten, dx in (('OBieuTuong', 0), ('IconST', 11), ('KhoaST', 32)):
    goc = next(i for i in ST['instances'] if i['name'] == ten and i['initialVariables'][0]['value'] == 4)
    m = copy.deepcopy(goc); m['persistentUuid'] = str(uuid.uuid4()); m['x'] += 104; m['initialVariables'] = [bien('ViTri', 5)]
    ST['instances'].append(m)
ST['variables'] += [bien('SoTrangMo', 0)]
SE = ST['events']
kt, _ = tim(SE, 'SceneJustBegins', 'Sổ tay của Đóm')
kt['events'].insert(0, EV([C('GroupExists', '"DienDom"', '"DaXemHuongDan"')], [A('SetNumberVariable', 'Sao.L0', '=', '1')]))
rp = next(e for e in kt['events'] if e['type'].endswith('Repeat'))
rp['events'].insert(0, EV([SO('Sao["L" + ToString(SoTayTrang[Dem].MoKhoa)]', '>', '0')], [A('SetNumberVariable', 'SoTrangMo', '+', '1')]))
kt['events'].append(EV([C('NumberVariable', 'TrangSoTayMo', '>=', '0')],
                       [A('SetNumberVariable', 'TrangST', '=', 'TrangSoTayMo'), A('SetNumberVariable', 'TrangSoTayMo', '=', '-1')]))
for e, _ in tat_ca(SE):
    if 'comment' in e and e['comment'].startswith('SỔ TAY CỦA ĐÓM'):
        e['comment'] = ('SỔ TAY CỦA ĐÓM. Nội dung 6 trang nằm ở biến toàn cục SoTayTrang (thứ tự = thứ tự nhận đồ): Ma, Ten, MoKhoa (thắng màn này thì nhận đồ, '
                        '0 = xong màn hướng dẫn), KiHieu (màn mở kí hiệu), MoTa, GhiChu (mỗi câu kèm màn phải thắng). Trang của đồ chưa nhận thì không hiện '
                        '(SoTrangMo = số trang đã mở, hàng biểu tượng tự căn giữa). Vào từ nút SỔ TAY trên bảng thắng thì mở đúng trang TrangSoTayMo.')
    if 'comment' in e and e['comment'].startswith('Ô biểu tượng'):
        e['comment'] = 'Hàng biểu tượng: chỉ hiện biểu tượng của trang đã mở, xếp giữa màn hình; biểu tượng trang đang xem sáng hơn.'
hang, _ = tim(SE, 'ChangeColor(OBieuTuong, "120;120;150")')
hang_ds = next(ds for e, ds in tat_ca(SE) if e is hang)
X0 = '640 - (SoTrangMo * 104 - 18) / 2 + %s.ViTri * 104'
hang_ds += [
    FE('OBieuTuong', [], [A('MettreX', 'OBieuTuong', '=', X0 % 'OBieuTuong'), A('Show', 'OBieuTuong', '')],
       [EV([C('NumberObjectVariable', 'OBieuTuong', 'ViTri', '>=', 'SoTrangMo')], [A('Hide', 'OBieuTuong')])]),
    FE('IconST', [], [A('MettreX', 'IconST', '=', (X0 % 'IconST') + ' + 11'), A('Show', 'IconST', '')],
       [EV([C('NumberObjectVariable', 'IconST', 'ViTri', '>=', 'SoTrangMo')], [A('Hide', 'IconST')])]),
    EV([], [A('Hide', 'KhoaST')])]
vm, dsvm = tim(SE, 'IsCursorOnObject(NutVeMenu', 'Scene(, "Menu"')
vm['conditions'].append(C('NumberVariable', 'TuBangThang', '=', '0'))
dsvm.insert(dsvm.index(vm) + 1, EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutVeMenu', '', 'yes', ''), C('NumberVariable', 'TuBangThang', '=', '1')],
                                   [A('SetNumberVariable', 'TuBangThang', '=', '0'), A('Scene', '', '"ChonLevel"', '')]))
dsvm.insert(dsvm.index(vm) + 1, GHI('Vào Sổ tay từ bảng thắng (TuBangThang = 1) thì nút quay lại đưa về bản đồ làng để chơi tiếp.'))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 19')
