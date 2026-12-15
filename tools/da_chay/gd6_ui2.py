# Đợt sửa 6, lần soi thứ hai (so với asset nhóm) - phần bố cục:
#  - Khung phải: nút KÍ HIỆU nằm ngay dưới nút CHỌN MÀN (cùng góc, cùng cỡ nút xanh); Đóm to hơn ~15%.
#  - Bảng thắng thấp lại (360px) để không còn khoảng trống giữa chữ và nút; chữ sổ tay to hơn.
#  - Tiêu đề sổ tay có bóng tối như chữ trên nút; tab chặng chữ 20px.
#  - Bản đồ: chữ L1…L20 to hơn.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
L = {l['name']: l for l in d['layouts']}


def tim(evs, pred):
    out = []
    for e in evs:
        if pred(e): out.append(e)
        out += tim(e.get('events', []), pred)
    return out


def chu(o, **kv):
    for k, v in kv.items():
        o['content'][k] = v
        if k in ('characterSize', 'font', 'bold', 'textAlignment'): o[k] = v


for l in d['layouts']:
    if not l['name'].startswith('Level'): continue
    for i in l['instances']:
        if i['name'] == 'NutKiHieu': i['x'], i['y'] = 1119, 110
        if i['name'] == 'TxtBaiHoc': i['width'] = 250
        if i['name'] == 'Dom': i['x'], i['y'], i['width'], i['height'] = 900, 196, 156, 140
        if i['name'] == 'ChuThichO': i['y'] = 542
    for o in l['objects']:
        if o['name'] == 'TxtSoTay': chu(o, characterSize=18)
        if o['name'] == 'TxtThang': chu(o, isShadowEnabled=True, shadowColor='26;31;92', shadowDistance=3, shadowAngle=90, shadowBlurRadius=0, shadowOpacity=255)
# Dòng "Bài học" dời xuống dưới nút KÍ HIỆU: tiêu đề / bài học / nhiệm vụ.
for l in d['layouts']:
    if not l['name'].startswith('Level'): continue
    for i in l['instances']:
        if i['name'] == 'TxtBaiHoc': i['y'] = 118
        if i['name'] == 'TxtNhiemVu': i['y'] = 150

# Bảng thắng 560×360 ở y=160: chữ 186, sao 236, sổ tay 322, nút 444.
for x in d['externalEvents']:
    for e in tim(x['events'], lambda e: True):
        for a in e.get('actions', []):
            p = a['parameters']
            if a['type']['value'] != 'Create' or len(p) < 4: continue
            if p[1] == 'BangThang': p[3] = '160'
            elif p[1] == 'TxtThang': p[3] = '184'
            elif p[1] == 'SaoThang': p[3] = '234'
            elif p[1] == 'TxtSoTay': p[3] = '320'
            elif p[1] in ('NutManTiep', 'NutChoiLai'): p[3] = '438'
            elif p[1] == 'NutChonManBang': p[3] = '440'

# Sổ tay: tiêu đề có bóng, tab chữ 20.
s = L['SoTay']
for o in s['objects']:
    if o['name'] == 'TxtTieuDe': chu(o, isShadowEnabled=True, shadowColor='26;31;92', shadowDistance=3, shadowAngle=90, shadowBlurRadius=0, shadowOpacity=255)
    if o['name'] == 'TxtTabChang': chu(o, characterSize=20)
for i in s['instances']:
    if i['name'] == 'TxtTabChang': i['y'] = 89

# Bản đồ: chữ số màn to hơn, có bóng.
for o in L['ChonLevel']['objects']:
    if o['name'] == 'TxtSoMan': chu(o, characterSize=18, isShadowEnabled=True, shadowColor='20;22;60', shadowDistance=2, shadowAngle=90, shadowBlurRadius=0, shadowOpacity=255)
for i in L['ChonLevel']['instances']:
    if i['name'] == 'TxtSoMan': i['x'] -= 2

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong bố cục')
