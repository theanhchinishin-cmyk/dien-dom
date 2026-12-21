# Đợt 19: đọc file Excel "15-Level-Điện-Đóm.xlsx" của nhóm (trang Du_lieu_luoi) và viết lại tools/noidung/man_moi.py
# cho bộ 15 màn mới.
# Đợt 26 (13/12): đọc file "Final_20_Level_Điện_Đóm.xlsx" (đề mới màn 1, 2, 3, 5; sao theo thời gian và gợi ý; băng chuyền màn 5, 10, 15;
#   màn 8 đếm ngược; mọi màn 1 lần gợi ý; kìm mở từ màn 3; màn 1, 5 không xoay; luật dùng khay; thẻ giới thiệu đồ mới).
# Đợt 24 (24/11): đọc thêm màn 16-20 (chặng 4) từ file "20-Level-Điện-Đóm.xlsx" (trang Lv16..Lv20; trang Du_lieu_luoi chỉ có 1-15). Bảng tổng của game vẫn 8 cột × 5 hàng; mạch của mỗi màn (3×3, 5×4, 5×5) đặt vào một góc trong bảng đó.
# Lời thoại trong file này là bản TẠM do Claude viết theo giọng nhóm (không dấu chấm cuối câu, công tắc thật nói bật/tắt);
# nhóm sửa trong file Word rồi nhập lại bằng tools/nhap_loi_thoai_nhom.py.
# Chạy: python -I -X utf8 tools/excel_15_level.py
import openpyxl, collections, pprint

XLSX = 'tu_nhom/Final_20_Level_Điện_Đóm.xlsx'
OUT = 'tools/noidung/man_moi.py'

# Ô (0,0) của mạch đặt ở ô nào của bảng 8×5: mạch 3×3 ở giữa, mạch 5 cột lệch trái 1 ô.
GOC = {3: (2, 1), 5: (1, 0), 8: (0, 0)}                       # màn 16-20 dùng cả bảng 8×5
XLSX20 = 'tu_nhom/Final_20_Level_Điện_Đóm.xlsx'
# Chỗ Excel ghi nhầm (đã báo nhóm): màn 16 ô F4 đáp án ghi │ nhưng hai bên là dây ngang (F3 là ô cấm) -> ──;
# màn 17 ô A3 đáp án ghi D↑ nhưng ban đầu là nguồn N↑, khay không có điốt và đáp án không còn nguồn nào -> N↑.
SUA_EXCEL = {(16, 'dap_an', (5, 3)): '──', (17, 'dap_an', (0, 2)): 'N↑'}

def doc_luoi():
    ws = openpyxl.load_workbook(XLSX, data_only=True)['Du_lieu_luoi']
    g = collections.defaultdict(dict)
    for r in ws.iter_rows(min_row=2, values_only=True):
        lv, bang, hang, cot, _, kh = r[:6]
        if lv: g[(lv, bang)][(ord(cot) - 65, hang - 1)] = kh.strip()
    wb = openpyxl.load_workbook(XLSX20, data_only=True)
    for lv in range(16, 21):
        for r in wb['Lv%d' % lv].iter_rows(values_only=True):
            if isinstance(r[0], int) and r[9] == r[0]:                 # hàng lưới: [hàng, A..H ban đầu, hàng, A..H đáp án]
                for c in range(8):
                    for bang, x in (('ban_dau', r[1 + c]), ('dap_an', r[10 + c])):
                        g[(lv, bang)][(c, r[0] - 1)] = (x or '··').strip() or '··'
    for (lv, bang, o), kh in SUA_EXCEL.items(): g[(lv, bang)][o] = kh
    return g

def doc_thoi_gian():
    import re
    wb = openpyxl.load_workbook(XLSX, data_only=True); kq = {}
    for lv in range(1, 21):
        for r in wb['Lv%d' % lv].iter_rows(values_only=True):
            r = [x for x in r if x not in (None, '')]
            if len(r) >= 2 and r[0] == '★2': kq[lv] = int(re.search(r'(\d+) giây', r[1]).group(1))
    assert len(kq) == 20, kq
    return kq

MUI = {'→': 'phai', '←': 'trai', '↑': 'tren', '↓': 'duoi'}
# Pin: Huong = phía cực + (dòng điện đi ra ở cực +). Điốt, LED: Huong = phía dòng điện đi VÀO.
HUONG_CUC = {'tren': 0, 'phai': 1, 'duoi': 2, 'trai': 3}
NGUOC = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}

