// Gói dữ liệu nét chữ (hanzi-writer-data) thành 32 tệp nhỏ, tải khi cần. Chạy: npm run strokes
import fs from 'node:fs';
const root = new URL('../', import.meta.url), at = p => new URL(p, root);
globalThis.window = {}; (0, eval)(fs.readFileSync(at('data/data.js'), 'utf8'));
const chars = Object.keys(window.DATA.syl), packs = Array.from({ length: 32 }, () => ({}));
let miss = '';
for (const c of chars) {
  const f = at(`node_modules/hanzi-writer-data/${encodeURIComponent(c)}.json`);
  if (fs.existsSync(f)) packs[c.codePointAt(0) % 32][c] = JSON.parse(fs.readFileSync(f)); else miss += c;
}
fs.mkdirSync(at('data/net/'), { recursive: true });
packs.forEach((p, i) => fs.writeFileSync(at(`data/net/${i}.json`), JSON.stringify(p)));
fs.mkdirSync(at('lib/'), { recursive: true });
fs.writeFileSync(at('lib/hanzi-writer.min.js'), fs.readFileSync(at('node_modules/hanzi-writer/dist/hanzi-writer.min.js'), 'utf8').replace(/\n?\/\/# sourceMappingURL.*/, ''));
fs.copyFileSync(at('node_modules/hanzi-writer-data/ARPHICPL.TXT'), at('data/net/ARPHICPL.TXT'));
fs.copyFileSync(at('node_modules/hanzi-writer/LICENSE'), at('lib/LICENSE-hanzi-writer.txt'));
console.log(chars.length, 'chữ; thiếu nét:', miss || 'không');
