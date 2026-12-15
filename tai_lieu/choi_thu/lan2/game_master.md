# Báo cáo chơi thử Điện Đóm (bản 13/12) - vai Game master / game designer

## 0. Lưu ý về cách chơi (để đọc số liệu cho đúng)
- Máy chơi cổng 8724. Chạy rất chậm khi nhiều máy chơi cùng lúc (8 Chrome): hai lần đầu ảnh chụp bị treo, phải tắt/bật lại máy. Đây là lỗi của máy chơi chứ không phải của game.
- Lệnh /keo mặc định (kéo nhanh) hay bị game bỏ sót khi game chạy chậm (kéo dây màn 1 hụt 3 lần). Tôi dùng thêm script riêng (gửi chuột chậm hơn) qua cổng debug của chính trình duyệt của tôi. Không sửa file game nào.
- THÀNH THẬT: ở đầu phiên (màn 1, 4, 5) tôi có đọc biến nội bộ của game để gỡ lỗi (ô khóa, số sao, giờ) và đọc vị trí các món trên băng chuyền để chộp kịp (màn 5, 10). Các màn 8, 10 (phần lắp), 16 tôi giải bằng cách nhìn ảnh. Với băng chuyền tôi vẫn đọc vị trí món đang chạy để chộp, vì độ trễ giữa lúc tôi nhìn ảnh và lúc bấm là 10-20 giây, món đã trôi mấy trăm điểm ảnh.
- Thời gian "ThoiGianChoi" tôi ghi lại BỊ PHỒNG vì gồm cả thời gian tôi nhìn ảnh và máy chậm. Cột "ước lượng người thật" bên dưới là tôi tự ước tính theo số thao tác.
- Không nghe được âm thanh, không chấm phần âm thanh. Nhạc nền bị máy chơi chặn (404) nên trong console có nhiều dòng lỗi âm thanh, bỏ qua.

## 1. Đã chơi tới đâu
| Màn | Kết quả | Sao | Số lần kiểm tra sai | Giờ đo (giây, đã phồng) | Mốc ★2 | Ước lượng người thật |
|---|---|---|---|---|---|---|
| 1 Lắp dây | Thắng 2 lần (lần 2 chơi lại) | lần 1: 2 sao (hụt giờ); lần 2: 3 sao (4,2 giây) | 0 | 101,8 / 4,2 | 20 | 8-12 giây |
| 2 Xoay dây | Thắng | 3 | 0 | 21,7 | 30 | 12-20 giây |
| 3 Gỡ dây bằng kìm | Thắng | 2 (không dùng gợi ý nhưng hụt giờ) | 0 | 112 | 45 | 25-35 giây (kể cả đọc thẻ) |
| 4 Tháo dây lỗi | Thắng | 2 | 0 | 87,7 | 60 | 40-60 giây (khoảng 14 thao tác) |
| 5 Băng chuyền | Thắng | 2 | 0 | 391 | 90 | 45-70 giây (chờ món đúng hình trôi tới) |
| 8 Sửa nhanh (đếm ngược 35 giây) | Thắng sau khi hết giờ | 1 (có dùng gợi ý, hết giờ) | 1 + 1 lần "công tắc chưa bật" | 194 | 35 | không thể xong trong 35 giây (xem mục 3) |
| 10 Hai điốt (băng chuyền) | Thắng | 2 | 2 (điốt ngược, thiếu công tắc) | 203 | 120 | 80-120 giây |
| 16 Đường vòng dài | Thắng | 3 | 2 (thiếu điốt, điốt đặt dọc) | 128 | 240 | 150-240 giây (khoảng 30 thao tác) |
| 17, 20 | CHỈ XEM ẢNH, chưa chơi | - | - | - | - | - |
| 18, 19 | CHƯA XEM, chưa chơi | - | - | - | - | - |
| 6, 7, 9, 11-15 | CHƯA CHƠI (chỉ biết màn 6 và 9 qua thông tin chung, không kiểm chứng thẻ giới thiệu) | - | - | - | - | - |

Tổng khoảng 130 thao tác chuột (cả hai đợt, kể cả các lần gỡ lỗi máy).

