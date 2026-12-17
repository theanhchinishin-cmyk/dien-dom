# Đợt 33 (1): sửa 20 màn chơi theo yêu cầu nhóm 16/12 (đóng GDevelop trước khi chạy):
#   python -I -X utf8 tools/da_chay/dot33_man.py
# 1. Bỏ hẳn câu hỏi trắc nghiệm (đợt 31): object, biến, event.
# 2. Bỏ nút SỔ TAY trong màn: Đóm cầm cuốn Sổ tay (SoTayDom nằm sau Đóm, bay theo Đóm), bấm vào Đóm thì mở Sổ tay.
# 3. Màn 1, lần thắng đầu: Đóm báo vừa nhặt được trang Sổ tay, mũi tên chỉ vào Đóm, bấm Đóm mở Sổ tay rồi mới hiện bảng thắng.
# 4. Khung thoại xanh đậm bo góc (KhungThoai + đuôi DuoiThoai chỉ vào Đóm), chữ hiện dần từng chữ (TxtGo).
#    TxtThoai vẫn giữ câu đầy đủ (ẩn đi) nên mọi event cũ vẫn ghi câu vào TxtThoai như trước.
# 5. Thanh thời gian trên cùng (RanhGio, ThanhGio, SaoGio) thay đồng hồ cũ của màn 8 (TxtDongHo).
# 6. Hình băng chuyền của nhóm (NenBangChuyen) chạy sau cột đồ ở màn băng chuyền, cùng tốc độ với đồ.
# 7. Đóm nói câu "qua màn" riêng của từng màn (DuLieuLevel[MaMan].QuaMan, ghi bằng tools/ap_loi_thoai.py).
# 8. Thắng lần đầu màn 5, 10, 15, 20 thì chiếu đoạn truyện (scene CotTruyen, tạo bằng dot33_truyen.py).
import copy, json, shutil, sys, uuid
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
assert any(v['name'] == 'TracNghiem' for v in d['variables']), 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-man.json')
LEVELS = [l for l in d['layouts'] if l['name'].startswith('Level')]
assert len(LEVELS) == 20
DLL = {c['name']: c for c in next(v for v in d['variables'] if v['name'] == 'DuLieuLevel')['children']}
BANG = {l['name'] for l in LEVELS if next(x for x in DLL['L' + l['name'][5:]]['children'] if x['name'] == 'BangChuyen')['value'] == 1}
assert BANG == {'Level5', 'Level10', 'Level15'}, BANG
q = lambda s: '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def anh(file):
    if not any(r['name'] == file for r in d['resources']['resources']):
        d['resources']['resources'].append({'alwaysLoaded': False, 'file': file, 'kind': 'image', 'metadata': '', 'name': file,
                                            'smoothed': True, 'userAdded': True})
    return file


def bien(*ten):
    return [{'name': n, 'type': 'number', 'value': 0} for n in ten]


def sprite(ten, hinh, bien_=(), tam=None):
    """hinh: [(tên animation, file ảnh)]. tam = điểm xoay (x, y) trong ảnh, None = giữa ảnh."""
    anims = []
    for ta, f in hinh:
        anims.append({'name': ta, 'useMultipleDirections': False, 'directions': [{'looping': False, 'timeBetweenFrames': 0.08, 'sprites': [{
            'hasCustomCollisionMask': False, 'image': anh(f), 'points': [], 'originPoint': {'name': 'origine', 'x': 0, 'y': 0},
            'centerPoint': {'automatic': tam is None, 'name': 'centre', 'x': tam[0] if tam else 0, 'y': tam[1] if tam else 0},
            'customCollisionMask': []}]}]})
    return {'adaptCollisionMaskAutomatically': False, 'assetStoreId': '', 'name': ten, 'type': 'Sprite', 'updateIfNotVisible': False,
            'variables': bien(*bien_), 'effects': [], 'behaviors': [], 'animations': anims}


