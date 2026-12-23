/* Kết xuất từng khung hình bằng Chromium.
   node dung.js <ngang|doc> anh <thư mục> <giây,giây,…>        → ảnh PNG để xem thử
   node dung.js <ngang|doc> phim <tệp.mkv> <khung đầu> <khung cuối>  → một đoạn phim (30 hình/giây), ghép bằng ffmpeg */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [, , KIEU, VIEC, RA, A, B] = process.argv, GOC = path.resolve(__dirname, '..'), FPS = 30;
const LOAI = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
(async () => {
  const sv = http.createServer((q, r) => { const f = path.join(GOC, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(GOC) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': LOAI[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(k => sv.listen(0, '127.0.0.1', k));
  const [w, h] = KIEU === 'doc' ? [1080, 1350] : [1920, 1080];
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.log('LỖI', e.message)); p.on('requestfailed', r => console.log('THIẾU', r.url()));
  await p.goto(`http://127.0.0.1:${sv.address().port}/video/phim.html?${KIEU}`); await p.waitForFunction('window.SAN_SANG', null, { timeout: 20000 });
  const cdp = await p.context().newCDPSession(p);
  if (VIEC === 'anh') { fs.mkdirSync(RA, { recursive: true }); for (const t of A.split(',')) { await p.evaluate(x => tua(x), +t); await p.screenshot({ path: path.join(RA, `${KIEU}-${(+t).toFixed(2).padStart(5, '0')}.png`) }); } }
  else {
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '8', RA], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = +A; i < +B; i++) { await p.evaluate(x => tua(x), i / FPS); const s = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 98, optimizeForSpeed: true }); if (!ff.stdin.write(Buffer.from(s.data, 'base64'))) await new Promise(k => ff.stdin.once('drain', k)); }
    ff.stdin.end(); await new Promise(k => ff.on('close', k));
  }
  await b.close(); sv.close();
})();
