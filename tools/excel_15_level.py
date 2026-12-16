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
        4: {'day_goc': 3, 'day_thang': 2, 'pin': 1}, 5: {'day_goc': 99, 'day_thang': 99},   # màn 5: băng chuyền chạy mãi, không hết đồ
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
DUNG_CHO = {12: ['pin', 'congtac', 'diot']}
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
    1: dict(Ten='Lắp dây', MoDau='Mạch hở ở cạnh trên, cậu kéo dây từ khay vào chỗ đó nhé',
            GoiY1='',
            SoTayTieuDe='Mạch kín', SoTayNoiDung='Dòng điện chỉ chạy khi mạch nối thành một vòng kín'),
    2: dict(Ten='Xoay dây', MoDau='Có dây nằm sai hướng, cậu bấm chuột phải vào dây để xoay nhé',
            GoiY1='',
            SoTayTieuDe='Xoay linh kiện', SoTayNoiDung='Cần xoay dây đúng hướng để dòng điện truyền được'),
    3: dict(Ten='Gỡ dây bằng kìm', MoDau='Hai dây đặt nhầm chỗ, cậu kéo kìm thả lên dây để gỡ rồi lắp lại',
            GoiY1='',
            SoTayTieuDe='Gỡ bằng kìm', SoTayNoiDung='Dây đặt nhầm chỗ thì dùng kìm gỡ ra rồi lắp lại'),
    4: dict(Ten='Tháo dây lỗi', MoDau='Cậu gỡ dây lắp nhầm ra rồi lắp hết đồ trong khay nhé',
            GoiY1='Góc thì phải dùng dây cong, ở giữa còn một dây thừa',
            SoTayTieuDe='Mạch hở', SoTayNoiDung='Chỉ cần một dây chưa khớp, mạch còn hở là đèn không sáng'),
    5: dict(Ten='Băng chuyền', MoDau='Dây chạy trên băng chuyền, cậu chộp đúng hình dây để lắp nhé',
            GoiY1='',
            SoTayTieuDe='Hướng của dây', SoTayNoiDung='Dây cong có bốn hướng, phải chọn đúng hướng mới nối được'),
    6: dict(Ten='Làm quen công tắc', MoDau='Cậu lắp hết đồ trong khay rồi bật công tắc lên nhé',
            GoiY1='Công tắc không đặt ở góc được, bật công tắc thì đèn mới sáng',
            SoTayTieuDe='Công tắc', SoTayNoiDung='Công tắc bật thì đèn sáng, tắt công tắc thì đèn tắt'),
    7: dict(Ten='Đèn LED', MoDau='Đây là đèn LED, dòng điện phải đi đúng chiều thì nó mới sáng',
            GoiY1='Dòng điện đi ra từ cực + của pin rồi vào đầu + của đèn LED',
            SoTayTieuDe='Đèn LED', SoTayNoiDung='Đèn LED chỉ sáng khi dòng điện đi vào đầu + của nó'),
    8: dict(Ten='Sửa nhanh', MoDau='Mạch có ba chỗ sai, cậu tìm và sửa giúp tớ nha',
            GoiY1='Pin đang ngược chiều, công tắc chưa bật, một góc lắp nhầm dây thẳng',
            SoTayTieuDe='Tìm lỗi', SoTayNoiDung='Sửa mạch thì xem pin đúng chiều chưa, công tắc bật chưa, dây khớp chưa'),
    9: dict(Ten='Làm quen điốt', MoDau='Cậu có đồ mới là điốt, nó chỉ cho dòng điện đi một chiều',
            GoiY1='Dòng điện vào ở đầu trơn, ra ở đầu có vạch của điốt',
            SoTayTieuDe='Điốt', SoTayNoiDung='Điốt chỉ cho dòng điện đi qua theo một chiều'),
    10: dict(Ten='Hai điốt', MoDau='Cậu phải lắp điốt và công tắc, còn dây thì thừa cũng được',
             GoiY1='Một điốt đang ngược chiều, một góc lắp nhầm dây thẳng',
             SoTayTieuDe='Chiều dòng điện', SoTayNoiDung='Dòng điện đi từ cực dương của pin, qua mạch rồi về cực âm'),
    11: dict(Ten='Kí hiệu nguồn', MoDau='Thợ điện vẽ pin bằng kí hiệu, cậu thả pin vào xem nhé',
             GoiY1='Góc bên trái đang lắp nhầm dây thẳng',
             GiaiThich='Trên bản vẽ, pin là hai vạch, vạch dài là cực +, vạch ngắn là cực −',
             SoTayTieuDe='Kí hiệu nguồn', SoTayNoiDung='Trên bản vẽ, nguồn điện là hai vạch, vạch dài là cực +, vạch ngắn là cực −'),
    12: dict(Ten='Lắp theo sơ đồ', MoDau='Cậu nhìn sơ đồ bên cạnh rồi lắp mạch cho giống nhé',
             GoiY1='Công tắc đang mở, góc trên cũng lắp nhầm dây thẳng',
             GiaiThich='Đây là công tắc trên bản vẽ, đoạn gập lên là đang mở',
             SoTayTieuDe='Kí hiệu công tắc', SoTayNoiDung='Công tắc vẽ bằng đoạn dây có chỗ gập lên, gập lên là mở, nằm thẳng là đóng'),
    13: dict(Ten='Kí hiệu điốt', MoDau='Sơ đồ chỉ hiện một lúc thôi, cậu nhớ kỹ rồi sửa mạch nhé',
             GoiY1='Điốt đang ngược chiều, góc trên có dây thẳng và còn một dây thừa',
             GiaiThich='Trên bản vẽ, mũi tam giác của điốt chỉ chiều dòng điện',
             SoTayTieuDe='Kí hiệu điốt', SoTayNoiDung='Điốt vẽ bằng tam giác chạm vào một vạch, mũi tam giác chỉ chiều dòng điện'),
    14: dict(Ten='Kí hiệu đèn LED', MoDau='Sơ đồ bị nhòe hai chỗ, cậu đoán xem ở đó là gì nhé',
             GoiY1='Hai điốt bên phải đều chỉ xuống, dòng điện chạy theo chiều kim đồng hồ',
             GiaiThich='Trên bản vẽ, đèn LED giống điốt nhưng có thêm hai mũi tên tỏa ra',
             SoTayTieuDe='Kí hiệu đèn LED', SoTayNoiDung='Đèn LED vẽ như điốt, có thêm hai mũi tên nhỏ chỉ ra ngoài'),
    15: dict(Ten='Tổng hợp', MoDau='Đồ chạy trên băng chuyền, cậu chộp đúng món rồi sửa mạch nhé', GoiY1='',
             SoTayTieuDe='Đọc bản vẽ', SoTayNoiDung='Cậu đã tự đọc và sửa được một mạch vẽ toàn bằng kí hiệu'),
    # Chặng 4 (màn 16-20): bảng 8×5, toàn kí hiệu, không sơ đồ, không gợi ý
    16: dict(Ten='Đường vòng dài', MoDau='Mạch dài lắm, cậu nhớ lắp cả điốt, dây thì thừa cũng được', GoiY1='',
             SoTayTieuDe='Mạch dài', SoTayNoiDung='Mạch dài vòng qua ô cấm vẫn chỉ cần một vòng kín'),
    17: dict(Ten='Mạch quanh co', MoDau='Có mấy món đang lắp ngược, cậu sửa rồi nối hết dây nhé', GoiY1='',
             SoTayTieuDe='Hai đèn LED', SoTayNoiDung='Hai đèn LED mắc nối tiếp phải cùng chiều dòng điện'),
    18: dict(Ten='Rừng điốt', MoDau='Nhiều điốt quá, cậu xem chiều dòng điện thật kỹ nhé', GoiY1='',
             SoTayTieuDe='Nhiều điốt', SoTayNoiDung='Nhiều điốt nối tiếp thì cái nào cũng phải đúng chiều'),
    19: dict(Ten='Thêm đèn LED', MoDau='Mạch còn thiếu một đèn LED, có mấy dây đặt nhầm chỗ đó', GoiY1='',
             SoTayTieuDe='Công tắc trong mạch', SoTayNoiDung='Công tắc ở đâu trong vòng mạch cũng bật tắt được cả mạch'),
    20: dict(Ten='Thắp sáng cả làng', MoDau='Màn cuối rồi, cậu sửa mạch này là cả làng sáng đèn', GoiY1='',
             SoTayTieuDe='Dòng điện đi một vòng', SoTayNoiDung='Dòng điện ra từ cực + qua mọi đèn rồi mới về cực −'),
}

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
    m = dict(LOI[lv])
    m.update(CoSan=cosan, LoiGiai=giai, DapAn=dap, Khay=KHAY[lv], Luoi='%d×%d' % (rong, max(h for _, h in da) + 1))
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
    m['SoTayNoiDung'] = m['SoTayNoiDung'].replace('cực −', 'cực\u00a0−').replace('cực +', 'cực\u00a0+')   # không tách dòng giữa 'cực' và dấu
    MAN[lv] = m

