# Đợt 33 (3): cảnh truyện theo file PDF cốt truyện của nhóm (đóng GDevelop trước khi chạy):
#   python -I -X utf8 tools/da_chay/dot33_truyen.py   rồi   python -I -X utf8 tools/ap_loi_thoai.py   (ghi lời vào biến Truyen)
# 1. Scene mới CotTruyen: chiếu đoạn mở đầu và đoạn sau màn 5, 10, 15, 20 (khung thoại, dáng Đóm / Chập, chữ hiện dần,
#    bấm chuột sang khung sau, nút BỎ QUA). Hình nhóm chưa có (cảnh nền, ông Vôn) thì hiện khung chờ ghi "Chờ hình: ...".
#    Hết đoạn sau màn 20 thì hiện màn hình cuối game (tổng số sao, nút về chọn màn).
# 2. Menu: lần đầu bấm CHƠI thì chiếu đoạn mở đầu (biến toàn cục DaXemTruyen, lưu trong máy); thêm nút XEM TRUYỆN.
import copy, json, shutil, sys, uuid
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
assert not any(l['name'] == 'CotTruyen' for l in d['layouts']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-truyen.json')
L = {l['name']: l for l in d['layouts']}
O1 = {o['name']: o for o in L['Level1']['objects']}
OM = {o['name']: o for o in L['Menu']['objects']}


def anh(file):
    if not any(r['name'] == file for r in d['resources']['resources']):
        d['resources']['resources'].append({'alwaysLoaded': False, 'file': file, 'kind': 'image', 'metadata': '', 'name': file,
                                            'smoothed': True, 'userAdded': True})
    return file


def sprite(ten, hinh, bien_=()):
    return {'adaptCollisionMaskAutomatically': False, 'assetStoreId': '', 'name': ten, 'type': 'Sprite', 'updateIfNotVisible': False,
            'variables': [{'name': n, 'type': 'number', 'value': 0} for n in bien_], 'effects': [], 'behaviors': [],
            'animations': [{'name': ta, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [{
                'hasCustomCollisionMask': False, 'image': anh(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
                'centerPoint': {'automatic': True, 'name': 'centre', 'x': 0, 'y': 0}, 'customCollisionMask': []}]}]} for ta, f in hinh]}


def panel(ten, hinh, rong, cao, le):
    return {'assetStoreId': '', 'name': ten, 'type': 'PanelSpriteObject::PanelSprite', 'variables': [], 'effects': [], 'behaviors': [],
            'texture': anh(hinh), 'width': rong, 'height': cao, 'leftMargin': le, 'topMargin': le, 'rightMargin': le, 'bottomMargin': le,
            'tiled': False}


def chu(ten, co, mau, canh='left', font='Lexend.ttf', nghieng=False, dam=False, bong=True):
    o = copy.deepcopy(O1['TxtThoai'])
    o['name'], o['variables'] = ten, []
    c = o['content']
    o['font'] = c['font'] = font
    o['characterSize'] = c['characterSize'] = co
    o['textAlignment'] = c['textAlignment'] = canh
    o['italic'] = c['italic'] = nghieng
    o['bold'] = c['bold'] = dam
    c['isShadowEnabled'] = bong
    r, g, b = mau
    o['color'] = {'r': r, 'g': g, 'b': b}
    c['color'] = '%d;%d;%d' % mau
    return o


def inst(ten, x, y, z, w=None, h=None):
    return {'angle': 0, 'customSize': w is not None, 'height': h or 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()),
            'width': w or 0, 'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []}


# ---------- 1. Scene CotTruyen ----------
DANG_CHAP = ['ngac', 'cuoi', 'chong_nanh', 'lao_toi', 'keo_day', 'cam_pin', 'cuoi_to', 'cam_so', 'giay_bay', 'ngai', 'che_mat',
             'he_mat', 'phung_phiu']
