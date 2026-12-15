Bạn là lập trình viên GDevelop 5 có kinh nghiệm làm game puzzle 2D cho học sinh. Project "Điện Đóm" đang mở đã có 5 level đầu chạy được. Nhiệm vụ lần này: (A) thay nút bấm và các placeholder bằng asset mới của nhóm, (B) làm tiếp Level 6–15. Dùng GDevelop MCP.

## Quy tắc bắt buộc (đọc trước)
- **Mọi logic PHẢI là event Điều kiện – Hành động chuẩn của GDevelop**: event thường, sub-event, Repeat, While, For each object, For each child variable, Group, Comment. TUYỆT ĐỐI KHÔNG dùng sự kiện JavaScript, không viết extension bằng JS, không file .js. Nhóm phải mở event sheet giải thích cho thầy.
- **Giữ nguyên kiến trúc và phong cách đang có**: bố cục bảng mạch / khung NHIỆM VỤ / khay dụng cụ, màu sắc, font chữ nội dung, giọng thoại của Đóm, cách báo lỗi, cách tính sao, gợi ý 3 mức, bảng thắng, Sổ tay. Level mới chỉ là thêm dữ liệu và thêm cơ chế, không làm lại cái đã chạy.
- **Background giữ nguyên**, không đổi.
- **Không làm hỏng L1–L5.** Sau mỗi giai đoạn, L1–L5 vẫn phải thắng được bằng F2.
- Chỉ làm đúng những gì ghi ở đây. KHÔNG thêm nhạc, bảng xếp hạng, cài đặt, level 16+, hiệu ứng trang trí ngoài phần "biến thành kí hiệu".
- Sau mỗi bước in một dòng `✅ Bước N: <đã làm gì>`. Không giải thích dài.

## Context (giữ nguyên)
- Game cho học sinh lớp 8, KHTN, chương Điện. Chơi trên máy tính, chuột.
- Canvas 1280×720. Lưới 8 cột × 5 hàng, ô 96px, gốc (40, 60). Tọa độ ô (cột, hàng), (0,0) ở trên trái.
- Kiến trúc đã có (dùng đúng tên đang có trong project; nếu khác tên ghi dưới đây thì theo project):
  - Một scene `Level` dùng chung, đọc `LevelHienTai`. Bảng mạch mỗi level là External Layout `L<n>`. Chữ và khay trong biến toàn cục `DuLieuLevel`.
  - Object `Manh` cho mọi vật trên bảng, biến `Loai`, `Cot`, `Hang`, `Huong`, `Khoa`, `DanDien`, `CucCong`, `Bat`, cấu trúc `Ho` (tren/phai/duoi/trai). `OCanLap` là ô viền nét đứt.
  - Kiểm tra mạch bằng vòng While "đi dọc dây" từ cực + của nguồn về cực −.
  - Kéo thả từ khay, chuột phải hoặc R để xoay, chuột trái bật/tắt công tắc, công cụ Gỡ (kìm).
  - F2 lắp lời giải đúng, F3 lắp lời giải sai (phím test).
- Hộp pin 3 ngăn: + ra cạnh phải ô (1,1), − ra cạnh phải ô (1,3).

## Asset
Thư mục mới nhóm gửi: `Asset/` (giải nén vào project). Copy file mới hoặc file thay đổi vào `assets/`, đổi tên có dấu hoặc dấu cách sang không dấu. Quy ước tên: `[Tên]_[Biến thể]_[Hướng]_[Trạng thái]`.
- **Nút** (`Vật dụng/`): `Nut_play`, `Nut_choi`, `Nut_choilai`, `Nut_chonman`, `Nut_goiy`, `Nut_kiemtra`, `Nut_lamlai`, `Nut_mantiep`, `Nut_sotay`, `Nut_vemenu`. Chữ đã in sẵn trên ảnh.
- **Khác**: `Sao_sang`, `Sao_tat`, `OKhoa` (ổ khóa), `Hoppin_3ngan` (556×1705, phủ 3 ô dọc), `Thia_inox`, `Dinh`, `Thuoc_nhua`, `Day_caosu` (trên bảng), `Day_caosu_icon` (trong khay), `Bongden_duongam_phai`, `Bongden_amduong_phai`, `Bongden_duongam_tren`, `Bongden_amduong_tren` (đèn có hai dây + −).
- **Font**: `Font/[ButtonFont] 1FTV-Grian.regular.otf`. Chỉ dùng cho tên level, tiêu đề bảng thắng, tiêu đề Sổ tay. Chữ nội dung giữ font cũ.
- **`Thùng rác/`**: `Daydien_3_*`, `Daydien_4`. KHÔNG cho người chơi dùng. Chỉ dùng `Daydien_3_*` làm **điểm rẽ nhánh đặt sẵn, khóa** ở L13–L15.
- **Chưa có, tự tạo ảnh tạm** (giai đoạn 2): kí hiệu nguồn, kí hiệu bóng đèn, kí hiệu công tắc (đóng/mở), ampe kế thật, vôn kế thật, kí hiệu ampe kế, kí hiệu vôn kế. Cách tạo ghi ở Giai đoạn 2.

