# Đợt sửa 5, phần giao diện: dùng ảnh mới (gd5_nut.py, gd5_khung.py) và sắp lại bố cục.
#  - Menu: nút CHƠI tiếng Việt thay PLAY.
#  - Màn chơi: bóng thoại thấp lại (380×112), chữ to hơn; tiêu đề màn tự thu nhỏ nếu dài; nút KÍ HIỆU nằm cạnh Đóm, ngang hàng tiêu đề nhiệm vụ.
#  - Bảng thắng 560×400: sao, mục sổ tay căn giữa, ba nút cùng một hàng; nền tối đậm hơn.
#  - Thẻ kí hiệu: nút HIỂU RỒI nằm trong thẻ.
#  - Sổ tay: 3 trang theo chặng, chữ 15–16px, nút qua trang.
#  - Bản đồ: thẻ chặng gọn (không còn khung con), chữ to hơn; đèn L16–L20 mờ hẳn.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
L = {l['name']: l for l in d['layouts']}
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X}


def I(t, *ps, inv=False):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    return o


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def inst(l, ten):
    return [i for i in l['instances'] if i['name'] == ten]


def obj(l, ten):
    return [o for o in l['objects'] if o['name'] == ten][0]


def anh(o, path, anim=0):
    o['animations'][anim]['directions'][0]['sprites'][0]['image'] = path


res = d['resources']['resources']
have = {r['name'] for r in res}


def addres(f):
    if f not in have:
        res.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
        have.add(f)


def chu(o, co=None, mau=None, dam=None):
    c = o['content']
    if co: c['characterSize'] = co; o['characterSize'] = co
    if mau: c['color'] = mau
    if dam is not None: c['bold'] = dam; o['bold'] = dam


# ---------------- Menu ----------------
m = L['Menu']
addres('assets/Nut_choi_menu.png')
anh(obj(m, 'NutPlay'), 'assets/Nut_choi_menu.png')

# ---------------- Các màn ----------------
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]
for l in LV:
    for i in inst(l, 'BongThoai'):
        i['y'] = 340; i['height'] = 132; i['width'] = 380
    for i in inst(l, 'TxtThoai'):
        i['x'] = 868; i['y'] = 364; i['width'] = 344; i['height'] = 100
    chu(obj(l, 'TxtThoai'), co=15)
    for i in inst(l, 'Dom'):
        i['y'] = 206
    for i in inst(l, 'NutKiHieu'):
        i['x'] = 1100; i['y'] = 290
    for i in inst(l, 'TxtTenMan'):
        i['width'] = 256; i['height'] = 28
    chu(obj(l, 'TxtBaiHoc'), co=13, mau='170;176;220')
    chu(obj(l, 'TxtNhiemVu'), co=17)
    for i in inst(l, 'TxtBaiHoc'):
        i['y'] = 124
    for i in inst(l, 'TxtNhiemVu'):
        i['y'] = 146
    chu(obj(l, 'TxtThang'), co=30)
    chu(obj(l, 'TxtSoTay'), co=17)
    for o in l['objects']:
        if o['name'] == 'TheKiHieu':
            pass

# Tiêu đề màn: tên dài (trên 18 kí tự) thì dùng cỡ chữ nhỏ hơn để không xuống dòng đè "Bài học".
kt = G['Khởi tạo']['events'][1]
kt['events'].append(CM('Tên màn dài thì thu nhỏ chữ cho vừa một dòng (khung tiêu đề rộng 256px, cạnh nút Chọn màn).'))
kt['events'].append(EV([I('BuiltinCommonInstructions::CompareNumbers', 'StrLength(TxtTenMan.String())', '>', '27')],
                       [I('TextObject::Text::SetFontSize', 'TxtTenMan', '=', '16')]))

# Bảng thắng: vị trí mới cho bảng 560×400 đặt ở (360, 150).
th = G['Thắng']['events'][1]
for e in th['events']:
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] != 'Create': continue
        ten = p[1]
        if ten == 'BangThang': p[2], p[3] = '360', '150'
        elif ten == 'TxtThang': p[2], p[3] = '380', '176'
        elif ten == 'TxtSoTay': p[2], p[3] = '400', '316'
        elif ten == 'NutManTiep': p[2], p[3] = '388', '468'
        elif ten == 'NutChonManBang': p[2], p[3] = '560', '470'
        elif ten == 'NutChoiLai': p[2], p[3] = '732', '468'
        elif ten == 'SaoThang': p[3] = '226'
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'TextObject::WrappingWidth' and p[0] == 'TxtSoTay': p[2] = '480'
        if a['type']['value'] == 'TextObject::String' and p[0] == 'TxtSoTay':
            p[2] = '"Đóm ghi vào sổ tay: " + DuLieuLevel[MaMan].SoTayTieuDe + NewLine() + DuLieuLevel[MaMan].SoTayNoiDung'
for l in LV:
    t = obj(l, 'TxtSoTay'); t['content']['textAlignment'] = 'center'; t['textAlignment'] = 'center'
# Nền tối dưới bảng thắng và thẻ kí hiệu đậm hơn (ảnh Man_toi được vẽ lại ở gd5_khung).

# Thẻ kí hiệu: nút HIỂU RỒI nằm trong thẻ, ở giữa mép dưới (thẻ 600×300, nút 138×44).
the = G['Thẻ kí hiệu']['events']
for e in the:
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'Create' and p[1] == 'NutDaHieu': p[2] = '571'
        if a['type']['value'] == 'SetY' and p[0] == 'NutDaHieu': p[2] = 'TheKiHieu.Y() + TheKiHieu.Height() - 68'
for e in the:
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'SetY' and p[0] == 'TheKiHieu': p[2] = '340 - TheKiHieu.Height() / 2'

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong ui')
