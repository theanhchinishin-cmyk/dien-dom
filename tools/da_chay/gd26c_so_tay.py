# Đợt 26c (14/12): sửa lỗi của đợt 26. Trang Sổ tay có MoKhoa = 0 (Dây dẫn, Bóng đèn, Nguồn điện) chỉ mở khi Sao.L0 > 0,
# tức là đã xong màn hướng dẫn; đợt 26 bỏ màn đó nên người chơi mới không bao giờ mở được 3 trang này.
# Sửa: 3 trang mở khi thắng màn 1 (MoKhoa = 1), khớp câu "Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé".
# Chạy (đóng GDevelop trước): python -I -X utf8 tools/gd26c_so_tay.py
import json, shutil, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
ST = next(v for v in d['variables'] if v['name'] == 'SoTayTrang')
doi = []
for t in ST['children']:
    c = {x['name']: x for x in t['children']}
    if c['MoKhoa']['value'] == 0: c['MoKhoa']['value'] = 1; doi.append(c['Ma']['value'])
assert doi == ['day', 'den', 'pin'], doi
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot26c.json')
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã đổi', doi, '| MoKhoa:', [next(x['value'] for x in t['children'] if x['name'] == 'MoKhoa') for t in ST['children']])