## 2. Diễn biến (ngắn)
- Menu -> CHƠI vào thẳng bản đồ làng, 15 nhà + nút "Đi tiếp >" cho 16-20. Bản đồ rõ, đẹp.
- Màn 1: Đóm nói "Mạch thiếu một đoạn dây, cậu kéo dây từ khay vào ô trống nhé". Tôi kéo dây vào ô xám giữa mạch (3 lần) nhưng không được, vì ô xám đó là ô khóa. Chỗ hở thật nằm trên dây phía trên, không có gì đánh dấu. Thả đúng chỗ hở thì thắng ("Đèn sáng rồi, cảm ơn cậu nhiều nha"), có thẻ Sổ tay "Mạch kín".
- Màn 2: "Có dây nằm sai hướng, cậu bấm chuột phải vào dây để xoay nhé". Làm theo được ngay. Quy tắc xoay: mỗi lần bấm phải quay 90 độ theo chiều kim đồng hồ.
- Màn 3: có thẻ "Đồ mới: Kìm" (chữ rõ, nút HIỂU RỒI). Kìm gỡ dây, Đóm nói "Đã gỡ Dây thẳng về khay rồi". Dễ.
- Màn 4: mạch tự do, tray có Pin x1, dây cong x3, dây thẳng x2. Khá vừa tay (khoảng 14 thao tác).
- Màn 5: băng chuyền là vòng 12 món, mỗi món có sẵn hướng, nên "chọn đúng hình" thay vì xoay. Mỗi món chỉ có 1-2 bản sao nên đôi khi phải chờ 10-15 giây mới có món đúng trôi tới.
- Màn 8: đồng hồ "Còn 32 giây" chạy ngay khi vào màn. Hết giờ Đóm nói "Hết giờ rồi, cậu vẫn sửa tiếp được nhé" (rất hay, không phạt). Kiểm tra lần 1 báo "Đèn LED đang ngược chiều, cậu xoay lại cho đúng nhé" nhưng đèn LED là đồ có sẵn, bấm chuột phải báo "Cái này có sẵn, không xoay được đâu", kìm cũng "không gỡ được đâu". Bấm GỢI Ý thì ô PIN nháy viền vàng kèm bóng mờ pin đúng hướng: phải lật PIN. Sau đó còn công tắc chưa bật ("Công tắc chưa bật nên đèn chưa sáng, cậu chạm vào để bật nhé").
- Màn 10: dòng chữ đầu màn: "Mạch có hai điốt, khay còn nhiều dây thừa, cậu chọn cho khéo nhé". Tôi lắp mạch xong nhưng điốt ngược: "Điốt bị ngược nên chặn dòng điện, cậu xoay lại cho đúng chiều nhé" (rất rõ). Xoay xong lại bị: "Khay còn công tắc chưa lắp, màn này phải dùng hết nhé". Lắp công tắc, bật, thắng.
- Màn 16: ký hiệu mạch điện chuẩn (pin, điốt, đèn LED, công tắc) thay cho hình vẽ thân thiện. Tôi nối mạch đúng vòng ngay, kiểm tra báo "Khay còn điốt chưa lắp, màn này phải dùng hết nhé". Lắp điốt (nó rơi vào ô thành nằm dọc), kiểm tra báo "Mạch còn hở ở ô viền đỏ, cậu xem dây đã nối tới chưa". Xoay điốt đúng chiều thì thắng, 3 sao.

## 3. Chỗ bối rối / bực mình (tên ảnh trong thư mục game_master)
1. Màn 1 (l1_b.png): ô xám giữa mạch trông như "ô trống để thả đồ" nhưng là ô khóa; chỗ hở thật không có dấu. Người mới (đúng người màn 1 nhắm tới) sẽ thả nhầm vào ô xám. Đây là chỗ hỏng nhất của màn dạy đầu tiên.
2. Cùng kiểu ô xám ở màn 8, 10, 16, 17, 20 (l8_a.png, l16_a.png, l20_a.png): ô khóa và ô trống nhìn giống nhau, tính cả hình dạng. Người chơi mất nhiều lần thử mới biết.
3. Màn 8, thông báo lỗi E4 nhắc "Đèn LED đang ngược chiều, xoay lại": nhưng LED không xoay được, phải lật PIN. Thông báo sai đối tượng. Người chơi sẽ bấm chuột phải lên LED, bị chặn bằng "Cái này có sẵn", và vẫn không biết làm gì (l8_e.png, l8_f.png). Gợi ý mới (nháy ô PIN + hình mờ pin đúng hướng) thì rõ và đủ (l8_g.png).
4. Màn 8, đồng hồ 35 giây: để sửa 3 chỗ sai (một chỗ là lật PIN, một chỗ phải biết LED/diot đúng chiều, một chỗ là bật công tắc) là không thể với người mới, nhất là khi mới vào màn phải nhìn mạch. Hết giờ mà không có hậu quả nên vẫn chơi được, nhưng người chơi sẽ cảm thấy "thua chắc" ngay từ nửa đầu.
5. Công tắc ở màn 8, 10 gần như không đổi hình khi bật/tắt (l8_h.png, l8_i.png, l8_j.png tôi bấm mà không thấy gì khác). Người chơi không biết mình đã bật chưa. Ở màn 16 (ký hiệu chuẩn) công tắc đóng/mở rất rõ (l16_d.png), nên đây là vấn đề của hình công tắc "vẽ".
6. Ảnh đồ trên khay không khớp với hình sau khi thả: pin và điốt ở khay nằm dọc/ngang khác với khi thả vào bảng (màn 4: pin khay dọc, thả ra nằm ngang; màn 10 và 16: điốt khay nằm ngang, thả ra nằm dọc). Vì thế lúc nào cũng phải xoay lại, mà người chơi không hiểu tại sao.
7. Tên không thống nhất: khay ghi "Dây cong", Đóm nói "Dây góc" (màn 3, 4: "Đã gỡ Dây góc về khay rồi").
8. Màn 10, lời đầu màn "khay còn nhiều dây thừa" làm người chơi nghĩ có thể bỏ thừa, nhưng lỗi sau là "Khay còn công tắc chưa lắp, màn này phải dùng hết nhé". Mâu thuẫn. (Thật ra chỉ công tắc/điốt phải dùng hết, dây thừa thì không; điều đó không ở đâu nói.)
9. Màn 16: luật "dùng hết" chỉ phát hiện sau khi bấm KIỂM TRA, và mất một lượt "sai" cho một lỗi mà người chơi không hề làm sai về mạch.
10. Sao trên bảng thắng không nói sao nào mất vì lý do gì. Tôi đã thắng màn 1, 3, 5 mà KHÔNG dùng gợi ý, vẫn chỉ được ★★☆; người chơi sẽ nghĩ "★3 không có là vì sao?". Thật ra ★2 (quá chậm) mất, nhưng giao diện chỉ tô sao từ trái qua phải theo số, nên trông như mất ★3 (l1_g.png, l3_win.png, l5_win.png).
11. Màn 10: khi nhấc kìm gỡ 1 món, món đó chui về băng chuyền ở đầu vòng, đè lên món khác (hai dây thẳng chồng nhau, l10_b.png).