def panel(ten, hinh, rong, cao, le, bien_=()):
    """Khung 9 mảnh (Panel Sprite): 4 góc giữ nguyên, cạnh và ruột kéo giãn. le = (trái, trên, phải, dưới)."""
    return {'assetStoreId': '', 'name': ten, 'type': 'PanelSpriteObject::PanelSprite', 'variables': bien(*bien_), 'effects': [],
            'behaviors': [], 'texture': anh(hinh), 'width': rong, 'height': cao, 'leftMargin': le[0], 'topMargin': le[1],
            'rightMargin': le[2], 'bottomMargin': le[3], 'tiled': False}


def inst(ten, x, y, z, w=None, h=None):
    return {'angle': 0, 'customSize': w is not None, 'height': h or 0, 'layer': '', 'name': ten, 'persistentUuid': str(uuid.uuid4()),
            'width': w or 0, 'x': x, 'y': y, 'zOrder': z, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []}


# ---------- 1 + 2. Object: bỏ cũ, thêm mới (20 màn) ----------
BO = ['NutSoTay', 'BangCauHoi', 'NenLuaChon', 'TxtCauHoi', 'TxtLuaChon', 'TxtGiaiThich', 'TxtDongHo']
for l in LEVELS:
    o = {x['name']: x for x in l['objects']}
    assert all(b in o for b in BO), l['name']
    l['objects'] = [x for x in l['objects'] if x['name'] not in BO]
    l['instances'] = [i for i in l['instances'] if i['name'] not in BO]
    for g in l['objectsGroups']:
        g['objects'] = [x for x in g['objects'] if x['name'] not in BO]
    l['variables'] = [v for v in l['variables'] if v['name'] not in ('TracNghiemXong', 'DaTraLoiDung')]

    go = copy.deepcopy(o['TxtThoai'])
    go['name'] = 'TxtGo'
    go['textAlignment'] = go['content']['textAlignment'] = 'left'
    go['content']['isShadowEnabled'] = False
    go['string'] = go['content']['text'] = ' '
    tiled = {'assetStoreId': '', 'name': 'NenBangChuyen', 'type': 'TiledSpriteObject::TiledSprite', 'variables': bien('GocX', 'GocY'),
             'effects': [], 'behaviors': [], 'texture': anh('assets/nhom_1612/bang_chuyen.png'), 'width': 120, 'height': 428}
    l['objects'] += [
        sprite('SoTayDom', [('n', 'assets/nhom_1612/dom_cam_sotay.png')], tam=(242.5, 217.5)),
        panel('KhungThoai', 'assets/ui/Khung_nv.png', 740, 104, (22, 22, 22, 22), ('GocX', 'GocY')),
        sprite('DuoiThoai', [('n', 'assets/nhom_1612/duoi_thoai.png')], ('GocX', 'GocY')),
        go,
        sprite('MuiTenChi', [('n', 'assets/nhom_1612/mui_ten.png')]),
        panel('RanhGio', 'assets/ui/Khay_nen.png', 500, 24, (12, 12, 12, 12)),
        panel('ThanhGio', 'assets/caidat/day_vang.png', 494, 16, (8, 0, 8, 0)),
        sprite('SaoGio', [('sang', 'assets/nhom_1612/sao_sang.png'), ('tat', 'assets/nhom_1612/sao_tat.png')]),
        tiled,
    ]
    l['instances'] += [
        inst('SoTayDom', 14, 560, 1, 427 * 150 / 485, 464 * 135 / 435),   # cùng tỉ lệ với Đóm (150 x 135 từ ảnh 485 x 435)
        inst('KhungThoai', 178, 584, 1),
        inst('DuoiThoai', 157, 618, 1),
        inst('TxtGo', 198, 600, 3, 700, 80),
        inst('RanhGio', 400, 19, 2),
        inst('ThanhGio', 403, 23, 3),
        inst('SaoGio', 939, 13, 4, 36, 36),
    ]
    if l['name'] in BANG:
        l['instances'].append(inst('NenBangChuyen', 876, 104, -5))
    g = {x['name']: x for x in l['objectsGroups']}
    g['NhomBongThoai']['objects'] += [{'name': n} for n in ('KhungThoai', 'DuoiThoai', 'TxtGo')]
    g['NhomKhungPhai']['objects'].append({'name': 'NenBangChuyen'})

