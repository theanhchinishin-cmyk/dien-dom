# Báo cáo chơi thử Điện Đóm - vai hs_gioi_chang3

## 1. Vai và tiến độ
Học sinh lớp 7 giỏi KHTN, chơi nhiều game, đã "chơi xong" màn 1-9. Dùng /mokhoa?man=15 một lần, rồi vào bản đồ bằng chuột. Màn 1-9 không chơi lại.

Lưu ý quan trọng về số đo thời gian: tôi điều khiển qua dòng lệnh, mỗi lượt xem ảnh rồi thao tác mất 10-20 giây. Vì vậy "thời gian đồng hồ" bên dưới bị phình to và KHÔNG phản ánh học sinh thật. Một người chơi thật sẽ nhanh hơn nhiều, nhất là ở băng chuyền.

| Màn | Kết quả | Sao | Thời gian đồng hồ (đã phình) | Lần Kiểm tra sai | Gợi ý |
|---|---|---|---|---|---|
| 10 Hai điốt (băng chuyền) | thắng | 2 | ~12 phút | 1 (KHAY_CON) | không |
| 11 Kí hiệu nguồn | thắng | 2 | 113 giây | 0 | không |
| 12 Lắp theo sơ đồ | thắng | 3 | 260 giây | 0 | không |
| 13 Kí hiệu điốt | thắng | 3 | 313 giây | 1 (KHAY_CON) | không |
| 14 Kí hiệu đèn LED | thắng | 1 | 238 giây | 0 | 1 lần |
| 15 Tổng hợp (băng chuyền) | thắng | 3 | lần 1 ~140 giây rồi dừng (hết hạn mức); chơi lại sau khi bật lại máy: khoảng 1-2 phút | lần 1: 1 (E1); lần 2: 0 | lần 1: 1 lần |

Màn 15 được chơi hai lượt. Lượt đầu bị dừng giữa chừng. Sau khi máy bật lại (mất lưu, dùng /mokhoa?man=15 lần nữa) tôi làm lại từ đầu và thắng 3 sao, không dùng gợi ý. Lượt sau có lợi thế vì đã biết cách giải.

Số thao tác khoảng 200 lệnh game gồm cả kéo và xoay. Nhiều hơn mức 150 vì băng chuyền buộc phải thử lại.

Đánh giá thời gian ★2: không kết luận được. Sao không khớp với đồng hồ của tôi: màn 11 xong 113 giây, không sai, vẫn chỉ 2 sao. Màn 12 mất 260 giây lại được 3 sao. Màn 13 mất 313 giây, sai 1 lần, vẫn 3 sao. Có thể đồng hồ trong game chạy khác đồng hồ ngoài, hoặc màn 11 có điều kiện sao khác (lúc đó hộp thoại "Nguồn điện trên bản vẽ" bật lên giữa chừng và làm mất 2 lần kéo, tôi phải làm lại). Cần xem lại cách tính sao.

## 2. Diễn biến
**Màn 10 (băng chuyền).** Đóm nói: "Mạch có hai điốt, khay còn nhiều dây thừa, cậu chọn cho khéo nhé". Nhìn mạch, tôi thấy dây thẳng cố định cạnh đèn LED không nối vào chân âm của đèn. Tôi dùng kìm gỡ nó, thay bằng dây góc. Diode cố định có vạch (cực âm) quay sai chiều so với dòng điện. Tôi xoay nó 2 lần (chuột phải) cho đúng. Bấm Kiểm tra sớm thì Đóm nói "Khay còn công tắc chưa lắp, màn này phải dùng hết nhé". Tôi lắp công tắc và điốt vào mạch, bấm công tắc cho đóng rồi Kiểm tra: "Đèn sáng rồi, cảm ơn cậu nhiều nha". Sổ tay: "Chiều dòng điện". Được 2 sao.

