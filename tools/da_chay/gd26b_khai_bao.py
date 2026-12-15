# Đợt 26b: khai báo các biến mới của đợt 26 (GDevelop 5.6 chỉ đọc / ghi được biến scene đã khai báo trong scene).
#  - biến scene trong Level1..20 và HuongDan; biến object OKhay (Huong, ViTri, DangChon) và LinhKien (QuaMach, đợt 25).
# Chạy sau tools/gd26_final.py (đóng GDevelop trước): python -I -X utf8 tools/gd26b_khai_bao.py
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
SO = ['ThoiGianChoi', 'HetGio', 'BangOff', 'SoViTri', 'ThoiGianMuc', 'CoKim', 'BangChuyen', 'BangVoTan', 'DemNguoc', 'DemBang', 'DaiBang',
      'HuongDangKeo', 'DemDat', 'GoiYTimThay', 'GoiYCot', 'GoiYHang']
CHU = ['KhongXoay', 'DungHet', 'TheGioiThieu', 'TenConLai', 'GoiYCau', 'GoiYAnh']
OBJ = {'OKhay': ['Huong', 'ViTri', 'DangChon'], 'LinhKien': ['QuaMach']}
n = 0
for L in d['layouts']:
    if not (L['name'].startswith('Level') or L['name'] == 'HuongDan'): continue
    co = {v['name'] for v in L['variables']}
    for t in SO:
        if t not in co: L['variables'].append({'name': t, 'type': 'number', 'value': 0}); n += 1
    for t in CHU:
        if t not in co: L['variables'].append({'name': t, 'type': 'string', 'value': ''}); n += 1
    if 'SoTrenBang' not in co: L['variables'].append({'name': 'SoTrenBang', 'type': 'structure', 'children': []}); n += 1
    for o in L['objects']:
        for t in OBJ.get(o['name'], []):
            if not any(v['name'] == t for v in o.get('variables', [])): o.setdefault('variables', []).append({'name': t, 'type': 'number', 'value': 0}); n += 1
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã khai báo', n, 'biến')
