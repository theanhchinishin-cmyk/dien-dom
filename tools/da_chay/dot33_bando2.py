# Đợt 33 (8): Đóm trên Bản đồ làng (người dùng chọn 17/12). Đóng GDevelop trước khi chạy:
#   python -I -X utf8 tools/da_chay/dot33_bando2.py
# - Đóm đứng trên đường chấm sáng, sát cửa nhà của màn mới nhất (phía đường đi tới): hàng 01-05 và 11-15 đứng bên trái nhà,
#   hàng 06-10 và 16-20 đứng bên phải nhà và lật ngang (quay mặt sang trái) cho thấy đang đi theo đường nào.
#   Chỗ đứng của từng nhà ghi sẵn trong biến DungX, DungY của mỗi ngôi nhà (Nha).
# - Nhà chỉ sáng khi đã thắng. Nhà chơi được mà chưa thắng: tối nhẹ (sáng hơn nhà còn khoá), có 3 sao xám; nhà mới nhất nhấp nháy.
# - Vừa mở được nhà mới (biến toàn cục DomDungONha nhớ nhà Đóm đứng lần trước): Đóm đứng ở cửa bên kia của nhà vừa thắng
#   (phía đường đi tiếp), nhà đó sáng dần lên (0,5 giây), rồi Đóm bay theo đường tới nhà mới: đi ngang 0,8 giây,
#   đổi hàng thì bay xuống thêm 0,5 giây.
import shutil, sys, uuid
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
CL = scene(d, 'ChonLevel')
assert not any(v['name'] == 'DomDungONha' for v in d['variables']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-bando2.json')

so = lambda n: {'name': n, 'type': 'number', 'value': 0}
d['variables'].append(so('DomDungONha'))
CL['variables'] += [so('DomX'), so('DomY'), so('BayTu'), so('SangDan')]
nha = next(o for o in CL['objects'] if o['name'] == 'Nha')
nha['variables'] += [so('DungX'), so('DungY')]

# Chỗ Đóm đứng ở từng nhà (Đóm rộng 84, cao 76): sát mép nhà phía đường đi tới, chân Đóm thấp hơn chân nhà 6 px.
DW, DH = 84, 76
for i in CL['instances']:
    if i['name'] == 'DomBay':
        i['width'], i['height'], i['zOrder'] = DW, DH, 6
    if i['name'] == 'Nha':
        n = next(v['value'] for v in i['initialVariables'] if v['name'] == 'SoThuTu')
        hang = (n - 1) // 5
        x = i['x'] - DW + 12 if hang % 2 == 0 else i['x'] + i['width'] - 12
        y = i['y'] + i['height'] + 6 - DH
        i['initialVariables'] += [{'name': 'DungX', 'type': 'number', 'value': round(x, 1)},
                                  {'name': 'DungY', 'type': 'number', 'value': round(y, 1)}]

SO = lambda a, op, b: C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
OV = lambda o, v, op, b: C('NumberObjectVariable', o, v, op, b)
NV = lambda v, op, b: C('NumberVariable', v, op, b)
DAT = lambda v, op, b: A('SetNumberVariable', v, op, b)
TWEEN = lambda ten, bien, dich, giay: A('Tween::TweenSceneVariableNumber3', '', '"%s"' % ten, bien, dich, '"easeInOutSine"', giay)
nhom = lambda ten, evs: {'type': 'BuiltinCommonInstructions::Group', 'name': ten, 'source': '', 'creationTime': 0,
                         'color': {'r': 0, 'g': 0, 'b': 0}, 'events': evs}
EV = CL['events']
assert [e.get('name') for e in EV[3:7]] == ['Khởi tạo', 'Hiện bản đồ', 'Tên nhà khi rê chuột', 'Bấm']

# ---------- Khởi tạo ----------
k = EV[3]['events']
k[0]['comment'] += (' Đóm (DomBay) đứng ở chỗ DungX, DungY của nhà mới nhất (biến DomX, DomY). DomDungONha (toàn cục) nhớ nhà Đóm đứng '
                    'lần trước: nếu nhỏ hơn màn mới nhất (vừa thắng màn mới) thì BayTu = nhà vừa thắng, Đóm đứng ở cửa bên kia của nhà đó '
                    '(đối xứng với chỗ DungX qua giữa nhà, tức phía đường đi tiếp), nhà đó sáng dần (SangDan 0 → 1) '
                    'rồi Đóm bay sang nhà mới (nhóm "Đóm trên bản đồ").')
assert ren(k[1]).startswith('SceneJustBegins()')
k[1]['events'] += [
    E([NV('DomDungONha', '>=', '1'), NV('DomDungONha', '<', 'ManMoiNhat')],
      [DAT('BayTu', '=', 'ManMoiNhat - 1'), A('ResetTimer', '', '"bay"'), TWEEN('sang', 'SangDan', '1', '0.5')]),
    E([NV('BayTu', '=', '0'), OV('Nha', 'SoThuTu', '=', 'ManMoiNhat')], [DAT('DomX', '=', 'Nha.DungX'), DAT('DomY', '=', 'Nha.DungY')]),
    E([NV('BayTu', '>', '0'), OV('Nha', 'SoThuTu', '=', 'BayTu')],
      [DAT('DomX', '=', '2 * Nha.X() + Nha.Width() - Nha.DungX - DomBay.Width()'), DAT('DomY', '=', 'Nha.DungY')]),
    E([NV('BayTu', '>', '0'), SO('mod(floor((BayTu - 1) / 5), 2)', '=', '1')], [A('FlipX', 'DomBay', 'yes')]),
    E([], [DAT('DomDungONha', '=', 'ManMoiNhat')]),
]

# ---------- Hiện bản đồ ----------
h = EV[4]['events']
assert ren(h[7]).startswith('NumberObjectVariable(Nha, SoThuTu, =, ManMoiNhat)') and 'DomBay' in ren(h[7])
h[0]['comment'] = ('Nhà chỉ sáng khi đã thắng (có sao). Nhà chơi được mà chưa thắng thì tối nhẹ, có 3 sao xám; nhà của màn mới nhất '
                   'nhấp nháy. Nhà chưa mở (SoThuTu > màn mới nhất) tối hẳn, số nhà mờ, không hiện sao; đoạn đường dẫn tới nhà chưa mở '
                   'thì mờ. Sao sáng = số sao đã lấy của màn đó. Lúc Đóm sắp bay sang nhà mới, nhà vừa thắng (BayTu) sáng dần theo SangDan.')
h[2:2] = [MOI('Nha', [SO('Sao["L" + ToString(Nha.SoThuTu)]', '=', '0'), OV('Nha', 'SoThuTu', '<=', 'ManMoiNhat')],
              [A('ChangeColor', 'Nha', '"150;150;185"')])]
h[8] = E([OV('Nha', 'SoThuTu', '=', 'ManMoiNhat'), SO('Sao["L" + ToString(ManMoiNhat)]', '=', '0')],
         [A('Opacity', 'Nha', '=', '190 + 65 * abs(sin(TimeFromStart() * 2.5))')])
h.append(E([NV('BayTu', '>', '0'), OV('Nha', 'SoThuTu', '=', 'BayTu')],
           [A('ChangeColor', 'Nha', 'ToString(round(150 + 105 * SangDan)) + ";" + ToString(round(150 + 105 * SangDan)) + ";" '
                                    '+ ToString(round(185 + 70 * SangDan))')]))

# ---------- Đóm trên bản đồ ----------
HANG_LE = 'mod(floor((ManMoiNhat - 1) / 5), 2)'
EV[5:5] = [nhom('Đóm trên bản đồ', [
    CM('Đóm bay sang nhà mới (BayTu > 0, hẹn giờ "bay" đặt lúc vào bản đồ): Đóm đứng ở cửa bên kia nhà vừa thắng (quay mặt theo hàng của nhà đó), chờ nhà đó sáng lên (0,5 giây), bay ngang tới '
       'đúng cột của nhà mới (0,8 giây, quay mặt theo hướng bay), rồi bay xuống hàng của nhà mới (0,5 giây; cùng hàng thì đứng yên), '
       'xong thì BayTu = 0. Lúc đứng yên: hàng 06-10 và 16-20 (hàng thứ 2, thứ 4) thì Đóm lật ngang, quay mặt sang trái theo hướng đường đi.'),
    E([NV('BayTu', '>', '0'), C('CompareTimer', '', '"bay"', '>', '0.5'), C('BuiltinCommonInstructions::Once')], [], [
        E([OV('Nha', 'SoThuTu', '=', 'ManMoiNhat')], [TWEEN('domx', 'DomX', 'Nha.DungX', '0.8')], [
            E([SO('Nha.DungX', '<', 'DomX')], [A('FlipX', 'DomBay', 'yes')]),
            E([SO('Nha.DungX', '>=', 'DomX')], [A('FlipX', 'DomBay', 'no')])])]),
    E([NV('BayTu', '>', '0'), C('CompareTimer', '', '"bay"', '>', '1.35'), C('BuiltinCommonInstructions::Once')], [], [
        E([OV('Nha', 'SoThuTu', '=', 'ManMoiNhat')], [TWEEN('domy', 'DomY', 'Nha.DungY', '0.5')])]),
    E([NV('BayTu', '>', '0'), C('CompareTimer', '', '"bay"', '>', '1.9')], [DAT('BayTu', '=', '0')]),
    E([NV('BayTu', '=', '0'), SO(HANG_LE, '=', '1')], [A('FlipX', 'DomBay', 'yes')]),
    E([NV('BayTu', '=', '0'), SO(HANG_LE, '=', '0')], [A('FlipX', 'DomBay', 'no')]),
    E([], [A('MettreXY', 'DomBay', '=', 'DomX', '=', 'DomY + 4 * sin(TimeFromStart() * 2.2)')]),
])]

# ---------- BẢNG BIẾN trong game (biến toàn cục) ----------
BB = next(x for x in d['externalEvents'] if x['name'] == 'Sự kiện chung các màn')['events']
assert BB[8]['comment'].startswith('BẢNG BIẾN – Biến toàn cục')
moc = '• SaiTichLuy:'
assert BB[8]['comment'].count(moc) == 1
BB[8]['comment'] = BB[8]['comment'].replace(moc, '• DomDungONha: nhà Đóm đứng trên Bản đồ làng lần trước (để biết vừa mở nhà mới thì cho Đóm bay sang)\n' + moc)

save(d)
print('xong: Đóm trên Bản đồ làng')
