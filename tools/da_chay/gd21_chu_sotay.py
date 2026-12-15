# Đợt 21 (theo ý nhóm 22/11):
#  1. Chữ to và căn giữa cho dễ đọc: lời Đóm 17 -> 22, căn giữa ngang và dọc trong khung lời thoại; chữ khay đồ, kìm 15 -> 18;
#     bảng thắng (dòng Sổ tay, đồ mới) 18 -> 20.
#  2. Sửa lỗi đợt 19: nhãn "Sơ đồ" trùng tên object TxtSoDo (chữ số đo cũ) nên bị xoá mỗi khi mạch đổi -> đổi tên thành TxtTenSoDo.
#  3. Sổ tay theo đúng bố cục trong Canva "Des Game Điện Đóm" (bảng trắng, bản dựng Sổ tay cuối): tiêu đề "Sổ tay của Đóm" chữ trắng viền
#     xanh phát sáng, nút "Menu" có hình ngôi nhà (cắt từ Canva, assets/nhom_2211/nut_menu.png), cuốn sổ lò xo; trang trái tên viết hoa,
#     HÌNH MINH HỌA + KÝ HIỆU, đoạn mô tả; trang phải nội dung; hàng biểu tượng dùng khung vàng của nhóm (assets/nhom_2211/vien_bieutuong.png),
#     biểu tượng đang xem đổi khung sang xanh và phát sáng (hiệu ứng có sẵn của GDevelop, không vẽ hình mới).
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd21_chu_sotay.py
import json, copy, shutil, sys

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(r['name'] == 'assets/nhom_2211/nut_menu.png' for r in d['resources']['resources']), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot21.json')
CAC_MAN = ['Level%d' % i for i in range(1, 16)] + ['HuongDan']

