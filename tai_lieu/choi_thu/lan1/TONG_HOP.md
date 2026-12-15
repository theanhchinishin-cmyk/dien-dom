# Tổng hợp chơi thử "Điện Đóm" (24/11, bản build24 có 20 màn)

8 người chơi ảo, mỗi người một trình duyệt riêng, tự nhìn ảnh màn hình và bấm chuột như người thật.
Báo cáo đầy đủ của từng vai: `<vai>.md` cùng thư mục (ảnh chụp màn hình đã bỏ khi dọn thư mục 15/12).

| Vai | Ai chơi | Đã chơi | Vui | Dễ hiểu | Kiến thức | Giao diện |
|---|---|---|---|---|---|---|
| HS lớp 7 lần đầu (`hs_lop7_lan_dau`) | Sonnet | HD, màn 1-6 (tới 7) | 7 | 6 | 7 | 8 |
| Người không biết gì (`nguoi_khong_biet_gi`) | Sonnet | HD, màn 1-4 | 7 | 6 | 7 | 8 |
| HS giỏi chặng 3 (`hs_gioi_chang3`) | Sonnet | màn 11-15 | 7 | 6 | 8 | 7 |
| Game master (`game_master`) | Sonnet | thắng 16, 17; xem 18-20 | 6 | 5 | 6 | 8 |
| Giáo viên KHTN (`giao_vien_khtn`) | Sonnet | HD + 12 màn, 6 trang Sổ tay | 7 | 8 | 8 | 8 |
| QA tìm lỗi (`qa_tim_loi`) | Sonnet | màn 1, 2, 3, 6, 9, 12, 17, 19 | 7 | 7 | 8 | 7 |
| Phụ huynh (`phu_huynh`) | Sonnet | HD, màn 1-3 | 7 | 8 | 7 | 8 |
| Chuyên gia UX (`ag_chuyen_gia_ux`) | Antigravity (Gemini Flash) | HD, màn 1, 6, 9, 12, 13, 16, 20, Sổ tay | 8.5 | 8 | 9.5 | 7.5 |
| HS lớp 7 trung bình (Antigravity) | — | kẹt ở Menu, đã dừng, không có báo cáo | | | | |

## Nhiều người cùng nêu (nên ưu tiên)
1. **Ô xám không rõ là gì, thả vào không có phản hồi** (5/8: lần đầu, không biết gì, giỏi, QA, phụ huynh). Ở màn 1 ô xám nằm giữa mạch trông như chỗ cần lắp. → Đóm nói một câu khi thả vào ô xám / thả sai chỗ, và/hoặc nhắc ô xám ở lần đầu gặp.
2. **Thả sai chỗ thì đồ bay về khay im lặng** (4/8). → câu ngắn của Đóm.
3. **Chỉ xoay bằng chuột phải** (3/8): chỉ được nói ở màn hướng dẫn, máy không có chuột phải thì kẹt; xoay một chiều. → nhắc lại ở màn 2, ghi "chuột phải / phím R" gần khay.
4. **Bản đồ làng: nhà khóa trông như nhà mở, bấm vào không phản hồi** (3/8 + UX). UX gợi ý dùng hình nhà sáng/tối có sẵn của nhóm theo tiến trình.
5. **Bảng thắng che mất mạch đèn đang sáng** (2/8).
6. **Màn 1, 2, 3 trông gần giống nhau** (2/8).
7. **Đèn/LED chưa sáng chìm vào nền tối, dấu +/− trên pin và LED quá nhỏ** (phụ huynh, lần đầu, UX, QA).
8. **Chữ nhỏ**: nhãn khay đồ, chữ Sổ tay, tên màn (phụ huynh). Chữ "HÌNH MINH HỌA" trong Sổ tay trông như chữ giữ chỗ (2/8).
9. **Tên không thống nhất "Dây cong" (khay) / "Dây góc" (Đóm nói khi gỡ)** (2/8).

