# Bản đồ chọn màn chia 4 chặng: L1-5, L6-10, L11-15 đứng gần nhau theo cụm; đoạn cuối chừa cho L16-20 (chặng 4, khóa).
# Đường nét đứt vẽ lại thành 21 đoạn (đầu đường -> L1, L1 -> L2, ..., L19 -> L20). Đoạn sáng khi So < MoKhoa.
import json, copy, math, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, 'tools')
from gd2_common import *

# ---------------- tọa độ điểm neo trên đường (cột đèn đứng tại đây)
START = (30, 652)
# 20 cột đèn đi một hướng từ trái-dưới lên phải-trên, chặng nào cũng 5 cột cách đều; giữa hai chặng có khoảng trống rộng hơn.
# Nhấp nhô nhẹ trong chặng (lên-xuống-lên-xuống) cho đường không thẳng đơ, nhưng không bao giờ quay ngược lại.
PTS = {}
STEP, GAP = 50, 84
DY = [0, -10, 4, -8, -2]          # nhấp nhô trong một chặng
x, y = 80, 612
for chang in range(4):
    for k in range(5):
        n = chang * 5 + k + 1
        PTS[n] = (x, y + DY[k])
        x += STEP
        y -= 16
    x += GAP - STEP
    y -= 22
CARDS = {1: (40, 330), 2: (300, 220), 3: (560, 110), 4: (960, 340)}
GOLD = (245, 184, 61)
OUT = 'assets/bando/'


def catmull(pts, n=40):
    """Đường cong mượt đi qua mọi điểm; trả list đoạn, mỗi đoạn là các điểm từ P[i] tới P[i+1]."""
    P = [pts[0]] + pts + [pts[-1]]
    segs = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        seg = []
        for k in range(n + 1):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            seg.append((x, y))
        segs.append(seg)
    return segs


def dashed(dr, pts, col, w, phase, dash=10, gap=9):
    """Nét đứt liên tục giữa các đoạn: phase là quãng đường đã đi (để đoạn sau nối nhịp đứt với đoạn trước)."""
    acc = phase % (dash + gap)
    on = acc < dash
    acc = acc if on else acc - dash
    seg = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        acc += d
        seg.append(b)
        lim = dash if on else gap
        if acc >= lim:
            if on and len(seg) > 1:
                dr.line(seg, fill=col, width=w, joint='curve')
            on = not on
            acc = 0
            seg = [b]
    if on and len(seg) > 1:
        dr.line(seg, fill=col, width=w, joint='curve')


path = [START] + [PTS[i] for i in range(1, 21)]
segs = catmull(path)
boxes = []
phase = 0.0
for k, pts in enumerate(segs):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, y0 = int(min(xs)) - 10, int(min(ys)) - 10
    w, h = int(max(xs)) - x0 + 11, int(max(ys)) - y0 + 11
    loc = [(x - x0, y - y0) for x, y in pts]
    lit = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(lit).line(loc, fill=GOLD + (140,), width=6, joint='curve')
    lit = lit.filter(ImageFilter.GaussianBlur(4))
    dashed(ImageDraw.Draw(lit), loc, GOLD + (255,), 3, phase)
    lit.save(OUT + f'bd_doan{k}_sang.png')
    dark = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    dashed(ImageDraw.Draw(dark), loc, (236, 235, 245, 82 if k < 15 else 50), 3, phase)
    dark.save(OUT + f'bd_doan{k}_toi.png')
    boxes.append((x0, y0))
    phase += sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))

# ---------------- project
p = json.load(open('Đóm.json', encoding='utf8'))
CL = [l for l in p['layouts'] if l['name'] == 'ChonLevel'][0]
objs = {o['name']: o for o in CL['objects']}
res = p['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True, 'alwaysLoaded': False})
        have.add(f)
    return f


dd = objs['DoanDuong']
base = copy.deepcopy(dd['animations'][0])
dd['animations'] = []
for k in range(len(segs)):
    for st in ('toi', 'sang'):
        a = copy.deepcopy(base)
        a['name'] = f'd{k}_{st}'
        a['directions'][0]['sprites'][0]['image'] = addres(f'assets/bando/bd_doan{k}_{st}.png')
        dd['animations'].append(a)

# icon chặng theo thứ tự: 1 nhà (Nguồn điện), 2 bảng (Kí hiệu), 3 đồng hồ (Đồng hồ đo), 4 tia sét (sắp có)
ic = objs['IconChang']
order = ['xom', 'truong', 'tramdo', 'nhamay', 'thuvien']
byname = {a['name']: a for a in ic['animations']}
ic['animations'] = [byname[n] for n in order if n in byname]

KEEP = {'Den', 'TxtDen', 'SaoNho', 'DoanDuong', 'TheChang', 'IconChang', 'KhoaChang', 'TxtSoChang', 'TxtTenChang', 'TxtMetaChang'}
I = [i for i in CL['instances'] if i['name'] not in KEEP]
for k, (x, y) in enumerate(boxes):
    I.append(inst('DoanDuong', x, y, -4, {'So': k}))
for n, (x, y) in PTS.items():
    I.append(inst('Den', x - 30, y - 40, 2, {'So': n}))
    I.append(inst('TxtDen', x - 30, y + 4, 3, {'So': n}, 60, 20))
    if n <= 15:
        for k in range(3):
            I.append(inst('SaoNho', x - 19 + k * 13, y + 26, 3, {'So': n, 'Idx': k}))
for so, (x0, y0) in CARDS.items():
    I.append(inst('TheChang', x0, y0, 0, {'So': so}))
    I.append(inst('IconChang', x0 + 81 - (16 if so > 1 else 0), y0 + 67, 1, {'So': so}))
    if so > 1:
        I.append(inst('KhoaChang', x0 + 115, y0 + 75, 1, {'So': so}))
    I.append(inst('TxtSoChang', x0 + 14, y0 + 11, 2, {'So': so}))
    I.append(inst('TxtTenChang', x0 + 14, y0 + 34, 2, {'So': so}))
    I.append(inst('TxtMetaChang', x0 + 110, y0 + 12, 2, {'So': so}, 86, 18))
CL['instances'] = I
for v in CL['variables']:
    if v['name'] == 'TenChang':
        v['children'] = [{'type': 'string', 'value': s} for s in ['', 'Nguồn điện', 'Kí hiệu', 'Đồng hồ đo', 'Sắp ra mắt']]

# chặng 4 chưa có level: thẻ luôn khóa, chữ "Sắp có"; đèn L16-L20 luôn tối (MoKhoa tối đa 15)
for g in CL['events']:
    if g.get('name') == 'Khởi tạo':
        for e in g['events']:
            if e.get('type', '').endswith('Standard') and has_cond(e, 'SceneJustBegins') and has_act(e, 'TextObject::String', 'TxtSoChang'):
                if not any(has_cond(k, 'NumberObjectVariable', 'TxtMetaChang', 'So', '=', '4') for k in e['events']):
                    e['events'].append(E([C('NumberObjectVariable', 'TxtMetaChang', 'So', '=', '4')], [A('TextObject::String', 'TxtMetaChang', '=', '"Sắp có"')]))
json.dump(p, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('bando ok', len(segs), 'doan')