def doc_o(s):
    """Kí hiệu một ô trong Excel -> (loại, hướng, mở?) hoặc None nếu ô trống."""
    if s in ('··', ''): return None
    if s == '▓▓': return ('o_khoa', 0, False)
    if '┌' in s: return ('day_goc', 0, False)
    if '┐' in s: return ('day_goc', 1, False)
    if '┘' in s: return ('day_goc', 2, False)
    if '└' in s: return ('day_goc', 3, False)
    if s == '──': return ('day_thang', 0, False)
    if s == '│': return ('day_thang', 1, False)
    k, du = s[0], s[1:]
    if k == 'N':
        if du in MUI: return ('pin', HUONG_CUC[MUI[du]], False)
        return ('pin', 1 if du == '─' else 0, False)          # màn 1-6 chưa có ±: pin nằm theo đường dây
    if k == 'Đ': return ('den', 1 if du == '─' else 0, False)
    if k == 'K':
        if du == '✕': return ('congtac', None, True)             # hướng lấy theo đáp án
        return ('congtac', 0 if du in ('─', '──') else 1, False)
    if k in 'LD':
        return ('led' if k == 'L' else 'diot', HUONG_CUC[NGUOC[MUI[du]]], False)
    raise ValueError(s)

# Khay đồ ghi trong từng trang Lv của Excel (dòng "Khay")
KHAY = {1: {'day_thang': 1}, 2: {'day_thang': 1}, 3: {},
        4: {'day_goc': 3, 'pin': 1},   # đợt 36: bỏ 2 dây thẳng, người chơi gỡ 2 dây thẳng lắp bậy rồi lắp lại vào đúng chỗ (như màn 3, 19, 20)
        5: {'day_goc': 99, 'day_thang': 99},   # màn 5: băng chuyền chạy mãi, không hết đồ
        6: {'day_goc': 6, 'day_thang': 1, 'pin': 1, 'congtac': 1}, 7: {'day_goc': 6, 'day_thang': 1, 'pin': 1, 'congtac': 1},
        8: {'day_goc': 1, 'day_thang': 1}, 9: {'day_goc': 6, 'day_thang': 2, 'diot': 1, 'congtac': 1},
        10: {'day_goc': 5, 'day_thang': 2, 'diot': 1, 'congtac': 1}, 11: {'day_goc': 2, 'day_thang': 2, 'pin': 1, 'congtac': 1, 'diot': 1},
        12: {'day_goc': 5, 'pin': 1, 'diot': 1}, 13: {'day_goc': 4, 'day_thang': 1, 'pin': 1, 'congtac': 1, 'diot': 1},
        14: {'day_goc': 6, 'pin': 1, 'diot': 1, 'led': 1}, 15: {'day_goc': 8, 'day_thang': 2, 'diot': 2, 'led': 1},
        16: {'day_goc': 6, 'day_thang': 16, 'diot': 1}, 17: {'day_goc': 9, 'day_thang': 6}, 18: {'day_goc': 8, 'day_thang': 11},
        19: {'day_goc': 12, 'led': 1}, 20: {'day_goc': 12, 'day_thang': 3}}
