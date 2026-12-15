# Đợt sửa 5, phần gameplay (theo báo cáo game master):
#  1. Sao: Làm lại không xoá số lần sai / gợi ý của màn (biến toàn cục); bấm Kiểm tra khi chưa lắp gì không tính sai.
#  2. Xoay: bấm nhanh (chạm) vào vật đã lắp cũng xoay được, không chỉ chuột phải / R; chú thích cách xoay dưới bảng.
#  3. Màn 10: phải có công tắc (CanCongTac = 1) để không thay công tắc bằng dây.
#  4. Số đo vôn kế: hộp 3 pin = 4,5 V, vôn kế đo hai đầu đèn hiện 4,5 V.
#  5. Lời báo lỗi: tách "chưa có nguồn" khỏi E8 "mạch kín rồi nhưng..."; giải thích chập mạch rõ hơn.
#  6. Đèn tự sáng ngay khi mạch kín (kiểm tra ngầm sau mỗi thay đổi), thắng và tính sai vẫn chỉ khi bấm Kiểm tra.
#  7. Ô lỗi nháy 2,5 giây; phím test chỉ chạy khi CheDoTest = 1; lời Đóm màn 5, 9, 15 riêng.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X if g.get('name')}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=(), loai='Standard', **kw):
    e = {'type': 'BuiltinCommonInstructions::' + loai, 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}
    e.update(kw)
    return e


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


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


def thay_chu(evs, cu, moi):
    n = 0
    for e in tim(evs, lambda e: True):
        for a in e.get('actions', []):
            for k, p in enumerate(a['parameters']):
                if cu in p:
                    a['parameters'][k] = p.replace(cu, moi); n += 1
    return n


# ---------- Biến mới ----------
for n, v in [('SaiTichLuy', 0), ('GoiYTichLuy', 0), ('ManTichLuy', 0)]:
    if not any(x['name'] == n for x in d['variables']):
        d['variables'].append({'name': n, 'type': 'number', 'value': v})
for l in LV:
    for n, t, v in [('ChuotBamVatX', 'number', 0), ('ChuotBamVatY', 'number', 0), ('KiemTraTuDong', 'number', 0)]:
        if not any(x['name'] == n for x in l['variables']):
            l['variables'].append({'name': n, 'type': t, 'value': v})

# ---------- 1. Sao không bị xoá khi Làm lại ----------
kt = G['Khởi tạo']['events'][1]
kt['events'].insert(0, CM('Số lần sai và số gợi ý đã dùng lưu ở biến toàn cục (SaiTichLuy, GoiYTichLuy) của màn ManTichLuy, nên bấm Làm lại không xoá được. '
                          'Vào màn khác (hoặc vừa thắng xong) thì đếm lại từ 0.'))
kt['events'].insert(1, EV([I('NumberVariable', 'ManTichLuy', '!=', 'LevelHienTai')],
                          [I('SetNumberVariable', 'ManTichLuy', '=', 'LevelHienTai'), I('SetNumberVariable', 'SaiTichLuy', '=', '0'),
                           I('SetNumberVariable', 'GoiYTichLuy', '=', '0')]))
kt['events'].insert(2, EV([], [I('SetNumberVariable', 'SoLanSai', '=', 'SaiTichLuy'), I('SetNumberVariable', 'SoGoiYDaDung', '=', 'GoiYTichLuy')]))

goiy = tim(X, lambda e: co_hd(e, 'SetNumberVariable', 'SoGoiYDaDung', '=', 'SoGoiYDaMo'))[0]
goiy['actions'][-1] = I('SetNumberVariable', 'SoGoiYDaDung', '=', 'max(SoGoiYDaDung, SoGoiYDaMo)')
goiy['actions'].append(I('SetNumberVariable', 'GoiYTichLuy', '=', 'SoGoiYDaDung'))

tb = G['Thông báo kết quả']['events'][1]['events']
dem = [e for e in tb if co_hd(e, 'SetNumberVariable', 'SoLanSai', '+', '1')][0]
dem['conditions'] += [I('StringVariable', 'KetQua', '!=', '"TRONG"')]
dem['actions'].append(I('SetNumberVariable', 'SaiTichLuy', '=', 'SoLanSai'))
for e in tb:
    if e['type'].endswith('Comment') and e['comment'].startswith('Đếm số lần sai'):
        e['comment'] = 'Đếm số lần sai (không tính khi chỉ quên bật công tắc, hoặc khi chưa lắp gì lên bảng). SaiTichLuy giữ lại số này nếu bấm Làm lại.'
