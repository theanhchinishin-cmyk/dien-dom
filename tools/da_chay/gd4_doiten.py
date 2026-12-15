# Đợt sửa 4, bước 1: đổi tên biến và object cho thống nhất, dễ đọc. Chỉ đổi tên, không đổi logic.
# Quy ước:
#   Object: Nut... = nút bấm, Txt... = chữ, Nhom... = nhóm object, Vien.../Nen... = hình trang trí.
#   Biến: viết đủ chữ tiếng Việt không dấu, mỗi từ viết hoa chữ đầu (SoLanSai, CanhVao...).
#   Cot / Hang = cột / hàng của ô trên bảng mạch (0..7, 0..4).
import json, re, sys

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))

# ---- Tên object (theo từng scene) ----
OBJ_LEVEL = {
    'Manh': 'LinhKien', 'Quang': 'QuangSang', 'VienChon': 'VienKim', 'KhungNV': 'KhungNhiemVu',
    'KhayO': 'OKhay', 'KhayGo': 'NutKim', 'TxtNhanGo': 'TxtKim', 'TxtTenLevel': 'TxtTenMan', 'ManToi': 'NenToi',
    'UIPhai': 'NhomKhungPhai', 'UIThoai': 'NhomBongThoai', 'UIKhay': 'NhomKhay', 'NutUI': 'NhomNutPhai',
    'KhayHover': 'NhomOKhay', 'BangPos': 'NhomBangThangTruot', 'BangSpr': 'NhomBangThangHinh',
    'BangTxt': 'NhomBangThangChu', 'NutBang': 'NhomNutBangThang',
}
OBJ_CHON = {
    'Den': 'CotDen', 'VienChon': 'VienDenChon', 'Panel': 'BangThongTin', 'SaoPanel': 'SaoBangThongTin',
    'TxtPanelChang': 'TxtBangChang', 'TxtPanelTen': 'TxtBangTenMan', 'TxtDen': 'TxtSoMan',
    'TxtMetaChang': 'TxtSaoChang', 'NutMap': 'NhomNutBanDo',
}
XOA_CHON = {'Nen', 'NhanChuong', 'TxtChuong', 'TxtGoiY'}  # object không dùng trong scene ChonLevel

# ---- Biến của object (dùng chung mọi scene; vài object có tên riêng) ----
VAR_OBJ = {
    'KhoKey': 'LoaiKhay', 'Khoa': 'CoDinh', 'CucCong': 'CanhCucCong', 'Ho': 'CanhHo', 'Keo': 'DangBiKeo',
    'TuKhay': 'LayTuKhay', 'Lac': 'DangLac', 'KH': 'LaKiHieu', 'BienKH': 'BuocBienKiHieu',
    'S': 'TiLe', 'SS': 'TiLe', 'Muc': 'TiLeMucTieu', 'Tho': 'CoNhipTho', 'Idx': 'ThuTu',
    'So': 'SoThuTu', 'BaseX': 'GocX', 'BaseY': 'GocY',
}
VAR_OBJ_RIENG = {
    ('KhayO', 'Loai'): 'LoaiKhay', ('KhayO', 'LoaiManh'): 'LoaiVat', ('TxtKhay', 'Loai'): 'LoaiKhay',
}

