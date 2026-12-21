// Đợt 30: bảng Cài đặt (Menu + màn), lưu âm lượng, lời báo lỗi cũ đổi sau khi sửa mạch, hướng đồ lấy từ khay, xáo trộn băng chuyền.
// (2) bật phím test, F2 lắp lời giải, bấm Kiểm tra (màn 7: tắt rồi bật công tắc) -> phải thắng.
// node test_dot10.mjs <thư mục build> <thư mục ảnh>
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const ROOT = process.argv[2]; const OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const CHROME = process.env.USERPROFILE + '/.cache/puppeteer/chrome/win64-148.0.7778.167/chrome-win64/chrome.exe';
const mime = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.ttf': 'font/ttf', '.otf': 'font/otf', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/, '/index.html')); if (f.endsWith('nhac_nen.mp3')) { s.writeHead(404); s.end(); return; } fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); s.end(); } else { s.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream' }); s.end(d); } }); }).listen(0);
const PORT = 9300 + Math.floor(Math.random() * 90);
const ch = spawn(CHROME, ['--headless=new', '--remote-debugging-port=' + PORT, '--window-size=1280,720', '--user-data-dir=' + process.env.TEMP + '/cdp-d10-' + Date.now(), '--autoplay-policy=no-user-gesture-required', `http://127.0.0.1:${srv.address().port}/index.html`]);
const sleep = ms => new Promise(r => setTimeout(r, ms)); let tabs;
for (let i = 0; i < 60; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); if (tabs.find(t => t.type === 'page')) break; } catch { } await sleep(250); }
const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = {}; const errors = [];
ws.onmessage = m => { const d = JSON.parse(m.data); if (pend[d.id]) { pend[d.id](d.result); delete pend[d.id]; } if (d.method === 'Runtime.exceptionThrown') errors.push((d.params.exceptionDetails.exception || {}).description || d.params.exceptionDetails.text); if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') errors.push(d.params.args.map(a => a.value).join(' ')); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async e => { const r = await cmd('Runtime.evaluate', { expression: e, returnByValue: true }); if (!r) return 'ERR noresult'; return r.exceptionDetails ? 'ERR ' + (r.exceptionDetails.exception || {}).description : r.result.value; };
await cmd('Runtime.enable'); await cmd('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false }); await sleep(3000);
for (let i = 0; i < 60; i++) { const ok = await ev(`(() => { if (!window.gdjs || !gdjs.RuntimeScene) return false; const p = gdjs.RuntimeScene.prototype; if (p.__hook) return true; const o = p.renderAndStep; p.renderAndStep = function(...a){ window.__g = this.getGame(); return o.apply(this, a); }; p.__hook = 1; return true; })()`); if (ok === true) break; await sleep(250); }
for (let i = 0; i < 60 && !(await ev('!!window.__g')); i++) await sleep(250);
const key = async k => { const c = { F2: 113, r: 82 }[k]; await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(300); };
const mv = (x, y) => cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none', buttons: 0 });
const click = async (x, y) => { await mv(x, y); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', buttons: 1, clickCount: 1 }); await sleep(110); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', buttons: 0, clickCount: 1 }); await sleep(300); };
const shot = async n => { const r = await cmd('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(path.join(OUT, n + '.png'), Buffer.from(r.data, 'base64')); };
const SC = `window.__g.getSceneStack().getCurrentScene()`;
const V = n => ev(`(() => { try { return ${SC}.getVariables().get('${n}').getAsString(); } catch { return null } })()`);
const thoai = () => ev(`(() => { const o = ${SC}.getObjects('TxtThoai')[0]; return o ? o.getString() : '' })()`);
const okhay = loai => ev(`(() => { const o = ${SC}.getObjects('OKhay').find(o => o.getVariables().get('LoaiKhay').getAsString() === '${loai}'); return o ? [Math.round(o.getX() + 40), Math.round(o.getY() + 40)] : null })()`);
const tam = o => ev(`(() => { const o = ${SC}.getObjects('${o}')[0]; return o ? [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] : null })()`);
const o = (c, h) => [40 + 96 * c + 48, 60 + 96 * h + 48];
const keo = async (a, b) => { await mv(a[0], a[1]); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: a[0], y: a[1], button: 'left', buttons: 1, clickCount: 1 }); await sleep(120);
  for (let i = 1; i <= 8; i++) { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a[0] + (b[0] - a[0]) * i / 8, y: a[1] + (b[1] - a[1]) * i / 8, button: 'left', buttons: 1 }); await sleep(40); }
  await sleep(100); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: b[0], y: b[1], button: 'left', buttons: 0, clickCount: 1 }); await sleep(450); };
