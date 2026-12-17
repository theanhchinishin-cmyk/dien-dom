# Đợt 33 (4): đổi màn chọn level (scene ChonLevel) thành Bản đồ làng hình rắn theo hình mẫu của nhóm
# (tu_nhom/goc/drive_16-12/canva/mau_ban_do_ran.png). Đóng GDevelop trước khi chạy:
#   python -I -X utf8 tools/da_chay/dot33_bando.py
# - 20 ngôi nhà trên một màn hình, 4 hàng: 01→05, 06←10, 11→15, 16←20; nhà 05, 10, 15 là nhà lễ hội.
# - Đường chấm sáng có mũi tên nối các nhà (DuongNoi); đường tới nhà chưa mở thì mờ, nhà chưa mở tô tối.
# - 3 ngôi sao trên mái mỗi nhà, số nhà trên biển nhà; rê chuột lên nhà thì hiện tên nhà.
# - Bỏ 2 trang bản đồ (nút "Đi tiếp >", "< Quay lại") và đường kẻ nét đứt cũ.
# Toạ độ nhà, đường đo từ hình mẫu (rộng 1236 px) rồi nhân 1280 / 1236.
import copy, json, shutil, sys, uuid
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
CL = scene(d, 'ChonLevel')
assert any(o['name'] == 'NutTrang' for o in CL['objects']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-bando.json')
O = {o['name']: o for o in CL['objects']}


def anh(file):
    if not any(r['name'] == file for r in d['resources']['resources']):
        d['resources']['resources'].append({'alwaysLoaded': False, 'file': file, 'kind': 'image', 'metadata': '', 'name': file,
                                            'smoothed': True, 'userAdded': True})
    return file


def hinh(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [{
        'hasCustomCollisionMask': False, 'image': anh(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
        'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}


def bien(**kv):
    return [{'name': k, 'type': 'number', 'value': v} for k, v in kv.items()]


def inst(ten, x, y, z, w=None, h=None, anim=None, goc=0, **bien_):
    return {'angle': goc, 'customSize': w is not None, 'height': h or 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()),
            'width': w or 0, 'x': round(x, 1), 'y': round(y, 1), 'zOrder': z,
            'numberProperties': [] if anim is None else [{'name': 'animation', 'value': anim}],
            'stringProperties': [], 'initialVariables': bien(**bien_)}


R = 'assets/nhom_1612/'
# ---------- Object ----------
O['Nha']['animations'] = [hinh('thuong', R + 'nha.png'), hinh('le', R + 'nha_le.png')]
O['Nha']['variables'] = bien(SoThuTu=0)
O['SaoNha']['animations'] = [hinh('tat', R + 'sao_tat.png'), hinh('sang', R + 'sao_sang.png')]
O['SaoNha']['variables'] = bien(SoThuTu=0, ThuTu=0)
so = O['TxtSoNha']
so['variables'] = bien(SoThuTu=0)
so['textAlignment'] = so['content']['textAlignment'] = 'center'
so['characterSize'] = so['content']['characterSize'] = 26
so['color'] = {'r': 222, 'g': 84, 'b': 96}
so['content'].update(color='222;84;96', isOutlineEnabled=True, outlineColor='255;255;255', outlineThickness=3, isShadowEnabled=False)
duong = {'adaptCollisionMaskAutomatically': False, 'assetStoreId': '', 'name': 'DuongNoi', 'type': 'Sprite', 'updateIfNotVisible': False,
         'variables': bien(SoThuTu=0), 'effects': [], 'behaviors': [],
         'animations': [hinh(t, R + 'duong_%s.png' % t) for t in ('phai', 'trai', 'xuong_phai', 'xuong_trai')]}
khung = {'assetStoreId': '', 'name': 'KhungTen', 'type': 'PanelSpriteObject::PanelSprite', 'variables': [], 'effects': [], 'behaviors': [],
         'texture': anh('assets/ui/Khung_nv.png'), 'width': 200, 'height': 38, 'leftMargin': 18, 'topMargin': 18, 'rightMargin': 18,
         'bottomMargin': 18, 'tiled': False}
ten = copy.deepcopy(next(o for o in scene(d, 'Level1')['objects'] if o['name'] == 'TxtThoai'))
ten['name'], ten['variables'] = 'TxtTenNha', []
ten['characterSize'] = ten['content']['characterSize'] = 20
ten['textAlignment'] = ten['content']['textAlignment'] = 'left'
BO = ('DuongDi', 'NutTrang', 'TxtNutTrang')
CL['objects'] = [o for o in CL['objects'] if o['name'] not in BO]
i = next(k for k, o in enumerate(CL['objects']) if o['name'] == 'Nha')
CL['objects'][i:i] = [duong]
CL['objects'] += [khung, ten]
CL['objectsFolderStructure']['children'] = [c for c in CL['objectsFolderStructure']['children'] if c.get('objectName') not in BO]
CL['objectsFolderStructure']['children'] += [{'objectName': n} for n in ('DuongNoi', 'KhungTen', 'TxtTenNha')]
CL['variables'] = [v for v in CL['variables'] if v['name'] not in ('TrangBanDo', 'DemNet', 'NetDut')]

# ---------- Instance ----------
COT = [242, 440, 638, 836, 1028]
HANG = [185, 331, 476, 622]


def tam_nha(n):
    """Tâm ngôi nhà số n (1..20): hàng chẵn đi trái sang phải, hàng lẻ đi phải sang trái."""
    h, k = divmod(n - 1, 5)
    return (COT[k] if h % 2 == 0 else COT[4 - k]), HANG[h]


# Đoạn đường thứ k nối nhà k tới nhà k + 1: (hình, tâm x, tâm y)
DUONG = ([('phai', x, y) for x, y in ((338, 211), (541, 205), (736, 201), (930, 202))] + [('xuong_phai', 1110, 267)]
         + [('trai', x, y) for x, y in ((930, 358), (737, 359), (541, 351), (345, 344))] + [('xuong_trai', 170, 401)]
         + [('phai', x, y) for x, y in ((338, 512), (541, 505), (736, 501), (930, 502))] + [('xuong_phai', 1107, 549)]
         + [('trai', x, y) for x, y in ((935, 659), (737, 659), (539, 651), (338, 643))])
assert len(DUONG) == 19
GIU = [i for i in CL['instances'] if i['name'] not in BO + ('Nha', 'TxtSoNha', 'SaoNha')]
for i in GIU:
    if i['name'] == 'NutVeMenu':
        i['x'], i['y'] = 20, 16
    if i['name'] == 'NutCaiDat':
        i['x'], i['y'] = 1196, 38
    if i['name'] == 'TxtTieuDe':
        i['y'] = 20
moi = []
for k, (t, x, y) in enumerate(DUONG, 1):
    w, h = (109, 43) if t in ('phai', 'trai') else (56, 135)
    moi.append(inst('DuongNoi', x - w / 2, y - h / 2, 1, w, h, anim=['phai', 'trai', 'xuong_phai', 'xuong_trai'].index(t), SoThuTu=k + 1))
for n in range(1, 21):
    cx, cy = tam_nha(n)
    le = n in (5, 10, 15)
    w, h = (101, 100) if le else (99, 98)
    moi.append(inst('Nha', cx - w / 2, cy - h / 2, 2, w, h, anim=1 if le else 0, SoThuTu=n))
    moi.append(inst('TxtSoNha', cx - 40, cy + 5 - 17, 4, 80, 34, SoThuTu=n))
    for t, (dx, dy, goc) in enumerate(((-27, -58, -12), (0, -63, 0), (27, -58, 12))):
        moi.append(inst('SaoNha', cx + dx - 14, cy + dy - 14, 3, 28, 28, goc=goc, SoThuTu=n, ThuTu=t))
moi += [inst('KhungTen', 0, 0, 20), inst('TxtTenNha', 0, 0, 21)]
CL['instances'] = GIU + moi

# ---------- Event ----------
EV = CL['events']
assert EV[3]['name'] == 'Khởi tạo' and EV[4]['name'] == 'Hiện trang' and EV[5]['name'] == 'Đường nét đứt' and EV[6]['name'] == 'Bấm'
SO = lambda a, op, b: C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
OV = lambda o, v, op, b: C('NumberObjectVariable', o, v, op, b)
nhom = lambda ten, evs: {'type': 'BuiltinCommonInstructions::Group', 'name': ten, 'source': '', 'creationTime': 0,
                         'color': {'r': 0, 'g': 0, 'b': 0}, 'events': evs}
khoi = EV[3]
k1 = khoi['events'][1]
assert ren(k1).startswith('SceneJustBegins()')
khoi['events'][0] = CM('BẢN ĐỒ LÀNG (bản đồ hình rắn theo hình mẫu của nhóm): 20 ngôi nhà xếp 4 hàng, đi 01→05, 06←10, 11→15, 16←20. '
                       'Mỗi ngôi nhà (Nha) là một màn, SoThuTu = số màn; nhà 05, 10, 15 dùng hình nhà lễ hội. Số nhà (TxtSoNha) nằm '
                       'trên biển nhà, 3 ngôi sao (SaoNha, ThuTu = 0..2) trên mái. Đoạn đường chấm sáng DuongNoi dẫn tới nhà SoThuTu. '
                       'Nhà, sao, đường đều đặt sẵn trong scene. ManMoiNhat = màn mới nhất được chơi.')
k1['actions'] = [a for a in k1['actions'] if 'TrangBanDo' not in ins(a)] + [A('Hide', 'KhungTen'), A('Hide', 'TxtTenNha')]
k1['events'] = [e for e in k1['events'] if 'TxtNutTrang' not in ren(e)]
assert len(k1['events']) == 1 and 'ForEach' in k1['events'][0]['type']
EV[4] = nhom('Hiện bản đồ', [
    CM('Nhà chưa mở (SoThuTu > màn mới nhất) tô tối, số nhà mờ, không hiện sao; đoạn đường dẫn tới nhà chưa mở thì mờ. '
       'Sao sáng = số sao đã lấy của màn đó. Nhà đang chơi tới nhấp nháy nhẹ, Đóm bay bên cạnh.'),
    E([], [A('Opacity', 'Nha', '=', '255'), A('ChangeColor', 'Nha', '"255;255;255"'), A('TextObject::Opacity', 'TxtSoNha', '=', '255'),
           A('Show', 'SaoNha'), A('SetAnimationName', 'SaoNha', '"tat"'), A('Opacity', 'DuongNoi', '=', '255')]),
    E([OV('Nha', 'SoThuTu', '>', 'ManMoiNhat')], [A('ChangeColor', 'Nha', '"85;85;115"')]),
    E([OV('TxtSoNha', 'SoThuTu', '>', 'ManMoiNhat')], [A('TextObject::Opacity', 'TxtSoNha', '=', '130')]),
    E([OV('SaoNha', 'SoThuTu', '>', 'ManMoiNhat')], [A('Hide', 'SaoNha')]),
    E([OV('DuongNoi', 'SoThuTu', '>', 'ManMoiNhat')], [A('Opacity', 'DuongNoi', '=', '70')]),
    MOI('SaoNha', [SO('SaoNha.ThuTu', '<', 'Sao["L" + ToString(SaoNha.SoThuTu)]')], [A('SetAnimationName', 'SaoNha', '"sang"')]),
    E([OV('Nha', 'SoThuTu', '=', 'ManMoiNhat')],
      [A('Opacity', 'Nha', '=', '190 + 65 * abs(sin(TimeFromStart() * 2.5))'),
       A('MettreXY', 'DomBay', '=', 'Nha.X() + Nha.Width() - 18', '=', 'Nha.Y() - 30 + 6 * sin(TimeFromStart() * 2.2)')]),
])
EV[5] = nhom('Tên nhà khi rê chuột', [
    CM('Rê chuột lên một ngôi nhà thì hiện "Màn N: tên nhà" (DuLieuLevel, tên lấy từ file PDF cốt truyện) trong khung xanh đậm '
       'ngay dưới nhà. Khung rộng theo chữ và không lọt ra ngoài màn hình.'),
    E([], [A('Hide', 'KhungTen'), A('Hide', 'TxtTenNha')]),
    E([C('IsCursorOnObject', 'Nha', '', 'yes', ''), C('NumberVariable', 'CDMo', '=', '0')],
      [A('TextObject::String', 'TxtTenNha', '=', '"Màn " + ToString(Nha.SoThuTu) + ": " + DuLieuLevel["L" + ToString(Nha.SoThuTu)].Ten'),
       A('Show', 'KhungTen'), A('Show', 'TxtTenNha'),
       A('PanelSpriteObject::Width', 'KhungTen', '=', 'TxtTenNha.Width() + 32'),
       A('MettreXY', 'KhungTen', '=', 'clamp(Nha.X() + Nha.Width() / 2 - KhungTen.Width() / 2, 8, 1272 - KhungTen.Width())',
         '=', 'Nha.Y() + Nha.Height() + 2'),
       A('MettreXY', 'TxtTenNha', '=', 'KhungTen.X() + 16', '=', 'KhungTen.Y() + (KhungTen.Height() - TxtTenNha.Height()) / 2')]),
])
B = EV[6]['events']
B[:] = [e for e in B if 'NutTrang' not in ren(e)]
for e in B:
    if 'conditions' in e:
        e['conditions'] = [c for c in e['conditions'] if 'Trang' not in ins(c)]
B[0]['comment'] = ('Bấm nhà đã mở (SoThuTu <= màn mới nhất) để chơi màn đó; nhà chưa mở thì kêu "sai" và nhắc thắng màn mới nhất. '
                   'Nút VỀ MENU (góc trái). Nút CÀI ĐẶT (góc phải) mở bảng chỉnh âm lượng; lúc bảng mở (CDMo = 1) thì các nút khác '
                   'không bấm được.')
s = json.dumps(CL['events'], ensure_ascii=False)
for bad in ('TrangBanDo', 'NetDut', 'DemNet', 'NutTrang', 'DuongDi', '.Trang'):
    assert bad not in s, bad

save(d)
print('xong: Bản đồ làng hình rắn')
