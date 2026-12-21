// Đợt 35b: kiểm tra 17 câu lời thoại đã sửa hiện đúng trong game. node _x/bot/test_d35b.mjs <build> <thư mục ảnh>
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
const dem2 = n => ev(`${SC}.getObjects('${n}').length`);
const ok = (ten, dk, them = '') => { console.log((dk ? 'ĐẠT  ' : 'SAI  ') + ten + (them !== '' ? '  | ' + them : '')); if (!dk) soSai++; }; let soSai = 0;
const tenScene = () => ev(`${SC}.getName()`);
const GN = n => ev(`window.__g.getVariables().get('${n}').getAsNumber()`);
const GSt = n => ev(`window.__g.getVariables().get('${n}').getAsString()`);
const SaoL = n => ev(`window.__g.getVariables().get('Sao').getChild('L${n}').getAsNumber()`);
const luu = () => ev(`Object.keys(localStorage).map(k => k + '=' + localStorage.getItem(k)).join(' ; ')`);
const txt = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? o.getString() : null })()`);
const hien = n => ev(`${SC}.getObjects('${n}').filter(o => o.isVisible()).length`);
const choScene = async (ten, ms = 6000) => { for (let i = 0; i < ms / 200; i++) { if ((await tenScene()) === ten) return true; await sleep(200); } return false; };
const giai = async () => { await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(400); await kiemtra(); };
const bamHetTruyen = async () => { for (let i = 0; i < 10 && (await tenScene()) === 'CotTruyen'; i++) { const q = await tam('NutBoQua'); if (q) await click(q[0], q[1]); await sleep(500); } };   // đợt 35: truyện là video, bấm BỎ QUA
const nha = n => ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === ${n}); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] })()`);
const GS = (n, v) => ev(`(() => { const x = window.__g.getVariables().get('${n}'); typeof ${JSON.stringify(v)} === 'string' ? x.setString(${JSON.stringify(v)}) : x.setNumber(${JSON.stringify(v)}); return 1 })()`);
const datLuu = obj => ev(`(() => { const o = {}; for (const [k, v] of Object.entries(${JSON.stringify(obj)})) o[k] = { value: v }; localStorage.setItem('GDJS_DienDom', JSON.stringify(o)); return 1 })()`);
const docLuu = k => ev(`(() => { const o = JSON.parse(localStorage.getItem('GDJS_DienDom') || '{}'); return o['${k}'] ? o['${k}'].value : null })()`);
const hop = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? [o.getX(), o.getY(), o.getWidth(), o.getHeight()].map(v => Math.round(v)) : null })()`);
const G = p => ev(`(() => { let v = window.__g.getVariables(); for (const k of ${JSON.stringify(p)}) v = v.getChild ? v.getChild(k) : v.get(k); return v.getAsString(); })()`);
const GG = p => ev(`(() => { let v = window.__g.getVariables().get('${p[0]}'); for (const k of ${JSON.stringify(p.slice(1))}) v = v.getChild(k); return v.getAsString(); })()`);
console.log('== 1. Dữ liệu trong biến toàn cục');
for (const [p, c] of [[['DuLieuLevel','L14','QuaMan'], 'Mũi tam giác chỉ chiều dòng điện!'], [['DuLieuLevel','L6','QuaMan'], 'Bật công tắc là mạch kín rồi!'],
  [['DuLieuLevel','L11','MoDau'], 'Thợ điện vẽ pin bằng kí hiệu, thả thử!'], [['DuLieuLevel','L18','MoDau'], 'Nhiều điốt, xem kĩ chiều dòng điện!'],
  [['DuLieuLevel','L10','SoTayNoiDung'], 'Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −'],]) {   // đợt 36: câu bảng thắng = câu Sổ tay; đợt 38: bỏ DungCu.GoiYXoay (gợi ý mới không dùng)
  const v = (await GG(p)).replace(/\s/g, ' '); ok(p.join('.'), v === c, v); }   // đợt 36: chữ có dấu cách không ngắt dòng
const st = (await ev(`JSON.stringify(window.__g.getVariables().get('SoTayTrang').toJSObject())`)).replace(/\s/g, ' ');
ok('Sổ tay điốt có câu mới', st.includes('Điốt phải xoay xuôi theo chiều dòng điện, từ cực + về cực −') && !st.includes('xoay theo chiều đó'));

console.log('== 2. Hiện trong game');
await vao('Level11', 11); await dahieu(); await sleep(800);
let t = await thoai(); ok('Vào màn 11 nói "kí hiệu"', t.includes('kí hiệu'), t); await shot('1_vao_man11');
await vao('Level1', 1); await dahieu(); await sleep(600); await kiemtra(); await sleep(500);
t = await thoai(); ok('Màn 1 chưa lắp gì, bấm KIỂM TRA: câu bảng trống mới', t === 'Cậu chưa lắp món nào, kéo đồ từ khay lên bảng trước nhé', t); await shot('2a_bang_trong');
await keo(await okhay('day_thang'), o(3, 2)); await kiemtra(); await sleep(500);   // đợt 37: ô (5,1) giờ là ô cấm ngoài khung, thả vào ô giữa khung (3,2)
t = await thoai(); ok('Màn 1 lắp dây sai chỗ: câu mạch hở mới', t === 'Mạch còn hở ở ô viền đỏ, cậu nối dây cho khớp nhé', t); await shot('2b_mach_ho');
for (const [lv, c] of [[14, 'Mũi tam giác chỉ chiều dòng điện!'], [6, 'Bật công tắc là mạch kín rồi!']]) {
  await vao('Level' + lv, lv); await dahieu(); await sleep(600); await giai(); await sleep(1200);
  const tt = await thoai(); ok(`Qua màn ${lv} nói câu mới`, tt.includes(c), tt); await shot('3_qua_man' + lv);
}
console.log('lỗi console:', JSON.stringify(errors));
ok('Không có lỗi JavaScript', errors.filter(e => !/creating the session/.test(e)).length === 0, errors.slice(0, 3).join(' | '));
console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
ch.kill(); srv.close(); process.exit(0);