MOI = {3: 'kim', 6: 'congtac', 7: 'led', 9: 'diot'}                 # dụng cụ mới xuất hiện trong khay ở màn đó
THE = {11: 'nguon', 12: 'congtac', 13: 'diot', 14: 'led'}           # thẻ "… trên bản vẽ" khi vật đổi thành kí hiệu
SO_DO = {12: 'hien', 13: 'nho', 14: 'nhoe'}                          # sơ đồ kí hiệu: luôn hiện / hiện 3 giây rồi ẩn / có ô nhòe
NHOE = {14: [(1, 0), (3, 3)]}                                        # ô nhòe trên sơ đồ (cột, hàng trong mạch): B1, D4
DUNG_CHO = {}   # đợt 37: bỏ luật màn 12 phải đặt pin, công tắc, điốt đúng ô như sơ đồ; mạch đúng về điện là thắng
# Đợt 26 (Excel Final):
KHONG_XOAY = {1: 'Màn này dây tự xoay đúng khi thả, chưa cần xoay đâu', 5: 'Màn này không xoay được, cậu chộp đúng hình dây trên băng chuyền nhé'}
BANG_CHUYEN = {5, 10, 15}                                            # khay thành băng chuyền dọc, đồ chạy vòng
DO_BANG_5 = [('day_goc', 3), ('day_thang', 1), ('day_goc', 0), ('day_goc', 1), ('day_thang', 0), ('day_goc', 2)] * 2   # màn 5: dây quay sẵn hướng; thứ tự này để hai món liền nhau không chạm nét, khỏi trông như dính thành một hình
DEM_NGUOC = {8}                                                      # đồng hồ đếm ngược hiện trên màn hình
DUNG_HET = {**{n: 'tat_ca' for n in (1, 2, 3, 4, 6, 17, 18, 19, 20)}, **{n: 'linh_kien' for n in range(7, 17)}}   # màn 5 không xét
THE_GIOI_THIEU = {3: 'gt_kim', 6: 'gt_congtac', 7: 'gt_led', 9: 'gt_diot'}
O_XAM_THEM = {}                                          # đợt 28: bỏ ô xám giữa màn 1, 5/8 người chơi thử tưởng đó là ô cần lắp                          # màn phải đặt linh kiện đúng ô như sơ đồ

# Lời thoại tạm (theo giọng nhóm)
LOI = {
    1: dict(GoiY1='',
            SoTayTieuDe='Mạch kín', SoTayNoiDung='Mạch kín là khi dòng điện chạy được một vòng từ cực + về cực −'),
    2: dict(GoiY1='',
            SoTayTieuDe='Xoay linh kiện', SoTayNoiDung='Cần xoay dây đúng hướng thì các đầu mới nối được vào nhau'),
    3: dict(GoiY1='',
            SoTayTieuDe='Gỡ bằng kìm', SoTayNoiDung='Dây đặt nhầm chỗ thì dùng kìm gỡ ra rồi lắp lại'),
    4: dict(GoiY1='Góc thì phải dùng dây cong, ở giữa còn một dây thừa',
            SoTayTieuDe='Mạch hở', SoTayNoiDung='Chỉ cần một dây chưa khớp là mạch hở, đèn không sáng'),
    5: dict(GoiY1='',
            SoTayTieuDe='Hướng của dây', SoTayNoiDung='Dây cong có bốn hướng, phải chọn đúng hướng mới nối được'),
    6: dict(GoiY1='Công tắc không đặt ở góc được, bật công tắc thì đèn mới sáng',
            SoTayTieuDe='Công tắc', SoTayNoiDung='Công tắc bật thì đèn sáng, tắt công tắc thì đèn tắt'),
    7: dict(GoiY1='Dòng điện đi ra từ cực + của pin rồi vào đầu + của đèn LED',
            SoTayTieuDe='Đèn LED', SoTayNoiDung='Đèn LED phải lắp đúng chiều dòng điện'),
    8: dict(GoiY1='Pin đang ngược chiều, công tắc chưa bật, một góc lắp nhầm dây thẳng',
            SoTayTieuDe='Tìm lỗi', SoTayNoiDung='Pin lắp ngược chiều thì đèn LED không sáng'),
    9: dict(GoiY1='Dòng điện vào ở đầu trơn, ra ở đầu có vạch của điốt',
            SoTayTieuDe='Điốt', SoTayNoiDung='Lắp điốt đúng chiều thì đèn mới sáng'),
    10: dict(GoiY1='Một điốt đang ngược chiều, một góc lắp nhầm dây thẳng',
             SoTayTieuDe='Chiều dòng điện', SoTayNoiDung='Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −'),
    11: dict(GoiY1='Góc bên trái đang lắp nhầm dây thẳng',
             GiaiThich='Trên bản vẽ, pin là hai vạch, vạch dài là cực +, vạch ngắn là cực −',
             SoTayTieuDe='Kí hiệu nguồn', SoTayNoiDung='Kí hiệu pin có vạch dài là cực +, vạch ngắn là cực −'),
    12: dict(GoiY1='Công tắc đang mở, góc trên cũng lắp nhầm dây thẳng',
             GiaiThich='Đây là công tắc trên bản vẽ, đoạn gập lên là đang mở',
             SoTayTieuDe='Kí hiệu công tắc', SoTayNoiDung='Trên bản vẽ, đoạn dây có chỗ gập lên là công tắc đang mở'),
    13: dict(GoiY1='Điốt đang ngược chiều, góc trên có dây thẳng và còn một dây thừa',
             GiaiThich='Trên bản vẽ, mũi tam giác của điốt chỉ chiều dòng điện',
             SoTayTieuDe='Kí hiệu điốt', SoTayNoiDung='Kí hiệu điốt là tam giác chạm vào một vạch, mũi tam giác chỉ chiều dòng điện'),
    14: dict(GoiY1='Hai điốt bên phải đều chỉ xuống, dòng điện chạy theo chiều kim đồng hồ',
             GiaiThich='Trên bản vẽ, đèn LED giống điốt nhưng có thêm hai mũi tên tỏa ra',
             SoTayTieuDe='Kí hiệu đèn LED', SoTayNoiDung='Kí hiệu đèn LED giống điốt, có thêm hai mũi tên nhỏ chỉ ra ngoài'),
    15: dict(GoiY1='',
             SoTayTieuDe='Đọc bản vẽ', SoTayNoiDung='Đọc được kí hiệu là sửa được mạch trên bản vẽ'),
    # Chặng 4 (màn 16-20): bảng 8×5, toàn kí hiệu, không sơ đồ, không gợi ý
    16: dict(GoiY1='',
             SoTayTieuDe='Mạch dài', SoTayNoiDung='Mạch dài vòng qua ô cấm vẫn chỉ cần một vòng kín'),
    17: dict(GoiY1='',
             SoTayTieuDe='Hai đèn LED', SoTayNoiDung='Hai đèn LED mắc nối tiếp phải cùng chiều dòng điện'),
    18: dict(GoiY1='',
             SoTayTieuDe='Nhiều điốt', SoTayNoiDung='Nhiều điốt nối tiếp thì cái nào cũng phải đúng chiều'),
    19: dict(GoiY1='',
             SoTayTieuDe='Công tắc trong mạch', SoTayNoiDung='Công tắc ở đâu trong vòng mạch cũng bật tắt được cả mạch'),
    20: dict(GoiY1='',
             SoTayTieuDe='Dòng điện đi một vòng', SoTayNoiDung='Dòng điện ra từ cực + qua mọi đèn rồi mới về cực −'),
}