# ---------- 3. Biến toàn cục ----------
d['variables'] = [v for v in d['variables'] if v['name'] != 'TracNghiem']
d['variables'] += [{'name': 'PhanTruyen', 'type': 'string', 'value': ''}, {'name': 'DaXemTruyen', 'type': 'number', 'value': 0}]

# ---------- 4. Event ----------
# Khởi tạo: giấu TxtThoai (chỉ giữ câu), đặt thanh thời gian ngay sau tên màn.
k = tim(ext(d, 'Khởi tạo'), 'SceneJustBegins()', 'TextObject::String(TxtTenMan')
k['actions'] += [
    A('Hide', 'TxtThoai'),
    A('TextObject::SetWrapping', 'TxtTenMan', 'no'),   # bỏ khung rộng cố định để TxtTenMan.Width() = bề rộng chữ thật
    A('MettreX', 'RanhGio', '=', 'TxtTenMan.X() + TxtTenMan.Width() + 24'),
    A('PanelSpriteObject::Width', 'RanhGio', '=', '960 - RanhGio.X()'),
    A('MettreX', 'ThanhGio', '=', 'RanhGio.X() + 3'),
    A('SetAnimationName', 'SaoGio', '"sang"'),
]

# Đồng hồ -> thanh thời gian
DH = ext(d, 'Đồng hồ')
assert ren(DH[2]) == 'NumberVariable(DemNguoc, =, 0) -> Hide(TxtDongHo)' and ren(DH[3]).startswith('NumberVariable(DemNguoc, =, 1) -> Show(TxtDongHo)')
DH[0]['comment'] = ('Đồng hồ: ThoiGianChoi đếm giây khi đang chơi (dừng khi xem thẻ, mở Cài đặt, mở Sổ tay, khi thắng). '
                    'Thắng trong ThoiGianMuc giây thì được ★2.')
DH[2:4] = [
    CM('Thanh thời gian trên cùng: dài bằng phần thời gian còn lại để giữ ★2 (ThoiGianMuc − ThoiGianChoi), ngắn dần từ phải '
       'sang trái, ngôi sao (SaoGio) chạy theo đầu thanh. Không hiện số giây. Hết giờ thì thanh hết, sao xám (mất ★2) nhưng vẫn '
       'chơi tiếp (thanh ngắn nhất 16 px cho hai đầu tròn không méo, hết giờ thì ẩn). RanhGio là rãnh tối phía sau, đặt ngay sau tên màn lúc vào màn (trang "Khởi tạo").'),
    E([], [A('PanelSpriteObject::Width', 'ThanhGio', '=', 'max(16, (RanhGio.Width() - 6) * clamp(1 - ThoiGianChoi / ThoiGianMuc, 0, 1))'),
           A('MettreX', 'SaoGio', '=', 'ThanhGio.X() + ThanhGio.Width() - SaoGio.Width() / 2')]),
    E([C('BuiltinCommonInstructions::CompareNumbers', 'ThoiGianChoi', '>=', 'ThoiGianMuc')],
      [A('SetAnimationName', 'SaoGio', '"tat"'), A('Hide', 'ThanhGio')]),
]
het = tim(DH, 'HetGio, =, 0')
het['actions'] = [a for a in het['actions'] if 'TxtDongHo' not in ins(a)]
het_cm = CM('Màn có DemNguoc = 1 (màn 8, lò bánh mì sắp nguội): hết giờ thì Đóm nhắc một câu, vẫn sửa tiếp được.')
DH.insert(DH.index(het), het_cm)
assert 'TxtDongHo' not in json.dumps(DH, ensure_ascii=False)