## 4. Lỗi game
- Chưa thấy lỗi gây treo hay thua nhầm. Có lệch vặt: khay "Dây cong x0" vẫn hiện (xám) ở màn 2, 3 trong khi màn không cần; ảnh khay vs bảng khác hướng (mục 3.6); 2 dây chồng nhau trên băng chuyền (3.11).
- Khi mới vào màn, ảnh chụp rất sớm cho thấy toàn bộ bố cục lệch xuống (l1_a.png): đó là hiệu ứng trượt vào, không phải lỗi.

## 5. Điều thích
- Chuỗi thẻ "Đồ mới: Kìm" rất gọn, một câu, một hình, một nút.
- Lời Đóm tự đổi theo lỗi (E4 "LED ngược", "Điốt bị ngược", "Mạch còn hở ở ô viền đỏ", "Công tắc chưa bật") rất cụ thể, hầu hết đủ để sửa.
- Màn 8 hết giờ vẫn cho chơi tiếp, không phạt, giọng Đóm dịu.
- Gợi ý kiểu mới (ô nháy + hình mờ đúng hướng) rất rõ, đỡ phải đoán.
- Băng chuyền màn 5: "chộp đúng hình" thay vì "xoay" làm màn có vị mới, và vừa dạy "dây góc có bốn hướng" (thẻ Sổ tay sau màn 5 cũng khớp).
- Màn 16: lần đầu thấy "mạch dài" ra hình, kéo nhiều dây đặt ra vòng lớn, cảm giác đã tay khi cả vòng nối xong (l16_b.png). Ký hiệu chuẩn nhìn rất "sách giáo khoa".
- Màn thắng có bảng sao và thẻ Sổ tay + "Đồ mới cho màn sau: Công tắc".

