# Dữ liệu L6-L15: layout mạch (khóa), lời giải F2, bẫy F3, viền gợi ý, và chữ trong DuLieuLevel.
# Tọa độ ô (cột, hàng); ô (0,0) trên trái. Huong của dây: day_thang 0 = TP (trái-phải), 1 = TD (trên-dưới);
# day_goc 0 = DP (dưới-phải), 1 = DT (dưới-trái), 2 = TrT (trên-trái), 3 = TrP (trên-phải).
# pin/nguon_kh/ampe/von (có cực): Huong 0 = + ở trên, 1 = + bên phải, 2 = + ở dưới, 3 = + bên trái.
# congtac, den_kh: Huong 0 = ngang, 1 = dọc.  den: Huong 0 = dọc (cạnh trên-dưới), 1 = ngang.
# re_nhanh: Huong 0 = hở trên-trái-phải, 1 = trên-dưới-trái, 2 = trên-dưới-phải, 3 = dưới-trái-phải. CanhNhanh là cạnh dẫn vào nhánh đo.

TP = ('day_thang', 0); TD = ('day_thang', 1)
DP = ('day_goc', 0); DT = ('day_goc', 1); TrT = ('day_goc', 2); TrP = ('day_goc', 3)


def M(c, r, loai, huong=0, khoa=1, bat=None, canh=None):
    d = {'c': c, 'r': r, 'loai': loai, 'huong': huong, 'khoa': khoa}
    if bat is not None:
        d['bat'] = bat
    if canh:
        d['canh'] = canh
    return d


def W(c, r, w, khoa=1):
    return M(c, r, w[0], w[1], khoa)


def row(r, c0, c1, w, khoa=1):
    return [W(c, r, w, khoa) for c in range(c0, c1 + 1)]


KHOA = M  # alias

LEVELS = {}