DAU = '''# Bộ 20 màn theo file Excel "15-Level-Điện-Đóm.xlsx" (màn 1-15, 18/11) và "20-Level-Điện-Đóm.xlsx" (màn 16-20, 24/11) của nhóm. File này do tools/excel_15_level.py viết ra;
# muốn đổi đề thì sửa Excel rồi chạy lại script đó. Lời thoại sửa trong file Word rồi nhập bằng tools/nhap_loi_thoai_nhom.py.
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
#   Nhoe = ô nhòe trên sơ đồ; DungCho = linh kiện phải đặt đúng ô như sơ đồ; TuXoay = dây tự xoay đúng khi thả (màn 1).

T, G = 'day_thang', 'day_goc'

'''

# Phần sau MAN (báo lỗi, Sổ tay, câu chung, câu hỏi trắc nghiệm) viết tay ở đây cho gọn một chỗ.
DUOI = '''
# Câu Đóm nói khi bấm Kiểm tra (theo mã KetQua). Mã nào không có ở đây thì giữ câu cũ trong game.
BAO_LOI = {   # đợt 31: câu nào cũng nói thêm vì sao (NGUOC_PIN, NGUOC_DAY, KHAY_CON ghép tên món nên đặt thẳng trong game)
    'TRONG': 'Bảng còn trống nên chưa có mạch để kiểm tra, cậu kéo đồ từ khay lên nhé',
    'E1': 'Mạch còn hở ở ô viền đỏ nên dòng điện chưa chạy hết vòng, cậu nối dây cho khớp nhé',
    'E3': 'Chập mạch rồi, dòng điện chạy thẳng về pin mà không qua đèn nào, cậu nối đèn vào vòng mạch nhé',
    'E4': 'Dòng điện đang vào đầu − của đèn LED nên đèn không sáng, cậu xoay lại cho đúng chiều nhé',
    'DIOT_NGUOC': 'Điốt chỉ cho dòng điện đi một chiều mà đang bị ngược, cậu xoay lại cho đúng chiều nhé',
    'E8': 'Chưa có pin thì không có nguồn điện cho đèn, cậu lắp pin vào trước nhé',
    'SW_OFF': 'Công tắc đang tắt nên mạch bị ngắt, cậu chạm vào để bật nhé',   # màn 12 trở đi (kí hiệu): câu "đang mở ... để đóng" đặt trong game
    'THUA_NGUON': 'Mạch chỉ cần một viên pin, pin thứ hai là thừa, cậu lấy bớt ra nhé',
    'SAI_SO_DO': 'Đèn sáng rồi nhưng chưa giống sơ đồ, thợ điện phải lắp đúng bản vẽ, cậu đặt lại nhé',
    'DEN_NGOAI': 'Đèn ở ô viền đỏ nằm ngoài vòng mạch nên không có dòng điện đi qua, cậu nối nó vào nhé',
    'CT_NGOAI': 'Công tắc ở ô viền đỏ nằm ngoài vòng mạch nên không bật tắt được đèn, cậu nối nó vào nhé',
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
                 (10, 'Dòng điện đi ra từ cực + nên điốt phải xoay theo chiều đó'),
                 (13, 'Kí hiệu điốt là tam giác chạm vào một vạch, mũi tam giác chỉ chiều dòng điện'),
                 (18, 'Nhiều điốt nối tiếp thì cái nào cũng phải đúng chiều')]),
]

# Câu Đóm nói khi chơi (không thuộc màn nào). Khóa = mã trong file Word.
CAU_CHUNG = {
    'THANG': 'Đèn sáng rồi, cảm ơn cậu nhiều nha',
    'KHAY_HET': 'Món này hết rồi',
    'CHUA_KEO': 'Cậu giữ chuột rồi kéo nó lên bảng nhé',
    'CO_SAN': 'Cái này có sẵn, không gỡ được đâu',
    'CO_SAN_XOAY': 'Cái này có sẵn, không xoay được đâu',
    'CAM_KIM': 'Cậu kéo kìm tới món muốn gỡ rồi thả ra nhé',
    'KHONG_GOI_Y': 'Màn này không có gợi ý, cậu tự làm nhé, tớ tin cậu',
}

# Câu hỏi trắc nghiệm sau lần thắng đầu tiên ở màn có đồ hoặc kiến thức mới (đợt 31). Không tính sao.
# Màn: Hoi = câu hỏi (ngắn, vừa một dòng), LuaChon = 3 lựa chọn A B C, Dung = lựa chọn đúng (0 = A, 1 = B, 2 = C),
# GiaiThich = lời Đóm cho từng lựa chọn (tối đa 2 dòng): câu đúng mở đầu "Đúng rồi", câu sai "Chưa đúng ... cậu chọn lại nhé".
TRAC_NGHIEM = {
    1: dict(Hoi='Khi nào đèn trong mạch sáng?',
            LuaChon=['Khi pin, dây và đèn nối thành một vòng kín', 'Khi chỉ nối dây vào một đầu pin', 'Khi đặt đèn thật gần pin'], Dung=0,
            GiaiThich=['Đúng rồi, dòng điện phải chạy được một vòng từ cực + về cực − của pin',
                       'Chưa đúng, nối một đầu thì dòng điện không có đường quay về pin, cậu chọn lại nhé',
                       'Chưa đúng, gần hay xa không quan trọng, mạch có kín không mới quan trọng, cậu chọn lại nhé']),
    6: dict(Hoi='Công tắc trong mạch dùng để làm gì?',
            LuaChon=['Làm cho pin mạnh hơn', 'Nối hoặc ngắt mạch để bật, tắt đèn', 'Đổi chiều dòng điện'], Dung=1,
            GiaiThich=['Chưa đúng, công tắc không thêm điện cho pin, cậu chọn lại nhé',
                       'Đúng rồi, bật công tắc thì mạch kín, tắt công tắc thì mạch hở nên đèn tắt',
                       'Chưa đúng, công tắc chỉ nối hoặc ngắt mạch, không đổi chiều dòng điện, cậu chọn lại nhé']),
    7: dict(Hoi='Vì sao đèn LED lắp ngược không sáng?',
            LuaChon=['Vì đèn LED lắp ngược bị cháy ngay', 'Vì dây nối với đèn LED quá ngắn', 'Vì dòng điện phải đi vào đầu + của đèn LED'], Dung=2,
            GiaiThich=['Chưa đúng, lắp ngược thì đèn LED chỉ không sáng, xoay lại là sáng, cậu chọn lại nhé',
                       'Chưa đúng, dây dài hay ngắn không làm đèn LED tắt, cậu chọn lại nhé',
                       'Đúng rồi, đèn LED chỉ sáng khi dòng điện đi vào đầu + của nó']),
    9: dict(Hoi='Điốt trong mạch có tác dụng gì?',
            LuaChon=['Làm đèn sáng hơn', 'Chỉ cho dòng điện đi qua theo một chiều', 'Tự bật tắt mạch như công tắc'], Dung=1,
            GiaiThich=['Chưa đúng, điốt không làm đèn sáng hơn, cậu chọn lại nhé',
                       'Đúng rồi, điốt lắp ngược thì chặn dòng điện nên đèn không sáng',
                       'Chưa đúng, điốt không bật tắt được, nó chỉ cho dòng điện đi một chiều, cậu chọn lại nhé']),
    10: dict(Hoi='Dòng điện trong mạch đi theo chiều nào?',
             LuaChon=['Từ cực + của pin, qua mạch, về cực −', 'Từ cực − của pin, qua mạch, về cực +', 'Đi theo chiều nào cũng được'], Dung=0,
             GiaiThich=['Đúng rồi, vì thế điốt và đèn LED phải lắp xuôi theo chiều đó',
                        'Chưa đúng, dòng điện ra từ cực + của pin, cậu chọn lại nhé',
                        'Chưa đúng, nếu chiều nào cũng được thì điốt đã không chặn dòng điện, cậu chọn lại nhé']),
    11: dict(Hoi='Trong kí hiệu nguồn điện, vạch dài là gì?',
             LuaChon=['Cực −', 'Dây nối', 'Cực +'], Dung=2,
             GiaiThich=['Chưa đúng, vạch ngắn mới là cực −, cậu chọn lại nhé',
                        'Chưa đúng, hai vạch là hai cực của nguồn điện, cậu chọn lại nhé',
                        'Đúng rồi, vạch dài là cực +, vạch ngắn là cực −']),
    12: dict(Hoi='Kí hiệu công tắc gập lên nghĩa là gì?',
             LuaChon=['Công tắc đang đóng, đèn sáng', 'Công tắc đang mở, mạch hở', 'Công tắc bị hỏng'], Dung=1,
             GiaiThich=['Chưa đúng, nằm thẳng mới là đóng, cậu chọn lại nhé',
                        'Đúng rồi, gập lên là mở nên dòng điện không đi qua được',
                        'Chưa đúng, gập lên chỉ là công tắc đang mở, cậu chọn lại nhé']),
    13: dict(Hoi='Trong kí hiệu điốt, mũi tam giác chỉ gì?',
             LuaChon=['Chiều dòng điện đi qua được', 'Chỗ nối với pin', 'Hướng ánh sáng phát ra'], Dung=0,
             GiaiThich=['Đúng rồi, dòng điện đi xuôi theo mũi tam giác, đi ngược thì bị chặn',
                        'Chưa đúng, điốt nối ở đâu trong mạch cũng được, mũi tam giác chỉ chiều dòng điện, cậu chọn lại nhé',
                        'Chưa đúng, hai mũi tên nhỏ của đèn LED mới chỉ ánh sáng, cậu chọn lại nhé']),
    14: dict(Hoi='Kí hiệu đèn LED khác điốt ở chỗ nào?',
             LuaChon=['Tam giác quay ngược lại', 'Không có vạch', 'Có thêm hai mũi tên nhỏ chỉ ra ngoài'], Dung=2,
             GiaiThich=['Chưa đúng, tam giác vẫn chỉ chiều dòng điện như điốt, cậu chọn lại nhé',
                        'Chưa đúng, đèn LED vẫn có vạch như điốt, cậu chọn lại nhé',
                        'Đúng rồi, hai mũi tên nhỏ là ánh sáng đèn LED phát ra']),
}
'''

with open(OUT, 'w', encoding='utf8') as f:
    f.write(DAU + 'MAN = ' + pprint.pformat(MAN, width=150, sort_dicts=False) + '\n' + DUOI)
print('đã viết', OUT)
