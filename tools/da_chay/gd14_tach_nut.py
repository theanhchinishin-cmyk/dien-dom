# Đợt 14: nút GỢI Ý (x 1028, rộng 124) chồng lên nút LÀM LẠI (x 1150) khoảng 2 px, nhìn như dính nhau,
# còn LÀM LẠI thì sát mép phải màn hình.
# Căn lại cả cụm 3 nút cho cân, lấy giữa khung Khay đồ (x 836..1236, giữa = 1036) làm trục:
#   KIỂM TRA (rộng 190): x 941;  GỢI Ý và LÀM LẠI (rộng 124, cách nhau 16 px): x 904 và 1044.
# Khung lời thoại TxtThoai thu từ 830 xuống 700 px (180..880) cho khỏi lấn nút; lời thoại giờ ngắn (~1 dòng) nên vẫn đủ chỗ.
# Áp cho mọi cảnh có các nút này. Chạy lại nhiều lần vẫn ra cùng kết quả.
# Chạy (đóng GDevelop trước): python -I -X utf8 tools/gd14_tach_nut.py
import json, os, shutil

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
if not os.path.exists('_x/Dom.before-dot14.json'):
    shutil.copy(P, '_x/Dom.before-dot14.json')

X = {'NutKiemTra': 941, 'NutGoiY': 904, 'NutLamLai': 1044}
n = 0
for L in d['layouts']:
    for i in L['instances']:
        if i['name'] in X:
            i['x'] = X[i['name']]; n += 1
        elif i['name'] == 'TxtThoai' and i.get('width') in (830, 700):
            i['width'] = 700; n += 1
assert n

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 14: chỉnh %d chỗ' % n)
