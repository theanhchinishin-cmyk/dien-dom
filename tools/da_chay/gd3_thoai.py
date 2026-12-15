# Chữ của Đóm trong bóng thoại: thân bóng bắt đầu ở y = 12 (phía trên là đuôi), chữ đặt cách mép thân 16px, mép trái 20px.
import json
p = json.load(open('Đóm.json', encoding='utf8'))
for l in p['layouts']:
    if not l['name'].startswith('Level'):
        continue
    for i in l['instances']:
        if i['name'] == 'TxtThoai':
            i['x'], i['y'], i['width'], i['height'] = 870, 360, 340, 112
            i['customSize'] = True
json.dump(p, open('Đóm.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('thoai ok')
