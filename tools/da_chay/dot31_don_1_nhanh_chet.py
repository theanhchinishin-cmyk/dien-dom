# Đợt 31, dọn code phần 1: xoá các nhánh event không bao giờ chạy (đóng GDevelop trước khi chạy):
#   python -I -X utf8 tools/da_chay/dot31_don_1_nhanh_chet.py
# Các món cũ đã bỏ khỏi 20 màn: hộp pin, ampe kế, vôn kế, vật cách điện (thìa, đinh, cao su, thước, điện thoại),
# điểm rẽ nhánh, kí hiệu lấy thẳng từ khay (nguon_kh, den_kh, congtac_kh), Đóm nhờ tắt/bật đèn, màn hướng dẫn, phím F3.
# Biến của các luật đó luôn giữ một giá trị, nên event nào hỏi giá trị khác thì không bao giờ chạy.
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
assert any(x['name'] == 'Kiểm tra mạch - Nhánh đo' for x in d['externalEvents']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot31.json')

SONG = {'pin', 'den', 'congtac', 'diot', 'led', 'day_goc', 'day_thang', 'o_khoa'}
# Biến luôn giữ đúng một giá trị trong 20 màn
HANG_SO = {'CoHopPin': 0, 'BuocBatTat': 0, 'KiemTraNgam': 0, 'TuCongTac': 0, 'CoYeuCauBatTat': 0, 'ChiThaONetDut': 0,
           'VonKeNoiTiep': 0, 'AmpeTrenNhanhDo': 0, 'NhanhDoChapMach': 0, 'AmpeNguoc': 0, 'VonNguoc': 0,
           'CanAmpe': 0, 'CanVon': 0, 'CanCongTac': 0, 'SoBayF3': 0, 'SoDiemRe': 0, 'AmpeDoDuoc': 0, 'VonDoDuoc': 0,
           'NhanhDoBiHo': 0, 'SoPinTrongHop': 0, 'NganPinNguoc': 0, 'GoiYCoVien': 0, 'SoKiHieuDaHoc': 0,
           'BienKiHieuKhiThang': '', 'TrangThaiDiNhanh': ''}
BIEN_DOI_TUONG_HANG_SO = {'CanhNhanh': ''}
MA_CHET = {'PIN_NGANG', 'E2', 'E6', 'DIENTHOAI', 'THIEU_PIN', 'THIEU_CONGTAC', 'PIN_THUA', 'E5', 'E7', 'E9',
           'CAN_AMPE', 'CAN_VON', 'CAN_CONGTAC', 'DAY_THUA'}
BIEN_BO = set(HANG_SO) | {'TenVat', 'Re1Cot', 'Re1Hang', 'Re2Cot', 'Re2Hang', 'Re1Canh', 'Re2Canh', 'LanBamF3'}
BIEN_DT_BO = {'TrenMach', 'DanDien', 'CanhNhanh'}


def so_sanh(gt, op, k):
    return {'=': gt == k, '!=': gt != k, '<': gt < k, '>': gt > k, '<=': gt <= k, '>=': gt >= k}[op]


def gia_tri(c):
    """True/False nếu điều kiện luôn đúng/luôn sai; None nếu không biết."""
    t, p = c['type']['value'], c['parameters']
    kq = None
    if t in ('NumberVariable', 'StringVariable') and p[0] in HANG_SO:
        k = p[2]
        if t == 'NumberVariable':
            try:
                kq = so_sanh(HANG_SO[p[0]], p[1], float(k))
            except ValueError:
                return None
        elif k.startswith('"') and k.endswith('"') and k.count('"') == 2:
            kq = so_sanh(HANG_SO[p[0]], p[1], k[1:-1])
    elif t == 'StringObjectVariable' and p[0] == 'LinhKien' and p[1] == 'Loai' and p[3].startswith('"'):
        x = p[3].strip('"')
        if x in SONG:
            return None
        kq = p[2] != '='          # Loai = món đã bỏ: luôn sai; Loai != món đã bỏ: luôn đúng
    elif t == 'StringObjectVariable' and p[1] in BIEN_DOI_TUONG_HANG_SO and p[3].startswith('"'):
        kq = so_sanh(BIEN_DOI_TUONG_HANG_SO[p[1]], p[2], p[3].strip('"'))
    elif p and p[0] == 'HopPin':
        kq = False
    elif t == 'StringVariable' and p[0] == 'KetQua' and p[1] == '=' and p[2].strip('"') in MA_CHET:
        kq = False
    elif t == 'StringVariable' and p[0] == 'TrangThaiDi' and p[1] == '=' and p[2].strip('"') in {'E2', 'PIN_THUA'}:
        kq = False
    elif t == 'StringVariable' and p[0] == 'TrangThaiGame' and p[1] == '!=' and p[2] == '"hd_xong"':
        kq = True
    elif t == 'NumberVariable' and p[0] == 'LevelHienTai' and p[1] == '=' and p[2] == '0':
        kq = False
    elif t == 'NumberObjectVariable' and p[1] == 'DanDien':
        kq = False                # chỉ event "vật không dẫn điện → E2" hỏi DanDien
    elif t == 'KeyReleased' and p[1] == 'F3':
        kq = False
    elif t == 'BuiltinCommonInstructions::CompareStrings' and '"vat_"' in p[2]:
        kq = False
    if kq is not None and c['type'].get('inverted'):
        kq = not kq
    return kq


def don_dieu_kien(ds):
    """Dọn một danh sách điều kiện. Trả về False nếu cả danh sách luôn sai."""
    giu = []
    for c in ds:
        if c['type']['value'] == 'BuiltinCommonInstructions::Or':
            sub = []
            dung = False
            for s in c['subInstructions']:
                g = gia_tri(s)
                if g is True:
                    dung = True
                elif g is None:
                    sub.append(s)
            if dung:
                continue
            if not sub:
                return False
            if len(sub) == 1:
                giu.append(sub[0])
            else:
                c['subInstructions'] = sub
                giu.append(c)
            continue
        g = gia_tri(c)
        if g is False:
            return False
        if g is None:
            giu.append(c)
    ds[:] = giu
    return True


def la_hanh_dong_bo(a):
    t, p = a['type']['value'], a['parameters']
    if not p:
        return False
    if t.startswith('Set') and t.endswith('Variable') and 'Object' not in t:
        goc = p[0].split('.')[0].split('[')[0]
        if goc in BIEN_BO:
            return True
        if goc == 'SoLuongKhay' and '.' in p[0] and p[0].split('.')[1] not in SONG:
            return True
    if 'ObjectVariable' in t and t.startswith('Set') and len(p) > 1 and p[1] in BIEN_DT_BO:
        return True
    if t == 'Delete' and p[1] == 'TxtSoDo':
        return True
    return False


dem = {'event': 0, 'hanh_dong': 0}


def don(evs):
    giu = []
    for e in evs:
        if e.get('disabled'):
            dem['event'] += 1
            continue
        if 'conditions' in e and not don_dieu_kien(e['conditions']):
            dem['event'] += 1
            continue
        if 'whileConditions' in e and not don_dieu_kien(e['whileConditions']):
            dem['event'] += 1
            continue
        if 'actions' in e:
            n = len(e['actions'])
            e['actions'] = [a for a in e['actions'] if not la_hanh_dong_bo(a)]
            dem['hanh_dong'] += n - len(e['actions'])
        if 'events' in e:
            don(e['events'])
        rong = (e['type'] == 'BuiltinCommonInstructions::Standard' and not e.get('conditions')
                and not e.get('actions') and not e.get('events'))
        if rong:
            dem['event'] += 1
            continue
        giu.append(e)
    evs[:] = giu


for ten, evs in moi_danh_sach(d):
    don(evs)

# Bỏ trang "Nhánh đo" (chỉ chạy khi có điểm rẽ nhánh) và màn hướng dẫn (đợt 26 đã bỏ, không còn đường vào).
d['externalEvents'] = [x for x in d['externalEvents'] if x['name'] not in ('Kiểm tra mạch - Nhánh đo', 'Màn hướng dẫn')]
CHUNG = ext(d, 'Sự kiện chung các màn')
CHUNG[:] = [e for e in CHUNG if not ('Nhánh đo' in e.get('comment', '') or e.get('target') == 'Kiểm tra mạch - Nhánh đo')]
d['layouts'] = [l for l in d['layouts'] if l['name'] != 'HuongDan']
# Bố cục ngoài: L0 (màn hướng dẫn), L<n>_GoiY (gợi ý kiểu cũ, gợi ý đợt 26 đọc DapAn nên không dùng tới)
d['externalLayouts'] = [x for x in d['externalLayouts'] if x['name'] != 'L0' and not x['name'].endswith('_GoiY')]
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
DL['children'] = [c for c in DL['children'] if c['name'] != 'L0']
# Khoá dữ liệu màn không còn ai đọc
KHOA_BO = {'CoHopPin', 'CoYeuCauBatTat', 'ChiThaONetDut', 'GoiYCoVien', 'CanAmpe', 'CanVon', 'CanCongTac', 'SoBayF3',
           'BienKiHieuKhiThang', 'BienKiHieuKhiDat', 'SoKiHieuDaHoc', 'GoiY2', 'GoiY3', 'YeuCauTat', 'YeuCauBat', 'YeuCauXong'}
for st in DL['children']:
    st['children'] = [c for c in st['children'] if c['name'] not in KHOA_BO]
    kh = next(c for c in st['children'] if c['name'] == 'Khay')
    kh['children'] = [c for c in kh['children'] if c['name'] in SONG]
# Danh sách loại đồ trong khay và bảng tên dụng cụ: chỉ giữ đồ còn dùng (kìm giữ lại vì bảng thắng màn 2 báo "đồ mới: kìm")
TT = next(v for v in d['variables'] if v['name'] == 'ThuTuKhay')
TT['children'] = [c for c in TT['children'] if c.get('value') in SONG]
DC = next(v for v in d['variables'] if v['name'] == 'DungCu')
DC['children'] = [c for c in DC['children'] if c['name'] in SONG | {'kim'}]

# Menu: nút Chơi có hai nhánh giống hệt nhau (đã xem hướng dẫn hay chưa đều vào bản đồ)
M = scene(d, 'Menu')['events']
e = tim(M, 'MouseButtonReleased(, Left) & IsCursorOnObject(NutPlay')
assert len(e['events']) == 2 and all('Scene(, "ChonLevel", )' in ren(x) for x in e['events'])
e['events'] = []
e['actions'] = [A('Scene', '', '"ChonLevel"', '')]
# Sổ tay: trang của màn hướng dẫn (Sao.L0) không còn
ST = scene(d, 'SoTay')['events']
n = xoa_event(ST, lambda e: 'DaXemHuongDan' in ren(e))
assert n == 1

save(d)
print('đã xoá', dem['event'], 'event và', dem['hanh_dong'], 'hành động không bao giờ chạy; bỏ trang Nhánh đo, màn hướng dẫn, 20 bố cục _GoiY')
