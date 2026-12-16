// Đợt 31: thử Cài đặt ở bản đồ, nút Sổ tay trong màn, câu hỏi trắc nghiệm sau khi thắng, ô nháy đỏ khi có hai lỗi, câu báo lỗi mới. node _x/bot/test_d31.mjs <build> <thư mục ảnh>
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
const key = async k => { const c = { F2: 113, r: 82, Escape: 27 }[k]; await cmd('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(60); await cmd('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k, windowsVirtualKeyCode: c }); await sleep(300); };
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
const ok = (ten, dk, ...x) => console.log((dk ? 'ĐẠT ' : 'LỖI ') + ten, ...x.map(v => JSON.stringify(v)));
const ten = () => ev(`${SC}.getName()`);
const chu = o => ev(`(() => { const x = ${SC}.getObjects('${o}')[0]; return x ? x.getString() : null })()`);
const so = o => ev(`${SC}.getObjects('${o}').length`);
const traLoi = async () => { const r = await ev(`(() => { const s = ${SC}; const ma = s.getVariables().get('MaMan').getAsString(); const dung = window.__g.getVariables().get('TracNghiem').getChild(ma).getChild('Dung').getAsNumber(); const o = s.getObjects('NenLuaChon').find(o => o.getVariables().get('So').getAsNumber() === dung); return o ? [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] : null })()`); if (r) { await click(r[0], r[1]); await sleep(500); } const p = await tam('NutDaHieu'); if (p) { await click(p[0], p[1]); await sleep(500); } };
const cho = async (...tt) => { for (let i = 0; i < 25; i++) { const t = await V('TrangThaiGame'); if (tt.includes(t)) return t; await sleep(250); } return V('TrangThaiGame'); };
const tamG = n => ev(`(() => { const o = ${SC}.getObjects('${n}')[0]; return o ? [Math.round(o.getCenterXInScene()), Math.round(o.getCenterYInScene())] : null })()`);
// vào màn, lắp lời giải (F2), chờ thẻ kí hiệu (nếu có) hiện rồi bấm ĐÃ HIỂU
const giai = async lv => { await vao('Level' + lv, lv); await sleep(800); await dahieu(); await ev(`window.__g.getVariables().get('CheDoTest').setNumber(1)`); await key('F2'); await sleep(1500); await dahieu(); await sleep(300); };

