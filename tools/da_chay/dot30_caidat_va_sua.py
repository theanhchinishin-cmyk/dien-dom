# Đợt 30 (15/12/2026), theo yêu cầu người dùng sau khi hỏi "có thể cải thiện gì":
#   1. Cài đặt: nút CÀI ĐẶT ở Menu và trong màn chơi, mở bảng có hai thanh kéo:
#      Nhạc nền (biến toàn cục AmLuongNhac, mặc định 35) và Tiếng hiệu ứng (AmLuongHieuUng, mặc định 100).
#      Lưu vào Storage "DienDom", Menu đọc lại khi mở game. Mọi lệnh phát nhạc / tiếng lấy âm lượng từ hai biến này.
#      Hình ghép từ hình có sẵn của nhóm (không vẽ mới): bảng thắng, nền khay, dây thẳng, bóng đèn mới,
#      nút Gợi ý / Kiểm tra gốc viết chữ mới bằng font Grian (cách làm như tools/da_chay/gd5_nut.py).
#   2. Lời báo lỗi cũ: người chơi đổi mạch sau khi bấm KIỂM TRA mà Đóm vẫn đang nói câu báo lỗi
#      thì đổi thành "Sửa xong rồi thì cậu bấm KIỂM TRA lại nhé" (biến LoiVuaBao nhớ câu báo lỗi).
#   3. Băng chuyền (màn 5, 10, 15) xáo trộn mỗi lần vào màn, mỗi loại món rải đều quanh vòng băng.
#   4. Pin, điốt, LED, bóng đèn lấy từ khay ra nằm đúng hướng hình trong khay.
# Chạy từ thư mục gốc dự án, sau khi đóng GDevelop. Chỉ chạy một lần.
import copy, json, os, shutil, uuid
from PIL import Image, ImageDraw, ImageFont, ImageFilter

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(v['name'] == 'AmLuongNhac' for v in d['variables']), 'đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot30.json')

def C(t, *p, inv=False):
    c = {'type': {'value': t}, 'parameters': list(p)}
    if inv: c['type']['inverted'] = True
    return c
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def OR(*cs): return {'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': list(cs)}
def EV(conds=(), acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(conds), 'actions': list(acts), 'events': list(sub)}
def GHI(text): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': text, 'comment2': ''}
def NHOM(ten, evs): return {'type': 'BuiltinCommonInstructions::Group', 'name': ten, 'source': '', 'creationTime': 0, 'colorR': 255, 'colorG': 230, 'colorB': 196, 'events': list(evs)}
def LINK(t): return {'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': t, 'actions': []}
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

L = {l['name']: l for l in d['layouts']}
E = {e['name']: e for e in d['externalEvents']}
def tat_ca_event():
    def walk(evs):
        for e in evs:
            yield e
            yield from walk(e.get('events', []))
    for l in d['layouts']: yield from walk(l['events'])
    for x in d['externalEvents']: yield from walk(x['events'])

# ---------- 1. Hình (assets/caidat/) ----------
G = 'tu_nhom/goc/Game II_ Điện Đóm/Asset/Asset-20261013T122201Z-1-001/Asset/Vật dụng/'
FG = 'assets/fonts/Font_Grian_sua.otf'
NEN = {'cam': ('Nut_kiemtra.png', 418, (20, 414, 4, 96)), 'xanh': ('Nut_goiy.png', 372, (34, 372, 18, 116))}
def than_nut(mau):
    f, cot, (x0, x1, y0, y1) = NEN[mau]
    im = Image.open(G + f).convert('RGBA')
    col = im.crop((cot, 0, cot + 1, im.height))
    im.paste(col.resize((x1 - x0, im.height)).crop((0, y0, x1 - x0, y1)), (x0, y0))
    return im
def viet(im, chu, co, tam_y):
    dr = ImageDraw.Draw(im); f = ImageFont.truetype(FG, co)
    x = (im.width - dr.textlength(chu, font=f)) / 2
    bb = dr.textbbox((0, 0), chu, font=f); y = tam_y - (bb[1] + bb[3]) / 2
    bong = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(bong).text((x, y + 4), chu, font=f, fill=(90, 20, 10, 110))
    im.alpha_composite(bong.filter(ImageFilter.GaussianBlur(2)))
    dr.text((x, y), chu, font=f, fill=(255, 255, 255, 255))
    return im
