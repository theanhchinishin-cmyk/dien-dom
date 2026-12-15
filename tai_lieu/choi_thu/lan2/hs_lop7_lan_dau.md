# Báo cáo chơi thử: hs_lop7_lan_dau (cổng 8721, bản build27 ngày 13/12)

## 1. Vai và tiến độ
Vai: học sinh lớp 7, lần đầu chơi, không ai chỉ. Không nhảy màn, không dùng /mokhoa hay /vao.
Đường đi: Menu, CHƠI, bản đồ làng, màn 1, 2, 3, 4, 5, 6, rồi vào màn 7 (chỉ đọc thẻ "Đồ mới: Đèn LED", chưa chơi vì hết quỹ thao tác).
Kết quả sao: màn 1 được 3 sao, màn 2 được 3 sao, màn 3 được 2 sao, màn 4 được 2 sao, màn 5 được 3 sao, màn 6 được 1 sao.
Số lần bấm KIỂM TRA sai: chỉ màn 6 sai 1 lần (KHAY_CON). Các màn khác đều đúng ngay lần đầu.
Số thao tác: khoảng 130 lệnh gửi cho game (kể cả chụp ảnh).

Lưu ý quan trọng về cách chơi: màn 5 (băng chuyền) tôi không thể chộp đồ bằng tay vì mỗi lần nhìn ảnh mất khoảng 12 giây, trong khi đồ chạy hết khay chỉ trong khoảng 10 giây. Tôi viết một đoạn script nhỏ tự đọc ảnh chụp, nhận ra hình dây, rồi kéo ngay (độ trễ khoảng 1 giây). Người thật chơi trực tiếp sẽ dễ hơn tôi nhiều. Tôi không dùng script cho các màn khác.

## 2. Diễn biến (nghĩ gì, làm gì, game trả lời gì)

Menu (m01): logo "ĐIỆN ĐOM" đẹp, nút CHƠI rất rõ. Tôi bấm CHƠI.

Bản đồ làng (m02): 15 ngôi nhà giống hệt nhau, ngôi nào cũng có 3 sao xám. Em không biết nhà nào đã mở, nhà nào còn khóa. Em đoán bấm nhà số 01 và đúng.

Màn 1, "Lắp dây" (m03 đến m08):
- Đóm nói: "Mạch thiếu một đoạn dây, cậu kéo dây từ khay vào ô trống nhé". Câu này rõ, và em hiểu ngay là phải kéo từ khay.
- Vài giây đầu chưa thấy Đóm, khay và nút (m03). Phải chờ khoảng 3 đến 4 giây mới hiện hết. Em tưởng game bị đơ.
- Em thấy một ô vuông xám giữa mạch (cột 3, hàng 2) và kéo dây thả vào đó. Không có gì xảy ra, không có lời báo lỗi (m05). Em bối rối. Em thử thả vào chỗ hở thật của dây, ở hàng 1, thì dây khớp vào (m06).
- Bấm KIỂM TRA: Đóm nói "Đèn sáng rồi, cảm ơn cậu nhiều nha". Bảng "Hoàn thành màn 1!" hiện 3 sao và dòng "Đã cập nhật Sổ tay: Mạch kín - Dòng điện chỉ chạy khi mạch nối thành một vòng kín". Em thấy dòng này rất hay, đúng kiến thức lớp 7.

Màn 2, "Xoay dây" (m09 đến m12):
- Đóm: "Có dây nằm sai hướng, cậu bấm chuột phải vào dây để xoay nhé". Học được cách xoay ngay, không cần ai chỉ. Thích chỗ này.
- Có 2 chỗ cần sửa: một dây thẳng nằm ngang giữa mạch phải xoay đứng, và một góc bên phải phải xoay. Đóm chỉ nói "có dây nằm sai hướng" nên em phải tự tìm hết. Em tìm ra nhờ nhìn mạch hở ở đâu.
- Xong được 3 sao. Bảng hiện "Đồ mới cho màn sau: Kìm" (ảnh icon kìm rất nhỏ).

Màn 3, "Gỡ dây bằng kìm" (m13 đến m19):
- Vào màn có ngay thẻ "Đồ mới: Kìm". Thẻ viết: "Kéo kìm thả lên món đặt nhầm để gỡ về khay. Gỡ xong thì lắp lại món đó cho đúng chỗ." Rất dễ hiểu, có hình lớn. Em bấm HIỂU RỒI.
- Đóm: "Hai dây đặt nhầm chỗ, cậu kéo kìm thả lên dây để gỡ rồi lắp lại". Em kéo kìm, game báo "Đã gỡ Dây thẳng về khay rồi". Gỡ được, lắp lại rồi xoay đúng.
- Em phải xoay dây thẳng sau khi thả vì nó rơi xuống nằm ngang. Em làm được nhờ màn 2.
- Kết quả 2 sao. Em không biết vì sao mất 1 sao. Em không bấm gợi ý, không bấm sai lần nào (m19).

