# Đợt 10 (phần 2): dựng lại scene Bản đồ làng (ChonLevel) và Sổ tay (SoTay) theo Canva slide 2.
#  - Bản đồ: 2 trang (nhà 01-15 / 16-20), ngôi nhà tách từ mockup của nhóm, nhà đã qua sáng rõ, chưa qua mờ (opacity),
#    số nhà, 3 sao dưới nhà, đường nét đứt kẻ bằng Shape painter (toạ độ tính sẵn ở đây, chép theo đường trong mockup).
#  - Sổ tay kiểu 2: 5 biểu tượng (điốt, pin, công tắc, dây, bóng đèn), mỗi trang = tên, hình thật + kí hiệu, mô tả, "Em đã học".
#    Nội dung lấy từ tools/noidung/man_moi.py (SO_TAY).
# Chạy sau gd10_man_choi.py (đóng GDevelop trước): python -I -X utf8 tools/gd10_bando_sotay.py
import json, uuid, copy, shutil, sys, math
sys.path.insert(0, 'tools/noidung')
from man_moi import SO_TAY

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
assert not any(v['name'] == 'SoTayTrang' for v in d['variables']), 'đã chạy rồi'
assert any(v['name'] == 'DungCu' for v in d['variables']), 'chạy gd10_man_choi.py trước'
shutil.copy(P, '_x/Dom.before-dot10b.json')

def C(t, *p, inv=False):
    r = {'type': {'value': t}, 'parameters': list(p)}
    if inv: r['type']['inverted'] = True
    return r