**Màn 11.** Đóm nói: "Thợ điện vẽ pin bằng kí hiệu, cậu thả pin vào xem nó biến thành gì nhé". Khi thả pin xuất hiện hộp thoại "Nguồn điện trên bản vẽ": "vạch dài là cực +, vạch ngắn là cực −". Hộp thoại chặn các thao tác kéo sau đó. Tôi suy ra chiều dòng điện, xoay pin 2 lần. Dòng đi vào pin ở cực âm (vạch ngắn) và ra ở cực dương. Thắng 2 sao.

**Màn 12.** Đóm nói: "Cậu nhìn sơ đồ bên cạnh rồi lắp mạch cho giống nhé". Sơ đồ nhỏ nên tôi phóng to ảnh chụp để đọc. Công tắc lần đầu hiện hộp thoại "Công tắc trên bản vẽ": "Thanh gạch hở ra: công tắc mở, đèn tắt. Thanh nằm sát: công tắc đóng, đèn sáng". Dây thẳng cố định cạnh đèn sai so với sơ đồ, phải gỡ bằng kìm. Thắng 3 sao.

**Màn 13.** Đóm nói: "Sơ đồ chỉ hiện một lúc thôi, cậu nhớ kỹ rồi sửa mạch nhé". Sơ đồ ẩn sau lần thao tác đầu (có nút SƠ ĐỒ để mở lại). Tôi đọc sơ đồ nhưng không nhận ra công tắc trong đó, vì kí hiệu "đóng" chỉ là đoạn dây có hai chấm. Bấm Kiểm tra thì Đóm nói "Khay còn công tắc chưa lắp, màn này phải dùng hết nhé". Tôi mở lại sơ đồ, vẫn không thấy rõ. Cuối cùng tôi đặt công tắc vào chỗ dây thẳng, thấy nó vẽ thành hai chấm nối với nhau và nhận ra đó đúng là kí hiệu trong sơ đồ. Thắng 3 sao.

**Màn 14.** Đóm nói: "Sơ đồ bị nhòe hai chỗ, cậu đoán xem ở đó là gì nhé". Hai dấu "?" là pin và đèn LED. Tôi thử GỢI Ý ngay từ đầu. Đóm nói: "Gợi ý: ô đang nháy đặt nhầm món, ở đây cần dây cong". Ô được viền sáng và có hình dây cong mờ hiện sẵn đúng chiều. Rất cụ thể, nhưng màn chỉ còn 1 sao. Đoán đèn LED nằm ở "?" có hai nét xiên (mũi tên), pin ở chỗ còn lại. Thắng 1 sao.

**Màn 15, lượt 1.** Đóm nói: "Đồ chạy trên băng chuyền, cậu chộp đúng món rồi sửa mạch nhé". Bấm GỢI Ý, Đóm nói: "Gợi ý: công tắc ở ô đang nháy chưa bật". Hơi hời hợt: gợi ý chỉ nói được lỗi dễ thấy nhất. Bấm Kiểm tra thì "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa" (kết quả E1) nhưng ảnh chụp 2 giây sau không thấy ô viền đỏ nào (xem mục 4). Tôi hết hạn mức tại đây.

**Màn 15, lượt 2.** Sau khi bật lại máy, tôi nhận ra các món cố định như diode cạnh cột trái chỉ là mồi nhử. Có thể nối một vòng ngắn: pin (cực + hướng đông) qua dây thẳng, góc ở cột 6, rồi hàng 1 đi sang tây qua đèn LED và hai điốt (đều chỉ sang tây), góc ở cột 2, rồi lên và qua công tắc về cực âm. Tôi chộp 3 dây góc, 1 đèn LED, 2 điốt từ băng chuyền, xoay đúng chiều (kể cả đèn và điốt xoay 3 lần chuột phải cho chỉ sang tây). Bấm Kiểm tra lần đầu thì Đóm nói "Công tắc chưa bật nên đèn chưa sáng, cậu chạm vào để bật nhé" (SW_OFF, không tính là lần sai). Bật công tắc rồi Kiểm tra: "Đèn sáng rồi, cảm ơn cậu nhiều nha", 3 sao, Sổ tay: "Đọc bản vẽ".

