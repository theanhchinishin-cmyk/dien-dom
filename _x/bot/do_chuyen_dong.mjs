// Đợt 32: ghi chuyển động giao diện từng khung hình (khung phải, khay, bóng thoại, bảng thắng, 3 sao, logo và nút Menu) để so trước / sau khi đổi công thức sang Tween.
// node _x/bot/do_chuyen_dong.mjs <build> <thư mục ra>   (ghi chuyen_dong.json)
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
await ev(`(() => { window.__mau = []; window.__ghi = null; const p = gdjs.RuntimeScene.prototype; if (!p.__hook2) { const o = p.renderAndStep; p.renderAndStep = function(...a) { const r = o.apply(this, a); if (window.__ghi) { try { const x = window.__ghi(this); if (x) window.__mau.push(x); } catch (e) { window.__mau.push(String(e)); } } return r; }; p.__hook2 = 1; } return 1; })()`);
const BIEN = `const tm = s.getTimeManager(), v = s.getVariables(), t = n => tm.hasTimer(n) ? tm.getTimer(n).getTime() / 1000 : -1, tfs = tm.getTimeFromStart() / 1000;`;
const ghi = async (ten, ham, ms, lam) => { await ev(`(() => { window.__mau = []; window.__ghi = s => { if (s.getName() !== '${ten}') return null; ${BIEN} return ${ham}; }; return 1 })()`); await lam(); await sleep(ms); const m = await ev('window.__mau'); await ev('window.__ghi = null'); return m; };
const kq = {};
kq.man = await ghi('Level2', `{ t: t('vao'), khung: v.get('DoLechKhungPhai').getAsNumber(), khay: v.get('DoLechKhay').getAsNumber(), thoai: v.get('DoLechThoai').getAsNumber(), tt: t('thoai') }`, 2500,
  () => ev(`(() => { const g = window.__g.getVariables(); g.get('CheDoTest').setNumber(0); g.get('LevelHienTai').setNumber(2); window.__g.getSceneStack().replace('Level2', true); return 1 })()`));
await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(700);
kq.thang = await ghi('Level2', `v.get('TrangThaiGame').getAsString() !== 'thang' ? null : { t: t('bang'), bang: v.get('DoLechBangThang').getAsNumber(), sao: s.getObjects('SaoThang').sort((a, b) => a.getX() - b.getX()).map(o => +(o.getScaleX() / (1 + 0.05 * Math.sin(tfs * 3 + o.getVariables().get('ThuTu').getAsNumber()))).toFixed(4)) }`, 2500,
  async () => { const p = await tam('NutKiemTra'); await click(p[0], p[1]); });
kq.menu = await ghi('Menu', `{ t: t('vao'), logo: +(s.getObjects('Logo')[0].getY() - 8 * Math.sin(tfs * 1.4)).toFixed(2), play: s.getObjects('NutPlay')[0].getY(), sotay: s.getObjects('NutSoTay')[0].getY(), mo: s.getObjects('Logo')[0].getOpacity() }`, 2500,
  () => ev(`(() => { window.__g.getSceneStack().replace('Menu', true); return 1 })()`));
fs.writeFileSync(path.join(OUT, 'chuyen_dong.json'), JSON.stringify(kq));
console.log('so mẫu', kq.man.length, kq.thang.length, kq.menu.length, '| mẫu đầu', JSON.stringify([kq.man[0], kq.thang[0], kq.menu[0]]));
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
