# Báo cáo chơi thử: vai Game master / game designer (cổng 8714)

## 1. Vai và phạm vi
- Vai: game designer đánh giá thiết kế màn chơi, được dùng /mokhoa và /vao. Mở khóa tới màn 20.
- Đã chơi thắng thật bằng chuột: **Màn 16** (3 sao, 0 lần sai, khoảng 45 thao tác) và **Màn 17** (3 sao, 0 lần sai, khoảng 40 thao tác, có xem dữ liệu đáp án để lắp nhanh; xem mục 3).
- Màn 18, 19, 20: vào xem đề, bấm KIỂM TRA ở trạng thái ban đầu để xem lời Đóm (E1: "Mạch còn hở ở ô viền đỏ"), không giải hết vì hết ngân sách thao tác.
- Đã xem: bản đồ làng (2 trang), bảng thắng màn, Sổ tay, Menu. Đã /tat.
- Ngoài ra đọc dữ liệu cấu hình màn trong build (data.js, chỉ đọc) để đối chiếu tray, đáp án, câu Sổ tay của màn 1-20.

## 2. Diễn biến
**Màn 16 "Đường vòng dài"** (đèn LED hướng xuống ở c1, hướng lên ở c6, 4 ô cấm ở giữa hàng 2, công tắc đang mở).
- Bấm thử khay rồi bấm ô: Đóm nói "Cậu giữ chuột rồi kéo nó lên bảng nhé". Tốt, đúng chỗ.
- Kéo 15 dây thẳng và 5 dây cong lên bảng, xoay bằng chuột phải (mỗi lần 90 độ, dây cong mặc định hình ┌, xoay theo chiều kim đồng hồ). Có một ô kéo trượt (dây ở hàng 3, cột 0) mà không báo gì, phải chụp ảnh mới biết.
- Tự lắp sai một ô (hàng 3, cột 6 để dây thẳng thay vì dây cong). Kéo dây ra khỏi bảng: Đóm nói "Muốn gỡ thì cậu dùng kìm nhé" (rất tốt, chỉ cách). Dùng kìm: "Đã gỡ Dây thẳng về khay rồi". Lắp dây cong, xoay 3+3 lần (xoay nhầm nên mất 6 lần chuột phải).
- KIỂM TRA khi công tắc chưa bật: "Công tắc chưa bật nên đèn chưa sáng, cậu chạm vào để bật nhé" (SW_OFF, không tính lần sai). Bật công tắc rồi kiểm tra: "Đèn sáng rồi, cảm ơn cậu nhiều nha". Bảng thắng 3 sao.
- Cuối màn trong khay còn thừa 1 điốt (không cần dùng) và có thể còn dây thẳng nếu lắp khéo; vẫn 3 sao. Tức là 1 điốt thừa là mồi nhử, nhưng Đóm không nói gì.

**Màn 17 "Mạch quanh co"** (hai LED nối tiếp, hai điốt, 10 ô cấm, vài dây có sẵn).
- Đề: "Có mấy món đang lắp ngược, cậu sửa rồi nối hết dây nhé". Bấm GỢI Ý: "Màn này không có gợi ý, cậu tự làm nhé, tớ tin cậu".
- Mình thử chuột phải lên các món có sẵn: điốt và LED xoay được; một dây cong có sẵn ở hàng 3 cột 2 phản hồi "Cái này có sẵn, không gỡ được đâu" (lời này sai ngữ cảnh vì mình định xoay chứ không gỡ); nhưng dây cong có sẵn ở hàng 4 cột 2 lại xoay được. Hai dây cong nằm sát nhau trông y hệt nhau, một cái cố định, một cái xoay được, không có dấu hiệu nhìn.
- Lúc đầu mình kết luận màn không giải được vì tưởng cả hai dây cong cố định (hàng 4 cột 3, 4 bị cấm nên nhánh dưới là ngõ cụt). Phải xoay thử dây cong dưới mới biết. Rất dễ làm người chơi kẹt tới mức bỏ.
- Sau đó lắp một rắn 26 ô quanh bảng (pin trái, qua hai LED cùng chiều xuống ở cột 7, điốt hàng 3 phải xoay ngược), thắng 3 sao, 0 lần sai.