const cham = async p => { await click(p[0], p[1]); await sleep(250); };
const vat = (c, h) => ev(`(() => { const m = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('Cot').getAsNumber() === ${c} && o.getVariables().get('Hang').getAsNumber() === ${h}); return m ? [m.getVariables().get('Loai').getAsString(), m.getVariables().get('Huong').getAsNumber(), m.getVariables().get('LaKiHieu').getAsNumber(), m.getAnimationName()] : null })()`);
const kiemtra = async () => { const p = await tam('NutKiemTra'); await click(p[0], p[1]); await sleep(900); };
const GV = n => ev(`window.__g.getVariables().get('${n}').getAsString()`);
const dem = n => ev(`${SC}.getObjects('${n}').filter(o => o.isVisible()).length`);
const dahieu = async () => { for (let i = 0; i < 4; i++) { if ((await V('TrangThaiGame')) !== 'xemthe') return; const p = await tam('NutDaHieu'); if (p) await click(p[0], p[1]); await sleep(600); } };
const vao = async (ten, lv) => { await ev(`(() => { const v = window.__g.getVariables(); v.get('CheDoTest').setNumber(0); v.get('LevelHienTai').setNumber(${lv}); window.__g.getSceneStack().replace('${ten}', true); return 1 })()`); await sleep(1500); };
const tien = (mo, sao) => ev(`(() => { const g = window.__g; g.getVariables().get('MoKhoa').setNumber(${mo}); const s = ${JSON.stringify(sao)}; for (let i = 0; i <= 20; i++) g.getVariables().get('Sao').getChild('L' + i).setNumber(s[i] || 0); return 1 })()`);
await sleep(1500);


const phai = async p => { await mv(p[0], p[1]); await sleep(80); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: p[0], y: p[1], button: 'right', buttons: 2, clickCount: 1 }); await sleep(110); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: p[0], y: p[1], button: 'right', buttons: 0, clickCount: 1 }); await sleep(400); };
const VC = (a, b) => ev(`(() => { try { return ${SC}.getVariables().get('${a}').getChild('${b}').getAsNumber(); } catch { return null } })()`);
const dem2 = n => ev(`${SC}.getObjects('${n}').length`);
const anim = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? o.getAnimationName() : null })()`);
const txt = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? [o.getString(), o.isVisible()] : null })()`);
const mon = (loai, huong) => ev(`(() => { const o = ${SC}.getObjects('OKhay').find(o => o.isVisible() && o.getY() > 120 && o.getY() < 400 && o.getVariables().get('LoaiKhay').getAsString() === '${loai}' && (${huong} < 0 || o.getVariables().get('Huong').getAsNumber() === ${huong})); return o ? [Math.round(o.getX() + 40), Math.round(o.getY() + 40)] : null })()`);
const choMon = async (loai, huong) => { for (let i = 0; i < 240; i++) { const p = await mon(loai, huong); if (p) return p; await sleep(250); } return null; };
const sao = n => GV(`Sao`).then(() => ev(`window.__g.getVariables().get('Sao').getChild('L${n}').getAsNumber()`));
const kt2 = async () => { await kiemtra(); await sleep(700); return [await V('KetQua'), await V('TrangThaiGame'), await thoai()].join(' | '); };
// đợt 33: thắng lần đầu màn 1 thì Đóm cầm sổ tay nhấp nháy (sotay_moi): bot chạm Đóm, Sổ tay mở ra thì quay lại màn; thắng lần đầu màn 5, 10, 15, 20 thì cảnh truyện (CotTruyen) hiện lên: bot bấm BỎ QUA (đoạn cuối game thì quay lại màn).
const tenScene = () => ev(`${SC}.getName()`);
const hetTruyen = () => ev(`(() => { const v = ${SC}.getVariables(); const p = window.__g.getVariables().get('PhanTruyen').getAsString(); return ${SC}.getAdhocListOfAllInstances().every(o => !o.getName().startsWith('Vd_')) })()`);   // đợt 35: hết truyện = không còn video
const thang = async () => { for (let i = 0; i < 30; i++) { const s = await tenScene();
  if (s === 'CotTruyen') { if (await hetTruyen()) await ev(`window.__g.getSceneStack().pop()`); else { const p = await tam('NutBoQua'); await click(p[0], p[1]); } await sleep(700); continue; }
  if (s === 'SoTay') { await ev(`window.__g.getSceneStack().pop()`); await sleep(600); continue; }
  const t = await V('TrangThaiGame'); if (t === 'sotay_moi') { const p = await tam('Dom'); await click(p[0], p[1]); await sleep(700); continue; }
  if (t === 'thang') { await sleep(400); if ((await tenScene()) === 'CotTruyen') continue; break; } await sleep(300); } return V('TrangThaiGame'); };

