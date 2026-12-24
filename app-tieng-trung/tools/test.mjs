// Kiểm thử cả app trong Chromium giả lập điện thoại.  Chạy: npm test   (cần Playwright)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
import { contour, shape, MODEL } from '../js/tone.js';
const { chromium } = createRequire(import.meta.url)('playwright');
const root = fileURLToPath(new URL('../', import.meta.url)), shots = process.env.SHOTS;
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('✗', m); } else if (process.env.VERBOSE) console.log('✓', m); };

/* 1. Thanh điệu: tổng hợp giọng giả theo đường mẫu, nhiều cao độ và tần số lấy mẫu */
for (const rate of [16000, 44100, 48000]) for (const base of [105, 150, 230, 290]) for (const t of [1, 2, 3, 4]) {
  const n = Math.round(rate * 1.1), x = new Float32Array(n); let ph = 0;
  for (let i = 0; i < n; i++) {
    const s = i / rate, u = (s - 0.3) / 0.45; x[i] = (Math.random() - 0.5) * 0.004; if (u < 0 || u > 1) continue;
    const f = base * 2 ** (MODEL[t][Math.min(23, Math.round(u * 23))] / 12); ph += 2 * Math.PI * f / rate;
    x[i] += 0.25 * Math.sin(Math.PI * u) ** 0.4 * (Math.sin(ph) + 0.6 * Math.sin(2 * ph) + 0.4 * Math.sin(3 * ph) + 0.2 * Math.sin(4 * ph));
  }
  const c = contour(x, rate); ok(c && shape(c) === t, `thanh ${t} ở ${base} Hz / ${rate}: ${c ? shape(c) : 'không bắt được'}`);
}
ok(contour(new Float32Array(48000), 48000) === null, 'im lặng phải trả về null');