## 3. Chỗ bối rối / bực mình
- Băng chuyền (màn 10, 15): với tôi đồ chạy khá chậm (khoảng 34 px/s, mỗi món cách nhau khoảng 100 px) nhưng món cứ trôi khỏi khay rồi quay lại, nên phải chờ đúng món. Màn 15 có nhiều dây góc dư và các món mình cần lại đến muộn. Với người thật, đây là kiểu "chờ đồ về" gây chán hơn là gây khó. Tôi đoán trẻ lớp 7 thấy lạ và hơi sốt ruột lần đầu, nhưng thao tác "chộp" cũng vui nếu băng chuyền không quá thưa. Tôi không tính được độ khó thật, vì tôi dùng script để dò món. Ảnh: m10b.png, m10c.png, t1.png-t3.png, j2.png.
- Món trên băng chuyền ở màn 10 là hình vật thật (công tắc là hình chữ nhật xám "- o"), không giải thích tên món. Phải thử mới biết đó là công tắc (c8.png).
- Pin, công tắc, điốt, đèn LED đều bật hộp thoại giải thích kí hiệu ngay lần đầu thả. Hộp thoại nuốt các thao tác kéo đang gửi tiếp theo (màn 11, 12, 13, 14). Với người chơi thật bằng chuột thì ổn. Nhưng nếu kéo nhanh nhiều món liền nhau sẽ mất thao tác (d2.png, e2.png, f3.png).
- Kí hiệu công tắc đóng là hai chấm nối nhau, rất khó nhận ra trên sơ đồ thu nhỏ (màn 13, f8_zoom.png). Tôi bị mắc ở đây và bị trừ 1 lần sai.
- Kí hiệu nói chung dễ hiểu sau hộp thoại: pin (vạch dài +), điốt (mũi tam giác chỉ chiều dòng), LED (như điốt + 2 mũi tên). Công tắc (đoạn gấp lên = mở) cũng rõ. Phần "đọc sơ đồ nhỏ" mới là chỗ khó vì phải phóng ảnh mới đọc được.
- Màn 14: dấu "?" đè lên kí hiệu nên khó phân biệt đâu là pin, đâu là LED. Tôi chỉ nhận ra đèn LED nhờ hai nét xiên (mũi tên) lấp ló. Có thể học sinh thật phải đoán mò.

## 4. Lỗi game (bug) và chấm sai ý
- Màn 13 chấm sai ý: hiện thông báo "Khay còn công tắc chưa lắp, màn này phải dùng hết nhé" khi sơ đồ (nhìn thoáng) không thấy công tắc. Thực ra có công tắc nhưng quá nhỏ. Đây là lỗi thiết kế sơ đồ, không phải lỗi mạch.
- Màn 10: lần Kiểm tra đầu bị phạt 1 lần sai vì "khay còn công tắc", trong khi mạch đã đúng. Hơi khắt khe, vì Đóm nói "khay còn nhiều dây thừa" (không phải dùng hết) mà vẫn đòi dùng hết công tắc. Hai thông báo nghe mâu thuẫn. Màn 15 lượt 2 lại cho thắng dù còn dây góc thừa (xem j6.png).
- Màn 15 lượt 1: thông báo "ô viền đỏ" nhưng ảnh chụp 2 giây sau không thấy viền đỏ (i3.png). Có thể viền đã tắt hoặc không hiện. Cách làm lại: đặt mạch hở rồi bấm Kiểm tra.
- Màn 10: thả điốt từ băng chuyền vào ô có sẵn đôi khi cho ra hình dây góc thay vì điốt. Tôi thấy hai lần (b4.png, c2.png) nhưng không tái hiện ổn định, có thể là do tôi chộp nhầm món khi băng chuyền đang chạy.
- Sao: không khớp với đồng hồ và số lần sai (xem mục 1). Màn 14 với 1 lần gợi ý bị cắt thẳng xuống 1 sao.
- Công cụ: máy chơi dùng chung thư mục tạm với vai khác nên script của nhau đè lên nhau. Không liên quan tới game.