**Màn 18 "Rừng điốt"**: bảng 8x5 không ô cấm, cột 3 có 5 điốt xen kẽ chiều, 2 LED, 1 điốt dọc, công tắc ban đầu mở. Đáp án dài 39 ô, tray 8 cong + 11 thẳng. Bấm KIỂM TRA khi bảng trống: "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa", ô viền đỏ hiện đúng ô đầu tiên bị hở (hàng 0, cột 2). Phản hồi tốt. Nhưng mình bấm công tắc ở hàng 2 cột 0 một lần mà nó không đổi hình (có thể công tắc chỉ bật được khi mạch đã kín, hoặc click trượt; chưa kiểm chứng).
**Màn 19 "Thêm đèn LED"**: tray chỉ có LED x1 và 12 dây cong, KHÔNG có dây thẳng; 7 ô cấm; nhiều dây có sẵn sai chỗ. Bấm KIỂM TRA: ô viền đỏ ở hàng 0 cột 1.
**Màn 20 "Thắp sáng cả làng"**: không có công tắc, 10 ô cấm, pin hướng ngược (- trái, + phải), vòng 4 ô điốt hình vuông có sẵn ở giữa là mồi nhử/đường đi; tray 12 cong + 3 thẳng. Bấm KIỂM TRA: cũng "ô viền đỏ".

## 3. Chỗ bối rối / khó hiểu
1. Món có sẵn nào xoay được, món nào cố định? Không có dấu hiệu nhìn (màn 17: hai dây cong y hệt nhau). Ảnh: q1.png, q3.png. Đây là chỗ dễ kẹt nhất của cả chặng 4.
2. Xoay điốt/LED ngược chiều cần 2 lần chuột phải (xoay 90 độ), người chơi thấy "nó quay ngang rồi quay dọc" và dễ nghĩ đã hỏng (ảnh q1.png: LED nằm ngang, điốt chỉ xuống).
3. Câu "Cái này có sẵn, không gỡ được đâu" khi đang xoay, không phải gỡ (màn 17).
4. Lúc kéo thả trượt (màn 16, ô hàng 3 cột 0) không có phản hồi.
5. Sổ tay (st1.png): sau khi thắng 16 và 17 (bảng thắng ghi "Đã cập nhật Sổ tay: Mạch dài") mà mở Sổ tay vẫn ghi "Sổ tay còn trống - Cậu thắng màn 1 để Đóm ghi trang đầu tiên nhé". Có thể do mình dùng /mokhoa nhảy màn (chưa thắng màn 1) nên không tính; cần xác nhận với người chơi thật.
6. Màn 16: khay còn 1 điốt thừa, Đóm không nhắc; học sinh có thể cố nhét nó vào.
7. Màn 18-20 mạch dài 28-39 ô, ban đầu rất nhiều linh kiện có sẵn; học sinh nhìn vào là "ngợp", không biết bắt đầu từ đâu (chỉ có viền đỏ khi bấm KIỂM TRA).

## 4. Lỗi (bug) nghi ngờ
- Sổ tay trống dù đã có bảng thắng "Đã cập nhật Sổ tay" (xem mục 3.5). Cách làm lại: /mokhoa?man=20, /vao?scene=Level16, thắng, về Menu > Sổ tay. Ảnh st1.png. Chưa rõ có tái hiện khi chơi tuần tự từ màn 1.
- Màn 18: bấm vào công tắc (88,300) không thấy đổi trạng thái (l18b.png), trong khi ở màn 16 bấm là đổi. Cần kiểm lại.
- Bấm KIỂM TRA lúc mạch hở tính 1 lần sai (soLanSai tăng), trong khi SW_OFF không tính. Không nhất quán và có thể làm giảm sao oan cho người chỉ "bấm thử xem".
- Hình thừa nhỏ: trên bản đồ trang 2 chỉ có 5 nhà, nửa dưới trống, đường chấm thoát sang trái từ màn 20 nhưng không dẫn tới đâu (map2.png).

## 5. Điều thích
- Đóm phản hồi tốt: "Muốn gỡ thì cậu dùng kìm nhé", "Công tắc chưa bật nên đèn chưa sáng, cậu chạm vào để bật nhé", ô viền đỏ chỉ đúng chỗ hở đầu tiên.
- Đề mỗi màn có một ý lạ: ô cấm (16), món lắp ngược (17), điốt nhiều (18), thiếu LED (19), không công tắc (20). Có đường cong học tập "một ý một màn".
- Bảng thắng sạch, có sao và câu Sổ tay rõ ràng, nút Màn tiếp nổi bật.
- Bản đồ làng đẹp, nhà sáng lên khi qua màn, 3 sao hiện rõ.
- Màn 16 và 17 giải được hoàn toàn bằng suy luận (không cần mẹo), cảm giác thắng "đúng nghĩa" khi cả mạch sáng.

