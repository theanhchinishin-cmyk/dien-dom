# Đợt sửa 7: sửa theo góp ý khi nhóm chơi thử.
#  1. Kìm: KÉO cái kìm thả lên vật muốn gỡ (thay cho bấm kìm rồi bấm vật).
#  2. Đèn không cho mò: bỏ tự kiểm tra ngầm; đèn chỉ sáng khi bấm Kiểm tra và mạch ĐÚNG (OK).
#     (Trước đây thay ampe kế / vôn kế bằng dây thẳng thì đèn vẫn sáng, nhìn đèn là đoán được.)
#  3. Đuôi Đóm sáng XANH khi đúng, ĐỎ khi sai (object DuoiDom, tô màu, mờ dần sau 2 giây).
#  4. Âm thanh hiệu ứng: nhấc, đặt, xoay, công tắc, gỡ, đúng, sai, thắng, bấm nút (assets/amthanh/).
import json, copy, uuid
from PIL import Image, ImageDraw, ImageFilter

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
EE = {x['name']: x for x in d['externalEvents']}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def GROUP(name, evs):
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': evs}


def OR(*xs): return I('BuiltinCommonInstructions::Or', sub=list(xs))


def tim(evs, pred):
    out = []
    for e in evs:
        if pred(e): out.append(e)
        out += tim(e.get('events', []), pred)
    return out


def co_dk(e, t, *ps):
    return any(c['type']['value'] == t and c['parameters'][:len(ps)] == list(ps) for c in e.get('conditions', []))


def co_hd(e, t, *ps):
    return any(a['type']['value'] == t and a['parameters'][:len(ps)] == list(ps) for a in e.get('actions', []))


res = d['resources']['resources']
have = {r['name'] for r in res}


def addres(f, kind='image'):
    if f not in have:
        r = {'file': f, 'kind': kind, 'metadata': '', 'name': f, 'userAdded': True}
        if kind == 'image': r['smoothed'] = True
        if kind == 'audio': r['preloadAsMusic'] = False; r['preloadAsSound'] = True; r['preloadInCache'] = False
        res.append(r); have.add(f)
    return f


def AM(ten):
    """Hành động phát một âm thanh ngắn."""
    return I('PlaySound', '', addres('assets/amthanh/' + ten + '.wav', 'audio'), 'no', '70', '1')


# ---------- Ảnh quầng sáng đuôi Đóm (trắng, tô màu trong game) ----------
S = 128
g = Image.new('RGBA', (S, S), (0, 0, 0, 0))
ImageDraw.Draw(g).ellipse((22, 22, S - 22, S - 22), fill=(255, 255, 255, 255))
g = g.filter(ImageFilter.GaussianBlur(14))
g.save('assets/ui/Quang_duoi.png')

# ---------- Object mới trong mọi scene màn chơi ----------
for l in LV:
    ob = {o['name']: o for o in l['objects']}
    moi = []
    if 'KimTheo' not in ob:
        k = copy.deepcopy(ob['NutKim']); k['name'] = 'KimTheo'; k['variables'] = []
        moi.append(k)
    if 'DuoiDom' not in ob:
        q = copy.deepcopy(ob['VienLoi']); q['name'] = 'DuoiDom'; q['variables'] = []
        q['animations'][0]['directions'][0]['sprites'][0]['image'] = addres('assets/ui/Quang_duoi.png')
        moi.append(q)
    l['objects'] += moi
    l['objectsFolderStructure']['children'] += [{'objectName': o['name']} for o in moi]
    if not any(i['name'] == 'DuoiDom' for i in l['instances']):
        l['instances'].append({'angle': 0, 'customSize': True, 'height': 70, 'layer': '', 'name': 'DuoiDom', 'persistentUuid': str(uuid.uuid4()),
                               'width': 70, 'x': 0, 'y': 0, 'zOrder': 3, 'numberProperties': [], 'stringProperties': [], 'initialVariables': []})
    for n, v in [('DangKeoKim', 0), ('MauDuoi', 0)]:
        if not any(x['name'] == n for x in l['variables']):
            l['variables'].append({'name': n, 'type': 'number', 'value': v})