def A(t, *p): return {'type': {'value': t}, 'parameters': list(p)}
def EV(conds=(), acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(conds), 'actions': list(acts), 'events': list(sub)}
def FE(obj, conds=(), acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::ForEach', 'object': obj, 'conditions': list(conds), 'actions': list(acts), 'events': list(sub)}
def REP(expr, acts=(), sub=()): return {'type': 'BuiltinCommonInstructions::Repeat', 'repeatExpression': expr, 'conditions': [], 'actions': list(acts), 'events': list(sub)}
def NHOM(ten, sub): return {'type': 'BuiltinCommonInstructions::Group', 'name': ten, 'source': '', 'creationTime': 0, 'colorR': 74, 'colorG': 176, 'colorB': 228, 'parameters': [], 'events': list(sub)}
def GHI(text): return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'r': 255, 'g': 230, 'b': 196}, 'textR': 0, 'textG': 0, 'textB': 0, 'comment': text, 'comment2': ''}
def q(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def CN(a, op, b): return C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
def bien(ten, gt):
    if isinstance(gt, dict): return {'name': ten, 'type': 'structure', 'children': [bien(k, v) for k, v in gt.items()]}
    if isinstance(gt, list): return {'name': ten, 'type': 'array', 'children': [bien('', v) for v in gt]}
    if isinstance(gt, str): return {'name': ten, 'type': 'string', 'value': gt}
    return {'name': ten, 'type': 'number', 'value': gt}
def inst(ten, x, y, z, bd=(), w=None, h=None):
    r = {'angle': 0, 'customSize': w is not None, 'height': h or 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()), 'width': w or 0,
         'x': round(x), 'y': round(y), 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': [bien(k, v) for k, v in bd]}
    return r

R = d['resources']['resources']
def tn(f):
    if not any(r['name'] == f for r in R):
        R.append({'alwaysLoaded': False, 'file': f, 'kind': 'image', 'metadata': '', 'name': f, 'smoothed': True, 'userAdded': True})
    return f
def anim(ten, f):
    return {'name': ten, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [
        {'hasCustomCollisionMask': False, 'image': tn(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
         'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]}

L1 = next(l for l in d['layouts'] if l['name'] == 'Level1')
MAU_SPRITE = next(o for o in L1['objects'] if o['name'] == 'Dom')
MAU_GRIAN = next(o for o in L1['objects'] if o['name'] == 'TxtKhay')
MAU_LEXEND = next(o for o in L1['objects'] if o['name'] == 'TxtThoai')
def sprite(ten, anims, bien_ten=()):
    o = copy.deepcopy(MAU_SPRITE); o['name'] = ten; o['behaviors'] = []; o['effects'] = []
    o['variables'] = [bien(b, 0) for b in bien_ten]; o['animations'] = [anim(a, f) for a, f in anims]; return o
def chu(ten, mau_goc, co, rgb, canh='left', bong=False, bien_ten=()):
    o = copy.deepcopy(mau_goc); o['name'] = ten; o['variables'] = [bien(b, 0) for b in bien_ten]; o['behaviors'] = []; o['effects'] = []
    o['string'] = o['content']['text'] = ' '; o['characterSize'] = o['content']['characterSize'] = co
    o['color'] = {'r': rgb[0], 'g': rgb[1], 'b': rgb[2]}; o['content']['color'] = '%d;%d;%d' % rgb
    o['textAlignment'] = o['content']['textAlignment'] = canh
    o['content']['isShadowEnabled'] = bong; o['content']['shadowDistance'] = 3; o['content']['shadowOpacity'] = 190; o['content']['shadowBlurRadius'] = 6
    o['content']['isOutlineEnabled'] = False
    return o
VE = {'name': 'DuongDi', 'type': 'PrimitiveDrawing::Drawer', 'variables': [], 'effects': [], 'behaviors': [], 'fillOpacity': 255, 'outlineSize': 7,
      'outlineOpacity': 255, 'absoluteCoordinates': True, 'clearBetweenFrames': True, 'antialiasing': 'high',
      'fillColor': '255;255;255', 'outlineColor': '255;255;255'}
NHAC = [GHI('Nhạc nền của nhóm: phát lặp trên kênh nhạc 1, âm lượng 35, chỉ bắt đầu khi kênh 1 chưa có nhạc (đổi scene nhạc vẫn chạy tiếp). Dòng thứ hai giữ âm lượng 35 khi trình duyệt mở khoá âm thanh.'),
        EV([C('MusicPlaying', '', '1', inv=True)], [A('PlayMusicOnChannel', '', 'assets/amthanh/nhac_nen.mp3', '1', 'yes', '35', '1')]),
        EV([C('MusicPlaying', '', '1')], [A('SetMusicChannelVolume', '', '1', '=', '35')])]

def dung_lai(ten, objects, instances, variables, events, nhom=()):
    L = next(l for l in d['layouts'] if l['name'] == ten)
    nen = next(o for o in L['objects'] if o['name'] == 'Background')
    nen_i = next(i for i in L['instances'] if i['name'] == 'Background'); nen_i['zOrder'] = -10
    L['objects'] = [nen] + objects
    L['instances'] = [nen_i] + instances
    L['variables'] = variables
    L['events'] = events
    L['objectsGroups'] = [{'name': g, 'objects': [{'name': x} for x in ds]} for g, ds in nhom]
    L['objectsFolderStructure'] = {'folderName': '__ROOT', 'children': [{'objectName': o['name']} for o in L['objects']]}


# ================= BẢN ĐỒ LÀNG =================
# Tâm các ngôi nhà, đo từ mockup Canva (khung 1280×720). Trang 1: nhà 1-15, trang 2: nhà 16-20.
NHA = {1: (245, 205), 2: (441, 217), 3: (628, 201), 4: (832, 205), 5: (1024, 187), 6: (1011, 354), 7: (823, 378), 8: (616, 355),
       9: (417, 378), 10: (235, 355), 11: (270, 546), 12: (453, 565), 13: (652, 537), 14: (861, 565), 15: (1046, 537),
       16: (238, 231), 17: (613, 211), 18: (970, 238), 19: (774, 449), 20: (439, 436)}
CO_NHA = {1: (92, 86), 2: (110, 113)}
def trang(n): return 1 if n <= 15 else 2
# Đường đi: điểm (x, y, nhà) — nhà = số nhà tại điểm đó, 0 = điểm uốn. Nét đứt giữa hai nhà sáng khi nhà phía sau đã qua.
DUONG = {1: [(245, 222, 1), (441, 236, 2), (628, 220, 3), (832, 224, 4), (1024, 206, 5), (1140, 245, 0), (1125, 325, 0), (1011, 370, 6), (823, 392, 7),
             (616, 370, 8), (417, 392, 9), (235, 370, 10), (122, 420, 0), (150, 505, 0), (270, 558, 11), (453, 576, 12), (652, 550, 13), (861, 576, 14),
             (1046, 550, 15), (1300, 515, 16)],
         2: [(-20, 330, 16), (238, 245, 16), (613, 226, 17), (970, 252, 18), (1085, 300, 0), (1040, 420, 0), (774, 462, 19), (439, 450, 20), (-20, 480, 21)]}

def catmull(ds, buoc=40):
    pts = [(x, y) for x, y, _ in ds]; tag = [t for _, _, t in ds]; out = []
    p = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(p) - 2):
        toi = next(t for t in tag[i:] if t)   # nhà kế tiếp trên đường đi
        for k in range(buoc):
            t = k / buoc; p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t +
                                     (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)) + (toi,))
    out.append(pts[-1] + (tag[-1],)); return out

NET = []
for tr, ds in DUONG.items():
    pts = catmull(ds); dai, dang_ve, dau = 0, True, pts[0]
    DASH, GAP = 22, 14
    for a, b in zip(pts, pts[1:]):
        seg = math.dist(a[:2], b[:2]); pos = 0
        while pos < seg:
            con = (DASH if dang_ve else GAP) - dai; buoc = min(con, seg - pos)
            pa = (a[0] + (b[0] - a[0]) * pos / seg, a[1] + (b[1] - a[1]) * pos / seg)
            pb = (a[0] + (b[0] - a[0]) * (pos + buoc) / seg, a[1] + (b[1] - a[1]) * (pos + buoc) / seg)
            if dang_ve:
                if dai == 0: dau = pa
                if dai + buoc >= DASH: NET.append({'x1': round(dau[0], 1), 'y1': round(dau[1], 1), 'x2': round(pb[0], 1), 'y2': round(pb[1], 1), 'toi': b[2], 'trang': tr})
            dai += buoc; pos += buoc
            if dai >= (DASH if dang_ve else GAP) - 1e-6: dai, dang_ve = 0, not dang_ve
print('nét đứt:', len(NET))

ob = [chu('TxtTieuDe', MAU_GRIAN, 46, (255, 255, 255), 'center', True),
      VE,
      sprite('Nha', [('nho', 'assets/bando_moi/nha_nho.png'), ('to', 'assets/bando_moi/nha_to.png')], ['SoThuTu', 'Trang']),
      chu('TxtSoNha', MAU_GRIAN, 24, (255, 255, 255), 'left', True, ['SoThuTu', 'Trang']),
      sprite('SaoNha', [('tat', 'assets/nut/d10_sao_tat.png'), ('sang', 'assets/nut/d10_sao_sang.png')], ['SoThuTu', 'Trang', 'ThuTu']),
      sprite('DomBay', [('dom', 'assets/dom.png')]),
      sprite('NutTrang', [('nut', 'assets/ui/Tab_sotay.png')], ['Huong']),
      chu('TxtNutTrang', MAU_GRIAN, 20, (255, 255, 255), 'center', False, ['Huong']),
      sprite('NutVeMenu', [('n', 'assets/nut/d10_nut_vemenu.png')]),
      sprite('NutHuongDan', [('n', 'assets/kyhieu/nut_huongdan.png')])]
ins = [inst('TxtTieuDe', 340, 18, 5, w=600, h=60), inst('DuongDi', 0, 0, -5)]
for n, (x, y) in NHA.items():
    tr = trang(n); w, h = CO_NHA[tr]
    ins.append(inst('Nha', x - w / 2, y - h / 2, 2, [('SoThuTu', n), ('Trang', tr)], w, h))
    ins.append(inst('TxtSoNha', x + w / 2 - 34, y - h / 2 - 30, 3, [('SoThuTu', n), ('Trang', tr)]))
    for k in range(3):
        ins.append(inst('SaoNha', x - 13 + (k - 1) * 33, y + h / 2 + 4, 3, [('SoThuTu', n), ('Trang', tr), ('ThuTu', k)]))
ins += [inst('DomBay', 60, 90, 6, w=110, h=99),
        inst('NutTrang', 1130, 662, 4, [('Huong', 1)], 130, 44), inst('TxtNutTrang', 1130, 672, 5, [('Huong', 1)], 130, 30),
        inst('NutTrang', 20, 662, 4, [('Huong', -1)], 130, 44), inst('TxtNutTrang', 20, 672, 5, [('Huong', -1)], 130, 30),
        inst('NutVeMenu', 1112, 16, 4), inst('NutHuongDan', 1128, 72, 4)]
bv = [bien('TrangBanDo', 1), bien('ManMoiNhat', 1), bien('DemNet', 0), bien('NetDut', NET)]
SO = 'Sao["L" + ToString(Nha.SoThuTu)]'
ev = NHAC + [
    NHOM('Khởi tạo', [
        GHI('BẢN ĐỒ LÀNG. Mỗi ngôi nhà (Nha) là một màn: SoThuTu = số màn, Trang = trang 1 (nhà 1-15) hoặc 2 (nhà 16-20, chưa có màn). '
            'Số nhà (TxtSoNha) và 3 ngôi sao (SaoNha, ThuTu = 0..2) đặt sẵn cạnh mỗi nhà. ManMoiNhat = màn mới nhất được chơi.'),
        EV([C('SceneJustBegins', '')], [A('Video::Play', 'Background'), A('SetNumberVariable', 'ManMoiNhat', '=', 'min(MoKhoa, 15)'),
                                       A('TextObject::String', 'TxtTieuDe', '=', q('Bản đồ làng')),
                                       A('SetNumberVariable', 'TrangBanDo', '=', '1')], [
            FE('TxtSoNha', [], [A('TextObject::String', 'TxtSoNha', '=', 'SubStr("0" + ToString(TxtSoNha.SoThuTu), StrLength(ToString(TxtSoNha.SoThuTu)) - 1, 2)')]),
            EV([C('NumberObjectVariable', 'TxtNutTrang', 'Huong', '=', '1')], [A('TextObject::String', 'TxtNutTrang', '=', q('Đi tiếp >'))]),
            EV([C('NumberObjectVariable', 'TxtNutTrang', 'Huong', '=', '-1')], [A('TextObject::String', 'TxtNutTrang', '=', q('< Quay lại'))]),
            EV([C('NumberObjectVariable', 'Nha', 'Trang', '=', '2')], [A('SetAnimationName', 'Nha', '"to"')])])]),
    NHOM('Hiện trang', [
        GHI('Chỉ hiện nhà, số, sao của trang đang xem. Nhà đã qua (có sao) sáng rõ; nhà đang chơi tới nhấp nháy nhẹ; nhà chưa mở thì mờ. '
            'Nút "Đi tiếp >" chỉ có ở trang 1, nút "< Quay lại" chỉ có ở trang 2.'),
        EV([], [A('Hide', 'Nha'), A('Hide', 'TxtSoNha'), A('Hide', 'SaoNha'), A('Hide', 'NutTrang'), A('Hide', 'TxtNutTrang')]),
        EV([C('NumberObjectVariable', 'Nha', 'Trang', '=', 'TrangBanDo')], [A('Show', 'Nha', ''), A('Opacity', 'Nha', '=', '105')]),
        EV([C('NumberObjectVariable', 'TxtSoNha', 'Trang', '=', 'TrangBanDo')], [A('Show', 'TxtSoNha', '')]),
        EV([C('NumberObjectVariable', 'SaoNha', 'Trang', '=', 'TrangBanDo')], [A('Show', 'SaoNha', ''), A('SetAnimationName', 'SaoNha', '"tat"')]),
        FE('Nha', [CN(SO, '>', '0')], [A('Opacity', 'Nha', '=', '255')]),
        EV([C('NumberObjectVariable', 'Nha', 'SoThuTu', '=', 'ManMoiNhat')], [A('Opacity', 'Nha', '=', '190 + 65 * abs(sin(TimeFromStart() * 2.5))')]),
        FE('SaoNha', [CN('SaoNha.ThuTu', '<', 'Sao["L" + ToString(SaoNha.SoThuTu)]')], [A('SetAnimationName', 'SaoNha', '"sang"')]),
        EV([C('NumberObjectVariable', 'NutTrang', 'Huong', '=', '3 - 2 * TrangBanDo')], [A('Show', 'NutTrang', '')]),
        EV([C('NumberObjectVariable', 'TxtNutTrang', 'Huong', '=', '3 - 2 * TrangBanDo')], [A('Show', 'TxtNutTrang', '')]),
        GHI('Đóm bay bên phải nhà của màn mới nhất (nếu nhà đó ở trang đang xem), nếu không thì bay ở góc trên bên trái.'),
        EV([], [A('MettreXY', 'DomBay', '=', '60', '=', '90 + 6 * sin(TimeFromStart() * 2.2)')]),
        EV([C('NumberObjectVariable', 'Nha', 'SoThuTu', '=', 'ManMoiNhat'), C('NumberObjectVariable', 'Nha', 'Trang', '=', 'TrangBanDo')],
           [A('MettreXY', 'DomBay', '=', 'min(Nha.X() + Nha.Width() - 6, 1168)', '=', 'Nha.Y() - 34 + 6 * sin(TimeFromStart() * 2.2)')])]),
    NHOM('Đường nét đứt', [
        GHI('Kẻ đường nét đứt (Shape painter DuongDi tự xoá mỗi khung hình nên kẻ lại mỗi khung hình). Mảng NetDut (tính sẵn bằng tools/gd10_bando_sotay.py, '
            'chép theo đường trong mockup) gồm các đoạn x1, y1 → x2, y2; "trang" = trang có đoạn đó; "toi" = nhà mà đoạn dẫn tới. '
            'Đoạn dẫn tới nhà trước màn mới nhất (toi < ManMoiNhat) thì trắng sáng, còn lại thì mờ.'),
        EV([], [A('SetNumberVariable', 'DemNet', '=', '0')], [
            REP('VariableChildCount(NetDut)', [], [
                EV([CN('NetDut[DemNet].trang', '=', 'TrangBanDo')], [
                    A('PrimitiveDrawing::OutlineColor', 'DuongDi', '"205;205;240"'), A('PrimitiveDrawing::OutlineOpacity', 'DuongDi', '=', '95')], [
                    EV([CN('NetDut[DemNet].toi', '<', 'ManMoiNhat')], [A('PrimitiveDrawing::OutlineColor', 'DuongDi', '"255;255;255"'),
                                                                     A('PrimitiveDrawing::OutlineOpacity', 'DuongDi', '=', '245')]),
                    EV([], [A('PrimitiveDrawing::LineV2', 'DuongDi', 'NetDut[DemNet].x1', 'NetDut[DemNet].y1', 'NetDut[DemNet].x2', 'NetDut[DemNet].y2', '7')])]),
                EV([], [A('SetNumberVariable', 'DemNet', '+', '1')])])])]),
    NHOM('Bấm', [
        GHI('Bấm nhà đã mở (SoThuTu <= màn mới nhất) để chơi màn đó; nhà chưa mở thì kêu "sai". Nút trang đổi trang; Về menu; Hướng dẫn mở lại màn hướng dẫn.'),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'Nha', '', 'yes', ''), C('NumberObjectVariable', 'Nha', 'Trang', '=', 'TrangBanDo'),
            C('NumberObjectVariable', 'Nha', 'SoThuTu', '<=', 'ManMoiNhat')],
           [A('SetNumberVariable', 'LevelHienTai', '=', 'Nha.SoThuTu'), A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '70', '1'),
            A('Scene', '', '"Level" + ToString(Nha.SoThuTu)', '')]),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'Nha', '', 'yes', ''), C('NumberObjectVariable', 'Nha', 'Trang', '=', 'TrangBanDo'),
            C('NumberObjectVariable', 'Nha', 'SoThuTu', '>', 'ManMoiNhat')], [A('PlaySound', '', 'assets/amthanh/sai.mp3', 'no', '60', '1')]),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutTrang', '', 'yes', ''), C('NumberObjectVariable', 'NutTrang', 'Huong', '=', '3 - 2 * TrangBanDo')],
           [A('SetNumberVariable', 'TrangBanDo', '=', 'clamp(TrangBanDo + NutTrang.Huong, 1, 2)'), 
            A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '70', '1')]),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutVeMenu', '', 'yes', '')], [A('Scene', '', '"Menu"', '')]),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutHuongDan', '', 'yes', '')], [A('Scene', '', '"HuongDan"', '')])])]