# Đợt 37: đếm linh kiện (trừ pin) nằm trên vòng mạch của đáp án, đi dây từ cực + của pin về cực −.
# Mạch người chơi sáng mà có ít linh kiện hơn số này (vd màn 10 lắp dây thay một điốt) thì Đóm báo THIEU.
CANH = {'day_thang': ('trai phai', 'tren duoi'), 'den': ('tren duoi', 'trai phai'), 'congtac': ('trai phai', 'tren duoi'),
        'day_goc': ('duoi phai', 'duoi trai', 'tren trai', 'tren phai')}
CUC = ('tren', 'phai', 'duoi', 'trai')
DOI = {'tren': 'duoi', 'duoi': 'tren', 'trai': 'phai', 'phai': 'trai'}
DI = {'tren': (0, -1), 'duoi': (0, 1), 'trai': (-1, 0), 'phai': (1, 0)}
def tren_vong(dap):
    o = {(v[1], v[2]): (v[0], v[3]) for v in dap}
    (c0, h0), (_, hp) = next((k, v) for k, v in o.items() if v[0] == 'pin')
    ra = CUC[hp]; c, h, vao = c0 + DI[ra][0], h0 + DI[ra][1], DOI[ra]
    dem = collections.Counter()
    while (c, h) != (c0, h0):
        l, hg = o[(c, h)]
        canh = CANH[l][hg] if l in CANH else ('tren duoi', 'trai phai')[hg % 2]
        if l in ('den', 'led', 'diot', 'congtac'): dem[l] += 1
        ra = [x for x in canh.split() if x != vao][0]; c, h, vao = c + DI[ra][0], h + DI[ra][1], DOI[ra]
    return dict(sorted(dem.items()))

