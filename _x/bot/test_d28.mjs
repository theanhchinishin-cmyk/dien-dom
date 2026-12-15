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
const ghi = () => ev(`(() => { const g = window.__g; window.__log = []; window.__t0 = 0; const p = gdjs.RuntimeScene.prototype; if (!p.__hook2) { const o = p.renderAndStep; p.renderAndStep = function (...a) { const r = o.apply(this, a); if (window.__log && window.__log.length < 400) { const s = this; const tt = s.getVariables().get('TrangThaiGame').getAsString(); if (tt === 'thang' || (window.__t0 && tt === 'xemthe')) { if (!window.__t0) window.__t0 = performance.now(); const f = { t: Math.round(performance.now() - window.__t0), tt }; for (const n of ['NenToi', 'BangThang', 'TxtThang', 'TxtSoTay', 'IconDoMoi', 'TxtDoMoi', 'NutManTiep', 'NutChonManBang', 'NutChoiLai', 'TheKiHieu']) { const o = s.getObjects(n)[0]; if (o) f[n] = [Math.round(o.getOpacity ? o.getOpacity() : 255), Math.round(o.getY())]; } f.sao = s.getObjects('SaoThang').map(o => +o.getScale().toFixed(2)); window.__log.push(f); } } return r; }; p.__hook2 = 1; } return 1 })()`);
const doc = () => ev(`window.__log`);
const bangGhi = (L, cot) => { const chon = [0, 60, 120, 180, 250, 320, 400, 500, 600, 700, 850, 1000, 1200, 1500]; const out = []; for (const c of chon) { const f = L.find(x => x.t >= c); if (f && !out.includes(f)) out.push(f); }
  console.log('   ms   | ' + cot.join(' | ')); for (const f of out) console.log('  ', String(f.t).padStart(5), '|', cot.map(n => n === 'sao' ? (f.sao || []).join('/') : f[n] ? f[n].join('@') : '-').join(' | '), f.tt !== 'thang' ? '[' + f.tt + ']' : ''); };
const anhLien = async (ten, ms, n) => { for (let i = 0; i < n; i++) { const r = await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 70 }); fs.writeFileSync(path.join(OUT, `${ten}_${String(i).padStart(2, '0')}.jpg`), Buffer.from(r.data, 'base64')); if (ms) await sleep(ms); } };
const COT = ['NenToi', 'BangThang', 'TxtThang', 'TxtSoTay', 'IconDoMoi', 'TxtDoMoi', 'NutManTiep', 'NutChoiLai', 'sao'];