## Giai đoạn 1: thay nút và placeholder (không đổi logic)
1. Thay nút: mỗi nút là object Sprite dùng ảnh tương ứng, giữ vị trí, kích thước gần nút cũ (giữ tỉ lệ ảnh).
   - Menu: `Nut_play` → ChonLevel, `Nut_sotay` → SoTay.
   - ChonLevel: `Nut_vemenu`. Ô level bị khóa dùng `OKhoa`.
   - Level (khung NHIỆM VỤ): `Nut_kiemtra`, `Nut_goiy`, `Nut_lamlai`, thêm `Nut_chonman` nhỏ hơn ở góc khung.
   - Bảng thắng: `Sao_sang` / `Sao_tat` cho 3 sao, `Nut_mantiep`, `Nut_choilai`, `Nut_chonman`.
   - SoTay: `Nut_vemenu`.
   - Phản hồi: rê chuột phóng 1.05, nhấn xuống 0.95, thả chuột mới chạy hành động. Làm bằng event.
2. Thay placeholder L2–L5: hộp pin → `Hoppin_3ngan` (giữ dấu + mờ trên từng ngăn), thìa, đinh, thước, dây cao su → ảnh thật. LED ở L4–L5 → `Bongden_*` đúng chiều + − (đầu + của ảnh trùng `CucCong`). Cập nhật `TODO_ASSETS.md`.
3. Áp font 1FTV-Grian cho tên level và tiêu đề.
4. **DỪNG.** Liệt kê nút và ảnh đã thay. Chờ tôi chạy thử L1–L5.

## Giai đoạn 2: cơ chế mới (dùng chung cho L6–L15)
**Ảnh tạm.** Nếu máy có Python và Pillow sẵn thì viết `tools/tao_kyhieu.py` sinh PNG 642×642 nền trong suốt vào `assets/tam/`. Nếu không có thì hỏi tôi, KHÔNG tự cài.
- Đo độ dày và màu nét của dây từ `Daydien_2_traiphai.png`, vẽ kí hiệu bằng đúng nét đó để nối liền với dây. Hai đầu nối nằm giữa hai cạnh đối diện của ô, giống dây.
- Kí hiệu theo sách KHTN 8:
  - Nguồn: hai vạch song song, vạch dài là +, có chữ + và − nhỏ.
  - Bóng đèn: vòng tròn có dấu chéo.
  - Công tắc: thanh gạch chéo hở (mở) hoặc nằm sát (đóng).
  - Ampe kế, vôn kế: vòng tròn có chữ A hoặc V, chữ + và − ở hai chốt.
- Ampe kế và vôn kế thật: hộp xám bo góc, mặt đồng hồ trắng có kim, chữ A hoặc V, hai chốt ⊕ đỏ và ⊖ xanh ở hai đầu.
- Mỗi vật có cực sinh đủ 4 hướng (`_duongam_doc` là + ở trên, `_amduong_doc` là + ở dưới, `_amduong_ngang` là + bên phải, `_duongam_ngang` là + bên trái). Vật không cực sinh `_doc` và `_ngang`. Công tắc thêm `_bat` hoặc `_tat`. Tên file ví dụ: `Kyhieu_nguon_duongam_doc`, `Kyhieu_den_ngang`, `Kyhieu_congtac_tat_doc`, `Ampeke_amduong_ngang`, `Kyhieu_vonke_duongam_doc`. Chữ trên ảnh luôn đứng thẳng.

