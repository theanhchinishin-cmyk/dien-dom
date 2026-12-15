# Đợt 20: đưa đồ họa nhóm gửi 21/11 vào game (hình đã chuẩn bị bằng tools/gd20_anh.py) và làm theo góp ý của nhóm:
#  1. Ô cấm màu xám trơn (bỏ ổ khóa); màn 1 thêm ô xám ở giữa vòng mạch (dữ liệu: tools/excel_15_level.py, O_XAM_THEM).
#  2. Khung sơ đồ của nhóm (nền tím nhạt) và nút "SƠ ĐỒ" của nhóm thay chữ "Xem lại sơ đồ" (màn 13).
#  3. Đèn LED thật 4 hướng từ hình nhóm; kí hiệu điốt / LED vẽ lại theo hình tham khảo -> mở lại màn 14, 15 (ManCuoi = 15).
#  4. Đóm đổi nét mặt khi bấm Kiểm tra sai (buồn), chập mạch (hoảng), điốt / LED ngược hoặc sai sơ đồ (ngạc nhiên),
#     khi bấm Gợi ý (bình thường); 3 giây sau trở lại mặt cười như cũ.
#  5. Sổ tay theo bố cục nhóm: cuốn sổ gáy lò xo, trang trái là tên + hình minh họa + kí hiệu + mô tả, trang phải là "Em đã học".
# Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd20_do_hoa.py
import json, copy, shutil, sys, uuid
sys.path.insert(0, 'tools/noidung')
from man_moi import MAN

P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(r['name'] == 'assets/nhom_2111/so_tay.png' for r in d['resources']['resources']), 'đã chạy rồi'
if P == 'Đóm.json': shutil.copy(P, '_x/Dom.before-dot20.json')
CAC_MAN = ['Level%d' % i for i in range(1, 16)] + ['HuongDan']

