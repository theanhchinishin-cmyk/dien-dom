# Đợt 24 (24/11): thêm màn 16-20 (chặng 4) theo file "20-Level-Điện-Đóm.xlsx" của nhóm.
#  - Dữ liệu đọc bằng tools/excel_15_level.py (đã mở rộng ra 20 màn) -> tools/noidung/man_moi.py.
#  - Mạch dùng cả bảng 8×5, toàn kí hiệu (các dụng cụ đã mở kí hiệu từ màn 11-14), không sơ đồ, không gợi ý.
#  - Scene Level16..Level20 chép từ Level15 (chỉ khác LevelHienTai); bản đồ làng đã có sẵn nhà 16-20 ở trang 2.
#  - ManCuoi = 20; bảng thắng mở khóa / báo đồ mới tới màn 20.
#  - Sổ tay: thêm 5 dòng ghi chú (màn 16 Dây dẫn, 17 Đèn LED, 18 Điốt, 19 Công tắc, 20 Nguồn điện).
#  - Cách tính sao giữ như cũ (nhóm đã chốt 19/11), chưa theo "★3 ≤ 3 lần thử hỏng, ★2 ≤ 5 lần" ghi trong Excel.
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd24_20_level.py   rồi   python -I -X utf8 tools/ap_loi_thoai.py
import json, uuid, copy, shutil, sys, re
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, SO_TAY

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(l['name'] == 'Level16' for l in d['layouts']), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot24.json')
MOI = range(16, 21)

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
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def duyet(evs):
    for e in evs: yield e; yield from duyet(e.get('events', []))

# ---------- 1. biến toàn cục ----------
G = {v['name']: v for v in d['variables']}
G['ManCuoi']['value'] = 20
dat_bien(d['variables'], 'SoTayTrang', [{'Ma': t['Ma'], 'Ten': t['Ten'], 'MoKhoa': t['MoKhoa'], 'KiHieu': t['KiHieu'], 'MoTa': t['MoTa'],
                                          'GhiChu': [{'Man': m, 'Cau': c} for m, c in t['GhiChu']]} for t in SO_TAY])
TRANG = {t['Ma']: i for i, t in enumerate(SO_TAY)}
def trang_so_tay(n):
    for t in SO_TAY:
        if any(m == n for m, _ in t['GhiChu']): return TRANG[t['Ma']]
    return -1

# ---------- 2. dữ liệu màn 16-20 (cùng khuôn với gd19) ----------
DL = G['DuLieuLevel']
KHAY_RONG = {c['name']: 0 for c in G['DungCu']['children']}
for n in MOI:
    m = MAN[n]
    L = {'BaiHoc': m['Ten'], 'BienKiHieuKhiDat': '', 'BienKiHieuKhiThang': '', 'CanAmpe': 0, 'CanCongTac': 0, 'CanVon': 0,
         'ChiThaONetDut': 0, 'CoHopPin': 0, 'CoYeuCauBatTat': 0, 'GoiY1': m['GoiY1'], 'GoiY2': '', 'GoiY3': '', 'GoiYCoVien': 0,
         'Khay': dict(KHAY_RONG, **m['Khay']), 'KhayThem': ','.join(m.get('KhayThem', [])), 'Moi': m.get('Moi', ''),
         'LoiGiaiThichKiHieu': m.get('GiaiThich', ''), 'MoDau': m['MoDau'], 'NhiemVu': m['MoDau'], 'SoBayF3': 0, 'SoKiHieuDaHoc': 0,
         'SoTayNoiDung': m['SoTayNoiDung'], 'SoTayTieuDe': m['SoTayTieuDe'], 'Ten': m['Ten'], 'TheKiHieu': m.get('The', ''),
         'YeuCauBat': '', 'YeuCauTat': '', 'YeuCauXong': '',
         'TuXoay': 0, 'SoDo': '', 'SoDoHang': 5, 'TrangSoTay': trang_so_tay(n),
         'DapAn': [{'Loai': v[0], 'Cot': v[1], 'Hang': v[2], 'Huong': v[3]} for v in m['DapAn']], 'DungCho': []}
    # giữ đúng thứ tự trường như các màn cũ
    mau = next(c for c in DL['children'] if c['name'] == 'L15')
    thu_tu = [c['name'] for c in mau['children']]
    assert set(thu_tu) == set(L), set(thu_tu) ^ set(L)
    dat_bien(DL['children'], 'L%d' % n, {k: L[k] for k in thu_tu})
# TrangSoTay của các màn cũ có thể đổi vì thêm ghi chú -> không đổi màn 1-15
DL['children'].sort(key=lambda c: c['name'])

def vat(v, co_san):
    loai, c, h, huong = v[:4]
    bd = [bien('Loai', loai), bien('Huong', huong), bien('CoDinh', 0 if (not co_san or 'sua' in v[4:]) else 1)]
    if loai == 'congtac': bd.append(bien('Bat', 0 if 'mo' in v[4:] else 1))
    if co_san: bd.append(bien('CoSan', 1))
    return inst('LinhKien', 40 + 96 * c, 60 + 96 * h, 5, bd)
for n in MOI:
    m = MAN[n]
    d['externalLayouts'] += [
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d' % n, 'instances': [vat(v, True) for v in m['CoSan']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_Dung' % n, 'instances': [vat(v, False) for v in m['LoiGiai']]},
        {'associatedLayout': 'Level%d' % n, 'name': 'L%d_GoiY' % n, 'instances': []}]

# ---------- 3. scene Level16..20 chép từ Level15 ----------
L15 = next(l for l in d['layouts'] if l['name'] == 'Level15')
s15 = json.dumps(L15, ensure_ascii=False)
assert s15.count('LevelHienTai", "=", "15"') == 1, s15.count('LevelHienTai", "=", "15"')
vi_tri = d['layouts'].index(L15)
for k, n in enumerate(MOI, 1):
    s = s15.replace('LevelHienTai", "=", "15"', 'LevelHienTai", "=", "%d"' % n)
    s = s.replace('"Level15"', '"Level%d"' % n).replace('"Màn 15"', '"Màn %d"' % n)
    s = s.replace('Scene của màn 15:', 'Scene của màn %d:' % n).replace('DuLieuLevel.L15', 'DuLieuLevel.L%d' % n)
    L = json.loads(s)
    for i in L['instances']: i['persistentUuid'] = str(uuid.uuid4())
    d['layouts'].insert(vi_tri + k, L)
assert [l['name'] for l in d['layouts']][vi_tri:vi_tri + 6] == ['Level%d' % n for n in range(15, 21)]

# ---------- 4. bảng thắng: mở khóa và báo đồ mới tới màn 20 ----------
TM = ext('Thắng màn')
doi = 0
for e in duyet(TM):
    for c in e.get('conditions', []):
        if c['parameters'] == ['LevelHienTai', '<', '15']: c['parameters'][2] = 'ManCuoi'; doi += 1
assert doi == 2, doi

# ---------- 5. ghi chú trong event ----------
for e in duyet(ext('Sự kiện chung các màn')):
    if 'comment' in e and 'Level1…Level15' in e['comment']:
        e['comment'] = e['comment'].replace('Level1…Level15', 'Level1…Level20').replace('15 màn dùng CHUNG', '20 màn dùng CHUNG')

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 24:', [l['name'] for l in d['layouts']])
