# -*- coding: utf-8 -*-
"""gd7: ghep asset moi cua nhom (thu muc 18-10) vao assets/ (ghi de cung ten).
Chay: python -I -X utf8 tools/gd7_asset_1810.py
- Sao luu anh cu vao _x/asset_cu_1810/ (chi sao luu lan dau, khong de len ban cu).
- Khong sua Dom.json, khong sua 18-10.
"""
import os, shutil, math
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '18-10')
AS = os.path.join(ROOT, 'assets')
BK = os.path.join(ROOT, '_x', 'asset_cu_1810')
PV = os.path.join(ROOT, '_x', 'ev', 'asset_moi.png')
YEL = (254, 196, 49)
K = 8  # he so super-sample khi ve day


def S(n):  # mo anh nguon theo so thu tu
    name = 'Des Game Điện Đóm.png' if n == 0 else 'Des Game Điện Đóm (%d).png' % n
    return Image.open(os.path.join(SRC, name)).convert('RGBA')


# ---- do day vang cua game (assets/manh/day_thang_0.png): do day T va tam C ----
_dt = np.array(Image.open(os.path.join(AS, 'manh', 'day_thang_0.png')).convert('RGBA'))
_ys = [y for y in range(96) if _dt[y, 48, 3] > 200]
T = len(_ys)                       # do day (px)
C = (_ys[0] + _ys[-1] + 1) / 2.0   # tam day (toa do lien tuc), vd 47.0


