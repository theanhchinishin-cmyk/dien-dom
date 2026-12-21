# Mô phỏng thuật toán kiểm tra mạch (đợt 19: thêm đèn LED 4 hướng, ô cấm) của game (đi dây từ cực + của nguồn) cho bộ 15 màn mới.
# Mỗi màn: (1) đề ban đầu phải ra lỗi (trừ khi chỉ thiếu ô), (2) lời giải phải ra OK, (3) khay + vật gỡ ra đủ dùng.
# Chạy: python -I -X utf8 tools/kiem_tra_man_moi.py
import sys, collections
sys.path.insert(0, 'tools/noidung'); from man_moi import MAN

CANH = {'day_thang': {0: 'trai phai', 1: 'tren duoi'}, 'den': {0: 'tren duoi', 1: 'trai phai'}, 'congtac': {0: 'trai phai', 1: 'tren duoi'},
        'day_goc': {0: 'duoi phai', 1: 'duoi trai', 2: 'tren trai', 3: 'tren phai'}}
for l in ('pin', 'diot', 'led'): CANH[l] = {0: 'tren duoi', 1: 'trai phai', 2: 'tren duoi', 3: 'trai phai'}
CUC = {0: 'tren', 1: 'phai', 2: 'duoi', 3: 'trai'}
DOI = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}
DI = {'tren': (0, -1), 'duoi': (0, 1), 'trai': (-1, 0), 'phai': (1, 0)}

def kiem_tra(vat, can={}):   # vat: {(c,h): (loai, huong, bat)}; can: số linh kiện phải nằm trên vòng mạch (đợt 37)
    nguon = [(o, v) for o, v in vat.items() if v[0] == 'pin']
    if not nguon: return 'E8'
    (c, h), (_, hn, _) = nguon[0]
    dx, dy = DI[CUC[hn]]; c, h, vao = c + dx, h + dy, DOI[CUC[hn]]
    co_den = diot_nguoc = cong_tac_mo = led_nguoc = 0
    qua = set()   # đợt 25: ô đã đi qua
    for _ in range(60):
        if (c, h) not in vat: return 'E1'
        loai, hg, bat = vat[(c, h)]
        qua.add((c, h))
        if loai == 'pin':
            if (c, h) != nguon[0][0]: return 'THUA_NGUON'
            if CUC[hg] != DOI[vao]: return 'E1'
            if led_nguoc: return 'E4'
            if diot_nguoc: return 'DIOT_NGUOC'
            if not co_den: return 'E3'
            if cong_tac_mo: return 'SW_OFF'
            if any(v[0] in ('den', 'led') and o not in qua for o, v in vat.items()): return 'DEN_NGOAI'
            if any(v[0] == 'congtac' and o not in qua for o, v in vat.items()): return 'CT_NGOAI'
            if any(sum(1 for o in qua if vat[o][0] == l) < k for l, k in can.items()): return 'THIEU'
            return 'OK'
        if loai == 'o_khoa': return 'E1'
        canh = CANH[loai][hg].split()
        if vao not in canh: return 'E1'
        if loai == 'den': co_den = 1
        if loai == 'led':
            if CUC[hg] == vao: co_den = 1
            else: led_nguoc = 1
        if loai == 'diot' and CUC[hg] != vao: diot_nguoc = 1
        if loai == 'congtac' and not bat: cong_tac_mo = 1
        ra = [k for k in canh if k != vao][0]
        dx, dy = DI[ra]; c, h, vao = c + dx, h + dy, DOI[ra]
    return 'E1'

def bang(ds):
    return {(v[1], v[2]): (v[0], v[3], 0 if 'mo' in v[4:] else 1) for v in ds}

loi = 0
for n, m in MAN.items():
    de = bang(m['CoSan'])
    giai = {o: v for o, v in de.items()}
    for v in m['LoiGiai']: giai[(v[1], v[2])] = (v[0], v[3], 1)
    for o, v in giai.items():
        if v[0] == 'congtac': giai[o] = (v[0], v[1], 1)
    kq_de, kq_giai = kiem_tra(de, m['Can']), kiem_tra(giai, m['Can'])
    # Đủ đồ: số vật cần lắp (lời giải ở ô trống hoặc ô có vật 'sua' khác loại) <= khay + vật 'sua' gỡ ra
    sua = collections.Counter(v[0] for v in m['CoSan'] if 'sua' in v[4:])
    can = collections.Counter(v[0] for v in m['LoiGiai'])
    co = collections.Counter(m['Khay']) + sua
    thieu = {k: can[k] - co[k] for k in can if can[k] > co[k]}
    so_o = len(m['LoiGiai']) + sum(1 for v in m['CoSan'] if 'mo' in v[4:])
    # Đợt 25: lời giải + thêm 1 đèn LED ở ô trống ngoài mạch -> không được thắng
    trong = [(c, h) for c in range(8) for h in range(5) if (c, h) not in giai]
    kq_them = kiem_tra({**giai, trong[0]: ('led', 0, 1)}, m['Can']) if trong else 'DEN_NGOAI'
    ok = kq_giai == 'OK' and kq_de != 'OK' and not thieu and kq_them == 'DEN_NGOAI'
    loi += not ok
    print('Màn %2d: đề -> %-10s lời giải -> %-4s  thêm đèn ngoài -> %-9s ô cần lắp/sửa %2d  %s' % (n, kq_de, kq_giai, kq_them, so_o, 'THIẾU ' + str(thieu) if thieu else ''))
print('LỖI' if loi else 'TẤT CẢ ĐÚNG')