**Loại mới cho `Manh`**:
- `nguon_kh` là nguồn, có `CucCong`.
- `den_kh` dẫn điện, không cực.
- `congtac_kh` giống công tắc thường.
- `ampe` và `ampe_kh`: dẫn điện, có `CucCong`.
- `von` và `von_kh`: có `CucCong`. Coi như **không cho dòng điện chạy qua** khi nằm trên mạch chính.
- `re_nhanh`: điểm rẽ nhánh, 3 cạnh hở. Biến mới `CanhNhanh` là cạnh dẫn vào nhánh đo.
- `o_khoa`: ô không đặt được gì. Ô tối hơn, có `OKhoa` thu nhỏ 40% ở giữa.

**Mở rộng Group "Kiểm tra mạch"** (vẫn bằng event):
1. **Đi mạch chính** như cũ, thêm:
   - Gặp `re_nhanh` thì `RaTu` là cạnh hở không phải `VaoTu` và không phải `CanhNhanh`. Ghi điểm rẽ gặp trước là `NhanhDau`, gặp sau là `NhanhCuoi`.
   - Gặp nguồn khác nguồn xuất phát → mã `THUA_NGUON`.
   - Gặp `ampe`/`ampe_kh`: vào đúng cạnh `CucCong` → `CoAmpe = 1`, sai → `E9`.
   - Gặp `von`/`von_kh` → `E7`.
2. **Đi nhánh đo** (chỉ khi mạch chính đã kín và level có `re_nhanh`): xuất phát từ cạnh `CanhNhanh` của `NhanhDau`, đi tới khi vào được `NhanhCuoi` qua cạnh `CanhNhanh` của nó.
   - Ô trống hoặc cạnh không hở → `NhanhHo = 1`.
   - Gặp `von`/`von_kh`: vào đúng `CucCong` → `CoVon = 1`, sai → `E9`.
   - Gặp `ampe`/`ampe_kh` → `E5`.
   - Tới `NhanhCuoi` mà không có vôn kế → `E3` (đèn bị nối tắt).
3. **Thứ tự xét kết quả**: `E2`, `E1`, `THUA_NGUON`, `E7`, `E5`, `E3`, `E4`, `E9`, `SW_OFF`, thiếu thiết bị level yêu cầu (`CAN_AMPE`, `CAN_VON`, `CAN_CONGTAC`), `OK`.

**Thông báo mới** (giọng như các thông báo cũ):
- `THUA_NGUON`: "Mạch đã có nguồn rồi, không cần thêm nguồn nữa."
- `E5`: "Ampe kế không được mắc song song với đèn. Ampe kế phải nằm nối tiếp trên đường dây chính."
- `E7`: "Vôn kế đang mắc nối tiếp nên đèn không sáng. Vôn kế phải mắc song song với bóng đèn."
- `E9`: "Đồng hồ bị mắc ngược, kim quay ngược rồi. Chốt + phải nối về phía cực + của nguồn."
- `CAN_AMPE`: "Đèn sáng rồi, nhưng nhiệm vụ là đo cường độ dòng điện. Lắp ampe kế vào mạch nhé."
- `CAN_VON`: "Vôn kế chưa nối vào hai đầu bóng đèn."
- `CAN_CONGTAC`: "Mạch chạy rồi, nhưng chưa có công tắc để bật tắt."

**Số đo.** Khi `OK`, ampe kế hiện chữ "0,3 A" và vôn kế hiện "3 V" ngay cạnh, font cũ, màu vàng. Công tắc mở thì hiện "0 A" và "0 V".

**Biến thành kí hiệu.** Dùng behavior Tween có sẵn: thu nhỏ về 0 trong 0,25 giây, đổi animation sang kí hiệu, phóng lại 1 trong 0,25 giây. Lúc biến, Đóm nói một câu giới thiệu kí hiệu đó. Hai thời điểm:
- "khi thắng": chạy lúc Kiểm tra ra `OK`, xong mới hiện bảng thắng.
- "khi đặt": chạy ngay lúc thả vật lên bảng.

**Yêu cầu bật tắt.** Dùng lại cơ chế "yêu cầu của Đóm" ở L5, viết thành Group dùng chung cho L8 và L15.