g = doc_luoi()
THOI_GIAN = doc_thoi_gian()
MAN = {}
for lv in range(1, 21):
    bd, da = g[(lv, 'ban_dau')], g[(lv, 'dap_an')]
    rong = max(c for c, _ in da) + 1
    oc, oh = GOC[rong]
    cosan, giai, dap = [], [], []
    for o in sorted(set(bd) | set(da), key=lambda x: (x[1], x[0])):
        b, a = doc_o(bd.get(o, '··')), doc_o(da.get(o, '··'))
        c, h = o[0] + oc, o[1] + oh
        if a and a[0] != 'o_khoa': dap.append((a[0], c, h, a[1]))
        if b:
            if b[0] == 'congtac' and b[2]:                            # công tắc đang mở: giữ hướng của đáp án
                assert a and a[0] == 'congtac', (lv, o)
                cosan.append(('congtac', c, h, a[1], 'mo')); continue
            sai = not a or (a[0], a[1]) != (b[0], b[1])
            cosan.append((b[0], c, h, b[1]) + (('sua',) if sai else ()))
            if sai and a: giai.append((a[0], c, h, a[1]))
        elif a:
            giai.append((a[0], c, h, a[1]))
    cosan += [('o_khoa', c + oc, h + oh, 0) for c, h in O_XAM_THEM.get(lv, [])]
    cao = max(h for _, h in da) + 1
    # Đợt 37: mọi ô ngoài khung mạch của Excel (3×3, 5×4, 5×5) thành ô cấm (dấu X), người chơi chỉ lắp được trong khung
    cosan += [('o_khoa', c, h, 0) for h in range(5) for c in range(8) if not (oc <= c < oc + rong and oh <= h < oh + cao)]
    m = dict(LOI[lv])
    m.update(CoSan=cosan, LoiGiai=giai, DapAn=dap, Khay=KHAY[lv], Luoi='%d×%d' % (rong, cao), Can=tren_vong(dap))
    them = sorted({v[0] for v in cosan if 'sua' in v[4:]} - set(KHAY[lv]))
    if them and lv >= 3: m['KhayThem'] = them   # màn 1, 2 chưa có kìm, không gỡ được nên khay không cần ô ×0
    if lv in MOI: m['Moi'] = MOI[lv]
    if lv in THE: m['BienKiHieu'], m['The'] = {'nguon': 'pin'}.get(THE[lv], THE[lv]), THE[lv]
    if lv == 1: m['TuXoay'] = True
    if lv in SO_DO: m['SoDo'] = SO_DO[lv]
    if lv in NHOE: m['Nhoe'] = [(c + oc, h + oh) for c, h in NHOE[lv]]
    if lv in DUNG_CHO: m['DungCho'] = [v for v in dap if v[0] in DUNG_CHO[lv]]
    m['ThoiGian'] = THOI_GIAN[lv]
    if lv in KHONG_XOAY: m['KhongXoay'] = KHONG_XOAY[lv]
    m['CoKim'] = lv >= 3
    if lv in BANG_CHUYEN: m['BangChuyen'] = True
    if lv == 5: m['DoBang'] = DO_BANG_5
    if lv in DEM_NGUOC: m['DemNguoc'] = True
    if lv in DUNG_HET: m['DungHet'] = DUNG_HET[lv]
    if lv in THE_GIOI_THIEU: m['TheGioiThieu'] = THE_GIOI_THIEU[lv]
    # đợt 36: dấu cách không ngắt dòng (giữa 'cực' và dấu, hai chữ cuối câu) chuyển sang tools/ap_loi_thoai.py
    MAN[lv] = m