const tamG = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? [Math.round(o.getCenterXInScene()), Math.round(o.getCenterYInScene())] : null })()`);
const GN = n => ev(`(() => { try { return window.__g.getVariables().get('${n}').getAsNumber() } catch { return null } })()`);
const esc = async () => { await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 }); await sleep(400); };
const amNhac = () => ev(`(() => { try { const m = window.__g.getSoundManager().getMusicOnChannel(1); return m ? Math.round(m.getVolume() * 100) / 100 : null } catch (e) { return 'ERR ' + e } })()`);
const nutKeo = vai => ev(`(() => { const o = ${SC}.getObjects('CDNut').find(o => o.getVariables().get('Vai').getAsString() === '${vai}'); return o ? [Math.round(o.getX()), Math.round(o.getY()), o.getColor()] : null })()`);
const chuSo = vai => ev(`(() => { const o = ${SC}.getObjects('CDChu').find(o => o.getVariables().get('Vai').getAsString() === '${vai}'); return o ? o.getString() : null })()`);
const bang = async () => [await GN('CDMo'), await dem2('CDBang'), await dem2('CDNut'), await dem2('NutCDXong')].join('/');
const luu = () => ev(`(() => { const s = localStorage.getItem('GDJS_DienDom'); if (!s) return null; const j = JSON.parse(s); return [j.AmLuongNhac, j.AmLuongHieuUng].map(v => v && typeof v === 'object' ? (v.value ?? v.number ?? JSON.stringify(v)) : v) })()`);

// 1. Menu: nút CÀI ĐẶT, kéo hai thanh, lưu, XONG không bấm nhầm SỔ TAY
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(2500);
const nc = await tamG('NutCaiDat');
console.log('1. Menu nút CÀI ĐẶT ở', JSON.stringify(nc), '| âm lượng nhạc đang phát', await amNhac(), '| AmLuongNhac', await GN('AmLuongNhac'), 'AmLuongHieuUng', await GN('AmLuongHieuUng'));
await click(nc[0], nc[1]); await sleep(500);
console.log('   mở bảng (CDMo/CDBang/CDNut/XONG):', await bang(), '| số %:', await chuSo('so_nhac'), await chuSo('so_hieuung'), '| cảnh', await ev(`${SC}.getName()`));
await mv(5, 5); await sleep(300); await shot('menu_caidat');
let p = await nutKeo('nhac'); await keo([p[0], p[1]], [380, 300]);
console.log('   kéo nhạc về 0:', await GN('AmLuongNhac'), '| âm lượng đang phát', await amNhac(), '| nút', JSON.stringify(await nutKeo('nhac')), '| lưu', JSON.stringify(await luu()));
p = await nutKeo('hieuung'); await keo([p[0], p[1]], [600, 398]);
console.log('   kéo hiệu ứng tới giữa:', await GN('AmLuongHieuUng'), await chuSo('so_hieuung'), '| lưu', JSON.stringify(await luu()));
await click(708, 302); await sleep(300);
console.log('   bấm thẳng lên thanh nhạc ở 80%:', await GN('AmLuongNhac'), await chuSo('so_nhac'), '| âm lượng đang phát', await amNhac(), '| lưu', JSON.stringify(await luu()));
await mv(5, 5); await sleep(300); await shot('menu_caidat_sau_keo');
const xong = await tamG('NutCDXong'); await click(xong[0], xong[1]); await sleep(800);
console.log('   bấm XONG:', await bang(), '| vẫn ở', await ev(`${SC}.getName()`));
await ev(`window.__g.getVariables().get('AmLuongNhac').setNumber(35); window.__g.getVariables().get('AmLuongHieuUng').setNumber(100)`);
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(1500);
console.log('   vào lại Menu đọc từ bộ nhớ:', await GN('AmLuongNhac'), await GN('AmLuongHieuUng'), '| âm lượng đang phát', await amNhac());
await click(nc[0], nc[1]); await sleep(400); await esc();
console.log('   mở rồi bấm Esc:', await bang());

// 2. Trong màn: dừng game khi mở bảng, Esc / XONG trở lại
await vao('Level7', 7); await sleep(1000); await dahieu();
const cm = await tam('NutChonMan'), cd = await tamG('NutCaiDat');
console.log('2. L7 nút CÀI ĐẶT', JSON.stringify(cd), 'CHỌN MÀN', JSON.stringify(cm), '| nhạc màn', await amNhac());
const t0 = await V('ThoiGianChoi'); await click(cd[0], cd[1]); await sleep(300);
console.log('   mở: trạng thái', await V('TrangThaiGame'), '| bảng', await bang()); await sleep(2000);
console.log('   2 giây sau giờ chơi', t0, '->', await V('ThoiGianChoi'));
await mv(5, 5); await sleep(200); await shot('l7_caidat');
await esc(); await sleep(300);
console.log('   Esc: trạng thái', await V('TrangThaiGame'), '| bảng', await bang());
await click(cd[0], cd[1]); await sleep(400); const x2 = await tamG('NutCDXong'); await click(x2[0], x2[1]); await sleep(500);
console.log('   XONG: trạng thái', await V('TrangThaiGame'), '| bảng', await bang(), '| số vật trên bảng không đổi', await dem2('LinhKien'));

// 3. Lời báo lỗi cũ
await vao('Level2', 2); await sleep(800); await dahieu();
await keo(await okhay('day_thang'), o(3, 1)); await kiemtra(); await sleep(600);
console.log('3. L2 kiểm tra khi còn dây sai:', await V('KetQua'), '|', await thoai(), '| LoiVuaBao', JSON.stringify(await V('LoiVuaBao')));
await phai(o(4, 1)); await sleep(300);
console.log('   xoay một dây:', await thoai());
await phai(o(4, 2)); await kiemtra(); await sleep(600);
console.log('   sửa xong rồi kiểm tra:', await V('KetQua'), '|', await thoai()); await thang();

// 4. Hướng đồ lấy từ khay
const layRa = async q => { await mv(q[0], q[1]); await sleep(60); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: q[0], y: q[1], button: 'left', buttons: 1, clickCount: 1 }); await sleep(100);
  for (let i = 1; i <= 4; i++) { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[0] - 15 * i, y: q[1], button: 'left', buttons: 1 }); await sleep(40); } await sleep(150);
  const r = await ev(`(() => { const o = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('DangBiKeo').getAsNumber() === 1); return o ? [o.getVariables().get('Loai').getAsString(), o.getVariables().get('Huong').getAsNumber(), o.getVariables().get('LaKiHieu').getAsNumber(), o.getAnimationName()].join(' ') : null })()`);
  await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[0], y: q[1], button: 'left', buttons: 1 }); await sleep(60);
  await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: q[0], y: q[1], button: 'left', buttons: 0, clickCount: 1 }); await sleep(400); return r; };
const KHONG = ['day_thang', 'day_goc', 'kim'];
for (const n of [2, 4, 6, 7, 9, 11, 12, 13, 14, 16, 17, 18, 19, 20]) {
  await vao('Level' + n, n); await sleep(2500); await dahieu(); await mv(5, 5); await sleep(200);
  const ds = await ev(`(() => ${SC}.getObjects('OKhay').filter(o => o.isVisible()).map(o => [o.getVariables().get('LoaiKhay').getAsString(), o.getAnimationName(), Math.round(o.getAngle()), Math.round(o.getX() + 40), Math.round(o.getY() + 40)]))()`);
  const kq = [];
  for (const [loai, an, goc, x, y] of ds) { if (KHONG.includes(loai)) continue; await dahieu();
    if (!(await VC('SoLuongKhay', loai))) { kq.push(`${loai} (khay ${an}, hết món)`); continue; }
    kq.push(`${loai} (khay ${an}${goc ? ' ' + goc + '°' : ''}) -> ${await layRa([x, y])}`); }
  if (kq.length) console.log(`4. L${n}: ` + kq.join(' | '));
  if ([12, 16].includes(n)) { const q = ds.find(d => !KHONG.includes(d[0])); if (q) { await mv(q[3], q[4]); await cmd('Input.dispatchMouseEvent', { type: 'mousePressed', x: q[3], y: q[4], button: 'left', buttons: 1, clickCount: 1 }); await sleep(100); for (let i = 1; i <= 6; i++) { await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[3] - 60 * i, y: q[4], button: 'left', buttons: 1 }); await sleep(40); } await sleep(200); await shot(`L${n}_keo_${q[0]}`); await cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[3], y: q[4], button: 'left', buttons: 1 }); await sleep(60); await cmd('Input.dispatchMouseEvent', { type: 'mouseReleased', x: q[3], y: q[4], button: 'left', buttons: 0, clickCount: 1 }); await sleep(400); } }
}

// 5. Băng chuyền xáo trộn
const thuTu = () => ev(`(() => { const a = ${SC}.getObjects('OKhay').map(o => [o.getVariables().get('ViTri').getAsNumber(), o.getVariables().get('LoaiKhay').getAsString().replace('day_', '').slice(0, 5) + (o.getVariables().get('Huong').getAsNumber() || '')]); a.sort((x, y) => x[0] - y[0]); return a.map(x => x[1]).join(',') + ' | chỗ ' + a.map(x => x[0]).join(',') })()`);
for (const n of [5, 10, 10, 15, 15]) { await vao('Level' + n, n); await sleep(1200); await dahieu(); console.log(`5. L${n} thứ tự trên băng:`, await thuTu()); }
await vao('Level15', 15); await sleep(2500); await dahieu(); await mv(5, 5); await sleep(300); await shot('L15_bang');
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
