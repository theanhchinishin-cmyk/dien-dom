// Đợt 33: kiểm tra cốt truyện, Đóm cầm Sổ tay, thanh thời gian, Bản đồ làng, nền băng chuyền. node _x/bot/test_d33.mjs <build> <thư mục ảnh>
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
await sleep(1500);

console.log('== 1. Lần đầu bấm CHƠI: chiếu đoạn mở đầu, xem xong tới bản đồ');
await sleep(1200); let p = await tam('NutPlay'); await click(p[0], p[1]);
ok('vào cảnh truyện', await choScene('CotTruyen'), await GSt('PhanTruyen'));
// đợt 35: đoạn truyện là video (khung chữ đã bỏ), kiểm tra video ở test_d35.mjs
await sleep(1500);
await shot('1_mo_dau');
await bamHetTruyen(); ok('xem xong tới bản đồ', await choScene('ChonLevel'));
ok('nhớ đã xem truyện', (await GN('DaXemTruyen')) === 1, (await luu()).slice(0, 200));

console.log('== 2. Các lần sau bấm CHƠI vào thẳng bản đồ; XEM TRUYỆN chiếu lại, BỎ QUA về menu');
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(2000); p = await tam('NutPlay'); await click(p[0], p[1]);
ok('CHƠI -> bản đồ', await choScene('ChonLevel'));
await ev(`window.__g.getSceneStack().replace('Menu', true)`); await sleep(2000); p = await tam('NutXemTruyen'); await click(p[0], p[1]);
ok('XEM TRUYỆN -> cảnh truyện', await choScene('CotTruyen'));
await sleep(300); p = await tam('NutBoQua'); await click(p[0], p[1]); ok('BỎ QUA -> menu', await choScene('Menu'));

