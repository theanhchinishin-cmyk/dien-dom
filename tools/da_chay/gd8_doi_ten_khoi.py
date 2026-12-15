# Đợt 8: đổi tên các khối External Events sang tiếng Việt rõ ràng (bỏ tiền tố "Man_01_"...).
# Đổi tên khối + mọi Link trỏ tới nó + chữ trong ghi chú. Chạy một lần: python -I -X utf8 tools/gd8_doi_ten_khoi.py
import json, shutil

TEN = {
    'SuKienLevel': 'Sự kiện chung các màn',
    'Man_01_KhoiTao': 'Khởi tạo',
    'Man_02_HinhVaCanh': 'Hình và cạnh nối',
    'Man_03_Khay': 'Khay dụng cụ',
    'Man_04_Kim': 'Kìm gỡ vật',
    'Man_05_KeoTha': 'Kéo thả',
    'Man_06_Xoay': 'Xoay vật',
    'Man_07_NutBam': 'Nút bấm',
    'Man_08_PhimTest': 'Phím test',
    'Man_09_Den': 'Tắt đèn khi mạch đổi',
    'Man_10a_KiemTra_BatDau': 'Kiểm tra mạch - Bắt đầu',
    'Man_10b_KiemTra_DiMach': 'Kiểm tra mạch - Đi dây chính',
    'Man_10c_KiemTra_NhanhDo': 'Kiểm tra mạch - Nhánh đo',
    'Man_10d_KiemTra_KetLuan': 'Kiểm tra mạch - Kết luận',
    'Man_11_ThongBao': 'Đóm thông báo',
    'Man_12_Thang': 'Thắng màn',
    'Man_13_HieuUng': 'Hiệu ứng',
    'Man_14_Chuot': 'Con trỏ chuột',
    'Man_15_NenO': 'Nền ô',
    'Man_16_ChuyenDongUI': 'Chuyển động giao diện',
    'Man_17_BienKiHieu': 'Biến thành kí hiệu',
    'Man_18_TheKiHieu': 'Thẻ kí hiệu',
    'Man_19_CuoiKhungHinh': 'Cuối khung hình',
    'Man_20_HuongDan': 'Màn hướng dẫn',
}
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert any(x['name'] == 'Man_01_KhoiTao' for x in d['externalEvents']), 'đã đổi tên rồi'
shutil.copy(P, '_x/Dom.before-doiten-khoi.json')


def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events', []))


# tên dài trước để "Man_10a..." không bị thay nhầm một phần
THU_TU = sorted(TEN, key=len, reverse=True)


def thay_chu(s):
    for k in THU_TU: s = s.replace(k, TEN[k])
    return s


n_link = n_ghi = 0
moi_khoi = [x['events'] for x in d['externalEvents']] + [l['events'] for l in d['layouts']]
for evs in moi_khoi:
    for e in duyet(evs):
        if e.get('type') == 'BuiltinCommonInstructions::Link' and e.get('target') in TEN:
            e['target'] = TEN[e['target']]; n_link += 1
        if e.get('type') == 'BuiltinCommonInstructions::Comment':
            for k in ('comment', 'comment2'):
                if isinstance(e.get(k), str) and thay_chu(e[k]) != e[k]: e[k] = thay_chu(e[k]); n_ghi += 1
for x in d['externalEvents']:
    if x['name'] in TEN: x['name'] = TEN[x['name']]
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đổi', len(TEN), 'khối,', n_link, 'Link,', n_ghi, 'ghi chú')