## Dữ liệu L6–L15
Viết tắt dây: `TP` = `Daydien_2_traiphai`, `TD` = `Daydien_2_trenduoi`, `DP` = `Daydien_2_duoiphai`, `DT` = `Daydien_2_duoitrai`, `TrP` = `Daydien_2_trenphai`, `TrT` = `Daydien_2_trentrai`. "Khóa" = có sẵn, không gỡ được. Ô không ghi là ô trống. Thả được vào mọi ô trống, trừ L11. Mỗi level ghi lời giải đúng, dùng để làm layout F2.

### Chặng 2: Kí hiệu (tên chặng: "Bản vẽ của bác thợ điện")

**L6. Bản vẽ đầu tiên** (Kí hiệu nguồn điện)
- Khóa:
  - hộp pin đã lắp đủ ở (1,1)–(1,3)
  - (2,1)–(5,1) TP; (6,1) DT
  - (6,2) đèn thật `Den_tren`, không cực
  - (6,3) TD; (6,4) TrT; (2,3) TP; (3,3) DT
- Khay: Pin ×1, Dây thẳng ×2, Dây góc ×1, Công tắc ×1, Gỡ.
- Lời giải: (3,4) TrP; (4,4), (5,4) TP. Công tắc đóng đặt thay một dây thẳng cũng thắng.
- Khi thắng: hộp pin biến thành kí hiệu nguồn đặt dọc phủ cả 3 ô, + ở trên.
- Nhiệm vụ: "Nối chỗ dây đứt để đèn sáng."
- Đóm: "Bác thợ điện bảo: thắp được đèn thì bác chỉ cho cách vẽ mạch lên giấy."
- Gợi ý: (1) "Đường dây dưới bị đứt ba ô." (2) "Cần một đoạn góc để rẽ sang phải." (3) "Ô (3,4) đặt dây góc trên-phải, hai ô sau là dây thẳng."
- Sổ tay mở khóa: "Kí hiệu nguồn điện". "Trong sơ đồ mạch điện, nguồn điện vẽ bằng hai vạch song song: vạch dài là cực +, vạch ngắn là cực −."

**L7. Đèn hóa vòng tròn** (Kí hiệu bóng đèn)
- Khóa:
  - kí hiệu nguồn (1,2), + ở trên, không xoay được
  - (1,1) DP; (2,1)–(4,1) TP; (6,1) DT
  - (6,2) công tắc thật dọc, **ban đầu mở**, bấm được
  - (6,3) TD; (6,4) TrT
  - (1,3) TrP; (2,3) TP; (3,3) DT; (3,4) TrP
- Khay: Bóng đèn thật ×1, Kí hiệu nguồn ×1 (thừa), Dây thẳng ×2, Dây góc ×1 (thừa), Công tắc ×1 (thừa), Gỡ.
- Lời giải: (5,1) bóng đèn ngang; (4,4), (5,4) TP; bật công tắc.
- Khi đặt: bóng đèn biến thành kí hiệu ⊗.
- Nhiệm vụ: "Lắp bóng đèn vào sơ đồ cho mạch kín, rồi đóng công tắc."
- Đóm: "Trên bản vẽ không có bóng đèn tròn tròn đâu. Cậu lắp vào thử xem nó thành hình gì!"
- Gợi ý: (1) "Còn một ô trống ở hàng trên và hai ô ở hàng dưới." (2) "Công tắc đang mở, nhớ bấm cho nó đóng lại." (3) "Đèn ở (5,1), hai dây thẳng ở (4,4) và (5,4)."
- Sổ tay mở khóa: "Kí hiệu bóng đèn". "Bóng đèn vẽ bằng vòng tròn có dấu chéo bên trong."

**L8. Công tắc trên giấy** (Kí hiệu công tắc)
- Khóa:
  - kí hiệu nguồn (1,2), + trên
  - (1,1) DP; (2,1)–(5,1) TP; (6,1) DT
  - kí hiệu đèn (6,2) dọc
  - (6,3) TD; (6,4) TrT; (1,3) TrP; (2,3) DT
- Khay: Công tắc thật ×1, Dây thẳng ×3, Dây góc ×1, Kí hiệu nguồn ×1 (thừa), Gỡ.
- Lời giải: (2,4) TrP; (3,4), (4,4), (5,4), trong đó một ô là công tắc.
- Khi đặt: công tắc biến thành kí hiệu, đóng hoặc mở theo trạng thái.
- Bắt buộc có công tắc (`CAN_CONGTAC`). Kiểm tra đạt thì chạy yêu cầu bật tắt:
  - "Tắt đèn giúp tớ để xem kí hiệu công tắc mở trông thế nào."
  - "Giờ bật lại nào."