Màn 4, "Tháo dây lỗi" (m20 đến m23):
- Đóm: "Mạch có dây lắp nhầm, cậu dùng kìm tháo ra rồi lắp lại nha". Màn này khó hơn: có pin, 3 dây cong, 2 dây thẳng, kìm, nhưng gần như phải tự dựng cả mạch quanh bóng đèn.
- Em gỡ 1 dây thẳng nằm sai (cột 3 hàng 2), lắp pin, các góc và dây, rồi xoay từng cái. Pin bị lắp ngược cực (dấu + ở dưới), nhưng game vẫn cho đúng.
- Bảng: 2 sao. Sổ tay: "Mạch hở - Chỉ cần một dây chưa khớp, mạch còn hở là đèn không sáng". Hay. Nhưng em vẫn không biết vì sao mất 1 sao.

Màn 5, "Băng chuyền" (m24 đến r3):
- Đóm: "Dây chạy trên băng chuyền, cậu chộp đúng hình dây để lắp nhé". Khay đổi thành "Băng chuyền", dây chạy từ trên xuống.
- Màn này không có thẻ "Đồ mới" nào giải thích. Chỉ có câu của Đóm.
- Em kéo vài món rồi xoay như mấy màn trước. Đóm nói: "Màn này không xoay được, cậu chộp đúng hình dây trên băng chuyền nhé". Lúc này em mới biết không xoay được. Em đã lãng phí 5 món, phải bấm LÀM LẠI.
- Chơi lại được. Với người thật, băng chuyền chạy chậm vừa đủ (khoảng 33 điểm ảnh mỗi giây) và kéo kịp. Nhưng nếu đồ chạy hết khay thì có chộp lại được không, em không biết, vì tôi không tận mắt thấy món bị mất.
- Được 3 sao dù đã LÀM LẠI 1 lần. Sổ tay: "Hướng của dây - Dây góc có bốn hướng, phải chọn đúng hướng mới nối được". Đồ mới cho màn sau: Công tắc.

Màn 6, "Làm quen công tắc" (n1 đến n15):
- Vào có thẻ "Đồ mới: Công tắc - Công tắc dùng để nối hoặc ngắt mạch điện. Bấm vào công tắc để bật hoặc tắt đèn." Rõ.
- Bảng chơi có bóng đèn, khay có pin, công tắc, 6 dây cong, 1 dây thẳng, kìm. Có 2 ô vuông xám (cột 2 hàng 2 và cột 1 hàng 3) mà em không thả được món nào vào đó.
- Em bấm GỢI Ý. Đóm: "Gợi ý: ô đang nháy còn trống, ở đây cần dây cong". Có khung vàng nháy ở ô cột 2 hàng 0 kèm hình dây cong mờ (n3). Gợi ý này có ích vì chỉ đúng ô và đúng loại dây, nhưng chỉ cho 1 ô. Nó không giúp em hiểu cả mạch.
- Em dựng một mạch hình chữ nhật có pin, công tắc, đèn. Bấm KIỂM TRA: Đóm nói "Khay còn dây cong chưa lắp, màn này phải dùng hết nhé" (n10). Đây là lần sai duy nhất của em. Em bực: lẽ ra phải nói trước là phải dùng hết đồ trong khay.
- Em phải gỡ bớt và dựng lại thành hình chữ L, có 6 góc, mới dùng hết đồ. Đến lúc đó đèn mới sáng.
- Công tắc: em bấm vài lần và không thấy khác biệt rõ ràng (chỉ có một thanh nhỏ trượt qua lại), cũng không có chữ BẬT, TẮT. Em không biết đang bật hay tắt cho tới khi bấm KIỂM TRA.
- Kết quả 1 sao. Sổ tay: "Công tắc - Công tắc bật thì đèn sáng, tắt công tắc thì đèn tắt". Đồ mới cho màn sau: Đèn LED.

Màn 7 (p1, p2): vào màn, có thẻ "Đồ mới: Đèn LED - Đèn LED chỉ sáng khi dòng điện đi đúng chiều. Dòng điện phải đi vào đầu + của đèn LED." Hình LED trong thẻ có dấu − bên trái, + bên phải. Nhưng trên bảng thì dấu + (xanh) ở bên trái, dấu − (đỏ) ở bên phải. Em thấy 2 hình ngược nhau, dễ rối. Em dừng ở đây.

