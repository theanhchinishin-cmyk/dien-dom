# Đợt sửa 6: thống nhất font với nhóm.
#   Font của nhóm (Grian, trong Game II_ Điện Đóm/Asset/Font) dùng cho MỌI chữ ngắn: tiêu đề, tên màn, nhãn, số,
#   chữ dưới khay, bản đồ, tab sổ tay, số đo trên đồng hồ.
#   Lexend chỉ dùng cho đoạn chữ dài cần đọc kĩ: lời Đóm (bóng thoại), sổ tay, mục sổ tay trên bảng thắng.
#   (Lỗi giãn chữ "trê n" của Grian đã sửa trong Font_Grian_sua.otf, xem gd6_sua_font.py.)
# Grian thiếu vài kí tự (· − ⊕ ⊖ → …), nên chữ hiển thị bằng Grian không được chứa chúng.
import json

P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
GRIAN = 'assets/fonts/Font_Grian_sua.otf'

# (scene, object) -> cỡ chữ mới (None = giữ cỡ cũ)
CHUYEN = {
    'ChonLevel': {'TxtBanDo': 22, 'TxtSoChang': 16, 'TxtTenChang': 21, 'TxtSaoChang': 15, 'TxtSoMan': 16, 'TxtTongSao': 18, 'TxtBangChang': 16},
    'LEVEL': {'TxtBaiHoc': 15, 'TxtNhiemVu': 18, 'TxtKhay': 15, 'TxtKim': 15, 'TxtSoDo': 19, 'TxtCucHop': 28},
}
for l in d['layouts']:
    bang = CHUYEN.get(l['name']) or (CHUYEN['LEVEL'] if l['name'].startswith('Level') else None)
    if not bang: continue
    for o in l['objects']:
        if o['name'] in bang:
            c = o['content']
            c['font'] = GRIAN; o['font'] = GRIAN
            if bang[o['name']]:
                c['characterSize'] = bang[o['name']]; o['characterSize'] = bang[o['name']]
            c['bold'] = False; o['bold'] = False  # Grian vốn đã đậm; bật bold sẽ bị nhoè


# Chữ hiển thị bằng Grian: thay kí tự Grian không có.
def thay(s):
    return s.replace('·', '-').replace('−', '-').replace('→', '>')


for x in d['externalEvents']:
    def walk(evs):
        for e in evs:
            for a in e.get('actions', []):
                if a['type']['value'] == 'TextObject::String' and a['parameters'][0] in ('TxtKhay', 'TxtBangChang', 'TxtNhiemVu', 'TxtCucHop', 'TxtSoDo'):
                    a['parameters'][2] = thay(a['parameters'][2])
            walk(e.get('events', []))
    walk(x['events'])
for l in d['layouts']:
    def walk(evs):
        for e in evs:
            for a in e.get('actions', []):
                if a['type']['value'] == 'TextObject::String' and a['parameters'][0] in ('TxtBangChang', 'TxtSaoChang', 'TxtTongSao', 'TxtSoChang', 'TxtTenChang'):
                    a['parameters'][2] = thay(a['parameters'][2])
            walk(e.get('events', []))
    walk(l['events'])
# Nhiệm vụ (DuLieuLevel) cũng hiển thị bằng Grian.
dl = [v for v in d['variables'] if v['name'] == 'DuLieuLevel'][0]
for c in dl['children']:
    for k in c['children']:
        if k['name'] in ('NhiemVu', 'Ten', 'BaiHoc') and isinstance(k.get('value'), str):
            k['value'] = thay(k['value'])
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong font')