# Băng chuyền: hình băng chạy cùng đồ
BC = ext(d, 'Băng chuyền')
i = BC.index(tim(BC, 'BangOff, +, TimeDelta() * 34'))
BC[i + 1:i + 1] = [
    CM('Hình băng chuyền của nhóm (NenBangChuyen, hình lặp theo chiều dọc, chỉ đặt ở màn 5, 10, 15) trượt xuống cùng BangOff nên '
       'nan băng chạy đúng tốc độ với đồ trên băng; dừng chơi thì băng cũng dừng.'),
    E([C('NumberVariable', 'BangChuyen', '=', '1')], [A('TiledSpriteObject::YOffset', 'NenBangChuyen', '=', '-BangOff')]),
]

# Nút bấm: bấm Đóm (hoặc cuốn sổ Đóm cầm) mở Sổ tay
NB = ext(d, 'Nút bấm')
e = tim(NB, 'IsCursorOnObject(NutSoTay')
e['conditions'] = [c for c in e['conditions'] if c['type']['value'] != 'IsCursorOnObject'] + [
    HOAC(C('IsCursorOnObject', 'Dom', '', 'yes', ''), C('IsCursorOnObject', 'SoTayDom', '', 'yes', ''))]
cm = NB[0]['events'][NB[0]['events'].index(e) - 1]
assert cm['comment'].startswith('Nút SỔ TAY'), cm['comment']
cm['comment'] = ('Bấm vào Đóm (hoặc cuốn Sổ tay Đóm cầm, SoTayDom) thì màn tạm dừng (thanh thời gian ★2 cũng dừng) và mở Sổ tay; '
                 'trong Sổ tay bấm QUAY LẠI thì về đúng màn này, mạch đang lắp còn nguyên.')
assert NB[0]['events'][0]['comment'].startswith('Nút KIỂM TRA')
NB[0]['events'][0]['comment'] = 'Nút KIỂM TRA, Gợi ý (mỗi màn 1 lần, dùng thì mất ★3), Làm lại, Chọn màn; bấm Đóm để mở Sổ tay.'

# Đóm thông báo: câu qua màn riêng từng màn
ok = tim(ext(d, 'Đóm thông báo'), 'TextObject::String(TxtThoai, =, "Đèn sáng rồi, cảm ơn cậu nhiều nha")')
for a in ok['actions']:
    if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtThoai':
        a['parameters'][2] = 'DuLieuLevel[MaMan].QuaMan'

# Chuyển động giao diện: sổ bay theo Đóm, chữ hiện dần, Đóm nhấp nháy khi báo trang Sổ tay mới
CD = ext(d, 'Chuyển động giao diện')[0]['events']
bay = tim(CD, 'MettreXY(Dom, =, Dom.GocX')
bay['actions'] += [A('MettreXY', 'SoTayDom', '=', 'Dom.X()', '=', 'Dom.Y()'), A('SetAngle', 'SoTayDom', '=', 'Dom.Angle()')]
cm_bay = CD[CD.index(bay) - 1]
cm_bay['comment'] = 'Đóm bay lơ lửng và nghiêng nhẹ; cuốn Sổ tay Đóm cầm (SoTayDom, nằm sau Đóm) bay và nghiêng theo.'
go = tim(CD, 'TextObject::Opacity(TxtThoai')
go['actions'] = [a for a in go['actions'] if a['type']['value'] != 'TextObject::Opacity'] + [
    A('TextObject::String', 'TxtGo', '=', 'SubStr(TxtThoai.String(), 0, floor(TimerElapsedTime("thoai") * 45))'),
    A('MettreY', 'TxtGo', '=', 'KhungThoai.Y() + (KhungThoai.Height() - TxtThoai.Height()) / 2'),
]
cm_go = CD[CD.index(go) - 2]
assert 'CauThoaiCu' in cm_go['comment'], cm_go['comment']
cm_go['comment'] = ('Khung thoại (KhungThoai, đuôi DuoiThoai chỉ vào Đóm, chữ TxtGo) nảy lên mỗi khi Đóm nói câu mới (so với CauThoaiCu): '
                    'lệch xuống 14 px rồi Tween về chỗ cũ trong 0,35 giây kiểu nảy. Câu đầy đủ nằm trong TxtThoai (ẩn); TxtGo hiện dần '
                    'từng chữ, 45 chữ mỗi giây, đặt giữa khung theo chiều cao của câu đầy đủ.')
