// Đợt 34: kiểm tra 3 lỗi người dùng báo: sao lạc trên bản đồ / ghi lùi tiến trình, khung thoại theo câu và nút Gợi ý - Làm lại, bảng thắng có Đóm cầm Sổ tay. node _x/bot/test_d34.mjs <build> <thư mục ảnh>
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
const day = (a, b) => { const o = {}; for (let i = a; i <= b; i++) o['SaoL' + i] = 3; return o; };
await sleep(1500);

console.log('== 1. Sao lạc trong máy (mở tới màn 15 mà màn 15..17 có sao): Menu xoá, bản đồ hiện nhà 15 là chưa chơi');
await datLuu({ MoKhoa: 15, ...day(1, 17), DaXemTruyen: 1 });
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(2500);
ok('Menu đọc: MoKhoa 15, sao màn 14 còn, sao màn 15..17 về 0', (await GN('MoKhoa')) === 15 && (await SaoL(14)) === 3 && (await SaoL(15)) === 0 && (await SaoL(17)) === 0,
  [await SaoL(14), await SaoL(15), await SaoL(16), await SaoL(17)].join());
ok('trong máy cũng đã xoá sao lạc', (await docLuu('SaoL15')) === 0 && (await docLuu('SaoL17')) === 0 && (await docLuu('SaoL14')) === 3, [await docLuu('SaoL14'), await docLuu('SaoL15'), await docLuu('SaoL17')].join());
let p = await tam('NutPlay'); await click(p[0], p[1]); ok('CHƠI -> bản đồ', await choScene('ChonLevel')); await sleep(1500);
const nhaMau = n => ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === ${n}); return [o.getColor(), Math.round(o.getOpacity())] })()`);
const saoNha = n => ev(`${SC}.getObjects('SaoNha').filter(o => o.getVariables().get('SoThuTu').getAsNumber() === ${n}).map(o => o.getAnimationName()).join()`);
const a15 = await nhaMau(15); await sleep(300); const b15 = await nhaMau(15);
ok('nhà 15 tối nhẹ (chưa thắng), nhấp nháy', a15[0] === '150;150;185' && a15[1] !== b15[1], JSON.stringify([a15, b15]));
ok('nhà 15 có 3 sao xám', (await saoNha(15)) === 'tat,tat,tat', await saoNha(15));
ok('nhà 14 sáng, 3 sao vàng', (await nhaMau(14))[0] === '255;255;255' && (await saoNha(14)) === 'sang,sang,sang');
const domx = await ev(`${SC}.getVariables().get('DomX').getAsNumber()`);
const dung15 = await ev(`${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === 15).getVariables().get('DungX').getAsNumber()`);
ok('Đóm đứng ở cửa nhà 15', Math.abs(domx - dung15) < 1, domx + ' / ' + dung15);
await mv(5, 5); await shot('1_bando_15');

console.log('== 2. Preview thẳng một màn (chưa qua Menu): thắng không ghi lùi MoKhoa, giữ sao cao nhất');
await datLuu({ MoKhoa: 16, ...day(1, 15), DaXemTruyen: 1 });
await tien(1, [0]);   // như lúc mới mở Preview: biến trong game chưa đọc tiến trình
await vao('Level13', 13); await sleep(800); await dahieu(); await giai(); await sleep(2500);
ok('thắng màn 13: MoKhoa trong máy vẫn 16', (await docLuu('MoKhoa')) === 16 && (await GN('MoKhoa')) === 16, (await docLuu('MoKhoa')) + ' / ' + (await GN('MoKhoa')));
ok('sao màn 13 giữ 3', (await docLuu('SaoL13')) === 3 && (await SaoL(13)) === 3, String(await docLuu('SaoL13')));

console.log('== 3. Khung thoại to nhỏ theo câu, nút GỢI Ý / LÀM LẠI căn giữa dưới KIỂM TRA');
await vao('Level3', 3); await sleep(800); await dahieu(); await sleep(1500);
const kt = await hop('NutKiemTra'), gy = await hop('NutGoiY'), ll = await hop('NutLamLai');
const tamKT = kt[0] + kt[2] / 2, tamCap = (gy[0] + ll[0] + ll[2]) / 2;
ok('cặp GỢI Ý + LÀM LẠI cùng tâm với KIỂM TRA', Math.abs(tamKT - tamCap) <= 1, tamKT + ' / ' + tamCap);
ok('hai nút cùng hàng, cách 12', gy[1] === ll[1] && ll[0] - (gy[0] + gy[2]) === 12, JSON.stringify([gy, ll]));
const thu = async (cau) => {
  await ev(`${SC}.getObjects('TxtThoai')[0].setString(${JSON.stringify(cau)})`); await sleep(900);
  return ev(`(() => { const k = ${SC}.getObjects('KhungThoai')[0], t = ${SC}.getObjects('TxtThoai')[0], d = ${SC}.getObjects('DuoiThoai')[0], g = ${SC}.getObjects('TxtGo')[0];
    return { kx: k.getX(), kw: Math.round(k.getWidth()), kh: Math.round(k.getHeight()), tamK: Math.round(k.getY() + k.getHeight() / 2), tamD: Math.round(d.getY() + d.getHeight() / 2),
      tw: Math.round(t.getWidth()), th: Math.round(t.getHeight()), gTren: Math.round(g.getY() - k.getY()), gDuoi: Math.round(k.getY() + k.getHeight() - g.getY() - t.getHeight()) } })()`);
};
let k = await thu('Đúng rồi!');
ok('câu ngắn: khung hẹp, rộng = chữ + 40', k.kw < 200 && k.kw === Math.max(120, k.tw + 40), JSON.stringify(k));
ok('câu ngắn: tâm khung ngang đuôi khung, chữ giữa khung', Math.abs(k.tamK - k.tamD) <= 1 && Math.abs(k.gTren - k.gDuoi) <= 1, JSON.stringify(k));
await shot('3_thoai_ngan');
k = await thu('Dây bị tráo, dùng kìm gỡ rồi lắp lại!');
ok('câu một dòng: khung vừa chữ', k.kw === k.tw + 40 && k.kh === 64, JSON.stringify(k));
const dai = 'Cậu nhớ nhé: dòng điện đi từ cực dương của pin, chạy qua dây và đèn rồi quay về cực âm, mạch phải kín thì đèn mới sáng được!';
k = await thu(dai);
ok('câu dài: xuống dòng, khung cao hơn, không chạm nút GỢI Ý', k.kh > 64 && k.kx + k.kw <= gy[0] - 12 && Math.abs(k.tamK - k.tamD) <= 1, JSON.stringify(k));
await sleep(2500); ok('câu dài hiện hết', (await txt('TxtGo')) === dai); await shot('3_thoai_dai');

console.log('== 4. Bảng thắng: Đóm cầm Sổ tay bên trái, chạm vào mở đúng trang Sổ tay');
await tien(20, Array(21).fill(3)); await datLuu({ MoKhoa: 20, ...day(1, 20), DaXemTruyen: 1 });
for (const [lv, trang] of [[8, 2], [3, 0], [15, -1]]) {
  await vao('Level' + lv, lv); await sleep(800); await dahieu(); await giai(); await sleep(2500);
  const dl = k_ => ev(`window.__g.getVariables().get('DuLieuLevel').getChild('L${lv}').getChild('${k_}').getAsString()`);
  ok(`màn ${lv}: dòng Sổ tay ở giữa, nội dung bên phải`, (await txt('TxtSoTay')) === 'Đã cập nhật Sổ tay: ' + await dl('SoTayTieuDe') && (await txt('TxtNoiDungSoTay')) === await dl('SoTayNoiDung'), await txt('TxtSoTay'));
  const bt = await hop('BangThang'), dt = await hop('DomThang'), nd = await hop('TxtNoiDungSoTay'), ts = await hop('TxtSoTay');
  ok(`màn ${lv}: bảng giữa màn hình`, Math.abs(bt[0] + bt[2] / 2 - 640) <= 1 && Math.abs(bt[1] + bt[3] / 2 - 360) <= 1, JSON.stringify(bt));
  ok(`màn ${lv}: Đóm bên trái, cột chữ bên phải, cùng nằm trong bảng, dưới dòng Sổ tay`, dt[0] > bt[0] + 20 && dt[0] + dt[2] < nd[0] && nd[0] + nd[2] < bt[0] + bt[2] - 20 && dt[1] > ts[1] + ts[3], JSON.stringify([dt, nd]));
  const tamKhoi = (dt[0] + nd[0] + nd[2] - 12) / 2;
  ok(`màn ${lv}: khối Đóm + chữ căn giữa bảng`, Math.abs(tamKhoi - 640) <= 2 || (await dem2('TxtDoMoi')) > 0, String(tamKhoi));
  const tamDom = dt[1] + dt[3] / 2, tamCot = (await dem2('TxtDoMoi')) > 0 ? (nd[1] + (await hop('IconDoMoi'))[1] + 56) / 2 : nd[1] + nd[3] / 2;
  ok(`màn ${lv}: cột chữ căn giữa theo chiều cao Đóm`, Math.abs(tamDom - tamCot) <= 2, tamDom + ' / ' + tamCot);
  if (lv === 8) { await sleep(500); await shot('4_thang8'); }
  p = await tam('DomThang'); await click(p[0], p[1]);
  ok(`màn ${lv}: chạm Đóm mở Sổ tay`, await choScene('SoTay'));
  await sleep(700); const tst = await V('TrangST');
  ok(`màn ${lv}: đúng trang Sổ tay`, trang < 0 ? Number(tst) >= 0 : Number(tst) === trang, 'TrangST=' + tst);
  if (lv === 8) await shot('4_sotay_tu_bang_thang');
  p = await tam('NutVeMenu'); await click(p[0], p[1]);
  ok(`màn ${lv}: QUAY LẠI về bảng thắng`, (await choScene('Level' + lv)) && (await V('TrangThaiGame')) === 'thang' && (await dem2('DomThang')) === 1 && (await dem2('NutManTiep')) === 1);
}
p = await tam('NutManTiep'); await click(p[0], p[1]); ok('bảng thắng vẫn bấm được MÀN TIẾP', await choScene('Level16'));

console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
