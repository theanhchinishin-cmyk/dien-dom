# Đợt 32 (2): bớt lồng event ở hai chỗ sâu nhất (7 tầng -> 5 tầng), cách chạy giữ nguyên (đóng GDevelop trước):
#   python -I -X utf8 tools/da_chay/dot32_bot_long.py
# 1. "Kiểm tra mạch - Kết luận": bỏ event cha "KetQua = rỗng" (luôn đúng vì bước 1 vừa xoá KetQua), chia thành 3 phần cùng cấp:
#    mạch chưa kín / mạch kín / bảng trống + ô nháy đỏ (phần cuối tắt DangKiemTra).
# 2. "Nút bấm", nút Gợi ý: tách thành 2 event "đã dùng gợi ý rồi" và "chưa dùng"; 2 điều kiện lọc (không phải ô khoá,
#    ô nằm trước ô sai đã thấy) chuyển xuống thẳng từng luật thay cho một event cha riêng.
import copy, json, shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
KL = ext(d, 'Kiểm tra mạch - Kết luận')
NB = ext(d, 'Nút bấm')


def sau(evs, k=0):
    return max([k] + [sau(e.get('events', []), k + 1) for e in evs])


assert sau(KL) == 7 and sau(NB) == 7, 'script này đã chạy rồi'
shutil.copy(P, '_x/sao_luu/Dom.before-dot32-botlong.json')
la_cm = lambda e: e['type'] == 'BuiltinCommonInstructions::Comment'

# ---------- 1. Kết luận ----------
G = KL[0]
assert G['type'] == 'BuiltinCommonInstructions::Group' and len(G['events']) == 2
cm0, cha = G['events']
assert ren(cha) == 'NumberVariable(DangKiemTra, =, 1) -> SetNumberVariable(DangKiemTra, =, 0)', ren(cha)
rong, cm_o, o_loi, hien = cha['events']
assert ren(rong) == 'StringVariable(KetQua, =, "") -> ' and la_cm(cm_o) and ren(hien) == ' -> SetNumberVariable(HienKetQua, =, 1)'
cm_ut, thua, e8, e1, kin, trong = rong['events']
assert ren(kin) == 'StringVariable(TrangThaiDi, =, "kin") -> ' and 'SoVatNguoiChoi, =, 0' in ren(trong)
DK = C('NumberVariable', 'DangKiemTra', '=', '1')
cm0['comment'] = ('Bước 3: chọn mã KetQua từ những gì bước 2 ghi nhận (xem BẢNG MÃ KẾT QUẢ). Ba phần dưới đây chỉ chạy khi đang kiểm tra '
                  '(DangKiemTra = 1, KetQua vừa được xoá trắng ở bước 1): (a) mạch chưa kín, (b) mạch kín, (c) bảng trống và ô nháy đỏ; '
                  'phần (c) tắt DangKiemTra.')
G['events'] = [
    cm0,
    E([copy.deepcopy(DK)], [], [cm_ut, thua, e8, e1]),
    CM('(b) Mạch kín (TrangThaiDi = "kin"): xét từng lỗi theo thứ tự bên dưới, gặp lỗi đầu tiên thì dừng (các event sau thấy KetQua đã có mã).'),
    E([copy.deepcopy(DK), C('StringVariable', 'TrangThaiDi', '=', '"kin"')], [], kin['events']),
    CM('(c) Bảng còn trống (người chơi chưa lắp món nào) thì báo TRONG thay cho mọi mã ở trên. Sau đó chọn ô nháy đỏ, '
       'bật HienKetQua để Đóm nói kết quả, và tắt DangKiemTra.'),
    E([copy.deepcopy(DK)], [A('SetNumberVariable', 'DangKiemTra', '=', '0')], [trong, cm_o, o_loi, hien]),
]
cm_ut['comment'] = '(a) ' + cm_ut['comment']

# ---------- 2. Nút Gợi ý ----------
NG = NB[0]
bam = next(e for e in NG['events'] if 'IsCursorOnObject(NutGoiY' in ren(e))
assert not bam['actions'] and len(bam['events']) == 3
cm_g, roi, chua = bam['events']
assert la_cm(cm_g) and ren(roi).startswith('NumberVariable(SoGoiYDaDung, >=, 1) ->') and ren(chua) == 'NumberVariable(SoGoiYDaDung, =, 0) -> '
e_roi = E(copy.deepcopy(bam['conditions']) + roi['conditions'], roi['actions'])
e_chua = E(copy.deepcopy(bam['conditions']) + chua['conditions'], [], chua['events'])
i = next(i for i, e in enumerate(NG['events']) if e is bam)
NG['events'][i:i + 1] = [cm_g, e_roi, e_chua]

lap = next(e for e in e_chua['events'] if e['type'] == 'BuiltinCommonInstructions::Repeat')
chon = lap['events'][0]
assert 'NumberObjectVariable(LinhKien, Cot, =, DuLieuLevel[MaMan].DapAn[DemDapAn].Cot)' in ren(chon) and len(chon['events']) == 1
loc = chon['events'][0]
assert not loc['actions'] and len(loc['conditions']) == 2
khoa, truoc = loc['conditions']
assert ins(khoa) == 'StringObjectVariable(LinhKien, Loai, !=, "o_khoa")' and ', <, GoiYSo)' in ins(truoc)
for e in loc['events']:
    if la_cm(e):
        continue
    co = [ins(c) for c in e['conditions']]
    if ins(truoc) not in co:
        e['conditions'].append(copy.deepcopy(truoc))
    # Đáp án không có ô khoá (o_khoa), nên luật nào đã đòi "cùng loại với đáp án" hoặc "là công tắc" thì không cần thêm điều kiện ô khoá.
    if not any(x in ' '.join(co) for x in ('Loai, =, DuLieuLevel', 'Loai, =, "congtac"')):
        e['conditions'].insert(0, copy.deepcopy(khoa))
chon['events'] = loc['events']
for c in chon['events']:
    if la_cm(c) and c['comment'] == 'Món khác loại với đáp án':
        c['comment'] = ('Ô có món của người chơi. Mỗi luật chỉ xét ô nằm trước ô sai đã thấy (số ô < GoiYSo). '
                        'Món khác loại với đáp án (ô khoá thì bỏ qua):')
        break
else:
    raise AssertionError('không thấy chú thích "Món khác loại"')
cm_g['comment'] += (' Hai event dưới: bấm khi đã dùng gợi ý rồi thì Đóm nhắc; bấm khi chưa dùng thì tìm ô sai đầu tiên.')

assert sau(KL) == 5 and sau(NB) == 5, (sau(KL), sau(NB))
save(d)
print('xong, Kết luận sâu', sau(KL), '| Nút bấm sâu', sau(NB))
