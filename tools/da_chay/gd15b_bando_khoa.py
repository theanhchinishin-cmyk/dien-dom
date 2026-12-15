# Đợt 15b: trên Bản đồ làng, nhà số > ManCuoi (màn đang tạm khóa) luôn dùng hình tối và không hiện sao,
# kể cả máy đã lưu sao màn 14, 15 từ trước (vd. máy đã chơi thử). Đã chạy một lần sau tools/gd15_khoa_diot_kh.py.
# Chạy (đóng GDevelop trước): python -I -X utf8 tools/gd15b_bando_khoa.py
import json
P='Đóm.json'; d=json.load(open(P,encoding='utf8'))
def duyet(evs):
    for e in evs:
        yield e; yield from duyet(e.get('events',[]))
L=next(l for l in d['layouts'] if l['name']=='ChonLevel')['events']
n=0
for e in duyet(L):
    cs=e.get('conditions',[])
    if any(c['parameters'][:1]==['Sao["L" + ToString(Nha.SoThuTu)]'] for c in cs):
        cs.append({'type':{'value':'NumberObjectVariable'},'parameters':['Nha','SoThuTu','<=','ManCuoi']}); n+=1
    if any(c['parameters'][:1]==['SaoNha.ThuTu'] for c in cs):
        cs.append({'type':{'value':'NumberObjectVariable'},'parameters':['SaoNha','SoThuTu','<=','ManCuoi']}); n+=1
assert n==3,n
json.dump(d,open(P,'w',encoding='utf8'),ensure_ascii=False,indent=2); print('ok',n)
