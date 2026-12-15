# Đợt 22 (ý nhóm 22/11: "bỏ hình ô khóa, chỉ để dây điện các thứ"): tắt ô nền dưới các mảnh trên bảng
# (ô tối có ổ khóa sau mảnh đặt sẵn ở màn 0-3, ô viền xanh nét đứt sau mảnh người chơi lắp). Event chỉ bị TẮT, bật lại được trong GDevelop.
# Ô cấm (ô xám) vẫn giữ. Chạy một lần (đóng GDevelop trước): python -I -X utf8 tools/gd22_bo_o_nen.py
import json, shutil
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
shutil.copy(P, '_x/Dom.before-dot22.json')
NO = next(x for x in d['externalEvents'] if x['name'] == 'Nền ô')['events'][0]['events']
n = 0
for e in NO:
    if e.get('type', '').endswith('ForEach') and e.get('object') == 'LinhKien': e['disabled'] = True; n += 1
    if 'comment' in e and e['comment'].startswith('Mỗi vật trên bảng'):
        e['comment'] = '(Đợt 22: TẮT theo ý nhóm, bảng chỉ còn dây và linh kiện) ' + e['comment']
assert n == 2, n
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đợt 22')
