# Đợt 7: đuôi Đóm xanh/đỏ sáng rõ hơn: giữ sáng hết 2,5 giây rồi mới mờ dần trong 1 giây; quầng to hơn.
import json
P = 'Đóm.json'; d = json.load(open(P, encoding='utf8'))
def tim(evs):
    for e in evs:
        yield e; yield from tim(e.get('events', []))
for x in d['externalEvents']:
    for e in tim(x['events']):
        for a in e.get('actions', []):
            p = a['parameters']
            if a['type']['value'] == 'MettreXY' and p[0] == 'DuoiDom':
                p[2] = 'Dom.X() + Dom.Width() * 0.32 - 48'; p[4] = 'Dom.Y() + Dom.Height() * 0.80 - 48'
            if a['type']['value'] == 'Opacity' and p[0] == 'DuoiDom':
                p[2] = '255 * clamp(3.5 - TimerElapsedTime("duoi"), 0, 1) * min(MauDuoi, 1)'
for l in d['layouts']:
    for i in l['instances']:
        if i['name'] == 'DuoiDom': i['customSize'] = True; i['width'] = i['height'] = 96
json.dump(d, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('xong đuôi')
