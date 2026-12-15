# Đợt sửa 6: tách "Man_10_KiemTraMach" (140 event lồng nhau) thành 4 phần theo từng bước, dễ đọc hơn:
#   Kiểm tra mạch - Bắt đầu   : xoá kết quả cũ, đặt các biến về 0, kiểm tra riêng màn 1, 2, đếm vật người chơi.
#   Kiểm tra mạch - Đi dây chính   : tìm cực + của nguồn rồi đi dọc dây chính (vòng While).
#   Kiểm tra mạch - Nhánh đo  : đi đường vòng (nhánh đo) giữa hai điểm rẽ.
#   Kiểm tra mạch - Kết luận  : chọn mã KetQua theo thứ tự ưu tiên.
# Cả 4 phần chỉ chạy khi DangKiemTra = 1 (phần "Bắt đầu" bật cờ, phần "Kết luận" tắt cờ), nên vẫn chạy trong cùng một khung hình như trước.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
EE = {x['name']: x for x in d['externalEvents']}
LV = [l for l in d['layouts'] if l['name'].startswith('Level')]


def I(t, *ps):
    return {'type': {'value': t}, 'parameters': list(ps)}


def EV(cond=(), act=(), sub=()):
    return {'type': 'BuiltinCommonInstructions::Standard', 'conditions': list(cond), 'actions': list(act), 'events': list(sub)}


def CM(t):
    return {'type': 'BuiltinCommonInstructions::Comment', 'color': {'b': 196, 'g': 243, 'r': 255, 'textB': 0, 'textG': 0, 'textR': 0}, 'comment': t}


def GROUP(name, evs):
    return {'colorB': 176, 'colorG': 104, 'colorR': 74, 'creationTime': 0, 'name': name, 'source': '', 'type': 'BuiltinCommonInstructions::Group', 'events': evs}


DANG = I('NumberVariable', 'DangKiemTra', '=', '1')

for l in LV:
    if not any(v['name'] == 'DangKiemTra' for v in l['variables']):
        l['variables'].append({'name': 'DangKiemTra', 'type': 'number', 'value': 0})

g = EE['Man_10_KiemTraMach']['events'][0]
tieu_de, goc = g['events'][0], g['events'][1]           # comment + event "bấm Kiểm tra / kiểm tra ngầm"
sub = goc['events']
i_di = [k for k, e in enumerate(sub) if e.get('conditions') and e['conditions'][0]['parameters'][:3] == ['KetQua', '=', '""']][0]
di = sub[i_di]                                           # event "KetQua rỗng" chứa cả đi mạch chính + nhánh + kết luận
cuoi = sub[i_di + 1:]                                    # "HienKetQua = 1"
dau = sub[:i_di - 1]                                     # đếm vật, màn 1, màn 2
cmt_di = sub[i_di - 1]

dd = di['events']
i_nh = [k for k, e in enumerate(dd) if e['type'].endswith('Comment') and e['comment'].startswith('Đi nhánh đo')][0]
i_kl = [k for k, e in enumerate(dd) if e['type'].endswith('Comment') and e['comment'].startswith('Chọn mã kết quả')][0]
phan_di, phan_nhanh, phan_kl = dd[:i_nh], dd[i_nh:i_kl], dd[i_kl:]

# a. Bắt đầu
goc['events'] = dau
goc['actions'].append(I('SetNumberVariable', 'DangKiemTra', '=', '1'))
a = [GROUP('Kiểm tra mạch 1: bắt đầu', [
    tieu_de,
    CM('Bước 1 (khi bấm Kiểm tra hoặc khi mạch vừa thay đổi): đặt lại mọi biến của lần kiểm tra trước, bật DangKiemTra = 1 để 3 bước sau chạy tiếp '
       'ngay trong khung hình này. Màn 1 và màn 2 có cách kiểm tra riêng nên làm luôn ở đây.'),
    goc])]
# b. Đi mạch chính
b = [GROUP('Kiểm tra mạch 2: đi dọc dây chính', [
    CM('Bước 2: chỉ chạy khi chưa có kết quả (KetQua rỗng). ' + cmt_di['comment']),
    EV([DANG, I('StringVariable', 'KetQua', '=', '""')], di['actions'], phan_di)])]
# c. Nhánh đo
c = [GROUP('Kiểm tra mạch 3: đi đường vòng (nhánh đo)', [
    CM('Bước 3: chỉ chạy khi chưa có kết quả và mạch chính đã kín.'),
    EV([DANG, I('StringVariable', 'KetQua', '=', '""')], [], phan_nhanh)])]
# d. Kết luận
d_ = [GROUP('Kiểm tra mạch 4: kết luận', [
    CM('Bước 4: chọn mã KetQua từ những gì đã ghi nhận ở bước 2, 3 (xem bảng mã ở Đóm thông báo), rồi tắt DangKiemTra.'),
    EV([DANG], [I('SetNumberVariable', 'DangKiemTra', '=', '0')],
       [EV([I('StringVariable', 'KetQua', '=', '""')], [], phan_kl)] + cuoi)])]
assert not di.get('conditions')[1:], 'event đi mạch có thêm điều kiện ngoài KetQua'

ten = [('Kiểm tra mạch - Bắt đầu', a), ('Kiểm tra mạch - Đi dây chính', b), ('Kiểm tra mạch - Nhánh đo', c), ('Kiểm tra mạch - Kết luận', d_)]
vi_tri = d['externalEvents'].index(EE['Man_10_KiemTraMach'])
d['externalEvents'][vi_tri:vi_tri + 1] = [{'associatedLayout': 'Level1', 'lastChangeTimeStamp': 0, 'name': n, 'events': e} for n, e in ten]

# Mục lục: thay Link Man_10 bằng 4 link.
ml = EE['Sự kiện chung các màn']['events']
k = [i for i, e in enumerate(ml) if e.get('target') == 'Man_10_KiemTraMach'][0]
mo_ta = ['Kiểm tra mạch, bước 1: đặt lại biến, kiểm tra riêng màn 1, 2.', 'Kiểm tra mạch, bước 2: đi dọc dây từ cực + của nguồn.',
         'Kiểm tra mạch, bước 3: đi đường vòng (nhánh đo) có vôn kế.', 'Kiểm tra mạch, bước 4: chọn mã kết quả.']
moi = []
for (n, _), m in zip(ten, mo_ta):
    moi.append(CM(f'{n}: {m}'))
    moi.append({'type': 'BuiltinCommonInstructions::Link', 'include': {'includeConfig': 0}, 'target': n})
ml[k - 1:k + 1] = moi
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã tách kiểm tra mạch')