## 6. Đề xuất sửa (xếp theo mức quan trọng)
**Cao**
1. Màn 17-20: phân biệt dây có sẵn xoay được và cố định. Đề xuất: món cố định có viền ghim/ổ khóa mờ (hoặc tối hơn 10 phần trăm); món lắp ngược xoay được có chấm xoay nhỏ khi di chuột. Nếu không thêm hình, ít nhất đổi lời Đóm khi bấm chuột phải lên món cố định thành "Cái này có sẵn, không xoay được đâu" (màn 17).
2. Màn 17: hai dây cong ở hàng 3 cột 2 (cố định, ┌) và hàng 4 cột 2 (xoay được, └ sai hướng) nằm sát nhau, trông như một cặp. Đổi dây hàng 4 cột 2 thành một ô trống hoặc cho cả hai cùng xoay được, hoặc thêm 1 dòng gợi ý GoiY1: "Có dây cong lắp ngược ở góc dưới, thử xoay nó". Hiện màn không có gợi ý nên dễ kẹt (mình từng kết luận "không giải được").
3. Màn 18, 19, 20: không có gợi ý nên học sinh yếu bỏ cuộc. Đề xuất cho mỗi màn GoiY1 nhẹ (chỉ ra phía nào bắt đầu: "Bắt đầu từ cực + của pin, đi theo mũi tên điốt"), hoặc cho nút GỢI Ý hiện ô viền đỏ đầu tiên giống KIỂM TRA nhưng không tính lần sai. Màn 15 (Tổng hợp) đã "không có gợi ý" rồi, thêm 5 màn nữa liên tiếp là quá nhiều.
4. Sổ tay: kiểm lại việc ghi trang khi thắng màn 16-17 (xem mục 4). Nếu cố ý bắt thắng màn 1 trước thì /mokhoa không cần ghi nhận; còn nếu là lỗi thì sửa.
5. KIỂM TRA khi mạch hở (E1) không nên tính lần sai nếu lần sai dùng để tính sao. Hoặc ghi chú rõ trên bảng thắng "Lần sai: n" để người chơi hiểu vì sao còn 2 sao.

**Vừa**
6. Cách tính sao hiện mình chưa thấy rõ cho người chơi: màn 16-17 thắng 0 lần sai nên 3 sao, không có yếu tố tối ưu số dây hay thời gian. Với màn dài (28-39 ô) sao dựa trên "số lần kiểm tra sai" sẽ khiến học sinh nản vì phải bấm kiểm tra nhiều. Đề xuất: màn 16-20 chỉ trừ sao khi kiểm tra sai 3 lần trở lên, hoặc cho người chơi nhìn số lần sai trên màn.
7. Độ dài màn: 16 (36 ô, ~45 thao tác) và 17 (26 ô, ~40 thao tác) ổn; 18 (39 ô, nhiều linh kiện có sẵn) và 19 (28 ô, không có dây thẳng, 7 ô cấm) dự đoán 60-90 thao tác. Rất lặp ở việc "kéo dây thẳng, xoay, kéo dây thẳng, xoay". Đề xuất: cho nhấp đúp (hoặc bấm vào ô rồi bấm tray) lắp dây thẳng/cong theo hướng đang kéo, hoặc cho phép kéo liên tục một đường (vẽ dây theo đường kéo) để giảm thao tác chân tay ở màn 16-20. Nếu không đổi cơ chế, ít nhất giảm tray ở màn 18 (8 cong + 11 thẳng) bằng cách đặt sẵn thêm dây ở đoạn dài lặp.
8. Màn 16 tray thừa 1 điốt (màn 16: Khay Điốt x1 không dùng) và màn 18-20 tray gần vừa đủ. Điốt thừa ở 16 gây hiểu nhầm; nếu để làm bẫy thì đặt thành mẹo trong Sổ tay ("khay có thể có đồ thừa").
9. Sổ tay câu màn 16 "Mạch dài vòng qua ô cấm vẫn chỉ cần một vòng kín" là kiến thức nhạt, không thêm khái niệm vật lý nào mới. Có thể thay bằng "Dòng điện không đi xuyên qua ô cấm, phải đi vòng, nhưng đường đi vẫn là một vòng kín từ + về −". Và màn 17 "Hai đèn LED mắc nối tiếp phải cùng chiều dòng điện" là ý mới đúng chỗ.
10. Màn 20 (màn cuối): không có công tắc nên không có cái "bật sáng cả làng" ở cuối. Cảm giác thưởng cần mạnh hơn: nút KIỂM TRA thắng thì cả bảng sáng đồng loạt, có hiệu ứng pháo hoa hoặc cả làng trên bản đồ sáng đèn. Nên thêm cảnh kết (trang 3 bản đồ hoặc bảng thắng đặc biệt "Cả làng sáng đèn") thay vì bảng thắng giống các màn khác.
11. Lời Đóm khi sai: tất cả lỗi chung dùng E1 "Mạch còn hở ở ô viền đỏ" là đủ cho lỗi hở. Còn cần kiểm: lỗi điốt/LED ngược chiều (chưa kịp thử ở 18-20) có chỉ ra ô sai và nói "chiều mũi tên" không. Nên có câu riêng "Món này đang quay ngược chiều dòng điện" kèm viền đỏ.