## 6. Đề xuất sửa (theo mức quan trọng)
### Cao
1. Màn 1: bỏ ô khóa xám nằm giữa mạch (hoặc tô khác hẳn), và đánh dấu đúng chỗ hở (ô viền sáng/nhấp nháy ở chỗ hở của dây trên). Câu lệnh sẵn "kéo dây từ khay vào ô trống" phải chỉ tới đúng ô đó.
2. Mọi màn có ô khóa: đổi hình ô khóa (gạch chéo / ổ khóa nhỏ / tối hơn) để khác hẳn ô "ô trống cần lắp".
3. Màn 8: sửa thông báo E4 cho đúng đối tượng. Nếu LED có sẵn không xoay được thì thông báo là "Đèn LED đang ngược chiều so với pin, hãy xoay PIN" (hoặc cho phép xoay LED). Đồng thời tăng giờ từ 35 lên 60-75 giây, hoặc giảm còn 2 lỗi.
4. Bảng sao: hiện rõ ba điều kiện cạnh sao (★1 qua màn, ★2 "xong trong N giây", ★3 "không dùng gợi ý"), tô từng sao theo điều kiện (không tô từ trái sang phải theo số). Ví dụ ★2 mất thì hiện "Chậm hơn 20 giây".
5. Hình công tắc màn 8, 10: đổi hẳn hình khi đóng/mở (cần gạt nghiêng như màn 16), hoặc có tiếng/ánh sáng ở nút.
6. Ảnh pin/điốt trên khay phải cùng hướng với khi thả vào bảng (hoặc thả vào bảng theo hướng của hình trên khay).
### Vừa
7. Mốc ★2: tôi ước tính người thật mất 8-12 giây (màn 1), 12-20 (2), 25-35 (3), 40-60 (4), 45-70 (5), 80-120 (10), 150-240 (16). Mốc hiện tại 20/30/45/60/90/120/240 ổn cho màn 1-4, 10, 16 (vừa đủ cho người quen), nhưng màn 5 (băng chuyền, 90 giây) hơi chặt vì phải chờ món trôi tới (chờ 5-17 giây mỗi món đúng hình); đề xuất 120. Màn 8 (35) quá ngặt như nói ở trên.
8. Băng chuyền màn 5: mỗi lần phải chờ hình đúng trôi tới là hơi chán. Gợi ý: đẩy tốc độ lên 45-50 điểm ảnh/giây hoặc thêm bản sao (mỗi hình 2-3 bản), hoặc cho phép chộp món bất kỳ rồi xoay. Băng chuyền màn 5 có vui hơn vì chộp (tay có việc làm) nhưng với 6 món đúng thì tổng thời gian chờ khoảng 30-40 giây, làm chậm hơn là thêm vui; màn 10 (đồ không chạy sẵn hướng, phải xoay) thì băng chuyền chỉ tăng độ khó chứ không thêm gì.
9. Màn 10: câu đầu màn nên nói rõ luật "phải dùng hết điốt và công tắc"; "dây thừa" để nguyên. Màn 16 cũng vậy: cho Đóm nhắc "dùng hết điốt trong khay" ngay đầu màn, hoặc hiện đồ bắt buộc có viền sáng trong khay.
10. Thống nhất tên: "dây cong" (như khay) hoặc "dây góc", không dùng hai kiểu.
11. Khay: ẩn dòng "Dây cong x0" và các món đã dùng hết ở màn 2, 3.
12. Màn 4 (thao tác ~14) lớn so với màn 3 (4 thao tác): có thể chèn một màn nối nhỏ hoặc bớt đồ khay ở màn 4 (chỉ cho vừa đủ).
### Thấp
13. Khi gỡ món bằng kìm ở băng chuyền, đặt món vào cuối vòng để không đè lên món khác.
14. Màn 16-20 dùng hình ký hiệu chuẩn rất khác với màn 1-15 (hình vẽ): hoặc có thẻ giới thiệu "Ký hiệu mạch điện" lúc vào màn 16, hoặc cho học sinh thấy hai hình cạnh nhau ở Sổ tay.

## 7. Đường cong độ khó
- 1-3: rất dễ nếu sửa lỗi ô khóa màn 1 (4-6 thao tác).
- 4: nhảy vọt (14 thao tác, tự do) nhưng vẫn vừa.
- 5 (băng chuyền): mới, hơi chờ.
- 8 (đếm ngược): nhảy rất mạnh, chủ yếu do giờ + thông báo sai đối tượng.
- 10: có ba lớp (điốt ngược, luật dùng hết, băng chuyền) nên gấp 2 lần màn 8 về số lần sai; mỗi lỗi đều được báo rõ nên không bí.
- 16: nhiều thao tác nhất (~30) nhưng tư duy đơn giản (nối vòng) sau khi hiểu chiều LED/điốt; có tính "mỏi tay" hơn là khó.
- 17, 20 chỉ xem: bảng đặc hơn nhiều, nhiều LED/điốt và ô khóa; chưa đánh giá được.
- Nhịp: 1-4 nhanh, 5 chậm, 8 gấp, 10 vừa, 16 dài. Chưa rõ cách "thở" giữa 5 và 8; nên có một màn thư giãn (không đồng hồ) trước 8.

## 8. Chấm điểm (1-10)
- Vui: 7 (băng chuyền, đồng hồ, ký hiệu chuẩn tạo cảm giác tiến cấp; nhưng chờ hình đúng ở màn 5 làm chán)
- Dễ hiểu: 6 (lời Đóm tốt, nhưng ô khóa màn 1, E4 sai đối tượng ở màn 8, công tắc không đổi hình, luật "dùng hết" nói muộn)
- Học được kiến thức: 8 (mạch kín, chiều, điốt/LED ngược, công tắc, luật chiều dòng điện - được lặp đi lặp lại)
- Giao diện: 8 (nền, bảng, thẻ, nút đẹp, nhất quán; trừ ô khóa và công tắc)