nhay = [CM('Màn 1, lần thắng đầu (TrangThaiGame = "sotay_moi", xem trang "Thắng màn"): quầng đuôi Đóm nhấp nháy vàng, '
           'mũi tên (MuiTenChi) nhún trên đầu Đóm.'),
        E([C('StringVariable', 'TrangThaiGame', '=', '"sotay_moi"')],
          [A('ChangeColor', 'DuoiDom', '"255;214;70"'), A('Opacity', 'DuoiDom', '=', '255 * abs(sin(TimeFromStart() * 4))'),
           A('MettreXY', 'MuiTenChi', '=', 'Dom.X() + 78', '=', 'Dom.Y() - 60 + 8 * sin(TimeFromStart() * 6)')])]
i = CD.index(tim(CD, 'ChangeColor(DuoiDom, "255;60;50")'))
CD[i + 1:i + 1] = nhay

# Thắng màn: bỏ câu hỏi, thêm trang Sổ tay mới (màn 1) và đoạn truyện (màn 5, 10, 15, 20)
TM = ext(d, 'Thắng màn')[0]['events']
bang = tim(TM, 'NumberVariable(TracNghiemXong, =, 1)', 'SetStringVariable(TrangThaiGame, =, "thang")')
nut = [x for x in TM if 'comment' not in x and 'NutManTiep' in ren(x) or 'comment' not in x and 'NutChoiLai' in ren(x)
       or 'comment' not in x and 'NutChonManBang' in ren(x)]
assert len(nut) == 4
TM0 = TM[0]
assert 'comment' in TM0
TM0['comment'] = ('Thắng: tính sao, lưu tiến trình, hiện bảng thắng (nút Màn tiếp / Chọn màn / Chơi lại). Riêng màn 1 lần thắng đầu thì '
                  'Đóm báo trang Sổ tay mới trước; màn 5, 10, 15, 20 lần thắng đầu thì chiếu đoạn truyện ngay khi hiện bảng thắng.')
