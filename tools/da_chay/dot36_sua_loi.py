# Đợt 36 (19/12): sửa các lỗi bot chơi thử từ đầu đến cuối tìm ra (người dùng duyệt "sửa từ 1-8").
# Phần sửa trong event và dữ liệu màn nằm ở script này; phần lời thoại (câu bảng trống, câu bảng thắng = câu Sổ tay,
# ghi chú màn 15, chữ không bị mồ côi, chữ màn hình cuối) sửa ở tools/excel_15_level.py, tools/noidung/*.py,
# tools/ap_loi_thoai.py rồi chạy ap_loi_thoai.py ngay sau script này.
#   1. Thắng màn 1 lần đầu, chạm Đóm: Sổ tay mở đúng trang của màn (TrangSoTayMo = DuLieuLevel[MaMan].TrangSoTay, trước là -1 nên mở trang Pin trống).
#   6. Quay lại từ Sổ tay đó thì Đóm nói câu qua màn (QuaMan), không còn nhắc "chạm vào tớ".
#   7. Màn 4 bỏ 2 dây thẳng trong khay: người chơi gỡ 2 dây thẳng lắp bậy rồi lắp lại (KhayThem = day_thang), hết màn khay về ×0.
#   8. "KÝ HIỆU" -> "KÍ HIỆU" (Sổ tay), "vào sổ tay" -> "vào Sổ tay", câu Đóm mời xem Sổ tay không tách "Sổ / tay".
# Sao lưu: _x/sao_luu/Dom.before-dot36.json. Đóng GDevelop trước khi chạy.
# Chạy: python -I -X utf8 tools/da_chay/dot36_sua_loi.py && python -I -X utf8 tools/ap_loi_thoai.py
import copy, json, shutil, sys

F = 'Đóm.json'
NB = '\u00a0'   # dấu cách không ngắt dòng
d = json.load(open(F, encoding='utf8'))
shutil.copyfile(F, '_x/sao_luu/Dom.before-dot36.json')


def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']


def tai(evs, duong):
    e = {'events': evs}
    for i in duong: e = e['events'][i]
    return e


def mot(ds, dk, ten):
    kq = [x for x in ds if dk(x)]
    if len(kq) != 1: sys.exit('DỪNG: %s thấy %d chỗ' % (ten, len(kq)))
    return kq[0]


# --- 1 và 6: nhóm Thắng (trang "Thắng màn") ---
T = ext('Thắng màn')
moi = tai(T, [0, 5])   # chạm Đóm khi sotay_moi
a = mot(moi['actions'], lambda a: a['type']['value'] == 'SetNumberVariable' and a['parameters'][0] == 'TrangSoTayMo', 'TrangSoTayMo màn 1')
assert a['parameters'][2] == '-1', a
a['parameters'][2] = 'DuLieuLevel[MaMan].TrangSoTay'
print('1. chạm Đóm (sotay_moi): TrangSoTayMo = DuLieuLevel[MaMan].TrangSoTay')

ve = tai(T, [0, 3])    # quay lại từ Sổ tay (dang_xem -> thang_cho)
assert any(c['parameters'] == ['TrangThaiGame', '=', '"dang_xem"'] for c in ve['conditions']), ve['conditions']
mau = mot(tai(T, [0, 4])['actions'], lambda a: a['type']['value'] == 'TextObject::String', 'câu mời xem Sổ tay')
assert mau['parameters'][2] == '"Tớ vừa nhặt được một trang Sổ tay, cậu chạm vào tớ để xem nhé"', mau['parameters']
mau['parameters'][2] = '"Tớ vừa nhặt được một trang Sổ' + NB + 'tay, cậu chạm vào tớ để xem nhé"'
qua = copy.deepcopy(mau); qua['parameters'][2] = 'DuLieuLevel[MaMan].QuaMan'
assert not any(x['type']['value'] == 'TextObject::String' for x in ve['actions'])
ve['actions'].append(qua)
print('6. quay lại từ Sổ tay: Đóm nói DuLieuLevel[MaMan].QuaMan;  8. câu mời không tách "Sổ / tay"')
gc = tai(T, [0, 2])
assert gc.get('comment', '').startswith('Event này đặt TRƯỚC'), gc
gc['comment'] += ' Quay lại từ Sổ tay thì Đóm nói câu qua màn của màn này (QuaMan).'

# --- 7: màn 4 ---
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
L4 = next(c for c in DL['children'] if c['name'] == 'L4')
kh = next(c for c in L4['children'] if c['name'] == 'Khay')
dt = next(c for c in kh['children'] if c['name'] == 'day_thang')
assert dt['value'] == 2, dt
dt['value'] = 0
kt = next(c for c in L4['children'] if c['name'] == 'KhayThem')
assert kt['value'] == '', kt
kt['value'] = 'day_thang'
print('7. màn 4: Khay.day_thang 2 -> 0, KhayThem = day_thang')

# --- 8: chữ ---
raw = json.dumps(d, ensure_ascii=False, indent=2)
for cu, moi_, so in [('KÝ HIỆU', 'KÍ HIỆU', 3),
                     ('Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé', 'Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào Sổ tay nhé', 1)]:
    n = raw.count(cu)
    if n != so: sys.exit('DỪNG: "%s" thấy %d chỗ (cần %d)' % (cu, n, so))
    raw = raw.replace(cu, moi_)
    print('8. %d chỗ: %s' % (n, moi_))
json.loads(raw)
open(F, 'w', encoding='utf8').write(raw)
print('đã ghi', F, '- chạy tiếp tools/ap_loi_thoai.py')