dung_lai('ChonLevel', ob, ins, bv, ev)


# ================= SỔ TAY =================
d['variables'].append(bien('SoTayTrang', [{'Ma': t['Ma'], 'Ten': t['Ten'], 'MoKhoa': t['MoKhoa'], 'KiHieu': t['KiHieu'], 'MoTa': t['MoTa'],
                                           'GhiChu': [{'Man': m, 'Cau': c} for m, c in t['GhiChu']]} for t in SO_TAY]))
MA = [t['Ma'] for t in SO_TAY]
ICON = {'diot': 'assets/o_tam/icon_diot.png', 'pin': 'assets/icon/pin.png', 'congtac': 'assets/icon/congtac.png', 'day': 'assets/icon/day_thang.png', 'den': 'assets/icon/den.png'}
def hinh(f): return f if f.startswith('assets/') else ('assets/o_tam/%s.png' % f if f.startswith('diot') else 'assets/manh/%s.png' % f)
ob = [chu('TxtTieuDe', MAU_GRIAN, 46, (255, 214, 90), 'left', True),
      sprite('NutVeMenu', [('n', 'assets/nut/d10_nut_vemenu.png')]),
      sprite('KhungSoTay', [('k', 'assets/ui/Khung_sotay.png')]),
      chu('TxtTenTrang', MAU_GRIAN, 32, (255, 255, 255), 'center', True),
      sprite('HinhThatST', [(t['Ma'], hinh(t['HinhThat'])) for t in SO_TAY]),
      sprite('HinhKiHieuST', [(t['Ma'], hinh(t['HinhKiHieu'])) for t in SO_TAY if t['HinhKiHieu']]),
      chu('TxtMoTa', MAU_LEXEND, 18, (240, 240, 250), 'left'),
      chu('TxtEmDaHoc', MAU_GRIAN, 24, (255, 214, 90), 'left'),
      chu('TxtGhiChu', MAU_LEXEND, 17, (240, 240, 250), 'left'),
      sprite('OBieuTuong', [('o', 'assets/ui/Vien_chon.png')], ['ViTri']),
      sprite('IconST', [(m, ICON[m]) for m in MA], ['ViTri']),
      sprite('KhoaST', [('k', 'assets/nut/d10_okhoa.png')], ['ViTri'])]
