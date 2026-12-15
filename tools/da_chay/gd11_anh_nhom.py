# Đợt 11: dùng hình nhóm gửi ngày 10/11 (Google Drive) thay ô tạm.
#  - Điốt: diot_ngang.png (vạch trắng bên phải), diot_doc.png (vạch trắng ở trên). Vạch = đầu dòng điện đi RA, nên
#    đầu dòng điện đi VÀO (CanhCucCong, "đầu +" trong code) là đầu trơn, phía đối diện vạch.
#    Hướng trong game: 0 vào từ trên, 1 vào từ phải, 2 vào từ dưới, 3 vào từ trái. Chỉ thu nhỏ / lật hình của nhóm.
#  - Nhà bản đồ: Des Game Điện Đóm.png (nhà nhỏ sáng), (1) nhà nhỏ tối, (2) nhà to sáng, (3) nhà to tối.
#    Bản tối được đệm viền trong suốt cho cùng khung với bản sáng (bản sáng có quầng), để đổi hình không bị nhảy cỡ.
# File gốc của nhóm để nguyên trong thư mục tải về; game dùng bản chép ở assets/nhom_1111/.
# Chạy (đóng GDevelop trước): python -I -X utf8 tools/gd11_anh_nhom.py <thư mục chứa 6 file tải từ Drive>
import json, os, shutil, sys
from PIL import Image

NGUON = sys.argv[1]
OUT = 'assets/nhom_1111/'
os.makedirs(OUT, exist_ok=True)
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(r['file'].startswith(OUT) for r in d['resources']['resources']), 'đã chạy rồi'
shutil.copy(P, '_x/Dom.before-dot11.json')