DAU = '''# Bộ 20 màn theo file Excel "15-Level-Điện-Đóm.xlsx" (màn 1-15, 18/11) và "20-Level-Điện-Đóm.xlsx" (màn 16-20, 24/11) của nhóm. File này do tools/excel_15_level.py viết ra;
# muốn đổi đề thì sửa Excel rồi chạy lại script đó. Lời thoại sửa trong file Word rồi nhập bằng tools/nhap_loi_thoai_nhom.py.
# Tên màn (tên nhà) và câu Đóm nói khi vào / qua màn lấy từ file PDF cốt truyện của nhóm, nằm ở tools/noidung/cot_truyen.py.
#
# Ô ghi (cột, hàng), đếm từ 0 ở góc trên bên trái bảng 8×5 (mạch 3×3 bắt đầu ở ô (2,1), mạch 5 cột bắt đầu ở ô (1,0), màn 16-20 dùng cả bảng).
# Hướng (Huong):
#   day_thang: 0 nằm ngang, 1 đứng dọc;  day_goc: 0 ┌ (dưới+phải), 1 ┐ (dưới+trái), 2 ┘ (trên+trái), 3 └ (trên+phải)
#   pin: phía cực +, 0 trên, 1 phải, 2 dưới, 3 trái (dòng điện đi ra ở cực +)
#   diot, led: phía dòng điện đi VÀO, 0 trên, 1 phải, 2 dưới, 3 trái
#   den: 0 dọc, 1 ngang;  congtac: 0 ngang, 1 dọc;  o_khoa: ô cấm (không đặt gì được)
# Mỗi vật: (loại, cột, hàng, hướng[, 'sua' | 'mo'])  'sua' = vật lỗi người chơi được gỡ / xoay; 'mo' = công tắc đang tắt.
# CoSan = vật có sẵn lúc vào màn; LoiGiai = vật cần lắp / sửa cho đúng; DapAn = cả mạch đúng (dùng cho sơ đồ và tự xoay ở màn 1).
# Khác: Moi = dụng cụ mới; BienKiHieu/The = vật đổi thành kí hiệu và thẻ giải thích; SoDo = sơ đồ (hien / nho / nhoe);
#   Nhoe = ô nhòe trên sơ đồ; TuXoay = dây tự xoay đúng khi thả (màn 1).
#   Can = số linh kiện phải nằm trên vòng mạch (đợt 37). Ô ngoài khung mạch (Luoi) là ô cấm o_khoa (đợt 37).

T, G = 'day_thang', 'day_goc'

'''

