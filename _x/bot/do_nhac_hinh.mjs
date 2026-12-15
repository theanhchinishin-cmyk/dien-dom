// Đợt 29: nhạc nền theo scene (menu / màn thường / băng chuyền, nhạc chạy tiếp khi cùng bản), ô không chỉnh sửa dưới mảnh cố định, hình đèn và ô cấm mới.
// node do_nhac_hinh.mjs <thư mục build> <thư mục ảnh>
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
const nhac = () => ev(`(() => { const m = window.__g.getSoundManager().getMusicOnChannel(1); if (m && !m.__dau) m.__dau = Math.random().toString(36).slice(2, 7); return [window.__g.getVariables().get('NhacNen').getAsString(), m ? m._audioResourceName.replace('assets/amthanh/', '') : null, m ? m.__dau : null] })()`);
const anh = o => `(o._animator && o._animator.getCurrentFrame() ? o._animator.getCurrentFrame().image.replace('assets/', '') : '?')`;
const nen = () => ev(`(() => { const s = ${SC}; const lk = s.getObjects('LinhKien'); const can = lk.filter(o => { const v = o.getVariables(); return v.get('CoDinh').getAsNumber() === 1 && v.get('Loai').getAsString() !== 'o_khoa' && v.get('Cot').getAsNumber() >= 0 && v.get('DangBiKeo').getAsNumber() === 0 }).map(o => o.getVariables().get('Cot').getAsNumber() + ',' + o.getVariables().get('Hang').getAsNumber()).sort();
  const co = s.getObjects('NenOVat').map(o => Math.round((o.getX() - 40) / 96) + ',' + Math.round((o.getY() - 60) / 96) + (o.getAnimationName() === 'codinh' ? '' : '!' + o.getAnimationName())).sort();
  const den = lk.filter(o => o.getVariables().get('Loai').getAsString() === 'den').map(o => o.getAnimationName() + '=' + ${anh('o')});
  const cam = lk.filter(o => o.getVariables().get('Loai').getAsString() === 'o_khoa').map(o => ${anh('o')}); const kh = s.getObjects('OKhay').filter(o => o.getAnimationName() === 'den').map(o => ${anh('o')});
  return { dung: JSON.stringify(can) === JSON.stringify(co), can: can.length, co: co.length, den, cam: [...new Set(cam)], kh } })()`);
const loi = [];
await sleep(1500);
let a = await nhac(); console.log('Menu', JSON.stringify(a)); if (a[0] !== 'menu' || a[1] !== 'nhac_menu.mp3') loi.push('Menu ' + a);
const dauMenu = a[2];
for (const [ten, lv, mong] of [['ChonLevel', 1, 'menu'], ['SoTay', 1, 'menu'], ['Level1', 1, 'man'], ['Level2', 2, 'man'], ['Level5', 5, 'bang_chuyen'], ['Level6', 6, 'man'], ['Level10', 10, 'bang_chuyen'], ['Level11', 11, 'man'], ['Level15', 15, 'bang_chuyen'], ['Level20', 20, 'man'], ['ChonLevel', 1, 'menu']]) {
  await vao(ten, lv); a = await nhac(); const file = { menu: 'nhac_menu.mp3', man: 'nhac_man.mp3', bang_chuyen: 'nhac_bang_chuyen.mp3' }[mong];
  console.log(ten, JSON.stringify(a)); if (a[0] !== mong || a[1] !== file) loi.push(ten + ' nhạc ' + a);
}
// nhạc chạy tiếp (cùng một bản, không phát lại từ đầu) khi đi giữa hai scene cùng bản
await vao('Menu', 1); const m1 = (await nhac())[2]; await vao('ChonLevel', 1); const m2 = (await nhac())[2]; await vao('SoTay', 1); const m3 = (await nhac())[2];
await vao('Level6', 6); const l1 = (await nhac())[2]; await vao('Level7', 7); const l2 = (await nhac())[2]; await vao('Level8', 8); const l3 = (await nhac())[2];
console.log('chạy tiếp menu', m1 === m2 && m2 === m3, '| màn thường', l1 === l2 && l2 === l3, '| đổi khi sang màn', m3 !== l1);
if (!(m1 === m2 && m2 === m3 && l1 === l2 && l2 === l3 && m3 !== l1)) loi.push('chạy tiếp');
for (let lv = 1; lv <= 20; lv++) {
  await vao('Level' + lv, lv); await sleep(400); const r = await nen();
  console.log('L' + lv, JSON.stringify(r)); if (!r.dung) loi.push('L' + lv + ' nền ô');
  if (r.den.some(x => !x.includes('nhom_1312/den_'))) loi.push('L' + lv + ' đèn ' + r.den); if (r.cam.some(x => x !== 'nhom_1312/o_cam.png')) loi.push('L' + lv + ' ô cấm ' + r.cam);
  if ([1, 4, 5, 6, 8, 16, 20].includes(lv)) { await dahieu(); await sleep(500); await shot('L' + lv); }
}
await vao('SoTay', 1); await sleep(800); await shot('SoTay');
console.log('LỖI', JSON.stringify(loi)); console.log('ERRORS', JSON.stringify(errors));
ch.kill(); srv.close(); process.exit(0);