- Nhiệm vụ: "Lắp mạch có công tắc, rồi bật tắt theo lời Đóm."
- Đóm: "Công tắc trên bản vẽ cũng biết đóng mở đấy, cậu thử xem."
- Gợi ý: (1) "Từ ô (2,3) dây phải đi xuống hàng dưới." (2) "Công tắc đặt vào một trong ba ô thẳng ở hàng dưới." (3) "(2,4) góc trên-phải, rồi ba ô thẳng, một ô là công tắc."
- Sổ tay mở khóa: "Kí hiệu công tắc". "Công tắc mở vẽ thanh gạch chéo hở ra. Công tắc đóng vẽ thanh nằm sát, nối liền mạch."

**L9. Tự vẽ mạch nhà Đóm** (Toàn kí hiệu)
- Khóa: chỉ có ô khóa ở (0,2), (2,1), (2,3), (4,2), (5,2), (7,1), (7,3). Không có gì khác.
- Khay: Kí hiệu nguồn ×1, Kí hiệu đèn ×1, Kí hiệu công tắc ×1, Dây thẳng ×3, Dây góc ×4, Gỡ.
- Thắng: **bất kỳ** vòng kín nào có nguồn, đèn, công tắc đóng.
- Lời giải mẫu: vòng chữ nhật cột 3–6, hàng 1–3.
  - Góc: (3,1) DP, (6,1) DT, (6,3) TrT, (3,3) TrP.
  - Sáu ô cạnh: (4,1), (5,1), (6,2), (5,3), (4,3), (3,2), chia cho 3 kí hiệu và 3 dây thẳng (đúng hướng).
- Nhiệm vụ: "Tự lắp cả mạch: nguồn, đèn, công tắc. Dây có hạn, tính trước nhé."
- Đóm: "Lần này bác để cậu tự vẽ từ đầu. Chỉ có 7 đoạn dây thôi đấy!"
- Gợi ý: (1) "Mạch kín là một vòng khép lại, cần đủ 4 góc." (2) "3 kí hiệu và 3 dây thẳng xếp vào 6 ô cạnh của một hình chữ nhật." (3) Viền mờ 10 ô của lời giải mẫu trong 3 giây.
- Sổ tay: "Sơ đồ mạch điện". "Sơ đồ mạch điện dùng kí hiệu thay cho hình vẽ thật, vẽ nhanh hơn và ai nhìn cũng hiểu giống nhau."

**L10. Ai phá mạch điện?** (Level bonus)
- Mạch dựng sẵn, có 3 chỗ hỏng. Chỉ nguồn và đèn bị khóa, mọi mảnh khác gỡ hoặc xoay được.
  - Kí hiệu nguồn (1,2) + trên, khóa; kí hiệu đèn (6,2) dọc, khóa.
  - (1,1) DP; (2,1) TP; **(3,1) thước nhựa** (hỏng 1); (4,1), (5,1) TP; (6,1) DT.
  - **(6,3) đặt sai thành DP** (hỏng 2, đúng phải là TrT).
  - (5,3) TP; **(4,3) kí hiệu công tắc đang mở** (hỏng 3); (3,3), (2,3) TP; (1,3) TrP.
- Khay: Dây thẳng ×1, Đinh ×1, Gỡ.
- Kiểm tra chỉ báo lỗi đầu tiên gặp, nên người chơi sửa lần lượt.
- Lời giải: thay thước bằng dây thẳng hoặc đinh, xoay (6,3) thành TrT, đóng công tắc.
- Nhiệm vụ: "Có 3 chỗ hỏng. Tìm và sửa cho đèn sáng."
- Đóm: "Đêm qua có đứa nghịch ngợm phá mạch nhà tớ! Cậu làm thám tử giúp tớ nhé."
- Gợi ý: (1) "Có một vật không dẫn điện đang nằm trên dây." (2) "Có một đoạn dây góc quay sai hướng." (3) "Nhìn kĩ kí hiệu công tắc: nó đang đóng hay mở?"
- Sổ tay: "Mẹo tìm lỗi mạch". "Mạch không chạy thì kiểm tra lần lượt: có vật cách điện không, dây có nối kín không, công tắc đã đóng chưa."