ins = [inst('TxtTieuDe', 140, 22, 5, w=700, h=60), inst('NutVeMenu', 1000, 30, 5), inst('KhungSoTay', 140, 102, -2, w=1000, h=455),
       inst('TxtTenTrang', 170, 122, 3, w=460, h=44), inst('HinhThatST', 230, 182, 3, w=120, h=120), inst('HinhKiHieuST', 450, 182, 3, w=120, h=120),
       inst('TxtMoTa', 180, 330, 3, w=440, h=200), inst('TxtEmDaHoc', 680, 126, 3, w=420, h=36), inst('TxtGhiChu', 680, 176, 3, w=430, h=360)]
for i, m in enumerate(MA):
    x = 640 - 2 * 104 + i * 104 - 43
    ins += [inst('OBieuTuong', x, 582, 3, [('ViTri', i)], 86, 86), inst('IconST', x + 11, 593, 4, [('ViTri', i)], 64, 64),
            inst('KhoaST', x + 32, 607, 5, [('ViTri', i)])]
bv = [bien('TrangST', -1), bien('Dem', 0), bien('ManMoTrang', 0), bien('GhiChu', ''), bien('DaMoKhoa', 0)]
MO = 'Sao["L" + ToString(SoTayTrang[%s].MoKhoa)]'
ev = NHAC + [
    NHOM('Khởi tạo', [
        GHI('SỔ TAY CỦA ĐÓM (kiểu 2 trong Canva). Nội dung 5 trang nằm ở biến toàn cục SoTayTrang (thứ tự = 5 biểu tượng ở hàng dưới): '
            'Ma, Ten, MoKhoa (thắng màn này thì mở trang), KiHieu (thắng màn này thì hiện kí hiệu), MoTa, GhiChu (mỗi câu kèm màn phải thắng). '
            'Vào sổ tay thì mở trang được mở gần nhất. Sửa chữ: tools/noidung/man_moi.py (SO_TAY).'),
        EV([C('SceneJustBegins', '')], [A('Video::Play', 'Background'), A('TextObject::String', 'TxtTieuDe', '=', q('Sổ tay của Đóm')),
                                       A('TextObject::String', 'TxtEmDaHoc', '=', q('Em đã học')),
                                       A('SetNumberVariable', 'Dem', '=', '0'), A('SetNumberVariable', 'ManMoTrang', '=', '0')], [
            REP('VariableChildCount(SoTayTrang)', [], [
                EV([CN(MO % 'Dem', '>', '0'), CN('SoTayTrang[Dem].MoKhoa', '>=', 'ManMoTrang')],
                   [A('SetNumberVariable', 'TrangST', '=', 'Dem'), A('SetNumberVariable', 'ManMoTrang', '=', 'SoTayTrang[Dem].MoKhoa')]),
                EV([], [A('SetNumberVariable', 'Dem', '+', '1')])])])]),
    NHOM('Hàng biểu tượng', [
        GHI('Ô biểu tượng: trang chưa mở thì mờ và có ổ khóa; trang đang xem viền vàng sáng, các ô còn lại viền tối hơn.'),
        FE('OBieuTuong', [], [A('ChangeColor', 'OBieuTuong', '"120;120;150"'), A('Opacity', 'OBieuTuong', '=', '255')], [
            EV([CN(MO % 'OBieuTuong.ViTri', '<=', '0')], [A('Opacity', 'OBieuTuong', '=', '110')]),
            EV([C('NumberObjectVariable', 'OBieuTuong', 'ViTri', '=', 'TrangST')], [A('ChangeColor', 'OBieuTuong', '"255;255;255"')])]),
        FE('IconST', [], [A('SetAnimationName', 'IconST', 'SoTayTrang[IconST.ViTri].Ma'), A('Opacity', 'IconST', '=', '255')], [
            EV([CN(MO % 'IconST.ViTri', '<=', '0')], [A('Opacity', 'IconST', '=', '60')])]),
        FE('KhoaST', [], [A('Hide', 'KhoaST')], [EV([CN(MO % 'KhoaST.ViTri', '<=', '0')], [A('Show', 'KhoaST', '')])])]),
    NHOM('Nội dung trang', [
        GHI('Trang đang xem (TrangST): tên, hình thật, kí hiệu (chỉ khi đã thắng màn mở kí hiệu), mô tả, và "Em đã học" ghép các câu GhiChu '
            'của những màn đã thắng. Chưa mở trang nào (TrangST = -1) thì chỉ hiện lời nhắc.'),
        EV([CN('TrangST', '<', '0')], [A('TextObject::String', 'TxtTenTrang', '=', q('Sổ tay còn trống')),
                                      A('TextObject::String', 'TxtMoTa', '=', q('Thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé.')),
                                      A('Hide', 'HinhThatST'), A('Hide', 'HinhKiHieuST'), A('Hide', 'TxtEmDaHoc'), A('TextObject::String', 'TxtGhiChu', '=', '" "')]),
        EV([CN('TrangST', '>=', '0')], [A('TextObject::String', 'TxtTenTrang', '=', 'SoTayTrang[TrangST].Ten'),
                                       A('TextObject::String', 'TxtMoTa', '=', 'SoTayTrang[TrangST].MoTa'),
                                       A('Show', 'HinhThatST', ''), A('SetAnimationName', 'HinhThatST', 'SoTayTrang[TrangST].Ma'), A('Hide', 'HinhKiHieuST'),
                                       A('SetStringVariable', 'GhiChu', '=', '""'), A('SetNumberVariable', 'Dem', '=', '0')], [
            EV([CN('SoTayTrang[TrangST].KiHieu', '>', '0'), CN('Sao["L" + ToString(SoTayTrang[TrangST].KiHieu)]', '>', '0')],
               [A('Show', 'HinhKiHieuST', ''), A('SetAnimationName', 'HinhKiHieuST', 'SoTayTrang[TrangST].Ma')]),
            REP('VariableChildCount(SoTayTrang[TrangST].GhiChu)', [], [
                EV([CN('Sao["L" + ToString(SoTayTrang[TrangST].GhiChu[Dem].Man)]', '>', '0')],
                   [A('SetStringVariable', 'GhiChu', '=', 'GhiChu + "• " + SoTayTrang[TrangST].GhiChu[Dem].Cau + NewLine() + NewLine()')]),
                EV([], [A('SetNumberVariable', 'Dem', '+', '1')])]),
            EV([], [A('TextObject::String', 'TxtGhiChu', '=', 'GhiChu')])])]),
    NHOM('Bấm', [
        GHI('Bấm một biểu tượng đã mở để xem trang đó; bấm Về menu để quay lại.'),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'OBieuTuong', '', 'yes', ''), CN(MO % 'OBieuTuong.ViTri', '>', '0')],
           [A('SetNumberVariable', 'TrangST', '=', 'OBieuTuong.ViTri'), A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', '70', '1')]),
        EV([C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutVeMenu', '', 'yes', '')], [A('Scene', '', '"Menu"', '')])])]
dung_lai('SoTay', ob, ins, bv, ev)

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 10 phần 2')