# ---------- 1. Kìm kéo thả ----------
kim = EE['Kìm gỡ vật']['events'][0]
kim['name'] = 'Kìm (kéo thả)'
kim['events'] = [
    CM('Kìm: giữ chuột vào cái kìm, kéo nó tới vật muốn gỡ rồi thả ra. Vật người chơi đã lắp thì trả về khay; vật có sẵn (CoDinh = 1) thì lắc và Đóm nhắc. '
       'Trong lúc kéo kìm, DangKeo = 1 để các thao tác khác tạm dừng; KimTheo là hình cái kìm chạy theo chuột, cái kìm trong khay mờ đi.'),
    EV([I('StringVariable', 'TrangThaiGame', '=', '"choi"'), I('NumberVariable', 'BuocBatTat', '=', '0'), I('NumberVariable', 'DangKeo', '=', '0'),
        I('MouseButtonPressed', '', 'Left'), I('NumberVariable', 'DangGiuChuot', '=', '0'), I('IsCursorOnObject', 'NutKim', '', 'yes', '')],
       [I('SetNumberVariable', 'DangKeoKim', '=', '1'), I('SetNumberVariable', 'DangKeo', '=', '1'),
        I('Create', '', 'KimTheo', 'CursorX() - 40', 'CursorY() - 40', ''), I('SetZOrder', 'KimTheo', '=', '150'),
        I('Opacity', 'NutKim', '=', '90'), I('Show', 'VienKim', ''),
        I('TextObject::String', 'TxtThoai', '=', '"Kéo cái kìm tới vật muốn gỡ rồi thả ra nhé."'), AM('nhac')]),
    CM('Kìm đi theo chuột.'),
    EV([I('NumberVariable', 'DangKeoKim', '=', '1')], [I('SetXY', 'KimTheo', '=', 'CursorX() - 40', '=', 'CursorY() - 40')]),
    CM('Thả kìm: nếu đang ở trên một vật thì gỡ (vật gần chuột nhất). VuaThaVat = 1 để cú thả này không bấm nhầm nút.'),
    EV([I('NumberVariable', 'DangKeoKim', '=', '1'), I('MouseButtonPressed', '', 'Left', inv=True)],
       [I('SetNumberVariable', 'DangKeoKim', '=', '0'), I('SetNumberVariable', 'DangKeo', '=', '0'), I('SetNumberVariable', 'VuaThaVat', '=', '1'),
        I('Delete', 'KimTheo', ''), I('Opacity', 'NutKim', '=', '255'), I('Hide', 'VienKim')],
       [EV([I('IsCursorOnObject', 'LinhKien', '', 'yes', ''), I('PickNearest', 'LinhKien', 'CursorX()', 'CursorY()', '')], [],
           [EV([I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1')],
               [I('SetNumberObjectVariable', 'LinhKien', 'DangLac', '=', '1'), I('ResetObjectTimer', 'LinhKien', '"lac"'),
                I('TextObject::String', 'TxtThoai', '=', '"Phần này có sẵn rồi, không gỡ được."'), AM('sai')]),
            EV([I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')],
               [I('TextObject::String', 'TxtThoai', '=', '"Đã gỡ " + LinhKien.Ten + " về khay."'),
                I('SetStringVariable', 'LoaiKhayDangXet', '=', 'LinhKien.LoaiKhay'), I('SetNumberVariable', 'SoLuongKhay[LoaiKhayDangXet]', '+', '1'),
                I('Delete', 'LinhKien', ''), I('SetNumberVariable', 'TatDen', '=', '1'), AM('go')])])]),
    EV([I('NumberVariable', 'DangKeoKim', '=', '0')], [I('Hide', 'VienKim')]),
]
# Bỏ event "kìm tự tắt" (không còn chế độ Gỡ).
ch = EE['Con trỏ chuột']['events'][0]['events']
ch[:] = [e for e in ch if not (e['type'].endswith('Comment') and e['comment'].startswith('Kìm chỉ dùng cho một lần bấm'))
         and not co_dk(e, 'NumberVariable', 'CheDoGo', '=', '1')]
for l in LV:
    for o in l['objects']:
        if o['name'] == 'TxtKim':
            pass
for x in d['externalEvents']:
    for e in tim(x['events'], lambda e: True):
        for a in e.get('actions', []):
            if a['type']['value'] == 'TextObject::String' and a['parameters'][0] == 'TxtKim':
                a['parameters'][2] = '"Kìm (kéo để gỡ)"'

# ---------- 2. Đèn chỉ sáng khi bấm Kiểm tra và mạch đúng ----------
den = EE['Tắt đèn khi mạch đổi']['events'][0]['events']
den[:] = [e for e in den if not co_hd(e, 'SetNumberVariable', 'KiemTraTuDong', '=', '1')
          and not (e['type'].endswith('Comment') and 'tự kiểm tra ngầm' in e['comment'])]
tb = EE['Đóm thông báo']['events'][0]['events'][1]['events']
sang = [e for e in tb if e.get('conditions') and e['conditions'][0]['type']['value'] == 'BuiltinCommonInstructions::Or'
        and any(s['parameters'][:3] == ['KetQua', '=', '"CAN_AMPE"'] for s in e['conditions'][0].get('subInstructions', []))][0]
sang['conditions'] = [I('StringVariable', 'KetQua', '=', '"OK"')]
for e in tb:
    if e['type'].endswith('Comment') and e['comment'].startswith('Mạch kín (đúng'):
        e['comment'] = 'Mạch ĐÚNG: đèn sáng (màu gốc + quầng sáng vàng). Mạch sai hoặc còn thiếu đồng hồ / công tắc theo yêu cầu thì đèn KHÔNG sáng, để người chơi không nhìn đèn mà đoán mò.'

# ---------- 3. Đuôi Đóm xanh / đỏ + 4. âm thanh đúng / sai ----------
dau = EE['Đóm thông báo']['events'][0]['events'][1]
dau['events'].insert(0, CM('Kết quả lần bấm Kiểm tra: đuôi Đóm sáng xanh + tiếng "đúng" khi mạch đúng; sáng đỏ + tiếng "sai" khi có lỗi (MauDuoi 1 = xanh, 2 = đỏ).'))
dau['events'].insert(1, EV([I('NumberVariable', 'KiemTraNgam', '=', '0'), I('StringVariable', 'KetQua', '=', '"OK"')],
                           [I('SetNumberVariable', 'MauDuoi', '=', '1'), I('ResetTimer', '', '"duoi"'), AM('dung')]))
dau['events'].insert(2, EV([I('NumberVariable', 'KiemTraNgam', '=', '0'), I('StringVariable', 'KetQua', '!=', '"OK"'),
                            I('StringVariable', 'KetQua', '!=', '"TRONG"')],
                           [I('SetNumberVariable', 'MauDuoi', '=', '2'), I('ResetTimer', '', '"duoi"'), AM('sai')]))
ui = EE['Chuyển động giao diện']['events'][0]['events']
ui += [
    CM('Quầng sáng đuôi Đóm: luôn bám theo đuôi Đóm (khoảng 32% chiều ngang, 80% chiều cao ảnh Đóm). Xanh khi đúng, đỏ khi sai, mờ dần trong 2 giây; bình thường ẩn.'),
    EV([], [I('MettreXY', 'DuoiDom', '=', 'Dom.X() + Dom.Width() * 0.32 - 35', '=', 'Dom.Y() + Dom.Height() * 0.80 - 35'),
            I('Opacity', 'DuoiDom', '=', '255 * clamp(1 - TimerElapsedTime("duoi") / 2, 0, 1) * min(MauDuoi, 1)')]),
    EV([I('NumberVariable', 'MauDuoi', '=', '1')], [I('ChangeColor', 'DuoiDom', '"70;230;110"')]),
    EV([I('NumberVariable', 'MauDuoi', '=', '2')], [I('ChangeColor', 'DuoiDom', '"255;60;50"')]),
]

# ---------- 4. Âm thanh ở các thao tác khác ----------
for x in d['externalEvents']:
    for e in tim(x['events'], lambda e: True):
        acts = e.get('actions', [])
        da_co = any(a['type']['value'] == 'PlaySound' for a in acts)
        if da_co: continue
        if any(a['type']['value'] == 'SetNumberObjectVariable' and a['parameters'][1] == 'Huong' and 'LinhKien.Huong' in a['parameters'][3] for a in acts):
            acts.append(AM('xoay'))
        elif any(a['type']['value'] == 'SetNumberObjectVariable' and a['parameters'][1:4] == ['Bat', '=', '1 - LinhKien.Bat'] for a in acts):
            acts.append(AM('congtac'))
        elif any(a['type']['value'] == 'SetXY' and a['parameters'][2] == '40 + 96 * OThaCot' for a in acts):
            acts.append(AM('dat'))
        elif any(a['type']['value'] == 'Create' and a['parameters'][1] == 'LinhKien' and 'CursorX()' in a['parameters'][2] for a in acts):
            acts.append(AM('nhac'))
        elif any(a['type']['value'] == 'SetStringVariable' and a['parameters'][:3] == ['TrangThaiGame', '=', '"thang"'] for a in acts):
            acts.append(AM('thang'))
        elif any(a['type']['value'] == 'SetNumberVariable' and a['parameters'][:3] == ['SoGoiYDaMo', '+', '1'] for a in acts):
            acts.append(AM('nut'))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 7: kìm kéo thả, đèn, đuôi Đóm, âm thanh')
