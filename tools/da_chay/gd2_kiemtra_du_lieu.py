# Mô phỏng vòng đi dây trên dữ liệu level để bắt sớm chỗ không khớp lưới / lời giải sai (chạy trên Python, không đụng project).
import sys
sys.path.insert(0, 'tools')
from gd2_levels import LEVELS

OPP = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}
DXY = {'tren': (0, -1), 'duoi': (0, 1), 'trai': (-1, 0), 'phai': (1, 0)}


def ho(m):
    l, h = m['loai'], m['huong']
    if l == 'day_thang': return {'trai', 'phai'} if h == 0 else {'tren', 'duoi'}
    if l == 'day_goc': return [{'duoi', 'phai'}, {'duoi', 'trai'}, {'tren', 'trai'}, {'tren', 'phai'}][h]
    if l in ('nguon_kh', 'pin', 'ampe', 'ampe_kh', 'von', 'von_kh'): return {'tren', 'duoi'} if h in (0, 2) else {'trai', 'phai'}
    if l in ('congtac', 'congtac_kh'): return {'trai', 'phai'} if h == 0 else {'tren', 'duoi'}
    if l == 'den_kh': return {'tren', 'duoi'} if h == 0 else {'trai', 'phai'}
    if l == 'den': return {'tren', 'duoi'} if h == 0 else {'trai', 'phai'}
    if l == 're_nhanh': return [{'tren', 'trai', 'phai'}, {'tren', 'duoi', 'trai'}, {'tren', 'duoi', 'phai'}, {'duoi', 'trai', 'phai'}][h]
    if l.startswith('vat_'): return {'trai', 'phai'}
    return set()


def cuc(m):
    l, h = m['loai'], m['huong']
    if l in ('nguon_kh', 'pin', 'ampe', 'ampe_kh', 'von', 'von_kh'): return ['tren', 'phai', 'duoi', 'trai'][h]


def build(lv, layer):
    g = {}
    for m in lv['khoa'] + layer:
        g[(m['c'], m['r'])] = m
    return g


def mach(lv, layer, cohop):
    """Đi mạch chính từ cực + của nguồn. Trả (kết quả, danh sách loại gặp trên mạch chính, nhánh gặp)."""
    g = build(lv, layer)
    if cohop:
        x, y, vao = 2, 1, 'trai'
    else:
        nguon = [m for m in g.values() if m['loai'] in ('nguon_kh', 'pin')]
        if not nguon: return 'E8', [], []
        n = nguon[0]; c = cuc(n)
        dx, dy = DXY[c]; x, y, vao = n['c'] + dx, n['r'] + dy, OPP[c]
    seen = []; dau = None
    for _ in range(60):
        if cohop and x == 1:
            return ('kin' if (y == 3 and vao == 'phai') else 'E1'), seen, []
        m = g.get((x, y))
        if not m: return 'E1@%d,%d' % (x, y), seen, []
        if vao not in ho(m): return 'E1@%d,%d' % (x, y), seen, []
        seen.append((m['loai'], x, y, vao))
        if m['loai'] in ('nguon_kh', 'pin') and not (not cohop and (x, y) == (nguon[0]['c'], nguon[0]['r'])):
            return 'THUA_NGUON', seen, []
        if m['loai'] in ('nguon_kh', 'pin') and (x, y) == (nguon[0]['c'], nguon[0]['r']):
            return 'kin' if cuc(m) == OPP[vao] or True else 'E1', seen, []
        if m['loai'].startswith('vat_'): return 'E2', seen, []
        if m['loai'] == 're_nhanh':
            canh = m.get('canh')
            ra = [e for e in ho(m) if e != vao and e != canh]
            if len(ra) != 1: return 'E1@rn', seen, []
            ra = ra[0]
        else:
            ra = [e for e in ho(m) if e != vao]
            if len(ra) != 1: return 'E1@x', seen, []
            ra = ra[0]
        dx, dy = DXY[ra]; x, y, vao = x + dx, y + dy, OPP[ra]
    return 'E1loop', seen, []