# ================= L6
LEVELS[6] = dict(
    cohop=1, hoppin_kh='thang',  # hộp pin (ảnh Hoppin_3ngan); khi thắng biến thành kí hiệu nguồn
    khoa=[*row(1, 2, 5, TP), W(6, 1, DT), M(6, 2, 'den', 0), W(6, 3, TD), W(6, 4, TrT), W(2, 3, TP), W(3, 3, DT)],
    dung=[W(3, 4, TrP, 0), W(4, 4, TP, 0), W(5, 4, TP, 0)],
    goiy_o=[(3, 4), (4, 4), (5, 4)],
    khay=dict(pin=1, day_thang=2, day_goc=1, congtac=1),
    sao='L6',
    hint=None,
)
# ================= L7
LEVELS[7] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 0), W(1, 1, DP), *row(1, 2, 4, TP), W(6, 1, DT), M(6, 2, 'congtac', 1, 1, bat=0), W(6, 3, TD), W(6, 4, TrT),
          W(1, 3, TrP), W(2, 3, TP), W(3, 3, DT), W(3, 4, TrP)],
    dung=[M(5, 1, 'den', 1, 0), W(4, 4, TP, 0), W(5, 4, TP, 0)],
    bat_congtac=(6, 2),
    goiy_o=[(5, 1), (4, 4), (5, 4)],
    khay=dict(den=1, nguon_kh=1, day_thang=2, day_goc=1, congtac=1),
)
# ================= L8
LEVELS[8] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 0), W(1, 1, DP), *row(1, 2, 5, TP), W(6, 1, DT), M(6, 2, 'den_kh', 0), W(6, 3, TD), W(6, 4, TrT),
          W(1, 3, TrP), W(2, 3, DT)],
    dung=[W(2, 4, TrP, 0), W(3, 4, TP, 0), M(4, 4, 'congtac', 0, 0, bat=1), W(5, 4, TP, 0)],
    yeu_cau_bat_tat=True,
    can_congtac=True,
    goiy_o=[(2, 4), (3, 4), (4, 4), (5, 4)],
    khay=dict(congtac=1, day_thang=3, day_goc=1, nguon_kh=1),
)
# ================= L9
LEVELS[9] = dict(
    cohop=0,
    khoa=[],
    o_khoa=[(0, 2), (2, 1), (2, 3), (4, 2), (5, 2), (7, 1), (7, 3)],
    dung=[W(3, 1, DP, 0), W(6, 1, DT, 0), W(6, 3, TrT, 0), W(3, 3, TrP, 0),
          M(4, 1, 'nguon_kh', 3, 0), M(5, 1, 'den_kh', 1, 0), W(6, 2, TD, 0),
          W(5, 3, TP, 0), M(4, 3, 'congtac_kh', 0, 0, bat=1), W(3, 2, TD, 0)],
    thang_tuy_y=True,
    can_congtac=True,
    goiy_o=[(3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (5, 3), (4, 3), (3, 3), (3, 2)],
    khay=dict(nguon_kh=1, den_kh=1, congtac_kh=1, day_thang=3, day_goc=4),
)
# ================= L10
LEVELS[10] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 0), M(6, 2, 'den_kh', 0)],
    ban=[W(1, 1, DP, 0), W(2, 1, TP, 0), M(3, 1, 'vat_thuoc', 0, 0), W(4, 1, TP, 0), W(5, 1, TP, 0), W(6, 1, DT, 0),
         W(6, 3, DP, 0), W(5, 3, TP, 0), M(4, 3, 'congtac_kh', 0, 0, bat=0), W(3, 3, TP, 0), W(2, 3, TP, 0), W(1, 3, TrP, 0)],
    dung=[W(1, 1, DP, 0), W(2, 1, TP, 0), M(3, 1, 'day_thang', 0, 0), W(4, 1, TP, 0), W(5, 1, TP, 0), W(6, 1, DT, 0),
          W(6, 3, TrT, 0), W(5, 3, TP, 0), M(4, 3, 'congtac_kh', 0, 0, bat=1), W(3, 3, TP, 0), W(2, 3, TP, 0), W(1, 3, TrP, 0)],
    xoa_dung=[(3, 1), (6, 3), (4, 3)],
    goiy_o=[(3, 1), (6, 3), (4, 3)],
    khay=dict(day_thang=1, dinh=1),
)
# ================= L11
LEVELS[11] = dict(
    cohop=0,
    khoa=[M(3, 1, 'nguon_kh', 3), W(2, 1, TP), W(1, 1, DP), M(1, 2, 'congtac_kh', 1, 1, bat=1), W(1, 3, TrP), W(2, 3, TP), W(3, 3, TP),
          M(4, 3, 'den_kh', 1), W(5, 3, TP), W(6, 3, TrT), W(6, 1, DT), W(5, 1, TP), W(4, 1, TP)],
    only=[(6, 2)],
    dung=[M(6, 2, 'ampe', 2, 0)],
    goiy_o=[(6, 2)],
    khay=dict(ampe=1, pin=1, day_thang=1, day_goc=1),
)
# ================= L12
LEVELS[12] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 2), W(1, 3, TD), W(1, 4, TrP), W(2, 4, TP), M(6, 2, 'den_kh', 0), W(6, 1, DT), *row(1, 2, 5, TP), W(1, 1, DP)],
    o_khoa=[(4, 4), (5, 4)],
    dung=[W(3, 4, TrT, 0), W(3, 3, DP, 0), M(4, 3, 'ampe', 3, 0), W(5, 3, TP, 0), W(6, 3, TrT, 0)],
    goiy_o=[(3, 4), (3, 3), (4, 3), (5, 3), (6, 3)],
    khay=dict(ampe=1, day_thang=2, day_goc=3),
)
# ================= L13
LEVELS[13] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 0), W(1, 1, DP), M(2, 1, 're_nhanh', 0, 1, canh='tren'), W(3, 1, TP), M(4, 1, 'den_kh', 1), W(5, 1, TP),
          M(6, 1, 're_nhanh', 1, 1, canh='tren'), W(6, 2, TD), W(6, 3, TrT), M(4, 3, 'congtac_kh', 0, 1, bat=1), W(3, 3, TP), W(2, 3, TP), W(1, 3, TrP)],
    dung=[W(5, 3, TP, 0), W(2, 0, DP, 0), M(3, 0, 'von', 3, 0), W(4, 0, TP, 0), W(5, 0, TP, 0), W(6, 0, DT, 0)],
    goiy_o=[(5, 3), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)],
    khay=dict(von=1, day_thang=3, day_goc=2),
    dung_von_ten='von',
)
# ================= L14
LEVELS[14] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 2), W(1, 3, TD), W(1, 4, TrP), W(2, 4, TP), W(3, 4, TP), M(4, 4, 'ampe_kh', 3), W(5, 4, TP), W(6, 4, TrT),
          M(6, 3, 're_nhanh', 2, 1, canh='phai'), M(6, 2, 'den_kh', 0), M(6, 1, 're_nhanh', 2, 1, canh='phai'), W(6, 0, DT), W(5, 0, TP), W(4, 0, TP), W(1, 0, DP), W(1, 1, TD)],
    dung=[W(2, 0, TP, 0), W(3, 0, TP, 0), W(7, 3, TrT, 0), M(7, 2, 'von', 2, 0), W(7, 1, DT, 0)],
    goiy_o=[(2, 0), (3, 0), (7, 3), (7, 2), (7, 1)],
    khay=dict(von=1, pin=1, day_thang=2, day_goc=2),
)
# ================= L15
LEVELS[15] = dict(
    cohop=0,
    khoa=[M(1, 2, 'nguon_kh', 0), W(1, 1, DP), M(4, 1, 're_nhanh', 0, 1, canh='tren'), M(5, 1, 'den_kh', 1), M(6, 1, 're_nhanh', 1, 1, canh='tren'),
          W(6, 3, TrT), W(1, 3, TrP)],
    dung=[W(2, 1, TP, 0), M(3, 1, 'ampe_kh', 3, 0), M(6, 2, 'congtac_kh', 1, 0, bat=1), W(5, 3, TP, 0), W(4, 3, TP, 0), W(3, 3, TP, 0), W(2, 3, TP, 0),
          W(4, 0, DP, 0), M(5, 0, 'von_kh', 3, 0), W(6, 0, DT, 0)],
    goiy_o=[(2, 1), (3, 1), (6, 2), (5, 3), (4, 3), (3, 3), (2, 3), (4, 0), (5, 0), (6, 0)],
    khay=dict(ampe_kh=1, von_kh=1, congtac_kh=1, day_thang=5, day_goc=2),
    yeu_cau_bat_tat=True,
    can_ampe=True, can_von=True, can_congtac=True,
)

