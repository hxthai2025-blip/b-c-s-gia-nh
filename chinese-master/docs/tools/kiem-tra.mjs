// Soát chéo bộ tài liệu: node tools/kiem-tra.mjs
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const dir = fileURLToPath(new URL('..', import.meta.url)), read = f => readFileSync(dir + f, 'utf8');
const docs = Object.fromEntries(readdirSync(dir).filter(f => f.endsWith('.md')).map(f => [f, read(f)]));
const sql = readdirSync(dir + 'sql').filter(f => /^0\d_/.test(f)).map(f => read('sql/' + f)).join('\n');
const errors = [], need = (ok, msg) => ok || errors.push(msg);
const part = n => Object.entries(docs).find(([f]) => f.startsWith(n))[1];

// Liên kết trong bộ tài liệu, kể cả mục con (cách GitHub đặt tên mục).
const slug = h => h.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\s-]/gu, '').trim().replace(/\s/g, '-');
const anchors = Object.fromEntries(Object.entries(docs).map(([f, t]) => [f, new Set([...t.matchAll(/^#+ (.+)$/gm)].map(m => slug(m[1])))]));
for (const [f, t] of Object.entries(docs)) for (const [, to] of t.matchAll(/\]\((?!https?:)([^)]+)\)/g)) {
  const [path, id] = to.split('#'), target = path || f;
  need(existsSync(dir + decodeURI(target)), `${f}: liên kết hỏng ${to}`);
  if (id) need(anchors[target]?.has(decodeURI(id)), `${f}: không có mục #${id}`);
}

// Bảng: mọi bảng trong SQL đều có trong tài liệu 03; mọi bảng nhắc ở ma trận mô-đun đều có thật.
const tables = [...sql.matchAll(/create table (?:public|(private))\.(\w+)/g)].map(m => (m[1] ? 'private.' : '') + m[2]);
for (const t of tables) need(part('03').includes('`' + t + '`'), `03: thiếu bảng ${t}`);
need(part('03').includes(`${tables.length} bảng`), `03: số bảng thật là ${tables.length}`);
const modules = part('01').split('\n').filter(l => /^\| \d+ \| [A-Z][\w-]+/.test(l) && l.split('|').length === 9).map(l => l.split('|').map(c => c.trim()));
need(modules.length === 16, `01: ma trận có ${modules.length} mô-đun`);
for (const m of modules) for (const [, t] of m[6].matchAll(/`(\w+)`/g)) need(tables.includes(t), `01: không có bảng ${t}`);

// API và màn hình.
const api = part('05').split('\n').filter(l => /^\| `(GET|POST|PUT|PATCH|DELETE) \//.test(l)).map(l => l.split('|').map(c => c.trim()));
const names = new Set(api.map(r => r[1].replace(/`/g, ''))), screens = new Map(part('06').split('\n').filter(l => /^\| S\d\d \|/.test(l)).map(l => l.split('|').map(c => c.trim())).map(r => [r[1], r]));
need(names.size === api.length, '05: API bị lặp');
for (const [f, t] of Object.entries(docs)) {
  for (const [, a] of t.matchAll(/`((?:GET|POST|PUT|PATCH|DELETE) \/[^`?]+)[^`]*`/g)) need(names.has(a) || a === 'GET /openapi.json', `${f}: API lạ ${a}`);
  for (const [s] of t.matchAll(/\bS\d\d\b/g)) need(screens.has(s), `${f}: màn hình lạ ${s}`);
}
need(part('06').includes(`Tổng cộng ${screens.size} màn hình`), `06: số màn hình thật là ${screens.size}`);
for (const r of [...api.map(r => [r[1], r[4]]), ...[...screens].map(([k, r]) => [k, r[6]])]) need(/^(10|[1-9])(, (10|[1-9]))*$/.test(r[1]), `mốc sai: ${r}`);
for (const p of ['Đăng nhập', 'Làm quen', 'Hôm nay', 'Lộ trình', 'Bài học', 'Từ vựng', 'Ngữ pháp', 'Luyện nghe', 'Nói với AI', 'Luyện đọc', 'Luyện viết', 'Kiểm tra', 'Tiến độ', 'Cài đặt'])
  need([...screens.values()].some(r => r[2].startsWith(`**${p}**`)), `06: thiếu trang ${p}`);

// HSK 1: 25 bài, 300 từ, không trùng; tên bài chỉ dùng chữ đã học tới bài đó; bài nêu làm ví dụ ở chỗ khác phải khớp.
const h1 = part('10').split('\n').filter(l => /^\| \d+ \| .*[\u4e00-\u9fff].*\|$/.test(l) && l.split('|').length === 8).map(l => l.split('|').map(c => c.trim()));
const w = h1.flatMap(r => r[6].split(' ')), known = new Set();
need(h1.length === 25 && w.length === 300 && new Set(w).size === 300, `10: ${h1.length} bài, ${w.length} từ, ${new Set(w).size} khác nhau`);
for (const r of h1) { for (const c of r[6]) known.add(c); for (const c of r[2]) need(!/[\u4e00-\u9fff]/.test(c) || known.has(c), `10: bài ${r[1]} "${r[2]}" có chữ chưa học ${c}`); }
const shown = part('06').match(/HSK 1 · Bài (\d+)[\s\S]*?│ │ ([^\s│]+)/); need(h1[shown[1] - 1][2] === shown[2], `06: phác thảo ghi bài ${shown[1]} là ${shown[2]}`);
need(part('04').includes(`words: [${h1[0][6].split(' ').join(', ')}]`), '04: bài mẫu khác từ với bài 1 ở 10');
for (const x of h1[0][6].split(' ')) need(read('sql/seed.sql').includes(`'${x}'`), `seed: thiếu từ ${x} của bài 1`);
const tested = Object.entries(docs).flatMap(([f, t]) => [...t.matchAll(/(\d+) phép kiểm tra/g)].map(m => [f, m[1]])); need(new Set(tested.map(x => x[1])).size === 1, `số phép kiểm tra lệch: ${tested}`);

try { execFileSync('node', [dir + 'tools/chi-phi.mjs', '--check'], { stdio: 'pipe' }); } catch (e) { errors.push(String(e.stderr)); }
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
console.log(`Khớp: ${Object.keys(docs).length} tài liệu, ${tables.length} bảng, ${api.length} API, ${screens.size} màn hình, 16 mô-đun, 300 từ HSK 1.`);
