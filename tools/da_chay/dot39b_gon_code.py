# Đợt 39b (21/12): gọn code, game chạy y hệt (người dùng duyệt: giữ nguyên object riêng từng màn; tài nguyên thừa
#   bỏ khỏi danh sách nhưng giữ file trong assets/).
#   - bỏ object BongGoiY (bóng mảnh đúng của gợi ý cũ, trước đợt 38): có trong 20 màn nhưng không event nào tạo ra nó,
#     chỉ còn event "Đồng hồ" xoá nó sau 2,2 giây
#   - bỏ khỏi danh sách tài nguyên các hình / video không object, event hay cài đặt nào dùng tới (bản đồ cũ, nút tạm,
#     nền cũ...), để bản xuất nhẹ hơn. File gốc vẫn nằm trong assets/.
# Đóng GDevelop trước khi chạy. Sao lưu: _x/sao_luu/Dom.before-dot39b.json.
# Chạy: python -I -X utf8 tools/da_chay/dot39b_gon_code.py
import json, os, shutil

F = 'Đóm.json'
d = json.load(open(F, encoding='utf8'))
shutil.copyfile(F, '_x/sao_luu/Dom.before-dot39b.json')


def ext(n): return next(x for x in d['externalEvents'] if x['name'] == n)['events']

# --- 1. BongGoiY ---
DH = ext('Đồng hồ')
assert DH[7]['comment'].startswith('Bóng mảnh đúng của Gợi ý') and DH[8]['actions'][0]['parameters'][0] == 'BongGoiY'
del DH[7:9]
S = ext('Sự kiện chung các màn')
c = next(e for e in S if e.get('comment', '').startswith('Đồng hồ: đếm giờ cho ★2'))
assert ', tắt bóng gợi ý' in c['comment']; c['comment'] = c['comment'].replace(', tắt bóng gợi ý', '')


def bo_khoi_thu_muc(nut):
    nut['children'] = [x for x in nut.get('children', []) if x.get('objectName') != 'BongGoiY']
    for x in nut['children']:
        if 'children' in x: bo_khoi_thu_muc(x)


n = 0
for l in d['layouts']:
    truoc = len(l['objects'])
    l['objects'] = [o for o in l['objects'] if o['name'] != 'BongGoiY']
    n += truoc - len(l['objects'])
    bo_khoi_thu_muc(l['objectsFolderStructure'])
    for g in l.get('objectsGroups', []): g['objects'] = [o for o in g['objects'] if o['name'] != 'BongGoiY']
    assert 'BongGoiY' not in json.dumps(l, ensure_ascii=False)
print('1. bỏ BongGoiY ở', n, 'màn')

# --- 2. tài nguyên không dùng ---
R = d['resources']['resources']
con_lai = json.dumps({k: v for k, v in d.items() if k != 'resources'}, ensure_ascii=False)
bo = [r for r in R if r['name'] not in con_lai]
d['resources']['resources'] = [r for r in R if r['name'] in con_lai]
kb = sum(os.path.getsize(r['file']) for r in bo if os.path.exists(r['file'])) // 1024
print('2. bỏ', len(bo), 'tài nguyên khỏi danh sách (%d KB), còn' % kb, len(d['resources']['resources']))
open('_x/sao_luu/dot39b_tai_nguyen_da_bo.json', 'w', encoding='utf8').write(json.dumps(bo, ensure_ascii=False, indent=1))

raw = json.dumps(d, ensure_ascii=False, indent=2)
assert 'BongGoiY' not in raw
open(F, 'w', encoding='utf8', newline='\r\n').write(raw)
print('đã ghi', F)