const hop = n => ev(`${SC}.getObjects('${n}').filter(o => o.isVisible()).map(o => [Math.round(o.getX()), Math.round(o.getY()), Math.round(o.getWidth()), Math.round(o.getHeight()), o.getString ? o.getString() : o.getAnimationName()])`);
const test1 = () => ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`);
const datHuong = (c, h, hg) => ev(`(() => { const o = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('Cot').getAsNumber() === ${c} && o.getVariables().get('Hang').getAsNumber() === ${h}); o.getVariables().get('Huong').setNumber(${hg}); o.getVariables().get('CanCapNhat').setNumber(1); return [o.getVariables().get('Loai').getAsString(), o.getVariables().get('CoDinh').getAsNumber()] })()`);
const kq3 = async () => { await kiemtra(); await sleep(400); return [await V('KetQua'), await thoai(), 'ô nháy ' + await V('OLoiCot') + ',' + await V('OLoiHang')].join(' | '); };
// 1. màn 1
await vao('Level1', 1); console.log('1. L1 tiêu đề khay:', (await hop('TxtTieuDeKhay'))[0][4], '|', await thoai()); await mv(5, 5); await shot('p28_l1');
await keo(await okhay('day_thang'), o(3, 2)); console.log('   thả vào giữa:', JSON.stringify(await vat(3, 2))); await keo(o(3, 2), [1000, 300]); console.log('   kéo về khay:', await thoai()); await keo(o(3, 2), o(3, 1)); console.log('   kéo sang ô đúng:', JSON.stringify(await vat(3, 1)), '|', (await kq3()).split(' | ')[0], await thang());
await sleep(1500); await mv(5, 5); await shot('p28_sao_3'); console.log('   lý do:', JSON.stringify((await hop('TxtLyDo')).map(x => x[4])), 'sao', JSON.stringify((await hop('SaoThang')).map(x => x[4])));
// 2. bốn kiểu sao
for (const [cham, gy] of [[1, 0], [0, 1], [1, 1]]) { await vao('Level5', 5); await sleep(700); await test1(); await key('F2'); await sleep(300); if (cham) await ev(`${SC}.getVariables().get('ThoiGianChoi').setNumber(95)`); if (gy) await ev(`${SC}.getVariables().get('SoGoiYDaDung').setNumber(1)`); await kiemtra(); await thang(); await sleep(1700); await mv(5, 5); console.log('2. chậm', cham, 'gợi ý', gy, '->', JSON.stringify((await hop('TxtLyDo')).map(x => x[4])), JSON.stringify((await hop('SaoThang')).sort((a, b) => a[0] - b[0]).map(x => x[4])), '| SoSao', await V('SoSao')); await shot('p28_sao_' + cham + gy); await ev(`window.__g.getVariables().get('GoiYTichLuy').setNumber(0)`); }
// 3. khay màn 2, băng chuyền, gợi ý 2 bước
await vao('Level2', 2); await sleep(400); console.log('3. L2 ô khay:', JSON.stringify((await hop('TxtKhay')).map(x => x[4])), '|', (await hop('TxtTieuDeKhay'))[0][4]);
const ng = await tam('NutGoiY'); await click(ng[0], ng[1]); await sleep(250); console.log('   bấm 1:', await thoai(), '| đã dùng', await V('SoGoiYDaDung'), 'bóng', await dem2('BongGoiY')); await sleep(8600); await click(ng[0], ng[1]); await sleep(250); console.log('   chờ 9 giây bấm lại:', await thoai(), '| đã dùng', await V('SoGoiYDaDung')); await click(ng[0], ng[1]); await sleep(250); console.log('   bấm tiếp:', await thoai(), '| đã dùng', await V('SoGoiYDaDung'), 'bóng', await dem2('BongGoiY')); await click(ng[0], ng[1]); await sleep(250); console.log('   bấm nữa:', await thoai());
// 4. dòng điện ngược
for (const [n, c, h, hg, ten] of [[7, 3, 2, 1, 'pin tự lắp, LED cố định'], [8, 4, 2, 3, 'pin đặt sẵn ngược'], [11, 2, 1, 3, 'pin tự lắp ngược'], [13, 3, 0, 3, 'pin tự lắp ngược'], [19, 6, 1, 1, 'LED tự lắp ngược'], [15, 3, 0, 1, 'pin đặt sẵn ngược']]) { await vao('Level' + n, n); await sleep(700); await dahieu(); await test1(); await key('F2'); await sleep(3200); await dahieu(); const m = await datHuong(c, h, hg); await sleep(300); console.log('4. L' + n, ten, JSON.stringify(m), '->', await kq3()); if (n === 8) await shot('p28_l8_nguoc'); }
// 5. vùng sơ đồ
for (const n of [12, 14]) { await vao('Level' + n, n); await sleep(3500); await dahieu(); await sleep(300); const tr = await V('SoLuongKhay') ; await keo(await okhay('day_goc'), o(6, 1)); console.log('5. L' + n, 'thả vào vùng sơ đồ:', JSON.stringify(await vat(6, 1)), '|', await thoai(), '| còn', await VC('SoLuongKhay', 'day_goc')); await keo(await okhay('day_goc'), o(6, 4)); console.log('   thả dưới sơ đồ:', JSON.stringify(await vat(6, 4))); await mv(5, 5); await shot('p28_l' + n); }
// 6. bản đồ
await tien(9, [1, 3, 2, 3, 1, 3, 2, 3, 3]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(1800); await mv(5, 5); await shot('p28_bando'); const nh = await ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === 12); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] })()`); await click(nh[0], nh[1]); await sleep(300); console.log('6. bấm nhà 12:', (await txt('TxtTieuDe'))[0], await ev(`${SC}.getName()`)); await shot('p28_bando_khoa'); await sleep(2200); console.log('   sau 2 giây:', (await txt('TxtTieuDe'))[0]);
const n2 = await ev(`(() => { const o = ${SC}.getObjects('NutTrang').find(o => o.getVariables().get('Huong').getAsNumber() === 1); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] })()`); await click(n2[0], n2[1]); await sleep(900); await mv(5, 5); console.log('   trang 2, Đóm hiện:', await ev(`${SC}.getObjects('DomBay')[0].isVisible()`)); await shot('p28_bando2');
for (const n of [5, 9, 18]) { await vao('Level' + n, n); await sleep(n === 5 ? 2500 : 900); await dahieu(); await mv(5, 5); await sleep(200); await shot('p28_l' + n); console.log('L' + n, 'khay:', (await hop('TxtTieuDeKhay'))[0][4]); }
console.log('ERRORS', JSON.stringify(errors.slice(0, 3))); ch.kill(); srv.close(); process.exit(0);
