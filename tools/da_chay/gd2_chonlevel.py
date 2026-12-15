# Giai đoạn 2 - màn chọn level 15 ô chia 3 chặng + Sổ tay 15 mục. Đọc Đóm.json (đã chạy gd2_build), ghi lại Đóm.json.
# Giữ nguyên đường đi nét đứt (DoanDuong) ở phần cũ: 5 cột đèn chặng 1 + đoạn 6 kéo dài ra phải.
# Chặng 1 (L1-L5): bản đồ cũ giữ nguyên. Chặng 2 (L6-L10) và chặng 3 (L11-L15) dùng thẻ 'khay' bên dưới các thẻ chặng cũ.
import json, copy, sys
sys.path.insert(0, 'tools')
from gd2_common import *

p = json.load(open('Đóm.json', encoding='utf8'))
LAY = {l['name']: l for l in p['layouts']}
res = p['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True, 'alwaysLoaded': False})
        have.add(f)
    return f


C = LAY['ChonLevel']
objs = {o['name']: o for o in C['objects']}
ZONES = ['Nguồn điện', 'Kí hiệu', 'Đồng hồ đo']

# ---- Dùng lại object Den / SaoNho / TxtDen cho 15 màn: thêm instance cho màn 6..15 ở hàng riêng.
# Hàng chặng 2 (L6-L10) y ≈ 300..; hàng chặng 3 (L11-L15) cao hơn; mỗi hàng có tên chặng. Cột đèn đặt dọc theo đường đi nét đứt phần sau L5.
# Đường đi cũ: sau L5 (412,506) đường nét đứt (DoanDuong 6) đi qua (690,422), (890,545), (1060,405), (1160,262).
# Đặt L6..L15 dọc theo đường đó: 10 điểm lấy mẫu theo đường cong cũ (không vẽ lại đường).
import math


def bez(p0, c1, c2, e, t):
    return ((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * c1[0] + 3 * (1 - t) * t * t * c2[0] + t ** 3 * e[0],
            (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * c1[1] + 3 * (1 - t) * t * t * c2[1] + t ** 3 * e[1])


SEG = [((482, 470), (560, 430), (610, 400), (690, 422)), ((690, 422), (770, 446), (800, 545), (890, 545)),
       ((890, 545), (970, 545), (1010, 470), (1060, 405)), ((1060, 405), (1100, 352), (1130, 300), (1160, 262))]
pts = []
for sg in SEG:
    for k in range(1, 4):
        pts.append(bez(*sg, k / 3))
# lấy 10 điểm cách đều theo chỉ số
import itertools
path = [bez(*SEG[0], 0)] + pts
sel = [path[round(i * (len(path) - 1) / 10)] for i in range(1, 11)]

Den = objs['Den']
for n, (x, y) in enumerate(sel, 6):
    C['instances'].append(inst('Den', round(x) - 30, round(y) - 40, 2, {'So': n}))
    C['instances'].append(inst('TxtDen', round(x) - 30, round(y) + 4, 3, {'So': n}, 60, 20))
    for k in range(3):
        C['instances'].append(inst('SaoNho', round(x) - 19 + k * 13, round(y) + 26, 3, {'So': n, 'Idx': k}))
C['instances'] = [i for i in C['instances'] if i['name'] != 'KhoaChang' or True]

# ---- tên chặng thật: 3 chặng. Thẻ chặng cũ (5 thẻ) giữ lại; chỉ đổi chữ/tên theo đặc tả.
for v in C['variables']:
    if v['name'] == 'TenChang':
        v['children'] = [{'type': 'string', 'value': s} for s in ['', 'Chặng 1 · Nguồn điện', 'Chặng 2 · Kí hiệu', 'Chặng 3 · Đồng hồ đo', 'Trạm đo', 'Nhà máy điện']]
    if v['name'] == 'ChangHienTai':
        v['value'] = 1

for g in C['events']:
    s = json.dumps(g, ensure_ascii=False)
    s = s.replace('min(MoKhoa, 5)', 'min(MoKhoa, 15)')
    s = s.replace('ToString(Sao.L1 + Sao.L2 + Sao.L3 + Sao.L4 + Sao.L5) + \\" / 15\\"', 'ToString(' + ' + '.join(f'Sao.L{i}' for i in range(1, 16)) + ') + \\" / 45\\"')
    s = s.replace('ToString(Sao.L1 + Sao.L2 + Sao.L3 + Sao.L4 + Sao.L5) + \\"/15 sao\\"', 'ToString(' + ' + '.join(f'Sao.L{i}' for i in range(1, 6)) + ') + \\"/15 sao\\"')
    s = s.replace('\\"Màn \\" + ToString(Chon) + \\" · Chặng 1: Xóm nhỏ\\"', '\\"Màn \\" + ToString(Chon) + \\" · \\" + TenChang[1 + floor((Chon - 1) / 5)]')
    g.clear()
    g.update(json.loads(s))
# điều kiện chạm đèn: dùng ChangHienTai >= chặng của màn; mở khóa tuần tự đã do MoKhoa quyết định
# số chặng của từng màn: floor((So - 1) / 5) + 1. Đổi ChangHienTai thành max theo MoKhoa.
for g in C['events']:
    if g.get('name') == 'Khởi tạo':
        init = [e for e in g['events'] if e.get('type', '').endswith('Standard') and has_cond(e, 'SceneJustBegins')][0]
        init['actions'].append(SETN('ChangHienTai', 'floor((min(MoKhoa, 15) - 1) / 5) + 1'))

# TxtTongSao rộng hơn: "x / 45"
for i in C['instances']:
    if i['name'] == 'TxtTongSao':
        i['width'] = 90

# ---- Sổ tay 15 mục: 3 trang x 5 mục? Dùng hai cột, mỗi cột 8 hàng nhỏ. Dùng lại TxtMuc (đã có 5 instance) và thêm 10 instance chia 3 cột.
S = LAY['SoTay']
tm = [o for o in S['objects'] if o['name'] == 'TxtMuc'][0]
tm['characterSize'] = 11
tm['content']['characterSize'] = 11
S['instances'] = [i for i in S['instances'] if i['name'] != 'TxtMuc']
for n in range(1, 16):
    col, row = (n - 1) // 5, (n - 1) % 5
    S['instances'].append(inst('TxtMuc', 110 + col * 360, 126 + row * 104, 3, w=340, h=96))
for g in S['events']:
    s = json.dumps(g, ensure_ascii=False)
    s = s.replace('floor((TxtMuc.Y() - 120) / 106) + 1', '(floor((TxtMuc.X() - 110) / 360)) * 5 + floor((TxtMuc.Y() - 126) / 104) + 1')
    g.clear()
    g.update(json.loads(s))
# bảng sổ tay đủ rộng đã có (KhungSoTay 1120x560)
json.dump(p, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('chonlevel ok', len(sel), [(round(x), round(y)) for x, y in sel])
