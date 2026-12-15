# Đợt sửa 5: công tắc người chơi lắp kéo đi được như vật khác; chạm nhanh thì bật/tắt (không xoay).
# Công tắc có sẵn (CoDinh = 1), hoặc lúc đang làm theo lời Đóm bật/tắt, thì bấm là bật/tắt ngay như cũ.
# Xoay công tắc: chuột phải hoặc phím R.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
X = d['externalEvents'][0]['events']
G = {g.get('name'): g for g in X if g.get('name')}


def I(t, *ps, inv=False, sub=None):
    o = {'type': {'value': t}, 'parameters': list(ps)}
    if inv: o['type']['inverted'] = True
    if sub is not None: o['subInstructions'] = sub
    return o


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def OR(*xs): return I('BuiltinCommonInstructions::Or', sub=list(xs))


def co_dk(e, t, *ps):
    return any(c['type']['value'] == t and c['parameters'][:len(ps)] == list(ps) for c in e.get('conditions', []))


def co_hd(e, t, *ps):
    return any(a['type']['value'] == t and a['parameters'][:len(ps)] == list(ps) for a in e.get('actions', []))


keo = G['Kéo thả']['events']
# 1. Bấm công tắc bật/tắt ngay: chỉ với công tắc có sẵn, hoặc khi đang ở bước bật/tắt theo lời Đóm.
bam = [e for e in keo if co_hd(e, 'SetNumberObjectVariable', 'LinhKien', 'Bat', '=', '1 - LinhKien.Bat')][0]
# Hai event riêng (Or trộn điều kiện biến scene với điều kiện object sẽ làm mất danh sách object đã chọn):
# công tắc có sẵn; hoặc công tắc người chơi lắp khi đang ở bước bật/tắt theo lời Đóm.
bam2 = json.loads(json.dumps(bam))
bam['conditions'].append(I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '1'))
bam2['conditions'].insert(0, I('NumberVariable', 'BuocBatTat', '>=', '1'))
bam2['conditions'].append(I('NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0'))
keo.insert(keo.index(bam) + 1, bam2)
i = keo.index(bam)
keo[i - 1]['comment'] = ('Bấm vào công tắc có sẵn (hoặc bất kì công tắc nào khi đang làm theo lời Đóm ở màn 5, 8, 15): bật/tắt ngay. '
                         'Công tắc người chơi tự lắp thì nhấc lên kéo được như vật khác; chạm nhanh vào nó là bật/tắt (xem group Xoay). '
                         'Ở bước bật/tắt theo lời Đóm, mỗi lần bấm mạch tự kiểm tra lại mà không tính lần sai (KiemTraNgam = 1).')
# 2. Nhấc lên: bỏ điều kiện loại trừ công tắc.
nhac = [e for e in keo if co_hd(e, 'SetNumberObjectVariable', 'LinhKien', 'DangBiKeo', '=', '1') and co_dk(e, 'NumberObjectVariable', 'LinhKien', 'CoDinh', '=', '0')][0]
nhac['conditions'] = [c for c in nhac['conditions'] if not (c['type']['value'] == 'StringObjectVariable' and c['parameters'][1:3] == ['Loai', '!='])]
keo[keo.index(nhac) - 1]['comment'] = ('Bấm vào vật có sẵn thì vật lắc nhẹ; bấm vào vật người chơi đã lắp (cả công tắc) thì nhấc lên để kéo đi. '
                                      'CuCot/CuHang nhớ ô cũ để trả về nếu thả sai chỗ. Vật đang đổi sang kí hiệu (BuocBienKiHieu 1, 2) thì chưa nhấc được.')
# 3. Chạm nhanh vào công tắc: bật/tắt (đặt trước event xoay khi chạm).
xoay = G['Xoay']['events']
j = [k for k, e in enumerate(xoay) if co_dk(e, 'NumberObjectVariable', 'LinhKien', 'XoayVat', '=', '1')][0]
xoay.insert(j, EV([I('NumberObjectVariable', 'LinhKien', 'XoayVat', '=', '1'),
                   OR(I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac"'), I('StringObjectVariable', 'LinhKien', 'Loai', '=', '"congtac_kh"'))],
                  [I('SetNumberObjectVariable', 'LinhKien', 'XoayVat', '=', '0'), I('SetNumberObjectVariable', 'LinhKien', 'Bat', '=', '1 - LinhKien.Bat'),
                   I('SetNumberObjectVariable', 'LinhKien', 'CanCapNhat', '=', '1'), I('SetNumberVariable', 'TatDen', '=', '1')]))
xoay.insert(j, CM('Chạm nhanh vào công tắc người chơi đã lắp: bật/tắt chứ không xoay (xoay công tắc bằng chuột phải hoặc phím R).'))

json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong công tắc')