# ---- Biến scene ----
VAR_LEVEL = {
    'K': 'MaMan', 'CoHop': 'CoHopPin', 'Kho': 'SoLuongKhay', 'KhoaKho': 'LoaiKhayDangXet', 'KhayX': 'ViTriKhayX',
    'I': 'DemO', 'DangNhan': 'DangGiuChuot', 'OX': 'OThaCot', 'OY': 'OThaHang', 'ChoPhep': 'OChoPhepTha',
    'Chiem': 'ODaCoVat', 'ChayNgam': 'KiemTraNgam', 'X': 'DiCot', 'Y': 'DiHang', 'VaoTu': 'CanhVao',
    'RaTu': 'CanhRa', 'Buoc': 'SoBuocDi', 'TrangThai': 'TrangThaiDi', 'LoiX': 'OLoiCot', 'LoiY': 'OLoiHang',
    'SoNgan': 'NganPinNguoc', 'SoPin': 'SoPinTrongHop', 'SaiSo': 'SoLanSai', 'GoiYMuc': 'SoGoiYDaMo',
    'GoiYDung': 'SoGoiYDaDung', 'L5Buoc': 'BuocBatTat', 'OffPhai': 'DoLechKhungPhai', 'OffKhay': 'DoLechKhay',
    'OffThoai': 'DoLechThoai', 'OffBang': 'DoLechBangThang', 'IntroXong': 'DaVaoManXong', 'ThoaiCu': 'CauThoaiCu',
    'ChoKeo': 'ChoNhacKhoiKhay', 'KeoTuX': 'ChuotBamX', 'KeoTuY': 'ChuotBamY', 'KeoLoai': 'LoaiKhayDangKeo',
    'KeoLoaiManh': 'LoaiVatDangKeo', 'CoYeuCau': 'CoYeuCauBatTat', 'ChiONetDut': 'ChiThaONetDut',
    'GoiYVien': 'GoiYCoVien', 'SoSai': 'SoBayF3', 'LanSai': 'LanBamF3', 'KhiDat': 'BienKiHieuKhiDat',
    'KhiThang': 'BienKiHieuKhiThang', 'LoiKH': 'LoiGiaiThichKiHieu', 'NguonX': 'NguonCot', 'NguonY': 'NguonHang',
    'VonChinh': 'VonKeNoiTiep', 'CoAmpe': 'AmpeDoDuoc', 'CoVon': 'VonDoDuoc', 'NhanhHo': 'NhanhDoBiHo',
    'NhanhE5': 'AmpeTrenNhanhDo', 'NhanhE3': 'NhanhDoChapMach', 'NSoRe': 'SoDiemRe', 'NhX0': 'Re1Cot',
    'NhY0': 'Re1Hang', 'NhX1': 'Re2Cot', 'NhY1': 'Re2Hang', 'NhC0': 'Re1Canh', 'NhC1': 'Re2Canh',
    'TT2': 'TrangThaiDiNhanh',
}
VAR_MENU = {'Tam': 'GiaTriDoc', 'LogoY': 'LogoGocY', 'PlayY': 'NutPlayGocY', 'ColY': 'NutSoTayGocY'}
VAR_CHON = {'Chon': 'ManDangChon'}

# ---- Khóa trong DuLieuLevel ----
DL = {
    'CoHop': 'CoHopPin', 'CoYeuCau': 'CoYeuCauBatTat', 'ChiONetDut': 'ChiThaONetDut', 'GoiYVien': 'GoiYCoVien',
    'SoSai': 'SoBayF3', 'KhiDat': 'BienKiHieuKhiDat', 'KhiThang': 'BienKiHieuKhiThang', 'LoiKH': 'LoiGiaiThichKiHieu',
    'YcTat': 'YeuCauTat', 'YcBat': 'YeuCauBat', 'YcXong': 'YeuCauXong',
}

OBJVAR_INSTR = {'SetNumberObjectVariable', 'SetStringObjectVariable', 'NumberObjectVariable', 'StringObjectVariable'}
CHUOI = re.compile(r'("(?:[^"\\]|\\.)*")')


def doi_var_obj(obj, v):
    return VAR_OBJ_RIENG.get((obj, v), VAR_OBJ.get(v, v))


def doi_bieu_thuc(s, OBJ, VAR):
    parts = CHUOI.split(s)
    for i in range(0, len(parts), 2):
        p = parts[i]
        # Object.BienCuaObject
        def f1(m):
            o, v = m.group(1), m.group(2)
            if o in OBJ or o in OBJ.values() or o in ALL_OBJ:
                return OBJ.get(o, o) + '.' + doi_var_obj(o, v)
            return m.group(0)
        p = re.sub(r'(?<![\w.\]])([A-Za-z_]\w*)\.([A-Za-z_]\w*)(?![\w(])', f1, p)
        # DuLieuLevel[...].Khoa
        p = re.sub(r'\]\.(\w+)', lambda m: '].' + DL.get(m.group(1), m.group(1)), p)
        # tên đứng một mình: object hoặc biến scene
        def f3(m):
            w = m.group(1)
            return OBJ.get(w, VAR.get(w, w))
        p = re.sub(r'(?<![\w.])([A-Za-z_]\w*)(?![\w(])', f3, p)
        parts[i] = p
    return ''.join(parts)


