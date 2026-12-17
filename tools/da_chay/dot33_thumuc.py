# Đợt 33 (6): đồng bộ danh sách object trong bảng Objects của GDevelop (objectsFolderStructure) với object thật của
# từng scene: bỏ tên object đã xoá (ví dụ TxtDongHo, NutSoTayBang), thêm object mới ở cuối danh sách. Đóng GDevelop trước:
#   python -I -X utf8 tools/da_chay/dot33_thumuc.py
import shutil, sys
sys.path.insert(0, 'tools/da_chay')
from dot31_chung import *

d = load()
shutil.copy(P, '_x/sao_luu/Dom.before-dot33-thumuc.json')


def don(node, co):
    """Bỏ các mục trỏ tới object không còn; trả về tên object còn lại trong cây."""
    con, gap = [], []
    for c in node.get('children', []):
        if 'objectName' in c:
            if c['objectName'] in co:
                con.append(c)
                gap.append(c['objectName'])
        else:
            gap += don(c, co)
            con.append(c)
    node['children'] = con
    return gap


for l in d['layouts']:
    co = [o['name'] for o in l['objects']]
    goc = l.setdefault('objectsFolderStructure', {'folderName': '__ROOT', 'children': []})
    gap = don(goc, set(co))
    them = [n for n in co if n not in gap]
    goc['children'] += [{'objectName': n} for n in them]
    if them or len(gap) != len(co):
        print(l['name'], 'thêm', them)
save(d)
print('xong: đồng bộ danh sách object')