## 3. Chỗ bối rối, khó hiểu, bực mình
1. Ô vuông xám trên bảng (m03, m05, n2, p1). Chúng trông như ô để thả đồ, nhưng thả vào không được. Ở màn 1, ô xám nằm lệch 1 hàng so với chỗ hở thật của mạch (xám ở hàng 2, chỗ hở ở hàng 1). Ở màn 6 và 7 em không biết chúng để làm gì (đồ trang trí? ô cấm?). Không có chữ giải thích và không có tiếng báo "không thả được". Đây là chỗ bối rối nhất.
2. Số sao: màn 3 và 4 mất 1 sao, màn 6 mất 2 sao, nhưng bảng thắng không nói vì sao (số lần thử, số lần dùng kìm, số lần gợi ý, hay thời gian?). Em không rút được bài học để lần sau làm tốt hơn. Màn 5 em LÀM LẠI 1 lần mà vẫn 3 sao, nên em càng khó đoán.
3. Màn 6: luật "phải dùng hết đồ trong khay" chỉ hiện sau khi bấm sai (n10). Khay không nói trước, Đóm đầu màn cũng không nói. Dễ khiến học sinh nghĩ mạch mình đúng mà vẫn bị báo sai. Hơn nữa, mạch phải có đúng 6 góc (chữ L) là cách nghĩ khó đối với lớp 7.
4. Màn 5: em quen xoay ở màn 2, 3, 4 nên bấm chuột phải xoay thử, mất mấy món (q3). Chỉ khi xoay mới thấy dòng "Màn này không xoay được". Nên nói trước ở đầu màn hoặc có thẻ giới thiệu băng chuyền.
5. Công tắc: không có dấu hiệu bật hay tắt rõ (thanh nhỏ trượt, dấu "o" và "-" khó hiểu). Em đoán mãi. Bấm công tắc không làm đèn sáng ngay, phải bấm KIỂM TRA mới thấy.
6. Bản đồ làng: tất cả nhà giống nhau, sao xám giống nhau, không biết nhà nào đã mở khóa.
7. Màn vào hơi chậm: vài giây đầu mỗi màn chưa hiện Đóm, khay, nút (m03). Thẻ "Đồ mới" thì hiện ngay, che mất bảng.
8. Câu "Đã gỡ Dây thẳng về khay rồi" cứ nằm mãi trên thanh Đóm dù em đã làm việc khác (m22). Câu cũ này làm em tưởng Đóm đang nói về việc em vừa làm.
9. Tên gọi không thống nhất: khay ghi "Dây cong" nhưng khi gỡ báo "Dây góc" (m17, m18, m23 bảng "Dây góc có bốn hướng").
10. Màn 7: hình LED trong thẻ và trên bảng có cực ngược chiều.
11. Màn hiện KIỂM TRA luôn trên bảng nhưng bảng tối, khó nhìn bóng đèn đang sáng (bảng thắng phủ lên nên che mất đèn).

## 4. Lỗi game (bug) nghi ngờ
1. Ô xám lệch hàng ở màn 1. Cách làm lại: vào màn 1, nhìn ô xám giữa mạch (hàng 2). Kéo dây vào đó không được. Dây chỉ khớp ở chỗ hở thật (hàng 1, cột 3). Ảnh: m03, m05, m06. Nếu ô xám là "ô cần lắp" thì đang vẽ sai hàng.
2. Dây thẳng thả từ khay thì luôn nằm ngang, kể cả khi chỗ hở cần dây đứng. Không phải lỗi, nhưng nếu hợp thì nên tự xoay đúng hướng ở chỗ nháy. Ảnh: m18.
3. Màn 5: kéo dây vào ô đã có đồ khác hay ô ngoài thì mất đồ, không thấy báo gì. Tôi thấy đồ mất khỏi băng chuyền nhưng không chắc có trả về không (kéo trượt ở lần thử s2).
4. Logo Menu ghi "ĐIÊN ĐOM" (có vẻ thiếu dấu nặng dưới chữ Ê, nên đọc thành "ĐIÊN"). Em đọc là "ĐIÊN ĐOM". Ảnh: m01. Có thể chỉ là nét vẽ nhỏ không thấy rõ, nên cần kiểm tra lại.