console.log('== 3. Bản đồ làng');
await tien(3, [0, 3, 2]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(1500);
ok('20 nhà, 19 đoạn đường, 60 sao', [await dem2('Nha'), await dem2('DuongNoi'), await dem2('SaoNha')].join() === '20,19,60');
ok('sao sáng = sao đã lấy (màn 1: 3, màn 2: 2)', (await ev(`${SC}.getObjects('SaoNha').filter(o => o.getAnimationName() === 'sang').map(o => o.getVariables().get('SoThuTu').getAsNumber()).join()`)) === '1,1,1,2,2');
ok('nhà chưa mở không hiện sao', (await hien('SaoNha')) === 9, (await hien('SaoNha')) + ' sao hiện');
p = await nha(2); await mv(p[0], p[1]); await sleep(300); ok('rê chuột lên nhà 2 thì hiện tên', (await hien('TxtTenNha')) === 1, await txt('TxtTenNha'));
await mv(640, 700); await sleep(300); ok('rời chuột thì ẩn tên', (await hien('TxtTenNha')) === 0);
const domB = () => ev(`(() => { const s = ${SC}; const d = s.getObjects('DomBay')[0]; return { x: Math.round(d.getX()), y: Math.round(d.getY()), lat: d.isFlippedX(), bay: s.getVariables().get('BayTu').getAsNumber() } })()`);
const cho_nha = n => ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === ${n}); const dx = o.getVariables().get('DungX').getAsNumber(); return { x: dx, y: o.getVariables().get('DungY').getAsNumber(), ra: 2 * o.getX() + o.getWidth() - dx - 84, mau: o.getColor(), mo: Math.round(o.getOpacity()) } })()`);
await sleep(2200); let dm = await domB(), c3 = await cho_nha(3);
ok('Đóm bay từ nhà 2 sang đứng sát cửa nhà 3 (màn mới nhất), quay mặt sang phải', dm.bay === 0 && dm.x === Math.round(c3.x) && Math.abs(dm.y - c3.y) <= 5 && !dm.lat, JSON.stringify([dm, c3]));
ok('nhà 3 chưa thắng: tối nhẹ, có 3 sao xám; nhà 2 đã thắng: sáng', c3.mau === '150;150;185' && (await cho_nha(2)).mau === '255;255;255' && (await ev(`${SC}.getObjects('SaoNha').filter(o => o.isVisible() && o.getVariables().get('SoThuTu').getAsNumber() === 3 && o.getAnimationName() === 'tat').length`)) === 3, c3.mau);
ok('nhà khoá tối hơn', (await cho_nha(4)).mau === '85;85;115');
await shot('3_bando_nha3');
await ev(`window.__g.getVariables().get('DomDungONha').setNumber(5)`); await tien(6, [0, 3, 3, 3, 3, 3]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(120);
const s5 = await cho_nha(5), g0 = await domB(); await sleep(1100); const g1 = await domB(); const sang1 = (await cho_nha(5)).mau; await shot('3_bando_bay_5_6');
ok('vừa thắng màn 5: Đóm ra cửa bên phải nhà 5 (phía đường đi xuống), nhà 5 sáng dần rồi sáng hẳn', s5.mau !== '255;255;255' && sang1 === '255;255;255' && g0.bay === 5 && Math.abs(g0.x - s5.ra) <= 2 && g1.bay === 5, JSON.stringify([s5, g0, g1, sang1]));
await sleep(1300); dm = await domB(); const c6 = await cho_nha(6);
ok('rồi bay xuống, đứng bên phải nhà 6, lật quay mặt sang trái', dm.bay === 0 && dm.x === Math.round(c6.x) && Math.abs(dm.y - c6.y) <= 5 && dm.lat, JSON.stringify([dm, c6]));
await shot('3_bando_nha6');
await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(600); dm = await domB();
ok('vào lại bản đồ: không bay nữa, đứng sẵn ở nhà 6', dm.bay === 0 && dm.x === Math.round(c6.x) && dm.lat, JSON.stringify(dm));
await ev(`window.__g.getVariables().get('DomDungONha').setNumber(18)`); await tien(18, [0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(700);
await ev(`window.__g.getVariables().get('DomDungONha').setNumber(7)`); await tien(8, [0, 3, 3, 3, 3, 3, 3, 3]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(120);
const s7 = await cho_nha(7), c8 = await cho_nha(8); dm = await domB(); await sleep(800); const g7 = await domB(); await shot('3_bando_bay_7_8');
ok('màn 7 → 8 (hàng 06-10): Đóm ra cửa trái nhà 7, bay sang trái, lật ngang', Math.abs(dm.x - s7.ra) <= 2 && dm.lat && g7.bay === 7 && g7.x < dm.x && g7.x > c8.x && g7.lat, JSON.stringify([s7.ra, dm, g7, c8.x]));
await sleep(1500); dm = await domB(); ok('rồi đứng bên phải nhà 8, vẫn lật', dm.bay === 0 && dm.x === Math.round(c8.x) && dm.lat, JSON.stringify(dm));
await ev(`window.__g.getVariables().get('DomDungONha').setNumber(18)`); await tien(18, [0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(700);
dm = await domB(); const c18 = await cho_nha(18); ok('màn 18 (hàng 16-20): Đóm bên phải nhà, lật ngang', dm.x === Math.round(c18.x) && dm.lat, JSON.stringify([dm, c18])); await shot('3_bando_nha18');
await ev(`window.__g.getVariables().get('DomDungONha').setNumber(3)`); await tien(3, [0, 3, 2]); await ev(`window.__g.getSceneStack().replace('ChonLevel', true)`); await sleep(700);
p = await nha(5); await click(p[0], p[1]); ok('bấm nhà chưa mở: nhắc', (await txt('TxtTieuDe')).includes('Thắng màn 3'), await txt('TxtTieuDe'));
p = await nha(3); await click(p[0], p[1]); ok('bấm nhà đã mở: vào màn 3', await choScene('Level3'));

console.log('== 4. Thanh thời gian (màn 3)');
await sleep(1200); await dahieu(); await mv(5, 5);
const thanh = () => ev(`(() => { const s = ${SC}; const t = s.getObjects('ThanhGio')[0], g = s.getObjects('SaoGio')[0], r = s.getObjects('RanhGio')[0]; return [Math.round(t.getWidth()), Math.round(r.getWidth()), Math.round(g.getX() + g.getWidth() / 2 - t.getX() - t.getWidth()), g.getAnimationName(), t.isVisible()] })()`);
let a = await thanh(); ok('lúc đầu thanh gần đầy, sao ở đầu thanh', a[0] > a[1] - 30 && Math.abs(a[2]) <= 1, JSON.stringify(a));
const muc = +(await V('ThoiGianMuc')); await ev(`${SC}.getVariables().get('ThoiGianChoi').setNumber(${muc / 2})`); await sleep(300);
a = await thanh(); ok('nửa thời gian: thanh còn một nửa', Math.abs(a[0] - (a[1] - 6) / 2) < 8, JSON.stringify(a) + ' mục ' + muc + 's');
await shot('4_thanh_nua');
await ev(`${SC}.getVariables().get('ThoiGianChoi').setNumber(${muc + 1})`); await sleep(300);
a = await thanh(); ok('hết giờ: sao xám, thanh ẩn, vẫn chơi tiếp', a[3] === 'tat' && !a[4] && (await V('TrangThaiGame')) === 'choi', JSON.stringify(a));
ok('không còn chữ giây', (await dem2('TxtDongHo')) === 0);

console.log('== 5. Chạm Đóm (cầm Sổ tay) giữa màn: mở Sổ tay, QUAY LẠI về đúng màn');
await ev(`${SC}.getVariables().get('ThoiGianChoi').setNumber(5)`);
await keo(await okhay('day_goc'), o(4, 1)); const vat0 = await dem2('LinhKien');
p = await tam('SoTayDom'); await click(p[0], p[1]); ok('mở Sổ tay', await choScene('SoTay'), 'SoTayTuMan=' + await GN('SoTayTuMan'));
await sleep(600); await shot('5_sotay_tu_man'); p = await tam('NutVeMenu'); await click(p[0], p[1]);
ok('QUAY LẠI về màn 3, mạch còn nguyên', (await choScene('Level3')) && (await dem2('LinhKien')) === vat0 && (await V('TrangThaiGame')) === 'choi', vat0 + ' vật');

console.log('== 6. Thắng màn 1 lần đầu: Đóm nhặt trang Sổ tay');
await tien(1, [0]); await vao('Level1', 1); await sleep(800); await dahieu(); await giai(); await sleep(1800);
ok('trạng thái sotay_moi, Đóm nói câu mời', (await V('TrangThaiGame')) === 'sotay_moi' && (await thoai()).replace(/\s/g, ' ').startsWith('Tớ vừa nhặt được một trang Sổ tay'), await thoai());
ok('có mũi tên chỉ, nền tối, chưa hiện bảng thắng', (await dem2('MuiTenChi')) === 1 && (await hien('NenToi')) >= 1 && (await hien('BangThang')) === 0);
await sleep(600); await shot('6_sotay_moi');
await click(640, 300); await sleep(500); ok('bấm chỗ khác thì chưa mở', (await tenScene()) === 'Level1');
p = await tam('Dom'); await click(p[0], p[1]); ok('chạm Đóm: mở Sổ tay', await choScene('SoTay'));
ok('sao màn 1 đã lưu (1 sao tạm)', (await SaoL(1)) >= 1, (await luu()).match(/SaoL1[^,;]*/)?.[0] || '');
await sleep(500); p = await tam('NutVeMenu'); await click(p[0], p[1]); await choScene('Level1'); await sleep(1500);
ok('quay lại: hiện bảng thắng', (await V('TrangThaiGame')) === 'thang' && (await dem2('MuiTenChi')) === 0, 'sao ' + await SaoL(1));
await vao('Level1', 1); await sleep(800); await dahieu(); await giai(); await sleep(2200);
ok('thắng màn 1 lần sau: vào thẳng bảng thắng', (await V('TrangThaiGame')) === 'thang');

console.log('== 7. Thắng màn 2 lần đầu: không có truyện, không có Sổ tay mới');
await tien(2, [0, 3, 0]); await vao('Level2', 2); await sleep(800); await dahieu(); await giai(); await sleep(2200);
ok('màn 2 -> bảng thắng', (await tenScene()) === 'Level2' && (await V('TrangThaiGame')) === 'thang', await thoai());
const qua2 = await ev(`window.__g.getVariables().get('DuLieuLevel').getChild('L2').getChild('QuaMan').getAsString()`);
ok('câu qua màn lấy từ PDF', (await thoai()) === qua2, qua2);
ok('tiêu đề "Màn N: tên nhà"', (await txt('TxtTenMan')).startsWith('Màn 2: '), await txt('TxtTenMan'));

console.log('== 8. Màn 5: nền băng chuyền chạy, thắng lần đầu chiếu truyện');
await tien(5, [0, 3, 3, 3, 3, 0]); await vao('Level5', 5); await sleep(800); await dahieu();
const yo = () => ev(`(() => { const o = ${SC}.getObjects('NenBangChuyen')[0]; return o ? [o.getYOffset(), o.isVisible()] : null })()`);
const y1 = await yo(); await sleep(500); const y2 = await yo(); ok('nền băng chuyền trượt theo băng', y1 && y1[1] && y1[0] !== y2[0], JSON.stringify([y1, y2]));
await giai(); ok('thắng lần đầu: cảnh truyện sau màn 5', (await choScene('CotTruyen')) && (await GSt('PhanTruyen')) === 'sau5');
await sleep(1000); await shot('8_sau5'); await bamHetTruyen();
ok('xem xong quay lại màn 5, bảng thắng', (await choScene('Level5')) && (await V('TrangThaiGame')) === 'thang', 'sao ' + await SaoL(5));
await vao('Level5', 5); await sleep(800); await dahieu(); await giai(); await sleep(2500);
ok('thắng lại màn 5: không chiếu truyện nữa', (await tenScene()) === 'Level5' && (await V('TrangThaiGame')) === 'thang');
await vao('Level4', 4); await sleep(500); ok('màn không có băng chuyền: không có nền băng', (await yo()) === null || !(await yo())[1] || (await ev(`${SC}.getObjects('NenBangChuyen').length`)) === 0);

console.log('== 9. Màn 20: cảnh kết');
await tien(20, [0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 0]); await vao('Level20', 20); await sleep(800); await dahieu(); await giai();
ok('thắng lần đầu màn 20: truyện sau20', (await choScene('CotTruyen')) && (await GSt('PhanTruyen')) === 'sau20');
await sleep(400); p = await tam('NutBoQua'); await click(p[0], p[1]); await sleep(900);
ok('BỎ QUA vẫn hiện màn hình cuối', (await hien('TxtHoanThanh')) === 1 && (await hien('NutChonMan')) === 1, await txt('TxtTongSao'));
ok('tổng sao đúng', (await txt('TxtTongSao')) === `Tổng số sao: ${56 + await SaoL(20)}/60`, await txt('TxtTongSao'));
await shot('9_ket'); p = await tam('NutChonMan'); await click(p[0], p[1]); ok('CHỌN MÀN -> bản đồ', await choScene('ChonLevel'));

console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
console.log('ERRORS', JSON.stringify(errors.slice(0, 8)));
ch.kill(); srv.close(); process.exit(0);