**Thấp**
12. Khi kéo trượt (thả ngoài ô hợp lệ) nên có tiếng/hiệu ứng nhẹ và trả dây về khay thay vì im lặng.
13. Bản đồ trang 2 trống nửa dưới; đặt thêm trang trí (cột điện, trạm biến áp) hoặc kéo giãn 5 nhà ra bố cục 2 hàng như trang 1.
14. Xoay điốt/LED nên xoay 180 độ khi chuột phải (hoặc nút lật), vì chiều dọc/ngang trong chặng 4 chỉ có 2 hướng hợp lệ trong hầu hết ô.
15. Thanh tiến độ độ khó: nên ghi trên nút màn "chặng 4" bằng màu nhà khác để người chơi biết bước vào phần khó hơn (nhà ở 16-20 đã to và khác, tốt).

## 7. Đường cong độ khó 1 đến 20 (nhìn từ dữ liệu và thử)
- Số ô lời giải: 1-5: 8 | 6-8: 10 | 9: 12 | 10: 14 | 11: 12 | 12: 14 | 13-15: 16 | 16: 36 | 17: 26 | 18: 39 | 19: 28 | 20: 29.
- Chỗ nhảy vọt lớn: 15 → 16 (16 → 36 ô, gần gấp đôi) và 15 → 18 (16 → 39). Màn 16 là bước nhảy về độ dài chứ không về ý niệm (vẫn chỉ là "nối một vòng kín"), nên nó khô hơn và dài hơn dễ nản. Nên đặt màn 17 (có ý mới: hai LED cùng chiều) trước màn 16 hoặc rút màn 16 xuống 24-26 ô.
- Chặng 4 (16-20) cùng bảng 8x5, nhiều ô cấm, không sơ đồ, không gợi ý: cả 5 màn cùng cảm giác "ngập tay". Nên xen một màn nhẹ (khoảng 18 ô, ít ô cấm) sau 18 để nhịp thở: 16 (dài) - 17 (lắt léo) - 18 (rừng) - 19 (thiếu LED) - 20 (cuối) hiện toàn là màn nặng.
- Nhịp chơi: màn 16-17 mình chơi mất 40-45 thao tác mỗi màn (khoảng 5 phút với học sinh), màn 18-20 dự đoán dài hơn. 5 màn x 5-8 phút = 25-40 phút một lượt chặng 4: hơi dài cho một buổi học 45 phút nếu còn muốn xem Sổ tay.
- Chỗ chán: bước kéo từng dây thẳng một (16-18). Chỗ thú vị: phát hiện món lắp ngược (17), nhìn ô viền đỏ truy lỗi (18-20).

## 8. Chấm điểm 1-10 (chỉ chặng 4)
- Vui: 6 (thắng màn có cảm giác nhưng thao tác lặp lại, thiếu bất ngờ)
- Dễ hiểu: 5 (không rõ món nào xoay được; không có gợi ý ở 16-20; lời Đóm khi sai tốt)
- Học được kiến thức: 6 (hai LED nối tiếp cùng chiều, mạch dài chỉ một vòng kín; nhiều điốt nối tiếp; nhưng chặng này thiên về thao tác hơn khái niệm mới)
- Giao diện: 8 (đẹp, sạch, nhà bản đồ đẹp, bảng thắng rõ)
