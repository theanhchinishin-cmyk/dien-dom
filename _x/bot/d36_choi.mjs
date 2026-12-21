// Đợt 36 (19/12): bot chơi thử như người chơi mới, từ Menu tới hết màn 20, bằng chuột (kéo đồ từ khay, chuột phải xoay, kìm gỡ, bấm công tắc).
// Ghi mọi chữ hiện trên màn hình ở từng bước để rà lời thoại, chụp ảnh, mở Sổ tay sau mỗi màn.
// Cần chạy d36_dulieu.mjs trước (lấy lời giải). node _x/bot/d36_choi.mjs <build> <thư mục ra>
import fs from 'node:fs'; import { moGame } from './chung_d36.mjs';
const [ROOT, OUT] = process.argv.slice(2);
const DL = JSON.parse(fs.readFileSync(OUT + '/dulieu.json', 'utf8'));
const h = await moGame(ROOT, OUT); const { ev, sleep, SC } = h;
const nhatKy = []; let soSai = 0;
const ghi = (buoc, noiDung) => { nhatKy.push({ buoc, noiDung }); console.log(buoc, '|', typeof noiDung === 'string' ? noiDung : JSON.stringify(noiDung)); };
const ok = (ten, dk, them = '') => { console.log((dk ? 'ĐẠT  ' : 'SAI  ') + ten + (them !== '' ? '  | ' + them : '')); if (!dk) soSai++; nhatKy.push({ buoc: (dk ? 'ĐẠT ' : 'SAI ') + ten, noiDung: them }); };
const chu = async buoc => ghi(buoc, await h.moiChu());
const choThoaiXong = async () => { for (let i = 0; i < 30; i++) { const a = await h.txt('TxtGo'), b = await h.thoai(); if (!a || a === b) return b; await sleep(200); } return h.thoai(); };
const TT = () => h.V('TrangThaiGame');
const SaoL = n => ev(`window.__g.getVariables().get('Sao').getChild('L${n}').getAsNumber()`);
const docLuu = () => ev(`localStorage.getItem('GDJS_DienDom')`);

// Chờ video truyện: để chạy hết một mình (không bấm BỎ QUA) rồi xem đi đâu
const xemVideo = async (ten, boQua = false) => {
  const t0 = Date.now(); let file = null;
  for (let i = 0; i < 300; i++) {
    if ((await h.tenScene()) !== 'CotTruyen') break;
    const v = await ev(`(() => { const o = ${SC}.getAdhocListOfAllInstances().find(o => o.getName().startsWith('Vd_')); if (!o) return null; const s = o._renderer._getHTMLVideoElementSource(); return [o.getName(), s.currentSrc.split('/').pop(), Math.round(s.currentTime), Math.round(s.duration), s.paused] })()`);
    if (!v) break; file = file || v;
    if (i === 6) await h.shot(`video_${ten}`);
    if (boQua && i === 8) { await h.bam('NutBoQua'); }
    await sleep(500);
  }
  ghi(`video ${ten}`, `${JSON.stringify(file)} chạy ${Math.round((Date.now() - t0) / 1000)} giây${boQua ? ' (bấm BỎ QUA)' : ''}`);
  return file;
};