## 5. Điều thích
- Gợi ý màn 14 rất cụ thể: nháy ô, hiện hình đúng, nói rõ cần dây cong.
- Hộp thoại kí hiệu ngắn gọn, có hình "vật thật -> kí hiệu".
- Độ khó tăng hợp lý: 10 (chiều dòng) -> 11 (pin) -> 12 (sơ đồ có sẵn) -> 13 (sơ đồ ẩn) -> 14 (đoán chỗ nhòe) -> 15 (không có sơ đồ, mạch phải tự suy ra).
- Sổ tay cập nhật kiến thức sau mỗi màn ("Dòng điện đi từ cực dương của pin...", "Đọc bản vẽ").
- Nhân vật Đóm nói gần gũi: "Đèn sáng rồi, cảm ơn cậu nhiều nha".
- Kìm gỡ vật hoạt động mượt, kể cả với món cố định, và món cố định xoay được.
- Màn 15 mở khóa tự do cho nhiều lời giải (vòng ngắn cũng được chấp nhận).

## 6. Đề xuất sửa
**Cao**
1. Xem lại cách tính sao và hiển thị thời gian đạt ★3 (đồng hồ trên màn hình hoặc thanh tiến trình) để người chơi biết mình được mấy sao vì sao.
2. Kí hiệu công tắc đóng quá nhỏ trên sơ đồ thu nhỏ: nên vẽ rõ hơn hoặc cho phóng sơ đồ khi bấm vào. Cùng lúc đó câu thông báo "khay còn công tắc" nên nói rõ công tắc nằm ở chỗ nào của sơ đồ.
3. Thông báo "ô viền đỏ" màn 15 cần luôn hiện (kéo dài vài giây) kể cả sau khi chụp ảnh.
4. Gợi ý màn 15 nên chỉ vào chỗ mạch hở hoặc món sai thay vì công tắc.

**Vừa**
5. Thống nhất lời Đóm màn 10: "khay còn nhiều dây thừa" nhưng lại bắt dùng hết công tắc.
6. Với băng chuyền, thêm nút "dừng 3 giây" hoặc làm món chạy chậm lại khi rê chuột lên; nên gom món cần thiết đến sớm hơn.
7. Hộp thoại kí hiệu không nên nuốt thao tác kéo; hoặc chỉ bật khi thả xong.
8. Dấu "?" ở màn 14 nên để lộ nét đặc trưng (hai vạch pin / hai mũi tên LED) cho học sinh đoán có cơ sở.
9. Cho phép gợi ý nhẹ không mất sao (ví dụ chỉ khoanh vùng), vì mất thẳng xuống 1 sao hơi nặng.

**Thấp**
10. Hiện tên món khi rê chuột lên băng chuyền (nhất là công tắc dạng hình chữ nhật xám).
11. Thông báo kết quả SW_OFF có thể kèm viền nháy quanh công tắc.

## 7. Chấm điểm (1-10)
- Vui: 7 (băng chuyền gây chờ đợi, phần còn lại vui)
- Dễ hiểu: 7 (hộp thoại tốt, sơ đồ nhỏ và công tắc đóng khó đọc)
- Học được kiến thức: 8 (chiều dòng điện, kí hiệu pin/công tắc/điốt/LED, đọc bản vẽ)
- Giao diện: 7 (gọn, nhưng sơ đồ nhỏ, kí hiệu tối và chữ nhỏ)

Máy chơi đã tắt bằng /tat.
