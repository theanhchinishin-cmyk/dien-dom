# Kiểm tra tên file hình / tiếng trước khi đưa game lên mạng (gd.games, itch.io...). Không sửa gì, chỉ báo.
#   python -I -X utf8 tools/kiem_tra_ten_file.py                 (kiểm tra Đóm.json)
#   python -I -X utf8 tools/kiem_tra_ten_file.py _x/build_moi    (kiểm tra thêm một bản đã xuất)
# Vì sao cần: khi xuất bản, GDevelop chép mọi file vào cùng một thư mục, chỉ giữ tên file (bỏ thư mục). Hai file trùng tên
# chỉ khác chữ hoa / thường (Sao_sang.png và sao_sang.png) thì trên Windows thành một file, lên máy chủ thì thiếu một file,
# game hiện logo GDevelop (chữ G tím) thay cho hình (lỗi gặp ngày 17/12, sửa bằng tools/da_chay/dot34_doi_ten_sao.py).
# Tên file có dấu tiếng Việt hoặc khoảng trắng cũng dễ hỏng khi đưa lên mạng.
import collections, json, os, re, sys

d = json.load(open('Đóm.json', encoding='utf8'))
R = d['resources']['resources']
loi = 0
theo_ten = collections.defaultdict(set)
for r in R:
    theo_ten[os.path.basename(r['file']).lower()].add(r['file'])
for ten, cac_file in sorted(theo_ten.items()):
    if len({os.path.basename(f) for f in cac_file}) > 1:
        loi += 1; print('TRÙNG TÊN chỉ khác hoa/thường:', ', '.join(sorted(cac_file)))
for r in R:
    ten = os.path.basename(r['file'])
    if not re.fullmatch(r'[A-Za-z0-9_.\-]+', ten):
        loi += 1; print('TÊN CÓ DẤU / KHOẢNG TRẮNG:', r['file'])
    if not os.path.isfile(r['file']):
        loi += 1; print('THIẾU FILE:', r['file'])

if len(sys.argv) > 1:   # bản đã xuất: mọi file data.js xin phải có đúng tên, đúng hoa / thường (như máy chủ trên mạng)
    thu_muc = sys.argv[1]
    co = set(os.listdir(thu_muc))
    xin = set(re.findall(r'"file":"([^"]+)"', open(os.path.join(thu_muc, 'data.js'), encoding='utf8').read()))
    for f in sorted(xin):
        if '/' not in f and f not in co:
            loi += 1; print('BẢN XUẤT THIẾU (đúng hoa/thường):', f)
    print('bản xuất:', len(xin), 'file được dùng')
print('XONG, số lỗi =', loi)
