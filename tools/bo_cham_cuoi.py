# Bỏ dấu chấm cuối ở các câu viết cứng trong event (TxtThoai, TxtMoTa), theo quy ước lời thoại của nhóm.
# Không đụng câu của phím test. Chạy lại bao nhiêu lần cũng được (đóng GDevelop trước):
#   python -I -X utf8 tools/bo_cham_cuoi.py
import json, re
P = 'Đóm.json'
d = json.load(open(P, encoding='utf8'))
SUA = {'"Đã gỡ " + LinhKien.Ten + " về khay."': '"Đã gỡ " + LinhKien.Ten + " về khay rồi"',
       '"Thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé."': '"Cậu thắng màn 1 để Đóm ghi trang đầu tiên vào sổ tay nhé"'}
n = 0
def walk(x):
    global n
    if isinstance(x, dict):
        t = x.get('type')
        if isinstance(t, dict) and t.get('value') == 'TextObject::String' and x['parameters'][0] in ('TxtThoai', 'TxtMoTa'):
            v = x['parameters'][2]
            if v in SUA: x['parameters'][2] = SUA[v]; n += 1
            elif '[Phím test' not in v and re.search(r'\.\"$', v):
                x['parameters'][2] = v[:-2] + '"'; n += 1
        for v in x.values(): walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
walk(d)
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('đã sửa', n, 'chỗ')