TEXT = {
    6: dict(Ten='Bản vẽ đầu tiên', BaiHoc='Kí hiệu nguồn điện', NhiemVu='Nối chỗ dây đứt để đèn sáng.',
            MoDau='Bác thợ điện bảo: thắp được đèn thì bác chỉ cho cách vẽ mạch lên giấy.',
            GoiY1='Đường dây dưới bị đứt ba ô.', GoiY2='Cần một đoạn góc để rẽ sang phải.',
            GoiY3='Ô (3,4) đặt dây góc trên-phải, hai ô sau là dây thẳng.',
            SoTayTieuDe='Kí hiệu nguồn điện',
            SoTayNoiDung='Trong sơ đồ mạch điện, nguồn điện vẽ bằng hai vạch song song: vạch dài là cực +, vạch ngắn là cực −.'),
    7: dict(Ten='Đèn hóa vòng tròn', BaiHoc='Kí hiệu bóng đèn', NhiemVu='Lắp bóng đèn vào sơ đồ cho mạch kín, rồi đóng công tắc.',
            MoDau='Trên bản vẽ không có bóng đèn tròn tròn đâu. Cậu lắp vào thử xem nó thành hình gì!',
            GoiY1='Còn một ô trống ở hàng trên và hai ô ở hàng dưới.', GoiY2='Công tắc đang mở, nhớ bấm cho nó đóng lại.',
            GoiY3='Đèn ở (5,1), hai dây thẳng ở (4,4) và (5,4).',
            SoTayTieuDe='Kí hiệu bóng đèn', SoTayNoiDung='Bóng đèn vẽ bằng vòng tròn có dấu chéo bên trong.'),
    8: dict(Ten='Công tắc trên giấy', BaiHoc='Kí hiệu công tắc', NhiemVu='Lắp mạch có công tắc, rồi bật tắt theo lời Đóm.',
            MoDau='Công tắc trên bản vẽ cũng biết đóng mở đấy, cậu thử xem.',
            GoiY1='Từ ô (2,3) dây phải đi xuống hàng dưới.', GoiY2='Công tắc đặt vào một trong ba ô thẳng ở hàng dưới.',
            GoiY3='(2,4) góc trên-phải, rồi ba ô thẳng, một ô là công tắc.',
            SoTayTieuDe='Kí hiệu công tắc', SoTayNoiDung='Công tắc mở vẽ thanh gạch chéo hở ra. Công tắc đóng vẽ thanh nằm sát, nối liền mạch.'),
    9: dict(Ten='Tự vẽ mạch nhà Đóm', BaiHoc='Sơ đồ mạch điện', NhiemVu='Tự lắp cả mạch: nguồn, đèn, công tắc. Dây có hạn, tính trước nhé.',
            MoDau='Lần này bác để cậu tự vẽ từ đầu. Chỉ có 7 đoạn dây thôi đấy!',
            GoiY1='Mạch kín là một vòng khép lại, cần đủ 4 góc.', GoiY2='3 kí hiệu và 3 dây thẳng xếp vào 6 ô cạnh của một hình chữ nhật.',
            GoiY3='Mình khoanh mờ 10 ô của một lời giải mẫu trong 3 giây.',
            SoTayTieuDe='Sơ đồ mạch điện', SoTayNoiDung='Sơ đồ mạch điện dùng kí hiệu thay cho hình vẽ thật, vẽ nhanh hơn và ai nhìn cũng hiểu giống nhau.'),
    10: dict(Ten='Ai phá mạch điện?', BaiHoc='Tìm lỗi mạch', NhiemVu='Có 3 chỗ hỏng. Tìm và sửa cho đèn sáng.',
             MoDau='Đêm qua có đứa nghịch ngợm phá mạch nhà tớ! Cậu làm thám tử giúp tớ nhé.',
             GoiY1='Có một vật không dẫn điện đang nằm trên dây.', GoiY2='Có một đoạn dây góc quay sai hướng.',
             GoiY3='Nhìn kĩ kí hiệu công tắc: nó đang đóng hay mở?',
             SoTayTieuDe='Mẹo tìm lỗi mạch', SoTayNoiDung='Mạch không chạy thì kiểm tra lần lượt: có vật cách điện không, dây có nối kín không, công tắc đã đóng chưa.'),
    11: dict(Ten='Đồng hồ đo dòng', BaiHoc='Ampe kế', NhiemVu='Lắp ampe kế để đo dòng điện chạy qua đèn.',
             MoDau='Bác trưởng trạm muốn biết dòng điện qua đèn mạnh cỡ nào. Nhờ cậu lắp đồng hồ đo!',
             GoiY1='Dòng điện chạy từ cực + của nguồn. Lần theo dây xem nó đi qua ô trống theo chiều nào.',
             GoiY2='Dòng điện đi qua ô trống từ dưới lên.', GoiY3='Xoay ampe kế cho chốt + ở dưới.',
             SoTayTieuDe='Ampe kế',
             SoTayNoiDung='Ampe kế đo cường độ dòng điện, đơn vị ampe (A). Ampe kế mắc nối tiếp với đèn, chốt + nối về phía cực + của nguồn.'),
    12: dict(Ten='Chữ A trong vòng tròn', BaiHoc='Kí hiệu ampe kế', NhiemVu='Nối mạch từ đầu dây dưới tới đèn, có ampe kế đúng chiều.',
             MoDau='Nguồn lần này đặt ngược đấy. Lần theo dòng điện cho kĩ trước khi lắp nhé.',
             GoiY1='Cực + của nguồn ở dưới, dòng điện đi ra từ dây hàng dưới.', GoiY2='Hàng dưới bị khóa, phải vòng lên hàng 3.',
             GoiY3='Mình khoanh mờ lời giải trong 3 giây.',
             SoTayTieuDe='Kí hiệu ampe kế', SoTayNoiDung='Ampe kế vẽ bằng vòng tròn có chữ A, ghi dấu + và − ở hai chốt.'),
    13: dict(Ten='Đồng hồ đứng ngoài', BaiHoc='Vôn kế', NhiemVu='Đo hiệu điện thế giữa hai đầu bóng đèn.',
             MoDau='Đồng hồ này lạ lắm, nó không đứng trên đường dây mà đứng bên cạnh đèn.',
             GoiY1='Mạch chính còn hở một ô. Nối nó bằng dây thôi.', GoiY2='Vôn kế đặt ở đường vòng phía trên, nối hai đầu bóng đèn.',
             GoiY3='Chốt + của vôn kế quay về điểm rẽ gần cực + hơn (bên trái).',
             SoTayTieuDe='Vôn kế',
             SoTayNoiDung='Vôn kế đo hiệu điện thế, đơn vị vôn (V). Vôn kế mắc song song với bóng đèn, chốt + nối về phía cực + của nguồn.'),
    14: dict(Ten='Chữ V trong vòng tròn', BaiHoc='Kí hiệu vôn kế', NhiemVu='Nối kín mạch, rồi mắc vôn kế đo hai đầu bóng đèn.',
             MoDau='Trạm đo cần cả hai đồng hồ chạy cùng lúc. Ampe kế lắp rồi, còn vôn kế!',
             GoiY1='Hàng trên cùng còn hở hai ô.', GoiY2='Dòng điện vào đèn từ dưới lên, nên điểm rẽ dưới gần cực + hơn.',
             GoiY3='Vôn kế ở (7,2), chốt + ở dưới.',
             SoTayTieuDe='Kí hiệu vôn kế', SoTayNoiDung='Vôn kế vẽ bằng vòng tròn có chữ V, ghi dấu + và − ở hai chốt.'),
    15: dict(Ten='Trạm đo của làng', BaiHoc='Mạch đo tổng hợp', NhiemVu='Lắp đủ ampe kế, vôn kế, công tắc để trạm đo hoạt động.',
             MoDau='Cả làng chờ trạm đo sáng đèn. Lần này cậu tự chọn chỗ đặt từng đồng hồ!',
             GoiY1='Ampe kế nằm trên đường dây chính, vôn kế nằm ở đường vòng nối hai đầu đèn.',
             GoiY2='Chốt + luôn quay về phía dòng điện đi tới. Ở hàng dưới, dòng điện đi từ phải sang trái.',
             GoiY3='Mình khoanh mờ một lời giải đúng trong 3 giây.',
             SoTayTieuDe='Mạch hở thì không có dòng điện', SoTayNoiDung='Khi công tắc mở, mạch hở, không có dòng điện chạy qua. Ampe kế chỉ 0.'),
}

BAN_ROWS = []

# L10: lời giải F2 thay 3 chỗ; F3 (trước khi sửa) chính là layout "ban" (mạch hỏng).
# Người chơi nhìn thấy layout "ban" lúc vào màn: mọi mảnh trừ nguồn và đèn là Khoa=0 (gỡ/xoay được).