# ---- điốt ----
ngang = Image.open(os.path.join(NGUON, 'diot_ngang.png')).convert('RGBA')   # vạch phải -> dòng điện vào từ trái = hướng 3
doc = Image.open(os.path.join(NGUON, 'diot_doc.png')).convert('RGBA')       # vạch trên -> dòng điện vào từ dưới = hướng 2
def o96(im, ngang_):
    w, h = (96, round(96 * im.height / im.width)) if ngang_ else (round(96 * im.width / im.height), 96)
    nho = im.resize((w, h), Image.LANCZOS); o = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    o.alpha_composite(nho, ((96 - w) // 2, (96 - h) // 2)); return o
H = {3: o96(ngang, True), 1: o96(ngang.transpose(Image.FLIP_LEFT_RIGHT), True),
     2: o96(doc, False), 0: o96(doc.transpose(Image.FLIP_TOP_BOTTOM), False)}
for h, im in H.items(): im.save(OUT + 'diot_%d.png' % h)
icon = ngang.transpose(Image.FLIP_LEFT_RIGHT).resize((80, round(80 * ngang.height / ngang.width)), Image.LANCZOS)
ic = Image.new('RGBA', (80, 80), (0, 0, 0, 0)); ic.alpha_composite(icon, (0, (80 - icon.height) // 2)); ic.save(OUT + 'icon_diot.png')

# ---- nhà ----
def dem(toi, sang):
    a, b = Image.open(toi).convert('RGBA'), Image.open(sang).convert('RGBA')
    o = Image.new('RGBA', b.size, (0, 0, 0, 0)); o.alpha_composite(a, ((b.width - a.width) // 2, (b.height - a.height) // 2)); return o, b
for ten, toi, sang in (('nho', 'des1.png', 'des0.png'), ('to', 'des3.png', 'des2.png')):
    t, s = dem(os.path.join(NGUON, toi), os.path.join(NGUON, sang))
    t.save(OUT + 'nha_%s_toi.png' % ten); s.save(OUT + 'nha_%s_sang.png' % ten)
KHUNG = {'nho': Image.open(OUT + 'nha_nho_sang.png').size, 'to': Image.open(OUT + 'nha_to_sang.png').size}
RONG_NHA = {'nho': (92, 250), 'to': (110, 266)}   # bề ngang ngôi nhà trên bản đồ / bề ngang ngôi nhà trong ảnh tối

R = d['resources']['resources']
def tn(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def anim(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
        {'hasCustomCollisionMask': False, 'image': tn(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
         'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}
def doi_anh(o, ten_anim, f):
    a = next(a for a in o['animations'] if a['name'] == ten_anim)
    a['directions'][0]['sprites'][0]['image'] = tn(f)

n = 0
for L in d['layouts']:
    ob = {o['name']: o for o in L['objects']}
    if 'LinhKien' in ob:
        for h in range(4): doi_anh(ob['LinhKien'], 'diot_%d' % h, OUT + 'diot_%d.png' % h); n += 1
        doi_anh(ob['OKhay'], 'diot', OUT + 'icon_diot.png'); doi_anh(ob['HinhThat'], 'diot', OUT + 'diot_1.png')
    if L['name'] == 'SoTay':
        doi_anh(ob['HinhThatST'], 'diot', OUT + 'diot_1.png'); doi_anh(ob['IconST'], 'diot', OUT + 'icon_diot.png')
    if L['name'] == 'ChonLevel':
        ob['Nha']['animations'] = [anim('%s_%s' % (c, s), OUT + 'nha_%s_%s.png' % (c, s)) for c in ('nho', 'to') for s in ('toi', 'sang')]
        for i in L['instances']:
            if i['name'] != 'Nha': continue
            c = 'nho' if next(v['value'] for v in i['initialVariables'] if v['name'] == 'Trang') == 1 else 'to'
            cx, cy = i['x'] + i['width'] / 2, i['y'] + i['height'] / 2
            k = RONG_NHA[c][0] / RONG_NHA[c][1]; w, h = round(KHUNG[c][0] * k), round(KHUNG[c][1] * k)
            i.update(width=w, height=h, x=round(cx - w / 2), y=round(cy - h / 2))
        # Event: bỏ "Trang 2 -> hình to" lúc vào scene và "nhà đã qua -> opacity 255"; thêm chọn hình sáng / tối.
        def duyet(evs):
            for e in evs:
                yield e, evs; yield from duyet(e.get('events', []))
        bo = [(e, ds) for e, ds in duyet(L['events']) if any(a['type']['value'] == 'SetAnimationName' and a['parameters'][:2] == ['Nha', '"to"'] for a in e.get('actions', []))]
        bo += [(e, ds) for e, ds in duyet(L['events']) if e.get('object') == 'Nha' and e['type'].endswith('ForEach')]
        assert len(bo) == 2, len(bo)
        for e, ds in bo: ds.remove(e)
        hien = next((e, ds) for e, ds in duyet(L['events']) if any(a['type']['value'] == 'Opacity' and a['parameters'] == ['Nha', '=', '105'] for a in e.get('actions', [])))
        hien[0]['actions'][1]['parameters'][2] = '255'
        def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
        def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
        def EV(c, a): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': c, 'actions': a, 'events': []}
        def FE(c, a): return {'type': 'BuiltinCommonInstructions::ForEach', 'object': 'Nha', 'conditions': c, 'actions': a, 'events': []}
        SO = 'Sao["L" + ToString(Nha.SoThuTu)]'
        k = hien[1].index(hien[0]) + 1
        hien[1][k:k] = [
            {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment2': '',
             'comment': 'Hình nhà của nhóm: nhà chưa qua dùng hình tối (nho_toi / to_toi), nhà đã qua (có sao) dùng hình sáng có quầng (nho_sang / to_sang). Trang 1 nhà nhỏ, trang 2 nhà to.'},
            EV([C('NumberObjectVariable', 'Nha', 'Trang', '=', '1')], [A('SetAnimationName', 'Nha', '"nho_toi"')]),
            EV([C('NumberObjectVariable', 'Nha', 'Trang', '=', '2')], [A('SetAnimationName', 'Nha', '"to_toi"')]),
            FE([C('BuiltinCommonInstructions::CompareNumbers', SO, '>', '0'), C('NumberObjectVariable', 'Nha', 'Trang', '=', '1')], [A('SetAnimationName', 'Nha', '"nho_sang"')]),
            FE([C('BuiltinCommonInstructions::CompareNumbers', SO, '>', '0'), C('NumberObjectVariable', 'Nha', 'Trang', '=', '2')], [A('SetAnimationName', 'Nha', '"to_sang"')])]
        for e, _ in duyet(L['events']):
            if e.get('comment', '').startswith('Chỉ hiện nhà, số, sao'):
                e['comment'] = e['comment'].replace('Nhà đã qua (có sao) sáng rõ; nhà đang chơi tới nhấp nháy nhẹ; nhà chưa mở thì mờ.',
                                                    'Nhà đã qua (có sao) dùng hình sáng; nhà chưa qua dùng hình tối; nhà đang chơi tới nhấp nháy nhẹ.')
# Bỏ khai báo ảnh nhà cũ (tách từ mockup) và ô tạm điốt thật nếu không còn object nào dùng.
s = json.dumps([l['objects'] for l in d['layouts']], ensure_ascii=False)
d['resources']['resources'] = [r for r in R if not ((r['file'].startswith('assets/bando_moi/') or r['file'] in ['assets/o_tam/diot_%d.png' % h for h in range(4)] + ['assets/o_tam/icon_diot.png']) and r['file'] not in s)]
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong, đổi hình điốt ở', n // 4, 'scene')