### Chặng 3: Đồng hồ đo (tên chặng: "Trạm đo của làng")

**L11. Đồng hồ đo dòng** (Ampe kế)
- Khóa:
  - kí hiệu nguồn ngang (3,1), + bên TRÁI
  - (2,1) TP; (1,1) DP
  - (1,2) kí hiệu công tắc dọc, đóng
  - (1,3) TrP; (2,3), (3,3) TP
  - (4,3) kí hiệu đèn ngang
  - (5,3) TP; (6,3) TrT; (6,1) DT; (5,1), (4,1) TP
- Ô cần lắp: (6,2). **Chỉ thả vào ô này.**
- Khay: Ampe kế thật ×1, Pin ×1 (thừa), Dây thẳng ×1, Dây góc ×1, Gỡ.
- Thắng: ampe kế dọc ở (6,2), chốt + ở DƯỚI (dòng điện đi từ dưới lên). Dây thẳng → `CAN_AMPE`. Ngược → `E9`.
- Nhiệm vụ: "Lắp ampe kế để đo dòng điện chạy qua đèn."
- Đóm: "Bác trưởng trạm muốn biết dòng điện qua đèn mạnh cỡ nào. Nhờ cậu lắp đồng hồ đo!"
- Gợi ý: (1) "Dòng điện chạy từ cực + của nguồn. Lần theo dây xem nó đi qua ô trống theo chiều nào." (2) "Dòng điện đi qua ô trống từ dưới lên." (3) "Xoay ampe kế cho chốt + ở dưới."
- Sổ tay mở khóa: "Ampe kế". "Ampe kế đo cường độ dòng điện, đơn vị ampe (A). Ampe kế mắc nối tiếp với đèn, chốt + nối về phía cực + của nguồn."

**L12. Chữ A trong vòng tròn** (Kí hiệu ampe kế)
- Khóa:
  - kí hiệu nguồn (1,2) **+ ở DƯỚI**
  - (1,3) TD; (1,4) TrP; (2,4) TP
  - kí hiệu đèn (6,2) dọc
  - (6,1) DT; (2,1)–(5,1) TP; (1,1) DP
  - ô khóa (4,4), (5,4)
- Khay: Ampe kế thật ×1, Dây thẳng ×2, Dây góc ×3, Gỡ.
- Lời giải: (3,4) TrT, (3,3) DP; (4,3) và (5,3) là một ampe kế ngang (+ bên TRÁI) và một dây thẳng; (6,3) TrT. Thiếu ampe kế → `CAN_AMPE`.
- Khi thắng: ampe kế biến thành kí hiệu (A) và hiện "0,3 A".
- Nhiệm vụ: "Nối mạch từ đầu dây dưới tới đèn, có ampe kế đúng chiều."
- Đóm: "Nguồn lần này đặt ngược đấy. Lần theo dòng điện cho kĩ trước khi lắp nhé."
- Gợi ý: (1) "Cực + của nguồn ở dưới, dòng điện đi ra từ dây hàng dưới." (2) "Hàng dưới bị khóa, phải vòng lên hàng 3." (3) Viền mờ lời giải trong 3 giây.
- Sổ tay mở khóa: "Kí hiệu ampe kế". "Ampe kế vẽ bằng vòng tròn có chữ A, ghi dấu + và − ở hai chốt."

**L13. Đồng hồ đứng ngoài** (Vôn kế)
- Khóa:
  - kí hiệu nguồn (1,2) + trên
  - (1,1) DP
  - rẽ nhánh (2,1) `Daydien_3_trentraiphai`, `CanhNhanh = tren`
  - (3,1) TP; kí hiệu đèn (4,1) ngang; (5,1) TP
  - rẽ nhánh (6,1) `Daydien_3_trenduoitrai`, `CanhNhanh = tren`
  - (6,2) TD; (6,3) TrT
  - kí hiệu công tắc (4,3) ngang, đóng, bấm được
  - (3,3), (2,3) TP; (1,3) TrP