// Lắp mạch bằng tay theo lời giải của màn n
const khayCo = async (lk, hu, bang, dungHuong = false) => { for (let i = 0; i < (bang ? 300 : 10); i++) { const k = (await h.khay()).filter(k => k.lk === lk && (!dungHuong || k.hu === hu) && (!bang || (k.y > 140 && k.y < 560))); if (k.length) return [k[0].x, k[0].y]; await sleep(200); } return null; };
const xemThe = async (vi) => { for (let i = 0; i < 4 && (await TT()) === 'xemthe'; i++) { await sleep(700); await chu(`thẻ hiện khi ${vi}`); await h.shot('the_' + vi.replace(/[^a-z0-9]+/gi, '_')); await h.bam('NutDaHieu'); await sleep(900); } };
const vatO = async (c, r) => (await h.bang()).find(m => m.c === c && m.h === r);
const lapTay = async (n, giuaChung) => {
  const d = DL[n], bang = [5, 10, 15].includes(n);   // màn băng chuyền (không xoay được, chờ món đúng hướng chạy qua)
  const can = d.giai, kq = { kim: 0, tha: 0, xoay: 0, bat: 0, loi: [] };
  // 1. gỡ món sai bằng kìm
  for (const m of await h.bang()) { if (m.cd) continue; const g = can.find(x => x.c === m.c && x.h === m.h);
    if (!g || g.l !== m.l || g.k !== m.k) { const k = await h.tam('NutKim'); await h.keo(k, h.o(m.c, m.h)); kq.kim++; if (await vatO(m.c, m.h)) kq.loi.push(`kìm không gỡ được ô ${m.c},${m.h}`); } }
  // 2. thả và xoay từng món
  let dem = 0;
  for (const g of can) {
    let m = await vatO(g.c, g.h);
    if (!m) { const p = await khayCo(g.lk || g.l, g.hu, bang, n === 5); if (!p) { kq.loi.push(`không thấy ${g.l} hướng ${g.hu} trong khay`); continue; }
      await h.keo(p, h.o(g.c, g.h)); kq.tha++; await xemThe(`L${n} thả ${g.l} ô ${g.c}-${g.h}`); m = await vatO(g.c, g.h); if (!m) { kq.loi.push(`thả ${g.l} vào ô ${g.c},${g.h} không được`); continue; } }
    for (let i = 0; i < 4 && m.hu !== g.hu && !m.cd; i++) { const o = h.o(g.c, g.h); await h.click(o[0], o[1], 'right'); kq.xoay++; await xemThe(`L${n} xoay ô ${g.c}-${g.h}`); m = await vatO(g.c, g.h); }
    if (m.hu !== g.hu) kq.loi.push(`ô ${g.c},${g.h} ${g.l} hướng ${m.hu} cần ${g.hu}`);
    if (++dem === Math.ceil(can.length / 2) && giuaChung) await giuaChung();
  }
  // 3. bật công tắc
  for (const g of can.filter(g => g.l === 'congtac')) { let m = await vatO(g.c, g.h); if (m && m.bat !== g.bat) { const o = h.o(g.c, g.h); await h.click(o[0], o[1]); kq.bat++; m = await vatO(g.c, g.h); if (m.bat !== g.bat) kq.loi.push(`công tắc ô ${g.c},${g.h} không bật được`); } }
  return kq;
};

// Xử lý mọi thứ hiện ra sau khi thắng cho tới bảng thắng (Đóm cầm Sổ tay mời mở, video truyện)
const quaBangThang = async n => {
  for (let i = 0; i < 60; i++) {
    const s = await h.tenScene();
    if (s === 'CotTruyen') { await xemVideo('sau' + n, n === 10); if (n === 20) return 'cuoi'; continue; }
    if (s === 'SoTay') { await chu(`L${n} Sổ tay mở ra (mời lần đầu)`); await h.shot(`L${n}_sotay_moi`); await h.bam('NutVeMenu'); await sleep(900); continue; }
    const t = await TT();
    if (t === 'sotay_moi') { await chu(`L${n} thắng lần đầu, Đóm mời mở Sổ tay`); await h.shot(`L${n}_moi_sotay`); await h.bam('Dom'); await sleep(900); continue; }
    if (t === 'thang') { await sleep(1500); if ((await h.tenScene()) === 'CotTruyen') continue; return 'thang'; }
    await sleep(400);
  }
  return 'ket ' + (await TT());
};