// 1. Bản đồ: nút CÀI ĐẶT
await tien(3, [0, 1, 1]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(2000);
let p = await tamG('NutCaiDat'); ok('1. Bản đồ có nút CÀI ĐẶT', !!p, p);
await click(p[0], p[1]); await sleep(600); ok('   bấm thì mở bảng (CDMo = 1)', (await GV('CDMo')) === '1'); await shot('d31_bando_caidat');
const nha = await ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === 1); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] })()`);
await click(nha[0], nha[1]); await sleep(900); ok('   bảng mở thì bấm nhà không vào màn', (await ten()) === 'ChonLevel');
await key('Escape'); await sleep(400); ok('   Esc đóng bảng', (await GV('CDMo')) === '0');
await click(nha[0], nha[1]); await sleep(1500); ok('   đóng bảng rồi bấm nhà 1 thì vào màn 1', (await ten()) === 'Level1');

// 2. Nút SỔ TAY trong màn
await tien(7, [0, 3, 3, 3, 3, 3, 3]); await vao('Level7', 7); await sleep(800); await dahieu();
await keo(await okhay('day_goc'), o(5, 2)); const n1 = await so('LinhKien'); const nhac1 = await GV('NhacNen');
p = await tam('NutSoTay'); ok('2. Màn có nút SỔ TAY', !!p, p); await shot('d31_man_nut_sotay');
await click(p[0], p[1]); await sleep(1500);
ok('   bấm thì mở Sổ tay, màn tạm dừng', (await ten()) === 'SoTay' && (await ev(`window.__g.getSceneStack()._stack.length`)) === 2, await ten());
ok('   nút quay lại là QUAY LẠI', (await ev(`${SC}.getObjects('NutVeMenu')[0].getAnimationName()`)) === 'quaylai');
ok('   nhạc của màn vẫn chạy', (await GV('NhacNen')) === nhac1, nhac1); await mv(5, 5); await shot('d31_sotay_tu_man');
p = await tam('NutVeMenu'); await click(p[0], p[1]); await sleep(1200);
ok('   QUAY LẠI về đúng màn 7, mạch còn nguyên', (await ten()) === 'Level7' && (await so('LinhKien')) === n1 && (await V('TrangThaiGame')) === 'choi', await ten(), n1, await so('LinhKien'));
await ev(`window.__g.getSceneStack().replace('SoTay', true)`); await sleep(1500);
ok('   mở Sổ tay từ Menu thì nút vẫn là Menu', (await ev(`${SC}.getObjects('NutVeMenu')[0].getAnimationName()`)) !== 'quaylai');

// 3. Câu hỏi trắc nghiệm
await tien(1, [0]); await giai(1); await kiemtra();
let t = await cho('cauhoi', 'thang'); ok('3. Thắng màn 1 lần đầu thì Đóm hỏi', t === 'cauhoi', t, await chu('TxtCauHoi'));
const lc = await ev(`${SC}.getObjects('TxtLuaChon').map(o => o.getString())`); console.log('   lựa chọn:', JSON.stringify(lc));
const dung = +(await ev(`window.__g.getVariables().get('TracNghiem').getChild('L1').getChild('Dung').getAsNumber()`));
const oLC = k => ev(`(() => { const o = ${SC}.getObjects('NenLuaChon').find(o => o.getVariables().get('So').getAsNumber() === ${k}); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] })()`);
await shot('d31_cauhoi'); const sai = (dung + 1) % 3; p = await oLC(sai); await click(p[0], p[1]); await sleep(600);
ok('   chọn sai: Đóm nói vì sao, chọn lại được', (await chu('TxtGiaiThich')).startsWith('Chưa đúng') && (await V('DaTraLoiDung')) === '0' && (await so('NutDaHieu')) === 0, await chu('TxtGiaiThich')); await shot('d31_cauhoi_sai');
p = await oLC(dung); await click(p[0], p[1]); await sleep(600);
ok('   chọn đúng: Đóm khen, hiện HIỂU RỒI', (await chu('TxtGiaiThich')).startsWith('Đúng rồi') && (await so('NutDaHieu')) === 1, await chu('TxtGiaiThich')); await shot('d31_cauhoi_dung');
p = await tam('NutDaHieu'); await click(p[0], p[1]); t = await cho('thang');
ok('   bấm HIỂU RỒI thì hiện bảng thắng, không mất sao', t === 'thang' && (await V('SoSao')) === '3' && (await so('BangCauHoi')) === 0, t, await V('SoSao')); await sleep(1500); await shot('d31_bang_thang');
await giai(1); await kiemtra(); t = await cho('cauhoi', 'thang'); ok('   chơi lại màn đã thắng thì không hỏi nữa', t === 'thang', t);
await tien(2, [0, 3]); await giai(2); await kiemtra(); t = await cho('cauhoi', 'thang'); ok('   màn không có câu hỏi (màn 2) thì hiện bảng thắng ngay', t === 'thang', t);
for (const lv of [6, 7, 9, 10, 11, 12, 13, 14]) { await tien(lv, []); await giai(lv); await kiemtra(); t = await cho('cauhoi', 'thang'); const h = await chu('TxtCauHoi'); await traLoi(); const t2 = await cho('thang'); ok(`   màn ${lv}: hỏi rồi trả lời đúng là thắng`, t === 'cauhoi' && t2 === 'thang', h); if (lv === 13) await shot('d31_cauhoi_13'); }

// 4. Mạch có hai lỗi (LED và điốt cùng ngược): ô nháy đỏ phải là ô của lỗi Đóm nói
for (let lv = 9; lv <= 20; lv++) {
  await tien(lv, []); await giai(lv);
  const dao = await ev(`(() => { let n = 0; for (const o of ${SC}.getObjects('LinhKien')) { const v = o.getVariables(); const l = v.get('Loai').getAsString(); if ((l === 'led' || l === 'diot') && v.get('CoDinh').getAsNumber() === 0) { v.get('Huong').setNumber((v.get('Huong').getAsNumber() + 2) % 4); v.get('CanCapNhat').setNumber(1); n++; } } return n })()`);
  await sleep(300); await kiemtra(); await sleep(300);
  const kq = await V('KetQua'); const oc = +(await V('OLoiCot')), oh = +(await V('OLoiHang'));
  const m = await ev(`(() => { const m = ${SC}.getObjects('LinhKien').find(o => o.getVariables().get('Cot').getAsNumber() === ${oc} && o.getVariables().get('Hang').getAsNumber() === ${oh}); return m ? [m.getVariables().get('Loai').getAsString(), m.getVariables().get('Loi').getAsString()] : null })()`);
  const hai = (await V('LedNguoc')) === '1' && (await V('DiotNguoc')) === '1';
  ok(`4. Màn ${lv} đảo ${dao} món${hai ? ' (có cả LED lẫn điốt ngược)' : ''}: Đóm báo ${kq}, ô nháy`, !['E4', 'DIOT_NGUOC', 'NGUOC_DAY'].includes(kq) || (m && m[1] === kq), [oc, oh], m, await thoai());
}

// 5. Câu báo lỗi mới: công tắc ở màn có kí hiệu nói "mở/đóng", màn thật nói "tắt/bật"
for (const lv of [6, 12]) {
  await tien(lv, []); await giai(lv);
  await ev(`(() => { for (const o of ${SC}.getObjects('LinhKien')) { const v = o.getVariables(); if (v.get('Loai').getAsString() === 'congtac') { v.get('Bat').setNumber(0); v.get('CanCapNhat').setNumber(1); } } return 1 })()`);
  await sleep(300); await kiemtra(); const c = await thoai();
  ok(`5. Màn ${lv} công tắc chưa đóng: ${await V('KetQua')}`, (await V('KetQua')) === 'SW_OFF' && (lv >= 12 ? c.includes('đang mở') : c.includes('đang tắt')), c);
}
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
