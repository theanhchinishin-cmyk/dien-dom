# Xuất DANH_SACH_ASSET_TU_VE.md thành PDF (có chèn ảnh minh hoạ vào từng mục).
# Cần: pandoc, Chrome (puppeteer). Chạy: python -I -X utf8 tools/xuat_pdf_asset.py
import glob, os, re, subprocess, sys
ROOT = os.getcwd()
md = open('DANH_SACH_ASSET_TU_VE.md', encoding='utf8').read()
A = 'DANH_SACH_ASSET_TU_VE_anh/'
# ảnh chèn ngay sau tiêu đề mục (tiêu đề bắt đầu bằng ...)
CHEN = {
    '## 3.': ['1_kihieu_mach.png'],
    '## 4.': ['2_giao_dien_ui.png'],
    '## 5.': ['3_the_va_bang_kihieu.png'],
    '## 6.': ['4_ban_do_chon_man.png', '4b_ban_do_duong_di.png'],
    '## 8.': ['5_pha_nhom_va_ai.png'],
}
out = []
for line in md.split('\n'):
    out.append(line)
    for k, v in CHEN.items():
        if line.startswith(k + ' '):
            out.append('')
            for f in v: out.append('![](%s%s)' % (A, f)); out.append('')
open('_x/asset_pdf.md', 'w', encoding='utf8').write('\n'.join(out))
css = '''
@page { size: A4; margin: 14mm 12mm; }
body { font-family: "Segoe UI", "Segoe UI Emoji", Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1b1f33; max-width: none; }
h1 { font-size: 21pt; color: #1f2a6b; border-bottom: 3px solid #f2b02e; padding-bottom: 6px; }
h2 { font-size: 14.5pt; color: #1f2a6b; margin-top: 22px; border-left: 6px solid #f2b02e; padding-left: 8px; page-break-after: avoid; }
h3 { font-size: 12pt; color: #3a4a9a; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 14px; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th { background: #2d3a85; color: #fff; text-align: left; padding: 5px 7px; }
td { border-bottom: 1px solid #d6d9ea; padding: 4px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #f5f6fc; }
code { font-family: Consolas, monospace; font-size: 8.6pt; background: #eef0fa; padding: 1px 4px; border-radius: 3px; word-break: break-all; }
img { max-width: 100%; border: 1px solid #c9cde6; border-radius: 6px; margin: 6px 0 10px; page-break-inside: avoid; }
p, li { orphans: 3; widows: 3; }
'''
open('_x/asset_pdf.css', 'w', encoding='utf8').write(css)
subprocess.run(['pandoc', '_x/asset_pdf.md', '-f', 'gfm', '-t', 'html5', '-s', '--embed-resources', '--metadata', 'title=Asset do AI tự vẽ trong game Điện Đóm',
                '--metadata', 'pagetitle=Asset do AI tự vẽ', '-c', '_x/asset_pdf.css', '-V', 'lang=vi', '-o', '_x/asset_pdf.html'], check=True)
# bỏ tiêu đề trùng do pandoc thêm từ metadata
h = open('_x/asset_pdf.html', encoding='utf8').read()
h = re.sub(r'<header id="title-block-header">.*?</header>', '', h, flags=re.S)
open('_x/asset_pdf.html', 'w', encoding='utf8').write(h)
chrome = glob.glob(os.path.expanduser('~/.cache/puppeteer/chrome/win64-*/chrome-win64/chrome.exe'))[-1]
url = 'file:///' + os.path.abspath('_x/asset_pdf.html').replace(os.sep, '/').replace(' ', '%20')
pdf = os.path.abspath('DANH_SACH_ASSET_TU_VE.pdf')
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--print-to-pdf=' + pdf, url], check=True, timeout=180)
print('xong', pdf, os.path.getsize(pdf) // 1024, 'KB')