// ============ BẮT ĐẦU: máy mới, chưa lưu gì ============
const TU = +(process.env.TU || 1);   // chạy tiếp từ màn TU: nạp sẵn tiến trình màn 1..TU-1 như đã chơi
const SAO_CU = { 1: 3, 2: 3, 3: 3, 4: 2, 5: 3, 6: 3, 7: 3, 8: 3, 9: 3, 10: 3, 11: 3 };
await ev(`localStorage.clear()`);
if (TU > 1) { const o = { MoKhoa: { value: TU }, DaXemTruyen: { value: 1 } }; for (let i = 1; i < TU; i++) o['SaoL' + i] = { value: SAO_CU[i] ?? 3 }; await ev(`localStorage.setItem('GDJS_DienDom', ${JSON.stringify(JSON.stringify(o))})`); }
await ev(`location.reload()`); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500);
ok('Mở game: vào Menu', await h.choScene('Menu'), await h.tenScene());
await chu('Menu'); await h.shot('00_menu');
// Cài đặt ở Menu
if (await h.bam('NutCaiDat')) { await sleep(900); await chu('Menu: bảng Cài đặt'); await h.shot('01_caidat_menu'); await h.bam('NutCDXong'); await sleep(700); ok('Cài đặt đóng lại', (await h.dem('NutCDXong')) === 0); }
else ok('Menu có nút Cài đặt', false);
await h.bam('NutPlay');
if (TU > 1) ok('(chạy tiếp) CHƠI -> Bản đồ', await h.choScene('ChonLevel'), await h.tenScene()); else {
ok('CHƠI lần đầu: chiếu video mở đầu', await h.choScene('CotTruyen'), await h.tenScene());
const fMoDau = await xemVideo('mo_dau');
ok('video mở đầu đúng file', fMoDau && fMoDau[1] === 'truyen_mo_dau.mp4', JSON.stringify(fMoDau));
ok('hết video mở đầu: tới Bản đồ làng', await h.choScene('ChonLevel'), await h.tenScene()); }

