# Font Grian của nhóm có lỗi: các chữ ê ế ề ể ễ khai báo độ rộng 722 (đúng ra 584 như é è),
# nên chữ đứng sau bị đẩy xa ("trê n", "chiề u"). Tạo bản sửa assets/fonts/Font_Grian_sua.otf:
# chỉ đổi độ rộng các chữ đó, hình chữ giữ nguyên. File gốc của nhóm không bị đụng tới.
# Font CFF ghi độ rộng ở hai chỗ (bảng hmtx và đầu dữ liệu hình chữ). Trình duyệt đọc chỗ thứ hai,
# nên dựng lại dữ liệu hình chữ với độ rộng mới bằng T2CharStringPen.
from fontTools.ttLib import TTFont
from fontTools.pens.t2CharStringPen import T2CharStringPen

f = TTFont('assets/fonts/Font_Grian.otf')
cm = f.getBestCmap(); hm = f['hmtx'].metrics; gs = f.getGlyphSet()
td = f['CFF '].cff.topDictIndex[0]
cs = td.CharStrings
mau = hm[cm[ord('é')]][0]          # độ rộng chữ é làm chuẩn
for ch in 'êếềểễ':
    g = cm[ord(ch)]
    # Pen ghi thẳng số này vào charstring; theo chuẩn CFF, số ghi là (độ rộng - nominalWidthX).
    pen = T2CharStringPen(mau - td.Private.nominalWidthX, gs)
    gs[g].draw(pen)
    moi = pen.getCharString(private=td.Private, globalSubrs=td.GlobalSubrs)
    cs[g].program = moi.program
    hm[g] = (mau, hm[g][1])
    print(ch, '->', mau)
f.save('assets/fonts/Font_Grian_sua.otf')

# Kiểm tra: đọc lại, độ rộng trong dữ liệu hình chữ phải bằng mau.
k = TTFont('assets/fonts/Font_Grian_sua.otf'); kg = k.getGlyphSet(); kc = k.getBestCmap()
for ch in 'êếềểễ':
    assert kg[kc[ord(ch)]].width == mau, ch
print('đã lưu Font_Grian_sua.otf')