moi = [
    CM('MÀN 1, LẦN THẮNG ĐẦU (Sao[MaMan] = 0): trước khi hiện bảng thắng, màn hình tối đi, Đóm báo vừa nhặt được một trang Sổ tay, '
       'mũi tên chỉ vào Đóm (TrangThaiGame = "sotay_moi"). Bấm vào Đóm thì ghi ★1 cho màn 1 (để trang Sổ tay của màn 1 mở ra) và mở '
       'Sổ tay (TrangThaiGame = "dang_xem"); bấm QUAY LẠI trong Sổ tay thì về đây, dọn màn tối và hiện bảng thắng như thường.'),
    CM('Event này đặt TRƯỚC hai event dưới: khung hình bấm Đóm thì nó chưa chạy, khung hình quay lại từ Sổ tay thì nó chạy.'),
    E([C('StringVariable', 'TrangThaiGame', '=', '"dang_xem"')],
      [A('SetStringVariable', 'TrangThaiGame', '=', '"thang_cho"'), A('Delete', 'NenToi', ''), A('Delete', 'MuiTenChi', '')]),
    E([C('StringVariable', 'TrangThaiGame', '=', '"thang_cho"'), C('CompareTimer', '', '"thang"', '>', '1.2'),
       C('NumberVariable', 'LevelHienTai', '=', '1'), C('NumberVariable', 'Sao[MaMan]', '=', '0')],
      [A('SetStringVariable', 'TrangThaiGame', '=', '"sotay_moi"'),
       A('TextObject::String', 'TxtThoai', '=', q('Tớ vừa nhặt được một trang Sổ tay, cậu chạm vào tớ để xem nhé')),
       A('PlaySound', '', 'assets/amthanh/dung.mp3', 'no', 'AmLuongHieuUng', '1'),
       A('Create', '', 'NenToi', '0', '0', ''), A('ChangeScale', 'NenToi', '=', '20'), A('SetZOrder', 'NenToi', '=', '50'),
       A('Opacity', 'NenToi', '=', '150'),
       A('SetZOrder', 'KhungThoai', '=', '58'), A('SetZOrder', 'DuoiThoai', '=', '58'), A('SetZOrder', 'SoTayDom', '=', '59'),
       A('SetZOrder', 'Dom', '=', '60'), A('SetZOrder', 'DuoiDom', '=', '61'), A('SetZOrder', 'TxtGo', '=', '62'),
       A('Create', '', 'MuiTenChi', '0', '0', ''), A('SetZOrder', 'MuiTenChi', '=', '63')]),
    E([C('NumberVariable', 'VuaThaVat', '=', '0'), C('StringVariable', 'TrangThaiGame', '=', '"sotay_moi"'),
       C('MouseButtonReleased', '', 'Left'),
       HOAC(C('IsCursorOnObject', 'Dom', '', 'yes', ''), C('IsCursorOnObject', 'SoTayDom', '', 'yes', ''))],
      [A('PlaySound', '', 'assets/amthanh/nut.mp3', 'no', 'AmLuongHieuUng', '1'),
       A('SetNumberVariable', 'Sao[MaMan]', '=', '1'), A('EcrireFichierExp', '"DienDom"', '"Sao" + MaMan', '1'),
       A('SetNumberVariable', 'SoTayTuMan', '=', '1'), A('SetNumberVariable', 'TrangSoTayMo', '=', '-1'),
       A('SetStringVariable', 'TrangThaiGame', '=', '"dang_xem"'), A('PushScene', '', '"SoTay"')]),
    CM('BẢNG THẮNG (1,2 giây sau khi mạch sáng; màn 1 lần thắng đầu thì chờ xem xong trang Sổ tay mới).'),
]
bang['conditions'] = [c for c in bang['conditions'] if 'TracNghiemXong' not in ins(c)] + [
    HOAC(C('NumberVariable', 'LevelHienTai', '!=', '1'), C('NumberVariable', 'Sao[MaMan]', '>', '0'))]
bang['actions'].insert(0, A('SetStringVariable', 'PhanTruyen', '=', '""'))
luu = next(x for x in bang['events'] if 'comment' in x and x['comment'].startswith('Lưu số sao'))
j = bang['events'].index(luu)
bang['events'][j:j] = [
    CM('Màn 5, 10, 15, 20 (chia hết cho 5), lần thắng đầu (Sao[MaMan] còn = 0): ghi tên đoạn truyện cần chiếu vào PhanTruyen '
       '("sau5", "sau10", "sau15", "sau20"). Cuối event này mở scene CotTruyen; xem xong thì quay lại đúng bảng thắng này '
       '(riêng "sau20" là kết thúc game, xem xong thì về bản đồ).'),
    E([C('BuiltinCommonInstructions::CompareNumbers', 'mod(LevelHienTai, 5)', '=', '0'), C('NumberVariable', 'Sao[MaMan]', '=', '0')],
      [A('SetStringVariable', 'PhanTruyen', '=', '"sau" + ToString(LevelHienTai)')]),
]
bang['events'] += [
    CM('Có đoạn truyện cần chiếu thì mở scene CotTruyen (màn này chỉ tạm dừng, bảng thắng vẫn còn đó khi quay lại).'),
    E([C('StringVariable', 'PhanTruyen', '!=', '""')], [A('PushScene', '', '"CotTruyen"')]),
]
assert len(TM) == 15 and TM.index(bang) == 8 and TM[11:15] == nut
TM[:] = [TM0] + moi + [bang] + nut
s = json.dumps(TM, ensure_ascii=False)
for bad in ('TracNghiem', 'cauhoi', 'NenLuaChon', 'TxtLuaChon', 'TxtCauHoi', 'BangCauHoi', 'TxtGiaiThich', 'DaTraLoiDung'):
    assert bad not in s, bad

# Chú thích và BẢNG BIẾN ở "Sự kiện chung các màn"
SC = ext(d, 'Sự kiện chung các màn')