const sao = {};
for (let n = TU; n <= 20; n++) {
  // --- vào màn từ bản đồ ---
  if ((await h.tenScene()) !== 'ChonLevel') { ok(`trước màn ${n}: đang ở Bản đồ`, false, await h.tenScene()); }
  await sleep(2500);
  const nha = await ev(`(() => { const o = ${SC}.getObjects('Nha').find(o => o.getVariables().get('SoThuTu').getAsNumber() === ${n}); return [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2), o.getColor()] })()`);
  await h.mv(nha[0], nha[1]); await sleep(500);
  await chu(`Bản đồ trước màn ${n} (rê chuột lên nhà ${n})`); if ([1, 2, 6, 11, 16, 20].includes(n)) await h.shot(`bd_truoc_${n}`);
  await h.click(nha[0], nha[1]);
  ok(`bấm nhà ${n}: vào màn ${n}`, await h.choScene('Level' + n), await h.tenScene());
  await sleep(1800);
  // --- thẻ giới thiệu / thẻ kí hiệu ---
  for (let i = 0; i < 4 && (await TT()) === 'xemthe'; i++) { await sleep(600); await chu(`L${n} thẻ (${i + 1})`); await h.shot(`L${n}_the${i + 1}`); await h.bam('NutDaHieu'); await sleep(900); }
  await choThoaiXong(); await chu(`L${n} vào màn`); await h.mv(5, 5); await h.shot(`L${n}_dau`);
  // --- bấm KIỂM TRA khi chưa làm gì ---
  await h.bam('NutKiemTra'); await sleep(1200); ghi(`L${n} KIỂM TRA lúc đầu`, [await h.V('KetQua'), await choThoaiXong()]);
  // --- việc thử riêng từng màn ---
  if (n === 4) { for (let i = 1; i <= 2; i++) { await h.bam('NutGoiY'); await sleep(700); ghi(`L4 bấm GỢI Ý lần ${i}`, await choThoaiXong()); if (i === 2) await h.shot('L4_goiy'); } await sleep(2500); }
  if (n === 7) { for (const g of DL[7].giai.filter(g => !DL[7].dau.some(m => m.c === g.c && m.h === g.h)).slice(0, 2)) await h.keo(await khayCo(g.lk || g.l, 0, false), h.o(g.c, g.h)); const truoc = (await h.bang()).length;
    await h.bam('NutLamLai'); await sleep(1200); const sau = (await h.bang()).length; ok('L7 LÀM LẠI xoá món vừa lắp', sau === DL[7].dau.length, `${truoc} -> ${sau} (đầu ${DL[7].dau.length})`); ghi('L7 sau LÀM LẠI', await choThoaiXong()); }
  if (n === 9) { if (await h.bam('NutCaiDat')) { await sleep(900); ok('L9 mở Cài đặt: game dừng', (await TT()) === 'caidat', await TT()); await chu('L9 bảng Cài đặt'); await h.shot('L9_caidat'); await h.bam('NutCDXong'); await sleep(700); ok('L9 XONG: chơi tiếp', (await TT()) !== 'caidat', await TT()); } else ok('L9 có nút Cài đặt', false); }
  if (n === 11) { const truoc = (await h.bang()).length; await h.bam('SoTayDom'); ok('L11 chạm Đóm cầm Sổ tay giữa màn: mở Sổ tay', await h.choScene('SoTay'));
    await sleep(900); await chu('L11 Sổ tay mở giữa màn'); await h.shot('L11_sotay_giua'); await h.bam('NutVeMenu'); ok('L11 QUAY LẠI: về màn, bảng giữ nguyên', (await h.choScene('Level11')) && (await h.bang()).length === truoc); await sleep(800); }
  if (n === 2) { // thả sai hướng rồi kiểm tra
    const g = DL[2].giai.find(g => !DL[2].dau.some(m => m.c === g.c && m.h === g.h)); const p = await khayCo(g.l, 0, false); await h.keo(p, h.o(g.c, g.h)); const m = await vatO(g.c, g.h);
    if (m && m.hu !== g.hu) { await h.bam('NutKiemTra'); await sleep(1200); ghi('L2 KIỂM TRA khi dây sai hướng', [await h.V('KetQua'), await choThoaiXong()]); await h.shot('L2_sai_huong'); } }
  // --- lắp tay ---
  const t0 = Date.now();
  const giua = n <= 12 ? async () => { await h.bam('NutKiemTra'); await sleep(1200); ghi(`L${n} KIỂM TRA khi mới lắp nửa`, [await h.V('KetQua'), await choThoaiXong()]); if ([3, 6, 9, 12].includes(n)) await h.shot(`L${n}_nua`); } : null;
  let kq = await lapTay(n, giua);
  if (kq.loi.length) { ghi(`L${n} lắp lần 1 còn sót (thẻ hiện giữa lúc kéo?)`, kq.loi.join('; ')); const k2 = await lapTay(n, null); for (const x of ['kim', 'tha', 'xoay', 'bat']) k2[x] += kq[x]; kq = k2; }
  ghi(`L${n} lắp tay`, `kìm ${kq.kim}, thả ${kq.tha}, xoay ${kq.xoay}, bật ${kq.bat}, ${Math.round((Date.now() - t0) / 1000)} giây`);
  ok(`L${n} lắp đúng lời giải`, kq.loi.length === 0, kq.loi.join('; '));
  await h.mv(5, 5); await h.shot(`L${n}_lap_xong`);
  await h.bam('NutKiemTra'); await sleep(1500);
  ghi(`L${n} KIỂM TRA lúc lắp xong`, [await h.V('KetQua'), await h.V('ThoiGianChoi'), await choThoaiXong()]);
  const kt = await quaBangThang(n);
  if (kt === 'cuoi') break;
  ok(`L${n} thắng, hiện bảng thắng`, kt === 'thang', kt);
  await sleep(1200); await chu(`L${n} bảng thắng`); await h.mv(5, 5); await h.shot(`L${n}_thang`);
  sao[n] = await SaoL(n); ghi(`L${n} sao`, `${sao[n]} (chơi ${Math.round(+(await h.V('ThoiGianChoi')))} giây / giới hạn ${await ev(`window.__g.getVariables().get('DuLieuLevel').getChild('L${n}').getChild('ThoiGian').getAsNumber()`)})`);
  // --- chạm Đóm trên bảng thắng: mở Sổ tay đúng trang ---
  if (await h.bam('DomThang')) { if (await h.choScene('SoTay')) { await sleep(1000); ghi(`L${n} Sổ tay từ bảng thắng`, { trang: await h.V('TrangST'), chu: await h.moiChu() }); await h.shot(`L${n}_sotay`); await h.bam('NutVeMenu'); ok(`L${n} Sổ tay QUAY LẠI về bảng thắng`, (await h.choScene('Level' + n)) && (await TT()) === 'thang'); await sleep(800); } else ok(`L${n} chạm Đóm mở Sổ tay`, false); }
  // --- về bản đồ ---
  if (n % 2 === 1 || n === 20) { await h.bam('NutChonManBang') || await h.bam('NutChonMan'); }
  else { await h.bam('NutManTiep'); ok(`L${n} MÀN TIẾP vào màn ${n + 1}`, await h.choScene('Level' + (n + 1)), await h.tenScene()); await sleep(1800); await xemThe(`vào màn ${n + 1} bằng MÀN TIẾP`); await h.bam('NutChonMan'); }
  ok(`sau màn ${n}: về Bản đồ`, await h.choScene('ChonLevel'), await h.tenScene());
}