def doi_lenh(ins, OBJ, VAR):
    t = ins['type']['value']
    ps = ins['parameters']
    obj0 = ps[0] if ps else ''
    for i, p in enumerate(ps):
        if p in OBJ:
            ps[i] = OBJ[p]
        elif t in OBJVAR_INSTR and i == 1:
            head, _, tail = p.partition('.')
            ps[i] = doi_var_obj(obj0, head) + ('.' + tail if tail else '')
        else:
            ps[i] = doi_bieu_thuc(p, OBJ, VAR)
    for s in ins.get('subInstructions', []):
        doi_lenh(s, OBJ, VAR)


def doi_events(evs, OBJ, VAR):
    for e in evs:
        if 'object' in e and e['object'] in OBJ:
            e['object'] = OBJ[e['object']]
        for k in ('conditions', 'actions', 'whileConditions'):
            for ins in e.get(k, []):
                doi_lenh(ins, OBJ, VAR)
        if 'repeatExpression' in e:
            e['repeatExpression'] = doi_bieu_thuc(e['repeatExpression'], OBJ, VAR)
        doi_events(e.get('events', []), OBJ, VAR)


def doi_bien_obj_list(obj_name, lst):
    for v in lst:
        v['name'] = doi_var_obj(obj_name, v['name'])


def doi_folder(node, OBJ, xoa):
    ch = node.get('children', [])
    node['children'] = [c for c in ch if c.get('objectName') not in xoa]
    for c in node['children']:
        if 'objectName' in c:
            c['objectName'] = OBJ.get(c['objectName'], c['objectName'])
        doi_folder(c, OBJ, xoa)


ALL_OBJ = set()
for l in d['layouts']:
    for o in l['objects']:
        ALL_OBJ.add(o['name'])
    for g in l.get('objectsGroups', []):
        ALL_OBJ.add(g['name'])


def doi_scene(l, OBJ, VAR, xoa=()):
    l['objects'] = [o for o in l['objects'] if o['name'] not in xoa]
    l['instances'] = [i for i in l['instances'] if i['name'] not in xoa]
    for o in l['objects']:
        doi_bien_obj_list(o['name'], o.get('variables', []))
        o['name'] = OBJ.get(o['name'], o['name'])
    for i in l['instances']:
        doi_bien_obj_list(i['name'], i.get('initialVariables', []))
        i['name'] = OBJ.get(i['name'], i['name'])
    for g in l.get('objectsGroups', []):
        g['name'] = OBJ.get(g['name'], g['name'])
        for x in g['objects']:
            x['name'] = OBJ.get(x['name'], x['name'])
    for v in l['variables']:
        v['name'] = VAR.get(v['name'], v['name'])
    if 'objectsFolderStructure' in l:
        doi_folder(l['objectsFolderStructure'], OBJ, set(xoa))
    doi_events(l['events'], OBJ, VAR)


for l in d['layouts']:
    n = l['name']
    if n == 'Menu':
        doi_scene(l, {}, VAR_MENU)
    elif n == 'ChonLevel':
        doi_scene(l, OBJ_CHON, VAR_CHON, XOA_CHON)
    elif n.startswith('Level'):
        doi_scene(l, OBJ_LEVEL, VAR_LEVEL)
    else:
        doi_scene(l, {}, {})

for x in d['externalEvents']:
    doi_events(x['events'], OBJ_LEVEL, VAR_LEVEL)

for x in d['externalLayouts']:
    for i in x['instances']:
        doi_bien_obj_list(i['name'], i.get('initialVariables', []))
        i['name'] = OBJ_LEVEL.get(i['name'], i['name'])

dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
for c in dl['children']:
    for k in c['children']:
        k['name'] = DL.get(k['name'], k['name'])

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đổi tên')