def sua(i, cu, moi_):
    assert cu in SC[i]['comment'], (i, cu)
    SC[i]['comment'] = SC[i]['comment'].replace(cu, moi_)


sua(8, '• SoTayTuMan: 1 = Sổ tay đang mở từ nút SỔ TAY trong màn (nút QUAY LẠI về màn)\n',
    '• SoTayTuMan: 1 = Sổ tay đang mở từ trong màn (bấm Đóm; nút QUAY LẠI về màn)\n')
sua(8, '• TracNghiem: câu hỏi trắc nghiệm sau khi thắng, theo màn (TracNghiem.L1 …)\n',
    '• PhanTruyen: đoạn truyện cần chiếu ở scene CotTruyen: "mo_dau", "sau5", "sau10", "sau15", "sau20" (rỗng = không chiếu)\n'
    '• DaXemTruyen: 1 = đã xem đoạn mở đầu (lưu trong máy; lần đầu bấm CHƠI thì chiếu)\n')
sua(9, '"thang_cho" vừa thắng, chờ bảng thắng', '"thang_cho" vừa thắng, chờ bảng thắng · "sotay_moi" màn 1 thắng lần đầu, chờ bấm Đóm '
    '· "dang_xem" đang mở Sổ tay từ "sotay_moi"')
sua(9, '• DemNguoc: 1 = hiện đồng hồ đếm ngược (màn 8)\n• HetGio: 1 = quá ThoiGianMuc',
    '• DemNguoc: 1 = hết giờ thì Đóm nhắc một câu (màn 8)\n• HetGio: 1 = quá ThoiGianMuc (đã nhắc)')
sua(13, '\n• TracNghiemXong: 1 = đã xong câu hỏi trắc nghiệm (bảng thắng mới hiện)\n• DaTraLoiDung: 1 = đã chọn đúng câu hỏi trắc nghiệm', '')
sua(13, '• CauThoaiCu: câu thoại trước (để biết lúc nào đổi câu)', '• CauThoaiCu: câu thoại trước (để biết lúc nào đổi câu, cho khung thoại nảy và chữ hiện lại từ đầu)')
sua(30, 'Nút bấm: Nút Kiểm tra, Gợi ý, Làm lại, Sổ tay, Chọn màn.', 'Nút bấm: Nút Kiểm tra, Gợi ý, Làm lại, Chọn màn; bấm Đóm mở Sổ tay.')
sua(44, 'Thắng màn: câu hỏi trắc nghiệm (lần thắng đầu ở màn có câu hỏi), tính sao, lưu tiến trình, bảng thắng.',
    'Thắng màn: tính sao, lưu tiến trình, bảng thắng; màn 1 thắng lần đầu thì Đóm báo trang Sổ tay mới; màn 5, 10, 15, 20 thắng lần đầu thì chiếu đoạn truyện.')
sua(60, 'Đồng hồ: đếm giờ cho ★2, đồng hồ đếm ngược màn 8, tắt bóng gợi ý.', 'Đồng hồ: đếm giờ cho ★2, thanh thời gian trên cùng, tắt bóng gợi ý.')
sua(15, '\n\nObject của câu hỏi trắc nghiệm: BangCauHoi (bảng), TxtCauHoi (câu hỏi), NenLuaChon + TxtLuaChon (3 lựa chọn, biến So = 0..2, '
        'NenLuaChon.DaChon = 1 khi đã chọn sai), TxtGiaiThich (lời Đóm), NutDaHieu (HIỂU RỒI).', '')

for n, evs in moi_danh_sach(d):
    s = json.dumps(evs, ensure_ascii=False)
    for bad in ('TracNghiem', 'NutSoTay', 'TxtDongHo', 'BangCauHoi', 'NenLuaChon', 'TxtLuaChon', 'TxtCauHoi', 'TxtGiaiThich', 'DaTraLoiDung'):
        if bad in s and not (bad == 'NutSoTay' and n == 'scene:Menu'):
            print('CÒN', bad, 'ở', n)

save(d)
print('xong: 20 màn')