// ============ màn hình cuối game ============
ok('màn 20 xong: màn hình cuối game (CotTruyen)', (await h.tenScene()) === 'CotTruyen');
await sleep(2000); await chu('Màn hình cuối game'); await h.shot('cuoi_game');
for (let n = 1; n <= 20; n++) sao[n] = await SaoL(n);
ghi('Sao 20 màn', JSON.stringify(sao) + ' tổng ' + Object.values(sao).reduce((a, b) => a + b, 0));
await h.bam('NutChonMan'); ok('CHỌN MÀN ở màn hình cuối: về Bản đồ', await h.choScene('ChonLevel'));
await sleep(3000); await h.mv(5, 5); await chu('Bản đồ sau khi xong 20 màn'); await h.shot('bd_xong');

// ============ Menu: XEM TRUYỆN, Sổ tay xem từng trang ============
await h.bam('NutVeMenu'); ok('Bản đồ -> Menu', await h.choScene('Menu'));
await sleep(2500); await h.bam('NutXemTruyen'); ok('XEM TRUYỆN: chiếu video mở đầu', await h.choScene('CotTruyen')); await xemVideo('mo_dau_lan2', true);
ok('BỎ QUA video XEM TRUYỆN: về Menu', await h.choScene('Menu'), await h.tenScene());
await h.bam('NutSoTay'); ok('Menu -> Sổ tay', await h.choScene('SoTay')); await sleep(1200);
const soO = await h.dem2('OBieuTuong');
for (let i = 0; i < soO; i++) {
  const p = await ev(`(() => { const o = ${SC}.getObjects('OBieuTuong').find(o => o.getVariables().get('ViTri').getAsNumber() === ${i}); return o ? [Math.round(o.getX() + o.getWidth() / 2), Math.round(o.getY() + o.getHeight() / 2)] : null })()`);
  if (!p) continue; await h.click(p[0], p[1]); await sleep(900);
  ghi(`Sổ tay trang ô ${i}`, { trang: await h.V('TrangST'), chu: await h.moiChu() }); await h.shot(`sotay_trang_${i}`);
}
await h.bam('NutVeMenu'); ok('Sổ tay -> Menu', await h.choScene('Menu'));

// ============ Tắt game mở lại: còn nhớ tiến trình ============
const luuTruoc = await docLuu();
await ev(`location.reload()`); await sleep(4000); await ev('window.__g = null'); await h.hook(); await sleep(2500);
ok('mở lại game: vào Menu', await h.choScene('Menu'));
await h.bam('NutPlay'); ok('mở lại, bấm CHƠI: vào thẳng Bản đồ (không chiếu lại video)', await h.choScene('ChonLevel', 5000), await h.tenScene());
await sleep(2500); await h.mv(5, 5); await h.shot('bd_mo_lai');
let saoLai = 0; for (let n = 1; n <= 20; n++) saoLai += await SaoL(n);
ok('mở lại: còn nhớ sao', saoLai === Object.values(sao).reduce((a, b) => a + b, 0), saoLai + ' sao');
ghi('Lưu trong máy', luuTruoc);

console.log(soSai ? `CÓ ${soSai} MỤC SAI` : 'TẤT CẢ ĐẠT');
const loi = h.errors.filter(e => !/creating the session|Unable to find texture for resource ""/.test(e));
ghi('Lỗi JavaScript / cảnh báo khác', loi.slice(0, 30)); ghi('File thiếu (404)', h.thieuFile);
ghi('Số cảnh báo thiếu hình rỗng', h.errors.filter(e => /Unable to find texture for resource ""/.test(e)).length);
fs.writeFileSync(OUT + '/nhat_ky.json', JSON.stringify(nhatKy, null, 1));
h.dong(); process.exit(0);