dom = copy.deepcopy(O1['Dom'])
dom['name'], dom['variables'] = 'NvDom', []
grian = 'assets/fonts/Font_Grian_sua.otf'
toi = copy.deepcopy(O1['NenToi'])
toi['variables'] = []
objs = [
    copy.deepcopy(OM['Background']), toi,
    panel('KhungCanh', 'assets/ui/Khay_nen.png', 900, 448, 24),
    chu('TxtCanh', 20, (196, 202, 240), 'center'),
    panel('KhungVon', 'assets/ui/Khung_nv.png', 180, 320, 24),
    chu('TxtVon', 20, (196, 202, 240), 'center'),
    dom,
    sprite('NvChap', [(t, 'assets/nhom_1612/chap_%s.png' % t) for t in DANG_CHAP]),
    panel('KhungThoai', 'assets/ui/Khung_nv.png', 1000, 212, 24),
    chu('TxtAi', 26, (242, 178, 51), font=grian, dam=True, bong=False),
    chu('TxtTaCanh', 19, (255, 226, 150), nghieng=True),
    chu('TxtLoi', 25, (250, 248, 255)),
    chu('TxtCham', 16, (170, 180, 230), bong=False),
    sprite('NutBoQua', [('nut', 'assets/nhom_1612/nut_boqua.png')]),
    chu('TxtHoanThanh', 40, (242, 178, 51), 'center', font=grian, dam=True),
    chu('TxtTongSao', 30, (250, 248, 255), 'center'),
    chu('TxtChoiLai', 22, (255, 226, 150), 'center'),
    sprite('NutChonMan', [('nut', 'assets/Nut_chonman_bang.png')]),
]
objs[0]['persistentUuid'] = str(uuid.uuid4())
objs[1]['name'] = 'NenToi'
insts = [
    inst('Background', -10, -11, -10, 1294, 744),
    inst('NenToi', 0, 0, -9, 1280, 720),
    inst('KhungCanh', 190, 28, -5),
    inst('TxtCanh', 230, 46, -4, 820, 60),
    inst('KhungVon', 550, 120, -3),
    inst('TxtVon', 550, 262, -2, 180, 60),
    inst('NvDom', 120, 236, 2, 300, 269),     # ảnh Đóm 485 x 435, thu còn 0,62
    inst('NvChap', 840, 185, 2),
    inst('KhungThoai', 140, 488, 8),
    inst('TxtAi', 172, 498, 9),
    inst('TxtTaCanh', 172, 536, 9, 936, 30),
    inst('TxtLoi', 172, 536, 9, 936, 70),
    inst('TxtCham', 1010, 668, 9),
    inst('NutBoQua', 1140, 14, 20),
    inst('TxtHoanThanh', 240, 110, 12, 800, 60),
    inst('TxtTongSao', 240, 214, 12, 800, 40),
    inst('TxtChoiLai', 240, 290, 12, 800, 30),
    inst('NutChonMan', 560, 340, 12),
]
K = 'Truyen[PhanTruyen][KhungSo]'
N = 'VariableChildCount(Truyen[PhanTruyen])'
SO = lambda a, op, b: C('BuiltinCommonInstructions::CompareNumbers', a, op, b)
CH = lambda a, op, b: C('BuiltinCommonInstructions::CompareStrings', a, op, b)
CHU = lambda o, s: A('TextObject::String', o, '=', s)
TOI = '"130;130;160"'
SANG = '"255;255;255"'
KET = ['TxtHoanThanh', 'TxtTongSao', 'TxtChoiLai', 'NutChonMan']
nut = lambda: A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1')
evs = [
    CM('CẢNH TRUYỆN. Chiếu một đoạn truyện theo biến toàn cục PhanTruyen: "mo_dau" (đoạn mở đầu: lần đầu bấm CHƠI, hoặc bấm '
       'XEM TRUYỆN ở menu), "sau5", "sau10", "sau15", "sau20" (thắng lần đầu màn 5, 10, 15, 20: màn chơi mở scene này đè lên, xem '
       'xong quay lại bảng thắng của màn). Lời các đoạn nằm trong biến Truyen của scene này, ghi bằng tools/ap_loi_thoai.py từ '
       'tools/noidung/cot_truyen.py (chép từ file PDF cốt truyện của nhóm). Bấm chuột: câu đang hiện dần thì hiện hết, câu đã hiện '
       'hết thì sang khung sau. Nút BỎ QUA nhảy tới cuối đoạn. Hình nhóm chưa vẽ (cảnh nền, ông Vôn) hiện khung chờ "Chờ hình: ...".'),
    CM('BẢNG BIẾN – Biến của scene CotTruyen\n'
       '• Truyen: lời các đoạn truyện. Truyen.<đoạn>[số khung] có Ai (người nói, rỗng = lời dẫn), Cau (câu nói), TaCanh (lời tả '
       'cảnh), Canh (hình nền cần vẽ, rỗng = không cần), Dom / Chap (dáng Đóm / Chập, rỗng = không có mặt), Von (1 = có ông Vôn). '
       'Truyen.KetThuc: chữ ở màn hình cuối game\n'
       '• KhungSo: khung đang chiếu (0 = khung đầu)\n'
       '• DemChu: số chữ của câu đã hiện (tăng 45 chữ mỗi giây; -1 = vừa sang khung mới)\n'
       '• TongSao, DemMan: cộng sao 20 màn ở màn hình cuối game'),
    E([C('SceneJustBegins')], [A('Video::Play', 'Background'), A('SetNumberVariable', 'KhungSo', '=', '0'),
                               A('SetNumberVariable', 'DemChu', '=', '0'), A('Opacity', 'NenToi', '=', '150')]
      + [A('Hide', o) for o in KET]),
    {'type': 'BuiltinCommonInstructions::Group', 'name': 'Hiện khung truyện', 'source': '', 'creationTime': 0,
     'color': {'r': 0, 'g': 0, 'b': 0}, 'events': [
        CM('Khung đang chiếu (KhungSo) còn trong đoạn: đặt tên người nói, lời tả cảnh, câu nói hiện dần (DemChu tăng 45 chữ mỗi '
           'giây), khung chờ hình nền, dáng Đóm và Chập. Người đang nói sáng rõ, người kia tối đi. Câu đã hiện hết thì chữ "Chạm để '
           'tiếp" nhấp nháy.'),
        E([SO('KhungSo', '<', N)],
          [A('SetNumberVariable', 'DemChu', '+', 'TimeDelta() * 45'),
           CHU('TxtAi', K + '.Ai'), CHU('TxtTaCanh', K + '.TaCanh'),
           CHU('TxtLoi', 'SubStr(%s.Cau, 0, floor(max(0, DemChu)))' % K),
           CHU('TxtCanh', '"Chờ hình: " + %s.Canh' % K),
           A('ChangeColor', 'NvDom', SANG), A('ChangeColor', 'NvChap', SANG)], [
            E([CH(K + '.Canh', '=', '""')], [A('Hide', 'KhungCanh'), A('Hide', 'TxtCanh')]),
            E([CH(K + '.Canh', '!=', '""')], [A('Show', 'KhungCanh'), A('Show', 'TxtCanh')]),
            E([CH(K + '.Dom', '=', '""')], [A('Hide', 'NvDom')]),
            E([CH(K + '.Dom', '!=', '""')], [A('Show', 'NvDom'), A('SetAnimationName', 'NvDom', K + '.Dom')]),
            E([CH(K + '.Chap', '=', '""')], [A('Hide', 'NvChap')]),
            E([CH(K + '.Chap', '!=', '""')], [A('Show', 'NvChap'), A('SetAnimationName', 'NvChap', K + '.Chap')]),
            E([SO(K + '.Von', '=', '0')], [A('Hide', 'KhungVon'), A('Hide', 'TxtVon')]),
            E([SO(K + '.Von', '=', '1')], [A('Show', 'KhungVon'), A('Show', 'TxtVon'), CHU('TxtVon', '"Chờ hình: ông Vôn"')]),
            E([CH(K + '.Ai', '=', '"Chập"')], [A('ChangeColor', 'NvDom', TOI)]),
            E([SO('StrFind(%s.Ai, "Đóm")' % K, '>=', '0')], [A('ChangeColor', 'NvChap', TOI)]),
            E([CH(K + '.Ai', '=', '"Ông Vôn"')], [A('ChangeColor', 'NvDom', TOI), A('ChangeColor', 'NvChap', TOI)]),
            CM('Có lời tả cảnh thì câu nói nằm ngay dưới lời tả cảnh, không có thì nằm sát tên người nói.'),
            E([CH(K + '.TaCanh', '=', '""')], [A('MettreY', 'TxtLoi', '=', '536')]),
            E([CH(K + '.TaCanh', '!=', '""')], [A('MettreY', 'TxtLoi', '=', 'TxtTaCanh.Y() + TxtTaCanh.Height() + 8')]),
            E([SO('DemChu', '>=', 'StrLength(%s.Cau)' % K)],
              [A('Show', 'TxtCham'), A('TextObject::Opacity', 'TxtCham', '=', '255 * abs(sin(TimeFromStart() * 3))')]),
            E([SO('DemChu', '<', 'StrLength(%s.Cau)' % K)], [A('Hide', 'TxtCham')]),
        ]),
        CM('Đóm và Chập bay lơ lửng. Chập đứng giữa phần bên phải, chân chạm khung thoại (ảnh mỗi dáng rộng khác nhau).'),
        E([], [A('MettreXY', 'NvDom', '=', '120', '=', '236 + 6 * sin(TimeFromStart() * 2.2)'),
               A('MettreXY', 'NvChap', '=', '1000 - NvChap.Width() / 2', '=', '505 - NvChap.Height() + 5 * sin(TimeFromStart() * 2.6 + 1)')]),
    ]},
    {'type': 'BuiltinCommonInstructions::Group', 'name': 'Bấm chuột', 'source': '', 'creationTime': 0,
     'color': {'r': 0, 'g': 0, 'b': 0}, 'events': [
        CM('Bấm chuột (không phải trên nút BỎ QUA): câu đã hiện hết thì sang khung sau; câu đang hiện dần thì hiện hết luôn. '
           'Event sang khung đặt DemChu = -1 để event hiện hết câu (đặt ngay dưới) không chạy luôn với câu của khung mới.'),
        E([C('MouseButtonReleased', '', 'Left'), SO('KhungSo', '<', N), C('IsCursorOnObject', 'NutBoQua', '', 'yes', '', inv=True)], [], [
            E([SO('DemChu', '>=', 'StrLength(%s.Cau)' % K)],
              [nut(), A('SetNumberVariable', 'KhungSo', '+', '1'), A('SetNumberVariable', 'DemChu', '=', '-1')]),
            E([SO('DemChu', '>=', '0'), SO('DemChu', '<', 'StrLength(%s.Cau)' % K)],
              [A('SetNumberVariable', 'DemChu', '=', 'StrLength(%s.Cau)' % K)]),
        ]),
        CM('Nút BỎ QUA: nhảy tới cuối đoạn (đoạn sau màn 20 thì vẫn hiện màn hình cuối game).'),
        E([C('MouseButtonReleased', '', 'Left'), SO('KhungSo', '<', N), C('IsCursorOnObject', 'NutBoQua', '', 'yes', '')],
          [nut(), A('SetNumberVariable', 'KhungSo', '=', N)]),
    ]},
    {'type': 'BuiltinCommonInstructions::Group', 'name': 'Hết đoạn truyện', 'source': '', 'creationTime': 0,
     'color': {'r': 0, 'g': 0, 'b': 0}, 'events': [
        CM('Đoạn mở đầu: lần đầu xem (DaXemTruyen = 0) thì ghi nhớ đã xem (lưu trong máy) rồi tới Bản đồ làng, nhà 01 nhấp nháy; '
           'xem lại bằng nút XEM TRUYỆN thì về menu.'),
        E([SO('KhungSo', '>=', N), C('StringVariable', 'PhanTruyen', '=', '"mo_dau"')], [], [
            E([C('NumberVariable', 'DaXemTruyen', '=', '1')], [A('Scene', '', '"Menu"', '')]),
            E([C('NumberVariable', 'DaXemTruyen', '=', '0')],
              [A('SetNumberVariable', 'DaXemTruyen', '=', '1'), A('EcrireFichierExp', '"DienDom"', '"DaXemTruyen"', '1'),
               A('Scene', '', '"ChonLevel"', '')]),
        ]),
        CM('Đoạn sau màn 5, 10, 15: quay lại màn vừa thắng, bảng thắng vẫn đang chờ ở đó.'),
        E([SO('KhungSo', '>=', N), C('StringVariable', 'PhanTruyen', '!=', '"mo_dau"'), C('StringVariable', 'PhanTruyen', '!=', '"sau20"')],
          [A('PopScene', '')]),
        CM('Đoạn sau màn 20 (cảnh kết): ẩn khung thoại, Đóm và Chập vui vẻ, hiện chữ hoàn thành và tổng số sao của 20 màn. '
           'Chưa đủ sao thì nhắc chơi lại để lấy đủ sao. Bấm CHỌN MÀN thì về Bản đồ làng (đóng luôn màn 20 đang tạm dừng phía sau).'),
        E([SO('KhungSo', '>=', N), C('StringVariable', 'PhanTruyen', '=', '"sau20"'), C('BuiltinCommonInstructions::Once')],
          [A('ResetTimer', '', '"ket"')]
          + [A('Hide', o) for o in ('KhungThoai', 'TxtAi', 'TxtTaCanh', 'TxtLoi', 'TxtCham', 'KhungCanh', 'TxtCanh', 'KhungVon', 'TxtVon',
                                    'NutBoQua')]
          + [A('Show', o) for o in KET + ['NvDom', 'NvChap']]
          + [A('SetAnimationName', 'NvDom', '"dom"'), A('SetAnimationName', 'NvChap', '"cuoi"'),
             A('ChangeColor', 'NvDom', SANG), A('ChangeColor', 'NvChap', SANG),
             CHU('TxtHoanThanh', 'Truyen.KetThuc.Chu'), CHU('TxtChoiLai', 'Truyen.KetThuc.ChoiLai'),
             A('SetNumberVariable', 'TongSao', '=', '0'), A('SetNumberVariable', 'DemMan', '=', '1')], [
            LAP('ManCuoi', [A('SetNumberVariable', 'TongSao', '+', 'Sao["L" + ToString(DemMan)]'),
                            A('SetNumberVariable', 'DemMan', '+', '1')]),
            E([], [CHU('TxtTongSao', '"Tổng số sao: " + ToString(TongSao) + "/" + ToString(ManCuoi * 3)')]),
            E([SO('TongSao', '>=', 'ManCuoi * 3')], [A('Hide', 'TxtChoiLai')]),
        ]),
        E([SO('KhungSo', '>=', N), C('StringVariable', 'PhanTruyen', '=', '"sau20"'), C('CompareTimer', '', '"ket"', '>', '0.4'),
           C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutChonMan', '', 'yes', '')],
          [nut(), A('Scene', '', '"ChonLevel"', 'yes')]),
    ]},
]
ct = copy.deepcopy(L['SoTay'])
ct.update(name='CotTruyen', mangledName='CotTruyen', objects=objs, instances=insts, events=evs, objectsGroups=[],
          variables=[{'name': 'Truyen', 'type': 'structure', 'children': []}]
          + [{'name': n, 'type': 'number', 'value': 0} for n in ('KhungSo', 'DemChu', 'TongSao', 'DemMan')])
ct['objectsFolderStructure'] = {'folderName': '__ROOT', 'children': [{'objectName': o['name']} for o in objs]}
d['layouts'].append(ct)

# ---------- 2. Menu ----------
M = L['Menu']
xt = copy.deepcopy(OM['NutSoTay'])
xt['name'] = 'NutXemTruyen'
xt['persistentUuid'] = str(uuid.uuid4())
xt['animations'][0]['directions'][0]['sprites'][0]['image'] = anh('assets/nhom_1612/nut_xemtruyen.png')
M['objects'].append(xt)
M['objectsFolderStructure']['children'].append({'objectName': 'NutXemTruyen'})
M['instances'].append(inst('NutXemTruyen', 548, 618, 4))
M['variables'].append({'name': 'NutXemTruyenGocY', 'type': 'number', 'value': 0})
ME = M['events']
kt = tim(ME, 'GroupExists("DienDom", "AmLuongHieuUng")')
cha = next(e for e in duyet(ME) if kt in e.get('events', []))
cha['events'].insert(cha['events'].index(kt) + 1,
                     E([C('GroupExists', '"DienDom"', '"DaXemTruyen"')],
                       [A('LireFichierExp', '"DienDom"', '"DaXemTruyen"', '', 'GiaTriDoc'),
                        A('SetNumberVariable', 'DaXemTruyen', '=', 'GiaTriDoc')]))
for e in duyet(ME):
    if 'comment' in e and e['comment'].startswith('Đọc tiến trình đã lưu'):
        e['comment'] += ' DaXemTruyen = 1 khi đã xem đoạn truyện mở đầu.'
    if 'comment' in e and e['comment'].startswith('Nút Chơi: vào bản đồ chọn màn.'):
        e['comment'] = ('Nút Chơi: lần đầu (chưa xem đoạn mở đầu, DaXemTruyen = 0) thì chiếu đoạn truyện mở đầu (scene CotTruyen), '
                        'xem xong mới tới bản đồ; các lần sau vào thẳng bản đồ chọn màn. Nút Sổ tay mở các mục kiến thức. Nút XEM '
                        'TRUYỆN chiếu lại đoạn mở đầu. Chỉ chạy khi thả chuột. Nút Cài đặt mở bảng chỉnh âm lượng; lúc bảng mở thì '
                        'các nút kia không bấm được.')
    if 'comment' in e and e['comment'].startswith('Logo hiện dần'):
        e['comment'] = e['comment'].replace('Nút Chơi và nút Sổ tay đặt thấp xuống 340 px, rồi lần lượt lúc 0,25 và 0,38 giây',
                                            'Nút Chơi, nút Sổ tay và nút XEM TRUYỆN đặt thấp xuống 340 px, rồi lần lượt lúc 0,25, '
                                            '0,38 và 0,5 giây').replace('(NutPlayGocY, NutSoTayGocY)',
                                                                        '(NutPlayGocY, NutSoTayGocY, NutXemTruyenGocY)')
        assert 'NutXemTruyenGocY' in e['comment']
play = tim(ME, 'IsCursorOnObject(NutPlay', 'Scene(, "ChonLevel"')
cha = next(e for e in duyet(ME) if play in e.get('events', []))
i = cha['events'].index(play)
play['conditions'].append(C('NumberVariable', 'DaXemTruyen', '=', '1'))
lan_dau = copy.deepcopy(play)
lan_dau['conditions'][-1] = C('NumberVariable', 'DaXemTruyen', '=', '0')
lan_dau['actions'] = [A('SetStringVariable', 'PhanTruyen', '=', '"mo_dau"'), A('Scene', '', '"CotTruyen"', '')]
xem = copy.deepcopy(play)
xem['conditions'] = [C('MouseButtonReleased', '', 'Left'), C('IsCursorOnObject', 'NutXemTruyen', '', 'yes', ''),
                     C('NumberVariable', 'CDMo', '=', '0')]
xem['actions'] = [A('SetStringVariable', 'PhanTruyen', '=', '"mo_dau"'), A('Scene', '', '"CotTruyen"', '')]
cha['events'][i + 1:i + 1] = [lan_dau, xem]
vao = tim(ME, 'SceneJustBegins()', 'ResetTimer(, "vao")')
vao['actions'] += [A('SetNumberVariable', 'NutXemTruyenGocY', '=', 'NutXemTruyen.Y()'),
                   A('SetY', 'NutXemTruyen', '=', 'NutXemTruyenGocY + 340')]
t2 = tim(ME, 'AddObjectPositionYTween2(NutSoTay')
cha = next(e for e in duyet(ME) if t2 in e.get('events', []))
t3 = copy.deepcopy(t2)
t3['conditions'][0]['parameters'][3] = '0.5'
t3['actions'][0]['parameters'][0] = 'NutXemTruyen'
t3['actions'][0]['parameters'][3] = 'NutXemTruyenGocY'
cha['events'].insert(cha['events'].index(t2) + 1, t3)
# phản hồi nút (phóng to khi rê chuột, thu nhỏ khi nhấn)
ph = tim(ME, 'SetNumberObjectVariable(NutPlay, TiLeMucTieu, =, 1)', 'SetNumberObjectVariable(NutSoTay, TiLeMucTieu, =, 1)')
ph['actions'].append(A('SetNumberObjectVariable', 'NutXemTruyen', 'TiLeMucTieu', '=', '1'))
cha = next(e for e in duyet(ME) if ph in e.get('events', []))
for dau in ('IsCursorOnObject(NutSoTay, , yes, ) -> ', 'IsCursorOnObject(NutSoTay, , yes, ) & MouseButtonPressed'):
    e = tim(cha['events'], dau)
    e2 = json.loads(json.dumps(e).replace('NutSoTay', 'NutXemTruyen'))
    cha['events'].insert(cha['events'].index(e) + 1, e2)
tl = tim(cha['events'], 'ChangeScale(NutSoTay, =, NutSoTay.TiLe)')
tl['actions'] += json.loads(json.dumps([a for a in tl['actions'] if 'NutSoTay' in json.dumps(a)]).replace('NutSoTay', 'NutXemTruyen'))
s = json.dumps(ME, ensure_ascii=False)
assert s.count('NutXemTruyen') >= 10, s.count('NutXemTruyen')

save(d)
print('xong: scene CotTruyen + Menu')