def is_yellow(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    return (r >= 235) & (g >= 165) & (g <= 220) & (b <= 115) & (al > 0)


def strip_yellow(im):
    """Xoa day vang cua nhom, cat sat vao than (dial + 2 chot)."""
    a = np.array(im)
    a[is_yellow(a)] = 0
    im = Image.fromarray(a)
    return im.crop(im.getbbox())


def dots(im):
    """Tam hai chot do/xanh (trai, phai) trong anh da cat: ((cx,cy),(cx,cy))."""
    a = np.array(im).astype(int)
    red = (abs(a[..., 0] - 178) < 30) & (a[..., 1] < 90) & (a[..., 2] < 90) & (a[..., 3] > 200)
    blue = (a[..., 0] < 70) & (a[..., 1] < 90) & (a[..., 2] > 140) & (a[..., 3] > 200)
    m = red | blue
    h, w = m.shape
    res = []
    for lo, hi in ((0, w // 2), (w // 2, w)):
        ys, xs = np.nonzero(m[:, lo:hi])
        res.append((xs.mean() + lo + 0.5, ys.mean() + 0.5))
    return res


def rounded(points, R, n=12):
    """Duong gap khuc, bo goc ban kinh R tai cac dinh giua."""
    out = [points[0]]
    for i in range(1, len(points) - 1):
        p0, p1, p2 = points[i - 1], points[i], points[i + 1]
        v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1 = math.hypot(*v1); l2 = math.hypot(*v2)
        r = min(R, l1 / 2 if i > 1 else l1, l2 / 2 if i < len(points) - 2 else l2)
        a = (p1[0] + v1[0] / l1 * r, p1[1] + v1[1] / l1 * r)
        b = (p1[0] + v2[0] / l2 * r, p1[1] + v2[1] / l2 * r)
        for k in range(n + 1):  # bezier bac 2 qua dinh
            t = k / n
            out.append(((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * p1[0] + t * t * b[0],
                        (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * p1[1] + t * t * b[1]))
    out.append(points[-1])
    return out


def wire_layer(paths, R=9):
    """Ve cac duong day vang day T len lop 96x96 (co khu rang cua)."""
    lay = Image.new('RGBA', (96 * K, 96 * K), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for p in paths:
        pts = [(x * K, y * K) for x, y in rounded(p, R)]
        d.line(pts, fill=YEL + (255,), width=int(T * K), joint='curve')
        for x, y in (pts[0], pts[-1]):  # bo tron dau day
            d.ellipse([x - T * K / 2, y - T * K / 2, x + T * K / 2, y + T * K / 2], fill=YEL + (255,))
    return lay.resize((96, 96), Image.LANCZOS)


def fit(im, s):
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)


# ---------- ban NGANG (dong ho): day hai dau cham mep trai/phai o y=C ----------
def meter_h(n):
    src = S(n)
    wy = np.nonzero(is_yellow(np.array(src))[:, 0])[0]  # hang day o mep trai nguon
    wc = (wy.min() + wy.max() + 1) / 2.0
    s = (C - 0.5) / wc              # than nam tron trong o: dinh than >= 0
    im = fit(src, s)
    # than o ngang: giu nguyen (day nguon bi che boi day ve moi)
    a = np.array(im); a[is_yellow(a)] = 0; im = Image.fromarray(a)
    x0 = round(48 - im.width / 2); y0 = round(C - wc * s)
    (cl, cr) = dots(im)
    cell = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    cell.alpha_composite(wire_layer([[(-6, C), (x0 + cl[0], C)], [(x0 + cr[0], C), (102, C)]]))
    cell.alpha_composite(im, (x0, y0))
    return cell


# ---------- ban DOC: xoa day nhom, tu ve day gap khuc ----------
def meter_v(n, body_h=60, ya=12, yb=84):
    body = strip_yellow(S(n))
    s = body_h / body.height
    im = fit(body, s)
    (cl, cr) = dots(im)
    x0 = round(C - im.width / 2); y0 = 18
    xl = x0 + cl[0] - 3; yl = y0 + cl[1]     # day tren -> chot trai
    xr = x0 + cr[0] + 3; yr = y0 + cr[1]     # chot phai -> day duoi
    cell = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    cell.alpha_composite(wire_layer([[(C, -6), (C, ya), (xl, ya), (xl, yl)],
                                     [(xr, yr), (xr, yb), (C, yb), (C, 102)]]))
    cell.alpha_composite(im, (x0, y0))
    return cell


# ---------- pin ----------
def pin_img(n, vertical):
    im = S(n); im = im.crop(im.getbbox())
    cell = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    if vertical:
        im = im.resize((round(im.width * 96 / im.height), 96), Image.LANCZOS)
        cell.alpha_composite(im, (round(C - im.width / 2), 0))
    else:
        im = im.resize((96, round(im.height * 96 / im.width)), Image.LANCZOS)
        cell.alpha_composite(im, (0, round(C - im.height / 2)))
    return cell


# ---------- hop pin 3 ngan ----------
def hop_pin():
    src = S(8)
    box = src.crop((0, 0, 340, 1085)).convert('RGBA')
    box = box.resize((69, 288), Image.LANCZOS)  # 3 ngan khop 3 o (96 cao moi o)
    out = Image.new('RGBA', (96, 288), (0, 0, 0, 0))
    out.alpha_composite(box, (0, 0))

    def dot(box_xy):
        x0, y0, x1, y1 = box_xy
        c = src.crop((x0, y0, x1 + 1, y1 + 1))
        m = Image.new('L', (c.width * 4, c.height * 4), 0)
        ImageDraw.Draw(m).ellipse([4, 4, m.width - 5, m.height - 5], fill=255)
        c.putalpha(m.resize(c.size, Image.LANCZOS))
        return c.resize((26, 26), Image.LANCZOS)
    red = dot((490, 122, 594, 226)); blue = dot((490, 858, 594, 962))
    out.alpha_composite(red, (96 - 26, round(C - 13)))          # cuc + ngan 1
    out.alpha_composite(blue, (96 - 26, round(C + 192 - 13)))   # cuc - ngan 3
    return out


def main():
    # 1) sao luu anh cu (chi lan dau)
    targets = {}
    # (file, ham tao)
    for i, n in enumerate((0, 2, 3, 1)):  # vong: 0=+tren, 1=+phai, 2=+duoi, 3=+trai
        pass
    von = {0: lambda: meter_v(0), 1: lambda: meter_h(3), 2: lambda: meter_v(2), 3: lambda: meter_h(1)}
    amp = {0: lambda: meter_v(4), 1: lambda: meter_h(7), 2: lambda: meter_v(5), 3: lambda: meter_h(6)}
    pin = {0: lambda: pin_img(10, True), 1: lambda: pin_img(12, False),
           2: lambda: pin_img(9, True), 3: lambda: pin_img(11, False)}
    for d in range(4):
        targets['manh/von_%d.png' % d] = von[d]()
        targets['manh/ampe_%d.png' % d] = amp[d]()
        targets['manh/pin_%d.png' % d] = pin[d]()
    targets['icon/von.png'] = targets['manh/von_3.png'].resize((80, 80), Image.LANCZOS)
    targets['icon/ampe.png'] = targets['manh/ampe_3.png'].resize((80, 80), Image.LANCZOS)
    targets['icon/pin.png'] = targets['manh/pin_0.png'].resize((80, 80), Image.LANCZOS)
    targets['Hoppin_3ngan.png'] = hop_pin()

    for rel in targets:
        src = os.path.join(AS, rel); bk = os.path.join(BK, rel)
        os.makedirs(os.path.dirname(bk), exist_ok=True)
        if not os.path.exists(bk):
            shutil.copy2(src, bk)
    # 2) ghi de
    for rel, im in targets.items():
        im.save(os.path.join(AS, rel))
        print('ghi de', rel, im.size)

    # 3) kiem tra pixel day vang
    def yel(im, x, y):
        p = im.getpixel((x, y)); return p[3] > 200 and abs(p[0] - 254) < 12 and abs(p[1] - 196) < 14 and abs(p[2] - 49) < 25
    ok = True
    print('--- kiem tra day vang ---')
    for rel in targets:
        if not rel.startswith('manh/') or 'pin' in rel:
            continue
        im = Image.open(os.path.join(AS, rel)).convert('RGBA')
        d = int(rel[-5])
        if d in (1, 3):
            r = (yel(im, 1, 48), yel(im, 94, 48), 'ngang (1,48),(94,48)')
        else:
            r = (yel(im, 48, 1), yel(im, 48, 94), 'doc (48,1),(48,94)')
        ok &= r[0] and r[1]
        print('%-20s %s -> %s %s' % (rel, r[2], r[0], r[1]))
    print('TAT CA DAT' if ok else 'CO LOI')

    # 4) anh xem truoc cu/moi
    preview(targets)


def preview(targets):
    Z = 2
    bg = (58, 58, 64, 255)
    names = ['manh/von_%d.png' % d for d in range(4)] + ['manh/ampe_%d.png' % d for d in range(4)] + \
            ['manh/pin_%d.png' % d for d in range(4)]
    cw = 96 * Z + 6
    W = max(cw * 12 + 10, 1200)
    H = 20 + (96 * Z + 24) * 2 + 20 + 96 * Z * 3 + 40 + 90 * Z * 3 + 40
    sheet = Image.new('RGBA', (W, 1500), bg)
    d = ImageDraw.Draw(sheet)

    def put(im, x, y, zoom=Z, w=96, h=96):
        t = im.resize((im.width * zoom, im.height * zoom), Image.NEAREST)
        d.rectangle([x - 1, y - 1, x + t.width, y + t.height], outline=(200, 60, 200, 255))
        d.line([x, y + round(C * zoom), x + t.width, y + round(C * zoom)], fill=(255, 255, 255, 40))
        sheet.alpha_composite(t, (x, y))

    y = 20
    d.text((5, 3), 'CU (tren) / MOI (duoi) - 12 manh: von 0-3, ampe 0-3, pin 0-3', fill=(255, 255, 255, 255))
    for i, n in enumerate(names):
        old = Image.open(os.path.join(BK, n)).convert('RGBA')
        put(old, 5 + i * cw, y)
        put(targets[n], 5 + i * cw, y + 96 * Z + 10)
    y += (96 * Z + 10) * 2 + 20
    # icon + hop pin
    d.text((5, y - 14), 'ICON (cu/moi) va HOP PIN (cu/moi)', fill=(255, 255, 255, 255))
    x = 5
    for n in ['icon/ampe.png', 'icon/von.png', 'icon/pin.png']:
        old = Image.open(os.path.join(BK, n)).convert('RGBA')
        put(old, x, y, 2); put(targets[n], x, y + 80 * 2 + 10, 2)
        x += 80 * 2 + 14
    hold = Image.open(os.path.join(BK, 'Hoppin_3ngan.png')).convert('RGBA')
    put(hold, x + 20, y - 10, 2); put(targets['Hoppin_3ngan.png'], x + 20 + 200, y - 10, 2)
    # chuoi noi tiep voi day cua game de xem co khop khong
    x2 = x + 20 + 420
    wire_h = Image.open(os.path.join(AS, 'manh', 'day_thang_0.png')).convert('RGBA')
    wire_v = Image.open(os.path.join(AS, 'manh', 'day_thang_1.png')).convert('RGBA')
    d.text((x2, y - 14), 'KHOP VOI DAY GAME', fill=(255, 255, 255, 255))
    yy = y - 10
    for n in ('manh/von_3.png', 'manh/ampe_1.png', 'manh/pin_3.png', 'manh/pin_1.png'):
        put(wire_h, x2, yy, 1); put(targets[n], x2 + 96, yy, 1); put(wire_h, x2 + 192, yy, 1)
        yy += 100
    xv = x2 + 300
    for k, n in enumerate(('manh/von_0.png', 'manh/ampe_2.png', 'manh/pin_0.png')):
        base = xv + k * 100
        put(wire_v, base, y - 10, 1); put(targets[n], base, y + 86, 1); put(wire_v, base, y + 182, 1)
    sheet = sheet.crop((0, 0, W, max(y + 96 * 2 * 3 + 40, 760)))
    os.makedirs(os.path.dirname(PV), exist_ok=True)
    sheet.convert('RGB').save(PV)
    print('xem truoc:', PV)


if __name__ == '__main__':
    main()
