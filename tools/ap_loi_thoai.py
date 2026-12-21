# Đưa lời thoại từ tools/noidung/man_moi.py vào Đóm.json. Chạy lại bao nhiêu lần cũng được (đóng GDevelop trước):
#   python -I -X utf8 tools/ap_loi_thoai.py
# Sửa lời: sửa man_moi.py (hoặc nhận file Word nhóm sửa rồi chép câu vào man_moi.py), rồi chạy script này.
# Lời chép từ file PDF cốt truyện của nhóm (tên màn, câu Đóm nói khi vào / qua màn, các đoạn truyện) nằm ở
# tools/noidung/cot_truyen.py; chữ màn hình cuối game ghi vào biến Truyen.KetThuc của scene CotTruyen (các đoạn truyện là video từ đợt 35).
# (Các script xuất lời ra Word cho nhóm sửa là bản cũ, nằm ở tools/da_chay/xuat_loi_thoai_*.py.)
import json, shutil, sys
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI, SO_TAY, CAU_CHUNG
from cot_truyen import TEN_NHA, LOI_DOM, KET_THUC

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'   # đối số: chạy thử trên bản sao
d = json.load(open(P, encoding='utf8'))
if P == 'Đóm.json': shutil.copy(P, '_x/sao_luu/Dom.before-ap-loi-thoai.json')
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def ins(c): return ('NOT ' if c['type'].get('inverted') else '') + c['type']['value'] + '(' + ', '.join(c['parameters']) + ')' + ''.join(ins(s) for s in c.get('subInstructions', []))
def ren(e): return ' & '.join(ins(c) for c in e.get('conditions', [])) + ' -> ' + ' ; '.join(ins(a) for a in e.get('actions', []))
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
# Đợt 36: chữ trong khung có độ rộng cố định (câu bảng thắng, Sổ tay) không để một chữ lẻ rơi xuống dòng cuối:
# nối hai chữ cuối câu bằng dấu cách không ngắt dòng (\u00a0), và không tách 'cực' / 'đầu' khỏi dấu + −.
import re
def lien(s):
    s = re.sub(r' ([+−])(?=[ ,]|$)', '\u00a0\\1', s)
    i = s.rfind(' ')
    return s[:i] + '\u00a0' + s[i + 1:] if i > 0 else s
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def dat_thoai(evs, cau, *dau_hieu, so=1):
    """Đặt câu cho mọi hành động "TxtThoai = ..." trong các event khớp đủ dấu hiệu. so = số event phải tìm thấy."""
    kq = [e for e in duyet(evs) if 'comment' not in e and all(x in ren(e) for x in dau_hieu)]
    assert len(kq) == so, (dau_hieu, len(kq))
    for e in kq:
        a = [a for a in e['actions'] if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai']
        assert len(a) == 1, dau_hieu
        a[0]['parameters'][2] = q(cau)

# 1. Dữ liệu từng màn
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
def gan(st, ten, gt):
    c = next(c for c in st['children'] if c['name'] == ten); c['value'] = gt
# đợt 31: GoiY1-3, YeuCau... không còn trong game (gợi ý đọc đáp án DapAn); NhiemVu, BaiHoc không còn ai đọc
TRUONG = {'GiaiThich': 'LoiGiaiThichKiHieu', 'SoTayTieuDe': 'SoTayTieuDe', 'SoTayNoiDung': 'SoTayNoiDung'}
for n, m in MAN.items():
    st = next(c for c in DL['children'] if c['name'] == 'L%d' % n)
    for k, ten in TRUONG.items():
        gan(st, ten, lien(m.get(k, '')) if k == 'SoTayNoiDung' else m.get(k, ''))
    # đợt 33: tên màn = tên nhà, câu vào màn (MoDau) và qua màn (QuaMan) theo file PDF cốt truyện
    if not any(c['name'] == 'QuaMan' for c in st['children']):
        st['children'].append({'name': 'QuaMan', 'type': 'string', 'value': ''})
    gan(st, 'Ten', TEN_NHA[n]); gan(st, 'MoDau', LOI_DOM[n][0]); gan(st, 'QuaMan', LOI_DOM[n][1])
    # đợt 34: trang Sổ tay có câu "Em đã học" của màn này (bảng thắng: chạm Đóm thì mở đúng trang đó; -1 = trang mặc định)
    trang_so = next((i for i, t in enumerate(SO_TAY) if any(man == n for man, _ in t['GhiChu'])), -1)
    if not any(c['name'] == 'TrangSoTay' for c in st['children']):
        st['children'].append({'name': 'TrangSoTay', 'type': 'number', 'value': -1})
    gan(st, 'TrangSoTay', trang_so)

# 2. Đóm báo lỗi khi bấm Kiểm tra
TB = ext('Đóm thông báo')
for ma, cau in BAO_LOI.items():
    dat_thoai(TB, cau, 'StringVariable(KetQua, =, "%s")' % ma, 'TextObject::String(TxtThoai')

# 3. Câu chung khi chơi
KT, KIM, XV = ext('Kéo thả'), ext('Kìm gỡ vật'), ext('Xoay vật')
dat_thoai(KT, CAU_CHUNG['KHAY_HET'], 'SoLuongKhay[LoaiKhayDangXet], <=, 0')
dat_thoai(KT, CAU_CHUNG['CHUA_KEO'], 'SoLuongKhay[LoaiKhayDangKeo], >, 0', '-> TextObject::String(TxtThoai')
dat_thoai(KT, CAU_CHUNG['CO_SAN'], 'DangLac, =, 1')
dat_thoai(KIM, CAU_CHUNG['CO_SAN'], 'DangLac, =, 1')
dat_thoai(XV, CAU_CHUNG['CO_SAN_XOAY'], 'DangLac, =, 1')   # đợt 26: xoay món có sẵn
dat_thoai(KIM, CAU_CHUNG['CAM_KIM'], 'Create(, KimTheo')

# 5. Sổ tay
ST = next(v for v in d['variables'] if v['name'] == 'SoTayTrang')
for trang, t in zip(ST['children'], SO_TAY):
    assert next(c for c in trang['children'] if c['name'] == 'Ma')['value'] == t['Ma']
    gan(trang, 'Ten', t['Ten']); gan(trang, 'MoTa', lien(t['MoTa']))
    # đợt 36: viết lại cả danh sách ghi chú (thêm được ghi chú mới, vd màn 15)
    gc = next(c for c in trang['children'] if c['name'] == 'GhiChu')
    gc['children'] = [{'name': '', 'type': 'structure', 'children': [{'name': 'Man', 'type': 'number', 'value': man},
                      {'name': 'Cau', 'type': 'string', 'value': lien(cau)}]} for man, cau in t['GhiChu']]

# 6. Chữ màn hình cuối game (scene CotTruyen, biến Truyen.KetThuc). Từ đợt 35 các đoạn truyện là video của nhóm
#    (assets/video/truyen_*.mp4), nên TRUYEN trong cot_truyen.py chỉ còn là lời thoại gốc để tham khảo, không ghi vào game.
def chu(ten, s): return {'name': ten, 'type': 'string', 'value': s}
CT = next((l for l in d['layouts'] if l['name'] == 'CotTruyen'), None)
if CT is None:
    print('chưa có scene CotTruyen (tạo bằng tools/da_chay/dot33_truyen.py), bỏ qua phần truyện')
else:
    TR = next(v for v in CT['variables'] if v['name'] == 'Truyen')
    TR['type'] = 'structure'
    TR['children'] = [{'name': 'KetThuc', 'type': 'structure', 'children': [chu(k, v) for k, v in KET_THUC.items()]}]

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã đưa lời thoại vào game')
