# Đưa lời thoại từ tools/noidung/man_moi.py vào Đóm.json. Chạy lại bao nhiêu lần cũng được (đóng GDevelop trước):
#   python -I -X utf8 tools/ap_loi_thoai.py
# Sửa lời: sửa man_moi.py (hoặc nhận file Word nhóm sửa rồi chép câu vào man_moi.py), chạy script này,
# rồi chạy tools/xuat_loi_thoai_dot10.py để xuất lại file Word.
import json, shutil, sys
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN, BAO_LOI, SO_TAY, HUONG_DAN, CAU_CHUNG

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'   # đối số: chạy thử trên bản sao
d = json.load(open(P, encoding='utf8'))
if P == 'Đóm.json': shutil.copy(P, '_x/sao_luu/Dom.before-ap-loi-thoai.json')
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def ins(c): return ('NOT ' if c['type'].get('inverted') else '') + c['type']['value'] + '(' + ', '.join(c['parameters']) + ')' + ''.join(ins(s) for s in c.get('subInstructions', []))
def ren(e): return ' & '.join(ins(c) for c in e.get('conditions', [])) + ' -> ' + ' ; '.join(ins(a) for a in e.get('actions', []))
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))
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
TRUONG = {'Ten': 'Ten', 'MoDau': 'MoDau', 'GoiY1': 'GoiY1', 'GoiY2': 'GoiY2', 'GoiY3': 'GoiY3', 'GiaiThich': 'LoiGiaiThichKiHieu',
          'YeuCauTat': 'YeuCauTat', 'YeuCauBat': 'YeuCauBat', 'YeuCauXong': 'YeuCauXong', 'SoTayTieuDe': 'SoTayTieuDe', 'SoTayNoiDung': 'SoTayNoiDung'}
for n, m in MAN.items():
    st = next(c for c in DL['children'] if c['name'] == 'L%d' % n)
    for k, ten in TRUONG.items():
        gan(st, ten, m.get(k, ''))
    gan(st, 'NhiemVu', m['MoDau']); gan(st, 'BaiHoc', m['Ten'])
gan(next(c for c in DL['children'] if c['name'] == 'L0'), 'MoDau', HUONG_DAN[0])

# 2. Đóm báo lỗi khi bấm Kiểm tra
TB = ext('Đóm thông báo')
for ma, cau in BAO_LOI.items():
    dat_thoai(TB, cau, 'KiemTraNgam, =, 0', 'KetQua, =, "%s")' % ma)
dat_thoai(TB, CAU_CHUNG['THANG'], 'KetQua, =, "OK")', 'CoYeuCauBatTat, =, 0', 'thang_cho')

# 3. Câu chung khi chơi
KT, KIM, XV = ext('Kéo thả'), ext('Kìm gỡ vật'), ext('Xoay vật')
dat_thoai(KT, CAU_CHUNG['KHAY_HET'], 'SoLuongKhay[LoaiKhayDangXet], <=, 0')
dat_thoai(KT, CAU_CHUNG['CHUA_KEO'], 'SoLuongKhay[LoaiKhayDangKeo], >, 0', '-> TextObject::String(TxtThoai')
dat_thoai(KT, CAU_CHUNG['CO_SAN'], 'DangLac, =, 1')
dat_thoai(KIM, CAU_CHUNG['CO_SAN'], 'DangLac, =, 1')
dat_thoai(XV, CAU_CHUNG['CO_SAN_XOAY'], 'DangLac, =, 1')   # đợt 26: xoay món có sẵn
dat_thoai(KIM, CAU_CHUNG['CAM_KIM'], 'Create(, KimTheo')

# 4. Màn hướng dẫn
HD = ext('Màn hướng dẫn')
# Đợt 19: mạch hướng dẫn 3×3, bỏ bước công tắc nên các bước là 1, 2, 3, 5; câu cuối là khi đèn sáng.
for i, cau in zip((1, 2, 3, 5), HUONG_DAN[:4]):
    dat_thoai(HD, cau, 'NumberVariable(BuocHD, =, %d)' % i, 'BuocHDCu, !=, %d' % i)
dat_thoai(HD, HUONG_DAN[4], 'TrangThaiGame, =, "thang_cho"')
# đợt 26: gợi ý kiểu demo (dò ô sai), không còn câu KHONG_GOI_Y

# 5. Sổ tay
ST = next(v for v in d['variables'] if v['name'] == 'SoTayTrang')
for trang, t in zip(ST['children'], SO_TAY):
    assert next(c for c in trang['children'] if c['name'] == 'Ma')['value'] == t['Ma']
    gan(trang, 'Ten', t['Ten']); gan(trang, 'MoTa', t['MoTa'])
    gc = next(c for c in trang['children'] if c['name'] == 'GhiChu')
    for o, (man, cau) in zip(gc['children'], t['GhiChu']):
        assert next(c for c in o['children'] if c['name'] == 'Man')['value'] == man
        gan(o, 'Cau', cau)

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã đưa lời thoại vào game')
