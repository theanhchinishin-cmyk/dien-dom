# Tổng hợp chơi thử "Điện Đóm" lượt 2 (13-14/12, bản Excel Final, build27)

8 người chơi ảo (Sonnet), mỗi người một trình duyệt riêng, nhìn ảnh chụp màn hình rồi bấm, kéo, xoay.
Báo cáo từng vai: `<vai>.md` cùng thư mục (ảnh chụp màn hình đã bỏ khi dọn thư mục 15/12).

| Vai | Đã chơi | Vui | Dễ hiểu | Kiến thức | Giao diện |
|---|---|---|---|---|---|
| HS lớp 7 lần đầu (`hs_lop7_lan_dau`) | thắng 1-6 | 7 | 6 | 8 | 7 |
| Người không biết gì (`nguoi_khong_biet_gi`) | thắng 1-4, kẹt ở 5 | 7 | 6 | 7 | 8 |
| HS săn 3 sao (`dua_sao`) | thắng 1-4, kẹt ở 5 | 7 | 6 | 8 | 8 |
| HS giỏi (`hs_gioi_chang3`) | thắng 10-15 | 7 | 7 | 8 | 7 |
| Game master (`game_master`) | thắng 1-5, 8, 10, 16 | 7 | 6 | 8 | 8 |
| Giáo viên KHTN (`giao_vien_khtn`) | thắng 1, 2, 3, 6, 7, 9, 11, 12 | 7 | 7 | 6 | 8 |
| Phụ huynh (`phu_huynh`) | thắng 1-4, kẹt ở 5 | 6 | 6 | 7 | 7 |
| Tìm lỗi (`qa_tim_loi`) | thử tình huống lạ ở 1, 3-6, 8, 10, 12, 15 | 7 | 7 | 8 | 8 |
| **Trung bình** | | **6,9** | **6,4** | **7,5** | **7,6** |

Màn 17-20 chưa ai chơi thắng trong lượt này (bot chạy lời giải thì cả 20 màn đều thắng được).

## Đọc số liệu cho đúng
- Người chơi ảo mất 10-20 giây giữa lúc nhìn ảnh và lúc bấm. Vì vậy "kẹt ở màn 5" và thời gian mỗi màn **không** nói được người thật có kịp không.
  Một số vai phải dùng script hoặc đọc vị trí món đang chạy mới chộp được đồ trên băng chuyền. Băng chuyền và mốc ★2 cần người thật chơi thử.
- Lúc 8 vai chạy cùng lúc, máy quá tải, game chạy chậm. Lỗi "màn hình đen rồi trắng sau khi thắng màn 4" chỉ gặp 1 lần lúc đó; thắng lại màn 4 thêm 6 lần không gặp nữa.

## Đã sửa (lỗi do đợt 26 gây ra)
1. Sổ tay: 3 trang Dây dẫn, Bóng đèn, Nguồn điện không bao giờ mở với người chơi mới (giáo viên phát hiện). → mở khi thắng màn 1. `tools/gd26c_so_tay.py`
2. Băng chuyền màn 10, 15: món gỡ bằng kìm quay về băng đè lên món khác (tìm lỗi, game master). → vào chỗ còn trống. `tools/gd26d_bang_chuyen.py`
3. Màn 5: băng có khoảng trống dài khoảng 6 giây giữa hai lượt (tìm lỗi). → bỏ khoảng trống.
4. Màn 5: GỢI Ý bảo "xoay lại" trong khi màn này không xoay được (phụ huynh). → "dây ở ô đang nháy sai hướng, cậu gỡ ra lấy dây khác nhé".

## Chưa sửa, cần nhóm quyết
### Nên làm trước
1. **Câu báo LED ngược sai ở màn 7, 8, 11, 12, 13** (giáo viên, game master, tìm lỗi): Đóm bảo xoay đèn LED, nhưng LED gắn cố định, phải lật pin. Đã kiểm trong dữ liệu: đúng cả 5 màn.
2. **Không hiểu vì sao mất sao** (7/8 vai). Sao tô từ trái sang theo số lượng, nên chậm giờ mà không dùng gợi ý vẫn trông như mất ★3. Bản demo của nhóm tô đúng từng sao và ghi lý do.
3. **Ô xám giữa màn 1 trông như ô trống cần lắp** (5/8 vai, lượt 1 cũng 5/8). Câu mở đầu "kéo dây vào ô trống" càng làm nhầm. Thả vào thì đồ bay về khay, Đóm không nói gì.
4. **Luật "dùng hết đồ" không nói trước** (4/8 vai, màn 4, 6, 10, 16): chỉ biết sau khi bấm KIỂM TRA và bị báo sai. Câu mở đầu màn 10 nói "nhiều dây thừa" càng dễ hiểu nhầm.

### Nên làm tiếp
5. Công tắc khó biết đang bật hay tắt (4/8 vai).
6. Màn 5 nên có thẻ giới thiệu băng chuyền như thẻ Kìm (2 vai).
7. "Dây cong" (khay) và "Dây góc" (Đóm) lẫn lộn (4 vai).
8. Bản đồ làng: nhà chưa mở trông như nhà đã mở, bấm vào không có phản hồi (3 vai).
9. Băng chuyền: món cùng loại nằm liền nhau nên phải chờ lâu (demo của nhóm có xáo trộn); game master đề xuất chạy nhanh hơn, phụ huynh lại thấy nên chậm hơn.
10. Lời báo lỗi cũ vẫn còn sau khi đã sửa mạch (2 vai).
11. Mốc ★2 màn 8 (35 giây) có vẻ gắt, game master đề xuất 60-75; màn 5 từ 90 lên 120.
12. Hình pin, điốt trong khay khác hướng khi thả ra bảng (3 vai).

### Nhỏ
- Giáo viên đề xuất gợi ý dạy khái niệm trước rồi mới chỉ ô; thêm "theo quy ước" khi nói chiều dòng điện; nối "bật/tắt" với "đóng/mở". 24 đề xuất câu chữ trong báo cáo giáo viên.
- Sơ đồ màn 12-14 nhỏ, công tắc đóng trên sơ đồ khó nhận ra.
- Màn 1 chưa có kìm mà Đóm vẫn nói "Muốn gỡ thì cậu dùng kìm nhé".

## Không phải lỗi (đã kiểm lại)
- Màn 4 dư 2 dây thẳng vẫn thắng: đúng luật Excel, mảnh tháo ra từ bảng không bắt buộc dùng lại. Để thiếu đồ gốc thì vẫn bị chặn (hai vai khác đã gặp).
- Gợi ý dùng rồi, bấm LÀM LẠI không lấy lại được: cố ý.

## Điều mọi người thích
Màn 1-4 mỗi màn dạy đúng một ý; thẻ "Đồ mới" dễ hiểu; gợi ý mới (ô nháy kèm hình mờ) giúp được; ô viền đỏ chỉ đúng chỗ hở; lời Đóm ngắn, thân thiện; dòng Sổ tay ở bảng thắng; giao diện đẹp.
