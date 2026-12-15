# Nhập lời thoại nhóm sửa (file Word LOI_THOAI_DIEN_DOM_moi.docx, cột "Nhóm sửa") vào tools/noidung/man_moi.py.
# Câu nhóm sửa luôn được ưu tiên. Dòng nhóm chưa sửa thì dùng câu viết lại theo giọng của nhóm (bảng VIET_LAI bên dưới).
# Quy ước của nhóm: câu ngắn kiểu nói chuyện, nối bằng dấu phẩy, "cậu ... nhé/nha", KHÔNG có dấu chấm cuối câu;
# công tắc thật (màn 6, 7, 10, Sổ tay) nói "bật/tắt", chỉ công tắc trên bản vẽ kí hiệu mới nói "đóng/mở".
# Chạy (sau đó chạy tools/ap_loi_thoai.py để đưa vào game):
#   python -I -X utf8 tools/nhap_loi_thoai_nhom.py
import sys, re
from docx import Document
sys.path.insert(0, 'tools/noidung')
import man_moi as M

WORD = ['LOI_THOAI_DOM_15-level.docx', 'SO_TAY_DOM_15-level.docx']   # đợt 19: lời Đóm khi chơi + nội dung Sổ tay (cùng kiểu Mã)
F = 'tools/noidung/man_moi.py'

# Sửa nhỏ trên câu nhóm (mã: (chữ cũ, chữ mới)). Bản dùng cho bộ 15 màn cũ nằm ở _x/nhap_loi_thoai_nhom.bo15cu.py.
SUA_NHOM = {}
# Câu viết lại cho dòng nhóm chưa sửa (để trống = giữ câu hiện có trong man_moi.py).
VIET_LAI = {}

def bo_cham(s):
    s = s.strip()
    while s.endswith('.'):
        s = s[:-1].rstrip()
    return s

# Mã -> câu hiện tại trong man_moi.py
HIEN = {}
for n, m in M.MAN.items():
    for k, v in m.items():
        if isinstance(v, str) and k not in ('Moi', 'BienKiHieu', 'The', 'Luoi', 'SoDo'):
            HIEN['L%d.%s' % (n, k)] = v
for i, v in enumerate(M.HUONG_DAN, 1): HIEN['HD.B%d' % i] = v
for k, v in M.BAO_LOI.items(): HIEN['LOI.' + k] = v
for t in M.SO_TAY:
    HIEN['SOTAY.%s.Ten' % t['Ma']] = t['Ten']; HIEN['SOTAY.%s.MoTa' % t['Ma']] = t['MoTa']
    for man, cau in t['GhiChu']: HIEN['SOTAY.%s.GhiChu%d' % (t['Ma'], man)] = cau
for k, v in M.CAU_CHUNG.items(): HIEN['CHUNG.' + k] = v

# Câu nhóm sửa trong Word
NHOM = {}
for tb in (tb for f in WORD for tb in Document(f).tables):
    for r in tb.rows[1:]:
        c = [x.text.strip() for x in r.cells]
        if len(c) >= 4 and c[3]:
            NHOM[c[0]] = c[3]
lo = set(NHOM) - set(HIEN)
assert not lo, lo

MOI = {}
for ma, cu in HIEN.items():
    if ma in NHOM:
        moi = NHOM[ma]
        if ma in SUA_NHOM:
            a, b = SUA_NHOM[ma]; moi = moi.replace(a, b)  # nhóm đã tự sửa thì thôi
    else:
        moi = VIET_LAI.get(ma, cu)
    MOI[ma] = bo_cham(moi)

# Ghi vào man_moi.py. Câu của một màn thay trong khối "n: dict(...)" của màn đó (hai màn có thể đang dùng chung một câu);
# câu ngoài màn (hướng dẫn, báo lỗi, Sổ tay, câu chung) thay theo chuỗi cũ trong nháy đơn.
import re as _re
t = open(F, encoding='utf8').read()
so = 0
def khoi(n):
    a = _re.search(r'\n    %d: dict\(' % n, t).start()
    b = _re.search(r'\n    %d: dict\(|\n}' % (n + 1), t[a + 1:]).start() + a + 1
    return a, b
for ma, moi in MOI.items():
    cu = HIEN[ma]
    if moi == cu: continue
    assert "'" not in moi, ma
    so += 1
    m = _re.match(r'L(\d+)\.(\w+)$', ma)
    if m:
        a, b = khoi(int(m.group(1)))
        k = "%s='%s'" % (m.group(2), cu)
        assert t[a:b].count(k) == 1, ma
        t = t[:a] + t[a:b].replace(k, "%s='%s'" % (m.group(2), moi)) + t[b:]
    else:
        k = "'%s'" % cu
        assert t.count(k) == 1, ma
        t = t.replace(k, "'%s'" % moi)
open(F, 'w', encoding='utf8').write(t)
print('đã thay %d câu (nhóm sửa %d mã)' % (so, len(NHOM)))