def C(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def EV(c=(), a=(), s=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(c), 'actions': list(a), 'events': list(s)}
def GHI(t): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': t, 'comment2': ''}
def duyet(evs):
    for e in evs:
        yield e, evs; yield from duyet(e.get('events', []))
def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']
def lay(n): return next(l for l in d['layouts'] if l['name'] == n)
def bien(ten, gt): return {'name': ten, 'type': 'string' if isinstance(gt, str) else 'number', 'value': gt}
R = d['resources']['resources']
def tn(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def anim(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
        {'hasCustomCollisionMask': False, 'image': tn(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
         'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}
def dat_anim(o, ten, f):
    for a in o['animations']:
        if a['name'] == ten: a['directions'][0]['sprites'][0]['image'] = tn(f); return
    o['animations'].append(anim(ten, f))
def mau_chu(o, r, g, b, bong=False):
    o['color'] = {'r': r, 'g': g, 'b': b}; o['content']['color'] = '%d;%d;%d' % (r, g, b); o['content']['isShadowEnabled'] = bong

# ---------- 1-3. màn chơi ----------
next(v for v in d['variables'] if v['name'] == 'ManCuoi')['value'] = 15
DL = next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')
for c in DL['children']:
    n = int(c['name'][1:])
    hang = int(MAN[n]['Luoi'].split('×')[1]) if n in MAN else 0
    c['children'] = [x for x in c['children'] if x['name'] != 'SoDoHang'] + [bien('SoDoHang', hang)]
L1 = next(e for e in d['externalLayouts'] if e['name'] == 'L1')
L1['instances'].append({'angle': 0, 'customSize': False, 'height': 0, 'layer': '', 'name': 'LinhKien', 'persistentUuid': str(uuid.uuid4()), 'width': 0,
                        'x': 40 + 96 * 3, 'y': 60 + 96 * 2, 'zOrder': 5, 'numberProperties': [], 'stringProperties': [],
                        'initialVariables': [bien('Loai', 'o_khoa'), bien('Huong', 0), bien('CoDinh', 1), bien('CoSan', 1)]})

for L in (lay(n) for n in CAC_MAN):
    ob = {o['name']: o for o in L['objects']}
    dat_anim(ob['LinhKien'], 'o_khoa', 'assets/nhom_2111/o_cam.png')
    dat_anim(ob['NenSoDo'], ob['NenSoDo']['animations'][0]['name'], 'assets/nhom_2111/khung_sodo.png')
    mau_chu(ob['TxtSoDo'], 110, 20, 200); mau_chu(ob['TxtNhoe'], 110, 20, 200)
    # Nút xem lại sơ đồ: chữ -> sprite nút "SƠ ĐỒ" của nhóm (cùng tên object, event giữ nguyên)
    nut = copy.deepcopy(ob['NutSoTayBang']); nut['name'] = 'NutXemLai'; nut['animations'] = [anim('n', 'assets/nhom_2111/nut_sodo.png')]
    L['objects'][L['objects'].index(ob['NutXemLai'])] = nut
    # Nét mặt Đóm
    for ten in ('buon', 'hoang', 'ngac', 'binhthuong'):
        dat_anim(ob['Dom'], ten, 'assets/nhom_2111/dom_%s_485.png' % ten)

SD = ext('Sơ đồ')
for e, _ in duyet(SD):
    for a in e.get('actions', []):
        p = a['parameters']
        if a['type']['value'] == 'ChangeScaleWidth' and p[0] == 'NenSoDo': p[2] = '190 / 450'
        if a['type']['value'] == 'ChangeScaleHeight' and p[0] == 'NenSoDo': p[2] = '(64 + 34 * DuLieuLevel[MaMan].SoDoHang) / 450'
        if a['type']['value'] == 'Create' and p[1] == 'NutXemLai': p[2] = '642'
        if a['type']['value'] == 'SetY' and p[0] == 'NutXemLai': p[2] = 'NenSoDo.Y() + NenSoDo.Height() + 6'
    if a := next((a for a in e.get('actions', []) if a['type']['value'] == 'SetY' and a['parameters'][0] == 'NutXemLai'), None):
        e['actions'].insert(e['actions'].index(a), A('ChangeScale', 'NutXemLai', '=', '0.37'))
    if 'comment' in e and e['comment'].startswith('SƠ ĐỒ KÍ HIỆU'):
        e['comment'] += ' Khung nền và nút "SƠ ĐỒ" (xem lại) là hình của nhóm (assets/nhom_2111/khung_sodo.png, nut_sodo.png).'

# 4. Nét mặt Đóm
TB = ext('Đóm thông báo')
kq, ds = next((e, ds) for e, ds in duyet(TB) if any(c['parameters'][:3] == ['KetQua', '!=', '"OK"'] for c in e.get('conditions', []))
              and any(a['parameters'][:1] == ['MauDuoi'] for a in e.get('actions', [])))
kq['actions'] += [A('SetAnimationName', 'Dom', '"buon"'), A('ResetTimer', '', '"matdom"')]
kq.setdefault('events', []).extend([EV([C('StringVariable', 'KetQua', '=', '"E3"')], [A('SetAnimationName', 'Dom', '"hoang"')]),
                 EV([{'type': {'value': 'BuiltinCommonInstructions::Or'}, 'parameters': [], 'subInstructions': [
                     C('StringVariable', 'KetQua', '=', '"%s"' % m) for m in ('DIOT_NGUOC', 'E4', 'SAI_SO_DO')]}], [A('SetAnimationName', 'Dom', '"ngac"')])])
ds.insert(ds.index(kq), GHI('Nét mặt Đóm (hình nhóm 21/11): bấm Kiểm tra sai thì buồn, chập mạch thì hoảng, điốt / LED ngược hoặc sai sơ đồ thì ngạc nhiên; '
                            '3 giây sau trở lại mặt cười (xem khối "Chuyển động giao diện").'))
NB = ext('Nút bấm')
g1 = next(e for e, _ in duyet(NB) if any('DuLieuLevel[MaMan].GoiY1' in a['parameters'][2] for a in e.get('actions', []) if len(a['parameters']) > 2 and a['parameters'][0] == 'TxtThoai'))
g1['actions'] += [A('SetAnimationName', 'Dom', '"binhthuong"'), A('ResetTimer', '', '"matdom"')]
CD = ext('Chuyển động giao diện')
CD[0]['events'] += [GHI('Đóm trở lại mặt cười 3 giây sau khi đổi nét mặt (bấm Kiểm tra sai, bấm Gợi ý).'),
                    EV([C('CompareTimer', '', '"matdom"', '>', '3')], [A('SetAnimationName', 'Dom', '"dom"'), A('RemoveTimer', '', '"matdom"')])]

# ---------- 5. Sổ tay ----------
ST = lay('SoTay'); ob = {o['name']: o for o in ST['objects']}
dat_anim(ob['KhungSoTay'], ob['KhungSoTay']['animations'][0]['name'], 'assets/nhom_2111/so_tay.png')
NAU = (92, 42, 28)
for ten in ('TxtTenTrang', 'TxtMoTa', 'TxtEmDaHoc', 'TxtGhiChu'): mau_chu(ob[ten], *NAU)
ob['TxtEmDaHoc']['content']['textAlignment'] = ob['TxtEmDaHoc']['textAlignment'] = 'left'
def cap(ten, chu):
    t = copy.deepcopy(ob['TxtEmDaHoc']); t['name'] = ten; t['variables'] = []
    t['string'] = t['content']['text'] = chu; t['characterSize'] = t['content']['characterSize'] = 16
    t['textAlignment'] = t['content']['textAlignment'] = 'center'; mau_chu(t, *NAU); return t
ST['objects'] += [cap('TxtCapThat', 'HÌNH MINH HỌA'), cap('TxtCapKH', 'KÝ HIỆU')]
ST['objectsFolderStructure']['children'] += [{'objectName': 'TxtCapThat'}, {'objectName': 'TxtCapKH'}]
VT = {'KhungSoTay': (118, 112, 1045, 443), 'TxtTenTrang': (150, 132, 452, 48), 'HinhThatST': (195, 190, 120, 120), 'HinhKiHieuST': (405, 190, 120, 120),
      'TxtMoTa': (152, 372, 452, 170), 'TxtEmDaHoc': (690, 140, 440, 36), 'TxtGhiChu': (690, 186, 440, 360), 'TxtTieuDe': (150, 30, 700, 60),
      'TxtCapThat': (155, 318, 200, 24), 'TxtCapKH': (365, 318, 200, 24)}
co = {i['name'] for i in ST['instances']}
for ten in ('TxtCapThat', 'TxtCapKH'):
    ST['instances'].append({'angle': 0, 'customSize': True, 'height': 24, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'width': 200,
                            'x': 0, 'y': 0, 'zOrder': 3, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []})
for i in ST['instances']:
    if i['name'] in VT:
        i['x'], i['y'], i['width'], i['height'] = VT[i['name']]; i['customSize'] = True
    if i['name'] in ('OBieuTuong', 'IconST', 'KhoaST'): i['y'] += 16
SE = ST['events']
for e, _ in duyet(SE):
    for a in e.get('actions', []):
        if a['type']['value'] == 'MettreX' and a['parameters'][0] == 'HinhThatST':
            a['parameters'][2] = {'340': '300', '230': '195'}[a['parameters'][2]]
    acts = [a['type']['value'] + str(a['parameters'][:1]) for a in e.get('actions', [])]
    if "Hide['HinhThatST']" in acts:                                         # trang trống
        e['actions'] += [A('Hide', 'TxtCapThat'), A('Hide', 'TxtCapKH')]
    if "Show['HinhThatST']" in acts:                                         # trang có nội dung: chú thích dưới hình thật
        e['actions'] += [A('Show', 'TxtCapThat', ''), A('Hide', 'TxtCapKH')]
    if "Show['HinhKiHieuST']" in acts:
        e['actions'] += [A('Show', 'TxtCapKH', '')]
SE.append(EV([], [A('MettreX', 'TxtCapThat', '=', 'HinhThatST.X() - 40'), A('MettreX', 'TxtCapKH', '=', 'HinhKiHieuST.X() - 40')]))
SE.insert(len(SE) - 1, GHI('Sổ tay theo bố cục nhóm (21/11): cuốn sổ gáy lò xo; trang trái tên, hình minh họa và kí hiệu (chữ chú thích đi theo hình), mô tả; '
                           'trang phải "Em đã học".'))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 20')