## Lỗi game cần kiểm lại (người chơi ảo báo, Claude chưa kiểm chứng)
- Câu "Bảng còn trống, cậu kéo đồ từ khay lên trước nhé" hiện cả khi bảng đã có đèn, dây (màn 1, 3) — 3 người gặp. Mã kết quả TRONG đang có nghĩa "người chơi chưa lắp gì", câu nói sai ý.
- Câu báo lỗi cũ không tự mất sau khi đã sửa mạch, tới khi bấm KIỂM TRA lại.
- Màn 12: khung Sơ đồ phủ lên 4 ô chơi được (cột 6-7, hàng 0-1).
- Kìm phải thả gần đúng tâm vật, lệch 10-20 px thì không gỡ, không có lời.
- Màn 7: bấm đúng tâm công tắc không bật, phải bấm lệch lên ~14 px.
- Chuột phải đôi khi không xoay ngay sau khi vừa thả đồ (có thể do chuột giả lập bấm quá nhanh).
- Màn 1: bấm chuột trái lên dây đặt sai hướng thì dây tự nhảy về đúng hướng (do màn 1 tự xoay đúng khi thả lại).
- Bấm đôi vào nhà ở bản đồ: cú bấm thứ hai rơi vào màn chơi (lời đầu của Đóm bị thay bằng "Cái này có sẵn..."). Nút CHỌN MÀN trùng chỗ nút VỀ MENU nên bấm đôi văng ra Menu.
- Màn 11: sau khi bấm Gợi ý, 5 lần kéo liên tiếp không ăn (chưa rõ quy luật).
- Thẻ kí hiệu tự bật giữa lúc đang thao tác (màn 12, 14) nuốt thao tác.
- Sao: màn 4 được 2 sao dù không sai; màn 11 được 1 sao; bấm KIỂM TRA khi mạch hở cũng tính 1 lần sai.

## Thiết kế màn
- Chặng 4 (16-20) nặng, không có màn nhẹ xen vào; 6 màn liền không gợi ý (15-20); màn 16 dài gấp đôi màn 15 (game master). Gợi ý: cho gợi ý nhẹ ở 18-20 hoặc gợi ý = hiện ô viền đỏ không tính lần sai.
- Màn 17: không nhìn ra vật nào cố định, vật nào xoay được; Đóm nói "không gỡ được" khi định xoay.
- Màn 15 dễ hơn màn 14 (không cần đọc bản vẽ) (HS giỏi). Độ khó cảm nhận 11-15: 12 < 15 < 11 < 13 < 14.
- Màn 20 thiếu cảnh kết "cả làng sáng đèn".
- Khay đồ có đúng số cần dùng nên lộ đáp án (HS lần đầu).
- Sơ đồ màn 12-14 quá nhỏ.

## Kiến thức (giáo viên KHTN) — chi tiết câu cũ → câu mới trong `giao_vien_khtn/bao_cao.md`
- Cao: thêm "theo quy ước" khi nói chiều dòng điện; thẻ công tắc màn 12 bỏ chữ "thanh gạch", nối với ý mạch hở; thẻ pin màn 11 hình hộp 3 pin nhưng kí hiệu 1 pin; gợi ý màn 1 nói rõ cực + / −.
- Vừa: SGK dùng "đóng/mở công tắc" (game đang nói "bật/tắt" với công tắc thật — nhóm đã chốt cách này, cần nhóm quyết lại); câu E3 chập mạch, E4 LED ngược (màn 7 lỗi thật ở pin), điốt ngược; bỏ câu "pin và đèn nằm ở đoạn thẳng" khỏi Sổ tay; màn 19 thêm "trong mạch nối tiếp".
- Thấp: "kí hiệu"/"KÝ HIỆU" chưa thống nhất; "đầu trơn" lạ; chưa có kí hiệu bóng đèn sợi đốt.

## Điều mọi người thích
Màn hướng dẫn rõ từng bước; Đóm dễ thương, lời ngắn, đúng tiếng Việt, đổi nét mặt; ô viền đỏ chỉ đúng chỗ hở; thẻ "vật thật → kí hiệu"; dòng "Đã cập nhật Sổ tay"; giao diện đêm ấm, không thấy dấu hiệu "làm bằng AI rẻ tiền" (UX); an toàn cho trẻ (phụ huynh); giáo viên đánh giá dùng được ngay cho lớp 7.