/* 2. Máy chủ tĩnh + trình duyệt với giọng đọc, nhận giọng giả */
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.webmanifest': 'application/manifest+json', '.txt': 'text/plain' };
const srv = http.createServer((q, r) => { let f = path.join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, r)); const url = `http://localhost:${srv.address().port}/`;
const browser = await chromium.launch({ args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'] });
const fake = () => {
  window.spoken = [];
  class U { constructor(t) { this.text = t; } } window.SpeechSynthesisUtterance = U;
  Object.defineProperty(window, 'speechSynthesis', { value: { speaking: false, pending: false, cancel() {}, addEventListener() {}, getVoices: () => [{ lang: 'zh-CN', name: 'Test', voiceURI: 't' }], speak(u) { if (u.text) window.spoken.push(u.text); setTimeout(() => u.onend?.(), 15); } } });
  window.SpeechRecognition = window.webkitSpeechRecognition = class { start() { setTimeout(() => this.onresult?.({ results: [[{ transcript: window.heard || '你好' }]] }), 15); } abort() {} };
};
async function open(opt = {}, seed) {
  const ctx = await browser.newContext({ viewport: { width: 375, height: 760 }, permissions: ['microphone'], serviceWorkers: 'block', ...opt });
  const p = await ctx.newPage(); p.setDefaultTimeout(6000); p.errs = [];
  p.on('pageerror', e => p.errs.push(e.message)); p.on('console', m => m.type() === 'error' && p.errs.push(m.text()));
  await p.addInitScript(fake); if (seed) await p.addInitScript(s => { if (!localStorage.getItem('noi-tieng-trung')) localStorage.setItem('noi-tieng-trung', s); }, JSON.stringify(seed));
  await p.goto(url); return p;
}
const goto = async (p, h) => { await p.evaluate(x => { location.hash = x; }, h); await p.waitForTimeout(60); };
const store = p => p.evaluate(() => JSON.parse(localStorage.getItem('noi-tieng-trung') || '{}'));
const shot = (p, n) => (shots ? p.screenshot({ path: `${shots}/${n}.png` }) : 0);
/** Làm hết một bài tập; right = cố trả lời đúng khi đã biết đáp án. */
async function solve(p, name) {
  for (let i = 0; i < 60; i++) {
    if (await p.locator('.done').count()) return true;
    if (await p.locator('.opt:not([disabled])').count()) await p.locator('.opt:not([disabled])').first().click();
    else if (await p.locator('.bank button').count()) { while (await p.locator('.bank button').count()) await p.locator('.bank button').first().click(); await p.getByRole('button', { name: 'Kiểm tra' }).click(); }
    if (await p.locator('#next').count()) await p.locator('#next').click(); else await p.waitForTimeout(10);
  }
  ok(false, name + ': không kết thúc'); return false;
}

const suites = {
  async 'mọi màn hình, sáng và tối'() {
    for (const colorScheme of ['light', 'dark']) {
      const p = await open({ colorScheme, viewport: { width: 340, height: 700 } });
      const ids = await p.evaluate(() => [...window.DATA.lessons.map(l => '#bai/' + l.id), ...window.DATA.stories.map(s => '#truyen/' + s.id)]);
      const pages = ['#hoc', '#noi', '#doc', '#tu', '#thi', '#on-tu', '#tu-moi', '#phan-xa', '#dong-vai', '#soi-thanh', '#cap-thanh', '#phat-am', '#tro-ly', '#xep-lop', '#ngu-phap', '#cai-dat', '#thi/1', '#thi/4', '#linh-tinh'];
      for (const h of [...pages, ...(colorScheme === 'light' ? ids.flatMap(i => i.startsWith('#bai') ? [i, i + '/w', i + '/t', i + '/g', i + '/x', i + '/r'] : [i]) : [])]) {
        await p.evaluate(x => { location.hash = x; }, h); await p.waitForTimeout(8);
        const r = await p.evaluate(() => ({ w: document.documentElement.scrollWidth - innerWidth, n: document.getElementById('main').innerText.length, un: /undefined|NaN|\[object/.test(document.getElementById('main').innerHTML) }));
        ok(r.w <= 0, `${h} tràn ngang ${r.w}px`); ok(r.n > 20, `${h} trống`); ok(!r.un, `${h} có undefined/NaN`);
      }
      ok(!p.errs.length, `lỗi (${colorScheme}): ${p.errs.slice(0, 3)}`);
    }
  },
  async 'học trọn một bài'() {
    const p = await open(); await shot(p, '1-hoc');
    await p.locator('.next').click(); await shot(p, '2-bai'); await p.locator('.dock a').click(); await p.waitForTimeout(80); await shot(p, '3-tu-moi');
    ok((await p.evaluate(() => window.spoken)).length > 0, 'từ mới phải tự đọc');
    for (let i = 0; i < 10; i++) await p.getByRole('button', { name: 'Tiếp', exact: true }).click();
    await p.waitForTimeout(80); await shot(p, '4-hoi-thoai');
    await p.locator('.tok').first().click(); await p.waitForTimeout(250); ok(await p.locator('dialog[open]').count() === 1, 'chạm từ phải mở bảng tra'); await shot(p, '5-tra-tu'); await p.getByRole('button', { name: 'Đóng' }).click();
    await p.getByRole('button', { name: 'Đã nghe hiểu' }).click(); await p.waitForTimeout(80); await shot(p, '6-ngu-phap');
    if (await p.getByRole('button', { name: 'Luyện xếp câu' }).count()) { await p.getByRole('button', { name: 'Luyện xếp câu' }).click(); for (let i = 0; i < 9 && !(await p.evaluate(() => location.hash)).endsWith('/x'); i++) { while (await p.locator('.bank button').count()) await p.locator('.bank button').first().click(); await p.getByRole('button', { name: 'Kiểm tra' }).click(); await p.locator('#next').click(); await p.waitForTimeout(60); } }
    ok((await p.evaluate(() => location.hash)).endsWith('/x'), 'sau ngữ pháp phải tới luyện tập'); await shot(p, '7-luyen-tap');
    if (await p.locator('.opt').count()) { await p.locator('.opt').first().click(); await p.waitForTimeout(250); await shot(p, '8-phan-hoi'); await p.locator('#next').click(); }
    await solve(p, 'luyện tập'); await shot(p, '9-ket-qua'); await p.getByRole('button', { name: 'Đóng vai' }).click(); await p.waitForTimeout(80);
    await p.locator('.pick').first().click(); await p.evaluate(() => { window.heard = '你好'; }); await p.getByRole('button', { name: 'Nói' }).click(); await p.waitForTimeout(80);
    ok(/khớp 100%/.test(await p.locator('.out').innerText()), 'nói đúng phải khớp 100%'); await shot(p, '10-dong-vai');
    for (let i = 0; i < 6; i++) await p.getByRole('button', { name: 'Câu tiếp' }).click();
    ok(/Xong bài học/.test(await p.locator('.done').innerText()), 'phải báo xong bài');
    const s = await store(p); ok(s.les['chao-hoi']?.x && s.les['chao-hoi']?.r, 'lưu tiến độ bài'); ok(Object.keys(s.srs).length === 10, '10 từ vào lịch ôn: ' + Object.keys(s.srs).length);
    await goto(p, '#hoc'); ok(/Bài 2\./.test(await p.locator('.next').innerText()), 'bài tiếp theo là Bài 2'); ok(/1 ngày liên tiếp/.test(await p.locator('.hero').innerText()), 'chuỗi ngày = 1'); await shot(p, '11-hoc-sau');
    ok(!p.errs.length, 'lỗi: ' + p.errs);
  },
  async 'ôn từ, từ mới, tra từ, viết chữ'() {
    const p = await open({}, { srs: { 0: { box: 1, due: '2020-01-01' }, 1: { box: 2, due: '2020-01-01' }, 2: { box: 4, due: '2020-01-01' }, x: { box: 1, due: '2020-01-01' } }, days: { '<img>': { xp: 5 } }, voice: 5 });
    await goto(p, '#on-tu'); for (const b of ['Quên', 'Nhớ', 'Nhớ', 'Nhớ']) { await p.getByRole('button', { name: 'Xem đáp án' }).click(); if (b === 'Quên') await shot(p, '12-on-tu'); await p.getByRole('button', { name: b, exact: true }).click(); }
    ok(await p.locator('.done').count() === 1, 'ôn xong'); const s = await store(p); ok(Object.keys(s.srs).length === 3 && !Object.keys(s.days).includes('<img>'), 'dữ liệu lạ bị loại'); ok(Object.values(s.srs).every(c => c.due > '2026'), 'lịch ôn dời về sau');
    await goto(p, '#tu-moi'); for (let i = 0; i < 10; i++) await p.getByRole('button', { name: 'Tiếp', exact: true }).click(); await solve(p, 'từ mới'); ok(Object.keys((await store(p)).srs).length === 13, 'thêm 10 từ mới');
    await goto(p, '#tu'); for (const [q, zh] of [['xiexie', '谢谢'], ['bác sĩ', '医生'], ['银行', '银行'], ['ngan hang', '银行'], ['xǐhuan', '喜欢']]) { await p.fill('#q', q); ok((await p.locator('.wrow').first().innerText()).includes(zh), `tra “${q}” ra ${zh}`); } await shot(p, '13-tu-vung');
    await p.locator('.wmain').first().click(); await p.getByRole('button', { name: 'Viết chữ' }).click(); await p.locator('#pad svg').waitFor(); await p.waitForTimeout(2500); await shot(p, '14-viet'); await p.getByRole('button', { name: 'Tô theo' }).click(); ok(/Tô theo \d+ nét/.test(await p.locator('#padmsg').innerText()), 'chế độ tô nét');
    ok(!p.errs.length, 'lỗi: ' + p.errs);
  },
  async 'nói, đọc, thi'() {
    const p = await open();
    await goto(p, '#noi'); await shot(p, '15-noi'); await goto(p, '#phan-xa'); await shot(p, '16-phan-xa'); await p.getByRole('button', { name: 'Trả lời' }).click(); await p.getByText('Câu trả lời mẫu').waitFor(); await p.getByRole('button', { name: 'Câu tiếp' }).click();
    await goto(p, '#soi-thanh'); await p.getByRole('button', { name: 'Đọc thử' }).click(); await p.waitForTimeout(2900); ok((await p.locator('[aria-live] p').count()) > 0, 'soi thanh điệu phải có phản hồi'); await shot(p, '17-soi-thanh');
    await goto(p, '#cap-thanh'); await shot(p, '18-cap-thanh'); await p.getByRole('button', { name: 'Kiểm tra tai' }).click(); await solve(p, 'cặp thanh');
    await goto(p, '#phat-am'); await p.getByRole('button', { name: 'Luyện tai' }).click(); for (let i = 0; i < 10; i++) { await p.locator('.opt').first().click(); await p.getByRole('button', { name: 'Tiếp tục' }).click(); } ok(await p.locator('.done').count() === 1, 'luyện tai xong');
    await goto(p, '#doc'); await shot(p, '19-doc'); await p.locator('.tile').nth(9).click(); await p.waitForTimeout(80); await shot(p, '20-truyen'); await p.getByRole('button', { name: 'Trả lời câu hỏi' }).click(); await solve(p, 'truyện'); ok(Object.keys((await store(p)).read).length === 1, 'đánh dấu đã đọc');
    await goto(p, '#thi'); await shot(p, '21-thi'); await goto(p, '#thi/2'); ok(/Câu 1\/20/.test(await p.locator('main').innerText()), 'đề có 20 câu'); await solve(p, 'thi'); await shot(p, '22-ket-qua-thi'); ok((await store(p)).best[2] !== undefined, 'lưu điểm thi');
    await goto(p, '#xep-lop'); for (let i = 0; i < 20 && !(await p.locator('.done').count()); i++) await p.locator('.opt').first().click(); ok(/Bắt đầu từ HSK/.test(await p.locator('.done').innerText()), 'xếp lớp');
    await goto(p, '#cai-dat'); await shot(p, '23-cai-dat'); const evil = JSON.stringify({ srs: {}, level: '<img src=x onerror=alert(1)>', goal: '"><script>', best: { 1: '<b>' } }); await p.setInputFiles('#import', { name: 'a.json', mimeType: 'application/json', buffer: Buffer.from(evil) }); await p.waitForTimeout(100); const s = await store(p); ok(s.level === 1 && s.goal === 40 && s.best[1] === 0, 'khôi phục tệp độc hại vẫn an toàn');
    ok(!p.errs.length, 'lỗi: ' + p.errs);
  },
  async 'ngoại tuyến và so giọng'() {
    const p = await open({ serviceWorkers: 'allow' }); await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForTimeout(500);
    await p.context().setOffline(true); await p.reload(); await p.locator('.next').waitFor(); await goto(p, '#bai/mua-do/t'); ok(await p.locator('.bub').count() === 6, 'mở được bài khi mất mạng'); ok(!p.errs.filter(e => !/ERR_INTERNET/.test(e)).length, 'lỗi ngoại tuyến: ' + p.errs);
    const r = await p.evaluate(async () => { const m = await import('./js/core.js'); return [m.numCn(10), m.numCn(15), m.numCn(105), m.numCn(320), m.numCn(2000), m.compare('三十块。', '30块').pct, m.compare('现在三点二十分。', '现在3:20').pct, m.compare('他是医生', '她是医生').pct, m.compare('你好', '再见').pct, m.joinPy('xī ān'), m.joinPy('nǎ r')]; });
    ok(JSON.stringify(r) === JSON.stringify(['十', '十五', '一百零五', '三百二十', '两千', 100, 100, 100, 0, "xī'ān", 'nǎr']), 'số và so âm: ' + r);
  },
};
const only = process.argv[2];
await Promise.all(Object.entries(suites).filter(([n]) => !only || n.includes(only)).map(async ([n, f]) => { const t = Date.now(); try { await f(); } catch (e) { bad++; console.log('✗', n, '→', e.message.split('\n').slice(0, 4).join(' ')); } console.log(`${n}: xong (${((Date.now() - t) / 1000).toFixed(1)}s)`); }));
await browser.close(); srv.close(); console.log(bad ? `${bad} lỗi` : 'Tất cả đạt'); process.exit(bad ? 1 : 0);