- Ô trống: (5,3) trên mạch chính; (2,0)–(6,0) cho nhánh đo.
- Khay: Vôn kế thật ×1, Dây thẳng ×3, Dây góc ×2, Gỡ.
- Lời giải: (5,3) TP. Nhánh: (2,0) DP; (3,0), (4,0), (5,0) gồm vôn kế ngang (+ bên TRÁI) và 2 dây thẳng; (6,0) DT.
- Bẫy để test F3:
  - vôn kế ở (5,3) → `E7`
  - nhánh chỉ toàn dây → `E3`
  - vôn kế ngược → `E9`
- Nhiệm vụ: "Đo hiệu điện thế giữa hai đầu bóng đèn."
- Đóm: "Đồng hồ này lạ lắm, nó không đứng trên đường dây mà đứng bên cạnh đèn."
- Gợi ý: (1) "Mạch chính còn hở một ô. Nối nó bằng dây thôi." (2) "Vôn kế đặt ở đường vòng phía trên, nối hai đầu bóng đèn." (3) "Chốt + của vôn kế quay về điểm rẽ gần cực + hơn (bên trái)."
- Sổ tay mở khóa: "Vôn kế". "Vôn kế đo hiệu điện thế, đơn vị vôn (V). Vôn kế mắc song song với bóng đèn, chốt + nối về phía cực + của nguồn."

**L14. Chữ V trong vòng tròn** (Kí hiệu vôn kế)
- Khóa:
  - kí hiệu nguồn (1,2) **+ ở DƯỚI**
  - (1,3) TD; (1,4) TrP; (2,4), (3,4) TP
  - kí hiệu ampe kế (4,4) ngang, + bên trái, hiện số đo khi thắng
  - (5,4) TP; (6,4) TrT
  - rẽ nhánh (6,3) `Daydien_3_trenduoiphai`, `CanhNhanh = phai`
  - kí hiệu đèn (6,2) dọc
  - rẽ nhánh (6,1) `Daydien_3_trenduoiphai`, `CanhNhanh = phai`
  - (6,0) DT; (5,0), (4,0) TP; (1,0) DP; (1,1) TD
- Ô trống: (2,0), (3,0) trên mạch chính; (7,1)–(7,3) cho nhánh.
- Khay: Vôn kế thật ×1, Pin ×1 (thừa), Dây thẳng ×2, Dây góc ×2, Gỡ.
- Lời giải: (2,0), (3,0) TP. Nhánh: (7,3) TrT; (7,2) vôn kế dọc, **+ ở DƯỚI**; (7,1) DT.
- Khi thắng: vôn kế biến thành kí hiệu (V), hiện "3 V" và "0,3 A".
- Nhiệm vụ: "Nối kín mạch, rồi mắc vôn kế đo hai đầu bóng đèn."
- Đóm: "Trạm đo cần cả hai đồng hồ chạy cùng lúc. Ampe kế lắp rồi, còn vôn kế!"
- Gợi ý: (1) "Hàng trên cùng còn hở hai ô." (2) "Dòng điện vào đèn từ dưới lên, nên điểm rẽ dưới gần cực + hơn." (3) "Vôn kế ở (7,2), chốt + ở dưới."
- Sổ tay mở khóa: "Kí hiệu vôn kế". "Vôn kế vẽ bằng vòng tròn có chữ V, ghi dấu + và − ở hai chốt."

**L15. Trạm đo của làng** (Toàn kí hiệu, level chốt)
- Khóa:
  - kí hiệu nguồn (1,2) + trên
  - (1,1) DP
  - rẽ nhánh (4,1) `Daydien_3_trentraiphai`, `CanhNhanh = tren`
  - kí hiệu đèn (5,1) ngang
  - rẽ nhánh (6,1) `Daydien_3_trenduoitrai`, `CanhNhanh = tren`
  - (6,3) TrT; (1,3) TrP
- Ô trống:
  - mạch chính: (2,1), (3,1), (6,2), (5,3), (4,3), (3,3), (2,3)
  - nhánh: (4,0), (5,0), (6,0)
- Khay: Kí hiệu ampe kế ×1, Kí hiệu vôn kế ×1, Kí hiệu công tắc ×1, Dây thẳng ×5, Dây góc ×2, Gỡ.
- Thắng (cần đủ ampe kế, vôn kế, công tắc):
  - Mạch chính: ampe kế, công tắc và 5 dây thẳng ở 7 ô trống, đúng hướng.
  - Chiều chốt + của ampe kế theo chỗ đặt: hàng 1 thì + bên trái, ô (6,2) thì + ở trên, hàng 3 thì + bên phải.
  - Nhánh: (4,0) DP, (5,0) vôn kế + bên trái, (6,0) DT.
