# Đợt 34 (sau khi đưa lên gd.games): sao trên bản đồ và sao chạy theo thanh thời gian hiện thành logo GDevelop (chữ G tím).
# Vì sao: khi xuất bản, GDevelop chép mọi hình vào CÙNG MỘT thư mục, chỉ giữ tên file. Game có 2 cặp hình trùng tên, chỉ khác
# chữ hoa / thường: assets/placeholder/Sao_sang.png và assets/nhom_1612/sao_sang.png (Sao_tat / sao_tat cũng vậy).
# Trên Windows hai tên này là một file, nên file sau đè file trước, bản xuất chỉ còn Sao_sang.png. Máy chủ gd.games phân biệt
# hoa / thường, game xin "sao_sang.png" thì không có, GDevelop hiện logo thay cho hình thiếu.
# Sửa: đổi tên 2 hình sao của nhóm (16/12) thành sao_nhom_sang.png, sao_nhom_tat.png, sửa mọi chỗ trong Đóm.json dùng hai hình này.
# Đóng GDevelop trước khi chạy:  python -I -X utf8 tools/da_chay/dot34_doi_ten_sao.py
import json, os, shutil

P = 'Đóm.json'
DOI = {'assets/nhom_1612/sao_sang.png': 'assets/nhom_1612/sao_nhom_sang.png',
       'assets/nhom_1612/sao_tat.png': 'assets/nhom_1612/sao_nhom_tat.png'}
d = json.load(open(P, encoding='utf8'))
R = d['resources']['resources']
assert all(any(r['name'] == cu for r in R) for cu in DOI), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot34-doi-ten-sao.json')

dem = 0
def doi(x):
    """Đổi mọi chuỗi đúng bằng tên cũ thành tên mới, ở bất kì chỗ nào trong Đóm.json (tên hình, đường dẫn file)."""
    global dem
    if isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, str) and v in DOI: x[k] = DOI[v]; dem += 1
            else: doi(v)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, str) and v in DOI: x[i] = DOI[v]; dem += 1
            else: doi(v)
doi(d)
for cu, moi in DOI.items():
    assert not os.path.exists(moi)
    os.rename(cu, moi)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong: đổi tên 2 hình sao, sửa', dem, 'chỗ trong Đóm.json')
