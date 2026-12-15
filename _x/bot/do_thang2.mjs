// Đợt 19: bộ 15 màn theo Excel nhóm (18/11): 15 màn giải được, hướng dẫn 3x3 chơi thật, màn 1 tự xoay, màn 12 sai sơ đồ, sơ đồ màn 13/14, bảng thắng + nút Sổ tay, Sổ tay chỉ hiện đồ đã nhận, gợi ý 1 câu.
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
const thang = async () => { for (let i = 0; i < 12 && (await V('TrangThaiGame')) !== 'thang'; i++) await sleep(300); return V('TrangThaiGame'); };


// ghi trạng thái từng khung hình từ lúc bảng thắng được tạo
const ghi = () => ev(`(() => { const g = window.__g; window.__log = []; window.__t0 = 0; const p = gdjs.RuntimeScene.prototype; if (!p.__hook2) { const o = p.renderAndStep; p.renderAndStep = function (...a) { const r = o.apply(this, a); if (window.__log && window.__log.length < 400) { const s = this; const tt = s.getVariables().get('TrangThaiGame').getAsString(); if (tt === 'thang' || (window.__t0 && tt === 'xemthe')) { if (!window.__t0) window.__t0 = performance.now(); const f = { t: Math.round(performance.now() - window.__t0), tt }; for (const n of ['NenToi', 'BangThang', 'TxtThang', 'TxtSoTay', 'IconDoMoi', 'TxtDoMoi', 'TxtLyDo', 'NutManTiep', 'NutChonManBang', 'NutChoiLai', 'TheKiHieu']) { const o = s.getObjects(n)[0]; if (o) f[n] = [Math.round(o.getOpacity ? o.getOpacity() : 255), Math.round(o.getY())]; } f.sao = s.getObjects('SaoThang').map(o => +o.getScale().toFixed(2)); window.__log.push(f); } } return r; }; p.__hook2 = 1; } return 1 })()`);
const doc = () => ev(`window.__log`);
const bangGhi = (L, cot) => { const chon = [0, 60, 120, 180, 250, 320, 400, 500, 600, 700, 850, 1000, 1200, 1500]; const out = []; for (const c of chon) { const f = L.find(x => x.t >= c); if (f && !out.includes(f)) out.push(f); }
  console.log('   ms   | ' + cot.join(' | ')); for (const f of out) console.log('  ', String(f.t).padStart(5), '|', cot.map(n => n === 'sao' ? (f.sao || []).join('/') : f[n] ? f[n].join('@') : '-').join(' | '), f.tt !== 'thang' ? '[' + f.tt + ']' : ''); };
const anhLien = async (ten, ms, n) => { for (let i = 0; i < n; i++) { const r = await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 70 }); fs.writeFileSync(path.join(OUT, `${ten}_${String(i).padStart(2, '0')}.jpg`), Buffer.from(r.data, 'base64')); if (ms) await sleep(ms); } };
const COT = ['NenToi', 'BangThang', 'TxtThang', 'TxtSoTay', 'IconDoMoi', 'TxtDoMoi', 'TxtLyDo', 'NutManTiep', 'NutChoiLai', 'sao'];

await ghi();
await ev(`(() => { window.__k = []; const p = gdjs.RuntimeScene.prototype, o = p.renderAndStep; p.renderAndStep = function (...a) { const r = o.apply(this, a); if (window.__kOn && window.__k.length < 200) { const s = this, g = n => s.getObjects(n) || []; const den = g('LinhKien').filter(x => ['den', 'led'].includes(x.getVariables().get('Loai').getAsString())).map(x => x.getColor())[0]; window.__k.push([Math.round(performance.now() - window.__kOn), s.getVariables().get('KetQua').getAsString(), den, g('QuangSang').length, g('DuoiDom')[0] ? Math.round(g('DuoiDom')[0].getOpacity()) : '-', g('TxtThoai')[0] ? g('TxtThoai')[0].getString().slice(0, 14) : '', s.getVariables().get('TrangThaiGame').getAsString()]); } return r; }; return 1 })()`);
for (const n of [2, 5, 6, 8, 20]) { await vao('Level' + n, n); await sleep(1200); await dahieu(); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(500); await ev(`window.__log = []; window.__t0 = 0; window.__k = []; window.__kOn = performance.now(); 1`);
  const p = await tam('NutKiemTra'); await click(p[0], p[1]); await sleep(3500); const L = await doc(); console.log('== Thắng màn', n);
  if (n === 2) { const K = await ev('window.__k'); let tr = ''; for (const k of K) { const s = JSON.stringify(k.slice(1)); if (s !== tr && !(tr && k[4] > 0 && JSON.stringify([...k.slice(1, 4), ...k.slice(5)]) === tr)) console.log('   KIỂM TRA', k.join(' | ')); tr = JSON.stringify([...k.slice(1, 4), ...k.slice(5)]); } }
  if (n === 2 || n === 5) bangGhi(L, COT);
  // lệch nhau: độ mờ khác nhau giữa các phần của bảng ở cùng khung hình
  let lechMo = 0, lechY = 0; const y0 = { BangThang: 160, TxtThang: 174, TxtSoTay: 314, IconDoMoi: 392, TxtDoMoi: 410, TxtLyDo: 288, NutManTiep: 448 };
  for (const f of L || []) { const ks = Object.keys(y0).filter(k => f[k]); const mo = ks.map(k => f[k][0]), y = ks.filter(k => k !== 'NutManTiep').map(k => f[k][1] - y0[k]); lechMo = Math.max(lechMo, Math.max(...mo) - Math.min(...mo)); lechY = Math.max(lechY, Math.max(...y) - Math.min(...y)); }
  console.log('   lệch lớn nhất giữa các phần: độ mờ', lechMo, '/255 | vị trí', lechY, 'px'); await mv(5, 5); await sleep(200); await shot('t27_' + n); }
// ảnh liên tiếp lúc bảng hiện
await vao('Level5', 5); await sleep(1000); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(400); const p = await tam('NutKiemTra'); await click(p[0], p[1]); for (let i = 0; i < 100 && (await V('TrangThaiGame')) !== 'thang'; i++) await sleep(5); await anhLien('lien', 0, 10);
console.log('ERRORS', JSON.stringify(errors.slice(0, 3))); ch.kill(); srv.close(); process.exit(0);