def cao(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
os.makedirs('assets/caidat', exist_ok=True)
nut_cd = cao(viet(than_nut('xanh'), 'CÀI ĐẶT', 80, 66), 39); nut_cd.save('assets/caidat/nut_caidat.png')
nut_xong = cao(viet(than_nut('cam'), 'XONG', 84, 50), 50); nut_xong.save('assets/caidat/nut_xong.png')
day = Image.open('assets/manh/day_thang_0.png').convert('RGBA')
assert day.getbbox()[1:4:2] == (39, 55), day.getbbox()
day.crop((0, 39, 96, 55)).save('assets/caidat/day_vang.png')       # đoạn dây vàng 96 × 16

R = d['resources']['resources']
for f in ('assets/caidat/nut_caidat.png', 'assets/caidat/nut_xong.png', 'assets/caidat/day_vang.png'):
    R.append({'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
for f in ('assets/ui/Bang_thang.png', 'assets/ui/Khay_nen.png', 'assets/ui/Man_toi.png', 'assets/nhom_1312/icon_den.png'):
    assert any(r['name'] == f for r in R), f

# ---------- 2. Biến toàn cục ----------
for v in ({'name': 'AmLuongNhac', 'type': 'number', 'value': 35},
          {'name': 'AmLuongHieuUng', 'type': 'number', 'value': 100},
          {'name': 'CDMo', 'type': 'number', 'value': 0},
          {'name': 'CDDaTao', 'type': 'number', 'value': 0},
          {'name': 'CDKeo', 'type': 'string', 'value': ''},
          {'name': 'TrangThaiTruocCD', 'type': 'string', 'value': ''}):
    d['variables'].append(v)
# biến màn LoiVuaBao (câu báo lỗi vừa nói) cho mọi scene màn chơi
n_lvb = 0
for l in d['layouts']:
    if any(v['name'] == 'TatDen' for v in l['variables']):
        l['variables'].append({'name': 'LoiVuaBao', 'persistentUuid': str(uuid.uuid4()), 'type': 'string', 'value': ''}); n_lvb += 1
assert n_lvb == 21, n_lvb   # Level1..20 + HuongDan

# ---------- 3. Object toàn cục của bảng Cài đặt ----------
def sprite(ten, anh, goc=(0, 0), bien=()):
    return {'adaptCollisionMaskAutomatically': False, 'assetStoreId': '', 'name': ten, 'type': 'Sprite', 'updateIfNotVisible': False,
            'variables': [dict(v) for v in bien], 'effects': [], 'behaviors': [],
            'animations': [{'name': 'n', 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
                {'hasCustomCollisionMask': False, 'image': anh, 'points': [], 'originPoint': {'name': 'origine', 'x': goc[0], 'y': goc[1]},
                 'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}]}
def chu(ten, mau_obj, font, co, mau, bien=()):
    o = copy.deepcopy([x for x in L['Level1']['objects'] if x['name'] == mau_obj][0])
    o['name'] = ten; o['variables'] = [dict(v) for v in bien]
    o['string'] = o['content']['text'] = ' '
    o['font'] = o['content']['font'] = font
    o['characterSize'] = o['content']['characterSize'] = co
    o['textAlignment'] = o['content']['textAlignment'] = 'left'
    o['color'] = dict(zip('rgb', mau)); o['content']['color'] = ';'.join(map(str, mau))
    return o
TILE = ({'name': 'TiLe', 'type': 'number', 'value': 1}, {'name': 'TiLeMucTieu', 'type': 'number', 'value': 1})
VAI = ({'name': 'Vai', 'type': 'string', 'value': ''},)
OBJ = [sprite('NutCaiDat', 'assets/caidat/nut_caidat.png', (nut_cd.width // 2, 20), TILE),
       sprite('NutCDXong', 'assets/caidat/nut_xong.png', (nut_xong.width // 2, 25), TILE),
       sprite('CDNen', 'assets/ui/Man_toi.png'),
       sprite('CDBang', 'assets/ui/Bang_thang.png'),
       sprite('CDRanh', 'assets/ui/Khay_nen.png', (0, 0), VAI),
       sprite('CDDay', 'assets/caidat/day_vang.png', (0, 8), VAI),
       sprite('CDNut', 'assets/nhom_1312/icon_den.png', (40, 40), VAI),
       chu('CDTieuDe', 'TxtTenMan', 'assets/fonts/Font_Grian_sua.otf', 40, (242, 178, 51)),
       chu('CDChu', 'TxtThoai', 'Lexend.ttf', 22, (250, 248, 255), VAI)]
for o in OBJ:
    assert not any(x['name'] == o['name'] for l in d['layouts'] for x in l['objects']), o['name']
d['objects'].extend(OBJ)
d['objectsFolderStructure'].setdefault('children', []).extend({'objectName': o['name']} for o in OBJ)

# nút CÀI ĐẶT đặt sẵn: Menu góc trên phải; trong màn bên trái nút CHỌN MÀN (x 1110..1240, y 12..51)
def dat_nut(l, x, y, z):
    l['instances'].append({'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'NutCaiDat',
                           'persistentUuid': str(uuid.uuid4()), 'width': 0, 'x': x, 'y': y, 'zOrder': z,
                           'numberProperties': [], 'stringProperties': [], 'initialVariables': []})
dat_nut(L['Menu'], 1193, 31.5, 5)
for i in range(1, 21):
    l = L[f'Level{i}']
    assert [(x['x'], x['y']) for x in l['instances'] if x['name'] == 'NutChonMan'] == [(1110, 12)], i
    dat_nut(l, 1041, 31.5, 2)

# ---------- 4. External Events "Cài đặt" (dùng chung cho Menu và các màn) ----------
X0, W = 420, 360          # thanh kéo: từ x = 420, dài 360 px (3,6 px cho mỗi 1%)
HANG = {'nhac': 305, 'hieuung': 405}
BIEN = {'nhac': 'AmLuongNhac', 'hieuung': 'AmLuongHieuUng'}
def vai(obj, v): return C('StringObjectVariable', obj, 'Vai', '=', q(v))
NUT_TIENG = A('PlaySound', '', 'assets/amthanh/nut.mp3', '', 'AmLuongHieuUng', '1')

# Mỗi lần tạo một hình nằm trong một event con riêng: hai lệnh Create cùng một object trong cùng một event
# thì lệnh sau vẫn chọn cả hình tạo trước, nên đặt biến Vai sẽ đè lên cả hai.
tao = [[A('Create', '', 'CDNen', '0', '0', ''), A('ChangeScale', 'CDNen', '=', '20'), A('SetZOrder', 'CDNen', '=', '900'), A('Opacity', 'CDNen', '=', '170')],
       [A('Create', '', 'CDBang', '360', '180', ''), A('SetZOrder', 'CDBang', '=', '901')],
       [A('Create', '', 'CDTieuDe', '0', '196', ''), A('SetZOrder', 'CDTieuDe', '=', '902'),
        A('TextObject::String', 'CDTieuDe', '=', q('Cài đặt')), A('SetX', 'CDTieuDe', '=', '640 - CDTieuDe.Width() / 2')]]
for k, nhan in (('nhac', 'Nhạc nền'), ('hieuung', 'Tiếng hiệu ứng')):
    y = HANG[k]
    tao += [[A('Create', '', 'CDChu', str(X0), str(y - 52), ''), A('SetZOrder', 'CDChu', '=', '902'),
             A('TextObject::String', 'CDChu', '=', q(nhan)), A('SetStringObjectVariable', 'CDChu', 'Vai', '=', q('nhan'))],
            [A('Create', '', 'CDRanh', str(X0), str(y - 11), ''), A('SetZOrder', 'CDRanh', '=', '902'),
             A('ChangeScaleWidth', 'CDRanh', '=', str(W / 1200)), A('ChangeScaleHeight', 'CDRanh', '=', str(22 / 132)),
             A('SetStringObjectVariable', 'CDRanh', 'Vai', '=', q(k))],
            [A('Create', '', 'CDDay', str(X0), str(y), ''), A('SetZOrder', 'CDDay', '=', '903'),
             A('SetStringObjectVariable', 'CDDay', 'Vai', '=', q(k))],
            [A('Create', '', 'CDNut', str(X0), str(y), ''), A('SetZOrder', 'CDNut', '=', '904'), A('ChangeScale', 'CDNut', '=', '0.65'),
             A('SetStringObjectVariable', 'CDNut', 'Vai', '=', q(k))],
            [A('Create', '', 'CDChu', str(X0 + W + 42), str(y - 12), ''), A('SetZOrder', 'CDChu', '=', '902'),
             A('SetStringObjectVariable', 'CDChu', 'Vai', '=', q('so_' + k))]]
tao += [[A('Create', '', 'NutCDXong', '640', '492', ''), A('SetZOrder', 'NutCDXong', '=', '904')]]
TAO = EV([C('NumberVariable', 'CDMo', '=', '1'), C('NumberVariable', 'CDDaTao', '=', '0')],
         [A('SetNumberVariable', 'CDDaTao', '=', '1'), NUT_TIENG], [EV([], t) for t in tao])

cap_nhat = []
for k in ('nhac', 'hieuung'):
    b = BIEN[k]
    cap_nhat += [EV([vai('CDDay', k)], [A('ChangeScaleWidth', 'CDDay', '=', f'max(0.01, {W / 100} * {b} / 96)'), A('Show', 'CDDay')],
                    [EV([C('NumberVariable', b, '=', '0')], [A('Hide', 'CDDay')])]),
                 EV([vai('CDNut', k)], [A('SetX', 'CDNut', '=', f'{X0} + {W / 100} * {b}'), A('ChangeColor', 'CDNut', '"255;255;255"')],
                    [EV([C('NumberVariable', b, '=', '0')], [A('ChangeColor', 'CDNut', '"115;115;115"')])]),
                 EV([vai('CDChu', 'so_' + k)], [A('TextObject::String', 'CDChu', '=', f'ToString({b}) + "%"')])]

bat_dau_keo = []
for k in ('nhac', 'hieuung'):
    bat_dau_keo.append(EV([C('BuiltinCommonInstructions::CompareNumbers', f'abs(CursorY() - {HANG[k]})', '<=', '26'),
                           C('BuiltinCommonInstructions::CompareNumbers', 'CursorX()', '>=', str(X0 - 24)),
                           C('BuiltinCommonInstructions::CompareNumbers', 'CursorX()', '<=', str(X0 + W + 24))],
                          [A('SetStringVariable', 'CDKeo', '=', q(k))]))
keo = [EV([C('StringVariable', 'CDKeo', '=', q(k)), C('MouseButtonPressed', '', 'Left')],
          [A('SetNumberVariable', BIEN[k], '=', f'clamp(round((CursorX() - {X0}) / {W / 100}), 0, 100)')]) for k in ('nhac', 'hieuung')]

XOA = ['CDNen', 'CDBang', 'CDTieuDe', 'CDChu', 'CDRanh', 'CDDay', 'CDNut', 'NutCDXong']
DONG = [A('Delete', o, '') for o in XOA] + [A('SetNumberVariable', 'CDMo', '=', '0'), A('SetNumberVariable', 'CDDaTao', '=', '0'), NUT_TIENG]
cai_dat = [
    GHI('Cài đặt (đợt 30): nút CÀI ĐẶT (Menu và trong màn chơi, object toàn cục NutCaiDat) mở bảng có hai thanh kéo: '
        'Nhạc nền (biến toàn cục AmLuongNhac, mặc định 35) và Tiếng hiệu ứng (AmLuongHieuUng, mặc định 100), từ 0 đến 100. '
        'Kéo bóng đèn dọc sợi dây vàng để chỉnh; thả chuột thì lưu vào bộ nhớ máy (Storage "DienDom"), Menu đọc lại khi mở game. '
        'Mọi lệnh phát nhạc và tiếng trong game lấy âm lượng từ hai biến này. '
        'Ai mở bảng: Menu (nhóm Nút bấm) và External Events "Nút bấm" của các màn đặt CDMo = 1; trong màn, trạng thái game chuyển sang "caidat" '
        'nên mọi thao tác chơi và đồng hồ dừng lại, bấm XONG (hoặc phím Esc) thì trở lại trạng thái cũ (TrangThaiTruocCD). '
        'CDDaTao = 1 khi đã tạo hình bảng; CDKeo = thanh đang kéo ("nhac" / "hieuung"). '
        'Hình ghép từ hình có sẵn của nhóm, không vẽ mới: bảng = assets/ui/Bang_thang.png, rãnh = Khay_nen.png, dây vàng = cắt từ dây thẳng, '
        'nút kéo = bóng đèn mới (xám khi về 0), nút CÀI ĐẶT / XONG = nút Gợi ý / Kiểm tra gốc viết chữ mới (assets/caidat/).'),
    EV([C('SceneJustBegins')], [A('SetNumberVariable', 'CDMo', '=', '0'), A('SetNumberVariable', 'CDDaTao', '=', '0'), A('SetStringVariable', 'CDKeo', '=', '""')]),
    GHI('Nút CÀI ĐẶT và nút XONG phóng 1,05 lần khi rê chuột, lún 0,95 lần khi nhấn (điểm gốc ở giữa nút nên phóng đều quanh tâm).'),
    EV([], [A('SetNumberObjectVariable', 'NutCaiDat', 'TiLeMucTieu', '=', '1'), A('SetNumberObjectVariable', 'NutCDXong', 'TiLeMucTieu', '=', '1')]),
    EV([C('IsCursorOnObject', 'NutCaiDat', '', 'yes', ''), C('NumberVariable', 'CDMo', '=', '0')], [A('SetNumberObjectVariable', 'NutCaiDat', 'TiLeMucTieu', '=', '1.05')],
       [EV([C('MouseButtonPressed', '', 'Left')], [A('SetNumberObjectVariable', 'NutCaiDat', 'TiLeMucTieu', '=', '0.95')])]),
    EV([C('IsCursorOnObject', 'NutCDXong', '', 'yes', '')], [A('SetNumberObjectVariable', 'NutCDXong', 'TiLeMucTieu', '=', '1.05')],
       [EV([C('MouseButtonPressed', '', 'Left')], [A('SetNumberObjectVariable', 'NutCDXong', 'TiLeMucTieu', '=', '0.95')])]),
    EV([], [A('SetNumberObjectVariable', 'NutCaiDat', 'TiLe', '+', '(NutCaiDat.TiLeMucTieu - NutCaiDat.TiLe) * min(1, TimeDelta() * 16)'),
            A('ChangeScale', 'NutCaiDat', '=', 'NutCaiDat.TiLe'),
            A('SetNumberObjectVariable', 'NutCDXong', 'TiLe', '+', '(NutCDXong.TiLeMucTieu - NutCDXong.TiLe) * min(1, TimeDelta() * 16)'),
            A('ChangeScale', 'NutCDXong', '=', 'NutCDXong.TiLe')]),
    GHI(f'Mở bảng: tạo hình bảng trên cùng (Z từ 900). Hai thanh: Nhạc nền ở y = {HANG["nhac"]}, Tiếng hiệu ứng ở y = {HANG["hieuung"]} '
        f'(tâm thanh), thanh bắt đầu ở x = {X0}, dài {W} px. Mỗi object có biến Vai cho biết nó thuộc thanh nào.'),
    TAO,
    GHI('Mỗi khung hình: dây vàng dài theo âm lượng, bóng đèn nằm ở đầu dây, số % bên phải.'),
    EV([C('NumberVariable', 'CDDaTao', '=', '1')], [], cap_nhat),
    GHI('Nhấn chuột trong dải quanh một thanh (cao 52 px) thì bắt đầu kéo thanh đó; giữ chuột thì âm lượng theo vị trí chuột.'),
    EV([C('NumberVariable', 'CDDaTao', '=', '1'), C('StringVariable', 'CDKeo', '=', '""'), C('MouseButtonPressed', '', 'Left')], [], bat_dau_keo),
    *keo,
    GHI('Thả chuột: lưu hai âm lượng vào bộ nhớ máy. Vừa chỉnh Tiếng hiệu ứng thì phát thử một tiếng bấm nút.'),
    EV([C('StringVariable', 'CDKeo', '=', q('hieuung')), C('MouseButtonPressed', '', 'Left', inv=True)], [NUT_TIENG]),
    EV([C('StringVariable', 'CDKeo', '!=', '""'), C('MouseButtonPressed', '', 'Left', inv=True)],
       [A('EcrireFichierExp', '"DienDom"', '"AmLuongNhac"', 'AmLuongNhac'),
        A('EcrireFichierExp', '"DienDom"', '"AmLuongHieuUng"', 'AmLuongHieuUng'),
        A('SetStringVariable', 'CDKeo', '=', '""')]),
    GHI('Đóng bảng: thả chuột trên nút XONG hoặc bấm phím Esc.'),
    EV([C('NumberVariable', 'CDDaTao', '=', '1'), C('StringVariable', 'CDKeo', '=', '""'),
        C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutCDXong', '', 'yes', '')], DONG),
    EV([C('NumberVariable', 'CDDaTao', '=', '1'), C('StringVariable', 'CDKeo', '=', '""'), C('KeyReleased', '', 'Escape')], DONG),
]
d['externalEvents'].append({'associatedLayout': 'Level1', 'name': 'Cài đặt', 'events': cai_dat})

# gắn vào các màn: Link trong "Sự kiện chung các màn", trước "Cuối khung hình"
ch = E['Sự kiện chung các màn']['events']
i = next(i for i, e in enumerate(ch) if e.get('target') == 'Cuối khung hình')
assert ch[i - 1]['type'].endswith('Comment')
ch[i - 1:i - 1] = [copy.deepcopy(ch[i - 1]) | {'comment': 'Cài đặt: Bảng chỉnh âm lượng nhạc nền và tiếng hiệu ứng (đợt 30). Nút mở bảng nằm trong "Nút bấm".'},
                   LINK('Cài đặt')]

# "Nút bấm" của màn: mở bảng (dừng game), đóng xong thì trở lại trạng thái cũ
nb = E['Nút bấm']['events']
nb.append(NHOM('Nút Cài đặt', [
    GHI('Đợt 30: thả chuột trên nút CÀI ĐẶT thì mở bảng Cài đặt (External Events "Cài đặt"). Lúc bảng mở, TrangThaiGame = "caidat" '
        'nên mọi thao tác chơi, băng chuyền và đồng hồ ★2 dừng lại (không mở lúc đang chờ bảng thắng hiện, "thang_cho"). Đóng bảng xong (CDMo = 0) thì chờ thả chuột rồi mới trở lại '
        'trạng thái cũ, để cú bấm XONG không rơi xuống bảng mạch.'),
    EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutCaiDat', '', 'yes', ''), C('NumberVariable', 'CDMo', '=', '0'),
        C('StringVariable', 'TrangThaiGame', '!=', q('caidat')), C('StringVariable', 'TrangThaiGame', '!=', q('thang_cho')),
        C('StringVariable', 'TrangThaiGame', '!=', q('hd_xong')), C('NumberVariable', 'DangKeo', '=', '0'), C('NumberVariable', 'DangKeoKim', '=', '0')],
       [A('SetStringVariable', 'TrangThaiTruocCD', '=', 'TrangThaiGame'), A('SetStringVariable', 'TrangThaiGame', '=', q('caidat')),
        A('SetNumberVariable', 'CDMo', '=', '1')]),
    EV([C('NumberVariable', 'CDMo', '=', '0'), C('StringVariable', 'TrangThaiGame', '=', q('caidat')),
        C('MouseButtonPressed', '', 'Left', inv=True), C('MouseButtonReleased', '', 'Left', inv=True)],
       [A('SetStringVariable', 'TrangThaiGame', '=', 'TrangThaiTruocCD')])]))

# Menu: nút CÀI ĐẶT, chặn nút CHƠI / SỔ TAY khi bảng đang mở, đọc âm lượng đã lưu, Link "Cài đặt"
me = L['Menu']['events']
g_nut = me[4]; assert g_nut.get('name') == 'Nút bấm'
for e in g_nut['events'][1:3]:
    assert [c['type']['value'] for c in e['conditions']] == ['MouseButtonReleased', 'IsCursorOnObject']
    e['conditions'].append(C('NumberVariable', 'CDMo', '=', '0'))
g_nut['events'].append(EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutCaiDat', '', 'yes', ''), C('NumberVariable', 'CDMo', '=', '0')],
                          [A('SetNumberVariable', 'CDMo', '=', '1')]))
g_nut['events'][0]['comment'] += ' Nút Cài đặt (đợt 30) mở bảng chỉnh âm lượng; lúc bảng mở thì hai nút kia không bấm được.'
doc = me[3]['events'][1]
mau_doc = doc['events'][0]; assert mau_doc['actions'][0]['type']['value'] == 'LireFichierExp'
for b in ('AmLuongNhac', 'AmLuongHieuUng'):
    e = copy.deepcopy(mau_doc)
    e['conditions'][0]['parameters'][1] = q(b)
    e['actions'][0]['parameters'][1] = q(b)
    e['actions'][1]['parameters'][0] = b
    doc['events'].append(e)
me[3]['events'][0]['comment'] += ' AmLuongNhac, AmLuongHieuUng = âm lượng đã chỉnh trong Cài đặt (đợt 30).'
me += [copy.deepcopy(ch[0]) | {'comment': 'Cài đặt (đợt 30): bảng chỉnh âm lượng nhạc nền và tiếng hiệu ứng, dùng chung với các màn.'}, LINK('Cài đặt')]

# ---------- 5. Âm lượng lấy từ biến ----------
n_nhac = n_tieng = 0
for e in tat_ca_event():
    for a in e.get('actions', []):
        t, p = a['type']['value'], a['parameters']
        if t == 'PlayMusicOnChannel':
            assert p[4] == '60', p; p[4] = 'AmLuongNhac'; n_nhac += 1
        elif t == 'SetMusicChannelVolume':
            assert p[3] == '35', p; p[3] = 'AmLuongNhac'; n_nhac += 1
        elif t == 'PlaySound' and p[3] == '100':
            p[3] = 'AmLuongHieuUng'; n_tieng += 1
    if e['type'].endswith('Comment') and 'âm lượng 35' in e.get('comment', ''):
        e['comment'] = e['comment'].replace('âm lượng 35', 'âm lượng theo Cài đặt (biến AmLuongNhac, mặc định 35)')
print('nhạc', n_nhac, 'tiếng', n_tieng)
assert n_nhac == 9 and n_tieng == 33, (n_nhac, n_tieng)

# ---------- 6. Lời báo lỗi cũ ----------
tb = E['Đóm thông báo']['events'][0]['events'][1]['events']
j = next(i for i, e in enumerate(tb) if e['type'].endswith('Comment') and e['comment'].startswith('Ô bị lỗi nháy viền đỏ'))
tb[j:j] = [GHI('Đợt 30: nhớ câu báo lỗi vừa nói (LoiVuaBao). Người chơi đổi mạch mà Đóm vẫn đang nói câu đó thì khối '
               '"Tắt đèn khi mạch đổi" thay bằng câu nhắc bấm KIỂM TRA lại.'),
           EV([C('NumberVariable', 'KiemTraNgam', '=', '0')], [A('SetStringVariable', 'LoiVuaBao', '=', '""')],
              [EV([C('StringVariable', 'KetQua', '!=', q('OK'))], [A('SetStringVariable', 'LoiVuaBao', '=', 'TxtThoai.String()')])])]
td = E['Tắt đèn khi mạch đổi']['events'][0]['events']
assert td[1]['actions'][1]['parameters'] == ['TatDen', '=', '0']
td[1:1] = [GHI('Đợt 30: mạch vừa đổi (TatDen = 1) mà Đóm vẫn đang nói câu báo lỗi của lần KIỂM TRA trước (LoiVuaBao) '
               'thì đổi sang câu nhắc kiểm tra lại, để câu báo lỗi cũ không còn nằm đó sau khi đã sửa.'),
           EV([C('NumberVariable', 'TatDen', '=', '1'), C('StringVariable', 'LoiVuaBao', '!=', '""'),
               C('StringVariable', 'TrangThaiGame', '=', q('choi')),
               C('BuiltinCommonInstructions::CompareStrings', 'TxtThoai.String()', '=', 'LoiVuaBao')],
              [A('TextObject::String', 'TxtThoai', '=', q('Sửa xong rồi thì cậu bấm KIỂM TRA lại nhé')),
               A('SetStringVariable', 'LoiVuaBao', '=', '""')])]

# ---------- 7. Hướng của đồ lấy từ khay = hướng hình trong khay ----------
kt = E['Kéo thả']['events'][0]['events']
lay = next(e for e in kt if any(a['type']['value'] == 'Create' and a['parameters'][1] == 'LinhKien' for a in e.get('actions', [])))
sub = lay['events']
assert sub[0]['conditions'][0]['parameters'] == ['LinhKien', 'Loai', '=', '"pin"'] and sub[0]['actions'][0]['parameters'] == ['LinhKien', 'Huong', '=', '1']
assert sub[1]['conditions'][0]['parameters'] == ['BangVoTan', '=', '1']   # băng chạy mãi (màn 5): giữ hướng của món trên băng
KH = C('BuiltinCommonInstructions::CompareNumbers', 'DungCu[LinhKien.Loai].MoKiHieu', '<', 'LevelHienTai')
def huong(loai, h, ki_hieu=None):
    cs = [C('StringObjectVariable', 'LinhKien', 'Loai', '=', q(loai))]
    if ki_hieu is not None:
        k = copy.deepcopy(KH)
        if not ki_hieu: k['type']['inverted'] = True
        cs.append(k)
    return EV(cs, [A('SetNumberObjectVariable', 'LinhKien', 'Huong', '=', str(h))])
sub[0:1] = [GHI('Đợt 30: đồ lấy từ khay nằm đúng hướng hình trong khay (góp ý chơi thử lượt 2). Hướng: 0 = cực + / đầu vào ở trên, '
                '1 = bên phải, 2 = dưới, 3 = trái (xem BẢNG HƯỚNG XOAY). Pin thật trong khay đứng dọc cực + trên (0), pin kí hiệu nằm ngang '
                'cực + bên trái (3); điốt thật có vạch ở bên trái (1), điốt kí hiệu mũi tên sang phải (3); LED (thật và kí hiệu) 3; '
                'bóng đèn nằm ngang (1). Đồ đã đổi sang kí hiệu khi MoKiHieu của nó nhỏ hơn số màn. Đồ vốn là kí hiệu trong khay: '
                'nguon_kh 3, led_kh 3, den_kh 1. Dây, công tắc, đồng hồ giữ hướng 0. Màn 5 (băng chạy mãi) vẫn lấy hướng của món trên băng.'),
            huong('pin', 0, False), huong('pin', 3, True), huong('diot', 1, False), huong('diot', 3, True),
            huong('led', 3), huong('den', 1), huong('nguon_kh', 3), huong('led_kh', 3), huong('den_kh', 1)]
cmt = next(e for e in sub if e['type'].endswith('Comment') and 'Pin lấy ra nằm ngang' in e['comment'])
cmt['comment'] = cmt['comment'].replace(' Pin lấy ra nằm ngang, người chơi tự xoay.', ' Hướng lấy ra: xem ghi chú đợt 30 ở trên.')

# ---------- 8. Xáo trộn băng chuyền ----------
kt0 = E['Khởi tạo']['events'][0]['events'][1]['events']
j = next(i for i, e in enumerate(kt0) if e['type'].endswith('Comment') and 'Tạo bảng mạch có sẵn' in e['comment'])
assert kt0[j - 1]['conditions'][1]['parameters'] == ['BangVoTan', '=', '0']
JS = '''// Đợt 30: xáo trộn băng chuyền mỗi lần vào màn (màn 5, 10, 15). Mỗi món trên băng có ViTri = chỗ của nó trên vòng băng.
// Cách xếp: gom món theo loại + hướng; loại có k món thì món thứ j nhận khoá (j + lệch) / k, lệch ngẫu nhiên riêng cho
// từng loại; xếp tất cả theo khoá rồi chia lại các chỗ cũ theo thứ tự đó. Như vậy mỗi loại rải đều quanh vòng băng,
// món hiếm (công tắc, điốt) không dồn một chỗ, người chơi không phải chờ cả vòng mới thấy món mình cần.
const sv = runtimeScene.getVariables();
if (sv.get('BangChuyen').getAsNumber() === 1) {
  const nhom = {};
  for (const o of runtimeScene.getObjects('OKhay')) {
    const v = o.getVariables();
    const k = v.get('LoaiKhay').getAsString() + '_' + v.get('Huong').getAsNumber();
    (nhom[k] = nhom[k] || []).push(o);
  }
  const ds = [], cho = [];
  for (const k in nhom) {
    for (const o of nhom[k]) cho.push(o.getVariables().get('ViTri').getAsNumber());
    const lech = Math.random();
    nhom[k].forEach((o, j) => ds.push({ o: o, khoa: (j + lech) / nhom[k].length + Math.random() * 0.001 }));
  }
  ds.sort((a, b) => a.khoa - b.khoa);
  cho.sort((a, b) => a - b);   // giữ nguyên tập chỗ cũ, chỉ đổi món nào nằm chỗ nào
  ds.forEach((x, i) => x.o.getVariables().get('ViTri').setNumber(cho[i]));
}'''
kt0[j:j] = [GHI('Đợt 30: xáo trộn băng chuyền (đoạn JavaScript bên dưới): món cùng loại không còn nằm liền nhau, mỗi lần vào màn một thứ tự khác.'),
            {'type': 'BuiltinCommonInstructions::JsCode', 'inlineCode': JS, 'parameterObjects': '', 'useStrict': True, 'eventsSheetExpanded': False}]

# ---------- 9. Ghi ----------
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 30')
