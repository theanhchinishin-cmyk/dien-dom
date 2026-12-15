# Báo cáo chơi thử: giáo viên KHTN THCS (Sonnet)
(Claude chép lại từ câu trả lời của người chơi ảo vì người chơi không tự ghi file.)

## Đã chơi
Hướng dẫn, màn 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13 (thắng), màn 14 lắp gần xong; xem đề màn 10, 16; đọc lời màn 17-20 trong man_moi.py; đọc đủ 6 trang Sổ tay.

## Kiến thức đúng
Mạch kín/hở; kí hiệu pin (vạch dài +), điốt, LED, công tắc; LED/điốt một chiều; đèn sợi đốt lắp xuôi ngược đều được; chữ vừa sức lớp 7.

## Câu cần sửa (cũ -> đề xuất, lý do)
### Cao
1. Thẻ công tắc màn 12: "Thanh gạch hở ra: công tắc mở, đèn tắt. Thanh nằm sát: công tắc đóng, đèn sáng." -> "Cần gạt hở ra: công tắc mở, mạch hở, không có dòng điện nên đèn tắt. Cần gạt nằm sát: công tắc đóng, mạch kín, đèn sáng." (từ "thanh gạch" lạ, tên gọi không thống nhất; nên nối với ý mạch hở)
2. Thẻ pin màn 11: hình vật thật là hộp 3 pin nhưng kí hiệu 1 pin (2 vạch) -> dùng ảnh 1 pin, hoặc ghi "mỗi ngăn pin vẽ bằng một cặp vạch dài, ngắn".
3. Thêm chữ "quy ước" khi nói chiều dòng điện: Sổ tay trang Pin "Pin là nguồn điện, dòng điện đi ra từ cực + rồi quay về cực −" -> "Pin là nguồn điện. Theo quy ước, dòng điện đi ra từ cực + của pin, qua mạch rồi về cực −." Tương tự ghi chú màn 1 (trang Dây dẫn), màn 10, màn 20.
4. Gợi ý màn 1: "...từ pin qua đèn rồi về pin" -> "Dòng điện phải đi hết một vòng kín, từ cực + của pin qua đèn rồi về cực −".
### Vừa
5. Màn 1: "Dòng điện chỉ chạy khi mạch nối thành một vòng kín" -> "...khi mạch có nguồn điện và nối thành một vòng kín".
6. E3 chập mạch: nói rõ hai cực pin nối thẳng bằng dây, dòng rất lớn, dễ hỏng pin.
7. E4 LED ngược: "Dòng điện đang đi vào đầu − của đèn LED nên đèn không sáng. Cậu xoay đèn LED hoặc pin lại cho đúng chiều nhé" (màn 7 lỗi thật ở pin).
8. DIOT_NGUOC: "Điốt đang lắp ngược nên không cho dòng điện đi qua. Cậu xoay lại để dòng điện vào đầu trơn, ra đầu có vạch nhé".
9. Công tắc: SGK dùng đóng/mở. SW_OFF -> "Công tắc đang mở nên mạch hở, đèn chưa sáng. Cậu chạm vào để đóng công tắc nhé"; Sổ tay màn 6, 8, gợi ý màn 8 đổi theo; màn 12 "nằm thẳng là đóng" -> "nằm sát là đóng".
10. Bỏ khỏi Sổ tay câu "Pin và đèn nằm ở đoạn thẳng của mạch, góc thì dùng dây cong" (luật lưới của game, không phải kiến thức).
11. Màn 19: thêm "Trong mạch nối tiếp (chỉ có một vòng)...".
12. Màn 3 / 8: "Mạch cần có nguồn điện và nối thành vòng kín thì đèn mới sáng"; "Mạch có đèn LED thì pin lắp ngược chiều đèn sẽ không sáng".
### Thấp
13. Thống nhất "kí hiệu" (tiêu đề Sổ tay đang in "KÝ HIỆU").
14. "đầu trơn" -> "đầu không có vạch".
15. Trang Công tắc: hình thật đang đóng cạnh kí hiệu đang mở; nhãn "−" / "o" trên công tắc dễ nhầm với cực âm.
16. Chưa dạy kí hiệu bóng đèn sợi đốt (vòng tròn có dấu chéo).
17. Màn 4: "Chỉ cần một chỗ trong mạch bị hở thì không có dòng điện chạy và đèn không sáng".
18. Câu "Bảng còn trống" hiện ở màn 3 dù bảng đã có đèn và dây.
19. "Khay đồ", "Kìm (gỡ vật)" dùng được.

## Lỗi / vướng
- Kéo thả hay hụt khi kéo nhanh liên tiếp (có thể do công cụ).
- Màn 7: bấm đúng tâm công tắc 3 lần không bật, phải bấm lệch lên ~14 px (l7g.png, l7h.png).
- Nhảy màn bằng /vao thì trang Sổ tay mở lạ (st1.png, st2.png); người chơi thường không gặp.

## Điểm
Vui 7, dễ hiểu 8, học được kiến thức 8 (9 nếu sửa mục cao + vừa), giao diện 8. Dùng được ngay cho lớp 7.
