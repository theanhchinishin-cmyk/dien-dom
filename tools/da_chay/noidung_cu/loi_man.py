# LỜI CHỮ CỦA TỪNG MÀN (đợt sửa 6). Sửa chữ ở đây rồi chạy:  python tools/gd6_noidung.py
#
# Quy ước viết:
#   - Gợi ý dẫn dắt 3 bước:  G1 = hỏi để cậu NGHĨ (nhắc kiến thức),  G2 = chỉ chỗ cần NHÌN,  G3 = nói cách LÀM.
#     Không đọc thẳng toạ độ ô (bảng không có số); dùng mốc nhìn thấy được: "hàng dưới cùng", "ngay trên đèn"...
#   - Sổ tay: 1 câu định nghĩa + 1 ví dụ đời thường (bắt đầu bằng "Giống như"/"Ví dụ").
#   - Chữ ở NhiemVu, Ten, BaiHoc hiện bằng font Grian của nhóm: không dùng kí tự · − ⊕ ⊖ → … (Grian không có).
#     Dùng dấu "-" thường thay cho "−" ở các trường này.
#   - MoDau / GoiY / SoTay hiện bằng Lexend: dùng được mọi kí tự.

MAN = {
    'L1': dict(
        NhiemVu='Lắp nguồn điện để bóng đèn sáng.',
        MoDau='Bão làm cả làng mất điện! Kéo thứ làm đèn sáng được từ khay vào ô nét đứt. Vật nằm sai hướng thì chạm nhanh vào nó để xoay.',
        GoiY1='Đèn tự nó không sáng được. Nó cần một thứ "đẩy" điện vào, gọi là nguồn điện. Trong khay, thứ nào là nguồn điện?',
        GoiY2='Điện thoại hết pin cũng đang cần sạc, nó không cho điện được. Thứ cho điện ở đây là viên pin.',
        GoiY3='Kéo Pin vào ô nét đứt. Pin phải đứng dọc để hai đầu chạm hai đầu dây; nếu nó nằm ngang thì chạm nhanh vào nó để xoay.',
        SoTayTieuDe='Nguồn điện',
        SoTayNoiDung='Nguồn điện (như pin) đẩy dòng điện chạy trong dây. Pin có hai đầu: cực dương (+) và cực âm (−). Giống như máy bơm đẩy nước chạy trong ống: không có máy bơm, nước đứng yên; không có pin, đèn không sáng.'),
    'L2': dict(
        NhiemVu='Lắp đủ 3 viên pin vào hộp, đúng chiều + và -.',
        MoDau='Một viên pin yếu quá. Bác Tư cho mượn hộp ba pin đây. Lắp đúng chiều thì đèn mới sáng nhé!',
        GoiY1='Mỗi viên pin có một đầu + và một đầu −. Trong hộp, mỗi ngăn cũng in sẵn dấu + ở một đầu. Cậu thấy dấu + ở ngăn 1 nằm bên nào?',
        GoiY2='Nhìn dấu + in trên từng ngăn: ngăn 1 và ngăn 3 in + bên phải, ngăn 2 in + bên trái. Đầu + của pin (màu đỏ) phải nằm đúng chỗ đó.',
        GoiY3='Kéo pin vào từng ngăn. Pin nằm sai chiều thì chạm nhanh vào nó để lật lại, cho đầu đỏ (+) trùng dấu + của ngăn.',
        SoTayTieuDe='Bộ ba pin',
        SoTayNoiDung='Ba pin nối tiếp (nối đuôi nhau): cực + của pin này chạm cực − của pin kia, nên chúng nằm xen kẽ. Mỗi pin 1,5 V, ba pin cộng lại 4,5 V. Giống như ba bạn đẩy xe nối đuôi nhau cùng một hướng: một bạn quay ngược là xe khó chạy.'),
    'L3': dict(
        NhiemVu='Tìm vật nối chỗ dây bị đứt.',
        MoDau='Chuột gặm đứt dây mất rồi! Cậu tìm thứ gì trong khay nối tạm chỗ đứt được không?',
        GoiY1='Chỗ đứt cần một vật cho dòng điện chạy qua, gọi là vật dẫn điện. Theo cậu, đồ làm bằng gì thì dẫn điện?',
        GoiY2='Đồ kim loại (sắt, inox, đồng) dẫn điện. Đồ nhựa, cao su, gỗ khô thì không. Nhìn khay: thứ nào làm bằng kim loại?',
        GoiY3='Thử kéo thìa inox (thìa ăn cơm sáng bóng) hoặc đinh sắt vào ô nét đứt.',
        SoTayTieuDe='Vật dẫn điện',
        SoTayNoiDung='Vật dẫn điện cho dòng điện chạy qua, ví dụ sắt, inox, đồng. Vật cách điện thì không, ví dụ nhựa, cao su, gỗ khô. Ví dụ: lõi dây điện làm bằng đồng để điện chạy, vỏ ngoài bọc nhựa để ta cầm không bị giật.'),
    'L4': dict(
        NhiemVu='Nối dây từ hộp pin tới đèn LED, đúng cực + và -.',
        MoDau='Đèn LED này kén lắm, nối sai cực là nó không chịu sáng. Hộp pin có hai đầu dây ra: đầu trên là cực +, đầu dưới là cực −.',
        GoiY1='Đèn LED chỉ sáng khi dòng điện đi vào đúng đầu của nó. Cậu tìm xem đèn có ghi dấu ⊕ và ⊖ nhỏ ở đâu?',
        GoiY2='Dấu ⊕ của LED ở bên trái đèn. Dây ra từ cực + của hộp pin (dây phía trên) phải đi tới đầu ⊕ này.',
        GoiY3='Nhìn các ô đang có viền vàng: đó là đường dây đúng (hiện trong 6 giây). Lắp dây thẳng, dây góc theo đúng các ô đó.',
        SoTayTieuDe='Chiều dòng điện',
        SoTayNoiDung='Người ta quy ước: dòng điện chạy ra từ cực + của nguồn, đi theo dây qua các thiết bị, rồi về cực −. Đèn LED giống cửa quay một chiều ở siêu thị: chỉ cho dòng điện vào đầu ⊕ và ra đầu ⊖.'),
    'L5': dict(
        NhiemVu='Lắp mạch có công tắc, rồi bật tắt đèn theo lời Đóm.',
        MoDau='Tớ muốn tự bật tắt đèn như nhà người ta. Lắp công tắc vào đường dây nhé! Chạm nhanh vào công tắc là bật hoặc tắt nó.',
        GoiY1='Công tắc là chỗ ngắt dòng điện. Muốn ngắt được thì nó phải nằm ở đâu: trên đường dây hay bên cạnh?',
        GoiY2='Lần này đầu ⊕ của LED ở phía bên phải. Lần theo dây từ cực + (dây phía trên của hộp pin) xem nó tới đầu nào của đèn.',
        GoiY3='Nhìn các ô đang có viền vàng: đó là đường dây đúng (hiện trong 6 giây). Một ô thẳng trong đó đặt công tắc.',
        SoTayTieuDe='Công tắc',
        SoTayNoiDung='Công tắc đóng (bật): hai đầu chạm nhau, mạch kín, đèn sáng. Công tắc mở (tắt): hai đầu hở ra, mạch hở, đèn tắt. Giống như cây cầu: hạ cầu xuống thì xe qua được, nâng cầu lên thì xe dừng lại.'),
    'L6': dict(
        NhiemVu='Nối chỗ dây đứt để đèn sáng.',
        MoDau='Thợ điện không vẽ hình pin thật lên giấy mà vẽ một kí hiệu đơn giản, như biển báo giao thông. Cậu nối dây cho đèn sáng, rồi xem hộp pin trên bản vẽ trông thế nào nhé!',
        GoiY1='Dòng điện phải đi được một vòng kín. Cậu thử lần theo dây từ hộp pin xem nó bị đứt ở đâu?',
        GoiY2='Dây phía dưới bị đứt ba ô. Ở ô đầu tiên, dây đang đi xuống rồi phải rẽ sang phải, nên cần một dây góc.',
        GoiY3='Ô ngay dưới đoạn dây đang đi xuống: dây góc (nối lên trên và sang phải). Hai ô tiếp theo bên phải: dây thẳng.',
        SoTayTieuDe='Kí hiệu nguồn điện',
        SoTayNoiDung='Trên sơ đồ, cả bộ pin vẽ bằng hai vạch song song: vạch dài là cực +, vạch ngắn là cực −. Giống như biển báo giao thông: không cần vẽ cả chiếc xe, chỉ một hình đơn giản là ai cũng hiểu.'),
    'L7': dict(
        NhiemVu='Lắp bóng đèn cho mạch kín, rồi bật công tắc (còn gọi là đóng công tắc).',
        MoDau='Trên bản vẽ không có bóng đèn tròn tròn đâu. Cậu lắp đèn vào chỗ trống thử xem nó thành hình gì!',
        GoiY1='Mạch cần đủ một vòng kín mới có điện. Cậu thấy trên mạch còn những chỗ nào trống?',
        GoiY2='Còn một ô trống ở hàng trên (giữa hai đoạn dây) và hai ô trống ở hàng dưới cùng. Ô hàng trên là chỗ đặt đèn.',
        GoiY3='Đặt bóng đèn vào ô trống hàng trên, hai dây thẳng vào hai ô hàng dưới. Rồi chạm vào công tắc để đóng nó lại (đóng = bật).',
        SoTayTieuDe='Kí hiệu bóng đèn',
        SoTayNoiDung='Bóng đèn vẽ bằng vòng tròn có dấu chéo bên trong. Giống như hình biểu tượng trên điện thoại: nhìn là biết đó là cái gì, không cần vẽ cả bóng đèn.'),
    'L8': dict(
        NhiemVu='Lắp mạch có công tắc, rồi bật tắt theo lời Đóm.',
        MoDau='Công tắc trên bản vẽ cũng biết đóng mở đấy. Cậu lắp vào rồi chạm vào nó xem trông thế nào nhé.',
        GoiY1='Dây bên trái đang đi xuống. Để chạy được dọc hàng dưới cùng, đến góc nó phải làm gì?',
        GoiY2='Ô dưới cùng bên trái cần một dây góc để rẽ sang phải. Công tắc đặt vào một trong ba ô thẳng ở hàng dưới cùng.',
        GoiY3='Ô dưới cùng bên trái: dây góc (nối lên trên và sang phải). Ba ô tiếp theo: hai dây thẳng và một công tắc.',
        SoTayTieuDe='Kí hiệu công tắc',
        SoTayNoiDung='Công tắc mở vẽ thanh gạch chéo hở ra (đèn tắt). Công tắc đóng vẽ thanh nằm sát, nối liền mạch (đèn sáng). Giống như cánh cổng: mở ra là có khe hở, đóng lại là liền một dải.'),
    'L9': dict(
        NhiemVu='Tự lắp nguồn, đèn, công tắc và dây thành một vòng kín. Dây có hạn!',
        MoDau='Lần này bác để cậu tự vẽ mạch từ đầu. Dây có hạn, tính trước rồi hãy lắp nhé!',
        GoiY1='Mạch kín là một vòng khép lại, như khung ảnh. Khung ảnh có mấy góc? Vậy cần mấy dây góc?',
        GoiY2='Xếp một khung chữ nhật vòng quanh các ổ khóa: 4 góc là dây góc; trên các cạnh còn lại đặt nguồn, đèn, công tắc và 3 dây thẳng.',
        GoiY3='Mình khoanh mờ 10 ô của một lời giải mẫu trong 6 giây. Nhớ chạm vào công tắc để đóng nó.',
        SoTayTieuDe='Sơ đồ mạch điện',
        SoTayNoiDung='Sơ đồ mạch điện dùng kí hiệu thay cho hình vẽ thật, vẽ nhanh hơn và ai nhìn cũng hiểu giống nhau. Giống như bản đồ: không vẽ từng ngôi nhà, chỉ vẽ đường và kí hiệu.'),
    'L10': dict(
        NhiemVu='Có 3 chỗ hỏng. Tìm và sửa cho đèn sáng.',
        MoDau='Đêm qua có đứa nghịch phá mạch nhà tớ! Cậu làm thám tử nhé. Muốn gỡ vật sai ra: kéo cái kìm ở góc phải khay thả lên vật đó.',
        GoiY1='Thám tử kiểm tra lần lượt từng thứ. Lần theo dây từ nguồn: có vật nào không cho điện chạy qua không?',
        GoiY2='Tiếp tục lần theo dây: có đoạn dây góc nào quay sai hướng, không nối vào dây bên cạnh không?',
        GoiY3='Cuối cùng nhìn kí hiệu công tắc: thanh gạch đang hở ra (mở) hay nằm sát (đóng)?',
        SoTayTieuDe='Mẹo tìm lỗi mạch',
        SoTayNoiDung='Mạch không chạy thì kiểm tra lần lượt: có vật cách điện không, dây có nối kín không, công tắc đã đóng chưa. Giống như đèn ở nhà không sáng: xem bóng, xem dây, rồi xem công tắc.'),
    'L11': dict(
        NhiemVu='Lắp ampe kế để đo dòng điện chạy qua đèn.',
        MoDau='Bác trưởng trạm muốn biết dòng điện qua đèn mạnh hay yếu. Ampe kế là đồng hồ đo việc đó. Nó phải nằm ngay trên đường dây để dòng điện chạy xuyên qua nó.',
        GoiY1='Dòng điện chạy ra từ cực + (vạch dài) của nguồn. Cậu thử lần theo dây như đi theo mũi tên: dòng điện đi qua ô trống theo chiều nào?',
        GoiY2='Dòng điện đi qua ô trống từ dưới lên. Ampe kế có hai đầu: đầu + (chấm đỏ) và đầu − (chấm xanh). Dòng điện phải đi vào đầu +.',
        GoiY3='Kéo ampe kế vào ô trống, rồi chạm nhanh để xoay cho đầu + (chấm đỏ) quay xuống dưới.',
        SoTayTieuDe='Ampe kế',
        SoTayNoiDung='Ampe kế đo cường độ dòng điện (điện chạy mạnh hay yếu), đơn vị ampe (A). Nó mắc nối tiếp: nằm ngay trên đường dây, dòng điện chạy xuyên qua nó, vào chốt + (đỏ) và ra chốt − (xanh). Giống như trạm đếm xe đặt ngay trên đường: xe nào qua cũng được đếm.'),
    'L12': dict(
        NhiemVu='Nối mạch từ đầu dây dưới tới đèn, có ampe kế đúng chiều.',
        MoDau='Lần này nguồn quay đầu: cực + (vạch dài) ở phía dưới. Lần theo dòng điện cho kĩ trước khi lắp nhé.',
        GoiY1='Nguồn đang quay đầu. Cực + (vạch dài) ở trên hay ở dưới? Vậy dòng điện chạy ra từ đoạn dây nào?',
        GoiY2='Dòng điện chạy ra từ đoạn dây phía dưới. Hàng dưới cùng có ổ khóa chặn, nên dây phải vòng lên hàng ngay trên rồi mới đi sang phải.',
        GoiY3='Đặt ampe kế trên đoạn dây đi ngang, chạm nhanh để xoay cho đầu + (đỏ) quay về phía dòng điện tới (bên trái).',
        SoTayTieuDe='Kí hiệu ampe kế',
        SoTayNoiDung='Ampe kế vẽ bằng vòng tròn có chữ A, ghi dấu + và − ở hai chốt. Chữ A là chữ đầu của ampe, đơn vị đo dòng điện.'),
    'L13': dict(
        NhiemVu='Đo hiệu điện thế giữa hai đầu bóng đèn.',
        MoDau='Vôn kế đo "sức đẩy" của điện ở hai đầu bóng đèn (gọi là hiệu điện thế). Nó không nằm trên đường chính mà nằm trên một đường vòng riêng, nối vào hai đầu đèn.',
        GoiY1='Trước hết, mạch chính phải kín đã. Cậu thấy mạch chính còn hở ở đâu?',
        GoiY2='Mạch chính còn hở một ô: nối bằng dây. Phía trên đèn có một đường vòng nối hai chỗ rẽ ở hai bên đèn. Vôn kế đặt trên đường vòng đó.',
        GoiY3='Đặt vôn kế trên đường vòng, chạm nhanh để xoay cho đầu + (đỏ) quay về phía chỗ rẽ gần cực + của nguồn hơn (bên trái).',
        SoTayTieuDe='Vôn kế',
        SoTayNoiDung='Vôn kế đo hiệu điện thế, đơn vị vôn (V). Nó mắc song song: nối vào hai đầu đèn bằng một đường vòng riêng. Giống như đo độ dốc của con dốc: phải đặt thước ở cả chân dốc và đỉnh dốc, chứ không đứng chặn giữa đường.'),
    'L14': dict(
        NhiemVu='Nối kín mạch, rồi mắc vôn kế đo hai đầu bóng đèn.',
        MoDau='Trạm đo cần cả hai đồng hồ chạy cùng lúc. Ampe kế (vòng tròn chữ A) lắp rồi, còn vôn kế!',
        GoiY1='Trước hết mạch chính phải kín. Cậu thấy hàng nào còn hở?',
        GoiY2='Hàng trên cùng còn hở hai ô: nối bằng dây thẳng. Dòng điện vào đèn từ dưới lên, nên chỗ rẽ phía dưới gần cực + hơn.',
        GoiY3='Vôn kế đặt ở cột ngoài cùng bên phải, giữa hai chỗ rẽ. Chạm nhanh để xoay cho đầu + (đỏ) quay xuống dưới.',
        SoTayTieuDe='Kí hiệu vôn kế',
        SoTayNoiDung='Vôn kế vẽ bằng vòng tròn có chữ V, ghi dấu + và − ở hai chốt. Chữ V là chữ đầu của vôn, đơn vị đo hiệu điện thế.'),
    'L15': dict(
        NhiemVu='Lắp đủ ampe kế, vôn kế, công tắc để trạm đo hoạt động.',
        MoDau='Cả làng chờ trạm đo sáng đèn. Lần này cậu tự chọn chỗ đặt từng đồng hồ!',
        GoiY1='Nhớ lại: ampe kế phải nằm ở đâu, vôn kế phải nằm ở đâu? Một cái trên đường chính, một cái trên đường vòng.',
        GoiY2='Ampe kế đặt trên đường dây chính (hàng trên, bên trái đèn). Vôn kế đặt trên đường vòng phía trên đèn. Công tắc đặt ở cột bên phải.',
        GoiY3='Mình khoanh mờ một lời giải đúng trong 6 giây. Đầu + của đồng hồ luôn quay về phía dòng điện đi tới.',
        SoTayTieuDe='Mạch hở thì không có dòng điện',
        SoTayNoiDung='Công tắc mở thì mạch hở, không có dòng điện: ampe kế chỉ 0 A, vôn kế ở hai đầu đèn cũng chỉ 0 V. Giống như vòi nước khóa lại: nước không chảy, đồng hồ nước đứng yên.'),
}

# Lời Đóm khi một vật vừa đổi sang kí hiệu (màn 6, 7, 8, 12, 14).
KI_HIEU = {
    'L6': 'Hộp pin đổi thành kí hiệu nguồn: hai vạch song song, vạch dài là cực +.',
    'L7': 'Bóng đèn đổi thành vòng tròn có dấu chéo. Trên bản vẽ, đèn là kí hiệu này.',
    'L8': 'Công tắc đổi thành thanh gạch: hở ra là mở, nằm sát là đóng.',
    'L12': 'Ampe kế đổi thành vòng tròn có chữ A.',
    'L14': 'Vôn kế đổi thành vòng tròn có chữ V.',
}