def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def duyet(evs):
    for e in evs:
        yield e, evs; yield from duyet(e.get('events', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)
R = d['resources']['resources']
def tn(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def co(o, n): o['characterSize'] = o['content']['characterSize'] = n
def canh(o, ngang, doc=None):
    o['textAlignment'] = o['content']['textAlignment'] = ngang
    if doc: o['content']['verticalTextAlignment'] = doc
def mau(o, r, g, b): o['color'] = {'r': r, 'g': g, 'b': b}; o['content']['color'] = '%d;%d;%d' % (r, g, b)

# ---------- 1-2. màn chơi ----------
for L in (lay(n) for n in CAC_MAN):
    obs = L['objects']
    sd = [o for o in obs if o['name'] == 'TxtSoDo']
    assert len(sd) == 2, (L['name'], len(sd))
    sd[1]['name'] = 'TxtTenSoDo'
    for f in L['objectsFolderStructure']['children'][::-1]:
        if f.get('objectName') == 'TxtSoDo': f['objectName'] = 'TxtTenSoDo'; break
    ob = {o['name']: o for o in obs}
    co(ob['TxtThoai'], 22); canh(ob['TxtThoai'], 'center', 'center')
    for t in ('TxtKhay', 'TxtKim'): co(ob[t], 18)
    for t in ('TxtSoTay', 'TxtDoMoi'): co(ob[t], 20)
SD = ext('Sơ đồ')
for e, _ in duyet(SD):
    for a in e.get('actions', []):
        if 'TxtSoDo' in a['parameters']: a['parameters'] = ['TxtTenSoDo' if p == 'TxtSoDo' else p for p in a['parameters']]
assert 'TxtSoDo' not in json.dumps(SD)

# ---------- 3. Sổ tay ----------
ST = lay('SoTay'); ob = {o['name']: o for o in ST['objects']}
ob['NutVeMenu']['animations'][0]['directions'][0]['sprites'][0]['image'] = tn('assets/nhom_2211/nut_menu.png')
ob['OBieuTuong']['animations'][0]['directions'][0]['sprites'][0]['image'] = tn('assets/nhom_2211/vien_bieutuong.png')
ob['OBieuTuong']['effects'] = [
    {'effectType': 'HslAdjustment', 'name': 'DoiMau', 'doubleParameters': {'hue': 0, 'saturation': 0, 'lightness': 0, 'alpha': 1},
     'stringParameters': {}, 'booleanParameters': {'colorize': False}},
    {'effectType': 'Glow', 'name': 'PhatSang', 'doubleParameters': {'distance': 12, 'innerStrength': 0, 'outerStrength': 0},
     'stringParameters': {'color': '80;220;255'}, 'booleanParameters': {}}]
# Tiêu đề: chữ trắng, viền xanh, bóng xanh mờ như bản dựng
td = ob['TxtTieuDe']; mau(td, 255, 255, 255); co(td, 54)
td['content'].update({'isOutlineEnabled': True, 'outlineColor': '40;200;230', 'outlineThickness': 3, 'isShadowEnabled': True,
                      'shadowColor': '60;220;255', 'shadowOpacity': 230, 'shadowBlurRadius': 14, 'shadowDistance': 0, 'shadowAngle': 90})
NAU = (88, 44, 30)
for t in ('TxtTenTrang', 'TxtMoTa', 'TxtGhiChu', 'TxtCapThat', 'TxtCapKH'):
    o = ob[t]; mau(o, *NAU); o['content']['isShadowEnabled'] = False; o['content']['font'] = ob['TxtTenTrang']['content']['font']; o['font'] = o['content']['font']
co(ob['TxtTenTrang'], 36); co(ob['TxtMoTa'], 20); co(ob['TxtGhiChu'], 20); co(ob['TxtCapThat'], 17); co(ob['TxtCapKH'], 17)
canh(ob['TxtMoTa'], 'left'); canh(ob['TxtGhiChu'], 'left')
# Vị trí theo bản dựng (đã quy về khung 1280×720)
VT = {'TxtTieuDe': (170, 28, 700, 72), 'NutVeMenu': (1044, 50, 126, 50), 'KhungSoTay': (115, 118, 1067, 452),
      'TxtTenTrang': (150, 136, 432, 48), 'HinhThatST': (185, 205, 120, 120), 'HinhKiHieuST': (387, 205, 120, 120),
      'TxtCapThat': (145, 342, 200, 26), 'TxtCapKH': (347, 342, 200, 26), 'TxtMoTa': (140, 400, 462, 150),
      'TxtGhiChu': (688, 140, 464, 410), 'TxtEmDaHoc': (688, 140, 10, 10)}
for i in ST['instances']:
    if i['name'] in VT:
        i['x'], i['y'], i['width'], i['height'] = VT[i['name']]; i['customSize'] = True
    v = next((x['value'] for x in i.get('initialVariables', []) if x['name'] == 'ViTri'), None)
    if v is not None:
        x0 = {'OBieuTuong': 0, 'IconST': 11, 'KhoaST': 32}[i['name']]
        i['x'] = 343 + 125 * v + x0; i['y'] = {'OBieuTuong': 604, 'IconST': 615, 'KhoaST': 629}[i['name']]
        if i['name'] == 'OBieuTuong': i['customSize'] = True; i['width'] = i['height'] = 87
SE = ST['events']
for e, ds in duyet(SE):
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'MettreX' and p[0] == 'HinhThatST': p[2] = {'300': '306', '195': '185'}[p[2]]
        if a['type']['value'] == 'MettreX' and p[0] == 'OBieuTuong': p[2] = '640 - (SoTrangMo * 125 - 38) / 2 + OBieuTuong.ViTri * 125'
        if a['type']['value'] == 'MettreX' and p[0] == 'IconST': p[2] = '640 - (SoTrangMo * 125 - 38) / 2 + IconST.ViTri * 125 + 11'
        if a['type']['value'] == 'TextObject::String' and p[0] == 'TxtTenTrang' and p[2] == 'SoTayTrang[TrangST].Ten':
            p[2] = 'ToUpperCase(SoTayTrang[TrangST].Ten)'
        if a['type']['value'] == 'Show' and p[0] == 'TxtEmDaHoc': a['type']['value'] = 'Hide'; a['parameters'] = ['TxtEmDaHoc']
        # khung biểu tượng: không làm tối khung chưa chọn; khung đang chọn đổi sang xanh, phát sáng
        if a['type']['value'] == 'ChangeColor' and p[0] == 'OBieuTuong' and p[1] == '"120;120;150"':
            e['actions'] += [A('SetEffectDoubleParameter', 'OBieuTuong', '"DoiMau"', '"hue"', '0'),
                             A('SetEffectDoubleParameter', 'OBieuTuong', '"PhatSang"', '"outerStrength"', '0')]
            p[1] = '"255;255;255"'
    for c in e.get('conditions', []):
        if c['parameters'][:4] == ['OBieuTuong', 'ViTri', '=', 'TrangST']:
            e['actions'] += [A('SetEffectDoubleParameter', 'OBieuTuong', '"DoiMau"', '"hue"', '140'),
                             A('SetEffectDoubleParameter', 'OBieuTuong', '"PhatSang"', '"outerStrength"', '2.5')]
SE.append(EV([], [A('Hide', 'TxtEmDaHoc')]))
for e, _ in duyet(SE):
    if 'comment' in e and e['comment'].startswith('Sổ tay theo bố cục nhóm'):
        e['comment'] = ('Sổ tay theo bản dựng trong Canva "Des Game Điện Đóm" (22/11): cuốn sổ gáy lò xo; trang trái tên viết hoa, HÌNH MINH HỌA và KÝ HIỆU '
                        '(chữ chú thích đi theo hình), mô tả; trang phải nội dung "đã học". Khung biểu tượng đang xem đổi xanh + phát sáng (hiệu ứng DoiMau, PhatSang).')

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 21')