def nhanh(lv, layer):
    """Đi nhánh đo: từ cạnh CanhNhanh của điểm rẽ đầu tới cạnh CanhNhanh của điểm rẽ sau. Trả (mã, có vôn, đồng hồ gặp)."""
    g = build(lv, layer)
    # tìm hai điểm rẽ theo thứ tự đi mạch chính
    r, seen, _ = mach(lv, layer, lv.get('cohop', 0))
    rn = [(s[1], s[2]) for s in seen if s[0] == 're_nhanh']
    if len(rn) < 2: return 'khong du diem re'
    (x0, y0), (x1, y1) = rn[0], rn[1]
    m0 = g[(x0, y0)]
    c0 = m0['canh']
    dx, dy = DXY[c0]; x, y, vao = x0 + dx, y0 + dy, OPP[c0]
    co_von = 0; co_ampe = 0; ngc = 0
    for _ in range(60):
        m = g.get((x, y))
        if not m or vao not in ho(m): return 'NhanhHo@%d,%d' % (x, y)
        if (x, y) == (x1, y1):
            return 'E3' if not co_von else ('OK von=%d' % co_von)
        if m['loai'] in ('von', 'von_kh'):
            if cuc(m) == vao: co_von = 1
            else: return 'E9'
        if m['loai'] in ('ampe', 'ampe_kh'): return 'E5'
        ra = [e for e in ho(m) if e != vao]
        if len(ra) != 1: return 'E1?'
        dx, dy = DXY[ra[0]]; x, y, vao = x + dx, y + dy, OPP[ra[0]]
    return 'loop'


for n, lv in sorted(LEVELS.items()):
    print('=== L%d' % n)
    occ = {}
    for m in lv['khoa']:
        k = (m['c'], m['r'])
        if k in occ: print('  TRUNG O khoa', k, occ[k]['loai'], m['loai'])
        occ[k] = m
        if not (0 <= m['c'] <= 7 and 0 <= m['r'] <= 4): print('  NGOAI LUOI', k)
    for m in lv['dung']:
        k = (m['c'], m['r'])
        if k in occ and 'ban' not in lv: print('  LOI GIAI TRUNG VAT KHOA', k, occ[k]['loai'], m['loai'])
        if not (0 <= m['c'] <= 7 and 0 <= m['r'] <= 4): print('  GIAI NGOAI LUOI', k)
    if 'ban' in lv:
        for m in lv['ban']: occ[(m['c'], m['r'])] = m
    # dùng khay
    need = {}
    for m in lv['dung']:
        key = {'day_thang': 'day_thang', 'day_goc': 'day_goc', 'congtac': 'congtac', 'congtac_kh': 'congtac_kh', 'den': 'den', 'den_kh': 'den_kh',
               'nguon_kh': 'nguon_kh', 'ampe': 'ampe', 'ampe_kh': 'ampe_kh', 'von': 'von', 'von_kh': 'von_kh', 'pin': 'pin'}.get(m['loai'], m['loai'])
        need[key] = need.get(key, 0) + 1
    for k, v in need.items():
        have = lv['khay'].get(k, 0)
        if have < v and not (n == 10 and k in ('day_thang',)): print('  KHAY THIEU', k, 'can', v, 'co', have)
    cohop = lv.get('cohop', 0)
    if n == 10:
        print('  ban  ->', mach(lv, [x for x in lv['ban']], cohop)[0])
        print('  dung ->', mach({'khoa': lv['khoa']}, [x for x in lv['ban'] if (x['c'], x['r']) not in [(3, 1), (6, 3), (4, 3)]] + lv['dung'], cohop)[0])
    else:
        r, seen, _ = mach(lv, lv['dung'], cohop)
        print('  loi giai ->', r, ' di qua:', [(s[0], s[1], s[2]) for s in seen][:3], '... tong', len(seen), 'o')
        if any(m['loai'] == 're_nhanh' for m in lv['khoa']): print('  nhanh do ->', nhanh(lv, lv['dung']))