## 5. Điều thích
- Màn 1 đến 3 thật sự tự dạy được: kéo thả, chuột phải để xoay, kìm để gỡ. Đóm nói đúng thứ cần làm tại đúng lúc.
- Thẻ "Đồ mới" có hình to, chữ ngắn, 2 câu là đủ. Em đọc hết, em hiểu.
- Bảng thắng có dòng "Sổ tay" ngắn gọn, đúng kiến thức lớp 7 (mạch kín, mạch hở, công tắc, hướng dây).
- Thông báo lỗi của Đóm nói cụ thể ("Khay còn dây cong chưa lắp"), không chỉ nói chung chung "sai rồi".
- Gợi ý có khung vàng nháy và hình dây mờ đúng hướng, nhìn là biết đặt gì.
- Nhân vật Đóm dễ thương, đổi biểu cảm (mặt buồn, đèn đỏ khi sai, đèn xanh khi đúng).
- Đèn sáng có vòng sáng đẹp, rất đã.
- Băng chuyền màn 5 có tốc độ vừa phải, nhìn rõ hình dây, và có nhiều dây trên khay một lúc nên chọn được.

## 6. Đề xuất sửa
Cao:
1. Giải thích hoặc bỏ ô xám. Nếu là ô khóa thì đổi màu/biểu tượng khóa, nếu là chỗ lắp thì phải thả được và đúng hàng. Sửa lệch hàng ở màn 1.
2. Nói rõ vì sao mất sao ngay ở bảng thắng (ví dụ "Mất 1 sao vì dùng gợi ý", "Mất 1 sao vì kiểm tra sai 1 lần").
3. Ghi luật "phải dùng hết đồ trong khay" ở đầu màn 6 (Đóm hoặc chữ nhỏ trên khay), không chờ tới khi sai mới nói.
4. Màn 5: có thẻ "Băng chuyền: dây chạy xuống, không xoay được, chộp đúng hình" ngay khi vào màn, cùng kiểu với thẻ Kìm.
Vừa:
5. Công tắc: đổi hình rõ hơn khi bật/tắt (đổi màu xanh/đỏ hoặc ghi chữ BẬT/TẮT), và làm đèn sáng hoặc tối ngay khi bấm công tắc nếu mạch đã kín.
6. Màn 2: Đóm nên nói rõ "có 2 chỗ cần xoay" hoặc nháy nhẹ chỗ sai khi gợi ý.
7. Bản đồ làng: nhà chưa mở thì làm tối hoặc có ổ khóa, nhà đang chơi thì sáng.
8. Cho thanh Đóm đổi câu đúng lúc (xoá câu "Đã gỡ ... về khay rồi" sau vài giây).
9. Thống nhất tên "Dây cong" hoặc "Dây góc".
10. Màn 7: đổi hình LED trong thẻ cho khớp bảng chơi (cực + và − cùng bên).
11. Màn 6 nên có lời giải thích vì sao phải dùng hết 6 góc, hoặc giảm khó (tăng ví dụ chữ L), vì lớp 7 khó tự nghĩ ra.
Thấp:
12. Rút ngắn thời gian hiện Đóm, khay, nút vào màn.
13. Kiểm tra logo "ĐIỆN ĐOM" xem có thiếu dấu nặng không.
14. Cực pin ngược mà vẫn đúng: nếu cố ý thì cũng nên có một dòng giải thích (với đèn thường thì đúng, với LED thì khác).
15. Làm bảng thắng bớt tối để thấy đèn sáng.

## 7. Chấm điểm (1 đến 10)
- Vui: 7. Kéo thả, đèn sáng, Đóm dễ thương. Bị trừ vì màn 6 làm em bực.
- Dễ hiểu: 6. Màn 1 đến 3 rất dễ hiểu, nhưng ô xám, số sao, luật "dùng hết đồ" và băng chuyền thì không rõ.
- Học được kiến thức: 8. Mạch kín, mạch hở, công tắc, hướng dây đều có dòng giải thích ngắn.
- Giao diện: 7. Đẹp, màu hài hoà, chữ to rõ. Trừ điểm ở ô xám khó hiểu, công tắc khó thấy, bản đồ làng không phân biệt nhà.

## Phụ lục: các ảnh chụp chính
m01 (menu), m02 (bản đồ), m03/m05/m06 (màn 1, ô xám lệch), m08 (bảng thắng 3 sao), m12 (đồ mới: Kìm), m13 (thẻ Kìm), m19 (bảng 2 sao màn 3), m23 (bảng 2 sao màn 4), m24/q3 (băng chuyền và câu "Màn này không xoay được"), r3 (bảng thắng màn 5), n1/n2 (màn 6, thẻ Công tắc), n3 (gợi ý), n10 (KHAY_CON), n15 (bảng 1 sao màn 6), p2 (thẻ LED màn 7).