- Kiểm tra đạt thì chạy yêu cầu bật tắt:
  - "Tắt công tắc xem hai đồng hồ chỉ bao nhiêu nhé." → hiện 0 A, 0 V.
  - "Bật lại nào!" → hiện lại số đo, thắng.
- Bẫy để test F3: ampe kế ở nhánh → `E5`; vôn kế ở mạch chính → `E7`; ampe kế hàng 3 mà + bên trái → `E9`.
- Nhiệm vụ: "Lắp đủ ampe kế, vôn kế, công tắc để trạm đo hoạt động."
- Đóm: "Cả làng chờ trạm đo sáng đèn. Lần này cậu tự chọn chỗ đặt từng đồng hồ!"
- Gợi ý: (1) "Ampe kế nằm trên đường dây chính, vôn kế nằm ở đường vòng nối hai đầu đèn." (2) "Chốt + luôn quay về phía dòng điện đi tới. Ở hàng dưới, dòng điện đi từ phải sang trái." (3) Viền mờ một lời giải đúng trong 3 giây.
- Sổ tay: "Mạch hở thì không có dòng điện". "Khi công tắc mở, mạch hở, không có dòng điện chạy qua. Ampe kế chỉ 0."

## Màn chọn level
15 ô chia 3 hàng theo chặng, mỗi hàng có tên chặng: "Chặng 1 · Nguồn điện", "Chặng 2 · Kí hiệu", "Chặng 3 · Đồng hồ đo". Ô khóa dùng `OKhoa`, ô đã xong hiện sao nhỏ (`Sao_sang`/`Sao_tat`). Mở khóa tuần tự.

## Thứ tự làm và điểm dừng
1. Qua MCP, liệt kê scene, object, external layout, biến toàn cục, tên các Group event hiện có. In tóm tắt tối đa 15 dòng. KHÔNG đọc toàn bộ `game.json`.
2. Giai đoạn 1 → **DỪNG** chờ tôi test.
3. Sinh ảnh tạm, thêm loại `Manh` mới, mở rộng "Kiểm tra mạch", biến thành kí hiệu.
4. Làm L6–L10 kèm layout F2 (và F3 cho L10 trước khi sửa) → **DỪNG**, in danh sách thao tác test.
5. Làm L11–L15 kèm layout F2 và các layout F3 bẫy đã ghi → **DỪNG**, in danh sách thao tác test.
6. Cập nhật màn chọn level, Sổ tay (10 mục mới), `TODO_ASSETS.md` (liệt kê ảnh tạm trong `assets/tam/` cần nhóm vẽ lại), `CREDITS.md`. In tóm tắt cuối.

## Giới hạn và quy tắc dừng
- KHÔNG dùng sự kiện JavaScript dưới bất kỳ hình thức nào. Việc gì không làm được bằng event chuẩn thì dừng và hỏi tôi.
- KHÔNG đọc toàn bộ `game.json`. Nếu MCP thiếu tool, sao lưu `game.json.bak` rồi mới sửa đúng phần cần bằng script, vẫn chỉ ghi event condition – action chuẩn. Sửa xong mở lại project kiểm tra.
- KHÔNG cài thư viện hay extension mới, KHÔNG xóa file của nhóm, KHÔNG đổi background.
- Một tool MCP lỗi 2 lần liên tiếp với cùng thao tác: dừng, báo lỗi nguyên văn, đề xuất cách khác.
- Đặc tả mâu thuẫn hoặc lời giải không khớp lưới: hỏi tôi một câu ngắn, không tự đoán.
- Ngữ cảnh dùng quá nửa thì đề nghị tôi /compact trước khi sang giai đoạn tiếp.

## Xong khi
- 15 level chơi được từ Menu tới bảng thắng. L1–L5 vẫn chạy như cũ.
- F2 ở mọi level cho ra thắng. Mỗi layout F3 cho ra đúng mã lỗi đã ghi.
- Mọi nút dùng ảnh trong `Vật dụng/`, background không đổi.
- Event sheet không có sự kiện JavaScript. Mọi Group có tên và comment.