thang = G['Thắng']['events'][1]
thang['actions'].append(I('SetNumberVariable', 'ManTichLuy', '=', '0'))

# Kiểm tra khi chưa lắp vật nào (màn có ô cần lắp hoặc bảng trống): mã TRONG, không tính sai.
km = G['Kiểm tra mạch']['events'][1]
km['events'].insert(0, CM('Chưa lắp vật nào của người chơi lên bảng (mọi LinhKien đều có sẵn) → TRONG: Đóm nhắc, không tính là sai.'))
km['events'].insert(1, EV([], [I('SetNumberVariable', 'SoVatNguoiChoi', '=', '0')],
                     [EV([I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')], [I('SetNumberVariable', 'SoVatNguoiChoi', '=', 'Count(LinhKien)')])]))
for l in LV:
    if not any(x['name'] == 'SoVatNguoiChoi' for x in l['variables']):
        l['variables'].append({'name': 'SoVatNguoiChoi', 'type': 'number', 'value': 0})
# Đặt TRONG ở cuối phần chọn mã (trước "Màn 5: ... THIEU_CONGTAC"): ghi đè mọi mã khi chưa có vật nào.
duong = tim([km], lambda e: co_hd(e, 'SetStringVariable', 'KetQua', '=', '"THIEU_CONGTAC"'))[0]
cha = tim([km], lambda e: duong in e.get('events', []))[0]
cha['events'].append(EV([I('NumberVariable', 'SoVatNguoiChoi', '=', '0'), I('NumberVariable', 'BuocBatTat', '=', '0'),
                         I('NumberVariable', 'LevelHienTai', '!=', '10')],
                        [I('SetStringVariable', 'KetQua', '=', '"TRONG"')]))
i = [k for k, e in enumerate(tb) if co_dk(e, 'StringVariable', 'KetQua', '=', '"E1"')][0]
tb.insert(i, EV([I('NumberVariable', 'KiemTraNgam', '=', '0'), I('StringVariable', 'KetQua', '=', '"TRONG"')],
                [I('TextObject::String', 'TxtThoai', '=', '"Cậu chưa lắp gì cả. Kéo một dụng cụ từ khay lên bảng mạch trước nhé."')]))

# ---------- 2. Bấm nhanh (chạm) vào vật đã lắp thì xoay ----------
keo = G['Kéo thả']['events']
nhac = [e for e in keo if co_hd(e, 'SetNumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1') and co_dk(e, 'NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')][0]
nhac['actions'] += [I('SetNumberVariable', 'ChuotBamVatX', '=', 'CursorX()'), I('SetNumberVariable', 'ChuotBamVatY', '=', 'CursorY()')]
tha = [e for e in keo if co_dk(e, 'NumberVariable', 'DangKeo', '=', '1') and co_dk(e, 'MouseButtonPressed', '', 'Left')][0]
ve_cho_cu = [e for e in tha['events'] if co_dk(e, 'NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1')][0]
# Thả lại chính chỗ cũ và chuột gần như không đi: coi là "chạm" → xoay (nhánh trả về chỗ cũ chạy vì ô cũ bị chiếm bởi... chính nó đã rời đi).
tha['events'].insert(0, CM('Chạm nhanh vào vật đã lắp (bấm rồi thả, chuột đi chưa tới 12px) thì xoay vật 90°, dùng được cả trên màn hình cảm ứng. '
                           'XoayVat = 1 báo cho group Xoay xử lý sau khi vật đã được đặt lại vào ô cũ.'))
tha['events'].insert(1, EV([I('NumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1'), I('NumberObjectVariable', 'LinhKien', 'LayTuKhay', '=', '0'),
                            I('BuiltinCommonInstructions::CompareNumbers', 'DistanceBetweenPositions(ChuotBamVatX, ChuotBamVatY, CursorX(), CursorY())', '<', '12')],
                           [I('SetNumberObjectVariable', 'LinhKien', 'XoayVat', '=', '1')]))
for l in LV:
    for o in l['objects']:
        if o['name'] == 'LinhKien' and not any(v['name'] == 'XoayVat' for v in o['variables']):
            o['variables'].append({'name': 'XoayVat', 'type': 'number', 'value': 0})
xoay = G['Xoay']['events'][1]
xoay['conditions'][3] = OR(I('MouseButtonReleased', '', 'Right'), I('KeyReleased', '', 'r'))
# Event xoay riêng cho "chạm": dùng lại các nhánh xoay của 6.1 (bỏ nhánh "có sẵn").
cham = json.loads(json.dumps(xoay))
cham['conditions'] = [I('NumberObjectVariable', 'LinhKien', 'XoayVat', '=', '1')]
cham['actions'] = [I('SetNumberObjectVariable', 'LinhKien', 'XoayVat', '=', '0')]
cham['events'] = [e for e in cham['events'] if not co_dk(e, 'NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1')]
G['Xoay']['events'].append(CM('Xoay khi chạm nhanh (XoayVat = 1, do group Kéo thả đặt khi thả vật lại đúng chỗ cũ).'))
G['Xoay']['events'].append(cham)
G['Xoay']['events'][0]['comment'] = ('Xoay vật đã lắp 90°: chạm nhanh vào vật, hoặc bấm chuột phải, hoặc rê chuột lên rồi bấm phím R. '
                                    'Dây thẳng, đèn, công tắc có 2 hướng; dây góc, pin, nguồn và đồng hồ có 4 hướng.')
thay_chu(X, 'Pin đang nằm ngang nên không chạm hai đầu dây. Bấm chuột phải để xoay.', 'Pin đang nằm ngang nên không chạm hai đầu dây. Chạm nhanh vào pin để xoay.')

# ---------- 3, 4, 7: dữ liệu màn ----------
dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
M = {c['name']: {x['name']: x for x in c['children']} for c in dl['children']}
M['L10']['CanCongTac']['value'] = 1
M['L1']['GoiY3']['value'] = 'Kéo Pin vào ô trống, rồi chạm nhanh vào pin để xoay cho đứng dọc.'
M['L1']['MoDau']['value'] = 'Bão làm cả làng mất điện. Kéo thứ làm đèn sáng được vào ô trống nhé. Chạm nhanh vào vật để xoay nó.'
M['L5']['YeuCauTat']['value'] = 'Sáng quá, tớ chói mắt. Cậu tắt đèn giúp tớ nhé!'
M['L9']['MoDau']['value'] = 'Lần này bác để cậu tự vẽ mạch từ đầu. Dây có hạn, tính trước rồi hãy lắp nhé!'
M['L13']['SoTayNoiDung']['value'] = 'Vôn kế đo hiệu điện thế, đơn vị vôn (V). Vôn kế mắc song song với bóng đèn, chốt + nối về phía cực + của nguồn. Ba pin 1,5 V nối tiếp cho 4,5 V.'
M['L15']['SoTayNoiDung']['value'] = 'Khi công tắc mở, mạch hở, không có dòng điện chạy qua: ampe kế chỉ 0 A, vôn kế ở hai đầu đèn cũng chỉ 0 V.'
thay_chu(X, '"3 V"', '"4,5 V"')
for e in tim(X, lambda e: e['type'].endswith('Comment')):
    e['comment'] = e['comment'].replace('vôn kế hiện 3 V', 'vôn kế hiện 4,5 V (ba pin 1,5 V)')

# ---------- 5. Lời báo lỗi ----------
thay_chu(X, '"Mạch kín rồi nhưng không có nguồn điện, đèn không thể sáng."', '"Mạch chưa có nguồn điện nên đèn không thể sáng. Cần pin hoặc nguồn."')
thay_chu(X, '"Dòng điện đi tắt, không qua đèn. Như vậy là chập mạch, rất nguy hiểm!"',
         '"Có đoạn dây nối thẳng hai cực nguồn hoặc hai đầu đèn, dòng điện đi tắt không qua đèn. Đó là chập mạch (đoản mạch), dây nóng lên rất nguy hiểm!"')

# ---------- 6. Đèn tự sáng khi mạch kín ----------
den = G['Đèn']['events']
den.insert(1, CM('Mỗi khi mạch thay đổi (TatDen = 1, do đặt / xoay / gỡ / bật tắt), tự kiểm tra ngầm (KiemTraTuDong = 1): mạch kín thì đèn sáng ngay. '
                 'Kiểm tra ngầm (KiemTraNgam = 1) không nói, không tính sai, không thắng; muốn thắng vẫn phải bấm Kiểm tra.'))
den.insert(2, EV([I('NumberVariable', 'TatDen', '=', '1'), I('StringVariable', 'TrangThaiGame', '=', '"choi"'), I('NumberVariable', 'DangKeo', '=', '0'),
                  I('NumberVariable', 'YeuCauKiemTra', '=', '0')],
                 [I('SetNumberVariable', 'KiemTraTuDong', '=', '1')]))
km_dau = G['Kiểm tra mạch']['events'][1]
km_dau['conditions'] = [OR(I('NumberVariable', 'YeuCauKiemTra', '=', '1'), I('NumberVariable', 'KiemTraTuDong', '=', '1'))]
i = [k for k, a in enumerate(km_dau['actions']) if a['parameters'][:1] == ['YeuCauKiemTra']][0]
km_dau['actions'].insert(i, I('SetNumberVariable', 'KiemTraNgam', '=', 'max(KiemTraNgam, KiemTraTuDong * (1 - YeuCauKiemTra))'))
km_dau['actions'].append(I('SetNumberVariable', 'KiemTraTuDong', '=', '0'))
# Kiểm tra ngầm tự động không được làm thay đổi bước bật/tắt của Đóm (chỉ bấm công tắc mới tính).
for e in tb:
    if co_dk(e, 'NumberVariable', 'KiemTraNgam', '=', '1') and (co_dk(e, 'NumberVariable', 'BuocBatTat', '=', '1') or co_dk(e, 'NumberVariable', 'BuocBatTat', '=', '2')):
        e['conditions'].append(I('NumberVariable', 'TuCongTac', '=', '1'))
bat = tim(G['Kéo thả']['events'], lambda e: co_hd(e, 'SetNumberVariable', 'KiemTraNgam', '=', '1'))[0]
bat['actions'].append(I('SetNumberVariable', 'TuCongTac', '=', '1'))
xoa_cuoi = [e for e in tb if co_hd(e, 'SetNumberVariable', 'KiemTraNgam', '=', '0') and not e.get('conditions')][0]
xoa_cuoi['actions'].append(I('SetNumberVariable', 'TuCongTac', '=', '0'))
for l in LV:
    if not any(x['name'] == 'TuCongTac' for x in l['variables']):
        l['variables'].append({'name': 'TuCongTac', 'type': 'number', 'value': 0})
# Viền đỏ ô lỗi chỉ hiện khi bấm Kiểm tra (đã có điều kiện KiemTraNgam = 0).

# ---------- 7. Ô lỗi nháy lâu hơn; phím test ----------
for e in tim(X, lambda e: co_dk(e, 'CompareObjectTimer', 'VienLoi', '"song"', '>', '1')):
    for c in e['conditions']:
        if c['type']['value'] == 'CompareObjectTimer': c['parameters'][3] = '2.5'
for e in tim(G['Phím test']['events'], lambda e: True):
    for c in e.get('conditions', []):
        if c['type']['value'] == 'BuiltinCommonInstructions::Or' and any(s['type']['value'] == 'SystemInfo::IsPreview' for s in c.get('subInstructions', [])):
            c['type']['value'] = 'NumberVariable'; c['parameters'] = ['CheDoTest', '=', '1']; c.pop('subInstructions', None)
G['Phím test']['events'][0]['comment'] = G['Phím test']['events'][0]['comment'].replace('(chỉ chạy trong Preview hoặc khi CheDoTest = 1)', '(chỉ chạy khi biến toàn cục CheDoTest = 1; đặt CheDoTest = 1 trong Preview để thử)')

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong gameplay')

# Chỉ đổi sang kí hiệu "khi thắng" lúc đã thắng thật (kiểm tra ngầm cũng có thể ra OK).
# (đã áp trực tiếp bằng lệnh một lần; ghi lại ở đây để biết)