# Phần sau MAN (báo lỗi, Sổ tay, câu chung, câu hỏi trắc nghiệm) viết tay ở đây cho gọn một chỗ.
DUOI = '''
# Câu Đóm nói khi bấm Kiểm tra (theo mã KetQua). Mã nào không có ở đây thì giữ câu cũ trong game.
BAO_LOI = {   # đợt 31: câu nào cũng nói thêm vì sao (NGUOC_PIN, NGUOC_DAY, KHAY_CON ghép tên món nên đặt thẳng trong game)
    'TRONG': 'Cậu chưa lắp món nào, kéo đồ từ khay lên bảng trước nhé',
    'E1': 'Mạch còn hở ở ô viền đỏ, cậu nối dây cho khớp nhé',
    'E3': 'Chập mạch rồi, điện chạy về pin mà không qua đèn, cậu nối đèn vào nhé',
    'E4': 'Đèn LED đang ngược chiều nên không sáng, cậu xoay lại nhé',
    'DIOT_NGUOC': 'Điốt đang ngược chiều nên điện không qua được, cậu xoay lại nhé',
    'E8': 'Chưa có pin thì đèn không có điện, cậu lắp pin vào trước nhé',
    'SW_OFF': 'Công tắc đang tắt nên mạch bị ngắt, cậu chạm vào để bật nhé',   # màn 12 trở đi (kí hiệu): câu "đang mở ... để đóng" đặt trong game
    'THUA_NGUON': 'Mạch chỉ cần một viên pin, pin thứ hai là thừa, cậu lấy bớt ra nhé',
    'DEN_NGOAI': 'Đèn ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé',
    'CT_NGOAI': 'Công tắc ở ô viền đỏ nằm ngoài vòng mạch, cậu nối nó vào nhé',
    'DEN_KHAY': 'Khay còn đèn chưa lắp, màn này đèn nào cũng phải sáng, cậu lắp nốt nhé',
}

# Sổ tay của Đóm: 6 trang, thứ tự = thứ tự nhận đồ. MoKhoa = thắng màn này thì nhận đồ;
# trang chưa nhận thì không hiện. KiHieu = màn mở kí hiệu (0 = không có). GhiChu: (màn, câu) hiện khi đã thắng màn đó.
SO_TAY = [
    dict(Ma='day', Ten='Dây dẫn', MoKhoa=1, KiHieu=0, HinhThat='day_thang_0', HinhKiHieu='',
         MoTa='Dây dẫn làm bằng kim loại, nối các bộ phận lại với nhau thành mạch điện',
         GhiChu=[(1, 'Mạch kín là khi dòng điện chạy được một vòng từ cực + về cực −'),
                 (2, 'Cần xoay dây đúng hướng thì các đầu mới nối được vào nhau'),
                 (3, 'Dây đặt nhầm chỗ thì dùng kìm gỡ ra rồi lắp lại'),
                 (4, 'Chỉ cần một dây chưa khớp là mạch hở, đèn không sáng'),
                 (5, 'Dây cong có bốn hướng, phải chọn đúng hướng mới nối được'),
                 (15, 'Đọc được kí hiệu là sửa được mạch trên bản vẽ'),   # đợt 36: màn 15 có ghi chú thật trong Sổ tay
                 (16, 'Mạch dài vòng qua ô cấm vẫn chỉ cần một vòng kín')]),
    dict(Ma='den', Ten='Bóng đèn', MoKhoa=1, KiHieu=0, HinhThat='den_1', HinhKiHieu='',
         MoTa='Bóng đèn sáng khi có dòng điện chạy qua, lắp xuôi hay ngược đều được',
         GhiChu=[(1, 'Đèn chỉ sáng khi mạch kín')]),
    dict(Ma='pin', Ten='Nguồn điện (pin)', MoKhoa=1, KiHieu=11, HinhThat='pin_1', HinhKiHieu='nguon_kh_1',
         MoTa='Pin là nguồn điện, dòng điện đi ra từ cực + rồi quay về cực −',
         GhiChu=[(4, 'Phải có nguồn điện thì đèn mới sáng'),
                 (8, 'Pin lắp ngược chiều thì đèn LED không sáng'),
                 (11, 'Kí hiệu pin có vạch dài là cực +, vạch ngắn là cực −'),
                 (20, 'Dòng điện ra từ cực + qua mọi đèn rồi mới về cực −')]),
    dict(Ma='congtac', Ten='Công tắc', MoKhoa=5, KiHieu=12, HinhThat='congtac_0_bat', HinhKiHieu='congtac_kh_0_tat',
         MoTa='Công tắc dùng để nối hoặc ngắt mạch điện, nhờ nó mà mình bật tắt được đèn',
         GhiChu=[(6, 'Công tắc bật thì đèn sáng, tắt công tắc thì đèn tắt'),
                 (8, 'Công tắc chưa bật là mạch còn hở'),
                 (12, 'Trên bản vẽ, đoạn dây có chỗ gập lên là công tắc đang mở'),
                 (19, 'Công tắc ở đâu trong vòng mạch cũng bật tắt được cả mạch')]),
    dict(Ma='led', Ten='Đèn LED', MoKhoa=6, KiHieu=14, HinhThat='led_1', HinhKiHieu='led_kh_1',
         MoTa='Đèn LED chỉ sáng khi dòng điện đi vào đầu + của nó, lắp ngược thì không sáng',
         GhiChu=[(7, 'Đèn LED phải lắp đúng chiều dòng điện'),
                 (14, 'Kí hiệu đèn LED giống điốt, có thêm hai mũi tên nhỏ chỉ ra ngoài'),
                 (17, 'Hai đèn LED mắc nối tiếp phải cùng chiều dòng điện')]),
    dict(Ma='diot', Ten='Điốt', MoKhoa=8, KiHieu=13, HinhThat='diot_1', HinhKiHieu='diot_kh_1',
         MoTa='Điốt chỉ cho dòng điện đi một chiều, vào ở đầu trơn, ra ở đầu có vạch',
         GhiChu=[(9, 'Lắp điốt đúng chiều thì đèn mới sáng'),
                 (10, 'Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −'),
                 (13, 'Kí hiệu điốt là tam giác chạm vào một vạch, mũi tam giác chỉ chiều dòng điện'),
                 (18, 'Nhiều điốt nối tiếp thì cái nào cũng phải đúng chiều')]),
]

# Câu Đóm nói khi chơi (không thuộc màn nào). Khóa = mã trong file Word.
CAU_CHUNG = {
    'KHAY_HET': 'Món này hết rồi',
    'CHUA_KEO': 'Cậu giữ chuột rồi kéo nó lên bảng nhé',
    'CO_SAN': 'Cái này có sẵn, không gỡ được đâu',
    'CO_SAN_XOAY': 'Cái này có sẵn, không xoay được đâu',
    'CAM_KIM': 'Cậu kéo kìm tới món muốn gỡ rồi thả ra nhé',
    'KHONG_GOI_Y': 'Màn này không có gợi ý, cậu tự làm nhé, tớ tin cậu',
}

'''

with open(OUT, 'w', encoding='utf8') as f:
    f.write(DAU + 'MAN = ' + pprint.pformat(MAN, width=150, sort_dicts=False) + '\n' + DUOI)
print('đã viết', OUT)
