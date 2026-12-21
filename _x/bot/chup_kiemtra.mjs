// Đợt 31: bot chụp kết quả kiểm tra mạch (đề, gợi ý, xoay / gỡ từng món, lời giải) của 20 màn để so trước và sau khi sửa code.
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

// Chụp kết quả kiểm tra mạch để so trước / sau khi dọn code (đợt 31).
// node _x/bot/chup_kiemtra.mjs <build> <thư mục ra> [màn từ] [màn đến]
// Mỗi màn: đề -> KIỂM TRA; gợi ý; lắp lời giải (F2) rồi lần lượt xoay 1 lần / gỡ bằng kìm từng món người chơi lắp -> KIỂM TRA; cuối cùng lời giải -> thắng.
const ghi = []; const TU = +(process.argv[4] || 1), DEN = +(process.argv[5] || 20);
const choXong = async () => { for (let i = 0; i < 40; i++) { if ((await V('DangKiemTra')) === '0' && (await V('HienKetQua')) !== '1' && (await V('KetQua')) !== '') return; await sleep(100); } };
const kq = async () => { const p = await tam('NutKiemTra'); await click(p[0], p[1]); await choXong(); await sleep(250);
  return { kq: await V('KetQua'), oloi: [+(await V('OLoiCot')), +(await V('OLoiHang'))], thoai: await thoai(), tt: await V('TrangThaiGame') }; };
// MODE=goiy: thay vì bấm KIỂM TRA sau mỗi lần xoay / gỡ thì xoá lượt gợi ý đã dùng rồi bấm Gợi ý 2 lần, ghi ô và câu gợi ý.
const GOIY = process.env.MODE === 'goiy';
const goiy = async () => { await ev(`(() => { const s = ${SC}.getVariables(); s.get('SoGoiYDaDung').setNumber(0); s.get('ChoGoiY').setNumber(0); window.__g.getVariables().get('GoiYTichLuy').setNumber(0); return 1 })()`);
  const g = await tam('NutGoiY'); await click(g[0], g[1]); await sleep(200); await click(g[0], g[1]); await sleep(300);
  const r = { o: [+(await V('GoiYCot')), +(await V('GoiYHang'))], thoai: await thoai(), bong: await anim('BongGoiY') };
  await ev(`(() => { for (const n of ['BongGoiY', 'VienGoiY']) for (const o of ${SC}.getObjects(n)) o.deleteFromScene(${SC}); return 1 })()`); return r; };
const giai = async () => { await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(300); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(0)`); };
const nguoiLap = () => ev(`${SC}.getObjects('LinhKien').filter(o => o.getVariables().get('CoDinh').getAsNumber() === 0).map(o => [o.getVariables().get('Cot').getAsNumber(), o.getVariables().get('Hang').getAsNumber(), o.getVariables().get('Loai').getAsString(), o.getVariables().get('Huong').getAsNumber()])`);
for (let n = TU; n <= DEN; n++) {
  await vao('Level' + n, n); await sleep(1500); await dahieu(); await mv(5, 5); await sleep(200);
  ghi.push({ lv: n, op: 'de', ...(await kq()) }); await dahieu();
  const g = await tam('NutGoiY'); await click(g[0], g[1]); await sleep(300); await click(g[0], g[1]); await sleep(400);
  ghi.push({ lv: n, op: 'goiy', o: [+(await V('GoiYCot')), +(await V('GoiYHang'))], thoai: await thoai(), bong: await anim('BongGoiY') }); await sleep(2300);
  await giai(); const ds = await nguoiLap(); const kxoay = (await V('KhongXoay')) !== ''; const kim = (await V('CoKim')) === '1';
  for (const [c, h, l, hg] of ds) {
    if (!kxoay) { await phai(o(c, h)); const v = await vat(c, h);
      if (v && v[1] !== hg) ghi.push({ lv: n, op: `xoay ${c},${h} ${l}`, ...(await (GOIY ? goiy() : kq())) }); await giai(); }
    if (kim) { await keo(await tam('NutKim'), o(c, h)); if (!(await vat(c, h))) ghi.push({ lv: n, op: `go ${c},${h} ${l}`, ...(await (GOIY ? goiy() : kq())) }); await giai(); }
    if ((await V('TrangThaiGame')) !== 'choi') { ghi.push({ lv: n, op: 'LOI_TRANG_THAI', tt: await V('TrangThaiGame') }); break; }
  }
  await giai(); const r = await kq(); await sleep(1500); ghi.push({ lv: n, op: 'giai', kq: r.kq, tt: await V('TrangThaiGame') });
  console.log(`L${n}: ${ghi.filter(x => x.lv === n).length} lần kiểm tra`);
}
fs.writeFileSync(path.join(OUT, `${GOIY ? 'goiy' : 'ketqua'}_${TU}-${DEN}.json`), JSON.stringify(ghi, null, 0).replace(/\},\{/g, '},\n{'));
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
